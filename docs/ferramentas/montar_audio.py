"""Monta o áudio do vídeo horizontal: narração editada e limpa + trilha que abaixa quando alguém fala.

Lê a edição (trechos da narração, na ordem do vídeo) de docs/apresentacao/video/edicao-previa.js,
corta e emenda a narração, limpa o som (ruído de fundo, graves e volume) com o ffmpeg, gera a
trilha própria e mistura tudo, com o som da notificação na cena da Maria.

Uso (na raiz do projeto):
    backend\\.venv\\Scripts\\python docs\\ferramentas\\montar_audio.py narracao.wav saida.wav
    backend\\.venv\\Scripts\\python docs\\ferramentas\\montar_audio.py narracao.wav saida.wav --edicao edicao-v2.js --pagina previa2.html

Com --pagina, lê da animação os efeitos sonoros (window.SONS: clique, tecla, notificação, transição...).
"""

import argparse
import json
import re
import subprocess
import tempfile
import wave
from pathlib import Path

import imageio_ffmpeg
import numpy as np

from renderizar_video import trilha

RAIZ = Path(__file__).resolve().parents[2]
VIDEO = RAIZ / "docs" / "apresentacao" / "video"
EDICAO = VIDEO / "edicao-previa.js"
TAXA = 44100
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()


def ler_edicao():
    texto = re.sub(r"//[^\n]*", "", EDICAO.read_text(encoding="utf-8"))
    bloco = re.search(r"window\.EDICAO = (\[.*?\]);", texto, re.DOTALL).group(1)
    bloco = re.sub(r",\s*\]", "]", bloco.replace("'", '"'))
    return json.loads(bloco)


def ler_wav(caminho):
    with wave.open(str(caminho)) as arquivo:
        dados = np.frombuffer(arquivo.readframes(arquivo.getnframes()), np.int16).astype(np.float64) / 32768
        canais = arquivo.getnchannels()
    return dados.reshape(-1, canais) if canais > 1 else dados


def gravar_wav(caminho, estereo):
    with wave.open(str(caminho), "wb") as arquivo:
        arquivo.setnchannels(2)
        arquivo.setsampwidth(2)
        arquivo.setframerate(TAXA)
        arquivo.writeframes((np.clip(estereo, -1, 1) * 32767).astype(np.int16).tobytes())


def narracao_editada(original, pasta):
    """Corta e emenda os trechos, com fades curtos nas emendas, e depois limpa o som."""
    bruto = pasta / "bruto.wav"
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-i", str(original), "-ac", "1", "-ar", str(TAXA), str(bruto)], check=True)
    voz = ler_wav(bruto)
    partes = []
    fade = int(0.012 * TAXA)
    for parte in ler_edicao():
        if parte[0] in ("s", "x"):
            partes.append(np.zeros(int(parte[1] * TAXA)))
            continue
        trecho = voz[int(parte[0] * TAXA):int(parte[1] * TAXA)].copy()
        trecho[:fade] *= np.linspace(0, 1, fade)
        trecho[-fade:] *= np.linspace(1, 0, fade)
        partes.append(trecho)
    editada = np.concatenate(partes)
    sujo, limpo = pasta / "editada.wav", pasta / "limpa.wav"
    gravar_wav(sujo, np.stack([editada, editada], axis=1))
    # graves e ruído de fundo fora, compressão suave e volume padrão do YouTube (-14 LUFS)
    filtros = "highpass=f=85,afftdn=nf=-28,acompressor=threshold=-22dB:ratio=3:attack=8:release=150:makeup=2,loudnorm=I=-15:TP=-1.5:LRA=7"
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-i", str(sujo), "-af", filtros, "-ar", str(TAXA), "-ac", "2", str(limpo)], check=True)
    voz_limpa = ler_wav(limpo)
    return voz_limpa[: len(editada)]


def envelope_de_fala(voz):
    """0 quando não há fala, 1 quando há (com subida rápida e descida lenta)."""
    mono = np.abs(voz).mean(axis=1)
    janela = int(0.05 * TAXA)
    rms = np.sqrt(np.convolve(mono**2, np.ones(janela) / janela, mode="same"))
    alvo = (rms > 0.02).astype(np.float64)
    env = np.zeros_like(alvo)
    subida, descida = 1 / (0.06 * TAXA), 1 / (0.7 * TAXA)
    valor = 0.0
    for i in range(0, len(alvo), 64):  # passo de 64 amostras: rápido e suave o bastante
        valor = min(1, valor + subida * 64) if alvo[i] else max(0, valor - descida * 64)
        env[i:i + 64] = valor
    return env


def notificacao(total, instante):
    """Som curto de notificação de celular (duas notas)."""
    som = np.zeros(total)
    for atraso, freq in ((0.0, 1318.5), (0.11, 1760.0)):
        c = int((instante + atraso) * TAXA)
        n = int(0.5 * TAXA)
        tn = np.arange(n) / TAXA
        som[c:c + n] += 0.35 * np.exp(-tn * 9) * (np.sin(2 * np.pi * freq * tn) + 0.2 * np.sin(4 * np.pi * freq * tn))
    return som


def efeitos(total, sons):
    """Efeitos sonoros sintetizados, nos instantes marcados pela animação."""
    som = np.zeros(total)
    rng = np.random.default_rng(7)

    def soma(inicio, onda):
        c = int(inicio * TAXA)
        if 0 <= c < total:
            som[c:c + len(onda)] += onda[: total - c]

    for tipo, instante in sons:
        if tipo == "ding":
            soma(instante, notificacao(int(0.7 * TAXA), 0.0)[: int(0.7 * TAXA)])
        elif tipo == "vibra":
            tn = np.arange(int(0.45 * TAXA)) / TAXA
            soma(instante, 0.25 * np.sin(2 * np.pi * 150 * tn) * (np.sin(2 * np.pi * 9 * tn) > 0))
        elif tipo in ("clique", "tecla", "pop", "check"):
            dur = {"clique": 0.03, "tecla": 0.018, "pop": 0.09, "check": 0.12}[tipo]
            tn = np.arange(int(dur * TAXA)) / TAXA
            if tipo in ("clique", "tecla"):
                onda = rng.normal(0, 1, len(tn)) * np.exp(-tn * 260) * (0.22 if tipo == "clique" else 0.10 * rng.uniform(0.6, 1.2))
            elif tipo == "pop":
                onda = 0.16 * np.sin(2 * np.pi * (520 + 900 * tn) * tn) * np.exp(-tn * 40)
            else:
                onda = 0.12 * (np.sin(2 * np.pi * 1046 * tn) + np.sin(2 * np.pi * 1568 * tn)) * np.exp(-tn * 30)
            soma(instante, onda)
        elif tipo in ("whoosh", "scan", "carimbo"):
            dur = {"whoosh": 0.7, "scan": 2.6, "carimbo": 0.25}[tipo]
            n = int(dur * TAXA)
            ruido = np.cumsum(rng.normal(0, 1, n))
            ruido -= np.convolve(ruido, np.ones(200) / 200, mode="same")
            env = np.sin(np.linspace(0, np.pi, n)) ** 2 if tipo != "carimbo" else np.exp(-np.linspace(0, 12, n))
            ganho = {"whoosh": 0.020, "scan": 0.010, "carimbo": 0.06}[tipo]
            soma(instante, ganho * ruido * env)
    return som


def sons_da_pagina(pagina):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as pw:
        navegador = pw.chromium.launch(channel="msedge")
        aba = navegador.new_page()
        aba.goto(Path(pagina).resolve().as_uri() + "?render", wait_until="load")
        aba.wait_for_function("window.pronto === true", timeout=60000)
        sons = aba.evaluate("window.SONS || []")
        navegador.close()
    return sons


def main():
    global EDICAO
    argumentos = argparse.ArgumentParser()
    argumentos.add_argument("narracao")
    argumentos.add_argument("saida")
    argumentos.add_argument("--edicao", help="arquivo de edição (padrão: edicao-previa.js)")
    argumentos.add_argument("--pagina", help="animação de onde vêm os efeitos sonoros")
    argumentos.add_argument("--energia", action="store_true", help="vídeo curto: música animada desde o início")
    opcoes = argumentos.parse_args()
    if opcoes.edicao:
        EDICAO = Path(opcoes.edicao).resolve()
    original, saida = Path(opcoes.narracao), Path(opcoes.saida)
    sons = sons_da_pagina(opcoes.pagina) if opcoes.pagina else [["ding", 2.65]]
    with tempfile.TemporaryDirectory() as temporaria:
        pasta = Path(temporaria)
        voz = narracao_editada(original, pasta)
        duracao = len(voz) / TAXA
        musica_wav = pasta / "trilha.wav"
        # Arpejo a partir da vinheta, pulso da demonstração em diante, acorde final nos créditos
        if opcoes.energia:
            trilha(duracao, musica_wav, arpejo=(0, duracao - 5), pulso=(0, duracao - 5), final=duracao - 5)
        else:
            trilha(duracao, musica_wav, arpejo=(10, duracao - 12), pulso=(duracao * 0.35, duracao - 12), final=duracao - 12)
        musica = ler_wav(musica_wav)[: len(voz)]
        musica = np.pad(musica, ((0, len(voz) - len(musica)), (0, 0)))
        fala = envelope_de_fala(voz)
        # Música baixa na abertura, cheia sem fala e abaixada sob a voz
        t = np.arange(len(voz)) / TAXA
        entrada = np.clip((t - 0.2) / 1.0, 0.3, 1.0) if opcoes.energia else np.clip((t - 5.5) / 3.0, 0.12, 1.0)
        ganho_musica = entrada * (0.55 - 0.40 * fala)
        mistura = voz * 1.0 + musica * ganho_musica[:, None]
        mistura += efeitos(len(voz), sons)[:, None]
        mistura /= max(1.0, np.abs(mistura).max() / 0.97)
        gravar_wav(saida, mistura)
    print("Áudio:", saida, f"({duracao:.1f} s, {len(sons)} efeitos sonoros)")


if __name__ == "__main__":
    main()

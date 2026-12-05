"""Renderiza o vídeo de apresentação (docs/apresentacao/video/oraculo.html) em MP4 1920×1080.

Abre a animação no Microsoft Edge (Playwright), avança quadro a quadro (30 por segundo),
gera uma trilha sonora instrumental própria (sem direitos autorais) e junta tudo com o
ffmpeg. O resultado vai para docs/apresentacao/gravacoes/ (fora do GitHub).

Uso (na raiz do projeto):
    backend\\.venv\\Scripts\\python docs\\ferramentas\\renderizar_video.py
    backend\\.venv\\Scripts\\python docs\\ferramentas\\renderizar_video.py --previa 5 30 47   # só imagens desses segundos

Requer playwright, numpy e imageio-ffmpeg (backend/requirements-dev.txt).
"""

import argparse
import contextlib
import subprocess
import wave
from pathlib import Path

import imageio_ffmpeg
import numpy as np
from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parents[2]
PAGINA = RAIZ / "docs" / "apresentacao" / "video" / "oraculo.html"
PASTA = RAIZ / "docs" / "apresentacao" / "gravacoes"
QUADROS = 30
TAXA = 44100


def nota(n):
    """Frequência da nota MIDI n."""
    return 440.0 * 2 ** ((n - 69) / 12)


def trilha(duracao, destino, arpejo=(9, 74), pulso=(22, 74), final=74):
    """Trilha calma e otimista: pad em acordes, arpejo suave e pulso leve, com eco.

    arpejo e pulso: (início, fim) em segundos; final: a partir daí, só o acorde de Ré.
    """
    total = int(duracao * TAXA)
    t = np.arange(total) / TAXA
    som = np.zeros(total)
    bpm, compasso = 96, 4
    batida = 60 / bpm
    duracao_acorde = batida * compasso * 2  # um acorde a cada 2 compassos (5 s)
    # Ré maior: D maj9 · B m7 · G maj7 · A sus4
    acordes = [[50, 57, 61, 64, 66], [47, 54, 57, 62, 66], [43, 50, 54, 59, 62], [45, 52, 57, 62, 64]]

    for i in range(int(duracao / duracao_acorde) + 1):
        inicio = i * duracao_acorde
        fim = min(inicio + duracao_acorde + 1.5, duracao)
        if inicio >= duracao:
            break
        a, b = int(inicio * TAXA), int(fim * TAXA)
        tt = t[a:b] - inicio
        env = np.minimum(1, tt / 1.2) * np.minimum(1, (fim - inicio - tt) / 1.5)
        notas = acordes[i % 4]
        if inicio >= final:  # final: acorde de Ré aberto, mais longo
            notas = acordes[0]
        for n in notas[1:]:
            for desafinado in (-0.12, 0.12):
                f = nota(n + desafinado)
                som[a:b] += 0.045 * env * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt))
        baixo = nota(notas[0] - 12) if notas[0] > 40 else nota(notas[0])
        som[a:b] += 0.11 * env * np.sin(2 * np.pi * baixo * tt)

        # Arpejo em colcheias (entra com o logo)
        if arpejo[0] <= inicio < arpejo[1]:
            padrao = [notas[1], notas[2], notas[3], notas[4], notas[3] + 12, notas[4], notas[3], notas[2]]
            for k in range(int(duracao_acorde / (batida / 2))):
                ti = inicio + k * batida / 2
                if ti >= duracao:
                    break
                c = int(ti * TAXA)
                ln = min(int(0.9 * TAXA), total - c)
                tn = np.arange(ln) / TAXA
                f = nota(padrao[k % 8] + 12)
                som[c:c + ln] += 0.05 * np.exp(-tn * 6) * (np.sin(2 * np.pi * f * tn) + 0.25 * np.sin(6 * np.pi * f * tn))

        # Pulso grave nos tempos 1 e 3, das cenas do produto até o final
        if pulso[0] <= inicio < pulso[1]:
            for k in range(0, int(duracao_acorde / batida), 2):
                c = int((inicio + k * batida) * TAXA)
                ln = min(int(0.35 * TAXA), total - c)
                if ln <= 0:
                    continue
                tn = np.arange(ln) / TAXA
                f = 55 * np.exp(-tn * 18) + 45
                som[c:c + ln] += 0.22 * np.exp(-tn * 9) * np.sin(2 * np.pi * np.cumsum(f) / TAXA)

    # Eco estéreo simples, para dar espaço
    esquerda, direita = som.copy(), som.copy()
    for atraso, ganho in ((0.31, 0.28), (0.62, 0.16), (0.93, 0.08)):
        d = int(atraso * TAXA)
        esquerda[d:] += ganho * som[:-d]
        direita[int(d * 1.13):] += ganho * som[: -int(d * 1.13)]
    estereo = np.stack([esquerda, direita], axis=1)
    entrada = np.minimum(1, t / 1.5)[:, None]
    saida = np.minimum(1, (duracao - t) / 2.5)[:, None]
    estereo *= entrada * saida
    estereo /= np.abs(estereo).max() / 0.7
    with wave.open(str(destino), "wb") as arquivo:
        arquivo.setnchannels(2)
        arquivo.setsampwidth(2)
        arquivo.setframerate(TAXA)
        arquivo.writeframes((estereo * 32767).astype(np.int16).tobytes())


def abrir(pw, pagina_html):
    navegador = pw.chromium.launch(channel="msedge")
    pagina = navegador.new_page(viewport={"width": 1920, "height": 1080})
    pagina.goto(pagina_html.resolve().as_uri() + "?render", wait_until="load")
    pagina.wait_for_function("window.pronto === true", timeout=60000)
    largura, altura = pagina.evaluate("window.TAMANHO || [1920, 1080]")
    if (largura, altura) != (1920, 1080):  # vídeo vertical: ajusta a janela e espera redesenhar
        pagina.set_viewport_size({"width": largura, "height": altura})
        pagina.wait_for_timeout(300)
    return navegador, pagina


def previa(pagina_html, segundos):
    PASTA.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        navegador, pagina = abrir(pw, pagina_html)
        for s in segundos:
            pagina.evaluate(f"irPara({s})")
            pagina.screenshot(path=str(PASTA / f"previa-{s:06.1f}.png"))
        navegador.close()
    print("Prévias em", PASTA)


def renderizar(pagina_html, destino, audio=None):
    """Grava a página quadro a quadro; sem áudio pronto, usa a trilha própria."""
    PASTA.mkdir(parents=True, exist_ok=True)
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    temporario = None
    with sync_playwright() as pw:
        navegador, pagina = abrir(pw, pagina_html)
        duracao = pagina.evaluate("window.duracao")
        if audio is None:
            temporario = audio = PASTA / "_trilha.wav"
            trilha(duracao, audio)
        processo = subprocess.Popen(
            [ffmpeg, "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(QUADROS), "-c:v", "mjpeg", "-i", "-",
             "-i", str(audio), "-vf", "scale=out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(destino)],
            stdin=subprocess.PIPE,
        )
        total = int(duracao * QUADROS)
        for q in range(total):
            # Um quadro pesado (muito desfoque, 3D) às vezes demora: espera mais e, se travar, reabre a página
            for tentativa in range(4):
                try:
                    pagina.evaluate(f"irPara({q / QUADROS})")
                    imagem = pagina.screenshot(type="jpeg", quality=95, timeout=120000)
                    break
                except Exception as erro:  # noqa: BLE001 (qualquer falha do navegador: tenta de novo)
                    print(f"  quadro {q} ({q / QUADROS:.1f} s): {type(erro).__name__}, tentativa {tentativa + 1}", flush=True)
                    if tentativa == 3:
                        raise
                    with contextlib.suppress(Exception):
                        navegador.close()
                    navegador, pagina = abrir(pw, pagina_html)
            processo.stdin.write(imagem)
            if q % (QUADROS * 5) == 0:
                print(f"  {q / QUADROS:.0f} s de {duracao:.0f} s", flush=True)
        processo.stdin.close()
        processo.wait()
        navegador.close()
    if temporario:
        temporario.unlink(missing_ok=True)
    print("Gerado:", destino)


if __name__ == "__main__":
    argumentos = argparse.ArgumentParser()
    argumentos.add_argument("--pagina", default=str(PAGINA), help="animação em HTML (padrão: o vídeo curto)")
    argumentos.add_argument("--audio", help="áudio já mixado (padrão: só a trilha própria)")
    argumentos.add_argument("--saida", default=str(PASTA / "oraculo-video-apresentacao.mp4"))
    argumentos.add_argument("--previa", nargs="+", type=float, help="gera só imagens desses segundos")
    opcoes = argumentos.parse_args()
    if opcoes.previa:
        previa(Path(opcoes.pagina), opcoes.previa)
    else:
        renderizar(Path(opcoes.pagina), Path(opcoes.saida), Path(opcoes.audio) if opcoes.audio else None)

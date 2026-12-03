"""Grava cenas reais do sistema para os vídeos de apresentação (YouTube e Instagram).

Abre o sistema publicado no Microsoft Edge (Playwright), percorre os fluxos principais
num ritmo de demonstração e salva cada cena em MP4, pronta para a edição. As cenas
ficam em docs/apresentacao/gravacoes/ (fora do GitHub, por serem arquivos grandes).

Uso (na raiz do projeto):
    backend\\.venv\\Scripts\\python docs\\ferramentas\\gravar_videos.py
    backend\\.venv\\Scripts\\python docs\\ferramentas\\gravar_videos.py 01 05   # só algumas cenas

Faz 3 perguntas reais à IA (cenas 01, 05 e 06) e não envia e-mails. Requer playwright e
imageio-ffmpeg (backend/requirements-dev.txt) e as contas de demonstração no backend/.env.
"""

import shutil
import subprocess
import sys
import time
from pathlib import Path

import imageio_ffmpeg
from dotenv import dotenv_values
from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parents[2]
PASTA = RAIZ / "docs" / "apresentacao" / "gravacoes"
SITE = "https://oraculo-direitos-trabalhistas-8na.vercel.app"
ENV = dotenv_values(RAIZ / "backend" / ".env")
HORIZONTAL = {"width": 1280, "height": 720}
VERTICAL = {"width": 405, "height": 720}  # 9:16


def pausa(segundos=1.5):
    time.sleep(segundos)


def perguntar(p, texto, seletor_resposta):
    campo = p.get_by_placeholder("Ex.: Quantos dias de férias eu tenho direito?")
    campo.click()
    campo.press_sequentially(texto, delay=70)
    pausa(0.8)
    # A IA do plano gratuito às vezes fica ocupada: tenta de novo, como uma pessoa faria
    for _ in range(4):
        p.get_by_role("button", name="Perguntar").click()
        resposta = p.locator(seletor_resposta)
        aviso = p.get_by_text("A inteligência artificial está muito ocupada")
        resposta.or_(aviso).first.wait_for(timeout=90000)
        if resposta.first.is_visible():
            return
        time.sleep(20)
    raise RuntimeError("A IA não respondeu; tente gravar mais tarde")


def cena_pergunta(p):
    p.goto(SITE, wait_until="networkidle")
    pausa(2)
    perguntar(p, "Quantos dias de férias eu tenho direito?", ".vitrine-resposta .resposta-texto")
    pausa(4)
    p.locator(".vitrine-resposta").get_by_text("Ver na cartilha").first.hover()
    pausa(3)


def cena_saber_mais(p):
    cena_pergunta(p)
    p.locator(".vitrine-resposta").get_by_role("button", name="Sim", exact=True).click()
    pausa(2)
    p.locator("#saiba-nome").press_sequentially("Maria", delay=90)
    p.locator("#saiba-email").press_sequentially("maria@example.com", delay=70)
    pausa(1)
    p.locator(".modal input[type=checkbox]").check()
    pausa(1)
    # O botão fica liberado; o envio não é feito para não mandar e-mails de verdade
    p.get_by_role("button", name="Receber por e-mail").hover()
    pausa(3)


def cena_painel(p):
    p.goto(SITE + "/entrar", wait_until="networkidle")
    pausa(1)
    p.locator("#entrar-email").press_sequentially(ENV["DEMO_CURADOR_LOGIN"], delay=50)
    p.locator("#entrar-senha").fill(ENV["DEMO_CURADOR_SENHA"])
    p.get_by_role("button", name="Entrar", exact=True).last.click()
    p.wait_for_url("**/painel/**")
    p.locator(".indicador").first.wait_for()
    pausa(3)
    p.mouse.wheel(0, 500)
    pausa(2)
    for caminho, espera in (("base", ".item-trecho"), ("sinonimos", ".tabela"), ("materiais", ".grupo-materiais"), ("atualizacoes", "h1"), ("relatorios", "h1")):
        p.get_by_role("navigation").get_by_role("link").filter(has_text={
            "base": "Base de conhecimento", "sinonimos": "Sinônimos", "materiais": "Sites e vídeos",
            "atualizacoes": "Atualizações", "relatorios": "Relatório",
        }[caminho]).click()
        p.locator(espera).first.wait_for()
        pausa(3)


def cena_api(p):
    p.goto(SITE + "/api/docs", wait_until="networkidle")
    p.get_by_text("Fazer uma pergunta").first.wait_for()
    pausa(2)
    p.get_by_text("Fazer uma pergunta").first.click()
    pausa(4)


def cena_vertical(p):
    p.goto(SITE, wait_until="networkidle")
    pausa(1.5)
    perguntar(p, "Fui demitido sem justa causa. O que eu recebo?", ".cartao-resposta .resposta-texto")
    pausa(2)
    p.locator(".cartao-resposta").scroll_into_view_if_needed()
    for _ in range(6):
        p.mouse.wheel(0, 250)
        pausa(1)
    pausa(2)


def cena_fora_da_cartilha(p):
    p.goto(SITE, wait_until="networkidle")
    pausa(1.5)
    perguntar(p, "Qual é a capital da França?", ".vitrine-resposta .resposta-texto")
    pausa(4)


CENAS = {
    "01": ("01-pergunta-e-resposta", cena_pergunta, HORIZONTAL),
    "02": ("02-saber-mais", cena_saber_mais, HORIZONTAL),
    "03": ("03-painel-da-equipe", cena_painel, HORIZONTAL),
    "04": ("04-documentacao-api", cena_api, HORIZONTAL),
    "05": ("05-vertical-instagram", cena_vertical, VERTICAL),
    "06": ("06-fora-da-cartilha", cena_fora_da_cartilha, HORIZONTAL),
}


def converter_para_mp4(webm, mp4, tamanho):
    """O Playwright grava em WebM; o MP4 (H.264) abre em qualquer editor de vídeo."""
    largura, altura = (1920, 1080) if tamanho == HORIZONTAL else (1080, 1920)
    subprocess.run(
        [imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", "-i", str(webm),
         "-vf", f"scale={largura}:{altura}:flags=lanczos", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", str(mp4)],
        check=True,
    )


def main():
    escolhidas = sys.argv[1:] or list(CENAS)
    PASTA.mkdir(parents=True, exist_ok=True)
    temporaria = PASTA / "_webm"
    with sync_playwright() as pw:
        navegador = pw.chromium.launch(channel="msedge")
        for chave in escolhidas:
            nome, cena, tamanho = CENAS[chave]
            contexto = navegador.new_context(
                viewport=tamanho, device_scale_factor=2, locale="pt-BR", record_video_dir=str(temporaria), record_video_size=tamanho
            )
            pagina = contexto.new_page()
            pagina.set_default_timeout(30000)
            print("gravando:", nome, flush=True)
            cena(pagina)
            contexto.close()
            converter_para_mp4(Path(pagina.video.path()), PASTA / f"{nome}.mp4", tamanho)
            print("  salvo:", PASTA / f"{nome}.mp4", flush=True)
        navegador.close()
    shutil.rmtree(temporaria, ignore_errors=True)


if __name__ == "__main__":
    main()

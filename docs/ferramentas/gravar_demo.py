"""Grava a demonstração real do sistema publicado, em alta qualidade, para o vídeo horizontal.

Usa a captura de tela do próprio navegador (Chrome DevTools "screencast"), quadro a quadro, com
um cursor visível desenhado na página e digitação natural. Cada trecho vira um MP4 em
docs/apresentacao/gravacoes/demo/ e as marcas de tempo de cada ação (digitou, clicou, a resposta
chegou...) vão para demo/marcas.js, usadas pela animação para encaixar a gravação na narração.

Não envia e-mails: no "Saber mais" o formulário é preenchido, mas não é enviado.
Faz 2 perguntas reais à IA. Usa as contas de demonstração do backend/.env.

Uso (na raiz do projeto):
    backend\\.venv\\Scripts\\python docs\\ferramentas\\gravar_demo.py            # todos os trechos
    backend\\.venv\\Scripts\\python docs\\ferramentas\\gravar_demo.py curador     # só alguns
"""

import base64
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

import imageio_ffmpeg
from dotenv import dotenv_values
from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parents[2]
PASTA = RAIZ / "docs" / "apresentacao" / "gravacoes" / "demo"
SITE = "https://oraculo-direitos-trabalhistas-8na.vercel.app"
ENV = dotenv_values(RAIZ / "backend" / ".env")
PERGUNTA_MARIA = "O patrão me mandou embora sem justa causa. O que eu recebo?"
PERGUNTA_FORA = "Qual é a capital da França?"
CAMPO = "Ex.: Quantos dias de férias eu tenho direito?"

# Cursor desenhado na página (a captura do navegador não mostra o cursor do sistema)
CURSOR = """
(() => {
  const iniciar = () => {
    if (document.getElementById('__cursor')) return;
    const c = document.createElement('div');
    c.id = '__cursor';
    c.innerHTML = '<svg viewBox="0 0 24 24" width="26" height="26"><path d="M4 2l15 11-6.5 1.2L9.4 21z" fill="#111" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>';
    Object.assign(c.style, { position: 'fixed', left: '0px', top: '0px', zIndex: 2147483647, pointerEvents: 'none',
      filter: 'drop-shadow(0 2px 3px rgba(0,0,0,.35))', transition: 'transform .08s' });
    document.documentElement.appendChild(c);
    addEventListener('mousemove', (e) => { c.style.left = e.clientX - 3 + 'px'; c.style.top = e.clientY - 2 + 'px'; }, true);
    addEventListener('mousedown', (e) => {
      c.style.transform = 'scale(.82)';
      const r = document.createElement('div');
      Object.assign(r.style, { position: 'fixed', left: e.clientX - 22 + 'px', top: e.clientY - 22 + 'px', width: '44px', height: '44px',
        borderRadius: '50%', border: '3px solid #e8b20f', zIndex: 2147483646, pointerEvents: 'none', transition: 'all .5s ease-out' });
      document.documentElement.appendChild(r);
      requestAnimationFrame(() => { r.style.transform = 'scale(1.6)'; r.style.opacity = '0'; });
      setTimeout(() => r.remove(), 600);
    }, true);
    addEventListener('mouseup', () => { c.style.transform = 'scale(1)'; }, true);
  };
  if (document.readyState === 'loading') addEventListener('DOMContentLoaded', iniciar); else iniciar();
})();
"""


class Gravador:
    """Captura os quadros enviados pelo navegador e monta um MP4 por trecho."""

    def __init__(self, pagina, nome):
        self.pagina, self.nome = pagina, nome
        self.quadros, self.marcas = [], {}
        self.cdp = pagina.context.new_cdp_session(pagina)
        self.cdp.on("Page.screencastFrame", self._quadro)

    def _quadro(self, evento):
        self.quadros.append((evento["metadata"]["timestamp"], base64.b64decode(evento["data"])))
        self.cdp.send("Page.screencastFrameAck", {"sessionId": evento["sessionId"]})

    def iniciar(self):
        self.inicio = time.time()
        self.cdp.send("Page.startScreencast", {"format": "jpeg", "quality": 92, "everyNthFrame": 1})

    def marca(self, nome):
        self.marcas[nome] = round(time.time() - self.inicio, 2)
        print(f"    {self.nome}: {nome} em {self.marcas[nome]} s", flush=True)

    def parar(self):
        time.sleep(0.4)
        self.cdp.send("Page.stopScreencast")
        time.sleep(0.3)
        self.marcas["fim"] = round(time.time() - self.inicio, 2)
        pasta = PASTA / f"_{self.nome}"
        shutil.rmtree(pasta, ignore_errors=True)
        pasta.mkdir(parents=True)
        lista = []
        # O vídeo começa no primeiro quadro, que chega um pouco depois do início: alinha as marcas a ele
        # (o "timestamp" do navegador está no mesmo relógio de time.time(), em segundos desde 1970)
        atraso = self.quadros[0][0] - self.inicio
        if 0 <= atraso < 5:
            self.marcas = {nome: round(valor - atraso, 2) for nome, valor in self.marcas.items()}
        for i, (instante, dados) in enumerate(self.quadros):
            arquivo = pasta / f"{i:05d}.jpg"
            arquivo.write_bytes(dados)
            proximo = self.quadros[i + 1][0] if i + 1 < len(self.quadros) else instante + 0.5
            lista.append(f"file '{arquivo.as_posix()}'\nduration {max(proximo - instante, 0.001):.4f}\n")
        lista.append(f"file '{(pasta / f'{len(self.quadros) - 1:05d}.jpg').as_posix()}'\n")
        (pasta / "lista.txt").write_text("".join(lista), encoding="utf-8")
        destino = PASTA / f"{self.nome}.mp4"
        subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(pasta / "lista.txt"),
                        "-vf", "fps=30,scale=trunc(iw/2)*2:trunc(ih/2)*2:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "slow", "-crf", "16",
                        "-g", "15", "-movflags", "+faststart", str(destino)], check=True)
        shutil.rmtree(pasta, ignore_errors=True)
        print(f"  salvo: {destino.name} ({len(self.quadros)} quadros)", flush=True)
        return self.marcas


def mover(p, alvo, passos=28):
    caixa = alvo.bounding_box()
    p.mouse.move(caixa["x"] + caixa["width"] / 2, caixa["y"] + caixa["height"] / 2, steps=passos)
    time.sleep(0.15)


def clicar(p, alvo, passos=28):
    mover(p, alvo, passos)
    p.mouse.down()
    time.sleep(0.08)
    p.mouse.up()


def esperar_resposta(p, timeout=90):
    """Espera a resposta da IA; se estiver ocupada, tenta de novo como uma pessoa faria."""
    painel = p.locator(".vitrine-resposta .resposta-texto").first
    aviso = p.get_by_text("A inteligência artificial está muito ocupada")
    for _ in range(4):
        painel.or_(aviso).first.wait_for(timeout=timeout * 1000)
        if painel.is_visible():
            return True
        time.sleep(15)
        p.get_by_role("button", name="Perguntar").click()
    return False


def trecho_consulta(navegador):
    contexto = navegador.new_context(viewport={"width": 1366, "height": 800}, device_scale_factor=1.5, locale="pt-BR")
    contexto.add_init_script(CURSOR)
    p = contexto.new_page()
    p.goto(SITE, wait_until="networkidle")
    p.mouse.move(1100, 700)
    marcas = {}

    g = Gravador(p, "consulta")
    g.iniciar()
    time.sleep(1.2)
    campo = p.get_by_placeholder(CAMPO)
    clicar(p, campo)
    g.marca("digita")
    p.keyboard.type(PERGUNTA_MARIA, delay=55)
    g.marca("digitou")
    time.sleep(0.4)
    clicar(p, p.get_by_role("button", name="Perguntar"))
    g.marca("perguntou")
    esperar_resposta(p)
    g.marca("resposta")
    time.sleep(2.0)
    p.mouse.move(1000, 640, steps=20)
    time.sleep(3.5)
    ver = p.locator(".vitrine-resposta").get_by_text("Ver na cartilha").first
    mover(p, ver)
    g.marca("fonte")
    time.sleep(3.0)
    marcas["consulta"] = g.parar()

    g = Gravador(p, "saber_mais")
    g.iniciar()
    time.sleep(0.8)
    clicar(p, p.locator(".vitrine-resposta").get_by_role("button", name="Sim", exact=True))
    g.marca("sim")
    time.sleep(1.2)
    clicar(p, p.locator("#saiba-nome"), 20)
    p.keyboard.type("Maria", delay=90)
    clicar(p, p.locator("#saiba-email"), 18)
    p.keyboard.type("maria@example.com", delay=55)
    g.marca("preencheu")
    clicar(p, p.locator(".modal input[type=checkbox]"), 18)
    g.marca("autorizou")
    time.sleep(0.6)
    mover(p, p.get_by_role("button", name="Receber por e-mail"))
    g.marca("botao")
    time.sleep(2.0)  # não envia: nada de e-mail de verdade na gravação
    marcas["saber_mais"] = g.parar()
    p.keyboard.press("Escape")

    p.goto(SITE, wait_until="networkidle")
    p.mouse.move(1100, 700)
    g = Gravador(p, "fora")
    g.iniciar()
    time.sleep(0.8)
    clicar(p, p.get_by_placeholder(CAMPO))
    g.marca("digita")
    p.keyboard.type(PERGUNTA_FORA, delay=60)
    time.sleep(0.3)
    clicar(p, p.get_by_role("button", name="Perguntar"))
    g.marca("perguntou")
    esperar_resposta(p)
    g.marca("resposta")
    time.sleep(4.0)
    marcas["fora"] = g.parar()
    contexto.close()
    return marcas


def entrar(p, perfil):
    p.goto(SITE + "/entrar", wait_until="networkidle")
    p.fill("#entrar-email", ENV[f"DEMO_{perfil}_LOGIN"])
    p.fill("#entrar-senha", ENV[f"DEMO_{perfil}_SENHA"])
    p.get_by_role("button", name="Entrar", exact=True).last.click()
    p.wait_for_url("**/painel/**")
    p.wait_for_load_state("networkidle")


def rolar(p, total, passos=12, pausa=0.08):
    for _ in range(passos):
        p.mouse.wheel(0, total / passos)
        time.sleep(pausa)


def trecho_painel(navegador):
    contexto = navegador.new_context(viewport={"width": 1366, "height": 800}, device_scale_factor=1.5, locale="pt-BR")
    contexto.add_init_script(CURSOR)
    p = contexto.new_page()
    marcas = {}

    entrar(p, "USUARIO")
    p.goto(SITE + "/painel/temas", wait_until="networkidle")
    p.mouse.move(900, 400)
    g = Gravador(p, "usuario")
    g.iniciar()
    time.sleep(1.5)
    rolar(p, 500, 20, 0.1)
    time.sleep(2.5)
    marcas["usuario"] = g.parar()
    p.get_by_role("button", name="Sair").click()
    p.wait_for_url("**/entrar")

    entrar(p, "CURADOR")
    p.goto(SITE + "/painel/dashboard", wait_until="networkidle")
    p.locator(".indicador").first.wait_for()
    p.mouse.move(900, 400)
    g = Gravador(p, "curador")
    g.iniciar()
    time.sleep(2.0)
    rolar(p, 900, 24, 0.09)
    g.marca("sem_resposta")
    time.sleep(1.5)
    incluir = p.get_by_role("link", name="Incluir na base").or_(p.get_by_role("button", name="Incluir na base")).first
    clicar(p, incluir)
    p.wait_for_load_state("networkidle")
    g.marca("incluir")
    time.sleep(2.5)
    for rotulo, marca in (("Base de conhecimento", "base"), ("Sinônimos da busca", "sinonimos"), ("Sites e vídeos", "materiais"),
                          ("Atualizações", "atualizacoes"), ("Relatório de perguntas", "relatorios")):
        clicar(p, p.get_by_role("navigation").get_by_role("link", name=rotulo).first, 22)
        p.wait_for_load_state("networkidle")
        g.marca(marca)
        if marca == "sinonimos":
            clicar(p, p.get_by_placeholder("Ex.: demitido"), 18)
            p.keyboard.type("patrao", delay=80)
            time.sleep(1.2)
        time.sleep(1.4)
    p.goto(SITE + "/painel/historico", wait_until="networkidle")
    g.marca("historico")
    time.sleep(2.5)
    marcas["curador"] = g.parar()
    contexto.close()
    return marcas


def trecho_celular(navegador):
    contexto = navegador.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=3, is_mobile=True, has_touch=True, locale="pt-BR")
    p = contexto.new_page()
    p.goto(SITE, wait_until="networkidle")
    g = Gravador(p, "celular")
    g.iniciar()
    time.sleep(1.2)
    for _ in range(3):
        p.evaluate("window.scrollBy({top: 300, behavior: 'smooth'})")
        time.sleep(1.0)
    time.sleep(1.0)
    marcas = {"celular": g.parar()}
    contexto.close()
    return marcas


def trecho_api(navegador):
    contexto = navegador.new_context(viewport={"width": 1366, "height": 800}, device_scale_factor=1.5, locale="pt-BR")
    contexto.add_init_script(CURSOR)
    p = contexto.new_page()
    p.goto(SITE + "/api/docs", wait_until="networkidle")
    p.get_by_text("Fazer uma pergunta").first.wait_for()
    p.mouse.move(900, 300)
    g = Gravador(p, "api")
    g.iniciar()
    time.sleep(1.0)
    clicar(p, p.get_by_text("Fazer uma pergunta").first)
    time.sleep(1.2)
    rolar(p, 400, 14, 0.08)
    time.sleep(1.5)
    marcas = {"api": g.parar()}
    contexto.close()
    return marcas


TRECHOS = {"consulta": trecho_consulta, "painel": trecho_painel, "celular": trecho_celular, "api": trecho_api}


def main():
    PASTA.mkdir(parents=True, exist_ok=True)
    escolhidos = sys.argv[1:] or list(TRECHOS)
    arquivo_marcas = PASTA / "marcas.json"
    marcas = json.loads(arquivo_marcas.read_text(encoding="utf-8")) if arquivo_marcas.exists() else {}
    with sync_playwright() as pw:
        navegador = pw.chromium.launch(channel="msedge")
        for nome in escolhidos:
            print("gravando:", nome, flush=True)
            marcas.update(TRECHOS[nome](navegador))
        navegador.close()
    arquivo_marcas.write_text(json.dumps(marcas, ensure_ascii=False, indent=1), encoding="utf-8")
    (PASTA / "marcas.js").write_text("window.MARCAS = " + json.dumps(marcas, ensure_ascii=False) + ";\n", encoding="utf-8")
    print("Marcas em", PASTA / "marcas.js")


if __name__ == "__main__":
    main()

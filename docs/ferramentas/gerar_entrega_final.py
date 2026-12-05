"""Gera o PDF da Entrega Final (para o Teams), no mesmo estilo do relatório das Sprints.

Converte docs/entrega-final.md, com capa e rodapé, e salva em docs/entrega/.
Os links do repositório viram links do GitHub, clicáveis no PDF.

Uso (na raiz do projeto):
    backend\\.venv\\Scripts\\python docs\\ferramentas\\gerar_entrega_final.py
"""

import tempfile
from pathlib import Path

import fitz
from playwright.sync_api import sync_playwright

import gerar_relatorio as relatorio

DOCS = relatorio.DOCS
ORIGEM = DOCS / "entrega-final.md"
SAIDA = DOCS / "entrega" / "Oráculo dos Direitos Trabalhistas - 8NA - Entrega Final.pdf"
RODAPE = ["Fábrica de Software", "Oráculo dos Direitos Trabalhistas", "Kaleido Void Studios · 8NA"]
CSS_EXTRA = "h1.capitulo { page-break-before: avoid; } h2 { margin-top: 6mm; } table { font-size: 9.5pt; }"


def montar_html(pasta):
    texto = ORIGEM.read_text(encoding="utf-8")
    titulo = texto.splitlines()[0].removeprefix("# ").strip()
    corpo = relatorio.converter("\n".join(texto.splitlines()[1:]), ORIGEM, pasta)
    logo = (relatorio.FERRAMENTAS / "logo-cabecalho.png").as_uri()
    return f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><title>Oráculo dos Direitos Trabalhistas - Entrega Final</title>
<link href="https://fonts.googleapis.com/css2?family=PT+Sans:wght@400;700&family=PT+Serif:ital,wght@0,400;0,700;1,400&display=block" rel="stylesheet">
<style>{relatorio.CSS}{CSS_EXTRA}</style></head><body>
<section class="capa">
  <img class="logo" src="{logo}" alt="">
  <div class="curso">Ciência da Computação 8NA</div>
  <h1 class="titulo">Oráculo dos Direitos<br>Trabalhistas</h1>
  <div class="subtitulo">{titulo}</div>
  <table class="creditos"><tr><td>Apresentado para</td><td>Pryscilla de Barros Gonçalves e Antenor Parnaíba</td></tr>
  <tr><td>Preparado pela equipe</td><td>Kaleido Void Studios: Pedro Henrique Tenório Leal e Gerson Martinho Mesquita Neto</td></tr></table>
</section>
<section><h1 class="capitulo">{titulo}</h1>{corpo}</section>
</body></html>"""


def main():
    SAIDA.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as temporaria:
        pasta = Path(temporaria)
        arquivo = pasta / "entrega.html"
        arquivo.write_text(montar_html(pasta), encoding="utf-8")
        rascunho = pasta / "entrega.pdf"
        with sync_playwright() as p:
            navegador = p.chromium.launch(channel="msedge")
            pagina = navegador.new_page()
            pagina.goto(arquivo.as_uri(), wait_until="networkidle")
            pagina.evaluate("document.fonts.ready")
            pagina.pdf(path=str(rascunho), format="A4", print_background=True, prefer_css_page_size=True)
            navegador.close()
        documento = fitz.open(rascunho)
        cinza = (0.67, 0.67, 0.67)
        for i in range(1, documento.page_count):
            folha = documento[i]
            largura, altura = folha.rect.width, folha.rect.height
            for linha, texto in enumerate(RODAPE):
                tamanho = fitz.get_text_length(texto, fontname="Times-Bold", fontsize=7.5)
                folha.insert_text((largura - 57 - tamanho, altura - 46 + linha * 9.5), texto, fontname="Times-Bold", fontsize=7.5, color=cinza)
            folha.insert_text((57, altura - 27), str(i), fontname="Times-Roman", fontsize=9, color=cinza)
        documento.save(SAIDA, garbage=4, deflate=True)
        documento.close()
    print("Gerado:", SAIDA, f"({fitz.open(SAIDA).page_count} páginas)")


if __name__ == "__main__":
    main()

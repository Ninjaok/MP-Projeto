"""Gera o relatório do TP3 em HTML e PDF a partir do notebook já executado (não volta a correr o código).

Uso, na raiz do projeto: python scripts/exportar_relatorio.py [pasta de saída, por omissão docs/tp3]
Precisa de `pip install nbconvert pymupdf` e do Google Chrome (usado sem janela para fazer o PDF).

O relatório não mostra o código, que fica no notebook: só o texto e os resultados.
- As células com as etiquetas "capa" e "indice" ficam cada uma na sua página; a capa não leva número.
- Cada título "##" (as entradas a negrito do índice) começa numa página nova.
- O índice leva a página de cada entrada: o PDF é feito, lê-se onde ficou cada título e volta a ser feito.
- Na 2ª Parte, onde o notebook junta vários gráficos numa figura, entram os de figures/parte2, um por série.
- Com a etiqueta "sem-saida" não aparece o que a célula escreve (versões das bibliotecas, df.info()).
- Com a etiqueta "pagina-deitada", o PDF põe essa célula sozinha numa página A4 deitada (figuras muito largas).
"""
import base64
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import fitz  # PyMuPDF
import nbformat
from bs4 import BeautifulSoup
from nbconvert import HTMLExporter
from traitlets.config import Config

RAIZ = Path(__file__).resolve().parent.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# 2ª Parte: id da célula do notebook -> figuras de figures/parte2 (as mesmas do README, feitas por
# scripts/gerar_figuras.py com as contas do notebook) que substituem a figura dessa célula
SEPARADAS = {
    "2f269a2f": ["ponto3/dia_semana", "ponto3/mes"],
    "1d97ed17": [f"ponto3/outliers_{v}" for v in ("pressao", "pm10", "pm25", "humidade", "vento")],
    "23f43d01": ["ponto4/cronograma_completo", "ponto4/cronograma_2015"],
    "4629176f": ["ponto4/correlograma_49", "ponto4/correlograma_730"],
    "62934b9c": ["ponto4/sazonal", "ponto4/variancia_movel"],
    "e7ec49db": [f"ponto6/classica_{p}" for p in ("admissoes", "tendencia", "sazonalidade", "residuo")],
    "9746f266": [f"ponto6/stl_{p}" for p in ("admissoes", "tendencia", "sazonalidade", "residuo")],
    "df29000b": [f"ponto6/mstl_{p}" for p in ("admissoes", "tendencia", "sazonal_semanal", "sazonal_anual", "residuo")],
    "91f20e8a": ["ponto7/residuos_decomposicoes"],
    "e1fd421c": ["ponto7/outliers_stl"],
}

# Impressão em A4, em Arial: texto 12 pt, título 16, secções (##) 14, subsecções (###) 12, sub-subsecções (####) 11,
# referências 11 e número de página 10. Só há letra menor onde os 12 pt não cabem na folha (ver AJUSTE).
ESTILO = """<style>@page { size: A4; margin: 14mm 12mm 16mm;
  @bottom-center { content: counter(page); font: 10pt Arial, Helvetica, sans-serif; } }
@page deitada { size: A4 landscape; margin: 8mm 8mm 12mm; }
@page capa { margin: 14mm 12mm; @bottom-center { content: none; } }
:root { --jp-content-font-family: Arial, Helvetica, sans-serif; --jp-ui-font-family: Arial, Helvetica, sans-serif;
  --jp-content-font-size1: 12pt; --jp-ui-font-size1: 12pt; --jp-code-font-size: 12pt; --jp-content-line-height: 1.45; }
@media screen { html body { width: 186mm; margin: 0 auto !important; } }
body { padding: 0 !important; }
.jp-InputPrompt, .jp-OutputPrompt { display: none !important; }
.jp-OutputArea-output, .jp-RenderedHTMLCommon, .jp-OutputArea, .jp-OutputArea-child, .jp-Cell { overflow: visible !important; }
.jp-RenderedHTMLCommon { font-family: Arial, Helvetica, sans-serif !important; font-size: 12pt !important; }
.jp-RenderedHTMLCommon h1, .jp-RenderedHTMLCommon h2, .jp-RenderedHTMLCommon h3, .jp-RenderedHTMLCommon h4 {
  font-family: Arial, Helvetica, sans-serif !important; font-weight: bold !important; break-after: avoid; }
.jp-RenderedHTMLCommon h1 { font-size: 16pt !important; }
.jp-RenderedHTMLCommon h2 { font-size: 14pt !important; }
.jp-RenderedHTMLCommon h3 { font-size: 12pt !important; }
.jp-RenderedHTMLCommon h4 { font-size: 11pt !important; }
/* nas células de texto, a etiqueta fica no próprio bloco de texto */
.jp-RenderedHTMLCommon.celltag_referencias { font-size: 11pt !important; }
.jp-RenderedHTMLCommon code { font-size: 1em !important; }
.jp-RenderedHTMLCommon table { table-layout: auto !important; }
.jp-RenderedHTMLCommon td, .jp-RenderedHTMLCommon th { padding: 2px 5px !important; }
.jp-OutputArea-output td, .jp-OutputArea-output tbody th { white-space: nowrap !important; }
table[data-larga] th { white-space: normal !important; }
table[data-larga] td, table[data-larga] th { padding: 1px 3px !important; }
img { max-width: 100% !important; height: auto !important; }
pre, .highlight pre, .jp-RenderedText pre { white-space: pre-wrap !important; word-break: break-word; }
@media print { .celltag_capa { page: capa; }
  .celltag_pagina-deitada { page: deitada; break-before: page; break-after: page; }
  .celltag_pagina-deitada img { max-height: 184mm !important; width: auto !important; margin: 0 auto !important; }
  .celltag_capa, .celltag_indice { break-after: page; }
  /* cada entrada a negrito do índice (os títulos ##) começa numa página nova */
  .jp-RenderedMarkdown:not(.celltag_capa):not(.celltag_indice) h2 { break-before: page; }
  img, table, tr, .MathJax_Display, .MJXc-display { break-inside: avoid; } }
/* comandos escritos no texto ("Como Executar o Projeto") dentro de um quadro */
.jp-RenderedMarkdown pre { border: 1px solid #c4cad3 !important; border-radius: 6px; background: #f6f8fa !important;
  padding: 8px 12px !important; margin: 2mm 0 4mm !important; break-inside: avoid; }
/* índice: título, pontos e número da página */
.celltag_indice ul { list-style: none !important; margin: 0 !important; padding: 0 !important; }
.celltag_indice ul ul { padding-left: 7mm !important; }
.celltag_indice li { margin: 0.8mm 0 !important; }
.celltag_indice .entrada { display: flex; align-items: last baseline; }
.celltag_indice > ul > li > .entrada { font-weight: bold; margin-top: 2.5mm; }
.celltag_indice .guia { flex: 1; min-width: 8mm; margin: 0 2mm; border-bottom: 1.5px dotted #777; }
.celltag_indice .pagina { min-width: 7mm; text-align: right; }
/* capa: título e subtítulo juntos no topo, logótipo ao centro da folha e, ao fundo, dados e autores entre duas linhas */
.celltag_capa h1, .celltag_capa h2 { text-align: center !important; margin: 0 !important; }
.celltag_capa h2 { margin-top: 3mm !important; }
.celltag_capa hr { border: 0; border-top: 1px solid #bbb; height: 0; margin: 0; background: none; }
.celltag_capa td { white-space: nowrap !important; }
.celltag_capa td:first-child { width: 1%; text-align: left !important; }
.celltag_capa td + td { text-align: center !important; vertical-align: middle !important; }
@media print {   /* o logótipo e o rodapé ficam presos à folha */
  .celltag_capa img { position: absolute; top: 50%; left: 5%; width: 90% !important; margin: 0 !important;
    transform: translateY(-50%); }
  .celltag_capa .rodape { position: absolute; bottom: 0; left: 0; right: 0; margin: 0 !important; }
  .celltag_capa table { width: 100% !important; margin: 5mm 0 !important; }
  .celltag_capa td { line-height: 1.6 !important; padding: 0 !important; background: #fff !important; } }</style>"""

# Nada pode passar da margem (o Chrome encolheria a página toda): as tabelas, o texto impresso em colunas e as
# fórmulas que não cabem em 12 pt descem só o necessário.
AJUSTE = r"""<script>
(function () {
  function ajustar() {
    document.querySelectorAll('table').forEach(function (tabela) {
      if (tabela.closest('.celltag_capa')) return;
      var caixa = tabela.parentElement, pt = 12;
      tabela.style.setProperty('font-size', pt + 'pt', 'important');
      while (tabela.offsetWidth > caixa.clientWidth + 1 && pt > 6) {
        pt -= 0.25; tabela.style.setProperty('font-size', pt + 'pt', 'important');
      }
    });
    document.querySelectorAll('.jp-RenderedText pre').forEach(function (bloco) {
      var linhas = bloco.textContent.split('\n').filter(function (l) { return /\S {2,}\S/.test(l); });
      var maior = Math.max.apply(null, [0].concat(linhas.map(function (l) { return l.trimEnd().length; })));
      if (linhas.length < 3) return;                        // frases e listas: passam para a linha seguinte
      var pt = Math.floor((bloco.clientWidth - 4) / (maior * 0.6023) * 0.75 * 4) / 4;
      bloco.style.setProperty('font-size', Math.max(7, Math.min(12, pt)) + 'pt', 'important');
    });
    document.querySelectorAll('.MJXc-display').forEach(function (linha) {
      var formula = linha.firstElementChild;
      linha.style.fontSize = '';
      if (formula && formula.offsetWidth > linha.clientWidth) {
        linha.style.fontSize = Math.floor(100 * linha.clientWidth / formula.offsetWidth) - 1 + '%';
      }
    });
  }
  window.addEventListener('load', function () {
    ajustar();
    if (window.MathJax && MathJax.Hub) MathJax.Hub.Queue(ajustar);
  });
})();
</script>"""


def so_o_estado_final(celulas):
    """As barras de progresso reescrevem a mesma linha com "\\r"; no relatório fica só a última."""
    for celula in celulas:
        if celula.cell_type != "code":
            continue
        juntas = []
        for saida in celula.outputs:
            if juntas and saida.output_type == "stream" and juntas[-1].get("name") == saida.name:
                juntas[-1].text += saida.text
            else:
                juntas.append(saida)
        for saida in juntas:
            if saida.output_type == "stream":
                saida.text = re.sub(r"[^\n]*\r(?=[^\n])", "", saida.text)
        celula.outputs = juntas


def separar_figuras(celulas):
    """Troca cada figura conjunta da 2ª Parte pelas figuras separadas de figures/parte2."""
    feitas = set()
    for celula in celulas:
        nomes = SEPARADAS.get(celula.get("id"))
        if not nomes:
            continue
        posicao, = [k for k, saida in enumerate(celula.outputs) if "image/png" in saida.get("data", {})]
        celula.outputs[posicao:posicao + 1] = [
            nbformat.v4.new_output("display_data", data={"image/png": base64.b64encode(
                (RAIZ / "figures" / "parte2" / f"{nome}.png").read_bytes()).decode()})
            for nome in nomes]
        feitas.add(celula.get("id"))
    assert feitas == set(SEPARADAS), f"células que já não existem no notebook: {set(SEPARADAS) - feitas}"


def virar_tabela_dos_dados(m):
    """As primeiras linhas dos dados têm 15 colunas: viradas (uma variável por linha) cabem em 12 pt."""
    linhas = [[c.decode_contents().strip() for c in tr.find_all(["th", "td"])]
              for tr in BeautifulSoup(m.group(0), "html.parser").find_all("tr")]
    if not linhas or "date" not in linhas[0] or len(linhas) > 7:
        return m.group(0)
    (_, *indices), *resto = zip(*linhas)
    celulas = lambda nome, valores, tag: f"<tr><th>{nome}</th>" + "".join(f"<{tag}>{v}</{tag}>" for v in valores) + "</tr>"
    return ('<table border="1" class="dataframe"><thead>' + celulas("", indices, "th") + "</thead><tbody>"
            + "".join(celulas(nome, valores, "td") for nome, *valores in resto) + "</tbody></table>")


def marcar_tabela_larga(m):
    """Tabelas com muitas colunas levam cabeçalhos que partem a seguir a cada "_"."""
    tabela = m.group(0)
    primeira = re.search(r"<tr\b.*?</tr>", tabela, re.S)
    if not primeira or len(re.findall(r"<t[hd]\b", primeira.group(0))) < 10:
        return tabela
    tabela = re.sub(r"(<th\b[^>]*>)([^<]*)(</th>)", lambda h: h[1] + h[2].replace("_", "_<wbr>") + h[3], tabela)
    return tabela.replace("<table", '<table data-larga="1"', 1)


def numerar_indice(html, paginas):
    """No índice, cada entrada fica com pontos até ao número da página (0 enquanto não se sabe)."""
    inicio = re.search(r'class="[^"]*celltag_indice[^"]*"', html).end()     # o bloco, não a regra de CSS
    fim = html.index('class="jp-Cell ', inicio)
    indice = re.sub(
        r'<a href="#([^"]+)">(.*?)</a>',
        lambda m: (f'<span class="entrada"><a href="#{m[1]}">{m[2]}</a><span class="guia"></span>'
                   f'<span class="pagina">{paginas.get(m[1], 0)}</span></span>'),
        html[inicio:fim], flags=re.S)
    return html[:inicio] + indice + html[fim:]


def paginas_do_pdf(caminho_pdf):
    """Página (a contar de 1) para onde aponta cada ligação interna das primeiras páginas, onde está o índice."""
    destinos = {}
    with fitz.open(caminho_pdf) as pdf:
        for pagina in list(pdf)[1:4]:
            for ligacao in pagina.get_links():
                if ligacao.get("nameddest"):
                    destinos.setdefault(ligacao["nameddest"], ligacao["page"] + 1)
    return destinos


def imprimir(caminho_html, caminho_pdf):
    with tempfile.TemporaryDirectory() as perfil:          # o Chrome não toca no perfil de quem o usa
        subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=60000",
                        f"--user-data-dir={perfil}", f"--print-to-pdf={caminho_pdf}", caminho_html.as_uri()],
                       check=True, capture_output=True, timeout=300)


def main():
    destino = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else RAIZ / "docs" / "tp3"
    destino.mkdir(parents=True, exist_ok=True)
    notebook = nbformat.read(RAIZ / "notebooks" / "tp3.ipynb", as_version=4)
    so_o_estado_final(notebook.cells)
    separar_figuras(notebook.cells)
    opcoes = Config({"TagRemovePreprocessor": {"enabled": True, "remove_all_outputs_tags": {"sem-saida"}}})
    html, _ = HTMLExporter(config=opcoes, embed_images=True, exclude_input=True, exclude_input_prompt=True,
                           exclude_output_prompt=True).from_notebook_node(
        notebook, resources={"metadata": {"name": "MP_TP3_G2", "path": str(RAIZ / "notebooks")}})
    html = re.sub(r"<table\b.*?</table>", virar_tabela_dos_dados, html, flags=re.S)
    html = re.sub(r"<table\b.*?</table>", marcar_tabela_larga, html, flags=re.S)
    # o MathJax partia as fórmulas dentro das células das tabelas, uma letra por linha
    html = html.replace("automatic: true", "automatic: false")
    # a âncora de cada ponto passa para o título, para o índice apontar para a página onde o título ficou
    html = re.sub(r'<p><a id="([^"]+)"></a></p>\s*<h([1-6]) id="[^"]*"', r'<h\2 id="\1"', html)
    html = html.replace("</head>", ESTILO + "\n</head>", 1)
    html = html.replace("</body>", AJUSTE + "\n</body>", 1)

    caminho_html, caminho_pdf = destino / "tp3_relatorio.html", destino / "tp3_relatorio.pdf"
    paginas = {}
    for _ in range(3):
        caminho_html.write_text(numerar_indice(html, paginas), encoding="utf-8")
        imprimir(caminho_html, caminho_pdf)
        novas = paginas_do_pdf(caminho_pdf)
        if novas == paginas:
            break
        paginas = novas
    else:
        raise SystemExit("Os números do índice não estabilizaram.")
    entradas = re.findall(r'<span class="pagina">(\d+)</span>', caminho_html.read_text(encoding="utf-8"))
    if not entradas or "0" in entradas:
        raise SystemExit(f"Há entradas do índice sem página: {entradas}")
    print(f"HTML {caminho_html.stat().st_size / 1e6:.1f} MB | PDF {caminho_pdf.stat().st_size / 1e6:.1f} MB em {destino}")


if __name__ == "__main__":
    main()

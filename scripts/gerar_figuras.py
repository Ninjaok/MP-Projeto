"""Redesenha as figuras do README: corre o código do TP3 e aplica o tema de thema.py.

Uso, na raiz do projeto: python scripts/gerar_figuras.py
Também aceita a pasta do projeto como argumento.
As validações cruzadas demoram vários minutos cada. O notebook não é alterado.
"""
import contextlib
import io
import json
import os
import pickle
import sys
import textwrap
import time
import types
from pathlib import Path

# Uma thread por processo: a validação cruzada já corre um processo por núcleo
for _variavel in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_variavel, "1")

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import re
from matplotlib.patches import Rectangle

import thema as tema

RAIZ = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
FIGURAS = RAIZ / "figures"

# Onde fica cada figura: figures/parteP/pontoN/. O ficheiro não leva o número do nome interno;
# no ponto 13, começa pelo passo a que pertence (ou por "resumo").
PASTAS = {
    "parte2/ponto3": [
        "01_boxplot_no2", "01_boxplot_pm10", "01_boxplot_pm25", "01_boxplot_temperatura_minima",
        "01_boxplot_temperatura_media", "01_boxplot_temperatura_maxima", "01_boxplot_humidade",
        "01_boxplot_pressao", "01_boxplot_vento", "01_boxplot_admissoes", "02_rosa_dos_ventos", "03_dia_semana",
        "03_mes", "03_outliers_pressao", "03_outliers_pm10", "03_outliers_pm25", "03_outliers_humidade",
        "03_outliers_vento"],
    "parte2/ponto4": [
        "04_cronograma_completo", "04_cronograma_2015", "05_correlograma_49", "05_correlograma_730", "05_sazonal",
        "05_variancia_movel"],
    "parte2/ponto6": [
        "06_classica_admissoes", "06_classica_tendencia", "06_classica_sazonalidade", "06_classica_residuo",
        "06_stl_admissoes", "06_stl_tendencia", "06_stl_sazonalidade", "06_stl_residuo", "06_mstl_admissoes",
        "06_mstl_tendencia", "06_mstl_sazonal_semanal", "06_mstl_sazonal_anual", "06_mstl_residuo"],
    "parte2/ponto7": [
        "06_residuos_decomposicoes", "06_outliers_stl"],
    "parte3/ponto8": [
        "07_treino_corrigido", "07_metodos_simples", "07_naive_intervalo"],
    "parte3/ponto9": [
        "08_alisamento_exponencial"],
    "parte3/ponto10": [
        "09_previsoes_teste", "09_hw_residuos", "09_hw_acf", "09_hw_histograma"],
    "parte4/ponto11": [
        "10_treino_serie", "10_treino_acf", "10_treino_pacf", "10_diferenciada_acf", "10_diferenciada_pacf",
        "11_sarima_residuos", "11_sarima_acf", "11_sarima_pacf", "11_sarima_qq", "12_previsoes_sarima"],
    "parte4/ponto12": [
        "13_rmse_horizonte", "13_rmse_origem", "13_rmse_ao_longo"],
    "parte5/ponto13": {
        "passo01": [
            "14_variaveis_admissoes", "14_variaveis_no2", "14_variaveis_pm10", "14_variaveis_pm25",
            "14_variaveis_temp_minima", "14_variaveis_temp_media", "14_variaveis_temp_maxima",
            "14_variaveis_humidade", "14_variaveis_pressao", "14_variaveis_vento_velocidade",
            "14_variaveis_vento_direcao"],
        "passo02": [
            "14_correlacoes"],
        "passo04": [
            "14_admissoes_semana", "14_admissoes_mes", "14_no2_semana", "14_no2_mes", "14_no2_baixo_alto",
            "14_correlacao_antes_depois"],
        "passo05": [
            "14_no2_serie", "14_no2_acf", "14_no2_dif7_serie", "14_no2_dif7_acf", "14_variaveis_fluxo"],
        "passo06": [
            "14_regressao_semana", "14_mqo_residuos", "14_mqo_acf"],
        "passo07": [
            "14_sarima_semana", "14_dia_a_dia", "14_acf_so_regressao", "14_acf_com_sarima", "14_arvore_sarima"],
        "passo08": [
            "14_erro_por_mes", "14_dia_a_dia_variaveis", "14_mudanca_variaveis", "14_erro_sarima"],
        "passo09": [
            "14_lags_aicc", "14_lags_erro"],
        "passo10": [
            "14_arvore_variaveis", "14_sem_cada_variavel"],
        "passo11": [
            "14_arvore_ordens", "14_ordens"],
        "passo12": [
            "14_feriados"],
        "passo13": [
            "14_humidade"],
        "passo14": [
            "14_lags_um_a_um"],
        "passo15": [
            "14_regressao_residuos", "14_regressao_acf", "14_regressao_histograma", "14_piores_dias"],
        "passo16": [
            "14_previsoes_regressao"],
        "resumo": [
            "14_fluxograma", "14_fluxograma_linha", "14_decisao"],
    },
    "parte5/ponto15": [
        "15_rmse_horizonte", "15_rmse_ao_longo", "15_comparacao_modelos", "15_conclusao_fluxograma",
        "15_conclusao_arvore"],
}


def _destinos():
    for pasta, conteudo in PASTAS.items():
        for passo, nomes in (conteudo.items() if isinstance(conteudo, dict) else [("", conteudo)]):
            for nome in nomes:
                yield nome, f"{pasta}/{passo + '_' if passo else ''}{nome[3:]}.png"


DESTINOS = dict(_destinos())


def caminho(nome):
    """Ficheiro da figura com este nome, dentro de figures/."""
    if nome not in DESTINOS:
        raise KeyError(f"{nome}: falta dizer em PASTAS a que parte e ponto pertence")
    destino = FIGURAS / DESTINOS[nome]
    destino.parent.mkdir(parents=True, exist_ok=True)
    return destino

# célula do notebook -> nomes das figuras que ela desenha, por ordem (as restantes não são guardadas)
CELULAS = {
    16: ["02_rosa_dos_ventos"],  # os boxplots desta célula são redesenhados em PROPRIAS
    18: ["03_dia_semana_mes"],
    20: ["03_outliers_variaveis"],
    22: ["04_cronograma"],
    23: ["05_correlograma"],
    25: ["05_sazonal_e_variancia"],
    29: ["06_decomposicao_classica"],
    30: ["06_decomposicao_stl"],
    33: ["06_decomposicao_mstl"],
    35: ["06_residuos_decomposicoes"],
    37: ["06_outliers_stl"],
    45: ["07_treino_corrigido"],
    48: ["07_metodos_simples"],
    50: ["07_naive_intervalo"],
    59: ["08_alisamento_exponencial"],
    62: ["09_previsoes_teste"],
    64: ["09_residuos_holt_winters"],
    67: ["10_acf_pacf_treino"],
    71: ["10_acf_pacf_diferenciada"],
    80: ["11_residuos_sarima"],
    82: ["12_previsoes_sarima"],
    93: ["13_validacao_cruzada", "13_rmse_ao_longo"],
}

# 5ª parte: id da célula do tp3 -> figuras
CELULAS_P5 = {
    "p13-fluxograma": ["14_fluxograma", "14_fluxograma_linha"],
    "q13-90": ["14_variaveis_" + _n for _n in ("admissoes", "no2", "pm10", "pm25", "temp_minima", "temp_media",
                                              "temp_maxima", "humidade", "pressao", "vento_velocidade",
                                              "vento_direcao")],
    "p13-variaveis-fluxo": ["14_variaveis_fluxo"],
    "p13-decisao": ["14_decisao"],
    "q13-92": ["14_correlacoes"],
    "q13-96": ["14_semana_mes"],
    "q13-98": ["14_no2_baixo_alto"],
    "q13-100": ["14_correlacao_antes_depois"],
    "q13-102": ["14_no2_estacionariedade"],
    "q13-109": ["14_regressao_semana"],
    "q13-111": ["14_mqo_residuos_painel"],
    "q13-113": ["14_sarima_semana"],
    "q13-114": ["14_dia_a_dia"],
    "q13-115": ["14_acf_comparacao"],
    "q13-arvore-sarima": ["14_arvore_sarima"],
    "q13-117": ["14_erro_por_mes"],
    "q13-118": ["14_dia_a_dia_variaveis"],
    "q13-119": ["14_mudanca_erro"],
    "q13-121": ["14_lags"],
    "q13-123": ["14_sem_cada_variavel"],
    "q13-arvore-variaveis": ["14_arvore_variaveis"],
    "q13-125": ["14_ordens"],
    "q13-arvore-ordens": ["14_arvore_ordens"],
    "q13-127": ["14_feriados"],
    "q13-129": ["14_humidade"],
    "q13-131": ["14_lags_um_a_um"],
    "q13-133": ["14_final"],
    "q13-134": ["14_piores_dias"],
    "p13-expost": ["14_previsoes_regressao"],
    "p5-cv-metricas": ["15_rmse_horizonte", "15_rmse_ao_longo"],
    "p5-resumo": ["15_comparacao_modelos"],
    "conclusao-fluxograma": ["15_conclusao_fluxograma"],
    "conclusao-arvore": ["15_conclusao_arvore"],
}

# variável -> (nome do ficheiro, título, rótulo do eixo)
BOXPLOTS = {
    "NO2": ("no2", "NO2 - Dióxido de azoto", "Dióxido de azoto (µg/m³)"),
    "PM10": ("pm10", "PM10 - Partículas grossas", "Partículas PM10 (µg/m³)"),
    "PM2.5": ("pm25", "PM2.5 - Partículas finas", "Partículas PM2.5 (µg/m³)"),
    "Minimum Temperature": ("temperatura_minima", "Temperatura mínima", "Temperatura mínima (°C)"),
    "Mean Temperature": ("temperatura_media", "Temperatura média", "Temperatura média (°C)"),
    "Maximum Temperature": ("temperatura_maxima", "Temperatura máxima", "Temperatura máxima (°C)"),
    "Relative Humidity": ("humidade", "Humidade relativa", "Humidade relativa (%)"),
    "Surface Pressure": ("pressao", "Pressão à superfície", "Pressão à superfície (hPa)"),
    "wind_speed_10m_mean": ("vento", "Velocidade do vento", "Velocidade do vento (m/s)"),
    "Hospital Admission": ("admissoes", "Admissões diárias (hospital 2)", "Admissões diárias (doentes)"),
}


def guardar_boxplots(df):
    for coluna, (nome, titulo, rotulo) in BOXPLOTS.items():
        tema.boxplot_com_distribuicao(df[coluna], tema.CORES_VARIAVEIS[coluna], titulo, rotulo,
                                      caminho(f"01_boxplot_{nome}"))
        print("guardada", f"01_boxplot_{nome}", file=sys.__stdout__, flush=True)


VERDE = tema.CORES_VARIAVEIS["Hospital Admission"]
LARANJA = "#e4572e"


def estatisticas(rotulo, v):
    return [(f"{rotulo}:", f"média {v.mean():.1f}"), ("", f"mediana {v.median():.0f}"),
            ("", f"desvio-padrão {v.std():.1f}"), ("", f"mín {v.min():.0f}"), ("", f"máx {v.max():.0f}")]


def figuras_dia_e_mes(df):
    admissoes = df["Hospital Admission"]
    conjuntos = [
        ("03_dia_semana", "Admissões por dia da semana", df["day_of_week"], range(7),
         ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"], [VERDE] * 5 + [LARANJA] * 2),
        ("03_mes", "Admissões por mês", df["date"].dt.month, range(1, 13),
         ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"], [VERDE] * 12),
    ]
    for nome, titulo, chave, valores, nomes, cores in conjuntos:
        grupos = [admissoes[chave == v] for v in valores]
        tema.boxplot_combinado(grupos, nomes, cores, titulo, "Admissões",
                               [],  # os valores estão em docs/informacoes_tecnicas.md
                               caminho(nome), media_global=admissoes.mean())
        print("guardada", nome, file=sys.__stdout__, flush=True)


def figuras_cronograma(serie, media_movel):
    for nome, titulo, dados, extra in [
        ("04_cronograma_completo", "Admissões diárias, hospital 2 (2009 a 2016)", serie, media_movel),
        ("04_cronograma_2015", "Admissões diárias, janeiro a março de 2015", serie["2015-01-01":"2015-03-31"], None),
    ]:
        figura, eixo = plt.subplots(figsize=(12, 4.5))
        eixo.plot(dados.index, dados, color=VERDE, linewidth=0.6 if extra is not None else 1.2,
                  marker=None if extra is not None else "o", markersize=3.5, label="Admissões diárias")
        if extra is not None:
            eixo.plot(extra.index, extra, color=tema.ESCURO, linewidth=1.8, label="Média móvel de 365 dias")
        eixo.set_ylabel("Admissões")
        notas = [[("média:", f"{dados.mean():.1f}"), ("mediana:", f"{dados.median():.0f}"),
                  ("desvio-padrão:", f"{dados.std():.1f}"), ("mín:", f"{dados.min():.0f}"),
                  ("máx:", f"{dados.max():.0f}"), ("N:", f"{len(dados)}")]]
        tema.terminar(figura, titulo, notas, caminho(nome), legenda_abaixo=True)
        print("guardada", nome, file=sys.__stdout__, flush=True)


def figuras_correlograma(serie, acf, plot_acf):
    r = acf(serie, nlags=730, fft=True)
    for nome, lags, marcador, escolhidos in [
        ("05_correlograma_49", 49, "o", [1, 7, 14, 21, 28, 49]),
        ("05_correlograma_730", 730, "", [7, 182, 364, 728]),
    ]:
        figura, eixo = plt.subplots(figsize=(12, 4.2))
        plot_acf(serie, lags=lags, ax=eixo, marker=marcador, color=VERDE, vlines_kwargs={"colors": VERDE})
        for linha in eixo.lines:            # a linha do zero não leva marcadores
            if list(linha.get_ydata()) == [0, 0]:
                linha.set_marker("None")
        eixo.set_xlabel("Desfasamento (dias)")
        eixo.set_ylabel("Autocorrelação")
        notas = [[(f"r({k}):", f"{r[k]:.2f}") for k in escolhidos],
                 [("faixa sombreada:", "intervalo de confiança a 95 %")]]
        tema.terminar(figura, f"Correlograma: desfasamentos até {lags} dias", notas,
                      caminho(nome))
        print("guardada", nome, file=sys.__stdout__, flush=True)


# células cujas figuras são redesenhadas de raiz, com os dados que o notebook já calculou
PROPRIAS = {
    16: lambda m: guardar_boxplots(m.df),
    18: lambda m: figuras_dia_e_mes(m.df),
    22: lambda m: figuras_cronograma(m.serie, m.mma),
    23: lambda m: figuras_correlograma(m.serie, m.acf, m.plot_acf),
    35: lambda m: figura_residuos(m),
}
SUBSTITUIDAS = {"03_dia_semana_mes", "04_cronograma", "05_correlograma",
                "06_residuos_decomposicoes"}

# ---------------------------------------------------------------------------
# Padrão comum às figuras desenhadas pelo notebook
# ---------------------------------------------------------------------------
MESES = {"Jan": "jan", "Feb": "fev", "Mar": "mar", "Apr": "abr", "May": "mai", "Jun": "jun",
         "Jul": "jul", "Aug": "ago", "Sep": "set", "Oct": "out", "Nov": "nov", "Dec": "dez"}


def meses_em_portugues(eixo):
    for menor in (False, True):
        textos = [t.get_text() for t in eixo.get_xticklabels(minor=menor)]
        novos = textos
        for ingles, portugues in MESES.items():
            novos = [re.sub(rf"\b{ingles}\b", portugues, t) for t in novos]   # só palavras inteiras
        if novos != textos:
            eixo.set_xticks(eixo.get_xticks(minor=menor), novos, minor=menor)


def legenda_por_baixo(figura, eixo):
    """Passa a legenda para baixo do eixo, a seguir aos rótulos."""
    legenda = eixo.get_legend()
    entradas, rotulos = eixo.get_legend_handles_labels()
    if not legenda or not entradas:
        return
    legenda.remove()
    figura.canvas.draw()
    area = eixo.get_window_extent()
    base = (eixo.get_tightbbox().y0 - area.y0) / area.height - 8 * figura.dpi / 72 / area.height
    colunas = min(len(rotulos), 4 if area.width / figura.dpi > 8 else 2)
    eixo.legend(entradas, rotulos, loc="upper center", bbox_to_anchor=(0.5, base), ncol=colunas,
                frameon=False, fontsize=9.5, labelcolor=tema.CINZA)


def uniformizar(figura):
    if any(eixo.name == "polar" for eixo in figura.axes):
        return
    largura, altura = figura.get_size_inches()
    figura.set_size_inches(tema.LARGURA, altura * tema.LARGURA / largura)

    for eixo in figura.axes:
        titulo = re.sub(r"^Ponto \d+: ", "", eixo.get_title()).replace("Q-Q plot", "Gráfico Q-Q")
        if titulo:
            colunas = eixo.get_subplotspec().get_gridspec().ncols
            if eixo.get_subplotspec().colspan == range(colunas):
                colunas = 1
            eixo.set_title(textwrap.fill(titulo[0].upper() + titulo[1:], 80 // colunas), loc="center",
                           fontsize=13.8, color=tema.ESCURO, fontweight="bold", pad=10)
        if eixo.get_xlabel() == "Theoretical quantiles":
            eixo.set_xlabel("Quantis teóricos")
            eixo.set_ylabel("Quantis observados")
            eixo.lines[0].set_color(tema.CORES_SERIES[0])
            eixo.lines[0].set_markerfacecolor(tema.CORES_SERIES[0])
            eixo.lines[0].set_markeredgecolor(tema.CORES_SERIES[0])
        if eixo.get_ylabel() in BOXPLOTS:
            eixo.set_ylabel(BOXPLOTS[eixo.get_ylabel()][1].replace(" - ", "\n"))
        for marca in eixo.patches:      # barra de escala das decomposições: longe dos números
            if isinstance(marca, Rectangle) and marca.get_x() == -0.035:
                marca.set_x(-0.065)

    if figura._suptitle:
        figura._suptitle.set(x=0.5, ha="center", fontsize=13.8, fontweight="bold", color=tema.ESCURO)

    figura.tight_layout()
    for eixo in figura.axes:
        meses_em_portugues(eixo)
        if len(figura.axes) < 6:
            legenda_por_baixo(figura, eixo)


def figura_residuos(m):
    tema.boxplot_combinado(list(m.residuos.values()), list(m.residuos), [VERDE] * len(m.residuos),
                           "Resíduos das decomposições", "Admissões", [],
                           caminho("06_residuos_decomposicoes"))
    print("guardada 06_residuos_decomposicoes", file=sys.__stdout__, flush=True)


def caixas_por_modelo(eixo, m):
    """Redesenha os boxplots da validação cruzada com a cor de cada método."""
    titulo, rotulo_y = eixo.get_title(), eixo.get_ylabel()
    nomes = [t.get_text() for t in eixo.get_xticklabels()]
    eixo.cla()
    for k, (modelo, valores) in enumerate(m.rmse_orig.items()):
        cor = tema.CORES_MODELOS[modelo]
        eixo.boxplot([valores], positions=[k], widths=0.5, patch_artist=True,
                     boxprops=dict(facecolor=cor + "33", edgecolor=cor, linewidth=1.5),
                     medianprops=dict(color=cor, linewidth=2.5),
                     whiskerprops=dict(color=cor, linewidth=1.5),
                     capprops=dict(color=cor, linewidth=1.5),
                     flierprops=dict(marker="o", markersize=4, markerfacecolor="none",
                                     markeredgecolor=cor, alpha=0.6))
        eixo.scatter([k], [valores.mean()], marker="D", s=40, color=tema.ESCURO,
                     edgecolor="white", linewidth=1.5, zorder=3)
    eixo.set_xticks(range(len(nomes)), nomes)
    eixo.set_title(titulo, loc="center", fontsize=13.8, color=tema.ESCURO, fontweight="bold", pad=10)
    eixo.set_ylabel(rotulo_y, color=tema.CINZA)
    eixo.grid(axis="x", visible=False)


def decomposicao(prefixo, metodo, partes):
    return [(f"{prefixo}_{ficheiro}", f"{metodo}: {nome}", 4) for ficheiro, nome in partes]


BASE = [("admissoes", "admissões"), ("tendencia", "tendência")]
SEMANAL = BASE + [("sazonalidade", "sazonalidade semanal"), ("residuo", "resíduo")]
MULTIPLA = BASE + [("sazonal_semanal", "sazonalidade semanal"), ("sazonal_anual", "sazonalidade anual"),
                   ("residuo", "resíduo")]

# figuras com vários painéis -> um ficheiro por painel: (nome, título ou None para manter, altura)
PARTES = {
    "03_outliers_variaveis": [(f"03_outliers_{f}", f"Outliers ao longo do tempo: {t}", 4) for f, t in [
        ("pressao", "pressão à superfície"), ("pm10", "PM10"), ("pm25", "PM2.5"),
        ("humidade", "humidade relativa"), ("vento", "velocidade do vento")]],
    "05_sazonal_e_variancia": [("05_sazonal", None, 5), ("05_variancia_movel", None, 5)],
    "06_decomposicao_classica": decomposicao("06_classica", "Decomposição clássica", SEMANAL),
    "06_decomposicao_stl": decomposicao("06_stl", "Decomposição STL", SEMANAL),
    "06_decomposicao_mstl": decomposicao("06_mstl", "Decomposição MSTL", MULTIPLA),
    "09_residuos_holt_winters": [("09_hw_residuos", None, 4.5), ("09_hw_acf", None, 4.5),
                                 ("09_hw_histograma", None, 4.5)],
    "10_acf_pacf_treino": [("10_treino_serie", None, 4.5), ("10_treino_acf", None, 4.5),
                           ("10_treino_pacf", None, 4.5)],
    "10_acf_pacf_diferenciada": [("10_diferenciada_acf", None, 4.5), ("10_diferenciada_pacf", None, 4.5)],
    "11_residuos_sarima": [("11_sarima_residuos", None, 4.5), ("11_sarima_acf", None, 4.5),
                           ("11_sarima_pacf", None, 4.5), ("11_sarima_qq", None, 5.5)],
    "13_validacao_cruzada": [("13_rmse_horizonte", None, 5.5), ("13_rmse_origem", None, 5.5)],
    "14_semana_mes": [(f"14_{f}", None, 4.5) for f in ("admissoes_semana", "admissoes_mes", "no2_semana", "no2_mes")],
    "14_no2_estacionariedade": [(f"14_{f}", None, 4.5) for f in ("no2_serie", "no2_acf", "no2_dif7_serie", "no2_dif7_acf")],
    "14_mqo_residuos_painel": [("14_mqo_residuos", None, 4.5), ("14_mqo_acf", None, 4.5)],
    "14_acf_comparacao": [("14_acf_so_regressao", None, 4.5), ("14_acf_com_sarima", None, 4.5)],
    "14_mudanca_erro": [("14_mudanca_variaveis", None, 4.5), ("14_erro_sarima", None, 4.5)],
    "14_lags": [("14_lags_aicc", None, 4.5), ("14_lags_erro", None, 4.5)],
    "14_final": [("14_regressao_residuos", None, 4.5), ("14_regressao_acf", None, 4.5),
                 ("14_regressao_histograma", None, 4.5)],
}


def separar(figura, nome):
    """Uma figura por painel; devolve (nome, figura)."""
    partes = PARTES[nome]
    if len(partes) != len(figura.axes):
        raise RuntimeError(f"{nome}: {len(figura.axes)} painéis, esperados {len(partes)}")
    copia = pickle.dumps(figura)
    for i, (ficheiro, titulo, altura) in enumerate(partes):
        parte = pickle.loads(copia)
        eixo = parte.axes[i]
        for outro in list(parte.axes):
            if outro is not eixo:
                outro.remove()
        if parte._suptitle:
            parte._suptitle.remove()
            parte._suptitle = None
        eixo.set_subplotspec(parte.add_gridspec(1, 1)[0])
        eixo.tick_params(axis="x", which="both", labelbottom=True)
        eixo.tick_params(axis="y", which="both", labelleft=True)
        if not eixo.get_ylabel():                     # painel com eixo partilhado: rótulo do seu par
            original = figura.axes[i]
            pares = original.get_shared_y_axes().get_siblings(original)
            rotulo = next((x.get_ylabel() for x in figura.axes if x in pares and x.get_ylabel()),
                          figura.axes[0].get_ylabel())
            eixo.set_ylabel(rotulo, color=tema.CINZA)
        for texto in eixo.get_yticklabels(which="both"):
            texto.set_visible(True)
        for texto in eixo.get_xticklabels(which="both"):
            texto.set_visible(True)
        for marca in list(eixo.patches):       # a barra de escala só serve para comparar painéis
            if isinstance(marca, Rectangle) and marca.get_x() == -0.035:
                marca.remove()
        if titulo:
            eixo.set_title(titulo, loc="center", fontsize=13.8, color=tema.ESCURO,
                           fontweight="bold", pad=10)
        parte.set_size_inches(tema.LARGURA, altura)
        yield ficheiro, parte


def cores_p5(figura, nome):
    """5ª parte (figures/thema.md): admissões a verde, NO2 a roxo e valores observados a quase preto."""
    verde, roxo = tema.CORES_VARIAVEIS["Hospital Admission"], tema.CORES_VARIAVEIS["NO2"]
    unica = (verde if nome.startswith("14_admissoes_") else
             roxo if nome.startswith(("14_no2_semana", "14_no2_mes", "14_no2_serie", "14_no2_acf", "14_no2_dif7")) else None)
    for eixo in figura.axes:
        if unica:
            for barra_ in eixo.patches:
                if barra_.get_label() != "_fundo" and barra_.get_width() < 20:
                    barra_.set_facecolor(unica)
            for linha in eixo.lines:
                if list(linha.get_xdata())[:2] != [0, 1]:        # as linhas horizontais de referência ficam
                    linha.set_color(unica); linha.set_markerfacecolor(unica); linha.set_markeredgecolor(unica)
            for colecao in eixo.collections:
                if type(colecao).__name__ == "LineCollection":
                    colecao.set_color(unica)
        for grupo in list(eixo.containers) + list(eixo.lines) + list(eixo.collections):
            if str(grupo.get_label()) == "Admissões observadas":
                for peca in (grupo if hasattr(grupo, "patches") else [grupo]):
                    if hasattr(peca, "set_markerfacecolor"):
                        peca.set_color(tema.ESCURO); peca.set_markerfacecolor(tema.ESCURO)
                        peca.set_markeredgecolor(tema.ESCURO)
                    else:                                        # barras e pontos: face e contorno
                        peca.set_facecolor(tema.ESCURO); peca.set_edgecolor(tema.ESCURO)


def gravar(figura, nome):
    if nome.startswith(("14_", "15_")):
        cores_p5(figura, nome)                # antes da legenda, para as marcas saírem com as mesmas cores
    if nome.endswith("_linha"):           # a versão numa só linha não é reduzida às 12 polegadas
        figura.tight_layout()
    elif not nome.endswith("_arvore"):    # a árvore está desenhada em pontos: fica como o notebook a fez
        uniformizar(figura)
    figura.savefig(caminho(nome))
    print("guardada", nome, file=sys.__stdout__, flush=True)
    plt.close(figura)


pendentes = []
modulo_atual = None


def guardar(*_args, **_kwargs):
    for numero in plt.get_fignums():
        figura = plt.figure(numero)
        if pendentes:
            # histogramas: cada variável com a sua cor
            for eixo in figura.axes:
                cor = tema.CORES_VARIAVEIS.get(eixo.get_title())
                if pendentes[0] == "02_rosa_dos_ventos":
                    cor = tema.CORES_VARIAVEIS["wind_dir_10m_mean"]
                if cor:
                    for barra in eixo.patches:
                        barra.set_facecolor(cor)
            nome = pendentes.pop(0)
            if nome.startswith("06_decomposicao"):     # fundo branco em vez do cinzento do notebook
                for eixo in figura.axes:
                    eixo.set_facecolor("#ffffff")
            tema.aplicar_tema(figura)
            if nome == "13_validacao_cruzada":
                caixas_por_modelo(figura.axes[1], modulo_atual)
            if nome == "13_rmse_ao_longo":              # nomes curtos: a janela vai no título
                eixo = figura.axes[0]
                for linha in eixo.lines:
                    linha.set_label(linha.get_label().replace(" (média móvel de 26 origens)", ""))
                eixo.set_title("RMSE por origem ao longo do tempo (média móvel de 26 origens)",
                               loc="center", fontsize=13.8, color=tema.ESCURO, fontweight="bold", pad=10)
                eixo.legend()
            if nome in PARTES:
                for ficheiro, parte in separar(figura, nome):
                    gravar(parte, ficheiro)
            elif nome not in SUBSTITUIDAS:
                gravar(figura, nome)
        plt.close(figura)


def barra(feito, total, inicio, texto=""):
    cheio = 30 * feito // total
    minutos, segundos = divmod(int(time.time() - inicio), 60)
    print(f"\r[{'#' * cheio}{'.' * (30 - cheio)}] {100 * feito // total:3d}%  {minutos}:{segundos:02d}  {texto:<40}",
          end="", file=sys.__stderr__, flush=True)


def main():
    tema.configurar()
    plt.show = guardar
    celulas = json.loads((RAIZ / "notebooks" / "tp3.ipynb").read_text(encoding="utf-8"))["cells"]
    # CELULAS e PROPRIAS usam os índices do tp2; no tp3 as mesmas células localizam-se pelo id
    anteriores = json.loads((RAIZ / "notebooks" / "tp2.ipynb").read_text(encoding="utf-8"))["cells"]
    posicao = {c.get("id"): i for i, c in enumerate(celulas)}
    mapa = {posicao[anteriores[i]["id"]]: nomes for i, nomes in CELULAS.items()}
    mapa.update({posicao[ident]: nomes for ident, nomes in CELULAS_P5.items()})
    proprias = {posicao[anteriores[i]["id"]]: desenhar for i, desenhar in PROPRIAS.items()}

    # O código corre como um módulo, para a validação cruzada em paralelo o conseguir importar
    global modulo_atual
    modulo = modulo_atual = types.ModuleType("tp2")
    sys.modules["tp2"] = modulo
    os.chdir(RAIZ / "notebooks")
    codigo = [(i, c) for i, c in enumerate(celulas[: max(mapa) + 1]) if c["cell_type"] == "code"]
    inicio = time.time()
    for feito, (i, celula) in enumerate(codigo):
        fonte = "".join(celula["source"])
        barra(feito, len(codigo), inicio,
              "validação cruzada (demora minutos)" if "executar_cv(origens)" in fonte or "bloco_reg, blocos" in fonte
              else "ajustes em paralelo (demora)" if "em_paralelo(" in fonte else f"célula {i}")
        pendentes[:] = mapa.get(i, [])
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile("".join(celula["source"]), f"tp2[{i}]", "exec"), modulo.__dict__)
            guardar()
        if i in proprias:
            proprias[i](modulo)
        if pendentes:
            raise RuntimeError(f"A célula {i} não desenhou: {pendentes}")
    barra(len(codigo), len(codigo), inicio, "concluído")
    print(file=sys.__stderr__)


if __name__ == "__main__":
    main()

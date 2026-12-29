"""Tema dos gráficos de MP. A descrição das escolhas está em MP-Projeto/figures/thema.md."""
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.collections import Collection
from matplotlib.colors import to_hex, to_rgba

# Cores neutras
ESCURO = "#191919"    # títulos e série observada
CINZA = "#666666"     # eixos, unidades e textos de apoio
CLARO = "#cccccc"     # série original, por trás da corrigida
GRELHA = "#e6e6e6"

CORES_SERIES = ["#257de0", "#e4572e", "#008a17", "#9467bd", "#e09b00", "#666666"]

CORES_VARIAVEIS = {   # uma cor única por variável
    "Hospital Admission": "#008a17",
    "NO2": "#9467bd",
    "PM10": "#8c564b",
    "PM2.5": "#d4479b",
    "Minimum Temperature": "#257de0",
    "Mean Temperature": "#e09b00",
    "Maximum Temperature": "#d62728",
    "Relative Humidity": "#17a2c4",
    "Surface Pressure": "#3b3f9e",
    "wind_speed_10m_mean": "#7a8b00",
    "wind_dir_10m_mean": "#5f7d8c",
}

LARGURA = 12    # largura comum das figuras (polegadas), para a letra ter o mesmo tamanho

# Cada método de previsão tem a mesma cor em todos os gráficos (chave = rótulo na legenda)
CORES_MODELOS = {
    "Observado": ESCURO,
    "Admissões diárias": CORES_VARIAVEIS["Hospital Admission"],
    "Média móvel de 365 dias": ESCURO,
    "Média": "#9467bd",
    "Naïve": "#e09b00",
    "Naïve sazonal (m=7)": CINZA,
    "Deriva": "#17888f",
    "AES simples": "#e09b00",
    "Holt-Winters aditivo": "#e4572e",
    "Holt-Winters aditivo (Q10)": "#e4572e",
    "Holt-Winters sem tendência (A,N,A)": "#9467bd",
    "Holt-Winters multiplicativo": "#008a17",
    "Holt-Winters aditivo sobre log": "#17888f",
    "SARIMA (ln)": "#257de0",
    "SARIMA(1,0,2)(1,1,1)[7] em ln": "#257de0",
    "SARIMA (escala original)": "#008a17",
    "SARIMA (ln) + feriado": "#9467bd",
    "Regressão: só calendário": "#e09b00",
    "Regressão dinâmica": "#c2185b",
    "Regressão dinâmica (Q13)": "#c2185b",
    "Regressão dinâmica (Q13) ex-ante": "#c2185b",
    "Regressão dinâmica (ex-ante)": "#c2185b",
    "Regressão com binárias de dia da semana": "#17888f",
}

# Cores escritas à mão no notebook -> cor equivalente do tema
_TROCAS = {
    "black": ESCURO, "grey": CINZA, "lightgrey": CLARO, "red": "#e4572e",
    "tab:blue": "#257de0", "tab:orange": "#e4572e", "tab:green": "#008a17",
    "tab:red": "#e4572e", "tab:purple": "#9467bd",
}
_TROCAS = {to_hex(k): v for k, v in _TROCAS.items()}


def configurar():
    """Valores por omissão; chamar antes de desenhar."""
    matplotlib.rcParams.update({
        "axes.prop_cycle": matplotlib.cycler(color=CORES_SERIES),
        "figure.facecolor": "#ffffff",
        "savefig.dpi": 150,
        "savefig.bbox": "tight",
        "font.size": 10,
    })


def _trocar(cor):
    """Cor do tema, mantendo a transparência original."""
    r, g, b, a = to_rgba(cor)
    nova = _TROCAS.get(to_hex((r, g, b)))
    return (r, g, b, a) if nova is None else to_rgba(nova, a)


def aplicar_tema(figura):
    """Aplica o tema a todos os eixos de uma figura já desenhada."""
    for eixo in figura.axes:
        polar = eixo.name == "polar"

        for linha in eixo.lines:
            cor = CORES_MODELOS.get(linha.get_label())
            cor = cor or _trocar(linha.get_color())
            # marcadores vazios (outliers) mantêm a cor do seu contorno
            vazio = str(linha.get_markerfacecolor()).lower() == "none"
            if vazio and linha.get_linestyle() == "None":
                continue
            linha.set_color(cor)
            if not vazio:
                linha.set_markerfacecolor(cor)
            linha.set_markeredgecolor(cor)
        for artista in [*eixo.collections, *eixo.patches]:
            if isinstance(artista, Collection):
                for ler, escrever in ((artista.get_facecolor, artista.set_facecolor),
                                      (artista.get_edgecolor, artista.set_edgecolor)):
                    cores = ler()
                    if len(cores):
                        escrever([_trocar(c) for c in cores])
            else:
                artista.set_facecolor(_trocar(artista.get_facecolor()))
                artista.set_edgecolor(_trocar(artista.get_edgecolor()))

        if eixo.get_title():
            eixo.set_title(eixo.get_title(), loc="center", fontsize=13.8,
                           color=ESCURO, fontweight="bold", pad=10)
        eixo.xaxis.label.set_color(CINZA)
        eixo.yaxis.label.set_color(CINZA)
        eixo.tick_params(colors=CINZA, labelsize=9.5, which="both")
        matriz = bool(eixo.images) or any(type(c).__name__ == "QuadMesh" for c in eixo.collections)
        if eixo.get_label() == "<colorbar>" or matriz:
            continue
        eixo.set_axisbelow(True)
        eixo.grid(True, which="major", color=GRELHA, linewidth=0.8)
        if not polar:
            for lado in ("top", "right"):
                eixo.spines[lado].set_visible(False)
            for lado in ("left", "bottom"):
                eixo.spines[lado].set_color(CINZA)

        legenda = eixo.get_legend()
        if legenda:
            entradas, rotulos = eixo.get_legend_handles_labels()
            eixo.legend(entradas, rotulos, frameon=False, fontsize=9, labelcolor=CINZA,
                        ncol=getattr(legenda, "_ncols", 1), loc=legenda._loc)
    plt.figure(figura.number)


# ---------------------------------------------------------------------------
# Boxplot com a distribuição ao fundo (mesmo padrão do projeto MMIA)
# ---------------------------------------------------------------------------
def tom_claro(cor, mistura=0.6, alpha=0.25):
    """Tom claro de uma cor (mistura com branco)."""
    r, g, b, _ = to_rgba(cor)
    return tuple(c + (1 - c) * mistura for c in (r, g, b)) + (alpha,)


def _rotulo_valor(rotulo, valor):
    from matplotlib.offsetbox import HPacker, TextArea
    partes = [TextArea(valor, textprops=dict(fontsize=9.5, color=CINZA))]
    if rotulo:
        partes.insert(0, TextArea(rotulo, textprops=dict(fontsize=9.5, color=CINZA, fontweight="bold")))
    return HPacker(children=partes, align="baseline", pad=0, sep=4)


def _linha_distribuida(eixo, elementos, y, x1=1.0):
    """Elementos numa linha por baixo do gráfico, com o mesmo espaço entre eles."""
    from matplotlib.offsetbox import AnnotationBbox
    caixas = [AnnotationBbox(e, (0, y), xycoords="axes fraction", box_alignment=(0, 1),
                             frameon=False, pad=0) for e in elementos]
    for caixa in caixas:
        eixo.add_artist(caixa)
    eixo.figure.canvas.draw()
    area = eixo.get_window_extent()
    larguras = [c.get_window_extent().width / area.width for c in caixas]
    espaco = (x1 - sum(larguras)) / len(caixas)
    x = espaco / 2
    for caixa, largura in zip(caixas, larguras):
        caixa.xy = caixa.xybox = (x, y)
        x += largura + espaco


def boxplot_com_distribuicao(serie, cor, titulo, rotulo_x, ficheiro):
    """Boxplot horizontal com a distribuição (KDE) ao fundo e as estatísticas por baixo."""
    import numpy as np
    valores = serie.to_numpy(dtype=float)
    q1, mediana, q3 = serie.quantile([0.25, 0.5, 0.75])
    iqr = q3 - q1
    n_outliers = int(((valores < q1 - 1.5 * iqr) | (valores > q3 + 1.5 * iqr)).sum())
    curtose = serie.kurt()
    tipo = "platicúrtica" if curtose < -0.25 else "leptocúrtica" if curtose > 0.25 else "mesocúrtica"

    figura, eixo = plt.subplots(figsize=(9, 3.4))
    largura = 1.06 * valores.std() * len(valores) ** (-1 / 5)      # regra de Silverman
    grelha = np.linspace(valores.min(), valores.max(), 300)
    densidade = np.exp(-0.5 * ((grelha[:, None] - valores[None, :]) / largura) ** 2).sum(axis=1)
    densidade = 0.75 * densidade / densidade.max()
    claro = tom_claro(cor)
    eixo.fill_between(grelha, 0.6, 0.6 + densidade, color=claro, linewidth=0, zorder=0)
    eixo.plot(grelha, 0.6 + densidade, color="#999999", alpha=0.75, linewidth=1.2, zorder=1)
    eixo.boxplot([valores], vert=False, widths=0.5, whis=1.5, patch_artist=True, zorder=2,
                 boxprops=dict(facecolor=cor + "33", edgecolor=cor, linewidth=1.5),
                 medianprops=dict(color=cor, linewidth=2.5),
                 whiskerprops=dict(color=cor, linewidth=1.5),
                 capprops=dict(color=cor, linewidth=1.5),
                 flierprops=dict(marker="o", markersize=5, markerfacecolor="none",
                                 markeredgecolor=cor, alpha=0.7))
    eixo.scatter([valores.mean()], [1], marker="D", s=45, color=ESCURO,
                 edgecolor="white", linewidth=1.5, zorder=3)
    eixo.legend(handles=[
        plt.Line2D([], [], marker="D", linestyle="none", markersize=7,
                   color=ESCURO, markeredgecolor="white", label="média"),
        plt.Line2D([], [], marker="|", linestyle="none", markersize=11, markeredgewidth=2.5,
                   color=cor, label="mediana"),
        plt.Line2D([], [], marker="o", linestyle="none", markersize=6,
                   markerfacecolor="none", markeredgecolor=cor, label="outlier"),
        plt.Rectangle((0, 0), 1, 1, facecolor=claro, edgecolor="#999999", label="distribuição")],
        loc="upper right", bbox_to_anchor=(1, -0.445), ncol=4, frameon=False,
        fontsize=9.5, labelcolor=CINZA, handletextpad=0.4, columnspacing=1.2,
        borderaxespad=0, borderpad=0)

    eixo.set_title(titulo, loc="center", fontsize=13, color=ESCURO, fontweight="bold", pad=10)
    eixo.set_yticks([])
    eixo.set_ylim(0.6, 1.4)
    for lado in ("top", "right", "left"):
        eixo.spines[lado].set_visible(False)
    eixo.spines["bottom"].set_color(CINZA)
    eixo.tick_params(colors=CINZA, labelsize=10)
    eixo.grid(axis="x", color=GRELHA, linewidth=0.8)
    eixo.set_axisbelow(True)
    eixo.set_xlabel(rotulo_x, color=CINZA, fontsize=10)

    linhas = [
        [("média:", f"{valores.mean():.2f}"), ("desvio-padrão:", f"{serie.std():.2f}"),
         ("amplitude:", f"{valores.max() - valores.min():.2f}"),
         ("curtose:", f"{curtose:.2f} ({tipo})")],
        [("mín:", f"{valores.min():.2f}"), ("Q1:", f"{q1:.2f}"), ("mediana:", f"{mediana:.2f}"),
         ("Q3:", f"{q3:.2f}"), ("máx:", f"{valores.max():.2f}")],
        [("outliers (regra 1,5·IQR):", f"{n_outliers}"), ("N:", f"{len(valores)}")],
    ]
    figura.canvas.draw()
    area = eixo.get_window_extent()
    limite = (eixo.get_legend().get_window_extent().x0 - area.x0) / area.width - 0.02
    for k, pares in enumerate(linhas):
        _linha_distribuida(eixo, [_rotulo_valor(*par) for par in pares],
                           -0.24 - 0.1 * k, x1=limite if k == 2 else 1.0)
    figura.savefig(ficheiro)
    plt.close(figura)


# ---------------------------------------------------------------------------
# Figuras com título centrado e estatísticas por baixo
# ---------------------------------------------------------------------------
def notas_abaixo(eixo, linhas, inicio=36):
    """Linhas de texto por baixo do eixo. Cada linha é uma lista de (rótulo, valor).
    `inicio` é a distância ao eixo, em pontos."""
    eixo.figure.canvas.draw()
    altura = eixo.get_window_extent().height * 72 / eixo.figure.dpi     # em pontos
    for k, pares in enumerate(linhas):
        _linha_distribuida(eixo, [_rotulo_valor(*par) for par in pares], -(inicio + 17 * k) / altura)


def boxplot_combinado(grupos, nomes, cores, titulo, rotulo_y, notas, ficheiro, media_global=None):
    """Boxplots lado a lado."""
    import numpy as np
    figura, eixo = plt.subplots(figsize=(LARGURA, 5))
    for k, (valores, cor) in enumerate(zip(grupos, cores)):
        valores = np.asarray(valores, dtype=float)
        eixo.boxplot([valores], positions=[k], widths=0.5, whis=1.5, patch_artist=True, zorder=2,
                     boxprops=dict(facecolor=cor + "33", edgecolor=cor, linewidth=1.5),
                     medianprops=dict(color=cor, linewidth=2.5),
                     whiskerprops=dict(color=cor, linewidth=1.5),
                     capprops=dict(color=cor, linewidth=1.5),
                     flierprops=dict(marker="o", markersize=4, markerfacecolor="none",
                                     markeredgecolor=cor, alpha=0.6))
        eixo.scatter([k], [valores.mean()], marker="D", s=40, color=ESCURO,
                     edgecolor="white", linewidth=1.5, zorder=3)
    simbolos = [("◆", "média"), ("━", "mediana"), ("○", "outlier")]
    if media_global is not None:
        eixo.axhline(media_global, color="#999999", linestyle="--", linewidth=1, zorder=0)
        simbolos.append(("- - -", "média global"))
    eixo.set_xticks(range(len(grupos)), nomes)
    eixo.set_xlim(-0.5, len(grupos) - 0.5)
    eixo.set_ylabel(rotulo_y)
    aplicar_tema(figura)
    eixo.grid(axis="x", visible=False)
    notas_abaixo(eixo, [*notas, simbolos], inicio=34)
    eixo.set_title(titulo, fontsize=13.8, color=ESCURO, fontweight="bold", pad=12)
    figura.savefig(ficheiro)
    plt.close(figura)


def terminar(figura, titulo, notas, ficheiro, inicio=36, legenda_abaixo=False):
    """Aplica o tema a uma figura de um só eixo, acrescenta as notas e guarda."""
    eixo = figura.axes[0]
    eixo.set_title(titulo)
    aplicar_tema(figura)
    if legenda_abaixo:
        eixo.legend(loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=4, frameon=False,
                    fontsize=9.5, labelcolor=CINZA)
        inicio += 16
    notas_abaixo(eixo, notas, inicio)
    figura.savefig(ficheiro)
    plt.close(figura)

# Thema dos gráficos

Este é o **único** documento de tema do projeto. Vale para todos os gráficos (TP1, TP2 e trabalhos seguintes); não criar outros documentos de tema, alterar este.

O código está em [`scripts/`](../scripts): `thema.py` (cores e estilo) e `gerar_figuras.py`. As figuras do [README](../README.md) são geradas em PNG a 150 dpi para esta pasta, correndo na raiz do projeto:

```bash
python scripts/gerar_figuras.py
```

Os relatórios em [`docs/tp1/`](../docs/tp1) e [`docs/tp2/`](../docs/tp2) são anteriores a este tema e mantêm o estilo original.

## Cor de cada variável

Cada variável tem uma cor única, que nenhuma outra usa, nos gráficos onde aparece sozinha (`CORES_VARIAVEIS`).

| Variável | Unidade | Cor | Hex |
| --- | :---: | --- | :---: |
| `Hospital Admission` (série alvo) | admissões | verde | `#008a17` |
| `NO2` | µg/m³ | roxo | `#9467bd` |
| `PM10` | µg/m³ | castanho | `#8c564b` |
| `PM2.5` | µg/m³ | rosa | `#d4479b` |
| `Minimum Temperature` | °C | azul | `#257de0` |
| `Mean Temperature` | °C | amarelo | `#e09b00` |
| `Maximum Temperature` | °C | vermelho | `#d62728` |
| `Relative Humidity` | % | ciano | `#17a2c4` |
| `Surface Pressure` | hPa | índigo | `#3b3f9e` |
| `wind_speed_10m_mean` | m/s | verde-azeitona | `#7a8b00` |
| `wind_dir_10m_mean` | ° | cinzento-azulado | `#5f7d8c` |

## Cor de cada método de previsão

Cada método tem a mesma cor em todos os gráficos (`CORES_MODELOS`). A cor é escolhida pelo rótulo na legenda.

| Método | Cor | Hex |
| --- | --- | :---: |
| Observado | quase preto | `#191919` |
| Média | roxo | `#9467bd` |
| Naïve | amarelo | `#e09b00` |
| Naïve sazonal | cinzento | `#666666` |
| Deriva | turquesa | `#17888f` |
| Alisamento exponencial simples | amarelo | `#e09b00` |
| Holt-Winters aditivo | laranja avermelhado | `#e4572e` |
| Holt-Winters sem tendência | roxo | `#9467bd` |
| Holt-Winters multiplicativo | verde | `#008a17` |
| Holt-Winters aditivo sobre log | turquesa | `#17888f` |
| SARIMA em ln | azul | `#257de0` |
| SARIMA na escala original | verde | `#008a17` |
| SARIMA em ln com feriado | roxo | `#9467bd` |
| Regressão: só calendário | amarelo | `#e09b00` |
| Regressão dinâmica (Q13) | carmim | `#c2185b` |
| Regressão dinâmica (Q13) ex-ante | carmim, a ponteado | `#c2185b` |

Séries sem cor atribuída seguem a ordem de `CORES_SERIES`: `#257de0`, `#e4572e`, `#008a17`, `#9467bd`, `#e09b00`, `#666666`. No gráfico sazonal, em que cada linha é um ano, usa-se o mapa `viridis`.

## Cores neutras

| Uso | Hex |
| --- | :---: |
| Títulos e série observada | `#191919` |
| Eixos, unidades, legendas e linhas de referência | `#666666` |
| Série original, por trás da corrigida | `#cccccc` |
| Grelha | `#e6e6e6` |
| Fundo | `#ffffff` |

Outliers e linhas do zero ou dos limites usam `#e4572e`.

## Estilo comum

Aplicado por `aplicar_tema` em `thema.py`.

- Título centrado, a negrito, 13,8 pt, em `#191919`.
- Rótulos e números dos eixos em `#666666`; sem as margens de cima e da direita (os gráficos polares mantêm o contorno).
- Grelha `#e6e6e6` por baixo dos dados.
- Legenda sem caixa, com texto `#666666`.
- Os gráficos são em português, com a unidade no rótulo do eixo quando aplicável.

## Padrão de todos os gráficos

- Um gráfico por ficheiro: os painéis do notebook são gravados em separado.
- Legenda por baixo do gráfico, nunca por cima dos dados.
- Largura de 12 polegadas, para a letra ter o mesmo tamanho (os boxplots das variáveis mantêm 9, por ficarem a duas colunas).
- Exceções, que ficam com a largura toda e se abrem à parte: `resumo_fluxograma_linha`, o percurso do ponto 13 numa só linha (41 polegadas), e `conclusao_arvore`, a árvore de conclusão completa (16 polegadas), que no PDF ocupa uma página deitada.
- Meses e rótulos em português; sem o prefixo "Ponto N" nos títulos.

## Boxplots das variáveis

`boxplot_com_distribuicao` em `thema.py`, no mesmo padrão do projeto MMIA. Um ficheiro por variável, em `figures/parte2/ponto3/boxplot_*.png`; no README ficam numa tabela de duas colunas, com a última figura centrada.

- Caixa de Q1 a Q3 na cor da variável, com preenchimento a 20 % de opacidade; bigodes pela regra de Tukey (1,5·IQR).
- Média: losango escuro; outliers: círculos vazios.
- Ao fundo, a distribuição (KDE, largura de banda de Silverman) num tom claro da cor da variável.
- Por baixo: média, desvio-padrão, amplitude, curtose, mínimo, Q1, mediana, Q3, máximo, outliers e N.

A direção do vento é circular e fica como rosa dos ventos.

## Dia da semana, mês, cronograma e correlograma

Um gráfico por ficheiro, com título centrado. O cronograma e o correlograma têm estatísticas por baixo; os do dia da semana e do mês têm só a legenda. No README, cada par fica numa tabela de duas linhas e uma coluna.

- `dia_semana` e `mes`: boxplots lado a lado, sem violino, com média (losango) e linha tracejada da média global. Verde nos dias úteis e nos meses; laranja no fim de semana.
- `cronograma_completo` e `cronograma_2015`: série em verde e média móvel em `#191919`, com a legenda por baixo.
- `correlograma_49` e `correlograma_730`: barras em verde e, por baixo, os valores de r nos desfasamentos principais.
- Histogramas de resíduos (`hw_histograma`, `passo15_regressao_histograma`): curva real, a densidade estimada dos resíduos, a preto e cheia; curva normal com a mesma média e desvio padrão, a laranja e tracejada.

## Matriz de correlações

No mesmo padrão do projeto MMIA.

- Só o triângulo abaixo da diagonal, porque a matriz é simétrica.
- Cor de vermelho `#f52b2b` (−1), a amarelo claro `#fffa96` (0), a verde `#008a17` (1), com linhas brancas entre as casas.
- Valores em `#191919`, com três casas e vírgula decimal; a barra de cores também usa vírgula.
- Barra de cores à direita e uma nota em itálico por baixo.

## Nomes dos ficheiros

`figures/parteP/pontoN/descricao.png`, em minúsculas e sem acentos, numa pasta por parte e ponto do enunciado. No ponto 13, o nome começa pelo passo (`passo07_arvore_sarima.png`) ou por `resumo_`. Uma figura nova entra na tabela `PASTAS` de `scripts/gerar_figuras.py`.

# Informações técnicas

Projeto de Métodos de Previsão (ISEL, 2026/2027). Ver também [`formulas.md`](formulas.md), [`calculos.md`](calculos.md) e [`provas_matematicas.md`](provas_matematicas.md).

## Ambiente

| Componente | Versão usada no TP2 e no TP3 |
| --- | --- |
| Python | 3.9.6 |
| numpy | 2.0.2 |
| pandas | 2.3.3 |
| scipy | 1.13.1 |
| statsmodels | 0.14.6 |
| matplotlib | 3.9.4 |

Os restantes pacotes (`openpyxl`, `python-dateutil`, `jupyter`) estão em [`requirements.txt`](../requirements.txt), sem versão fixada. Alguns resultados, sobretudo os da validação cruzada, variam ligeiramente entre versões.

## Estrutura do repositório

| Caminho | Conteúdo |
| --- | --- |
| `data/dados_mp_202627.xlsx` | Dados, folhas `daily_data` e `variaveis` |
| `notebooks/tp1.ipynb`, `notebooks/tp2.ipynb`, `notebooks/tp3.ipynb` | Código e respostas |
| `docs/tp1/`, `docs/tp2/`, `docs/tp3/` | Enunciados e relatórios |
| `docs/enunciados.md` | Texto dos três enunciados |
| `figures/` | Figuras do README, numa pasta por parte e ponto, e [`thema.md`](../figures/thema.md) |
| `scripts/` | Figuras (`gerar_figuras.py`, `thema.py`) e relatório do TP3 (`exportar_relatorio.py`) |
| `LICENSE` | Licença MIT; o [README](../README.md#licença) diz o que fica de fora |

## Dados

| Propriedade | Valor |
| --- | --- |
| Período | 01/01/2009 a 31/12/2016 |
| Observações | 2922 dias, sem datas em falta nem repetidas |
| Colunas lidas | `A:N` (calendário, poluição, meteorologia) e `P` (admissões do hospital 2) |
| Série alvo | `Hospital Admission_2`, renomeada para `Hospital Admission` |
| Treino | 01/01/2009 a 21/12/2016 (2912 dias) |
| Teste | 22/12/2016 a 31/12/2016 (10 dias) |

Se o ficheiro não existir, o `tp2.ipynb` e o `tp3.ipynb` descarregam-no de uma folha de cálculo Google indicada no próprio código.

## Etapas do tratamento

| Ordem | Etapa | Regra |
| --- | --- | --- |
| 1 | Temperaturas | Troca dos valores de `Minimum Temperature` e `Mean Temperature` |
| 2 | PM10 e PM2.5 | Nos 13 dias com PM2.5 > PM10, os dois ficam omissos e são interpolados linearmente |
| 3 | Outliers da série | Regra de 1,5·IQ nos resíduos; corrigem-se os 24 dias comuns às três decomposições |
| 4 | Correção | Valor = tendência + sazonalidade da STL estimada só no treino, arredondado |
| 5 | Avaliação | Sempre com os valores observados |

## Configuração dos métodos

| Método | Implementação e parâmetros |
| --- | --- |
| Decomposição clássica | `seasonal_decompose(model="additive", period=7)` |
| STL | `STL(period=7, trend=15, seasonal=10·n+1, seasonal_deg=0)` |
| MSTL | `MSTL(periods=(7, 365))` |
| Holt-Winters aditivo | `ExponentialSmoothing(trend="add", seasonal="add", seasonal_periods=7, initialization_method="estimated")` |
| SARIMA | `SARIMAX`, ordem (1,0,2)(1,1,1,7), sobre ln(Y) |
| SARIMA com feriado | A mesma ordem, com uma variável binária de feriado em dia útil |
| Intervalos *bootstrap* | 10 000 trajetórias, semente 2026 |
| Regressão dinâmica (ponto 13) | `SARIMAX` sobre ln(Y), erros (1,0,2)(1,1,1,7), sem constante, com NO2, velocidade e direção do vento (seno e cosseno), divididos pelo desvio padrão do treino, e os feriados em dia útil não corrigidos no ponto 7 |
| Modelo recomendado (ponto 15) | `SARIMAX` sobre ln(Y) sem a correção de outliers, erros (1,0,2)(1,1,1,7), com feriado, 24/31 de dezembro, véspera de feriado, agosto e 4 harmónicos de Fourier |
| Variáveis *ex-ante* | NO2 e vento: média dos dias a ±7 dias do mesmo dia do ano, até à origem |

### Parâmetros estimados

| Alisamento | α | β* | γ |
| --- | ---: | ---: | ---: |
| Simples (A,N,N) | 0,059 | | |
| Holt-Winters aditivo (A,A,A) | 0,124 | 0,000 | 0,081 |
| Holt-Winters sem tendência (A,N,A) | 0,124 | | 0,081 |
| Holt-Winters multiplicativo (A,A,M) | 0,121 | 0,003 | 0,068 |
| Holt-Winters aditivo sobre log | 0,120 | 0,000 | 0,073 |

| SARIMA em ln | Estimativa | Erro padrão | z |
| --- | ---: | ---: | ---: |
| AR(1), φ | 0,9859 | 0,0045 | 221,15 |
| MA(1), θ₁ | −0,7704 | 0,0167 | −46,16 |
| MA(2), θ₂ | −0,1109 | 0,0177 | −6,26 |
| AR sazonal, Φ | 0,1240 | 0,0186 | 6,65 |
| MA sazonal, Θ | −0,9483 | 0,0072 | −132,18 |

Variância dos erros: σ² = 0,04212. Menor módulo das raízes: 1,014 (AR) e 1,008 (MA). A otimização convergiu em 44 iterações. Os sinais MA seguem a convenção do `statsmodels`.

## Validação cruzada

| Propriedade | Valor |
| --- | --- |
| Tipo | Origem deslizante, janela expansiva |
| Treino inicial | 1099 dias |
| Passo | 7 dias (origens à quarta-feira) |
| Origens | 258, de 04/01/2012 a 07/12/2016 |
| Horizonte | 10 dias |
| Execução | Em paralelo com `fork`, até 8 processos; sem `fork`, sequencial |
| Modelos de regressão (ponto 15) | As mesmas origens; em blocos de 11 origens, cada estimação parte dos parâmetros da anterior |
| Numérico | Uma thread por processo (definido no `tp3.ipynb`) |

## Figuras

As figuras são geradas por `gerar_figuras.py`, com o estilo de `thema.py`, ambos em [`scripts/`](../scripts). Na raiz do projeto:

```bash
python scripts/gerar_figuras.py
```

O script corre o código do notebook sem o alterar e usa uma thread por processo.

## Relatório do TP3

O HTML e o PDF em `docs/tp3/` saem do notebook já executado, sem voltar a correr o código. Têm capa, índice numa página própria (com o número da página de cada entrada), páginas numeradas, letra Arial (texto a 12 pt) e a árvore de conclusão numa página deitada; não mostram o código, que fica no notebook. Na 2ª parte usam as figuras de `figures/parte2`, um gráfico por série. Precisa de `nbconvert` e do Google Chrome:

```bash
pip install nbconvert pymupdf
python scripts/exportar_relatorio.py
```

## Limitações conhecidas

- Os relatórios em PDF e HTML do TP1 e do TP2 são anteriores à reorganização das pastas e ao thema: mostram o caminho antigo dos dados e o estilo antigo.
- A ordem do SARIMA foi escolhida com todo o treino, o que liga ligeiramente a validação cruzada aos dados recentes.
- Os 24 valores corrigidos usam a STL de todo o treino, mesmo nas origens antigas.
- A tolerância de ponto de 26/12/2016 não está no calendário de feriados.
- Na regressão dinâmica, a escolha das variáveis e da ordem usa todo o treino; na validação cruzada, só os parâmetros são reestimados em cada origem.
- A previsão *ex-post* usa o NO2 e o vento observados no teste; o modelo recomendado não usa poluição nem meteorologia.
- A coluna de feriados da regressão do ponto 13 não marca os feriados que o ponto 7 corrigiu.

## Tabelas de resultados

Valores lidos das saídas guardadas nos notebooks, pela ordem em que são referidos no [README](../README.md).

### TP2 · Ponto 1

#### Tabela 1

|  | date | day_of_week | day_of_year | is_weekend | NO2 | PM10 | PM2.5 | Minimum Temperature | Maximum Temperature | Mean Temperature | Relative Humidity | Surface Pressure | wind_speed_10m_mean | wind_dir_10m_mean | Hospital Admission |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2009-01-01 | 3 | 1 | False | 52.6 | 20.883333 | 8.954167 | 13.592402 | 14.959259 | 12.583405 | 95.814674 | 1016.214661 | 2.475313 | 178.073700 | 30 |
| 1 | 2009-01-02 | 4 | 2 | False | 107.1 | 18.387500 | 10.533333 | 13.823303 | 15.112823 | 12.981476 | 96.446190 | 1015.047485 | 1.843128 | 224.976547 | 36 |
| 2 | 2009-01-03 | 5 | 3 | True | 85.6 | 19.083333 | 8.929167 | 12.650830 | 13.826935 | 11.609039 | 86.376900 | 1013.746826 | 4.043954 | 303.972961 | 29 |
| 3 | 2009-01-04 | 6 | 4 | True | 77.9 | 19.637500 | 9.545833 | 12.068736 | 14.732208 | 10.619293 | 86.012428 | 1015.891968 | 2.883859 | 339.094513 | 28 |
| 4 | 2009-01-05 | 0 | 5 | False | 93.7 | 31.083333 | 12.225000 | 10.631892 | 11.859283 | 9.680817 | 73.702499 | 1015.567871 | 3.710683 | 341.350281 | 52 |

#### Tabela 2

|  | date | day_of_week | day_of_year | is_weekend | NO2 | PM10 | PM2.5 | Minimum Temperature | Maximum Temperature | Mean Temperature | Relative Humidity | Surface Pressure | wind_speed_10m_mean | wind_dir_10m_mean | Hospital Admission |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2009-01-01 | 3 | 1 | False | 52.6 | 20.883333 | 8.954167 | 12.583405 | 14.959259 | 13.592402 | 95.814674 | 1016.214661 | 2.475313 | 178.073700 | 30 |
| 1 | 2009-01-02 | 4 | 2 | False | 107.1 | 18.387500 | 10.533333 | 12.981476 | 15.112823 | 13.823303 | 96.446190 | 1015.047485 | 1.843128 | 224.976547 | 36 |
| 2 | 2009-01-03 | 5 | 3 | True | 85.6 | 19.083333 | 8.929167 | 11.609039 | 13.826935 | 12.650830 | 86.376900 | 1013.746826 | 4.043954 | 303.972961 | 29 |
| 3 | 2009-01-04 | 6 | 4 | True | 77.9 | 19.637500 | 9.545833 | 10.619293 | 14.732208 | 12.068736 | 86.012428 | 1015.891968 | 2.883859 | 339.094513 | 28 |
| 4 | 2009-01-05 | 0 | 5 | False | 93.7 | 31.083333 | 12.225000 | 9.680817 | 11.859283 | 10.631892 | 73.702499 | 1015.567871 | 3.710683 | 341.350281 | 52 |

#### Tabela 3

|  | date | PM10 | PM2.5 |
| --- | ---: | ---: | ---: |
| 1060 | 2011-11-27 | 23.239674 | 26.009470 |
| 1062 | 2011-11-29 | 26.404107 | 34.241653 |
| 1087 | 2011-12-24 | 10.608333 | 11.886669 |
| 1285 | 2012-07-09 | 11.538426 | 11.756664 |
| 1508 | 2013-02-17 | 10.541667 | 11.014139 |
| 1510 | 2013-02-19 | 10.900000 | 12.694795 |
| 2014 | 2014-07-08 | 13.820833 | 14.410714 |
| 2024 | 2014-07-18 | 12.758333 | 12.861670 |
| 2341 | 2015-05-31 | 12.887500 | 15.702941 |
| 2571 | 2016-01-16 | 10.020833 | 10.970833 |
| 2786 | 2016-08-18 | 11.695833 | 12.716866 |
| 2811 | 2016-09-12 | 11.391888 | 13.391401 |
| 2812 | 2016-09-13 | 12.051241 | 14.275177 |

#### Tabela 4

|  | Média antes | Média depois | DP antes | DP depois | Dif. média | Dif. DP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PM10 | 25.5041 | 25.5359 | 11.2078 | 11.1873 | 0.0318 | 0.0205 |
| PM2.5 | 12.5850 | 12.5749 | 6.3746 | 6.3677 | 0.0101 | 0.0069 |

### TP2 · Ponto 2

#### Tabela 5

|  | Dados lidos do ficheiro | Marcados na Q1 (PM2.5 > PM10) | Depois da interpolação |
| --- | ---: | ---: | ---: |
| date | 0 | 0 | 0 |
| day_of_week | 0 | 0 | 0 |
| day_of_year | 0 | 0 | 0 |
| is_weekend | 0 | 0 | 0 |
| NO2 | 0 | 0 | 0 |
| PM10 | 0 | 13 | 0 |
| PM2.5 | 0 | 13 | 0 |
| Minimum Temperature | 0 | 0 | 0 |
| Maximum Temperature | 0 | 0 | 0 |
| Mean Temperature | 0 | 0 | 0 |
| Relative Humidity | 0 | 0 | 0 |
| Surface Pressure | 0 | 0 | 0 |
| wind_speed_10m_mean | 0 | 0 | 0 |
| wind_dir_10m_mean | 0 | 0 | 0 |
| Hospital Admission | 0 | 0 | 0 |

### TP2 · Ponto 3

#### Tabela 6

|  | média | desvio padrão | CV | assimetria | mínimo | 25% | 50% | 75% | máximo |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| NO2 | 75.464857 | 30.830179 | 0.408537 | -0.282530 | 5.700000 | 50.025000 | 78.100000 | 103.800000 | 119.800000 |
| PM10 | 25.535885 | 11.187305 | 0.438101 | 0.914642 | 3.462500 | 17.265625 | 23.395833 | 31.456696 | 65.735897 |
| PM2.5 | 12.574891 | 6.367738 | 0.506385 | 0.865066 | 1.677516 | 7.942708 | 11.506548 | 16.166667 | 35.312500 |
| Minimum Temperature | 13.882926 | 3.879310 | 0.279430 | -0.228906 | 1.347076 | 10.877075 | 13.963470 | 17.169434 | 24.357697 |
| Maximum Temperature | 20.000316 | 5.216489 | 0.260820 | 0.359610 | 8.032867 | 15.579834 | 19.273834 | 24.163696 | 35.850006 |
| Mean Temperature | 16.625370 | 4.249817 | 0.255622 | 0.111647 | 5.492554 | 13.083176 | 16.432997 | 20.112274 | 28.859091 |
| Relative Humidity | 75.636263 | 9.786427 | 0.129388 | -0.603857 | 35.500263 | 69.809130 | 76.518791 | 82.656328 | 98.375763 |
| Surface Pressure | 1014.427259 | 6.474616 | 0.006383 | -0.334248 | 979.601257 | 1011.183899 | 1014.359131 | 1017.728119 | 1037.009644 |
| wind_speed_10m_mean | 4.032609 | 1.831427 | 0.454155 | 0.257920 | 0.092978 | 2.660017 | 3.949816 | 5.298003 | 11.043893 |
| Hospital Admission | 34.588638 | 13.037979 | 0.376944 | 0.142393 | 9.000000 | 23.000000 | 35.000000 | 45.000000 | 76.000000 |

#### Tabela 7

|  | Variável | Limite inferior | Limite superior | Outliers (1,5·IQ) | Extremos (3·IQ) | Meses mais frequentes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | NO2 | -30.6 | 184.5 | 0 | 0 | [] |
| 1 | PM10 | -4.0 | 52.7 | 77 | 0 | [10, 2, 3] |
| 2 | PM2.5 | -4.4 | 28.5 | 58 | 0 | [10, 12, 1] |
| 3 | Minimum Temperature | 1.4 | 26.6 | 1 | 0 | [1] |
| 4 | Maximum Temperature | 2.7 | 37.0 | 0 | 0 | [] |
| 5 | Mean Temperature | 2.5 | 30.7 | 0 | 0 | [] |
| 6 | Relative Humidity | 50.5 | 101.9 | 51 | 0 | [9, 7, 3] |
| 7 | Surface Pressure | 1001.4 | 1027.5 | 168 | 13 | [12, 1, 2] |
| 8 | wind_speed_10m_mean | -1.3 | 9.3 | 11 | 0 | [3, 1, 2] |
| 9 | Hospital Admission | -10.0 | 78.0 | 0 | 0 | [] |

### TP2 · Ponto 4

#### Tabela 8

| date | seg | ter | qua | qui | sex | sáb | dom |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2009 | 43.1 | 46.1 | 41.3 | 43.0 | 39.6 | 21.0 | 22.8 |
| 2010 | 45.0 | 44.6 | 42.0 | 44.0 | 41.4 | 21.2 | 22.0 |
| 2011 | 43.4 | 45.7 | 40.6 | 42.0 | 43.2 | 21.8 | 24.0 |
| 2012 | 44.7 | 44.5 | 41.8 | 40.7 | 40.0 | 21.1 | 22.7 |
| 2013 | 31.0 | 34.5 | 30.0 | 29.6 | 28.9 | 19.0 | 20.8 |
| 2014 | 35.3 | 35.6 | 35.9 | 31.7 | 32.9 | 19.3 | 20.4 |
| 2015 | 44.3 | 44.4 | 41.4 | 40.8 | 39.7 | 18.4 | 18.9 |
| 2016 | 45.6 | 43.6 | 43.3 | 40.1 | 40.3 | 19.3 | 19.0 |

### TP2 · Ponto 6

#### Tabela 9

| Ano | Dias úteis | Fim de semana | Diferença | Razão |
| --- | ---: | ---: | ---: | ---: |
| 2009 | 42.64 | 21.89 | 20.74 | 1.95 |
| 2010 | 43.40 | 21.59 | 21.81 | 2.01 |
| 2011 | 42.95 | 22.89 | 20.06 | 1.88 |
| 2012 | 42.34 | 21.90 | 20.45 | 1.93 |
| 2013 | 30.84 | 19.88 | 10.96 | 1.55 |
| 2014 | 34.28 | 19.83 | 14.46 | 1.73 |
| 2015 | 42.12 | 18.62 | 23.50 | 2.26 |
| 2016 | 42.54 | 19.15 | 23.39 | 2.22 |

#### Tabela 10

|  | seg | ter | qua | qui | sex | sáb | dom |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Clássica aditiva | 6.98 | 7.77 | 4.93 | 4.40 | 3.68 | -14.50 | -13.26 |
| STL periódica | 6.98 | 7.77 | 4.93 | 4.38 | 3.67 | -14.48 | -13.26 |
| Clássica multiplicativa (fator) | 1.20 | 1.23 | 1.14 | 1.12 | 1.10 | 0.59 | 0.62 |

#### Tabela 11

| date | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Média anual da tendência (STL) | 36.7 | 37.2 | 37.2 | 36.5 | 27.7 | 30.1 | 35.4 | 35.9 |

#### Tabela 12

| Ano | seg | ter | qua | qui | sex | sáb | dom |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2009 | 6.4 | 9.4 | 4.6 | 6.5 | 2.9 | -15.8 | -14.0 |
| 2010 | 7.8 | 7.4 | 4.7 | 6.8 | 4.2 | -15.9 | -15.2 |
| 2011 | 6.2 | 8.5 | 3.4 | 4.8 | 6.0 | -15.6 | -13.1 |
| 2012 | 8.2 | 8.0 | 5.2 | 4.2 | 3.6 | -15.2 | -13.8 |
| 2013 | 3.3 | 6.8 | 2.3 | 1.9 | 1.2 | -8.7 | -6.9 |
| 2014 | 5.2 | 5.4 | 5.7 | 1.6 | 2.8 | -10.9 | -9.8 |
| 2015 | 8.9 | 9.0 | 6.1 | 5.4 | 4.3 | -17.0 | -16.6 |
| 2016 | 9.8 | 7.7 | 7.4 | 4.1 | 4.4 | -16.8 | -16.7 |

### TP2 · Ponto 7

#### Tabela 13

|  | Limite inferior | Limite superior | Outliers abaixo | Outliers acima | Extremos (3·IQ) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Clássica | -16.2 | 16.3 | 41 | 19 | 1 |
| STL | -16.4 | 16.5 | 43 | 19 | 1 |

#### Tabela 14

| date | Resíduo | Dia da semana | Admissões |
| --- | ---: | ---: | ---: |
| 2016-02-09 | -31.2 | ter | 14 |
| 2014-11-09 | 27.6 | dom | 60 |
| 2012-05-01 | -26.9 | ter | 12 |
| 2010-11-01 | -25.7 | seg | 17 |
| 2010-10-05 | -25.5 | ter | 19 |
| 2012-12-25 | -25.1 | ter | 17 |
| 2011-11-01 | -23.6 | ter | 15 |
| 2010-12-01 | -23.2 | qua | 17 |
| 2009-12-01 | -23.1 | ter | 23 |
| 2011-12-01 | -23.0 | qui | 17 |

#### Tabela 15

|  | seg | ter | qua | qui | sex | sáb | dom |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Abaixo | 9 | 11 | 6 | 9 | 8 | 0 | 0 |
| Acima | 4 | 4 | 3 | 3 | 2 | 2 | 1 |

#### Tabela 16

|  | Outliers (1,5·IQ) |
| --- | ---: |
| Admissões originais (3.2) | 0 |
| Resíduo da clássica | 60 |
| Resíduo da STL | 62 |

#### Tabela 17

|  | Dia da semana | Admissões | Resíduo STL | Sentido |
| --- | ---: | ---: | ---: | ---: |
| 01/01/2010 | sex | 19 | -20.3 | abaixo |
| 16/02/2010 | ter | 28 | -20.0 | abaixo |
| 12/05/2010 | qua | 58 | 17.8 | acima |
| 01/11/2010 | seg | 17 | -25.7 | abaixo |
| 08/03/2011 | ter | 27 | -20.4 | abaixo |
| 25/04/2011 | seg | 21 | -19.4 | abaixo |
| 13/06/2011 | seg | 17 | -17.3 | abaixo |
| 23/06/2011 | qui | 17 | -20.5 | abaixo |
| 15/08/2011 | seg | 14 | -19.1 | abaixo |
| 01/11/2011 | ter | 15 | -23.6 | abaixo |
| 07/02/2012 | ter | 76 | 18.7 | acima |
| 06/04/2012 | sex | 18 | -19.8 | abaixo |
| 25/04/2012 | qua | 16 | -20.5 | abaixo |
| 01/05/2012 | ter | 12 | -26.9 | abaixo |
| 07/06/2012 | qui | 13 | -21.5 | abaixo |
| 05/10/2012 | sex | 13 | -22.3 | abaixo |
| 01/11/2012 | qui | 17 | -21.1 | abaixo |
| 25/12/2012 | ter | 17 | -25.1 | abaixo |
| 29/01/2013 | ter | 67 | 17.8 | acima |
| 04/01/2014 | sáb | 41 | 19.6 | acima |
| 09/11/2014 | dom | 60 | 27.6 | acima |
| 03/04/2015 | sex | 14 | -20.7 | abaixo |
| 09/02/2016 | ter | 14 | -31.2 | abaixo |
| 04/04/2016 | seg | 66 | 19.9 | acima |

#### Tabela 18

| Carnaval (terça-feira) | Admissões | Resíduo STL | Tolerância de ponto |
| --- | ---: | ---: | ---: |
| 24/02/2009 | 31 | -16.8 | sim |
| 16/02/2010 | 28 | -20.0 | sim |
| 08/03/2011 | 27 | -20.4 | sim |
| 21/02/2012 | 56 | -5.5 | não |
| 12/02/2013 | 52 | 5.4 | não |
| 04/03/2014 | 35 | -6.0 | não |
| 17/02/2015 | 46 | -5.3 | não |
| 09/02/2016 | 14 | -31.2 | sim |

#### Tabela 19

|  | Dia | Feriado | Admissões | Resíduo STL |
| --- | ---: | ---: | ---: | ---: |
| 01/12/2009 | ter | sim | 23 | -23.1 |
| 01/11/2010 | seg | sim | 17 | -25.7 |
| 01/12/2010 | qua | sim | 17 | -23.2 |
| 01/11/2011 | ter | sim | 15 | -23.6 |
| 01/12/2011 | qui | sim | 17 | -23.0 |
| 01/11/2012 | qui | sim | 17 | -21.1 |
| 01/11/2013 | sex | suspenso | 28 | -0.1 |
| 01/12/2014 | seg | suspenso | 45 | 0.7 |
| 01/12/2015 | ter | suspenso | 44 | -2.0 |
| 01/11/2016 | ter | sim | 21 | -19.3 |
| 01/12/2016 | qui | sim | 23 | -20.6 |

### TP2 · Ponto 8

#### Tabela 20

| date | Admissões (original) | Admissões (corrigida) |
| --- | ---: | ---: |
| 2010-01-01 | 19 | 39 |
| 2010-02-16 | 28 | 48 |
| 2010-05-12 | 58 | 40 |
| 2010-11-01 | 17 | 43 |
| 2011-03-08 | 27 | 47 |
| 2011-04-25 | 21 | 40 |
| 2011-06-13 | 17 | 34 |
| 2011-06-23 | 17 | 38 |
| 2011-08-15 | 14 | 33 |
| 2011-11-01 | 15 | 39 |
| 2012-02-07 | 76 | 57 |
| 2012-04-06 | 18 | 38 |
| 2012-04-25 | 16 | 36 |
| 2012-05-01 | 12 | 39 |
| 2012-06-07 | 13 | 34 |
| 2012-10-05 | 13 | 35 |
| 2012-11-01 | 17 | 38 |
| 2012-12-25 | 17 | 42 |
| 2013-01-29 | 67 | 49 |
| 2014-01-04 | 41 | 21 |
| 2014-11-09 | 60 | 32 |
| 2015-04-03 | 14 | 35 |
| 2016-02-09 | 14 | 45 |
| 2016-04-04 | 66 | 46 |

#### Tabela 21

|  | ME | RMSE | MAE | MAPE |
| --- | ---: | ---: | ---: | ---: |
| Naïve sazonal (m=7) | -0.600 | 8.933 | 7.200 | 17.262 |
| Média | 10.454 | 14.142 | 12.113 | 24.693 |
| Naïve | -20.900 | 22.967 | 20.900 | 54.026 |
| Deriva | -20.968 | 23.026 | 20.968 | 54.180 |

#### Tabela 22

| date | 22/12 | 23/12 | 24/12 | 25/12 | 26/12 | 27/12 | 28/12 | 29/12 | 30/12 | 31/12 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Observado | 53.0 | 45.0 | 29.0 | 32.0 | 38.0 | 57.0 | 55.0 | 50.0 | 53.0 | 39.0 |
| Previsão | 57.0 | 51.0 | 20.0 | 32.0 | 49.0 | 54.0 | 66.0 | 57.0 | 51.0 | 20.0 |
| Limite inferior | 40.1 | 34.1 | 3.1 | 15.1 | 32.1 | 37.1 | 49.1 | 33.1 | 27.1 | -3.9 |
| Limite superior | 73.9 | 67.9 | 36.9 | 48.9 | 65.9 | 70.9 | 82.9 | 80.9 | 74.9 | 43.9 |

#### Tabela 23

| date | Yt-1 | Yt (real) | Ŷt = Yt-1 (percurso) | Naïve avaliado |
| --- | ---: | ---: | ---: | ---: |
| 2016-12-22 | 66.0 | 53 | 66.0 | 66 |
| 2016-12-23 | 53.0 | 45 | 53.0 | 66 |
| 2016-12-24 | 45.0 | 29 | 45.0 | 66 |
| 2016-12-25 | 29.0 | 32 | 29.0 | 66 |
| 2016-12-26 | 32.0 | 38 | 32.0 | 66 |
| 2016-12-27 | 38.0 | 57 | 38.0 | 66 |
| 2016-12-28 | 57.0 | 55 | 57.0 | 66 |
| 2016-12-29 | 55.0 | 50 | 55.0 | 66 |
| 2016-12-30 | 50.0 | 53 | 50.0 | 66 |
| 2016-12-31 | 53.0 | 39 | 53.0 | 66 |

### TP2 · Ponto 9

#### Tabela 24

|  | α (nível) | β* (tendência) | γ (sazonalidade) |
| --- | ---: | ---: | ---: |
| AES (A,N,N) | 0.059 | NaN | NaN |
| Holt-Winters aditivo (A,A,A) | 0.124 | 0.000 | 0.081 |
| Holt-Winters sem tendência (A,N,A) | 0.124 | NaN | 0.081 |
| Holt-Winters multiplicativo (A,A,M) | 0.121 | 0.003 | 0.068 |
| Holt-Winters aditivo sobre log | 0.120 | 0.000 | 0.073 |

### TP2 · Ponto 10

#### Tabela 25

|  | ME | RMSE | MAE | MAPE |
| --- | ---: | ---: | ---: | ---: |
| Holt-Winters aditivo | 0.796 | 7.293 | 5.519 | 13.120 |
| Holt-Winters sem tendência (A,N,A) | 0.808 | 7.295 | 5.527 | 13.138 |
| Naïve sazonal (m=7) | -0.600 | 8.933 | 7.200 | 17.262 |
| Holt-Winters aditivo sobre log | 0.465 | 9.013 | 6.422 | 16.666 |
| Holt-Winters multiplicativo | 0.240 | 9.085 | 6.294 | 16.457 |
| AES simples | 2.954 | 9.971 | 9.071 | 20.845 |
| Média | 10.454 | 14.142 | 12.113 | 24.693 |
| Naïve | -20.900 | 22.967 | 20.900 | 54.026 |
| Deriva | -20.968 | 23.026 | 20.968 | 54.180 |

#### Tabela 26

|  | Observado | HW aditivo | Erro HW aditivo | Naïve sazonal | HW multiplicativo | HW sobre log |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 22/12 (qui) | 53 | 47.6 | 5.4 | 57 | 49.8 | 49.0 |
| 23/12 (sex) | 45 | 51.2 | -6.2 | 51 | 53.6 | 53.7 |
| 24/12 (sáb) | 29 | 28.3 | 0.7 | 20 | 24.1 | 24.1 |
| 25/12 (dom) | 32 | 28.6 | 3.4 | 32 | 24.0 | 24.0 |
| 26/12 (seg) | 38 | 55.4 | -17.4 | 49 | 58.7 | 58.3 |
| 27/12 (ter) | 57 | 53.5 | 3.5 | 54 | 56.2 | 56.1 |
| 28/12 (qua) | 55 | 51.2 | 3.8 | 66 | 54.0 | 54.0 |
| 29/12 (qui) | 50 | 47.6 | 2.4 | 57 | 50.0 | 49.1 |
| 30/12 (sex) | 53 | 51.2 | 1.8 | 51 | 53.9 | 53.8 |
| 31/12 (sáb) | 39 | 28.3 | 10.7 | 20 | 24.2 | 24.2 |

#### Tabela 27

| Pressuposto | Resultado | Teste |
| --- | --- | --- |
| Média zero | ✔ 0,00 | média amostral |
| Ausência de autocorrelação | ✘ rejeitada: $Q=74{,}5$, valor-p ≈ 2 × 10⁻¹¹ | Ljung-Box ($L=14$) |
| Normalidade | ✘ rejeitada: $JB=284{,}6$, valor-p ≈ 2 × 10⁻⁶² | Jarque-Bera |

### TP2 · Ponto 11

#### Tabela 28

|  | mean | std | std/média |
| --- | ---: | ---: | ---: |
| seg | 41.72 | 10.66 | 0.26 |
| ter | 42.59 | 10.07 | 0.24 |
| qua | 39.49 | 10.02 | 0.25 |
| qui | 39.07 | 10.58 | 0.27 |
| sex | 38.42 | 10.56 | 0.27 |
| sáb | 20.01 | 5.72 | 0.29 |
| dom | 21.22 | 5.69 | 0.27 |

#### Tabela 29

| date | mean | std | std/média |
| --- | ---: | ---: | ---: |
| 2009 | 36.73 | 13.73 | 0.37 |
| 2010 | 37.32 | 12.83 | 0.34 |
| 2011 | 37.51 | 12.24 | 0.33 |
| 2012 | 36.85 | 13.07 | 0.35 |
| 2013 | 27.66 | 9.53 | 0.34 |
| 2014 | 30.03 | 10.70 | 0.36 |
| 2015 | 35.48 | 13.43 | 0.38 |
| 2016 | 35.60 | 13.49 | 0.38 |

#### Tabela 30

|  | Média | Desvio padrão | ADF-3 estat. | ADF-3 valor-p | ADF-2 estat. | ADF-2 valor-p | ADF-1 estat. | ADF-1 valor-p | KPSS(c) estat. | KPSS(c) valor-p | KPSS(ct) estat. | KPSS(ct) valor-p |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Yt | 34.646 | 12.914 | -3.531 | 0.036 | -3.637 | 0.005 | -0.708 | 0.409 | 2.059 | 0.01 | 0.778 | 0.01 |
| ∇Yt (d=1) | 0.012 | 13.745 | -13.444 | 0.000 | -13.418 | 0.000 | -13.420 | 0.000 | 0.041 | 0.10 | 0.027 | 0.10 |
| ∇₇Yt (D=1) | 0.015 | 8.620 | -12.011 | 0.000 | -11.980 | 0.000 | -11.982 | 0.000 | 0.036 | 0.10 | 0.015 | 0.10 |
| ∇∇₇Yt (d=1, D=1) | -0.004 | 11.057 | -19.283 | 0.000 | -19.285 | 0.000 | -19.288 | 0.000 | 0.047 | 0.10 | 0.017 | 0.10 |

#### Tabela 31

|  | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ACF | 0.176 | 0.039 | 0.064 | 0.027 | 0.038 | -0.053 | -0.426 | -0.058 | -0.008 | -0.033 | -0.028 | -0.049 | 0.001 | -0.020 |
| PACF | 0.176 | 0.008 | 0.058 | 0.006 | 0.032 | -0.071 | -0.424 | 0.093 | 0.014 | 0.020 | -0.005 | -0.016 | -0.013 | -0.252 |

#### Tabela 32

|  | 7 | 14 | 21 | 28 | 35 | 42 | 49 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ACF | -0.426 | -0.020 | -0.019 | -0.004 | 0.027 | -0.024 | 0.015 |
| PACF | -0.424 | -0.252 | -0.199 | -0.156 | -0.105 | -0.100 | -0.075 |

#### Tabela 33

|  | Original | Logaritmo |
| --- | ---: | ---: |
| dias úteis | 0.261 | 0.288 |
| fins de semana | 0.278 | 0.269 |

#### Tabela 34

|  | p | q | P | Q | parâmetros | AIC | AICc | BIC | todos \|z\|>1,96 | Ljung-Box (L=14) valor-p | convergiu |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 2 | 1 | 1 | 6 | 19347.084 | 19347.113 | 19382.929 | True | 0.247 | True |
| 2 | 2 | 2 | 1 | 1 | 7 | 19347.987 | 19348.026 | 19389.806 | False | 0.223 | True |
| 3 | 2 | 1 | 1 | 1 | 6 | 19349.146 | 19349.175 | 19384.991 | True | 0.145 | True |
| 4 | 2 | 2 | 0 | 1 | 6 | 19377.266 | 19377.295 | 19413.111 | True | 0.000 | True |
| 5 | 1 | 2 | 0 | 1 | 5 | 19378.135 | 19378.156 | 19408.006 | True | 0.000 | True |
| 6 | 2 | 1 | 0 | 1 | 5 | 19380.767 | 19380.788 | 19410.638 | True | 0.000 | True |
| 7 | 1 | 1 | 1 | 1 | 5 | 19386.429 | 19386.449 | 19416.300 | True | 0.000 | True |
| 8 | 1 | 1 | 0 | 1 | 4 | 19409.205 | 19409.219 | 19433.102 | True | 0.000 | True |
| 9 | 2 | 0 | 1 | 1 | 5 | 19569.230 | 19569.250 | 19599.100 | True | 0.000 | True |
| 10 | 2 | 0 | 0 | 1 | 4 | 19586.388 | 19586.402 | 19610.285 | True | 0.000 | True |

#### Tabela 35

|  | p | q | P | Q | parâmetros | AIC | AICc | BIC | todos \|z\|>1,96 | Ljung-Box (L=14) valor-p | convergiu |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 2 | 1 | 1 | 6 | 19204.980 | 19205.009 | 19240.825 | True | 0.464 | True |
| 2 | 2 | 1 | 1 | 1 | 6 | 19205.774 | 19205.803 | 19241.619 | True | 0.414 | True |
| 3 | 2 | 2 | 1 | 1 | 7 | 19206.867 | 19206.906 | 19248.686 | False | 0.360 | True |
| 4 | 1 | 2 | 0 | 1 | 5 | 19235.735 | 19235.756 | 19265.606 | True | 0.001 | True |
| 5 | 1 | 1 | 1 | 1 | 5 | 19236.698 | 19236.719 | 19266.569 | True | 0.000 | True |

#### Tabela 36

|  | estimativa | erro padrão | z | valor-p |
| --- | ---: | ---: | ---: | ---: |
| ar.L1 | 0.9859 | 0.0045 | 221.1545 | 0.0 |
| ma.L1 | -0.7704 | 0.0167 | -46.1577 | 0.0 |
| ma.L2 | -0.1109 | 0.0177 | -6.2595 | 0.0 |
| ar.S.L7 | 0.1240 | 0.0186 | 6.6521 | 0.0 |
| ma.S.L7 | -0.9483 | 0.0072 | -132.1824 | 0.0 |

#### Tabela 37

|  | Q | valor-p |
| --- | ---: | ---: |
| L=14 (=2m) | 8.7108 | 0.4644 |
| L=21 | 13.0071 | 0.6722 |
| L=28 | 22.0492 | 0.5173 |

#### Tabela 38

| Data | Resíduo (ln) | Dia | Admissões |
| --- | ---: | ---: | ---: |
| 2011-06-10 | -1.01 | sex | 14.0 |
| 2016-06-10 | -0.99 | sex | 14.0 |
| 2016-08-15 | -0.93 | seg | 15.0 |
| 2010-10-05 | -0.90 | ter | 19.0 |
| 2011-10-05 | -0.89 | qua | 15.0 |
| 2016-04-25 | -0.86 | seg | 20.0 |
| 2009-05-01 | -0.86 | sex | 12.0 |
| 2015-06-10 | -0.85 | qua | 17.0 |
| 2016-05-26 | -0.84 | qui | 19.0 |
| 2009-06-10 | -0.83 | qua | 11.0 |
| 2011-12-01 | -0.82 | qui | 17.0 |
| 2009-04-10 | -0.81 | sex | 17.0 |
| 2012-08-15 | -0.80 | qua | 14.0 |
| 2015-12-24 | -0.79 | qui | 20.0 |
| 2009-10-05 | -0.78 | seg | 21.0 |

#### Tabela 39

| Pressuposto | Resultado | Teste |
| --- | --- | --- |
| Média zero | −0,0003 (desvio padrão 0,206) | média amostral |
| Ausência de autocorrelação | não rejeitada: valores-p de 0,464 ($L=14$), 0,672 ($L=21$) e 0,517 ($L=28$) | Ljung-Box com `model_df` = $p+q+P+Q$ = 5 |
| Variância constante | desvio padrão entre 0,19 e 0,23 por ano e entre 0,18 e 0,22 por dia da semana | gráficos e desvios padrão por grupo |
| Normalidade | rejeitada: JB = 705, valor-p ≈ 10⁻¹⁵³ (assimetria −0,70; curtose 4,97) | Jarque-Bera |

#### Tabela 40

|  | Observado | Previsão SARIMA (ln) | IC 95% normal | IC 95% bootstrap | Holt-Winters aditivo (Q10) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2016-12-22 | 53 | 51.3 | [33.6 ; 75.1] | [31.5 ; 71.7] | 47.6 |
| 2016-12-23 | 45 | 51.6 | [33.4 ; 76.1] | [31.5 ; 72.9] | 51.2 |
| 2016-12-24 | 29 | 22.9 | [14.8 ; 33.9] | [14.1 ; 32.5] | 28.3 |
| 2016-12-25 | 32 | 24.2 | [15.6 ; 35.8] | [14.9 ; 34.1] | 28.6 |
| 2016-12-26 | 38 | 55.6 | [35.8 ; 82.6] | [33.0 ; 79.1] | 55.4 |
| 2016-12-27 | 57 | 54.8 | [35.2 ; 81.4] | [33.6 ; 78.0] | 53.5 |
| 2016-12-28 | 55 | 55.0 | [35.3 ; 81.9] | [32.4 ; 79.0] | 51.2 |
| 2016-12-29 | 50 | 48.9 | [30.9 ; 73.6] | [29.0 ; 71.1] | 47.6 |
| 2016-12-30 | 53 | 51.2 | [32.2 ; 77.3] | [30.5 ; 74.5] | 51.2 |
| 2016-12-31 | 39 | 23.1 | [14.5 ; 34.9] | [13.2 ; 33.3] | 28.3 |

#### Tabela 41

|  | ME | RMSE | MAE | MAPE | RMSE 1 passo (treino) |
| --- | ---: | ---: | ---: | ---: | ---: |
| SARIMA (ln) | 1.255 | 8.479 | 6.097 | 16.022 | 6.723 |
| SARIMA (escala original) | 1.319 | 6.895 | 5.355 | 13.080 | 6.754 |
| Holt-Winters aditivo (Q10) | 0.796 | 7.293 | 5.519 | 13.120 | 6.810 |
| Naïve sazonal (m=7) | -0.600 | 8.933 | 7.200 | 17.262 | NaN |

#### Tabela 42

| date | Observado | Erro SARIMA (ln) | Erro Holt-Winters |
| --- | ---: | ---: | ---: |
| 2016-12-22 (qui) | 53 | 1.7 | 5.4 |
| 2016-12-23 (sex) | 45 | -6.6 | -6.2 |
| 2016-12-24 (sáb) | 29 | 6.1 | 0.7 |
| 2016-12-25 (dom) | 32 | 7.8 | 3.4 |
| 2016-12-26 (seg) | 38 | -17.6 | -17.4 |
| 2016-12-27 (ter) | 57 | 2.2 | 3.5 |
| 2016-12-28 (qua) | 55 | -0.0 | 3.8 |
| 2016-12-29 (qui) | 50 | 1.1 | 2.4 |
| 2016-12-30 (sex) | 53 | 1.8 | 1.8 |
| 2016-12-31 (sáb) | 39 | 15.9 | 10.7 |

#### Tabela 43

|  | σ (ln) | assimetria | curtose | Jarque-Bera | Ljung-Box (L=14) valor-p | AIC + jacobiano |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Q11: treino corrigido, sem feriado | 0.206 | -0.700 | 4.973 | 705.354 | 0.464 | 19204.980 |
| Treino original, sem feriado | 0.221 | -0.948 | 6.210 | 1675.916 | 0.493 | 19600.682 |
| Treino original, com feriado | 0.190 | -0.265 | 4.101 | 179.668 | 0.819 | 18719.727 |

#### Tabela 44

|  | ME | RMSE | MAE | MAPE |
| --- | ---: | ---: | ---: | ---: |
| SARIMA (ln) + feriado | -0.205 | 8.988 | 6.293 | 16.589 |
| SARIMA (ln) | 1.255 | 8.479 | 6.097 | 16.022 |
| Holt-Winters aditivo (Q10) | 0.796 | 7.293 | 5.519 | 13.120 |

#### Tabela 45

|  | 22/12 (qui) | 23/12 (sex) | 24/12 (sáb) | 25/12 (dom) | 26/12 (seg) | 27/12 (ter) | 28/12 (qua) | 29/12 (qui) | 30/12 (sex) | 31/12 (sáb) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Observado | 53.0 | 45.0 | 29.0 | 32.0 | 38.0 | 57.0 | 55.0 | 50.0 | 53.0 | 39.0 |
| SARIMA (ln) + feriado | 54.1 | 52.7 | 23.2 | 24.0 | 57.9 | 56.4 | 55.9 | 52.9 | 52.6 | 23.4 |
| SARIMA (ln) | 51.3 | 51.6 | 22.9 | 24.2 | 55.6 | 54.8 | 55.0 | 48.9 | 51.2 | 23.1 |
| Holt-Winters aditivo | 47.6 | 51.2 | 28.3 | 28.6 | 55.4 | 53.5 | 51.2 | 47.6 | 51.2 | 28.3 |

### TP2 · Ponto 12

#### Tabela 46

|  | ME | RMSE | MAE | MAPE |
| --- | ---: | ---: | ---: | ---: |
| Holt-Winters aditivo (Q10) | -0.076 | 7.109 | 5.229 | 18.788 |
| SARIMA (ln) | -0.426 | 7.089 | 5.195 | 18.669 |
| SARIMA (escala original) | -0.234 | 7.108 | 5.241 | 18.804 |
| SARIMA (ln) + feriado | -0.255 | 6.227 | 4.711 | 16.265 |
| Naïve sazonal (m=7) | -0.093 | 8.562 | 6.250 | 21.601 |

#### Tabela 47

| h | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Holt-Winters aditivo (Q10) | 7.26 | 7.79 | 4.99 | 5.48 | 7.70 | 7.79 | 7.61 | 7.80 | 8.47 | 5.15 |
| SARIMA (ln) | 7.35 | 7.82 | 4.58 | 4.96 | 7.81 | 7.87 | 7.62 | 8.01 | 8.60 | 4.77 |
| SARIMA (escala original) | 7.30 | 7.82 | 4.81 | 5.21 | 7.76 | 7.84 | 7.65 | 7.89 | 8.55 | 5.01 |
| SARIMA (ln) + feriado | 6.54 | 6.56 | 4.48 | 4.96 | 6.98 | 6.40 | 6.78 | 7.08 | 7.08 | 4.63 |
| Naïve sazonal (m=7) | 9.42 | 9.31 | 5.46 | 5.79 | 9.66 | 9.28 | 9.46 | 9.52 | 10.07 | 5.78 |

#### Tabela 48

|  | Holt-Winters aditivo (Q10) | SARIMA (ln) | SARIMA (escala original) | SARIMA (ln) + feriado | Naïve sazonal (m=7) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Janelas com feriado | 8.976 | 9.084 | 9.071 | 6.104 | 10.061 |
| Janelas sem feriado | 5.951 | 5.909 | 5.920 | 5.794 | 7.394 |

#### Tabela 49

|  | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | Média (6 janelas) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Holt-Winters aditivo (Q10) | 6.27 | 15.66 | 6.67 | 11.49 | 14.37 | 7.29 | 10.29 |
| SARIMA (ln) | 5.48 | 16.06 | 6.68 | 10.58 | 15.37 | 8.48 | 10.44 |
| SARIMA (escala original) | 5.70 | 15.53 | 6.61 | 10.97 | 13.92 | 6.90 | 9.94 |
| SARIMA (ln) + feriado | 5.71 | 12.70 | 5.31 | 9.53 | 13.56 | 8.99 | 9.30 |
| Naïve sazonal (m=7) | 5.59 | 16.80 | 8.94 | 19.00 | 16.47 | 8.93 | 12.62 |

### TP1 · Resumo

#### Tabela 50

|  | ME | RMSE | MAE | MAPE |
| --- | ---: | ---: | ---: | ---: |
| Holt-Winters aditivo | 0.795 | 7.293 | 5.519 | 13.119 |
| Holt-Winters sem tendência (A,N,A) | 0.807 | 7.295 | 5.527 | 13.137 |
| Naïve sazonal (m=7) | -0.600 | 8.933 | 7.200 | 17.262 |
| Holt-Winters aditivo sobre log | 0.532 | 9.014 | 6.440 | 16.704 |
| Holt-Winters multiplicativo | 0.425 | 9.047 | 6.236 | 16.386 |
| AES simples | 2.954 | 9.971 | 9.071 | 20.845 |
| Média | 10.454 | 14.141 | 12.112 | 24.693 |
| Naïve | -20.900 | 22.967 | 20.900 | 54.026 |
| Deriva | -20.968 | 23.026 | 20.968 | 54.180 |

### TP1 · Ponto 1

#### Tabela 51

|  | date | day_of_week | day_of_year | is_weekend | NO2 | PM10 | PM2.5 | Minimum Temperature | Maximum Temperature | Mean Temperature | Relative Humidity | Surface Pressure | wind_speed_10m_mean | wind_dir_10m_mean | Hospital Admission |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2009-01-01 | 3 | 1 | False | 52.6 | 20.883333 | 8.954167 | 13.592402 | 14.959259 | 12.583405 | 95.814674 | 1016.214661 | 2.475313 | 178.073700 | 30 |
| 1 | 2009-01-02 | 4 | 2 | False | 107.1 | 18.387500 | 10.533333 | 13.823303 | 15.112823 | 12.981476 | 96.446190 | 1015.047485 | 1.843128 | 224.976547 | 36 |
| 2 | 2009-01-03 | 5 | 3 | True | 85.6 | 19.083333 | 8.929167 | 12.650830 | 13.826935 | 11.609039 | 86.376900 | 1013.746826 | 4.043954 | 303.972961 | 29 |
| 3 | 2009-01-04 | 6 | 4 | True | 77.9 | 19.637500 | 9.545833 | 12.068736 | 14.732208 | 10.619293 | 86.012428 | 1015.891968 | 2.883859 | 339.094513 | 28 |
| 4 | 2009-01-05 | 0 | 5 | False | 93.7 | 31.083333 | 12.225000 | 10.631892 | 11.859283 | 9.680817 | 73.702499 | 1015.567871 | 3.710683 | 341.350281 | 52 |

#### Tabela 52

|  | date | day_of_week | day_of_year | is_weekend | NO2 | PM10 | PM2.5 | Minimum Temperature | Maximum Temperature | Mean Temperature | Relative Humidity | Surface Pressure | wind_speed_10m_mean | wind_dir_10m_mean | Hospital Admission |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2009-01-01 | 3 | 1 | False | 52.6 | 20.883333 | 8.954167 | 12.583405 | 14.959259 | 13.592402 | 95.814674 | 1016.214661 | 2.475313 | 178.073700 | 30 |
| 1 | 2009-01-02 | 4 | 2 | False | 107.1 | 18.387500 | 10.533333 | 12.981476 | 15.112823 | 13.823303 | 96.446190 | 1015.047485 | 1.843128 | 224.976547 | 36 |
| 2 | 2009-01-03 | 5 | 3 | True | 85.6 | 19.083333 | 8.929167 | 11.609039 | 13.826935 | 12.650830 | 86.376900 | 1013.746826 | 4.043954 | 303.972961 | 29 |
| 3 | 2009-01-04 | 6 | 4 | True | 77.9 | 19.637500 | 9.545833 | 10.619293 | 14.732208 | 12.068736 | 86.012428 | 1015.891968 | 2.883859 | 339.094513 | 28 |
| 4 | 2009-01-05 | 0 | 5 | False | 93.7 | 31.083333 | 12.225000 | 9.680817 | 11.859283 | 10.631892 | 73.702499 | 1015.567871 | 3.710683 | 341.350281 | 52 |

#### Tabela 53

|  | date | PM10 | PM2.5 |
| --- | ---: | ---: | ---: |
| 1060 | 2011-11-27 | 23.239674 | 26.009470 |
| 1062 | 2011-11-29 | 26.404107 | 34.241653 |
| 1087 | 2011-12-24 | 10.608333 | 11.886669 |
| 1285 | 2012-07-09 | 11.538426 | 11.756664 |
| 1508 | 2013-02-17 | 10.541667 | 11.014139 |
| 1510 | 2013-02-19 | 10.900000 | 12.694795 |
| 2014 | 2014-07-08 | 13.820833 | 14.410714 |
| 2024 | 2014-07-18 | 12.758333 | 12.861670 |
| 2341 | 2015-05-31 | 12.887500 | 15.702941 |
| 2571 | 2016-01-16 | 10.020833 | 10.970833 |
| 2786 | 2016-08-18 | 11.695833 | 12.716866 |
| 2811 | 2016-09-12 | 11.391888 | 13.391401 |
| 2812 | 2016-09-13 | 12.051241 | 14.275177 |

#### Tabela 54

|  | Média antes | Média depois | DP antes | DP depois | Dif. média | Dif. DP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PM10 | 25.5041 | 25.5359 | 11.2078 | 11.1873 | 0.0318 | 0.0205 |
| PM2.5 | 12.5850 | 12.5749 | 6.3746 | 6.3677 | 0.0101 | 0.0069 |

### TP1 · Ponto 3

#### Tabela 55

|  | mean | std | CV | skew | min | 25% | 50% | 75% | max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| NO2 | 75.464857 | 30.830179 | 0.408537 | -0.282530 | 5.700000 | 50.025000 | 78.100000 | 103.800000 | 119.800000 |
| PM10 | 25.535885 | 11.187305 | 0.438101 | 0.914642 | 3.462500 | 17.265625 | 23.395833 | 31.456696 | 65.735897 |
| PM2.5 | 12.574891 | 6.367738 | 0.506385 | 0.865066 | 1.677516 | 7.942708 | 11.506548 | 16.166667 | 35.312500 |
| Minimum Temperature | 13.882926 | 3.879310 | 0.279430 | -0.228906 | 1.347076 | 10.877075 | 13.963470 | 17.169434 | 24.357697 |
| Maximum Temperature | 20.000316 | 5.216489 | 0.260820 | 0.359610 | 8.032867 | 15.579834 | 19.273834 | 24.163696 | 35.850006 |
| Mean Temperature | 16.625370 | 4.249817 | 0.255622 | 0.111647 | 5.492554 | 13.083176 | 16.432997 | 20.112274 | 28.859091 |
| Relative Humidity | 75.636263 | 9.786427 | 0.129388 | -0.603857 | 35.500263 | 69.809130 | 76.518791 | 82.656328 | 98.375763 |
| Surface Pressure | 1014.427259 | 6.474616 | 0.006383 | -0.334248 | 979.601257 | 1011.183899 | 1014.359131 | 1017.728119 | 1037.009644 |
| wind_speed_10m_mean | 4.032609 | 1.831427 | 0.454155 | 0.257920 | 0.092978 | 2.660017 | 3.949816 | 5.298003 | 11.043893 |
| wind_dir_10m_mean | 241.860048 | 118.876084 | 0.491508 | -0.871751 | 0.005127 | 165.554127 | 297.483643 | 339.531754 | 359.954773 |
| Hospital Admission | 34.588638 | 13.037979 | 0.376944 | 0.142393 | 9.000000 | 23.000000 | 35.000000 | 45.000000 | 76.000000 |

#### Tabela 56

|  | Variável | Limite inferior | Limite superior | Outliers (1,5·IQ) | Extremos (3·IQ) | Meses mais frequentes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | NO2 | -30.6 | 184.5 | 0 | 0 | [] |
| 1 | PM10 | -4.0 | 52.7 | 77 | 0 | [10, 2, 3] |
| 2 | PM2.5 | -4.4 | 28.5 | 58 | 0 | [10, 12, 1] |
| 3 | Minimum Temperature | 1.4 | 26.6 | 1 | 0 | [1] |
| 4 | Maximum Temperature | 2.7 | 37.0 | 0 | 0 | [] |
| 5 | Mean Temperature | 2.5 | 30.7 | 0 | 0 | [] |
| 6 | Relative Humidity | 50.5 | 101.9 | 51 | 0 | [9, 7, 3] |
| 7 | Surface Pressure | 1001.4 | 1027.5 | 168 | 13 | [12, 1, 2] |
| 8 | wind_speed_10m_mean | -1.3 | 9.3 | 11 | 0 | [3, 1, 2] |
| 9 | Hospital Admission | -10.0 | 78.0 | 0 | 0 | [] |

### TP1 · Ponto 6

#### Tabela 57

|  | seg | ter | qua | qui | sex | sáb | dom |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Clássica | 7.0 | 7.8 | 4.9 | 4.4 | 3.7 | -14.5 | -13.3 |
| STL 2009 | 6.2 | 8.5 | 3.7 | 5.9 | 3.6 | -14.9 | -13.1 |
| STL 2010 | 6.4 | 8.3 | 4.1 | 5.5 | 3.6 | -14.8 | -13.1 |
| STL 2011 | 6.6 | 8.1 | 4.4 | 5.0 | 3.6 | -14.7 | -13.2 |
| STL 2012 | 6.9 | 7.9 | 4.8 | 4.6 | 3.7 | -14.5 | -13.2 |
| STL 2013 | 7.1 | 7.7 | 5.1 | 4.2 | 3.7 | -14.4 | -13.3 |
| STL 2014 | 7.3 | 7.4 | 5.4 | 3.7 | 3.7 | -14.3 | -13.3 |
| STL 2015 | 7.6 | 7.2 | 5.8 | 3.3 | 3.7 | -14.2 | -13.4 |
| STL 2016 | 7.8 | 7.0 | 6.1 | 2.9 | 3.7 | -14.1 | -13.5 |

#### Tabela 58

| date | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Média anual da tendência (STL) | 36.7 | 37.2 | 37.2 | 36.5 | 27.7 | 30.1 | 35.4 | 35.9 |

### TP1 · Ponto 7

#### Tabela 59

| | Limite inferior | Limite superior | Abaixo | Acima |
| --- | --- | --- | --- | --- |
| Clássica | -16,2 | 16,3 | 41 | 19 |
| STL | -16,3 | 16,4 | 43 | 18 |

#### Tabela 60

|  | Clássica | STL |
| --- | ---: | ---: |
| Limite inferior | -16.2 | -16.3 |
| Limite superior | 16.3 | 16.4 |
| Outliers abaixo | 41.0 | 43.0 |
| Outliers acima | 19.0 | 18.0 |
| Extremos (3·IQ) | 1.0 | 1.0 |

#### Tabela 61

| date | Resíduo | Dia da semana | Admissões |
| --- | ---: | ---: | ---: |
| 2016-02-09 | -30.5 | ter | 14 |
| 2014-11-09 | 27.7 | dom | 60 |
| 2012-05-01 | -27.1 | ter | 12 |
| 2010-10-05 | -26.0 | ter | 19 |
| 2010-11-01 | -25.2 | seg | 17 |
| 2012-12-25 | -25.1 | ter | 17 |
| 2011-11-01 | -23.8 | ter | 15 |
| 2009-12-01 | -23.8 | ter | 23 |
| 2011-12-01 | -23.5 | qui | 17 |
| 2016-04-25 | -23.0 | seg | 20 |

#### Tabela 62

|  | seg | ter | qua | qui | sex | sáb | dom |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Abaixo | 10 | 11 | 6 | 8 | 8 | 0 | 0 |
| Acima | 3 | 4 | 3 | 3 | 2 | 2 | 1 |

#### Tabela 63

|  | Outliers (1,5·IQ) |
| --- | ---: |
| Admissões originais (3.2) | 0 |
| Resíduo da clássica | 60 |
| Resíduo da STL | 61 |

#### Tabela 64

|  | Dia da semana | Admissões | Resíduo STL | Sentido |
| --- | ---: | ---: | ---: | ---: |
| 01/01/2010 | sex | 19 | -20.2 | abaixo |
| 16/02/2010 | ter | 28 | -20.6 | abaixo |
| 12/05/2010 | qua | 58 | 18.7 | acima |
| 01/11/2010 | seg | 17 | -25.2 | abaixo |
| 08/03/2011 | ter | 27 | -20.8 | abaixo |
| 25/04/2011 | seg | 21 | -19.0 | abaixo |
| 13/06/2011 | seg | 17 | -16.9 | abaixo |
| 23/06/2011 | qui | 17 | -21.2 | abaixo |
| 15/08/2011 | seg | 14 | -18.8 | abaixo |
| 01/11/2011 | ter | 15 | -23.8 | abaixo |
| 07/02/2012 | ter | 76 | 18.5 | acima |
| 06/04/2012 | sex | 18 | -19.8 | abaixo |
| 25/04/2012 | qua | 16 | -20.3 | abaixo |
| 01/05/2012 | ter | 12 | -27.1 | abaixo |
| 07/06/2012 | qui | 13 | -21.7 | abaixo |
| 05/10/2012 | sex | 13 | -22.3 | abaixo |
| 01/11/2012 | qui | 17 | -21.2 | abaixo |
| 25/12/2012 | ter | 17 | -25.1 | abaixo |
| 29/01/2013 | ter | 67 | 17.8 | acima |
| 04/01/2014 | sáb | 41 | 19.5 | acima |
| 09/11/2014 | dom | 60 | 27.7 | acima |
| 03/04/2015 | sex | 14 | -20.7 | abaixo |
| 09/02/2016 | ter | 14 | -30.5 | abaixo |
| 04/04/2016 | seg | 66 | 19.1 | acima |

### TP1 · Ponto 8

#### Tabela 65

| date | Yt-1 | Yt (real) | Ŷt = Yt-1 (naïve) |
| --- | ---: | ---: | ---: |
| 2016-12-22 | 66.0 | 53 | 66.0 |
| 2016-12-23 | 53.0 | 45 | 53.0 |
| 2016-12-24 | 45.0 | 29 | 45.0 |
| 2016-12-25 | 29.0 | 32 | 29.0 |
| 2016-12-26 | 32.0 | 38 | 32.0 |
| 2016-12-27 | 38.0 | 57 | 38.0 |
| 2016-12-28 | 57.0 | 55 | 57.0 |
| 2016-12-29 | 55.0 | 50 | 55.0 |
| 2016-12-30 | 50.0 | 53 | 50.0 |
| 2016-12-31 | 53.0 | 39 | 53.0 |

#### Tabela 66

| date | Yt-1 | Yt (real) | Ŷt = Yt-1 (naïve) |
| --- | ---: | ---: | ---: |
| 2016-12-22 | 66.0 | 53 | 66.0 |
| 2016-12-23 | 53.0 | 45 | 53.0 |
| 2016-12-24 | 45.0 | 29 | 45.0 |
| 2016-12-25 | 29.0 | 32 | 29.0 |
| 2016-12-26 | 32.0 | 38 | 32.0 |
| 2016-12-27 | 38.0 | 57 | 38.0 |
| 2016-12-28 | 57.0 | 55 | 57.0 |
| 2016-12-29 | 55.0 | 50 | 55.0 |
| 2016-12-30 | 50.0 | 53 | 50.0 |
| 2016-12-31 | 53.0 | 39 | 53.0 |

### TP1 · Ponto 9

#### Tabela 67

|  | alpha (nível) | beta (tendência) | gamma (sazonalidade) |
| --- | ---: | ---: | ---: |
| Holt-Winters aditivo (A,A,A) | 0.124 | 0.0 | 0.081 |
| Holt-Winters sem tendência (A,N,A) | 0.124 | NaN | 0.081 |
| Holt-Winters multiplicativo (A,A,M) | 0.126 | 0.0 | 0.055 |
| Holt-Winters aditivo sobre log | 0.120 | 0.0 | 0.073 |

### TP1 · Ponto 10

#### Tabela 68

|  | ME | RMSE | MAE | MAPE |
| --- | ---: | ---: | ---: | ---: |
| Holt-Winters aditivo | 0.795 | 7.293 | 5.519 | 13.119 |
| Holt-Winters sem tendência (A,N,A) | 0.807 | 7.295 | 5.527 | 13.137 |
| Naïve sazonal (m=7) | -0.600 | 8.933 | 7.200 | 17.262 |
| Holt-Winters aditivo sobre log | 0.532 | 9.014 | 6.440 | 16.704 |
| Holt-Winters multiplicativo | 0.425 | 9.047 | 6.236 | 16.386 |
| AES simples | 2.954 | 9.971 | 9.071 | 20.845 |
| Média | 10.454 | 14.141 | 12.112 | 24.693 |
| Naïve | -20.900 | 22.967 | 20.900 | 54.026 |
| Deriva | -20.968 | 23.026 | 20.968 | 54.180 |

#### Tabela 69

| Pressuposto | Resultado | Teste |
| --- | --- | --- |
| Média zero | aproximadamente 0 | — |
| Ausência de autocorrelação | rejeitada | Ljung-Box (\(L=2m=14\)) |
| Normalidade | rejeitada | Jarque-Bera |

### TP3 · Ponto 13

#### Tabela 70

| Passo | O que se fez | O que se viu | Decisão |
| --- | --- | --- | --- |
| 1 | Observar as admissões e as 10 variáveis no tempo | O NO2 acompanha as admissões e as temperaturas variam ao contrário | Medir a ligação |
| 2 | Matriz de correlações | NO2 0,37; temperaturas entre -0,26 e -0,28; há variáveis quase iguais | A direção do vento passa a seno e cosseno |
| 3 | Retirar variáveis repetidas | Temperaturas entre 0,88 e 0,97; PM10 e PM2.5 0,87 | Ficam a temperatura média e a PM10 |
| 4 | Separar o dia da semana e a época do ano | Nenhuma correlação passa de 0,08 | O modelo tem de tratar os dois |
| 5 | Testar a estacionariedade | O ADF dá todas como estacionárias, mas o gráfico do NO2 mostra um ciclo anual | Diferença de 7 dias (D = 1) em todas |
| 6 | Regressão linear com 8 variáveis | R² = 0,228; 32 admissões ao fim de semana quando houve 21; resíduos autocorrelacionados | É preciso modelar os erros |
| 7 | Juntar o SARIMA do ponto 11 | 20,7 ao fim de semana (houve 20,6); Ljung-Box valor-p 0,407 | Passa a ser a base |
| 8 | Comparar com o SARIMA sem variáveis | Erro médio 5,03 → 5,00; AICc 19177,33 → 19137,99 | As variáveis ajudam pouco, mas ficam |
| 9 | Juntar lags de 1 a 3 dias | O AICc sobe 10,7, 19,9 e 29,7 pontos | Só os valores do próprio dia |
| 10 | Retirar variáveis uma a uma | AICc 19137,99 → 19134,12 | Saem a pressão, a temperatura média e a PM10 |
| 11 | Comparar ordens dos erros | (1,0,2)(1,1,1)₇ continua a ter o menor AICc | Mantém-se a ordem |
| 12 | Marcar os 50 feriados em dia útil não corrigidos | AICc desce 487 pontos; erro médio 5,00 → 4,71 | Entra a coluna dos feriados |
| 13 | Voltar a retirar cada variável | Sem a humidade o AICc fica em 18646,19 | Sai a humidade |
| 14 | Um lag de cada vez, de 1 a 7 dias | 10 de 49 baixam o AICc, no máximo 3,9 pontos | Mantém-se o modelo |
| 15 | Diagnosticar os resíduos | Sem autocorrelação (valor-p 0,643 e 0,796); normalidade rejeitada | Intervalos por *bootstrap* |
| 16 | Prever os 10 dias, *ex-post* | RMSE 8,73 e MAE 5,96; 26/12 e 31/12 somam 80% do erro quadrático | O teste avalia, não muda o modelo |

#### Tabela 71

|  | ADF na série original | ADF com a diferença de 7 dias |
| --- | ---: | ---: |
| Admissões | Estacionária (0,036) | Estacionária (< 0,001) |
| NO2 | Estacionária (0,001) | Estacionária (< 0,001) |
| PM10 | Estacionária (< 0,001) | Estacionária (< 0,001) |
| Temperatura média | Estacionária (0,023) | Estacionária (< 0,001) |
| Humidade relativa | Estacionária (< 0,001) | Estacionária (< 0,001) |
| Pressão à superfície | Estacionária (< 0,001) | Estacionária (< 0,001) |
| Velocidade do vento | Estacionária (< 0,001) | Estacionária (< 0,001) |
| Direção do vento (seno) | Estacionária (< 0,001) | Estacionária (< 0,001) |
| Direção do vento (cosseno) | Estacionária (< 0,001) | Estacionária (< 0,001) |

#### Tabela 72

| Variável | Decisão | Porquê |
|---|---|---|
| Temperatura mínima | Sai | Quase igual à média (0,96) |
| Temperatura máxima | Sai | Quase igual à média (0,97) |
| PM2.5 | Sai | Quase igual à PM10 (0,87) |
| PM10 | Vai ao modelo | De 0,24 para 0,08 |
| NO2 | Vai ao modelo | De 0,37 para 0,07 |
| Temperatura média | Vai ao modelo | De -0,27 para 0,03 |
| Humidade relativa | Vai ao modelo | De 0,09 para -0,03 |
| Pressão à superfície | Vai ao modelo | De 0,09 para 0,02 |
| Velocidade do vento | Vai ao modelo | De -0,03 para -0,01 |
| Direção do vento (seno e cosseno) | Vai ao modelo | Seno de 0,12 para 0,06; cosseno de -0,07 para 0,01 |

#### Tabela 73

|  | NO2 (µg/m³) | Temperatura média (°C) | Admissões calculadas | Admissões observadas |
| --- | ---: | ---: | ---: | ---: |
| Sexta, 23/04/2010 | 80 | 16,2 | 33 | 47 |
| Sábado, 24/04/2010 | 78 | 16,0 | 33 | 27 |

#### Tabela 74

```text
Teste de Ljung-Box (14 lags): estatística = 3620,5 | valor-p < 0,001
R² = 0,228
```

|  | Valor-p do coeficiente |
| --- | ---: |
| NO2 | < 0,001 |
| PM10 | < 0,001 |
| Temperatura média | < 0,001 |
| Humidade relativa | < 0,001 |
| Pressão à superfície | 0,090 |
| Velocidade do vento | < 0,001 |
| Direção do vento (seno) | < 0,001 |
| Direção do vento (cosseno) | < 0,001 |

#### Tabela 75

|  | Admissões observadas | Só a regressão | Só o SARIMA | Regressão com o SARIMA |
| --- | ---: | ---: | ---: | ---: |
| Segunda a sexta | 40,2 | 36,0 | 40,4 | 40,4 |
| Sábado e domingo | 20,6 | 32,0 | 20,8 | 20,7 |

#### Tabela 76

|  | Estatística de Ljung-Box | Valor-p |
| --- | ---: | ---: |
| Só a regressão | 3599,4 | < 0,001 |
| Regressão com o SARIMA | 9,3 | 0,407 |

#### Tabela 77

|  | Erro médio absoluto (admissões) | RMSE (admissões) | AICc (escala das admissões) |
| --- | ---: | ---: | ---: |
| Só o SARIMA | 5,03 | 6,706 | 19177,33 |
| Regressão com o SARIMA | 5,00 | 6,646 | 19137,99 |

#### Tabela 78

|  | Mudança das variáveis | Erro do SARIMA sozinho |
| --- | ---: | ---: |
| Média sem sinal (admissões) | 0,78 | 5,03 |
| Dias acima de 1 admissão | 28,6% | 85,9% |
| Dias acima de 2 admissões | 6,2% | 72,8% |
| Dias acima de 5 admissões | 0,0% | 39,8% |

```text
Dias em que o erro fica menor com as variáveis: 52,7%
```

#### Tabela 79

|  | Erro médio absoluto (admissões) | RMSE (admissões) | Ljung-Box (14 lags), valor-p |
| --- | ---: | ---: | ---: |
| Só o próprio dia | 5,00 | 6,646 | 0,407 |
| 1 dia para trás | 5,00 | 6,643 | 0,426 |
| 2 dias para trás | 4,99 | 6,637 | 0,379 |
| 3 dias para trás | 4,98 | 6,628 | 0,393 |

#### Tabela 80

|  | AICc (escala das admissões) |
| --- | ---: |
| Com as 7 variáveis | 19137,99 |
| Sem Pressão à superfície (além das anteriores) | 19136,04 |
| Sem Temperatura média (além das anteriores) | 19134,29 |
| Sem PM10 (além das anteriores) | 19134,12 |

#### Tabela 81

|  | AICc (escala das admissões) | Ljung-Box (14 lags), valor-p |
| --- | ---: | ---: |
| (1,0,2)(1,1,1)7 | 19134,12 | 0,419 |
| (2,0,1)(1,1,1)7 | 19134,94 | 0,371 |
| (2,0,2)(1,1,1)7 | 19135,70 | 0,325 |
| (1,0,1)(1,1,1)7 | 19159,40 | < 0,001 |
| (1,0,2)(0,1,1)7 | 19163,52 | < 0,001 |
| (0,0,2)(1,1,1)7 | 19373,68 | < 0,001 |
| (1,0,2)(1,1,0)7 | 19858,62 | < 0,001 |

#### Tabela 82

|  | AICc (escala das admissões) | Erro médio absoluto (admissões) | RMSE (admissões) | Ljung-Box (14 lags), valor-p | Efeito num dia marcado |
| --- | ---: | ---: | ---: | ---: | ---: |
| Sem coluna de feriados | 19134,12 | 5,00 | 6,653 | 0,419 | não tem |
| Coluna com todos os feriados | 18858,29 | 4,84 | 6,317 | 0,467 | -29% |
| Coluna só com os dias úteis não corrigidos | 18647,03 | 4,71 | 6,177 | 0,593 | -45% |

#### Tabela 83

| Modelo | AICc (escala das admissões) | Erro médio absoluto (admissões) | RMSE (admissões) | Ljung-Box (14 lags), valor-p |
| --- | ---: | ---: | ---: | ---: |
| Com a humidade | 18647,03 | 4,709 | 6,177 | 0,593 |
| Sem a humidade | 18646,19 | 4,708 | 6,176 | 0,643 |

```text
Ao tirar a humidade, o valor calculado para cada dia muda em média 0,10 admissões e no máximo 0,73
```

#### Tabela 84

```text
Baixam o AICc: 10 de 49 modelos
```

| Variável | Lag (dias) | Diferença de AICc | Diferença no erro médio (admissões) | Contributo para o modelo |
| --- | ---: | ---: | ---: | ---: |
| Temperatura média | 7 | -3,86 | -0,006 | Reduzido |
| Temperatura média | 6 | -3,63 | 0,003 | Reduzido |
| Temperatura média | 5 | -2,79 | 0,001 | Reduzido |
| NO2 | 1 | -2,29 | -0,001 | Reduzido |
| Humidade relativa | 7 | -1,72 | 0,004 | Residual |
| Direção do vento | 3 | -0,63 | -0,003 | Residual |
| Velocidade do vento | 4 | -0,25 | -0,003 | Residual |
| Pressão à superfície | 2 | -0,16 | 0,002 | Residual |
| NO2 | 6 | -0,10 | -0,002 | Residual |
| Velocidade do vento | 1 | -0,01 | -0,001 | Residual |

```text
Contributo: elevado se o AICc baixa mais de 10 pontos, reduzido entre 2 e 10, residual até 2
```

#### Tabela 85

|  | Valor ou estatística do teste | Valor-p |
| --- | ---: | ---: |
| Média dos resíduos | -0,0006 |  |
| Desvio padrão dos resíduos | 0,187 |  |
| Teste de Ljung-Box (14 lags) | 6,9 | 0,643 |
| Teste de Ljung-Box (28 lags) | 17,3 | 0,796 |
| Teste de Jarque-Bera | 157,4 | < 0,001 |

#### Tabela 86

| Desvio padrão dos resíduos | Segunda a sexta | Sábado e domingo | Todos os dias |
| --- | ---: | ---: | ---: |
| 2009 | 0,196 | 0,216 | 0,201 |
| 2010 | 0,178 | 0,224 | 0,192 |
| 2011 | 0,147 | 0,218 | 0,170 |
| 2012 | 0,166 | 0,228 | 0,186 |
| 2013 | 0,183 | 0,188 | 0,187 |
| 2014 | 0,207 | 0,210 | 0,209 |
| 2015 | 0,155 | 0,213 | 0,177 |
| 2016 | 0,171 | 0,182 | 0,174 |
| Todos os anos | 0,177 | 0,211 | 0,187 |

#### Tabela 87

```text
Vésperas de Natal e de Ano Novo em dia útil: 12 dias, em 12 o modelo calcula a mais, erro médio de 15,5 admissões
```

#### Tabela 88

| date | dia | observado | previsto | erro | IC inf. (bootstrap) | IC sup. (bootstrap) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 22/12 | qui | 53 | 53.5 | -0.5 | 35.4 | 74.0 |
| 23/12 | sex | 45 | 52.0 | -7.0 | 33.8 | 72.6 |
| 24/12 | sáb | 29 | 22.8 | 6.2 | 15.1 | 31.7 |
| 25/12 | dom | 32 | 24.4 | 7.6 | 16.0 | 34.0 |
| 26/12 | seg | 38 | 57.5 | -19.5 | 37.3 | 80.6 |
| 27/12 | ter | 57 | 56.4 | 0.6 | 36.6 | 79.0 |
| 28/12 | qua | 55 | 55.6 | -0.6 | 36.0 | 77.8 |
| 29/12 | qui | 50 | 52.1 | -2.1 | 33.5 | 74.3 |
| 30/12 | sex | 53 | 53.3 | -0.3 | 34.4 | 76.3 |
| 31/12 | sáb | 39 | 23.8 | 15.2 | 15.1 | 34.0 |

```text
Intervalo a 95% normal: 8/10 observações dentro | amplitude média = 34.5
Intervalo a 95% bootstrap: 9/10 observações dentro | amplitude média = 34.1
```

#### Tabela 89

|  | ME | RMSE | MAE | MAPE |
| --- | ---: | ---: | ---: | ---: |
| SARIMA (escala original) (Q11) | 1.319 | 6.895 | 5.355 | 13.080 |
| Holt-Winters aditivo (Q10) | 0.796 | 7.293 | 5.519 | 13.120 |
| SARIMA (ln) (Q11) | 1.255 | 8.479 | 6.097 | 16.022 |
| Regressão dinâmica (Q13) | -0.032 | 8.730 | 5.963 | 15.887 |
| Naïve sazonal (m=7) | -0.600 | 8.933 | 7.200 | 17.262 |
| SARIMA (ln) + feriado (Q11) | -0.205 | 8.988 | 6.293 | 16.589 |

```text
Peso dos dois maiores erros no erro quadrático: 80% | ['26/12', '31/12']
```

### TP3 · Ponto 14

#### Tabela 90

|  | coeficiente (statsmodels) | erro padrão | z | desvio padrão do treino | coeficiente por unidade original |
| --- | ---: | ---: | ---: | ---: | ---: |
| NO2 | 0.024089 | 0.005619 | 4.286783 | 30.844080 | 0.000781 |
| Velocidade do vento | 0.009572 | 0.004861 | 1.969112 | 1.832946 | 0.005222 |
| Direção do vento (seno) | 0.005322 | 0.004025 | 1.322266 | 0.539391 | 0.009866 |
| Direção do vento (cosseno) | -0.008377 | 0.003879 | -2.159485 | 0.672068 | -0.012464 |
| Feriado | -0.605578 | 0.022645 | -26.741934 | — | -0.605578 |
| ar.L1 | 0.986499 | 0.004095 | 240.912192 | — | — |
| ma.L1 | -0.817556 | 0.017569 | -46.533966 | — | — |
| ma.L2 | -0.060043 | 0.017824 | -3.368631 | — | — |
| ar.S.L7 | 0.094098 | 0.018481 | 5.091597 | — | — |
| ma.S.L7 | -0.942188 | 0.007114 | -132.438663 | — | — |
| sigma2 | 0.034891 | 0.000773 | 45.158333 | — | — |

### TP3 · Ponto 15

#### Tabela 91

| acrescenta | AICc | β | z | ΔAICc |
| --- | ---: | ---: | ---: | ---: |
| (nenhuma) | -510.858 | — | — | — |
| feriado | -1391.804 | -0.693 | -40.623 | -880.946 |
| natal_tol | -1497.742 | -0.570 | -12.567 | -105.938 |
| vespera | -1516.897 | -0.116 | -4.357 | -19.155 |
| agosto | -1537.081 | -0.099 | -4.949 | -20.184 |

#### Tabela 92

| K | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| AICc | -1537.1 | -1583.4 | -1590.4 | -1594.1 | -1599.3 | -1597.3 | -1596.9 | -1594.0 |

```text
Número de harmónicos anuais escolhido (menor AICc): 4
```

#### Tabela 93

|  | ME | RMSE | MAE | MAPE |
| --- | ---: | ---: | ---: | ---: |
| Regressão: só calendário | -0.313 | 5.991 | 4.527 | 15.513 |
| SARIMA (ln) + feriado | -0.255 | 6.227 | 4.711 | 16.265 |
| Regressão dinâmica (Q13) | -0.327 | 6.573 | 4.833 | 17.038 |
| Regressão dinâmica (Q13) ex-ante | -0.404 | 6.614 | 4.853 | 17.209 |
| SARIMA (ln) | -0.426 | 7.089 | 5.195 | 18.669 |
| Holt-Winters aditivo (Q10) | -0.076 | 7.109 | 5.229 | 18.788 |
| Naïve sazonal (m=7) | -0.093 | 8.562 | 6.250 | 21.601 |

#### Tabela 94

RMSE por horizonte:

|  | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Holt-Winters aditivo (Q10) | 7.26 | 7.79 | 4.99 | 5.48 | 7.70 | 7.79 | 7.61 | 7.80 | 8.47 | 5.15 |
| SARIMA (ln) | 7.35 | 7.82 | 4.58 | 4.96 | 7.81 | 7.87 | 7.62 | 8.01 | 8.60 | 4.77 |
| SARIMA (ln) + feriado | 6.54 | 6.56 | 4.48 | 4.96 | 6.98 | 6.40 | 6.78 | 7.08 | 7.08 | 4.63 |
| Naïve sazonal (m=7) | 9.42 | 9.31 | 5.46 | 5.79 | 9.66 | 9.28 | 9.46 | 9.52 | 10.07 | 5.78 |
| Regressão dinâmica (Q13) | 6.89 | 7.07 | 4.42 | 4.95 | 7.22 | 7.27 | 7.07 | 7.45 | 7.70 | 4.55 |
| Regressão dinâmica (Q13) ex-ante | 6.91 | 7.13 | 4.48 | 4.93 | 7.29 | 7.31 | 7.07 | 7.48 | 7.78 | 4.62 |
| Regressão: só calendário | 6.39 | 6.41 | 4.24 | 4.72 | 6.61 | 6.36 | 6.63 | 6.77 | 6.70 | 4.25 |

```text
Regressão dinâmica (Q13) vs SARIMA (ln) + feriado: melhor em 47.7% das origens | diferença média do RMSE por origem = -0.274 | Wilcoxon valor-p = 0.322
Regressão dinâmica (Q13) vs Holt-Winters aditivo (Q10): melhor em 62.4% das origens | diferença média do RMSE por origem = 0.493 | Wilcoxon valor-p = 5.75e-09
Regressão dinâmica (Q13) ex-ante vs Regressão dinâmica (Q13): melhor em 42.6% das origens | diferença média do RMSE por origem = -0.032 | Wilcoxon valor-p = 0.0337
Regressão: só calendário vs Regressão dinâmica (Q13): melhor em 56.6% das origens | diferença média do RMSE por origem = 0.470 | Wilcoxon valor-p = 0.000161
Regressão: só calendário vs SARIMA (ln) + feriado: melhor em 56.2% das origens | diferença média do RMSE por origem = 0.195 | Wilcoxon valor-p = 0.00559
```

#### Tabela 95

Janelas com feriado em dia útil: 58 de 258. RMSE médio por origem:

|  | Janelas com feriado | Janelas sem feriado |
| --- | ---: | ---: |
| Holt-Winters aditivo (Q10) | 8.976 | 5.951 |
| SARIMA (ln) | 9.084 | 5.909 |
| SARIMA (ln) + feriado | 6.104 | 5.794 |
| Naïve sazonal (m=7) | 10.061 | 7.394 |
| Regressão dinâmica (Q13) | 7.343 | 5.789 |
| Regressão dinâmica (Q13) ex-ante | 7.444 | 5.801 |
| Regressão: só calendário | 5.466 | 5.727 |

#### Tabela 96

RMSE na janela 22 a 31 de dezembro:

|  | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | Média (6 janelas) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Holt-Winters aditivo (Q10) | 6.27 | 15.66 | 6.67 | 11.49 | 14.37 | 7.29 | 10.29 |
| SARIMA (ln) | 5.48 | 16.06 | 6.68 | 10.58 | 15.37 | 8.48 | 10.44 |
| SARIMA (escala original) | 5.70 | 15.53 | 6.61 | 10.97 | 13.92 | 6.90 | 9.94 |
| SARIMA (ln) + feriado | 5.71 | 12.70 | 5.31 | 9.53 | 13.56 | 8.99 | 9.30 |
| Naïve sazonal (m=7) | 5.59 | 16.80 | 8.94 | 19.00 | 16.47 | 8.93 | 12.62 |
| Regressão dinâmica (Q13) | 5.56 | 15.64 | 5.39 | 10.40 | 12.70 | 8.73 | 9.74 |
| Regressão dinâmica (Q13) ex-ante | 5.91 | 15.97 | 5.33 | 9.80 | 13.22 | 8.65 | 9.81 |
| Regressão: só calendário | 6.84 | 5.90 | 4.97 | 7.42 | 10.19 | 9.82 | 7.53 |

#### Tabela 97

|  | RMSE VC | MAE VC | MAPE VC | RMSE teste | MAE teste | MAPE teste |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Regressão: só calendário | 5.991 | 4.527 | 15.513 | 9.824 | 7.688 | 19.212 |
| SARIMA (ln) + feriado | 6.227 | 4.711 | 16.265 | 8.988 | 6.293 | 16.589 |
| Regressão dinâmica (Q13) | 6.573 | 4.833 | 17.038 | 8.730 | 5.963 | 15.887 |
| Regressão dinâmica (Q13) ex-ante | 6.614 | 4.853 | 17.209 | 8.647 | 6.034 | 15.927 |
| SARIMA (ln) | 7.089 | 5.195 | 18.669 | 8.479 | 6.097 | 16.022 |
| Holt-Winters aditivo (Q10) | 7.109 | 5.229 | 18.788 | 7.293 | 5.519 | 13.120 |
| Naïve sazonal (m=7) | 8.562 | 6.250 | 21.601 | 8.933 | 7.200 | 17.262 |

#### Tabela 98

|  | estimativa | erro padrão | z | efeito exp(β) − 1 (%) |
| --- | ---: | ---: | ---: | ---: |
| feriado | -0.7239 | 0.0166 | -43.6340 | -51.5118 |
| natal_tol | -0.5803 | 0.0447 | -12.9853 | -44.0294 |
| vespera | -0.1158 | 0.0268 | -4.3196 | -10.9327 |
| agosto | -0.0785 | 0.0209 | -3.7583 | -7.5521 |
| sin1 | 0.0879 | 0.0180 | 4.8944 | — |
| cos1 | 0.1693 | 0.0165 | 10.2348 | — |
| sin2 | 0.0176 | 0.0126 | 1.3962 | — |
| cos2 | 0.0399 | 0.0121 | 3.2863 | — |
| sin3 | 0.0249 | 0.0098 | 2.5232 | — |
| cos3 | -0.0175 | 0.0100 | -1.7492 | — |
| sin4 | 0.0119 | 0.0086 | 1.3885 | — |
| cos4 | 0.0232 | 0.0082 | 2.8149 | — |
| ar.L1 | 0.9701 | 0.0089 | 109.2180 | — |
| ma.L1 | -0.8318 | 0.0189 | -44.0607 | — |
| ma.L2 | -0.0658 | 0.0178 | -3.7044 | — |
| ar.S.L7 | 0.0543 | 0.0194 | 2.7923 | — |
| ma.S.L7 | -0.9333 | 0.0077 | -121.7794 | — |

```text
Ciclo anual: de -19.7% a 21/08 até +29.6% a 22/01
σ² = 0.0332 | convergiu: True
```

#### Tabela 99

|  | Regressão dinâmica (Q13) | Só calendário |
| --- | ---: | ---: |
| σ (ln) | 0.187 | 0.183 |
| assimetria | -0.351 | -0.192 |
| curtose | 3.903 | 3.962 |
| Jarque-Bera | 157.430 | 128.912 |
| Ljung-Box (L=14) valor-p | 0.643 | 0.764 |

```text
Ljung-Box do modelo só com calendário (L = 14, 21, 28), valor-p: [0.764, 0.918, 0.841]
```

### TP3 · Conclusão

#### Tabela 100

Comparação de todos os modelos de previsão da árvore de conclusão. VC é a validação cruzada (258 origens) e teste são os dias 22 a 31/12/2016; RMSE e MAE em admissões, quanto menor, melhor. A negrito, o melhor de cada coluna. Primeiro os modelos com validação cruzada, pela ordem do RMSE VC; depois os outros, pela ordem do RMSE no teste.

| Modelo | Ponto | RMSE VC | MAE VC | MAPE VC | RMSE teste | MAE teste | MAPE teste | Decisão |
| --- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Regressão: só calendário | 15 | **5,991** | **4,527** | **15,51 %** | 9,824 | 7,688 | 19,21 % | recomendado |
| SARIMA em ln + feriado | 11 | 6,227 | 4,711 | 16,26 % | 8,988 | 6,293 | 16,59 % | escolhido |
| Regressão dinâmica, ex-post | 13 | 6,573 | 4,833 | 17,04 % | 8,730 | 5,963 | 15,89 % | escolhido |
| Regressão dinâmica, ex-ante | 13 | 6,614 | 4,853 | 17,21 % | 8,647 | 6,034 | 15,93 % | variante |
| SARIMA em ln | 11 | 7,089 | 5,195 | 18,67 % | 8,479 | 6,097 | 16,02 % | passo |
| SARIMA na escala original | 11 | 7,108 | 5,241 | 18,80 % | **6,895** | **5,355** | **13,08 %** | posto de lado |
| Holt-Winters aditivo | 10 | 7,109 | 5,229 | 18,79 % | 7,293 | 5,519 | 13,12 % | escolhido |
| Naïve sazonal (m = 7) | 8 | 8,562 | 6,250 | 21,60 % | 8,933 | 7,200 | 17,26 % | escolhido |
| Holt-Winters sem tendência (A,N,A) | 9 | — | — | — | 7,295 | 5,527 | 13,14 % | posto de lado |
| Holt-Winters aditivo sobre ln | 9 | — | — | — | 9,013 | 6,422 | 16,67 % | posto de lado |
| Holt-Winters multiplicativo | 9 | — | — | — | 9,085 | 6,294 | 16,46 % | posto de lado |
| Alisamento exponencial simples | 9 | — | — | — | 9,971 | 9,071 | 20,85 % | posto de lado |
| Média | 8 | — | — | — | 14,142 | 12,113 | 24,69 % | posto de lado |
| Naïve | 8 | — | — | — | 22,967 | 20,900 | 54,03 % | posto de lado |
| Deriva | 8 | — | — | — | 23,026 | 20,968 | 54,18 % | posto de lado |

#### Tabela 101

Passos de seleção dos pontos 11, 13 e 15, com o AICc que decidiu cada um (menor é melhor). O AICc só se compara dentro do mesmo ponto.

| Ponto | O que se decidiu | Opção | Decisão | AICc | Nota |
| :---: | --- | --- | --- | ---: | --- |
| 11 | escala | (1,0,2)(1,1,1)₇ na escala original | posto de lado | 19347,11 |  |
| 11 | escala | (1,0,2)(1,1,1)₇ em ln | escolhido | 19205,01 | corrigido para a escala das admissões |
| 11 | ordens | a melhor das outras 35: (2,0,1)(1,1,1)₇ em ln | posto de lado | 19205,80 |  |
| 13 | variáveis repetidas | temperatura mínima, máxima e PM2.5 | saem | — | r = 0,962; 0,970; 0,866 |
| 13 | erros | regressão linear | posto de lado | — | R² = 0,228 |
| 13 | erros | regressão com erros SARIMA | escolhido | 19137,99 |  |
| 13 | dias anteriores | só o próprio dia | escolhido | 19137,99 |  |
| 13 | dias anteriores | 1 dia para trás | posto de lado | 19148,65 | ΔAICc = +10,66 |
| 13 | dias anteriores | 2 dias para trás | posto de lado | 19157,86 | ΔAICc = +19,87 |
| 13 | dias anteriores | 3 dias para trás | posto de lado | 19167,65 | ΔAICc = +29,67 |
| 13 | variáveis | com temperatura média, pressão e PM10 | posto de lado | 19137,99 |  |
| 13 | variáveis | NO2, humidade e vento | escolhido | 19134,12 |  |
| 13 | ordem dos erros | (2,0,1)(1,1,1)₇ | posto de lado | 19134,94 |  |
| 13 | ordem dos erros | (1,0,2)(1,1,1)₇ | escolhido | 19134,12 |  |
| 13 | feriados | sem coluna de feriados | posto de lado | 19134,12 |  |
| 13 | feriados | todos os feriados | posto de lado | 18858,29 |  |
| 13 | feriados | os 50 feriados em dias úteis não corrigidos | escolhido | 18647,03 |  |
| 13 | humidade | com humidade | posto de lado | 18647,03 |  |
| 13 | humidade | sem humidade | escolhido | 18646,19 |  |
| 13 | um lag a mais | cada variável, um lag de cada vez | posto de lado | — | o maior ganho: ΔAICc = −3,86 (Temperatura média, lag 7) |
| 15 | calendário | sem variáveis de calendário | ponto de partida | −510,86 |  |
| 15 | calendário | + feriados | entra | −1391,80 | ΔAICc = −880,95 |
| 15 | calendário | + 24 e 31 de dezembro | entra | −1497,74 | ΔAICc = −105,94 |
| 15 | calendário | + vésperas | entra | −1516,90 | ΔAICc = −19,15 |
| 15 | calendário | + agosto | entra | −1537,08 | ΔAICc = −20,18 |
| 15 | ciclo anual | + ciclo anual com K = 4 (testado de 0 a 7) | entra | −1599,28 | ΔAICc = −62,20 |

## Admissões por dia da semana e por mês

Valores das figuras `dia_semana` e `mes`. Média global: 34,6.

| Dia | Média | Mediana | Desvio padrão | Mín | Máx |
| --- | ---: | ---: | ---: | ---: | ---: |
| seg | 41,6 | 42 | 11,0 | 13 | 72 |
| ter | 42,4 | 43 | 10,7 | 12 | 76 |
| qua | 39,5 | 40 | 10,1 | 11 | 66 |
| qui | 39,0 | 40 | 10,8 | 13 | 67 |
| sex | 38,3 | 39 | 10,8 | 12 | 70 |
| sáb | 20,1 | 19 | 5,9 | 9 | 52 |
| dom | 21,3 | 20 | 6,0 | 9 | 60 |

| Mês | Média | Mediana | Desvio padrão | Mín | Máx |
| --- | ---: | ---: | ---: | ---: | ---: |
| jan | 43,2 | 45 | 12,8 | 17 | 70 |
| fev | 42,5 | 46 | 13,5 | 14 | 76 |
| mar | 38,3 | 40 | 12,6 | 15 | 68 |
| abr | 34,3 | 36 | 12,8 | 14 | 66 |
| mai | 32,2 | 30 | 12,4 | 12 | 58 |
| jun | 30,4 | 31 | 11,5 | 10 | 64 |
| jul | 31,9 | 34 | 11,6 | 10 | 62 |
| ago | 26,3 | 27 | 9,5 | 9 | 52 |
| set | 30,9 | 32 | 11,3 | 9 | 60 |
| out | 32,9 | 34 | 12,1 | 10 | 58 |
| nov | 35,5 | 37,5 | 12,9 | 11 | 72 |
| dez | 37,1 | 38,5 | 12,6 | 12 | 66 |

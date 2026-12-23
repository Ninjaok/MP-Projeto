# Informações técnicas

Projeto de Métodos de Previsão (ISEL, 2026/2027). As demonstrações e as contas estão em [`provas_matematicas.md`](provas_matematicas.md).

## Ambiente

| Componente | Versão usada no TP2 |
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
| `notebooks/tp1.ipynb`, `notebooks/tp2.ipynb` | Código e respostas |
| `docs/tp1/`, `docs/tp2/`, `docs/tp3/` | Enunciados e relatórios (o TP3 só tem o enunciado) |
| `docs/enunciados.md` | Texto dos três enunciados |
| `figures/` | Figuras do README e [`thema.md`](../figures/thema.md) |

## Dados

| Propriedade | Valor |
| --- | --- |
| Período | 01/01/2009 a 31/12/2016 |
| Observações | 2922 dias, sem datas em falta nem repetidas |
| Colunas lidas | `A:N` (calendário, poluição, meteorologia) e `P` (admissões do hospital 2) |
| Série alvo | `Hospital Admission_2`, renomeada para `Hospital Admission` |
| Treino | 01/01/2009 a 21/12/2016 (2912 dias) |
| Teste | 22/12/2016 a 31/12/2016 (10 dias) |

Se o ficheiro não existir, o `tp2.ipynb` descarrega-o de uma folha de cálculo Google indicada no próprio código.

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
| AR(1), φ | 0,9859 | 0,0045 | 221,18 |
| MA(1), θ₁ | −0,7705 | 0,0167 | −46,16 |
| MA(2), θ₂ | −0,1109 | 0,0177 | −6,26 |
| AR sazonal, Φ | 0,1240 | 0,0186 | 6,65 |
| MA sazonal, Θ | −0,9483 | 0,0072 | −132,16 |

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

## Figuras

As figuras são geradas por `gerar_figuras.py`, com o estilo de `thema.py`, ambos fora do repositório, em `~/Developer/global/`. Na raiz do projeto:

```bash
python ~/Developer/global/gerar_figuras.py
```

O script corre o código do TP2 sem o alterar e usa uma thread por processo.

## Limitações conhecidas

- Quem clonar o repositório não tem os scripts das figuras.
- Os relatórios em PDF e HTML são anteriores à reorganização das pastas e ao thema: mostram o caminho antigo dos dados e o estilo antigo.
- A ordem do SARIMA foi escolhida com todo o treino, o que liga ligeiramente a validação cruzada aos dados recentes.
- Os 24 valores corrigidos usam a STL de todo o treino, mesmo nas origens antigas.
- A tolerância de ponto de 26/12/2016 não está no calendário de feriados.

## Tabelas de resultados

Valores lidos das saídas guardadas nos notebooks, pela ordem em que são referidos no [README](../README.md).

### Tabela 1

*Geral, Introdução*

| --- | --- |
| `date`, `day_of_week`, `day_of_year`, `is_weekend` | Calendário (0 = segunda-feira) |
| `NO2` | Dióxido de azoto, média diária (µg/m³) |
| `PM10`, `PM2.5` | Partículas, média diária (µg/m³) |
| `Minimum / Maximum / Mean Temperature` | Temperatura diária (°C) |
| `Relative Humidity` | Humidade relativa média (%) |
| `Surface Pressure` | Pressão à superfície (hPa) |
| `wind_speed_10m_mean` | Velocidade média do vento a 10 m (m/s) |
| `wind_dir_10m_mean` | Direção média do vento a 10 m (°) |
| `Hospital Admission_1` a `_6` | Admissões diárias em cada hospital |

### Tabela 2

*TP2, ponto 1*

|  | date | day_of_week | day_of_year | is_weekend | NO2 | PM10 | PM2.5 | Minimum Temperature | Maximum Temperature | Mean Temperature | Relative Humidity | Surface Pressure | wind_speed_10m_mean | wind_dir_10m_mean | Hospital Admission |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2009-01-01 | 3 | 1 | False | 52.6 | 20.883333 | 8.954167 | 13.592402 | 14.959259 | 12.583405 | 95.814674 | 1016.214661 | 2.475313 | 178.073700 | 30 |
| 1 | 2009-01-02 | 4 | 2 | False | 107.1 | 18.387500 | 10.533333 | 13.823303 | 15.112823 | 12.981476 | 96.446190 | 1015.047485 | 1.843128 | 224.976547 | 36 |
| 2 | 2009-01-03 | 5 | 3 | True | 85.6 | 19.083333 | 8.929167 | 12.650830 | 13.826935 | 11.609039 | 86.376900 | 1013.746826 | 4.043954 | 303.972961 | 29 |
| 3 | 2009-01-04 | 6 | 4 | True | 77.9 | 19.637500 | 9.545833 | 12.068736 | 14.732208 | 10.619293 | 86.012428 | 1015.891968 | 2.883859 | 339.094513 | 28 |
| 4 | 2009-01-05 | 0 | 5 | False | 93.7 | 31.083333 | 12.225000 | 10.631892 | 11.859283 | 9.680817 | 73.702499 | 1015.567871 | 3.710683 | 341.350281 | 52 |

### Tabela 3

*TP2, ponto 1*

|  | date | day_of_week | day_of_year | is_weekend | NO2 | PM10 | PM2.5 | Minimum Temperature | Maximum Temperature | Mean Temperature | Relative Humidity | Surface Pressure | wind_speed_10m_mean | wind_dir_10m_mean | Hospital Admission |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2009-01-01 | 3 | 1 | False | 52.6 | 20.883333 | 8.954167 | 12.583405 | 14.959259 | 13.592402 | 95.814674 | 1016.214661 | 2.475313 | 178.073700 | 30 |
| 1 | 2009-01-02 | 4 | 2 | False | 107.1 | 18.387500 | 10.533333 | 12.981476 | 15.112823 | 13.823303 | 96.446190 | 1015.047485 | 1.843128 | 224.976547 | 36 |
| 2 | 2009-01-03 | 5 | 3 | True | 85.6 | 19.083333 | 8.929167 | 11.609039 | 13.826935 | 12.650830 | 86.376900 | 1013.746826 | 4.043954 | 303.972961 | 29 |
| 3 | 2009-01-04 | 6 | 4 | True | 77.9 | 19.637500 | 9.545833 | 10.619293 | 14.732208 | 12.068736 | 86.012428 | 1015.891968 | 2.883859 | 339.094513 | 28 |
| 4 | 2009-01-05 | 0 | 5 | False | 93.7 | 31.083333 | 12.225000 | 9.680817 | 11.859283 | 10.631892 | 73.702499 | 1015.567871 | 3.710683 | 341.350281 | 52 |

### Tabela 4

*TP2, ponto 1*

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

### Tabela 5

*TP2, Correção das concentrações de partículas (PM10 e PM2.5)*

|  | Média antes | Média depois | DP antes | DP depois | Dif. média | Dif. DP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PM10 | 25.5041 | 25.5359 | 11.2078 | 11.1873 | 0.0318 | 0.0205 |
| PM2.5 | 12.5850 | 12.5749 | 6.3746 | 6.3677 | 0.0101 | 0.0069 |

### Tabela 6

*TP2, ponto 2*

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

### Tabela 7

*TP2, ponto 8*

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

### Tabela 8

*TP2, 3.2 Indique e caracterize a presença de outliers nos dados*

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

### Tabela 9

*TP2, ponto 4*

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

### Tabela 10

*TP2, ponto 6*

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

### Tabela 11

*TP2, ponto 6*

|  | seg | ter | qua | qui | sex | sáb | dom |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Clássica aditiva | 6.98 | 7.77 | 4.93 | 4.40 | 3.68 | -14.50 | -13.26 |
| STL periódica | 6.98 | 7.77 | 4.93 | 4.38 | 3.67 | -14.48 | -13.26 |
| Clássica multiplicativa (fator) | 1.20 | 1.23 | 1.14 | 1.12 | 1.10 | 0.59 | 0.62 |

### Tabela 12

*TP2, ponto 6*

| date | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Média anual da tendência (STL) | 36.7 | 37.2 | 37.2 | 36.5 | 27.7 | 30.1 | 35.4 | 35.9 |

### Tabela 13

*TP2, ponto 6*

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

### Tabela 14

*TP2, ponto 7*

|  | Limite inferior | Limite superior | Outliers abaixo | Outliers acima | Extremos (3·IQ) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Clássica | -16.2 | 16.3 | 41 | 19 | 1 |
| STL | -16.4 | 16.5 | 43 | 19 | 1 |

### Tabela 15

*TP2, ponto 7*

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

### Tabela 16

*TP2, ponto 7*

|  | seg | ter | qua | qui | sex | sáb | dom |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Abaixo | 9 | 11 | 6 | 9 | 8 | 0 | 0 |
| Acima | 4 | 4 | 3 | 3 | 2 | 2 | 1 |

### Tabela 17

*TP2, ponto 7*

|  | Outliers (1,5·IQ) |
| --- | ---: |
| Admissões originais (3.2) | 0 |
| Resíduo da clássica | 60 |
| Resíduo da STL | 62 |

### Tabela 18

*TP2, ponto 7*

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

### Tabela 19

*TP2, ponto 7*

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

### Tabela 20

*TP2, ponto 7*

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

### Tabela 21

*TP2, TP2 · 3ª Parte - Previsão do número de admissões*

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

### Tabela 22

*TP2, ponto 8*

|  | ME | RMSE | MAE | MAPE |
| --- | ---: | ---: | ---: | ---: |
| Naïve sazonal (m=7) | -0.600 | 8.933 | 7.200 | 17.262 |
| Média | 10.454 | 14.142 | 12.113 | 24.693 |
| Naïve | -20.900 | 22.967 | 20.900 | 54.026 |
| Deriva | -20.968 | 23.026 | 20.968 | 54.180 |

### Tabela 23

*TP2, ponto 8*

| date | 22/12 | 23/12 | 24/12 | 25/12 | 26/12 | 27/12 | 28/12 | 29/12 | 30/12 | 31/12 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Observado | 53.0 | 45.0 | 29.0 | 32.0 | 38.0 | 57.0 | 55.0 | 50.0 | 53.0 | 39.0 |
| Previsão | 57.0 | 51.0 | 20.0 | 32.0 | 49.0 | 54.0 | 66.0 | 57.0 | 51.0 | 20.0 |
| Limite inferior | 40.1 | 34.1 | 3.1 | 15.1 | 32.1 | 37.1 | 49.1 | 33.1 | 27.1 | -3.9 |
| Limite superior | 73.9 | 67.9 | 36.9 | 48.9 | 65.9 | 70.9 | 82.9 | 80.9 | 74.9 | 43.9 |

### Tabela 24

*TP2, ponto 8*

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

### Tabela 25

*TP2, ponto 9*

|  | α (nível) | β* (tendência) | γ (sazonalidade) |
| --- | ---: | ---: | ---: |
| AES (A,N,N) | 0.059 | NaN | NaN |
| Holt-Winters aditivo (A,A,A) | 0.124 | 0.000 | 0.081 |
| Holt-Winters sem tendência (A,N,A) | 0.124 | NaN | 0.081 |
| Holt-Winters multiplicativo (A,A,M) | 0.121 | 0.003 | 0.068 |
| Holt-Winters aditivo sobre log | 0.120 | 0.000 | 0.073 |

### Tabela 26

*TP2, ponto 10*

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

### Tabela 27

*TP2, ponto 10*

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

### Tabela 28

*TP2, Validação pelos resíduos do método escolhido*

| Pressuposto | Resultado | Teste |
| --- | --- | --- |
| Média zero | ✔ 0,00 | média amostral |
| Ausência de autocorrelação | ✘ rejeitada: $Q=74{,}5$, valor-p ≈ 2 × 10⁻¹¹ | Ljung-Box ($L=14$) |
| Normalidade | ✘ rejeitada: $JB=284{,}6$, valor-p ≈ 2 × 10⁻⁶² | Jarque-Bera |

### Tabela 29

*TP2, ponto 11*

|  | mean | std | std/média |
| --- | ---: | ---: | ---: |
| seg | 41.72 | 10.66 | 0.26 |
| ter | 42.59 | 10.07 | 0.24 |
| qua | 39.49 | 10.02 | 0.25 |
| qui | 39.07 | 10.58 | 0.27 |
| sex | 38.42 | 10.56 | 0.27 |
| sáb | 20.01 | 5.72 | 0.29 |
| dom | 21.22 | 5.69 | 0.27 |

### Tabela 30

*TP2, ponto 11*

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

### Tabela 31

*TP2, ponto 11*

|  | Média | Desvio padrão | ADF-3 estat. | ADF-3 valor-p | ADF-2 estat. | ADF-2 valor-p | ADF-1 estat. | ADF-1 valor-p | KPSS(c) estat. | KPSS(c) valor-p | KPSS(ct) estat. | KPSS(ct) valor-p |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Yt | 34.646 | 12.914 | -3.531 | 0.036 | -3.637 | 0.005 | -0.708 | 0.409 | 2.059 | 0.01 | 0.778 | 0.01 |
| ∇Yt (d=1) | 0.012 | 13.745 | -13.444 | 0.000 | -13.418 | 0.000 | -13.420 | 0.000 | 0.041 | 0.10 | 0.027 | 0.10 |
| ∇₇Yt (D=1) | 0.015 | 8.620 | -12.011 | 0.000 | -11.980 | 0.000 | -11.982 | 0.000 | 0.036 | 0.10 | 0.015 | 0.10 |
| ∇∇₇Yt (d=1, D=1) | -0.004 | 11.057 | -19.283 | 0.000 | -19.285 | 0.000 | -19.288 | 0.000 | 0.047 | 0.10 | 0.017 | 0.10 |

### Tabela 32

*TP2, ponto 11*

|  | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ACF | 0.176 | 0.039 | 0.064 | 0.027 | 0.038 | -0.053 | -0.426 | -0.058 | -0.008 | -0.033 | -0.028 | -0.049 | 0.001 | -0.020 |
| PACF | 0.176 | 0.008 | 0.058 | 0.006 | 0.032 | -0.071 | -0.424 | 0.093 | 0.014 | 0.020 | -0.005 | -0.016 | -0.013 | -0.252 |

### Tabela 33

*TP2, ponto 11*

|  | 7 | 14 | 21 | 28 | 35 | 42 | 49 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ACF | -0.426 | -0.020 | -0.019 | -0.004 | 0.027 | -0.024 | 0.015 |
| PACF | -0.424 | -0.252 | -0.199 | -0.156 | -0.105 | -0.100 | -0.075 |

### Tabela 34

*TP2, ponto 11*

|  | Original | Logaritmo |
| --- | ---: | ---: |
| dias úteis | 0.261 | 0.288 |
| fins de semana | 0.278 | 0.269 |

### Tabela 35

*TP2, ponto 11*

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

### Tabela 36

*TP2, ponto 11*

|  | p | q | P | Q | parâmetros | AIC | AICc | BIC | todos \|z\|>1,96 | Ljung-Box (L=14) valor-p | convergiu |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 2 | 1 | 1 | 6 | 19204.980 | 19205.009 | 19240.825 | True | 0.464 | True |
| 2 | 2 | 1 | 1 | 1 | 6 | 19205.774 | 19205.803 | 19241.619 | True | 0.414 | True |
| 3 | 2 | 2 | 1 | 1 | 7 | 19206.867 | 19206.906 | 19248.686 | False | 0.360 | True |
| 4 | 1 | 2 | 0 | 1 | 5 | 19235.735 | 19235.756 | 19265.606 | True | 0.001 | True |
| 5 | 1 | 1 | 1 | 1 | 5 | 19236.698 | 19236.719 | 19266.569 | True | 0.000 | True |

### Tabela 37

*TP2, ponto 11*

|  | estimativa | erro padrão | z | valor-p |
| --- | ---: | ---: | ---: | ---: |
| ar.L1 | 0.9859 | 0.0045 | 221.1785 | 0.0 |
| ma.L1 | -0.7705 | 0.0167 | -46.1604 | 0.0 |
| ma.L2 | -0.1109 | 0.0177 | -6.2571 | 0.0 |
| ar.S.L7 | 0.1240 | 0.0186 | 6.6504 | 0.0 |
| ma.S.L7 | -0.9483 | 0.0072 | -132.1640 | 0.0 |

### Tabela 38

*TP2, ponto 11*

|  | Q | valor-p |
| --- | ---: | ---: |
| L=14 (=2m) | 8.7107 | 0.4644 |
| L=21 | 13.0060 | 0.6723 |
| L=28 | 22.0465 | 0.5174 |

### Tabela 39

*TP2, ponto 11*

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

### Tabela 40

*TP2, ponto 11*

| Pressuposto | Resultado | Teste |
| --- | --- | --- |
| Média zero | −0,0003 (desvio padrão 0,206) | média amostral |
| Ausência de autocorrelação | não rejeitada: valores-p de 0,464 ($L=14$), 0,672 ($L=21$) e 0,517 ($L=28$) | Ljung-Box com `model_df` = $p+q+P+Q$ = 5 |
| Variância constante | desvio padrão entre 0,19 e 0,23 por ano e entre 0,18 e 0,22 por dia da semana | gráficos e desvios padrão por grupo |
| Normalidade | rejeitada: JB = 705, valor-p ≈ 10⁻¹⁵³ (assimetria −0,70; curtose 4,97) | Jarque-Bera |

### Tabela 41

*TP2, ponto 11*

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

### Tabela 42

*TP2, ponto 11*

|  | ME | RMSE | MAE | MAPE | RMSE 1 passo (treino) |
| --- | ---: | ---: | ---: | ---: | ---: |
| SARIMA (ln) | 1.254 | 8.479 | 6.097 | 16.022 | 6.723 |
| SARIMA (escala original) | 1.319 | 6.895 | 5.355 | 13.080 | 6.754 |
| Holt-Winters aditivo (Q10) | 0.796 | 7.293 | 5.519 | 13.120 | 6.810 |
| Naïve sazonal (m=7) | -0.600 | 8.933 | 7.200 | 17.262 | NaN |

### Tabela 43

*TP2, ponto 11*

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

### Tabela 44

*TP2, ponto 11*

|  | σ (ln) | assimetria | curtose | Jarque-Bera | Ljung-Box (L=14) valor-p | AIC + jacobiano |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Q11: treino corrigido, sem feriado | 0.206 | -0.700 | 4.973 | 705.381 | 0.464 | 19204.980 |
| Treino original, sem feriado | 0.221 | -0.948 | 6.210 | 1676.017 | 0.493 | 19600.682 |
| Treino original, com feriado | 0.190 | -0.265 | 4.101 | 179.668 | 0.819 | 18719.727 |

### Tabela 45

*TP2, ponto 11*

|  | ME | RMSE | MAE | MAPE |
| --- | ---: | ---: | ---: | ---: |
| SARIMA (ln) + feriado | -0.205 | 8.988 | 6.293 | 16.589 |
| SARIMA (ln) | 1.254 | 8.479 | 6.097 | 16.022 |
| Holt-Winters aditivo (Q10) | 0.796 | 7.293 | 5.519 | 13.120 |

### Tabela 46

*TP2, ponto 11*

|  | 22/12 (qui) | 23/12 (sex) | 24/12 (sáb) | 25/12 (dom) | 26/12 (seg) | 27/12 (ter) | 28/12 (qua) | 29/12 (qui) | 30/12 (sex) | 31/12 (sáb) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Observado | 53.0 | 45.0 | 29.0 | 32.0 | 38.0 | 57.0 | 55.0 | 50.0 | 53.0 | 39.0 |
| SARIMA (ln) + feriado | 54.1 | 52.7 | 23.2 | 24.0 | 57.9 | 56.4 | 55.9 | 52.9 | 52.6 | 23.4 |
| SARIMA (ln) | 51.3 | 51.6 | 22.9 | 24.2 | 55.6 | 54.8 | 55.0 | 48.9 | 51.2 | 23.1 |
| Holt-Winters aditivo | 47.6 | 51.2 | 28.3 | 28.6 | 55.4 | 53.5 | 51.2 | 47.6 | 51.2 | 28.3 |

### Tabela 47

*TP2, ponto 12*

|  | ME | RMSE | MAE | MAPE |
| --- | ---: | ---: | ---: | ---: |
| Holt-Winters aditivo (Q10) | -0.076 | 7.109 | 5.229 | 18.788 |
| SARIMA (ln) | -0.432 | 7.079 | 5.185 | 18.641 |
| SARIMA (escala original) | -0.234 | 7.108 | 5.241 | 18.804 |
| SARIMA (ln) + feriado | -0.253 | 6.220 | 4.704 | 16.236 |
| Naïve sazonal (m=7) | -0.093 | 8.562 | 6.250 | 21.601 |

### Tabela 48

*TP2, ponto 12*

| h | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Holt-Winters aditivo (Q10) | 7.26 | 7.79 | 4.99 | 5.48 | 7.70 | 7.79 | 7.61 | 7.80 | 8.47 | 5.15 |
| SARIMA (ln) | 7.37 | 7.82 | 4.58 | 4.97 | 7.81 | 7.86 | 7.60 | 7.93 | 8.59 | 4.76 |
| SARIMA (escala original) | 7.30 | 7.82 | 4.81 | 5.21 | 7.76 | 7.84 | 7.65 | 7.89 | 8.55 | 5.01 |
| SARIMA (ln) + feriado | 6.53 | 6.54 | 4.47 | 4.96 | 6.97 | 6.39 | 6.77 | 7.07 | 7.09 | 4.63 |
| Naïve sazonal (m=7) | 9.42 | 9.31 | 5.46 | 5.79 | 9.66 | 9.28 | 9.46 | 9.52 | 10.07 | 5.78 |

### Tabela 49

*TP2, ponto 12*

|  | Holt-Winters aditivo (Q10) | SARIMA (ln) | SARIMA (escala original) | SARIMA (ln) + feriado | Naïve sazonal (m=7) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Janelas com feriado | 8.976 | 9.082 | 9.071 | 6.106 | 10.061 |
| Janelas sem feriado | 5.951 | 5.895 | 5.920 | 5.783 | 7.394 |

### Tabela 50

*TP2, ponto 12*

|  | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | Média (6 janelas) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Holt-Winters aditivo (Q10) | 6.27 | 15.66 | 6.67 | 11.49 | 14.37 | 7.29 | 10.29 |
| SARIMA (ln) | 5.48 | 16.06 | 6.68 | 10.58 | 15.37 | 8.48 | 10.44 |
| SARIMA (escala original) | 5.70 | 15.53 | 6.61 | 10.97 | 13.92 | 6.90 | 9.94 |
| SARIMA (ln) + feriado | 6.03 | 12.70 | 5.31 | 9.53 | 13.56 | 8.99 | 9.35 |
| Naïve sazonal (m=7) | 5.59 | 16.80 | 8.94 | 19.00 | 16.47 | 8.93 | 12.62 |

### Tabela 51

*TP1, TP1 · Resumo e diferenças face ao TP2*

| --- | --- | --- |
| Valores em falta (ponto 2) | Indica que não há dados omissos | Verifica datas e colunas; os 13 pares PM10/PM2.5 são os únicos omissos |
| Variância (ponto 4) | Comparação por dia da semana | Junta o desvio padrão móvel (correlação de 0,78 com a média) e o gráfico sazonal |
| Modelo de decomposição (ponto 6) | Aditivo | Mostra que os dados favorecem o multiplicativo e usa o aditivo como aproximação |
| STL (ponto 6) | O padrão semanal varia ligeiramente de ano para ano (resíduo com desvio padrão 6,49) | Sazonalidade periódica de grau 0, padrão constante (6,51) |
| MSTL | Só como verificação dos outliers | Apresentada também como decomposição |
| Outliers no resíduo da STL (ponto 7) | 61 | 62 |
| Correção dos outliers | Não são corrigidos | Os 24 comuns são corrigidos no treino |
| Intervalos de previsão | Sem secção própria | Naïve sazonal e SARIMA (normal e *bootstrap*) |
| SARIMA e validação cruzada | Não incluídos | Pontos 11 e 12 |

### Tabela 52

*TP1, Resultados do TP1 no conjunto de teste*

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

### Tabela 53

*TP1, ponto 1*

|  | date | day_of_week | day_of_year | is_weekend | NO2 | PM10 | PM2.5 | Minimum Temperature | Maximum Temperature | Mean Temperature | Relative Humidity | Surface Pressure | wind_speed_10m_mean | wind_dir_10m_mean | Hospital Admission |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2009-01-01 | 3 | 1 | False | 52.6 | 20.883333 | 8.954167 | 13.592402 | 14.959259 | 12.583405 | 95.814674 | 1016.214661 | 2.475313 | 178.073700 | 30 |
| 1 | 2009-01-02 | 4 | 2 | False | 107.1 | 18.387500 | 10.533333 | 13.823303 | 15.112823 | 12.981476 | 96.446190 | 1015.047485 | 1.843128 | 224.976547 | 36 |
| 2 | 2009-01-03 | 5 | 3 | True | 85.6 | 19.083333 | 8.929167 | 12.650830 | 13.826935 | 11.609039 | 86.376900 | 1013.746826 | 4.043954 | 303.972961 | 29 |
| 3 | 2009-01-04 | 6 | 4 | True | 77.9 | 19.637500 | 9.545833 | 12.068736 | 14.732208 | 10.619293 | 86.012428 | 1015.891968 | 2.883859 | 339.094513 | 28 |
| 4 | 2009-01-05 | 0 | 5 | False | 93.7 | 31.083333 | 12.225000 | 10.631892 | 11.859283 | 9.680817 | 73.702499 | 1015.567871 | 3.710683 | 341.350281 | 52 |

### Tabela 54

*TP1, ponto 1*

|  | date | day_of_week | day_of_year | is_weekend | NO2 | PM10 | PM2.5 | Minimum Temperature | Maximum Temperature | Mean Temperature | Relative Humidity | Surface Pressure | wind_speed_10m_mean | wind_dir_10m_mean | Hospital Admission |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2009-01-01 | 3 | 1 | False | 52.6 | 20.883333 | 8.954167 | 12.583405 | 14.959259 | 13.592402 | 95.814674 | 1016.214661 | 2.475313 | 178.073700 | 30 |
| 1 | 2009-01-02 | 4 | 2 | False | 107.1 | 18.387500 | 10.533333 | 12.981476 | 15.112823 | 13.823303 | 96.446190 | 1015.047485 | 1.843128 | 224.976547 | 36 |
| 2 | 2009-01-03 | 5 | 3 | True | 85.6 | 19.083333 | 8.929167 | 11.609039 | 13.826935 | 12.650830 | 86.376900 | 1013.746826 | 4.043954 | 303.972961 | 29 |
| 3 | 2009-01-04 | 6 | 4 | True | 77.9 | 19.637500 | 9.545833 | 10.619293 | 14.732208 | 12.068736 | 86.012428 | 1015.891968 | 2.883859 | 339.094513 | 28 |
| 4 | 2009-01-05 | 0 | 5 | False | 93.7 | 31.083333 | 12.225000 | 9.680817 | 11.859283 | 10.631892 | 73.702499 | 1015.567871 | 3.710683 | 341.350281 | 52 |

### Tabela 55

*TP1, ponto 1*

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

### Tabela 56

*TP1, ponto 1*

|  | Média antes | Média depois | DP antes | DP depois | Dif. média | Dif. DP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PM10 | 25.5041 | 25.5359 | 11.2078 | 11.1873 | 0.0318 | 0.0205 |
| PM2.5 | 12.5850 | 12.5749 | 6.3746 | 6.3677 | 0.0101 | 0.0069 |

### Tabela 57

*TP1, 3.1 Efetue uma análise descritiva dos dados, comentado todos*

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

### Tabela 58

*TP1, 3.2 Indique e caracterize a presença de outliers nos dados*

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

### Tabela 59

*TP1, ponto 6*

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

### Tabela 60

*TP1, ponto 6*

| date | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Média anual da tendência (STL) | 36.7 | 37.2 | 37.2 | 36.5 | 27.7 | 30.1 | 35.4 | 35.9 |

### Tabela 61

*TP1, ponto 7*

| | Limite inferior | Limite superior | Abaixo | Acima |
| --- | --- | --- | --- | --- |
| Clássica | -16,2 | 16,3 | 41 | 19 |
| STL | -16,3 | 16,4 | 43 | 18 |

### Tabela 62

*TP1, ponto 7*

|  | Clássica | STL |
| --- | ---: | ---: |
| Limite inferior | -16.2 | -16.3 |
| Limite superior | 16.3 | 16.4 |
| Outliers abaixo | 41.0 | 43.0 |
| Outliers acima | 19.0 | 18.0 |
| Extremos (3·IQ) | 1.0 | 1.0 |

### Tabela 63

*TP1, ponto 7*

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

### Tabela 64

*TP1, ponto 7*

|  | seg | ter | qua | qui | sex | sáb | dom |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Abaixo | 10 | 11 | 6 | 8 | 8 | 0 | 0 |
| Acima | 3 | 4 | 3 | 3 | 2 | 2 | 1 |

### Tabela 65

*TP1, ponto 7*

|  | Outliers (1,5·IQ) |
| --- | ---: |
| Admissões originais (3.2) | 0 |
| Resíduo da clássica | 60 |
| Resíduo da STL | 61 |

### Tabela 66

*TP1, ponto 7*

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

### Tabela 67

*TP1, 3ª Parte - Previsão do número de admissões*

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

### Tabela 68

*TP1, 3ª Parte - Previsão do número de admissões*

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

### Tabela 69

*TP1, ponto 9*

|  | alpha (nível) | beta (tendência) | gamma (sazonalidade) |
| --- | ---: | ---: | ---: |
| Holt-Winters aditivo (A,A,A) | 0.124 | 0.0 | 0.081 |
| Holt-Winters sem tendência (A,N,A) | 0.124 | NaN | 0.081 |
| Holt-Winters multiplicativo (A,A,M) | 0.126 | 0.0 | 0.055 |
| Holt-Winters aditivo sobre log | 0.120 | 0.0 | 0.073 |

### Tabela 70

*TP1, ponto 10*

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

### Tabela 71

*TP1, Validação pelos resíduos do método escolhido*

| Pressuposto | Resultado | Teste |
| --- | --- | --- |
| Média zero | aproximadamente 0 | — |
| Ausência de autocorrelação | rejeitada | Ljung-Box (\(L=2m=14\)) |
| Normalidade | rejeitada | Jarque-Bera |

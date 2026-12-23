# MP-Projeto

Trabalhos práticos de **Métodos de Previsão** (Grupo 2), guardados como modelos antigos de referência.

**Autores:** 54993 Luan Ribeiro · 55793 Artur Albuquerque · 55799 Samuel Pires

O objetivo é prever o número diário de admissões no hospital 2 (`Hospital Admission_2`).
Treino até 21/12/2016 e teste de 22/12/2016 a 31/12/2016 (10 dias).

## Estrutura

| Pasta | Conteúdo | Ficheiros |
| --- | --- | --- |
| [`MP_TP1_G2/`](MP_TP1_G2) | Trabalho Prático 1: pré-processamento, análise da série, métodos simples e alisamento exponencial | notebook, HTML, 2 PDF (formatos diferentes) e dados |
| [`MP_TP2_G2/`](MP_TP2_G2) | Trabalho Prático 2: as três partes anteriores revistas, mais ARIMA/SARIMA e validação cruzada | notebook, HTML, PDF e dados |

## Dados

Ficheiro `dados_MP_202627.xlsx` (em cada pasta), folhas `daily_data` e `variaveis`.
Os notebooks usam 2922 observações diárias, de 2009 a 2016.

| Variável | Descrição |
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

Correções feitas nos notebooks: os valores das colunas de temperatura mínima e média estão trocados no ficheiro original, e há 13 dias com PM2.5 superior a PM10.

## Resultados

### Conjunto de teste (10 dias)

| Método | RMSE |
| --- | --- |
| SARIMA(1,0,2)(1,1,1)₇ na escala original (TP2) | 6,90 |
| Holt-Winters aditivo, m = 7 (TP1 e TP2) | 7,29 |
| SARIMA(1,0,2)(1,1,1)₇ em ln, modelo escolhido no TP2 | 8,48 |
| Naïve sazonal, m = 7 | 8,93 |

### Validação cruzada (TP2: 258 origens, horizonte de 10 dias)

| Método | RMSE | MAE | MAPE |
| --- | --- | --- | --- |
| SARIMA em ln com variável de feriado | 6,220 | 4,70 | 16,2% |
| SARIMA em ln | 7,079 | 5,19 | 18,6% |
| SARIMA na escala original | 7,108 | 5,24 | 18,8% |
| Holt-Winters aditivo | 7,109 | 5,23 | 18,8% |
| Naïve sazonal | 8,562 | 6,25 | 21,6% |

## Como executar

Abrir o notebook dentro da respetiva pasta, porque os dados são lidos por caminho relativo.

```bash
pip install numpy pandas scipy statsmodels matplotlib openpyxl python-dateutil jupyter
```

O TP2 foi executado com Python 3.9.6, numpy 2.0.2, pandas 2.3.3, scipy 1.13.1, statsmodels 0.14.6 e matplotlib 3.9.4.
A validação cruzada demora alguns minutos.

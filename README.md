# MP - Métodos de Previsão

<p align="center">
  <img src="docs/logo/logo_isel.png" alt="Logótipo do ISEL" width="100%">
</p>

---

**Instituição:** [Instituto Politécnico de Lisboa](https://www.ipl.pt/)  
**Faculdade:** [ISEL - Instituto Superior de Engenharia de Lisboa](https://www.isel.pt/)  
**Repositório:** [MP-Projeto](https://github.com/Ninjaok/MP-Projeto)  
**Curso:** [Mestrado em Matemática Aplicada para a Indústria](https://www.isel.pt/curso/mestrado/mestrado-em-matematica-aplicada-para-industria)  
**Unidade Curricular:** Métodos de Previsão  
**Professor:** [Ana Alexandra Martins](https://www.isel.pt/docentes/ana-alexandra-antunes-figueiredo-martins)  
**Ano letivo:** 2026/2027  

---

## Índice

1. [Elementos da Equipa](#elementos-da-equipa)
2. [Palavras-Chave](#palavras-chave)
3. [Descrição](#descrição)
4. [Como Executar o Projeto](#como-executar-o-projeto)
5. [Objetivo](#objetivo)
6. [Introdução](#introdução)
7. [Pré-processamento dos dados](#pré-processamento-dos-dados)
8. [Análise da série](#análise-da-série)
9. [Decomposição e outliers](#decomposição-e-outliers)
10. [Métodos simples e alisamento exponencial](#métodos-simples-e-alisamento-exponencial)
11. [Modelos SARIMA](#modelos-sarima)
12. [Validação cruzada](#validação-cruzada)
13. [Conclusão](#conclusão)
14. [Referências](#referências)

## Elementos da Equipa

- [Luan Ribeiro](https://github.com/Ninjaok) - 54993
- [Artur Albuquerque](https://www.linkedin.com/in/artur-albuquerque/) - 55793
- [Samuel Pires](https://www.linkedin.com/in/samuelcfpires/) - 55799

## Palavras-Chave

Palavras-chave: Time Series; Forecasting; STL Decomposition; Exponential Smoothing; Holt-Winters; SARIMA; Seasonality; Cross-Validation; Hospital Admissions.

## Descrição

Este repositório reúne os trabalhos práticos de Métodos de Previsão do Grupo 2, guardados como modelos antigos de referência. O tema é a previsão do número diário de admissões num hospital (`Hospital Admission_2`), com dados de 2009 a 2016.

| Pasta | Conteúdo |
| --- | --- |
| [`docs/`](docs) | Relatórios em PDF e HTML: [`tp1/`](docs/tp1) e [`tp2/`](docs/tp2) |
| [`notebooks/`](notebooks) | Código: [`tp1.ipynb`](notebooks/tp1.ipynb) e [`tp2.ipynb`](notebooks/tp2.ipynb) |
| [`data/`](data) | [`dados_mp_202627.xlsx`](data/dados_mp_202627.xlsx), usado pelos dois notebooks |
| [`figures/`](figures) | Figuras deste relatório, extraídas do notebook do TP2 |

| Trabalho | Conteúdo | Relatórios |
| --- | --- | --- |
| TP1 | Pontos 1 a 10 | [PDF](docs/tp1/tp1_relatorio.pdf) · [PDF, formato 2](docs/tp1/tp1_relatorio_formato2.pdf) · [HTML](docs/tp1/tp1_relatorio.html) |
| TP2 | Pontos 1 a 12: revê o TP1 e acrescenta SARIMA e validação cruzada | [PDF](docs/tp2/tp2_relatorio.pdf) · [HTML](docs/tp2/tp2_relatorio.html) |

O relatório abaixo resume o TP2, que é a versão mais recente.

## Como Executar o Projeto

O projeto é composto por notebooks Jupyter que correm localmente. Os notebooks leem os dados de `data/` por caminho relativo à pasta `notebooks/`.

**Requisitos:** Python 3.9 ou superior e os pacotes de [`requirements.txt`](requirements.txt).

<p align="center">
  <img hspace="12" alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white">
  <img hspace="12" alt="Jupyter" src="https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white">
  <img hspace="12" alt="NumPy" src="https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white">
  <img hspace="12" alt="Pandas" src="https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white">
  <img hspace="12" alt="SciPy" src="https://img.shields.io/badge/SciPy-8CAAE6?style=flat-square&logo=scipy&logoColor=white">
  <img hspace="12" alt="Matplotlib" src="https://img.shields.io/badge/Matplotlib-11557C?style=flat-square&logo=matplotlib&logoColor=white">
  <img hspace="12" alt="Git" src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white">
  <img hspace="12" alt="GitHub" src="https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white">
</p>

### Windows

```powershell
git clone https://github.com/Ninjaok/MP-Projeto.git
cd MP-Projeto

python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

cd notebooks
jupyter notebook tp2.ipynb
```

### Linux / macOS

```bash
git clone https://github.com/Ninjaok/MP-Projeto.git
cd MP-Projeto

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cd notebooks
jupyter notebook tp2.ipynb
```

O TP2 foi executado com Python 3.9.6, numpy 2.0.2, pandas 2.3.3, scipy 1.13.1, statsmodels 0.14.6 e matplotlib 3.9.4. A validação cruzada demorou cerca de 5 minutos em paralelo; sem suporte para `fork` (Windows) corre em sequência e demora mais.

## Objetivo

Caracterizar a série diária das admissões hospitalares, comparar métodos de previsão (simples, alisamento exponencial e SARIMA) e identificar o mais adequado para prever 10 dias.

## Introdução

O ficheiro `dados_mp_202627.xlsx` tem informação diária sobre admissões em seis hospitais de uma cidade, meteorologia e poluição. São usadas 2922 observações, de 01/01/2009 a 31/12/2016, e as admissões do hospital 2.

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

A divisão dos dados usa como treino o período até 21/12/2016 e como teste os 10 dias de 22/12/2016 a 31/12/2016.

## Pré-processamento dos dados

- **Temperaturas trocadas.** A "média" é inferior à "mínima" nos 2922 dias, pelo que se trocaram os valores das duas colunas. A causa deve ser confirmada com quem forneceu os dados.
- **PM2.5 superior a PM10.** Acontece em 13 dias, o que é fisicamente impossível. Os dois valores foram marcados como omissos e preenchidos por interpolação linear.
- **Dados em falta.** Não há datas em falta nem repetidas, e o ficheiro original não tem valores omissos.

## Análise da série

As admissões variam entre 9 e 76, com média 34,6 e mediana 35.

<p align="center"><img src="figures/01_histogramas.png" alt="Histogramas das variáveis" width="100%"></p>
<p align="center"><img src="figures/02_rosa_dos_ventos.png" alt="Rosa dos ventos da direção do vento" width="50%"></p>

Nos dias úteis a mediana está entre 39 e 43 admissões; ao fim de semana cai para cerca de 20. No inverno há mais admissões (mediana de 46 em fevereiro) do que no verão (27 em agosto).

<p align="center"><img src="figures/03_dia_semana_mes.png" alt="Admissões por dia da semana e por mês" width="100%"></p>
<p align="center"><img src="figures/04_cronograma.png" alt="Cronograma das admissões diárias" width="100%"></p>
<p align="center"><img src="figures/05_correlograma.png" alt="Correlograma até 49 e até 730 dias" width="100%"></p>

- **Tendência:** não há tendência de longo prazo; há uma descida entre meados de 2013 e o fim de 2014.
- **Sazonalidade:** semanal (r₇ = 0,75) e anual.
- **Variância:** não é constante, acompanha o nível da série.
- **Estacionariedade:** a série não é estacionária.

## Decomposição e outliers

Foram usadas a decomposição clássica, a STL e a MSTL (semanal e anual), com período semanal de 7 dias. A série original não tem outliers pela regra do boxplot, mas os resíduos da STL têm 62. Os três métodos concordam em 24 dias: 18 abaixo do esperado, que coincidem com feriados e tolerâncias de ponto, e 6 acima, sem causa de calendário.

<p align="center"><img src="figures/06_outliers_stl.png" alt="Resíduo da STL com os outliers assinalados" width="100%"></p>

No treino, estes 24 dias foram substituídos pela soma da tendência com a sazonalidade. A avaliação usa sempre os valores observados.

## Métodos simples e alisamento exponencial

<p align="center"><img src="figures/07_metodos_simples.png" alt="Previsões dos métodos simples" width="100%"></p>
<p align="center"><img src="figures/08_alisamento_exponencial.png" alt="Previsões com alisamento exponencial" width="100%"></p>

| Método | ME | RMSE | MAE | MAPE |
| --- | ---: | ---: | ---: | ---: |
| Holt-Winters aditivo | 0,796 | 7,293 | 5,519 | 13,12% |
| Holt-Winters sem tendência (A,N,A) | 0,808 | 7,295 | 5,527 | 13,14% |
| Naïve sazonal (m = 7) | −0,600 | 8,933 | 7,200 | 17,26% |
| Holt-Winters aditivo sobre log | 0,465 | 9,013 | 6,422 | 16,67% |
| Holt-Winters multiplicativo | 0,240 | 9,085 | 6,294 | 16,46% |
| Alisamento exponencial simples | 2,954 | 9,971 | 9,071 | 20,85% |
| Média | 10,454 | 14,142 | 12,113 | 24,69% |
| Naïve | −20,900 | 22,967 | 20,900 | 54,0% |

<p align="center"><img src="figures/09_previsoes_teste.png" alt="Melhores previsões contra o observado" width="100%"></p>

O método escolhido foi o **Holt-Winters aditivo**, que reduz o RMSE em 18,4% face ao naïve sazonal. Os resíduos não são ruído branco (Ljung-Box e Jarque-Bera rejeitados).

## Modelos SARIMA

O modelo escolhido foi o **SARIMA(1,0,2)(1,1,1)₇ sobre o logaritmo das admissões**. A escolha seguiu o procedimento de Box-Jenkins, só com o treino: 36 candidatos em cada escala, comparados por AIC, AICc, BIC e diagnóstico dos resíduos.

<p align="center"><img src="figures/10_acf_pacf_diferenciada.png" alt="ACF e PACF da série com diferenciação sazonal" width="100%"></p>
<p align="center"><img src="figures/11_residuos_sarima.png" alt="Diagnóstico dos resíduos do SARIMA" width="100%"></p>

Os resíduos não têm autocorrelação (Ljung-Box, valor-p de 0,464 com L = 14), mas não são normais, por causa sobretudo dos feriados.

<p align="center"><img src="figures/12_previsoes_sarima.png" alt="Previsões do SARIMA com intervalos a 95%" width="100%"></p>

No teste, o SARIMA em ln tem RMSE de 8,48, o mesmo modelo na escala original tem 6,90 e o Holt-Winters aditivo tem 7,29.

Como extensão, acrescentou-se uma variável binária para os feriados em dias úteis. Num feriado, as admissões ficam em cerca de metade (β = −0,693).

## Validação cruzada

Origem deslizante com janela expansiva: 258 origens, passo de 7 dias e horizonte de 10 dias.

| Método | ME | RMSE | MAE | MAPE |
| --- | ---: | ---: | ---: | ---: |
| SARIMA em ln com feriado | −0,253 | 6,220 | 4,704 | 16,24% |
| SARIMA em ln | −0,432 | 7,079 | 5,185 | 18,64% |
| SARIMA na escala original | −0,234 | 7,108 | 5,241 | 18,80% |
| Holt-Winters aditivo | −0,076 | 7,109 | 5,229 | 18,79% |
| Naïve sazonal | −0,093 | 8,562 | 6,250 | 21,60% |

<p align="center"><img src="figures/13_validacao_cruzada.png" alt="RMSE por horizonte e distribuição por origem" width="100%"></p>

## Conclusão

O Holt-Winters aditivo e o SARIMA em ln têm praticamente o mesmo erro na validação cruzada (RMSE de 7,11 e 7,08), e a diferença não é significativa. O modelo que melhora de facto as previsões é o **SARIMA em ln com a variável de feriado**, com RMSE 12,5% mais baixo (6,22), e é o recomendado. No teste de 2016, que não tem feriados em dias úteis, essa vantagem não aparece.

## Referências

1. ISEL (2026). *Métodos de Previsão*: enunciado do trabalho e materiais das aulas, ano letivo 2026/2027.
2. Hyndman, R. J. e Athanasopoulos, G. (2021). *Forecasting: Principles and Practice* (3.ª ed.). OTexts. <https://otexts.com/fpp3/>

# MP - Métodos de Previsão

<p align="center">
  <img src="docs/logo/logo_isel.png" alt="Logótipo do ISEL" width="100%">
</p>

---

**Instituição:** [Instituto Politécnico de Lisboa](https://www.ipl.pt/)  
**Faculdade:** [ISEL - Instituto Superior de Engenharia de Lisboa](https://www.isel.pt/)  
**Repositório:** [MP-Projeto](https://github.com/Ninjaok/MP-Projeto)  
**Curso:** [Mestrado em Matemática Aplicada para a Indústria](https://www.isel.pt/curso/mestrado/mestrado-em-matematica-aplicada-para-industria)  
**Unidade Curricular:** [Métodos de Previsão](https://www.isel.pt/sites/default/files/FUC_202526_4237.pdf)  
**Professor:** [Ana Alexandra Martins](https://www.isel.pt/docentes/ana-alexandra-antunes-figueiredo-martins)  
**Ano letivo:** 2026/2027  

---

## Índice

- [Elementos da Equipa](#elementos-da-equipa)
- [Palavras-Chave](#palavras-chave)
- [Descrição](#descrição)
- [Como Executar o Projeto](#como-executar-o-projeto)
- [Objetivo](#objetivo)
- [Introdução](#introdução)
- [TP3 · 1ª Parte - Pré-processamento dos dados](#tp3--1ª-parte---pré-processamento-dos-dados)
  - [1. Caso seja necessário efetue transformações/correções nos dados…](#1-caso-seja-necessário-efetue-transformaçõescorreções-nos-dados-iniciais)
  - [2. Verifique se existem dados omissos e, em caso afirmativo,…](#2-verifique-se-existem-dados-omissos-e-em-caso-afirmativo-preencha-os-valores-em-falta)
- [TP3 · 2ª Parte - Análise e caracterização da série alvo](#tp3--2ª-parte---análise-e-caracterização-da-série-alvo)
  - [3. Efetue uma análise descritiva dos dados, comentado todos…](#3-efetue-uma-análise-descritiva-dos-dados-comentado-todos-os-valores-e-gráficos-apresentados-indique-e-caracterize-a-presença-de-outliers-nos-dados)
  - [4. Obtenha o cronograma e o correlograma da série e a partir…](#4-obtenha-o-cronograma-e-o-correlograma-da-série-e-a-partir-destes-gráficos-caracterize-justificando-a-série-no-que-diz-respeito-à-tendência-sazonalidade-e-variância)
  - [5. A série é estacionária? Justifique.](#5-a-série-é-estacionária-justifique)
  - [6. Apresente os resultados dos métodos de decomposição clássica e…](#6-apresente-os-resultados-dos-métodos-de-decomposição-clássica-e-stl-comente-os-resultados-obtidos)
  - [7. A partir dos resultados obtidos em 6., reavalie a existência de…](#7-a-partir-dos-resultados-obtidos-em-6-reavalie-a-existência-de-outliers-na-série)
- [TP3 · 3ª Parte - Previsão do número de admissões](#tp3--3ª-parte---previsão-do-número-de-admissões)
  - [8. Utilize um (ou mais) método(s) simples de previsão que…](#8-utilize-um-ou-mais-métodos-simples-de-previsão-que-considere-adequados-para-efetuar-previsões-para-o-conjunto-de-teste)
  - [9. Utilize um (ou mais) método(s) de alisamento exponencial que…](#9-utilize-um-ou-mais-métodos-de-alisamento-exponencial-que-considere-adequados-para-efetuar-previsões-para-o-conjunto-de-teste)
  - [10. Dos métodos considerados em 8. e 9., selecione aquele para o…](#10-dos-métodos-considerados-em-8-e-9-selecione-aquele-para-o-qual-obteve-melhores-resultados-de-previsão)
- [TP3 · 4ª Parte - Previsão do número de admissões utilizando modelos ARIMA ou SARIMA](#tp3--4ª-parte---previsão-do-número-de-admissões-utilizando-modelos-arima-ou-sarima)
  - [11. Utilize um modelo ARIMA ou SARIMA para obter previsões para o…](#11-utilize-um-modelo-arima-ou-sarima-para-obter-previsões-para-o-conjunto-de-teste-explique-detalhadamente-a-escolha-do-modelo-utilizado)
  - [12. Utilizando validação cruzada compare os métodos de previsão…](#12-utilizando-validação-cruzada-compare-os-métodos-de-previsão-selecionado-em-10-e-em-11)
- [TP3 · 5ª Parte - Previsão utilizando modelos de regressão dinâmica](#tp3--5ª-parte---previsão-utilizando-modelos-de-regressão-dinâmica)
  - [13. Utilizando um modelo de regressão dinâmica obtenha um…](#13-utilizando-um-modelo-de-regressão-dinâmica-obtenha-um-modelo-para-prever-ex-post-o-número-de-admissões-utilize-como-possíveis-variáveis-explicativas-as-restantes-variáveis-da-base-de-dados)
  - [14. Apresente a equação do modelo selecionado em 13.](#14-apresente-a-equação-do-modelo-selecionado-em-13)
  - [15. Como conclusão deste trabalho, apresente,…](#15-como-conclusão-deste-trabalho-apresente-fundamentadamente-o-modelo-que-recomenda-seja-utilizado-para-prever-o-número-de-admissões-para-10-dias-pode-ainda-apresentar-ideias-ou-sugestões-para-melhorar-as-previsões-obtidas)
- [TP1 · Resumo e diferenças face ao TP2](#tp1--resumo-e-diferenças-face-ao-tp2)
- [Conclusão](#conclusão)
- [Referências](#referências)

## Elementos da Equipa

- [Luan Ribeiro](https://github.com/Ninjaok) - 54993
- [Artur Albuquerque](https://www.linkedin.com/in/artur-albuquerque/) - 55793
- [Samuel Pires](https://www.linkedin.com/in/samuelcfpires/) - 55799

## Palavras-Chave

Palavras-chave: Time Series; Forecasting; STL Decomposition; Exponential Smoothing; Holt-Winters; SARIMA; Seasonality; Cross-Validation; Hospital Admissions.

## Descrição

Este repositório reúne os trabalhos práticos de Métodos de Previsão, guardados como modelos antigos de referência. O tema é a previsão do número diário de admissões num hospital (`Hospital Admission_2`), com dados de 2009 a 2016.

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

O objetivo do projeto de Métodos de Previsão é utilizar as competências adquiridas na sala de aula num projeto prático: prever o número de admissões num hospital.

- **Primeiro projeto (TP1):** preparar e analisar os dados e prever com métodos simples e de alisamento exponencial.
- **Segundo projeto (TP2):** acrescentar modelos ARIMA/SARIMA e validação cruzada.
- **Terceiro projeto (TP3):** acrescentar modelos de regressão dinâmica e recomendar o modelo final.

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

As tabelas com os valores estão em [`docs/informacoes_tecnicas.md`](docs/informacoes_tecnicas.md#tabelas-de-resultados) as fórmulas em [`docs/formulas.md`](docs/formulas.md), as contas em [`docs/calculos.md`](docs/calculos.md) e as demonstrações em [`docs/provas_matematicas.md`](docs/provas_matematicas.md).

As figuras também estão reunidas por parte e ponto em [`docs/figuras/`](docs/figuras/README.md).

Segue a estrutura do TP3 (pontos 1 a 15): os pontos 1 a 12 são os do TP2 e os pontos 13 a 15 estão por resolver.

## TP3 · 1ª Parte - Pré-processamento dos dados

### 1. Caso seja necessário efetue transformações/correções nos dados iniciais.

**Temperaturas trocadas.** A "temperatura média" é inferior à "temperatura mínima" em todos os 2922 dias, o que é impossível. O mais provável é que os nomes das duas colunas estejam trocados, pelo que trocámos os valores das colunas `Minimum Temperature` e `Mean Temperature`. Depois da troca, mínima ≤ média ≤ máxima em todos os dias, e a média fica, em média, a −0,32 °C do ponto médio (mínima + máxima)/2 (antes da troca, a distância era de −4,43 °C). Os dados confirmam, assim, a interpretação. A causa deve, ainda assim, ser confirmada com quem forneceu os dados.

**Colunas de calendário.** `day_of_week`, `day_of_year` e `is_weekend` coincidem com a data em todos os dias.

**PM2.5 > PM10.** Em 13 dias a concentração de partículas finas é superior à de partículas grossas, o que é fisicamente impossível. A correção é descrita mais abaixo.

**Outras transformações.** Não são precisos ajustes de calendário, *per capita* ou de inflação (MP3, slides 3 a 5). Os dados são contagens diárias de um só hospital, sem valores monetários nem população de referência, e a diferença entre dias úteis e fins de semana é tratada como sazonalidade (pontos 4 e 6).

📊 Valores: [tabela 1](docs/informacoes_tecnicas.md#tabela-1) · [tabela 2](docs/informacoes_tecnicas.md#tabela-2) · [tabela 3](docs/informacoes_tecnicas.md#tabela-3)

#### Correção das concentrações de partículas (PM10 e PM2.5)

O PM2.5 corresponde à fração das partículas com diâmetro inferior a 2,5 µm, estando por isso contido no PM10. Fisicamente, PM2.5 ≤ PM10 em todas as observações. Esta condição é violada em 13 dias (0,44% dos dados), o que indica erros de medição ou de registo.

Como não é possível saber qual dos dois valores está errado, ambos foram considerados omissos nesses dias e preenchidos por **interpolação linear**. A opção de eliminar as linhas foi rejeitada, porque criaria dias em falta numa série diária e comprometeria a análise temporal.

A interpolação linear é adequada neste caso porque:

1. **Os omissos são escassos e isolados:** 13 em 2922 dias, com no máximo 2 dias consecutivos.
2. **Os valores vizinhos são informativos:** a autocorrelação no lag 1 é 0,67 (PM10) e 0,68 (PM2.5), ou seja, a concentração de um dia está fortemente associada à do dia anterior.
3. **A correção não altera a distribuição das variáveis:** a média e o desvio padrão variam menos de 0,05 µg/m³ após a interpolação.

Como limitação, a interpolação assume uma variação gradual entre dias consecutivos e pode suavizar eventuais picos reais nos dias corrigidos. Dado o número reduzido de casos, este efeito é desprezável. A série alvo (admissões hospitalares) não é afetada por esta correção.

📊 Valores: [tabela 4](docs/informacoes_tecnicas.md#tabela-4)

### 2. Verifique se existem dados omissos e, em caso afirmativo, preencha os valores em falta.

Fizeram-se as duas verificações do exemplo de Melbourne das aulas (MP3):

1. **Datas em falta.** Entre 01/01/2009 e 31/12/2016 esperam-se 2922 dias (2012 e 2016 são bissextos). O ficheiro tem 2922 linhas, sem datas repetidas, pelo que não falta nenhum dia.
2. **Valores em falta por coluna.** Nos dados lidos do ficheiro não há nenhum valor em falta, em nenhuma coluna.

Os únicos valores omissos são, por isso, os 13 pares PM10/PM2.5 que a Q1 marcou como omissos por serem fisicamente impossíveis (PM2.5 > PM10). Foram preenchidos por interpolação linear e, depois disso, não resta nenhum valor em falta. A série alvo (admissões) está completa e não precisou de preenchimento.

📊 Valores: [tabela 5](docs/informacoes_tecnicas.md#tabela-5)

## TP3 · 2ª Parte - Análise e caracterização da série alvo

### 3. Efetue uma análise descritiva dos dados, comentado todos os valores e gráficos apresentados. Indique e caracterize a presença de outliers nos dados.

### 3.1 Efetue uma análise descritiva dos dados, comentado todos os valores e gráficos apresentados.

O conjunto de dados tem o número de admissões numa unidade hospitalar em cada dia, de 1 de janeiro de 2009 a 31 de dezembro de 2016. Além da data e das admissões, inclui as condições atmosféricas de cada dia: qualidade do ar, temperatura, humidade, pressão atmosférica e vento. A tabela abaixo tem as estatísticas de cada variável, com o coeficiente de variação (CV = desvio padrão/média) e o coeficiente de assimetria.

#### 1. NO2: concentração diária de dióxido de azoto no ar, em µg/m³
Varia entre 5,7 e 119,8 µg/m³, com média ≈ 75,5 e mediana 78,1. O CV ≈ 0,41 indica dispersão considerável e a assimetria ≈ −0,28 uma ligeira assimetria à esquerda.
No histograma, a distribuição é aproximadamente uniforme nos valores centrais e há muito poucas observações abaixo de 20 µg/m³. A classe mais frequente fica encostada ao máximo, com um corte abrupto em 119,8: há 57 dias com valores ≥ 119 (ver o código abaixo). Isto sugere um limite de medição ou de registo (valores truncados). Não foi corrigido, porque o NO2 não entra nas previsões.

#### 2. PM10/PM2.5: concentração diária de partículas grossas/finas, em µg/m³
O PM10 varia entre ≈ 3,5 e 65,7, com média ≈ 25,5 e mediana ≈ 23,4. O PM2.5 varia entre ≈ 1,7 e 35,3, com média ≈ 12,6 e mediana ≈ 11,5.
Os CV são altos (≈ 0,44 e 0,51) e as assimetrias de 0,91 e 0,87, respetivamente: distribuições com dispersão considerável e moderadamente assimétricas à direita. Os histogramas confirmam-no, com distribuições unimodais e uma cauda longa à direita (dias de poluição elevada).

#### 3. Temperatura mínima/máxima/média diária, em °C
As temperaturas mínimas (entre 1,35 e 24,36; média ≈ 13,88; desvio padrão ≈ 3,88), máximas (entre 8,03 e 35,85; média ≈ 20,0; desvio padrão ≈ 5,22) e médias (entre 5,49 e 28,86; média ≈ 16,63; desvio padrão ≈ 4,25) têm CV moderados e parecidos (≈ 0,28, 0,26 e 0,26).
Os três histogramas são bimodais: os dois "montes" correspondem ao inverno e ao verão (ciclo anual), com um "vale" nas estações intermédias.
A temperatura mínima tem assimetria ≈ −0,23, ligeira à esquerda: no histograma, o "monte" da direita (verão) é um pouco mais alto do que o da esquerda.
A temperatura máxima tem assimetria ≈ 0,36, moderada à direita: o "monte" da esquerda (inverno) é mais alto e a cauda direita (dias de calor) é mais longa.
A temperatura média tem assimetria ≈ 0,11, praticamente simétrica: os dois "montes" têm altura e largura semelhantes.

#### 4. Humidade relativa diária, em %
Varia entre ≈ 35,5% e 98,4%, com média ≈ 75,6% e mediana ≈ 76,5%. O CV ≈ 0,13 indica pouca dispersão e a assimetria ≈ −0,60 uma assimetria moderada à esquerda.
O histograma mostra uma distribuição unimodal com a cauda longa à esquerda (dias secos).

#### 5. Pressão atmosférica diária, em hPa
Varia entre ≈ 979,6 e 1037,0 hPa, com média e mediana praticamente iguais (≈ 1014,4 hPa).
O CV ≈ 0,006 indica uma dispersão muito pequena em termos relativos. A assimetria ≈ −0,33 é ligeira, à esquerda.
No histograma, a cauda esquerda (pressões baixas, associadas a depressões de inverno) é ligeiramente mais longa.

#### 6. Velocidade média diária do vento a 10 m, em m/s
Varia entre ≈ 0,09 e 11,04 m/s, com média ≈ 4,03 e mediana ≈ 3,95.
O CV ≈ 0,45 indica dispersão considerável e a assimetria ≈ 0,26 uma ligeira assimetria à direita, que o histograma confirma (cauda direita um pouco mais longa: dias de vento forte).

#### 7. Direção média diária do vento a 10 m, em graus
É uma variável circular (0° e 360° são a mesma direção), pelo que a média aritmética (≈ 241,9°) não tem significado. Por isso, a variável foi retirada da tabela e do painel de histogramas. A média circular é ≈ 332,6°, isto é, nor-noroeste, e o comprimento do vetor médio é R ≈ 0,51 (entre 0, direções espalhadas, e 1, todas iguais), o que indica uma concentração moderada.
O histograma em forma de rosa dos ventos confirma que o vento sopra com muita frequência de nor-noroeste (pela convenção meteorológica, a direção indica de onde o vento sopra) e cada vez menos à medida que a direção se afasta desta.

#### 8. Número de admissões diárias no hospital
Varia entre 9 e 76, com média ≈ 34,6 e mediana 35. O CV ≈ 0,38 indica alguma dispersão e a assimetria ≈ 0,14 uma ligeira assimetria à direita.
O histograma não tem a forma de uma distribuição unimodal: tem dois "montes", perto de 20 e de 40 admissões, que resultam da mistura dos fins de semana (≈ 20 admissões) com os dias úteis (≈ 40). Os boxplots por dia da semana, a seguir, mostram-no diretamente.

<table>
  <tr>
    <td width="50%" valign="top"><img src="figures/boxplots/01_boxplot_no2.png" alt="Boxplot: NO2" width="100%"></td>
    <td width="50%" valign="top"><img src="figures/boxplots/01_boxplot_pm10.png" alt="Boxplot: PM10" width="100%"></td>
  </tr>
  <tr>
    <td width="50%" valign="top"><img src="figures/boxplots/01_boxplot_pm25.png" alt="Boxplot: PM2.5" width="100%"></td>
    <td width="50%" valign="top"><img src="figures/boxplots/01_boxplot_temperatura_minima.png" alt="Boxplot: temperatura mínima" width="100%"></td>
  </tr>
  <tr>
    <td width="50%" valign="top"><img src="figures/boxplots/01_boxplot_temperatura_media.png" alt="Boxplot: temperatura média" width="100%"></td>
    <td width="50%" valign="top"><img src="figures/boxplots/01_boxplot_temperatura_maxima.png" alt="Boxplot: temperatura máxima" width="100%"></td>
  </tr>
  <tr>
    <td width="50%" valign="top"><img src="figures/boxplots/01_boxplot_humidade.png" alt="Boxplot: humidade relativa" width="100%"></td>
    <td width="50%" valign="top"><img src="figures/boxplots/01_boxplot_pressao.png" alt="Boxplot: pressão à superfície" width="100%"></td>
  </tr>
  <tr>
    <td width="50%" valign="top"><img src="figures/boxplots/01_boxplot_vento.png" alt="Boxplot: velocidade do vento" width="100%"></td>
    <td width="50%" valign="top"><img src="figures/boxplots/01_boxplot_admissoes.png" alt="Boxplot: admissões diárias" width="100%"></td>
  </tr>
  <tr>
    <td colspan="2" align="center" valign="top"><img src="figures/02_rosa_dos_ventos.png" alt="Rosa dos ventos da direção do vento" width="50%"></td>
  </tr>
</table>

📊 Valores: [tabela 6](docs/informacoes_tecnicas.md#tabela-6)

#### Admissões por dia da semana e por mês

**Dia da semana.** O número de admissões depende fortemente do dia da semana. Nos dias úteis, a mediana situa-se entre 39 e 43 admissões, com valores mais elevados à segunda e à terça-feira. Ao fim de semana, a mediana desce para cerca de 20 (19 ao sábado e 20 ao domingo), ou seja, aproximadamente metade. A dispersão também é maior nos dias úteis (amplitude interquartil de cerca de 15 admissões) do que ao fim de semana (cerca de 7), o que sugere que a variabilidade acompanha o nível da série. Os outliers concentram-se sobretudo no fim de semana (valores acima de 34, até 60). Como estes limites são calculados dentro de cada dia da semana, estes valores podem refletir fins de semana de inverno, com nível mais alto, e não necessariamente anomalias. Serão reavaliados na pergunta 7, a partir dos resíduos da decomposição.

**Mês.** Observa-se um padrão anual: as admissões são mais elevadas no inverno (medianas de 45 em janeiro e 46 em fevereiro) e mais baixas no verão, com o mínimo em agosto (mediana de 27). As caixas mensais são largas, porque cada mês mistura dias úteis e fins de semana, e não se identificam outliers.

**Conclusão.** A série apresenta duas sazonalidades: uma semanal, dominante, com o nível a cair para cerca de metade ao fim de semana, e uma anual, mais suave, com mais admissões no inverno. Esta estrutura explica a forma pouco definida do histograma e justifica a utilização de um período sazonal de 7 dias nas análises seguintes.

<table>
  <tr>
    <td><img src="figures/03_dia_semana.png" alt="Admissões por dia da semana" width="100%"></td>
  </tr>
  <tr>
    <td><img src="figures/03_mes.png" alt="Admissões por mês" width="100%"></td>
  </tr>
</table>

📊 Valores: [admissões por dia da semana e por mês](docs/informacoes_tecnicas.md#admissões-por-dia-da-semana-e-por-mês)

### 3.2 Indique e caracterize a presença de outliers nos dados.

Os outliers foram identificados pela regra do boxplot: valores abaixo de Q1 − 1,5·IQ ou acima de Q3 + 1,5·IQ, e outliers extremos com 3·IQ.

**Série alvo.** As admissões hospitalares não apresentam outliers: todos os valores (entre 9 e 76) estão dentro dos limites [−10, 78]. No entanto, a série tem sazonalidade semanal e anual fortes, que podem mascarar valores anómalos. Um valor elevado num domingo, por exemplo, pode ser anómalo para um domingo sem sair dos limites globais. A presença de outliers será por isso reavaliada na pergunta 7, a partir dos resíduos da decomposição, onde a tendência e a sazonalidade já foram removidas.

**Variáveis explicativas.** Os outliers concentram-se em meses específicos, o que indica fenómenos meteorológicos reais e não erros de medição:

- **Pressão atmosférica:** 168 outliers, 13 deles extremos, concentrados entre dezembro e fevereiro. Corresponde a valores baixos associados a tempestades de inverno.
- **PM10 e PM2.5:** 77 e 58 outliers, sobretudo no outono e no inverno, períodos em que a menor dispersão atmosférica favorece episódios de poluição elevada.
- **Humidade relativa:** 51 outliers, valores baixos sobretudo em julho, setembro e março, compatíveis com dias secos.
- **Velocidade do vento:** 11 outliers no inverno, compatíveis com dias de vento forte.
- **Temperatura mínima:** 1 outlier em janeiro, um dia particularmente frio.

Os gráficos a seguir à tabela mostram quando ocorrem estes outliers (a vermelho), para as variáveis que os têm em maior número.

Por serem valores plausíveis e com explicação sazonal, estes outliers não foram corrigidos nem removidos.

<p align="center"><img src="figures/03_outliers_variaveis.png" alt="Outliers das variáveis explicativas ao longo do tempo" width="100%"></p>

📊 Valores: [tabela 7](docs/informacoes_tecnicas.md#tabela-7)

### 4. Obtenha o cronograma e o correlograma da série e a partir destes gráficos, caracterize, justificando, a série no que diz respeito à tendência, sazonalidade e variância.

Foram obtidos o cronograma da série (completo e ampliado para janeiro a março de 2015), o correlograma (*lags* até 49 e até 730 dias), um gráfico sazonal (perfil médio da semana em cada ano) e o desvio padrão em janelas deslizantes de 30 dias.

**Tendência: a série não tem tendência de longo prazo.**
- *Cronograma:* a série oscila em torno de um nível estável entre 2009 e 2012, desce entre meados de 2013 e o fim de 2014 e recupera a partir de 2015 para valores semelhantes aos iniciais. Não há crescimento ou decrescimento contínuo.
- *Correlograma:* as autocorrelações não decaem de forma contínua com o lag, como numa série com tendência. Oscilam com um período de 7 dias. O decaimento lento dos picos semanais (r₇ = 0,75 até r₄₉ = 0,61) deve-se à sazonalidade, não a uma tendência.

**Sazonalidade: a série tem sazonalidade semanal e anual.**
- *Cronograma:* no gráfico ampliado, cinco dias com 40 a 70 admissões alternam com dois dias perto de 20, correspondentes ao fim de semana. No gráfico completo, todos os anos têm picos no inverno e vales no verão. O gráfico sazonal mostra o mesmo perfil semanal em todos os anos, mas com a quebra de fim de semana bem mais pequena em 2013 e 2014.
- *Correlograma:* autocorrelações elevadas em todos os múltiplos de 7 (r₇ = 0,75, r₁₄ = 0,71, r₂₁ = 0,68) e próximas de zero nos lags intermédios, o que confirma o período de 7 dias. Nos lags longos, os picos semanais formam uma onda com mínimo perto do lag 182 (r = 0,39) e máximo perto do lag 364 (r = 0,56), o que confirma a sazonalidade anual.

**Variância: a variância não é constante.**
- *Por dia da semana:* no boxplot semanal (ponto 3), os fins de semana têm menor dispersão do que os dias úteis (amplitude interquartil de 7 contra 14 a 16 admissões).
- *Ao longo do tempo:* o desvio padrão em janelas deslizantes de 30 dias (como no exemplo de Melbourne das aulas) acompanha o nível da série. A correlação entre a média e o desvio padrão móveis é 0,78, e o desvio padrão médio desce de cerca de 12 (2009–2012) para 7,5 em 2013 e 9,1 em 2014, voltando a 12,5–13,0 em 2015–2016.

Uma variância que cresce com o nível sugere uma estrutura multiplicativa (ponto 6) e justifica testar o logaritmo (Q11).

<table>
  <tr>
    <td><img src="figures/04_cronograma_completo.png" alt="Cronograma de 2009 a 2016" width="100%"></td>
  </tr>
  <tr>
    <td><img src="figures/04_cronograma_2015.png" alt="Cronograma de janeiro a março de 2015" width="100%"></td>
  </tr>
</table>

<table>
  <tr>
    <td><img src="figures/05_correlograma_49.png" alt="Correlograma até 49 dias" width="100%"></td>
  </tr>
  <tr>
    <td><img src="figures/05_correlograma_730.png" alt="Correlograma até 730 dias" width="100%"></td>
  </tr>
</table>

<p align="center"><img src="figures/05_sazonal_e_variancia.png" alt="Gráfico sazonal e variância móvel" width="100%"></p>

📊 Valores: [tabela 8](docs/informacoes_tecnicas.md#tabela-8)

### 5. A série é estacionária? Justifique.

**A série não é estacionária.**

Uma série é (fracamente) estacionária quando a média e a variância são constantes ao longo do tempo e a autocorrelação depende apenas do desfasamento. A série das admissões viola estas condições:

- **Média não constante:** o nível da série depende do dia da semana (cerca de 40 admissões nos dias úteis contra 20 ao fim de semana) e da época do ano (mais admissões no inverno), e sofre uma descida entre meados de 2013 e o fim de 2014. A presença de sazonalidade é, por si só, suficiente para concluir que a série não é estacionária.
- **Variância não constante:** a amplitude das oscilações é menor ao fim de semana do que nos dias úteis e acompanha o nível da série ao longo do tempo (ponto 4).
- **Correlograma:** numa série estacionária, as autocorrelações decaem rapidamente para zero. Aqui, as autocorrelações nos múltiplos de 7 mantêm-se elevadas e decaem muito lentamente (r₇ = 0,75, r₄₉ = 0,61), e nos lags longos surge uma oscilação anual.

**Não estacionária não significa raiz unitária.** A não estacionariedade vem da sazonalidade e da quebra de nível de 2013–2014, e não de um passeio aleatório. Os testes formais estão na Q11 (ponto 2), aplicados à série de treino: o ADF rejeita a raiz unitária (ADF-3: valor-p 0,036; ADF-2: 0,005), enquanto o KPSS rejeita a estacionariedade (estatística 2,06, acima do valor crítico de 1%, 0,739). Os dois testes são afetados pela sazonalidade e pela quebra de nível (Pasta 10, slide 30) e só passam a concordar depois da diferenciação sazonal.

### 6. Apresente os resultados dos métodos de decomposição clássica e STL. Comente os resultados obtidos.

**Escolha da sazonalidade.** A série repete-se de semana para semana: nos dias úteis há cerca de 40 admissões, ao fim de semana cerca de 20, e o correlograma tem picos em todos os múltiplos de 7 (r₇ = 0,75, r₁₄ = 0,71, r₂₁ = 0,68 e r₂₈ = 0,67). Por isso, usámos um ciclo de 7 dias na decomposição clássica e na STL. Existe também um ciclo anual, mais fraco, com mais admissões no inverno. Como estes dois métodos trabalham com um só ciclo, esse efeito fica incluído na tendência, que por isso sobe no inverno e desce no verão. A MSTL, apresentada no fim, separa os dois ciclos.

**Aditivo ou multiplicativo.** No modelo aditivo ($Y_t = T_t + S_t + R_t$) a amplitude sazonal é constante; no multiplicativo ($Y_t = T_t \times S_t \times R_t$) é proporcional ao nível (MP4, slides 13 a 15). A primeira tabela abaixo compara, em cada ano, a média dos dias úteis com a dos fins de semana.

A diferença acompanha o nível: cai para 11,0 em 2013 e 14,5 em 2014, quando o nível desce, e a correlação entre o nível anual e a diferença é 0,91. A razão varia menos do que a diferença (CV de 0,12 contra 0,23). Os dados apontam, por isso, para uma sazonalidade **multiplicativa**, o que é coerente com a variância que acompanha o nível (ponto 4).

Mesmo assim, apresentam-se as decomposições **aditivas**, como aproximação, por duas razões. A STL só faz decomposições aditivas (a versão multiplicativa obtém-se aplicando-a a $\ln Y_t$, que é o que a Q11 faz com o SARIMA). E a amplitude só muda de forma visível em 2013–2014: a parte dessa variação que o modelo aditivo não capta vai para o resíduo. Para comparação, a decomposição clássica multiplicativa dá fatores sazonais de 0,59 ao sábado e 0,62 ao domingo, isto é, ao fim de semana o nível cai para cerca de 60%.

**Decomposição clássica.** O método separa a série em três partes: a tendência (o nível de fundo, calculado com uma média móvel de 7 dias), a sazonalidade (o padrão da semana) e o resíduo (o que sobra).

- A tendência varia entre 17,7 e 55,4 admissões, com o máximo em fevereiro de 2012 e o mínimo em agosto de 2014. Sobe no inverno e desce no verão, e fica claramente mais baixa entre 2013 e 2014. Não existe nos 3 primeiros nem nos 3 últimos dias da série.
- A sazonalidade dá um valor para cada dia da semana, igual em toda a série. De segunda a sexta há mais admissões do que o nível de fundo (entre +3,7 e +7,8, com o máximo à terça) e ao sábado e ao domingo há muito menos (−14,5 e −13,3).
- O resíduo tem média 0 e desvio padrão de 6,46, e 90% dos dias ficam entre −10,1 e 10,5. Os dias mais fora do normal são 9/2/2016 (−30,5), 1/5/2012 (−27,1) e 25/12/2012 (−25,5), abaixo, e 9/11/2014 (+27,3), 2/12/2011 (+22,2) e 4/4/2016 (+20,4), acima.

**Decomposição STL.** O método faz a mesma separação com regressões locais (*loess*) e calcula a tendência em todos os dias. Usámos uma janela de 15 dias para a tendência (pouco mais de duas semanas: alisa o ciclo semanal, mas acompanha o ciclo anual e a quebra de 2013–2014) e uma sazonalidade periódica, que repete o mesmo padrão semanal em toda a série. No `statsmodels`, a sazonalidade periódica obtém-se com uma janela sazonal muito larga (`seasonal = 10·n + 1`) **e** `seasonal_deg=0`. Com o grau 1, que é o valor por omissão, cada dia da semana segue uma reta ao longo dos 8 anos, e o padrão parece mudar de forma linear (a quinta-feira, por exemplo, passaria de +5,9 em 2009 para +2,9 em 2016) sem que isso esteja nos dados.

- A tendência é muito parecida com a da clássica (entre 18,2 e 54,3), mas existe em todos os dias. A média anual mostra o mesmo percurso: 36,7 em 2009, 37,2 em 2010 e 2011, 36,5 em 2012, 27,7 em 2013, 30,1 em 2014, 35,4 em 2015 e 35,9 em 2016.
- O padrão da semana é constante por construção e praticamente igual ao da clássica: segunda +7,0, terça +7,8, quarta +4,9, quinta +4,4, sexta +3,7, sábado −14,5 e domingo −13,3.
- O resíduo tem média 0 e desvio padrão de 6,51, e 90% dos dias ficam entre −10,1 e 10,5. Os dias mais fora do normal são 9/2/2016 (−31,2), 1/5/2012 (−26,9) e 1/11/2010 (−25,7), abaixo, e 9/11/2014 (+27,6), 16/6/2009 (+22,3) e 2/12/2011 (+20,7), acima.

**Como muda, de facto, o padrão da semana.** Para ver a variação real sem lhe impor uma forma, calculou-se a média de $Y_t$ menos a média móvel de 7 dias, por dia da semana e por ano (última tabela abaixo). O efeito do sábado é −15,8 em 2009, −8,7 em 2013 e −17,0 em 2015: a quebra de fim de semana encolhe quando o nível desce e volta a crescer depois. É a leitura multiplicativa outra vez. Numa decomposição aditiva com padrão constante, esta variação fica no resíduo.

**MSTL.** Como a série tem duas sazonalidades (ponto 4), juntou-se uma terceira decomposição, a MSTL, que estima ao mesmo tempo uma componente semanal (7 dias) e uma anual (365 dias). A componente anual, em média por mês, vai de +8,9 admissões em janeiro a −8,2 em agosto: mais admissões no inverno e menos no verão, como no correlograma. Com o ciclo anual separado, a tendência da MSTL fica mais lisa e mostra sobretudo a quebra de nível (médias anuais de 36,6 a 37,5 em 2009–2011, 28,7 em 2013, 30,3 em 2014 e 36,2 em 2016), e o resíduo tem desvio padrão de 5,14, menor do que o da STL (6,51).

**Comparação.** Os métodos contam a mesma história: o nível da série sobe no inverno e desce no verão, cai em 2013 e 2014 e recupera depois, há bastante mais admissões nos dias úteis do que ao fim de semana, e o resíduo fica à volta de zero. A clássica usa um único padrão semanal e não calcula a tendência nas pontas da série; a STL calcula-a em todos os dias; a MSTL separa ainda o ciclo anual da tendência. Como os métodos apontam para os mesmos dias fora do normal, esses dias estão mesmo nos dados e não são um efeito do método. Serão analisados no ponto 7.

📊 Valores: [tabela 9](docs/informacoes_tecnicas.md#tabela-9)

<p align="center"><img src="figures/06_decomposicao_classica.png" alt="Decomposição clássica" width="100%"></p>

<p align="center"><img src="figures/06_decomposicao_stl.png" alt="Decomposição STL" width="100%"></p>

📊 Valores: [tabela 10](docs/informacoes_tecnicas.md#tabela-10) · [tabela 11](docs/informacoes_tecnicas.md#tabela-11) · [tabela 12](docs/informacoes_tecnicas.md#tabela-12)

<p align="center"><img src="figures/06_decomposicao_mstl.png" alt="Decomposição MSTL" width="100%"></p>

### 7. A partir dos resultados obtidos em 6., reavalie a existência de outliers na série.

**Método.** Para a deteção de outliers, aplicou-se a regra do boxplot à componente residual das decomposições do ponto 6, na qual a tendência e a sazonalidade já foram removidas. Considera-se outlier um dia cujo resíduo se situe abaixo de Q1 − 1,5·IQ ou acima de Q3 + 1,5·IQ, em que IQ = Q3 − Q1 é a amplitude interquartil. Os limites calculados com 3·IQ identificam os outliers extremos. A regra foi aplicada aos resíduos da decomposição clássica, da STL e, como verificação complementar, da MSTL do ponto 6.

**O que mudou face ao ponto 3.** Nas admissões originais não havia nenhum outlier, e nos resíduos há 60 na clássica e 62 na STL. A sazonalidade escondia-os. As 14 admissões de 9/2/2016 (terça-feira), por exemplo, não se destacam na análise original, mas ficam 31 admissões abaixo do valor que a tendência e a sazonalidade da STL indicam para esse dia. Com a regra de 1,5·IQ, os limites vão de −16,2 a 16,3 admissões na clássica e de −16,4 a 16,5 na STL (tabela abaixo). Em cada método há um único outlier extremo (3·IQ): o 9/2/2016, terça-feira de Carnaval, com 14 admissões. Na STL, os 43 outliers abaixo do esperado caem todos em dias úteis (nenhum ao sábado ou ao domingo), e os 19 acima repartem-se por todos os dias da semana.

**STL robusta.** O slide 23 do MP4 refere que a STL é robusta a fenómenos anómalos, mas essa robustez só existe com a opção `robust=True`, que está desligada por omissão (também no R). Com ela, os dias anómalos pesam menos na estimação e os seus resíduos ficam maiores: a STL robusta marca 115 outliers (9 extremos) em vez de 62, e os 24 dias comuns abaixo continuam todos marcados. Mantivemos a versão normal, para comparar os três métodos nas mesmas condições.

**Os dias em que os três métodos concordam.** A MSTL marca 65 dias, mas só 24 são marcados também pela clássica e pela STL, e esses são os outliers mais fiáveis. Dos 24, 18 estão abaixo do esperado e 6 acima.

- **Abaixo do esperado (18 dias).** São todos dias úteis com entre 12 e 28 admissões, valores típicos de um fim de semana. As datas coincidem com feriados e dias de tolerância de ponto em Portugal: Ano Novo (1/1/2010), Carnaval (16/2/2010, 8/3/2011 e 9/2/2016), Sexta-Feira Santa (6/4/2012 e 3/4/2015), 25 de Abril (2011 e 2012), 1 de Maio (2012), Corpo de Deus (23/6/2011 e 7/6/2012), Santo António (13/6/2011), Assunção (15/8/2011), 5 de Outubro (2012), Todos os Santos (1/11 de 2010, 2011 e 2012) e Natal (25/12/2012). Ou seja, nestes dias o hospital recebe menos doentes, como num fim de semana.
- **O calendário da época explica também as ausências.** Entre 2013 e 2015 estiveram suspensos quatro feriados: Corpo de Deus, 5 de Outubro, 1 de Novembro e 1 de Dezembro. Por isso o 1 de Novembro é outlier em 2010, 2011 e 2012 e não em 2013 (28 admissões numa sexta-feira, com um resíduo normal, −0,1), e volta a ficar baixo em 2016, quando os feriados foram repostos (resíduo de −19,3). O 1 de Dezembro segue o mesmo padrão: resíduos de cerca de −23 em 2009–2011, de 0,7 e −2,0 em 2014 e 2015 e de −20,6 em 2016; e o Corpo de Deus de 2016 (26/5) também fica baixo (−19,9). Da mesma forma, a tolerância de ponto no Carnaval existiu em 2009–2011 e em 2016, e não em 2012–2015: os resíduos do Carnaval vão de −31,2 a −16,8 nos anos com tolerância e de −6,0 a +5,4 nos anos sem (tabelas abaixo).
- **Outros feriados.** Entre os 10 maiores resíduos da STL aparecem ainda o 5 de Outubro de 2010 e o 1 de Dezembro de 2009, 2010 e 2011, que ficam fora dos 24 por não serem marcados pelos três métodos. O padrão é sistemático.
- **A cidade.** O 13 de junho (Santo António) só é feriado municipal em Lisboa, o que sugere que o hospital é de Lisboa. Fica como pista, porque a informação disponibilizada não identifica a cidade.
- **Acima do esperado (6 dias).** São 12/5/2010 (58 admissões), 7/2/2012 (76), 29/1/2013 (67), 4/1/2014 (41, num sábado), 9/11/2014 (60, num domingo) e 4/4/2016 (66). Não têm explicação de calendário: três ocorrem em janeiro e fevereiro, época de mais admissões, e dois caem ao fim de semana com valores muito acima do habitual (cerca de 20). Podem corresponder a episódios de procura excecional.

**Conclusão.** A reavaliação mostra que a série tem outliers que o ponto 3 não detetou, porque a sazonalidade os escondia. A maior parte dos dias em que os três métodos concordam (18 em 24) são dias úteis com poucas admissões que coincidem com feriados, e os restantes são picos de procura sem causa de calendário evidente. Correspondem a acontecimentos reais, mas distorcem a estimação dos modelos de previsão; por isso são corrigidos no conjunto de treino, no início da 3ª Parte. Nenhum dos 24 dias cai no período de teste (22 a 31 de dezembro de 2016), e a avaliação das previsões usa sempre os valores observados. Os feriados terão, ainda assim, de ser tidos em conta na previsão: o conjunto de teste inclui o Natal, e métodos que assumem um padrão semanal fixo podem errar mais nesses dias (a Q11 testa uma variável binária de feriado).

<p align="center"><img src="figures/06_residuos_decomposicoes.png" alt="Resíduos das decomposições" width="100%"></p>

📊 Valores: [tabela 13](docs/informacoes_tecnicas.md#tabela-13)

<p align="center"><img src="figures/06_outliers_stl.png" alt="Resíduo da STL com os outliers assinalados" width="100%"></p>

📊 Valores: [tabela 14](docs/informacoes_tecnicas.md#tabela-14) · [tabela 15](docs/informacoes_tecnicas.md#tabela-15) · [tabela 16](docs/informacoes_tecnicas.md#tabela-16) · [tabela 17](docs/informacoes_tecnicas.md#tabela-17) · [tabela 18](docs/informacoes_tecnicas.md#tabela-18) · [tabela 19](docs/informacoes_tecnicas.md#tabela-19)

## TP3 · 3ª Parte - Previsão do número de admissões
Comece por dividir os dados: Considere para teste os últimos dez dias, entre 22/12/2016 e 31/12/2016, inclusive. As restantes observações constituem a série de treino.

**Preparação: divisão treino/teste e correção dos outliers.** Os 24 outliers do ponto 7 são acontecimentos reais, mas distorcem a estimação dos modelos. Por isso, no treino, cada um é substituído pelo valor esperado da decomposição: a soma da tendência com a sazonalidade da STL periódica, isto é, o valor que a série teria se o resíduo desse dia fosse zero. Esta correção foi preferida a uma interpolação linear porque preserva o perfil semanal: substituir uma segunda-feira atípica (~17 admissões) pela média dos dias vizinhos esbateria a diferença normal entre dias úteis e fins de semana, enquanto o valor esperado repõe o nível típico de uma segunda-feira (~40 admissões).

Para que o teste não influencie nenhuma decisão, a deteção e a correção são refeitas só com o treino; a deteção dá os mesmos 24 dias do ponto 7. Ficam duas séries:

- `serie_ajuste`: a série com os 24 dias corrigidos, usada para **estimar** os modelos (`treino`);
- `serie_original`: os valores observados, usados sempre para **avaliar** as previsões (o `teste` e, na Q12, as janelas da validação cruzada).

Nenhum dos 24 dias cai no teste, pelo que o conjunto de teste é igual nas duas séries.

<p align="center"><img src="figures/07_treino_corrigido.png" alt="Série de treino corrigida" width="100%"></p>

📊 Valores: [tabela 20](docs/informacoes_tecnicas.md#tabela-20)

### 8. Utilize um (ou mais) método(s) simples de previsão que considere adequado(s) para efetuar previsões para o conjunto de teste.

Usaram-se quatro métodos simples de referência (*benchmarks*): média, naïve, naïve sazonal (m=7) e deriva. Como a série tem sazonalidade semanal forte e não tem tendência, o candidato natural é o **naïve sazonal**, o único que reproduz o perfil da semana; os outros servem de comparação.

No conjunto de teste (tabela abaixo), o **naïve sazonal** é claramente o melhor (RMSE 8,933; MAPE 17,3%): copia a última semana do treino e acerta o padrão dias úteis/fim de semana. O **naïve** e a **deriva** falham (MAPE ≈ 54%), porque projetam a última observação (uma quarta-feira de pico, 66 admissões) sobre toda a janela, incluindo os fins de semana. A deriva acrescenta apenas um declive quase nulo (≈ 0,012/dia, coerente com a ausência de tendência) e fica praticamente igual ao naïve: no gráfico, as duas linhas sobrepõem-se. A **média** (34,65) ignora a sazonalidade, fica a meio do caminho e subestima os dias úteis (ME +10,45).

📊 Valores: [tabela 21](docs/informacoes_tecnicas.md#tabela-21)

<p align="center"><img src="figures/07_metodos_simples.png" alt="Métodos simples" width="100%"></p>

**Intervalos de previsão do naïve sazonal** (Formulário, §4; Pasta 9, slides 4 a 7). O intervalo a 95% é $\hat y_{T+h} \pm 1{,}96\,\hat\sigma_h$, com $\hat\sigma_h = \hat\sigma\sqrt{k+1}$ e $k=\lfloor (h-1)/7 \rfloor$, em que $\hat\sigma$ é o desvio padrão dos resíduos do naïve sazonal no treino ($e_t = y_t - y_{t-7}$; nenhum parâmetro estimado). Com $\hat\sigma \approx 8{,}62$, a amplitude do intervalo é ≈ 33,8 para $h \le 7$ e ≈ 47,8 para $h \ge 8$. Os dez valores observados ficam todos dentro do intervalo, mas à custa de uma amplitude muito grande. O limite inferior de sábado, 31/12, é negativo (−3,9), o que não faz sentido para contagens: é um argumento a favor de trabalhar com o logaritmo (Q11).

Os resíduos do naïve sazonal não são ruído branco (Ljung-Box com $L=14$: $Q = 673$, valor-p ≈ 10⁻¹³⁴; Jarque-Bera: $JB = 352{,}5$, valor-p ≈ 10⁻⁷⁷), pelo que os intervalos são aproximados.

<p align="center"><img src="figures/07_naive_intervalo.png" alt="Naïve sazonal com intervalo de previsão" width="100%"></p>

📊 Valores: [tabela 22](docs/informacoes_tecnicas.md#tabela-22)

**Percurso do naïve (ilustração).** A tabela seguinte aplica a equação do naïve, $\hat y_t = y_{t-1}$, passo a passo com os valores reais do teste: em cada dia, a previsão é o valor real do dia anterior, pelo que o "percurso" anda sempre um dia atrasado em relação ao observado. É só uma ilustração do mecanismo e não entra na avaliação: usa os valores do teste (é uma previsão a 1 passo, com a origem a avançar) e não é comparável com os métodos avaliados, que preveem os 10 dias a partir de 21/12 só com o treino. O naïve avaliado repete 66 durante os 10 dias.

📊 Valores: [tabela 23](docs/informacoes_tecnicas.md#tabela-23)

### 9. Utilize um (ou mais) método(s) de alisamento exponencial que considere adequado(s) para efetuar previsões para o conjunto de teste.

**Método adequado.** O alisamento exponencial atribui maior peso às observações recentes e pesos progressivamente menores às mais antigas. Como a característica dominante da série é a sazonalidade semanal ($m = 7$) e não foi identificada uma tendência persistente (2ª Parte), o método indicado é o Holt-Winters, que acrescenta uma componente sazonal ao alisamento do nível. Na forma aditiva, com nível $\ell_t$, tendência $b_t$ e índices sazonais $s_t$:

📐 Fórmula [F10](docs/formulas.md#f10-holt-winters-aditivo): Holt-Winters aditivo.

📐 Fórmula [F11](docs/formulas.md#f11-previsão-de-holt-winters): Previsão de Holt-Winters.

Conceitos e componentes do modelo:

- AES (alisamento exponencial simples): método adequado para séries sem tendência nem sazonalidade; atualiza apenas o nível e produz previsões constantes para os períodos futuros.
- Nível ($\ell_t$): valor de base suavizado da série no instante $t$, depois de considerada a componente sazonal.
- Notação ETS (*Error–Trend–Season*): as três letras indicam, por esta ordem, o tipo de erro, de tendência e de sazonalidade. A significa aditivo, N significa ausente e M significa multiplicativo. Assim, $(A, A, A)$ tem erro, tendência e sazonalidade aditivos; $(A, N, A)$ tem erro aditivo, nenhuma tendência e sazonalidade aditiva.
- Parâmetros de alisamento ($\alpha, \beta^*, \gamma$): valores entre 0 e 1 que controlam a atualização do nível, da tendência e da sazonalidade; valores mais baixos dão menos peso à informação mais recente.
- Reversão do logaritmo: se $\ln Y$ tem distribuição normal com média $\hat y_h$ e variância $\hat\sigma_h^2$, a média de $Y$ é $\exp(\hat y_h + \hat\sigma_h^2/2)$. A fórmula do MP5 (slide 46), $e^{\hat y_h}(1+\hat\sigma_h^2/2)$, é a sua aproximação de 1.ª ordem e dá praticamente o mesmo para variâncias pequenas. $\hat\sigma_h^2$ é a variância do erro de previsão a $h$ passos, que cresce com o horizonte; para o ETS(A,A,A) calcula-se com a expressão da tabela 8.8 do fpp3 (ver o código).

Variantes testadas:

| Modelo | ETS | O que assume |
|---|---|---|
| Holt-Winters aditivo | $(A, A, A)$ | nível + tendência + sazonalidade de amplitude fixa |
| Holt-Winters sem tendência | $(A, N, A)$ | nível + sazonalidade aditiva, sem tendência |
| Holt-Winters multiplicativo | $(A, A, M)$ | amplitude sazonal proporcional ao nível |
| HW aditivo sobre log | — | sazonalidade aditiva em $\ln(y)$, equivalente a uma sazonalidade multiplicativa na escala original |
| AES (referência) | $(A, N, N)$ | apenas nível, sem tendência nem sazonalidade |

**Parâmetros estimados.** Os parâmetros são estimados automaticamente, por minimização do erro quadrático no treino (tabela abaixo), e não fixados à mão:

- $\beta^*\approx 0$ confirma, de forma independente, o diagnóstico de ausência de tendência: deixado livre, o modelo não extrapola inclinação, e por isso as previsões de (A,A,A) e (A,N,A) coincidem.
- $\alpha\approx 0{,}12$ (baixo): o nível atualiza-se devagar, pesando muitas semanas de histórico, o que é coerente com um nível de fundo estável.
- $\gamma\approx 0{,}08$ (baixo): o padrão da semana é estável ao longo dos anos.
- No AES, $\alpha\approx 0{,}06$: sem componente sazonal, o modelo faz a média de muitas semanas e devolve uma previsão plana (≈ 42,1 admissões), que não distingue dias úteis de fins de semana.

Para o período de teste (22 a 31 de dezembro de 2016), o efeito mais importante não é a tendência, mas a sazonalidade semanal e os dias de Natal e fim de ano, que têm um comportamento distinto do resto do ano. Por isso, o modelo mais adequado deve captar bem o padrão semanal, sem "forçar" a tendência.

A comparação quantitativa das variantes no teste é apresentada no ponto 10, juntamente com os métodos simples do ponto 8.

📊 Valores: [tabela 24](docs/informacoes_tecnicas.md#tabela-24)

<p align="center"><img src="figures/08_alisamento_exponencial.png" alt="Alisamento exponencial" width="100%"></p>

### 10. Dos métodos considerados em 8. e 9., selecione aquele para o qual obteve melhores resultados de previsão.

**Método selecionado: Holt-Winters aditivo ($m=7$).** Na comparação conjunta dos nove métodos (tabela abaixo, ordenada por RMSE), é o melhor em RMSE (7,293), MAE (5,519) e MAPE (13,12%) e é praticamente não enviesado (ME 0,80: uma subprevisão média inferior a 1 admissão por dia). No ME, o Holt-Winters multiplicativo (0,240), o Holt-Winters sobre o logaritmo (0,465) e o naïve sazonal (−0,600) ficam ligeiramente mais perto de zero.

**(A,A,A) ou (A,N,A).** A variante sem tendência tem erros quase idênticos (RMSE 7,295 contra 7,293): como $\beta^*\approx 0$, retirar a tendência não altera as previsões. A escolha segue o critério do enunciado (melhor resultado no teste), mas a (A,N,A), mais parcimoniosa (menos um parâmetro) e coerente com a ausência de tendência (ponto 4), seria igualmente defensável.

**Ganho sobre o *benchmark* natural.** O termo de comparação certo é o naïve sazonal, o único método simples que reproduz a semana. Com a melhoria relativa $\mathrm{Imp}=\frac{\gamma_{\text{ref}}-\gamma}{\gamma_{\text{ref}}}$ (MP5, slide 37; referência = naïve sazonal), o ganho é de 18,4% no RMSE $\big(\tfrac{8{,}933-7{,}293}{8{,}933}\big)$, 23,3% no MAE e 24,0% no MAPE. A vantagem está em não copiar cegamente a última semana: o Holt-Winters aprende o perfil médio da semana a partir de todo o treino e atualiza-o, suavizando o ruído.

**Aditivo melhor do que multiplicativo nesta janela** (RMSE 7,293 contra 9,085), apesar de os dados favorecerem uma estrutura multiplicativa (ponto 6). A razão é específica do período de teste: o multiplicativo e o modelo sobre o logaritmo encolhem a quebra de fim de semana proporcionalmente ao nível e preveem fins de semana de ≈ 24, enquanto o aditivo subtrai uma quebra fixa e prevê ≈ 28. Como os fins de semana do teste caem na quadra festiva e foram atipicamente altos (sábado 24/12: 29; domingo 25/12: 32; sábado 31/12: 39), a previsão menos agressiva do aditivo fica mais perto. Não há contradição com o ponto 6: a preferência multiplicativa diz respeito ao comportamento de 8 anos, e aqui avalia-se uma janela de 10 dias, curta e atípica.

**Previsão vs observado** (tabela dia a dia abaixo). Em oito dos dez dias o erro fica abaixo de 7 admissões em valor absoluto, e a previsão reproduz o padrão da semana (entre 48 e 55 admissões nos dias úteis e cerca de 28 ao fim de semana). Os dois maiores desvios caem em dias atípicos da quadra festiva, como antecipado no ponto 7:

- **segunda-feira 26/12** (prevê 55,4, observam-se 38): nesse dia houve tolerância de ponto na função pública ([Jornal Económico, 26/12/2016](https://jornaleconomico.sapo.pt/?p=185986)), e as admissões ficaram baixas como num feriado, mas o modelo, que só conhece o padrão semanal, espera uma segunda-feira normal;
- **sábado 31/12** (prevê 28,3, observam-se 39): véspera de Ano Novo, um fim de semana invulgarmente movimentado.

📊 Valores: [tabela 25](docs/informacoes_tecnicas.md#tabela-25) · [tabela 26](docs/informacoes_tecnicas.md#tabela-26)

<p align="center"><img src="figures/09_previsoes_teste.png" alt="Melhores previsões contra o observado" width="100%"></p>

### Validação pelos resíduos do método escolhido

Um modelo está devidamente validado quando os resíduos se comportam aproximadamente como **ruído branco**: média zero, variância constante e ausência de autocorrelação ao longo do tempo. A normalidade não faz parte da definição de ruído branco, mas é analisada à parte, porque os intervalos de previsão habituais a pressupõem.

A verificação usa dois testes:
- **Teste de Ljung-Box:** verifica se existe autocorrelação conjunta dos resíduos até ao desfasamento (*lag*) definido, $L = 2m = 14$ (MP5, slide 21). A hipótese nula é a ausência de autocorrelação; `model_df` = 3 desconta os três parâmetros de alisamento estimados.
- **Teste de Jarque-Bera:** verifica se a distribuição dos resíduos é compatível com uma distribuição normal, usando a assimetria (*skewness*) e a curtose (*kurtosis*).

📊 Valores: [tabela 27](docs/informacoes_tecnicas.md#tabela-27)

**Leitura.** Os resíduos não são ruído branco, mas isso não invalida a escolha entre os métodos pedidos:
- A sazonalidade semanal foi quase toda removida: a autocorrelação no *lag* 7 cai de 0,75 (série) para 0,08 (resíduos). O que resta são autocorrelações pequenas que, com $T\approx 2900$, ficam fora da banda $\pm 1{,}96/\sqrt{T}\approx\pm 0{,}036$; o Ljung-Box, muito potente com tantas observações, rejeita por um efeito prático reduzido.
- A correção dos outliers (início da 3ª Parte) reduziu a não normalidade para cerca de metade: o Jarque-Bera passa de 535, com o modelo estimado sem a correção, para 285. O que sobra vem das caudas pesadas, sobretudo dos feriados que não chegaram a ser marcados como outliers.

**Conclusão.** Entre os métodos pedidos (pontos 8 e 9), o Holt-Winters aditivo é a escolha fundamentada, embora seja praticamente equivalente à variante (A,N,A). A estrutura que ainda sobra nos resíduos (feriados, mudanças de nível) é tratada na 4ª Parte, com os modelos SARIMA. O teste tem apenas dez dias e cai num período atípico; para generalizar, a Q12 usa validação cruzada de origem móvel.

<p align="center"><img src="figures/09_residuos_holt_winters.png" alt="Resíduos do Holt-Winters aditivo" width="100%"></p>

## TP3 · 4ª Parte - Previsão do número de admissões utilizando modelos ARIMA ou SARIMA

Mantém-se a divisão da 3ª parte: os modelos são estimados com o treino até 21/12/2016 (2912 dias, com os 24 *outliers* do ponto 7 corrigidos) e avaliados no teste de 22/12/2016 a 31/12/2016 (10 dias, valores observados).

### 11. Utilize um modelo ARIMA ou SARIMA para obter previsões para o conjunto de teste. Explique detalhadamente a escolha do modelo utilizado.

**Modelo escolhido: SARIMA(1,0,2)(1,1,1)₇ aplicado ao logaritmo das admissões**, isto é, sem diferenciação regular ($d=0$) e com uma diferenciação sazonal semanal ($D=1$, $m=7$).

A escolha segue o procedimento de Box-Jenkins e usa apenas o conjunto de treino. O conjunto de teste só entra no fim, para avaliar as previsões, e não influenciou nenhuma decisão. Os passos foram: (1) estacionariedade e variância; (2) escolha de $d$ e $D$; (3) leitura da ACF e da PACF; (4) transformação logarítmica; (5) comparação de candidatos; (6) diagnóstico dos resíduos. No fim, testa-se uma extensão com uma variável binária de feriado.

<p align="center"><img src="figures/10_acf_pacf_treino.png" alt="Série de treino, ACF e PACF" width="100%"></p>

📊 Valores: [tabela 28](docs/informacoes_tecnicas.md#tabela-28) · [tabela 29](docs/informacoes_tecnicas.md#tabela-29)

**Cronograma, ACF e PACF do treino.** A série oscila em torno de cerca de 35 admissões por dia, sem tendência, mas com uma quebra de nível em 2013 e 2014: as médias anuais foram 27,7 e 30,0, contra cerca de 37 até 2012 e 35,5 em 2015 e 2016. A ACF decai devagar e mantém picos nos múltiplos de 7, o que indica sazonalidade semanal e afasta a estacionariedade.

**Variância.** O desvio padrão acompanha o nível. Nos dias úteis a média ronda 38 a 43 e o desvio padrão 10 a 11; ao fim de semana a média ronda 20 a 21 e o desvio padrão é 5,7. O quociente desvio padrão/média é quase constante (0,24 a 0,29): o desvio padrão é proporcional ao nível e, por isso, a variância é proporcional ao quadrado do nível, o que justifica testar o logaritmo (ponto 4 abaixo).

📊 Valores: [tabela 30](docs/informacoes_tecnicas.md#tabela-30)

**Raiz unitária e escolha de $d$ e $D$.** Na série original os testes contradizem-se. O ADF sequencial rejeita a raiz unitária logo no primeiro passo (ADF-3: valor-p = 0,036) e confirma no segundo (ADF-2: 0,005), enquanto o KPSS rejeita a estacionariedade (estatística 2,06, acima do valor crítico de 1%, 0,739). A ressalva do slide 30 da Pasta 10 aplica-se aqui: a sazonalidade semanal forte e a quebra de nível de 2013-2014 podem distorcer os dois testes. Os valores-p do KPSS aparecem limitados a 0,01 e 0,10 porque a tabela de referência do `statsmodels` não vai além desses valores.

Opta-se por $d=0$ e $D=1$:

- **Diferenciação sazonal ($D=1$).** Depois de ∇₇ o ADF rejeita a raiz unitária nas três especificações (valor-p < 0,001) e o KPSS deixa de rejeitar (0,036 com constante e 0,015 com tendência, abaixo dos valores críticos a 10%). Os dois testes passam a concordar, e o desvio padrão desce de 12,91 para 8,62.
- **Sem diferenciação regular ($d=0$).** Acrescentar ∇ à série já diferenciada sazonalmente faz o desvio padrão subir de 8,62 para 11,06, sinal de sobrediferenciação. A diferenciação regular isolada também aumenta o desvio padrão da série original (de 12,91 para 13,75).

<p align="center"><img src="figures/10_acf_pacf_diferenciada.png" alt="ACF e PACF com diferenciação sazonal" width="100%"></p>

📊 Valores: [tabela 31](docs/informacoes_tecnicas.md#tabela-31) · [tabela 32](docs/informacoes_tecnicas.md#tabela-32)

**Identificação das ordens.** Na ACF de ∇₇Yt há um único pico sazonal, no *lag* 7 (-0,43); nos múltiplos seguintes os valores são desprezáveis (14: -0,02; 21: -0,02; 28: -0,00). A PACF nos múltiplos de 7 decai devagar (-0,42; -0,25; -0,20; -0,16; -0,11; ...) em vez de cortar. Este par (ACF corta, PACF decai) indica uma componente de média móvel sazonal, $Q=1$. Um termo autorregressivo sazonal ($P=1$) ficou como alternativa a testar, por causa da PACF.

Nos *lags* regulares há apenas um valor claro em $k=1$ (0,18 na ACF e na PACF) e correlações pequenas depois. Com 2905 observações a banda de Bartlett é de apenas ±0,036, pelo que valores pequenos, mas fora da banda, são esperados e têm pouco significado prático. Considerou-se por isso $p, q \in \{0, 1, 2\}$ e $P, Q \in \{0, 1\}$, uma grelha de 36 candidatos, todos com $(d, D) = (0, 1)$.

📊 Valores: [tabela 33](docs/informacoes_tecnicas.md#tabela-33)

**Transformação logarítmica.** Na escala original o desvio padrão de ∇₇Yt é 9,57 nos dias úteis e 5,59 ao fim de semana. No logaritmo passa a 0,262 e 0,267: a dispersão fica igual nos dois grupos. O logaritmo corrige, portanto, o problema de variância descrito acima e foi avaliado a par da escala original. Na Q9 o Holt-Winters sobre ln(Yt) piorou no teste (RMSE 9,013 contra 7,293), mas aqui a decisão faz-se no treino, com critérios de informação e diagnóstico dos resíduos, e não pelo erro em dez dias.

📊 Valores: [tabela 34](docs/informacoes_tecnicas.md#tabela-34) · [tabela 35](docs/informacoes_tecnicas.md#tabela-35)

**Comparação dos candidatos.** Foram estimados os 36 modelos em cada escala, e a otimização convergiu em todos os 72. Como todos partilham $(d, D) = (0, 1)$, o AIC, o AICc e o BIC são comparáveis entre eles (slide 35 da Pasta 10).

- **AICc calculado à mão.** $\text{AICc} = \text{AIC} + \frac{2k(k+1)}{n-k-1}$, com $k$ parâmetros (incluindo $\sigma^2$) e $n = T - 7$ observações efetivas: a diferenciação sazonal consome as 7 primeiras, que não entram na verosimilhança.
- **Jacobiano.** Entre escalas, o AIC e o BIC dos modelos em ln(Yt) foram corrigidos com o jacobiano da transformação, $2\sum \ln Y_t$, somado sobre as mesmas $n$ observações. A verosimilhança de $\ln Y_t$ não está na mesma escala que a de $Y_t$: como $f_Y(y) = f_{\ln Y}(\ln y)/y$, o logaritmo da verosimilhança de $Y_t$ é o de $\ln Y_t$ menos $\sum \ln Y_t$, o que soma $2\sum \ln Y_t$ ao AIC. Sem esta correção a comparação não faria sentido.

- **Escala original.** Os três critérios escolhem o SARIMA(1,0,2)(1,1,1)₇ (AICc = 19347,11). Os vizinhos mais próximos são o (2,0,2)(1,1,1)₇, com um coeficiente não significativo, e o (2,0,1)(1,1,1)₇, com AICc de 19348,03 e 19349,18. Os modelos sem componente $P=1$ ficam, no mínimo, cerca de 30 pontos acima.
- **Escala logarítmica.** A mesma ordem ganha, com AICc corrigido de 19205,01, **142 pontos abaixo** do melhor modelo em escala original.
- **Resíduos.** Entre os 10 melhores da escala original, só os três primeiros passam o teste de Ljung-Box (valores-p de 0,247, 0,223 e 0,145), todos com $P=Q=1$ e $p+q \ge 3$. Os restantes, incluindo os outros dois com $P=Q=1$, o (1,0,1)(1,1,1)₇ e o (2,0,0)(1,1,1)₇, têm valor-p praticamente nulo. Na escala logarítmica passam os mesmos três.

Fica escolhido o SARIMA(1,0,2)(1,1,1)₇ em ln(Yt): tem o menor AIC, AICc e BIC das duas escalas (com o jacobiano incluído) e resíduos sem autocorrelação.

📊 Valores: [tabela 36](docs/informacoes_tecnicas.md#tabela-36)

**Modelo estimado.** Com a convenção do `statsmodels` (polinómios MA com sinal $+$), o modelo é

📐 Fórmula [F14](docs/formulas.md#f14-modelo-sarima102111₇): Modelo SARIMA(1,0,2)(1,1,1)₇.

Na convenção do Formulário da UC, com sinal $-$ nos polinómios MA, os coeficientes MA têm sinal oposto: $\theta_1=0{,}770$, $\theta_2=0{,}111$ e $\Theta_1=0{,}948$. As estimativas são $\hat\varphi_1=0{,}986$ e $\hat\Phi_1=0{,}124$, e todas têm $|z|>6$. A variância estimada dos erros é $\hat\sigma^2=0{,}0421$ ($\hat\sigma=0{,}205$ em ln).

**Estacionariedade e invertibilidade.** O menor módulo das raízes é 1,014 no polinómio AR e 1,008 no MA, ambos acima de 1: o modelo é estacionário e invertível.

**Cautela.** Duas estimativas estão perto do limite: $\hat\varphi_1=0{,}986$ e $\hat\Theta_1=0{,}948$. A primeira é compatível com a ambiguidade do ADF na série original (o nível muda devagar, sobretudo em 2013-2014). A segunda sugere que o padrão semanal é quase determinístico. Uma alternativa a explorar, com variáveis binárias de dia da semana e erros ARMA (Pasta 10, slides 39 a 52), não foi desenvolvida neste trabalho.

<p align="center"><img src="figures/11_residuos_sarima.png" alt="Diagnóstico dos resíduos do SARIMA" width="100%"></p>

📊 Valores: [tabela 37](docs/informacoes_tecnicas.md#tabela-37) · [tabela 38](docs/informacoes_tecnicas.md#tabela-38)

**Diagnóstico dos resíduos.** Os resíduos são as inovações em ln(Yt), sem as 7 primeiras, afetadas pela diferenciação sazonal.

📊 Valores: [tabela 39](docs/informacoes_tecnicas.md#tabela-39)

**Interpretação.** As propriedades essenciais do ruído branco verificam-se: média nula, variância estável e nenhuma autocorrelação (o valor da ACF no *lag* 14, 0,037, é praticamente igual ao limite da banda, ±0,036). Os resíduos não são normais: têm cauda pesada à esquerda, isto é, dias com muito menos admissões do que o previsto. Os 15 piores (tabela acima) são feriados em dias úteis (10 de junho, 15 de agosto, 5 de outubro, 25 de abril, 1 de maio, 1 de dezembro, Sexta-feira Santa, Corpo de Deus) e a véspera de Natal de 2015. Por isso os intervalos de previsão normais são aproximados e acrescentaram-se intervalos por *bootstrap* dos resíduos (Pasta 9, slide 8), que só são válidos porque os resíduos não têm autocorrelação nem variância instável.

Com 2905 observações o Jarque-Bera deteta desvios pequenos; aqui a assimetria (−0,70) e a curtose (4,97) são moderadas e vêm de poucos dias de calendário.

<p align="center"><img src="figures/12_previsoes_sarima.png" alt="Previsões do SARIMA" width="100%"></p>

📊 Valores: [tabela 40](docs/informacoes_tecnicas.md#tabela-40)

**Previsões e intervalos a 95%.** O modelo prevê $\ln Y_{T+h}$, com distribuição aproximadamente normal de média $\hat y_{T+h}$ e variância $\hat\sigma_h^2$ (que cresce com o horizonte). Ao reverter o logaritmo, $\exp(\hat y_{T+h})$ é a **mediana** de $Y_{T+h}$ e não a média: a média da lognormal é $\exp(\hat y_{T+h} + \hat\sigma_h^2/2)$. Usa-se a média, porque é ela que minimiza o erro quadrático e, por isso, o RMSE. Com $\hat\sigma_h$ entre 0,205 e 0,225, a correção sobe as previsões entre 2,1% e 2,6%. A fórmula do MP5 (slide 46), $e^{\hat y}(1 + \hat\sigma_h^2/2)$, é a aproximação de 1.ª ordem da mesma expressão e dá praticamente o mesmo resultado (diferença inferior a 0,1%). O intervalo normal é $\exp(\hat y_{T+h} \pm 1{,}96\,\hat\sigma_h)$. O intervalo por *bootstrap* soma ao valor previsto uma combinação dos erros futuros sorteados dos resíduos, com os pesos $\psi_j$ da representação MA(∞) do modelo (10 000 trajetórias).

Nove dos dez valores observados ficam dentro dos dois intervalos. A exceção é 31/12 (sábado): observaram-se 39 admissões, acima do limite superior de 34,9 (normal) e de 33,3 (*bootstrap*). O intervalo por *bootstrap* é um pouco mais estreito (amplitude média de 36,2 contra 37,1) e, nos dez dias, os dois limites ficam abaixo dos do intervalo normal, o que se espera com resíduos de assimetria negativa.

📊 Valores: [tabela 41](docs/informacoes_tecnicas.md#tabela-41) · [tabela 42](docs/informacoes_tecnicas.md#tabela-42)

**Desempenho no conjunto de teste.** O SARIMA em ln(Yt) tem RMSE de 8,48, pior do que o Holt-Winters aditivo da Q10 (7,29). O mesmo modelo estimado na escala original tem 6,90 e é o melhor dos três. A seleção não se baseou nesta tabela, e a diferença não aparece no erro de ajustamento a um passo no treino, onde os três modelos estão praticamente empatados (6,72, 6,75 e 6,81).

A tabela dos erros diários mostra que o dia de maior erro, 26/12 (segunda-feira com tolerância de ponto na função pública: 38 admissões observadas, 55,6 previstas), falha quase por igual nos dois métodos (−17,6 e −17,4). A diferença entre eles vem de 31/12 (erro de 15,9 contra 10,7) e do fim de semana de Natal (24 e 25/12, com erros de 6,1 e 7,8 contra 0,7 e 3,4). Estes dois dias de erro grande, 26/12 e 31/12, somam cerca de 80% do erro quadrático do SARIMA em ln. São dias de calendário que nenhum dos modelos conhece, num teste de apenas dez dias. Um único conjunto de teste com Natal e fim de ano não chega para decidir entre métodos; é o que a validação cruzada da Q12 faz.

**Extensão: variável binária de feriado.** O diagnóstico do passo 8 mostrou que a cauda esquerda dos resíduos vem de feriados em dias úteis. Em vez de corrigir esses dias, podem ser modelados: acrescenta-se ao SARIMA uma variável binária $F_t$, igual a 1 num feriado que calhe de segunda a sexta e 0 nos outros dias. O resultado é um modelo de regressão com erros SARIMA (Pasta 10, slides 39 a 52):

📐 Fórmula [F17](docs/formulas.md#f17-regressão-com-erros-sarima): Regressão com erros SARIMA.

- **Calendário.** Segue o ponto 7: feriados nacionais e o 13 de junho (Santo António, feriado em Lisboa); sem os quatro feriados suspensos em 2013–2015 (Corpo de Deus, 5 de Outubro, 1 de Novembro e 1 de Dezembro); com a tolerância de ponto do Carnaval em 2009–2011 e 2016.
- **Dados.** O efeito dos feriados tem de ser estimado com os valores reais desses dias, pelo que este modelo usa o treino **original**, sem a correção dos outliers.
- **Previsão.** O calendário é conhecido com antecedência, por isso pode entrar na previsão. Nos 10 dias do teste não há nenhum feriado em dia útil (25/12 é um domingo). A tolerância de ponto de 26/12/2016 não está no calendário do ponto 7, e acrescentá-la agora, depois de ver o erro desse dia, seria usar o teste na escolha do modelo.

📊 Valores: [tabela 43](docs/informacoes_tecnicas.md#tabela-43) · [tabela 44](docs/informacoes_tecnicas.md#tabela-44) · [tabela 45](docs/informacoes_tecnicas.md#tabela-45)

**Resultado da extensão.** Há 74 feriados em dias úteis entre 2009 e 2016, todos no treino, e os 18 outliers abaixo do esperado do ponto 7 estão todos no calendário. O coeficiente estimado é $\hat\beta = -0{,}693$ (erro padrão 0,017; $z = -40{,}6$): num feriado, as admissões ficam em $e^{\hat\beta} \approx 0{,}50$ das de um dia normal, isto é, em metade, praticamente o nível de um fim de semana. O diagnóstico dos resíduos melhora em todos os indicadores (primeira tabela acima):

- face ao mesmo modelo no treino original sem a variável, o desvio padrão desce de 0,221 para 0,190, a assimetria de −0,95 para −0,27 e o Jarque-Bera de 1676 para 180, e o AIC (com o jacobiano) desce 881 pontos;
- face ao modelo da Q11, que usa o treino corrigido, os resíduos também ficam mais perto da normalidade (Jarque-Bera de 705 para 180) e continuam sem autocorrelação (Ljung-Box: valor-p 0,819). O AIC destes dois não é comparável, porque os dados são diferentes.

No teste de 2016 o modelo com feriado não ganha: RMSE de 8,988, contra 8,479 do SARIMA da Q11 e 7,293 do Holt-Winters. Prevê valores mais altos nos dias úteis, sobretudo às quintas-feiras (54,1 e 52,9, contra 51,3 e 48,9), porque os dois feriados das últimas semanas do treino, 1/12 e 8/12/2016, ambos à quinta-feira e fora dos 24 outliers corrigidos, deixam de puxar as previsões para baixo. Isso ajuda nos dias normais, mas a 26/12, o dia de tolerância de ponto que não está no calendário, a previsão mais alta fica ainda mais longe do observado (57,9 contra 38), e a diferença entre os dois modelos vem quase toda desse dia.

**Conclusão.** O modelo da Q11 é o SARIMA(1,0,2)(1,1,1)₇ em ln(Yt): é o que os critérios de informação e o diagnóstico dos resíduos escolhem no treino. No teste de dez dias, a mesma ordem na escala original teve o menor erro (RMSE 6,90), mas é o resultado de uma só janela; a Q12 compara os métodos em muitas origens. A extensão com a variável de feriado trata a principal falha do diagnóstico (a cauda esquerda dos resíduos) de forma explícita e utilizável na previsão; como o teste não tem feriados, o seu valor só pode ser medido na validação cruzada da Q12.

### 12. Utilizando validação cruzada compare os métodos de previsão selecionado em 10. e em 11.

**Método.** Usou-se validação cruzada com origem de previsão deslizante e janela expansiva (Pasta 7), que respeita a ordem temporal. Em cada origem, os modelos são reestimados apenas com os dados até essa data e preveem os 10 dias seguintes, o mesmo horizonte do teste ($h=10$).

- **Treino inicial:** cerca de 3 anos (1095 dias, alargados até à primeira quarta-feira, o que dá 1099), para que a primeira estimativa disponha de três ciclos anuais completos.
- **Passo:** 7 dias. As origens são quartas-feiras, o dia da semana em que termina o treino (21/12/2016), pelo que cada horizonte $h$ corresponde ao mesmo dia da semana que no teste.
- **Origens:** 258, de 04/01/2012 a 07/12/2016. A última deixa 10 dias completos antes de 22/12/2016, pelo que o conjunto de teste não é usado.
- **Métodos:** Holt-Winters aditivo (selecionado na Q10) e SARIMA(1,0,2)(1,1,1)₇ em ln(Yt) (selecionado na Q11). Como referência juntaram-se o SARIMA com a mesma ordem em escala original, o SARIMA em ln com a variável binária de feriado (extensão da Q11) e o naïve sazonal.
- **Dados:** como no teste, os modelos são estimados com a série corrigida (`serie_ajuste`), exceto o SARIMA com feriado, que usa a série original (`serie_original`). Os erros são calculados sempre com os **valores observados**: os 24 dias corrigidos contam como aconteceram, também nas janelas de previsão.
- **Parâmetros:** reestimados em cada origem; regista-se quantos ajustes não convergem. A ordem do SARIMA foi fixada com todo o treino, o que introduz uma ligeira dependência dos dados mais recentes na escolha da ordem, mas não nos parâmetros nem nas previsões.
- **Limitação:** os valores corrigidos dos outliers foram calculados com a STL de todo o treino, pelo que, nas origens mais antigas, os 24 valores corrigidos usam alguma informação posterior à origem. O efeito é pequeno (24 dias em 2912) e não toca na avaliação, feita com os valores observados.

📊 Valores: [tabela 46](docs/informacoes_tecnicas.md#tabela-46) · [tabela 47](docs/informacoes_tecnicas.md#tabela-47) · [tabela 48](docs/informacoes_tecnicas.md#tabela-48)

**Resultados agregados.** Em todas as origens e horizontes, os dois métodos pedidos ficam praticamente empatados: RMSE de 7,109 no Holt-Winters aditivo e de 7,079 no SARIMA em ln(Yt), uma diferença de 0,4%. O mesmo acontece no MAE (5,23 e 5,19) e no MAPE (18,8% e 18,6%), e o SARIMA em escala original fica igual ao Holt-Winters (RMSE de 7,108). O SARIMA em ln com a variável de feriado destaca-se: RMSE de 6,220 (12,5% abaixo do Holt-Winters), MAE de 4,70 e MAPE de 16,2%. O naïve sazonal fica claramente atrás (RMSE de 8,562). Todos têm ME pequeno, entre −0,43 (SARIMA em ln, que sobrestima ligeiramente) e −0,08 (Holt-Winters). Dos 1032 ajustes com otimização (258 origens × 4 modelos), só um não convergiu, no SARIMA com feriado; sem essa origem, os resultados quase não mudam (RMSE de 7,113 no Holt-Winters, 7,080 no SARIMA em ln e 6,219 com feriado).

**Por horizonte.** O erro depende sobretudo do dia da semana que se prevê: $h=3$, $h=4$ e $h=10$ caem ao sábado e ao domingo e têm RMSE perto de 5 em todos os métodos; nos dias úteis, o RMSE do Holt-Winters e dos SARIMA sem feriado vai de 7,3 a 8,6. Entre os dois métodos pedidos, o SARIMA em ln é melhor nos fins de semana ($h=3$: 4,58 contra 4,99; $h=4$: 4,97 contra 5,48; $h=10$: 4,76 contra 5,15) e o Holt-Winters é ligeiramente melhor na maior parte dos dias úteis, e as duas coisas compensam-se. O modelo com feriado é o melhor em todos os horizontes, com os maiores ganhos nos dias úteis ($h=1$: 6,53 contra 7,26 no Holt-Winters; $h=6$: 6,39 contra 7,79), que é quando os feriados contam.

**Comparação emparelhada.** O SARIMA em ln tem menor RMSE do que o Holt-Winters em 53,1% das origens, com uma diferença média por origem de 0,019, e o teste de Wilcoxon (valor-p = 0,383) não rejeita a igualdade. Com a escala original o resultado é o mesmo (55,0% das origens; valor-p = 0,374). O SARIMA com feriado é melhor do que o Holt-Winters em 65,5% das origens, com uma diferença média de 0,78 (valor-p ≈ 7 × 10⁻¹²), e do que o SARIMA em ln sem a variável em 64,3% (valor-p ≈ 2 × 10⁻¹⁰).

**Variável de feriado.** 58 das 258 janelas de previsão incluem pelo menos um feriado em dia útil. Nessas, o RMSE médio por origem desce de cerca de 9 (8,98 no Holt-Winters e 9,08 no SARIMA em ln) para 6,11 com a variável de feriado. Nas outras 200 janelas os modelos ficam próximos (5,95, 5,90 e 5,78). O ganho vem, portanto, quase todo dos feriados. A pequena vantagem que se mantém sem feriados na janela é coerente com o que se viu no teste: sem a variável, os feriados recentes do treino que não foram corrigidos (56 dos 74) puxam as previsões dos dias úteis para baixo.

<p align="center"><img src="figures/13_validacao_cruzada.png" alt="RMSE por horizonte e por origem" width="100%"></p>

<p align="center"><img src="figures/13_rmse_ao_longo.png" alt="RMSE ao longo do tempo" width="100%"></p>

📊 Valores: [tabela 49](docs/informacoes_tecnicas.md#tabela-49)

**Janelas de Natal e fim de ano.** A tabela mostra o RMSE em cada ano para a mesma janela do teste (22 a 31 de dezembro). A variação entre anos é muito maior do que a variação entre métodos: de 5,5 (2011) a 16,1 (2012) no SARIMA em ln. Na média das seis janelas, o Holt-Winters tem 10,29, o SARIMA em ln 10,44 e o SARIMA em escala original 9,94; nenhuma destas diferenças é grande face à dispersão entre anos. Os 8,48 contra 7,29 do teste de 2016 são, assim, um resultado dentro do que varia de ano para ano. O modelo com feriado tem a menor média (9,35) e é o melhor de 2012 a 2015, anos em que o dia de Natal calhou num dia útil; em 2011 e 2016 o Natal foi a um domingo, não há feriados na janela, e o modelo não tem vantagem (6,03 e 8,99).

**Conclusão.** A validação cruzada não separa os dois métodos pedidos: o Holt-Winters aditivo da Q10 e o SARIMA(1,0,2)(1,1,1)₇ em ln(Yt) da Q11 têm o mesmo erro (RMSE de 7,11 e 7,08; diferença de 0,4%, não significativa), e o SARIMA em escala original também (7,11). A vantagem do Holt-Winters no teste de 2016 não se repete no conjunto das origens. Entre os dois, ficaríamos com o SARIMA em ln(Yt), porque fornece intervalos de previsão apoiados num diagnóstico dos resíduos validado; se a simplicidade pesar mais, o Holt-Winters, com três parâmetros de alisamento, é uma alternativa igualmente boa a prever.

O modelo que realmente melhora as previsões é o SARIMA em ln(Yt) com a variável binária de feriado: reduz o RMSE em 12,5% (6,22 contra 7,11), é melhor em cerca de dois terços das origens (valor-p ≈ 7 × 10⁻¹²) e trata os feriados de forma explícita, em vez de os corrigir à mão. Como o calendário dos feriados é conhecido com antecedência, é o modelo que recomendamos para prever as admissões. No teste de 2016, que não tem feriados em dias úteis, não mostra esta vantagem.

## TP3 · 5ª Parte - Previsão utilizando modelos de regressão dinâmica

O objetivo é obter um modelo que permita obter melhores previsões do que o modelo já obtido anteriormente na segunda e na terceira parte do trabalho. Deve continuar a considerar a divisão dos dados realizada na 3ª parte.

### 13. Utilizando um modelo de regressão dinâmica obtenha um modelo para prever ex-post o número de admissões. Utilize como possíveis variáveis explicativas as restantes variáveis da base de dados.

_Por resolver._

### 14. Apresente a equação do modelo selecionado em 13.

_Por resolver._

### 15. Como conclusão deste trabalho, apresente, fundamentadamente, o modelo que recomenda seja utilizado para prever o número de admissões para 10 dias. Pode ainda apresentar ideias ou sugestões para melhorar as previsões obtidas.

_Por resolver._

## TP1 · Resumo e diferenças face ao TP2

O TP1 cobre os pontos 1 a 10. O TP2 revê esses pontos e acrescenta os pontos 11 e 12.

| Tema | TP1 | TP2 |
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

### Resultados do TP1 no conjunto de teste

📊 Valores: [tabela 50](docs/informacoes_tecnicas.md#tabela-50)

O método selecionado no TP1 foi o **Holt-Winters aditivo** (m = 7), o mesmo do TP2.

Relatórios: [PDF](docs/tp1/tp1_relatorio.pdf) · [PDF, formato 2](docs/tp1/tp1_relatorio_formato2.pdf) · [HTML](docs/tp1/tp1_relatorio.html) · [notebook](notebooks/tp1.ipynb) · [enunciado](docs/tp1/tp1_enunciado.pdf)

<details>
<summary><b>Texto e tabelas completos do TP1</b></summary>

### 1ª Parte - Pré-processamento dos dados.

#### 1. Caso seja necessário efetue transformações/correções nos dados iniciais.

Há uma inconsistência nos dados das temperaturas: a temperatura média é consistentemente menor do que a temperatura mínima em todas as observações.
É possível que as labels de ambas as colunas estejam simplesmente trocadas.
De modo a prosseguir sem óbvias inconsistências no dataset, iremos trocar as labels dos colunas accordingly.
No entanto, é necessário confirmar com quem forneceu os dados a causa da inconsistência, pois esta assunção pode estar errada.

De resto, não parece haver necessidade de efetuar nenhumas transformações ou correções nos dados iniciais.

📊 Valores: [tabela 51](docs/informacoes_tecnicas.md#tabela-51) · [tabela 52](docs/informacoes_tecnicas.md#tabela-52) · [tabela 53](docs/informacoes_tecnicas.md#tabela-53)

##### Correção das concentrações de partículas (PM10 e PM2.5)

O PM2.5 corresponde à fração das partículas com diâmetro inferior a 2,5 µm, estando por isso contido no PM10. Fisicamente, PM2.5 ≤ PM10 em todas as observações. Esta condição é violada em 13 dias (0,44% dos dados), o que indica erros de medição ou de registo.

Como não é possível saber qual dos dois valores está errado, ambos foram considerados omissos nesses dias e preenchidos por **interpolação linear**. A opção de eliminar as linhas foi rejeitada, porque criaria dias em falta numa série diária e comprometeria a análise temporal.

A interpolação linear é adequada neste caso porque:

1. **Os omissos são escassos e isolados:** 13 em 2922 dias, com no máximo 2 dias consecutivos.
2. **Os valores vizinhos são informativos:** a autocorrelação no lag 1 é 0,67 (PM10) e 0,68 (PM2.5), ou seja, a concentração de um dia está fortemente associada à do dia anterior.
3. **A correção não altera a distribuição das variáveis:** a média e o desvio padrão variam menos de 0,05 µg/m³ após a interpolação.

Como limitação, a interpolação assume uma variação gradual entre dias consecutivos e pode suavizar eventuais picos reais nos dias corrigidos. Dado o número reduzido de casos, este efeito é desprezável. A série alvo (admissões hospitalares) não é afetada por esta correção.

📊 Valores: [tabela 54](docs/informacoes_tecnicas.md#tabela-54)

#### 2. Verifique se existem dados omissos e, em caso afirmativo, preencha os valores em falta.

Não existem dados omissos.

### 2ª Parte - Análise e caracterização da série alvo.

#### 3.1 Efetue uma análise descritiva dos dados, comentado todos os valores e gráficos apresentados.

O dataset apresenta o número de admissões numa unidade hospitalar em cada dia desde 1 de Janeiro de 2009 até 31 de Dezembro de 2016. Para além da data e do número de admissões hospitalares, são apresentados características sobre as condições climáticas e atmosféricas de cada dia, incluindo a qualidade do ar, temperatura, humidade, pressão atmosférica, e vento.

##### 1. NO2: Concentração diária de dióxido de nitrogénio no ar em µg/m³
Varia entre 5.7 e 119.8 µg/m³ com uma média ≈ 75.5 µg/m³ e mediana de 78.1 µg/m³.
A CV ≈ 0.41 e skew ≈ -0.28 indica uma distribuição com dispersão considerável e um pouco enviesada à esquerda.
Isto pode ser observado no histograma, onde aparece uma distribuição aproximadamente uniforme nos valores centrais com uma grande assimetria nos extremos: existem muito poucas observações de valores muito baixos (⪅ 20 µg/m³) enquanto os valores mais frequentes são muito altos e encontram-se depois do 3º quartil.

##### 2. PM10/PM2.5: Concentração diária de material particulado grosso/fino em µg/m³
A concentração diária de material particulado grosso varia entre ≈ 3.5 e 65.7 com uma média ≈ 25.5 e mediana ≈ 23.4.
A concentração diária de material particulado fino varia entre ≈ 1.7 e 35.3 com uma média ≈ 12.6 e mediana ≈ 11.5.
Ambos apresentam CVs altas ≈ 0.44 e 0.51 e skews ≈ 0.91 e 0.87, respectivamente, indicando distribuições com considerável dispersão e extremamente enviesadas à direita.
Isto confirma-se nos histogramas apresentados, que demonstram curvas normais enviesadas à direita.

##### 3. Temperatura mínima/máxima/média diária
As temperaturas mínimas (∈ [1.35, 24.36], x̄ ≈ 13.88, s ≈ 3.88), máximas (∈ [8.03, 35.85], x̄ ≈ 20, s ≈ 5.22) e médias (∈ [5.49, 28.85], x̄ ≈ 16.63, s ≈ 4.25) diárias apresentam todas CVs moderadas e parecidas entre si ≈ 0.28, 0.26 e 0.26, indicando distribuições com alguma dispersão considerável.
Isto consegue ser observado nos seus histogramas, onde parece haver duas curvas normais com um "vale" no centro.
A temperatura mínima apresenta um skew ≈ -0.23 indicando uma distribuição um pouco enviesada à esquerda, o que pode ser observado no seu histograma onde a curva normal direita é um pouco mais alta do que a direita.
A temperatura máxima diária apresenta um skew ≈ 0.36, indicando uma distribuição consideravelmente enviesada à direita, o que pode ser observado no seu histograma onde a curva normal esquerda é consideravelmente mais alta do que a direita.
A temperatura média diária apresenta um skew ≈ 0.11, indicando uma distribuição muito simétrica, o que pode ser observado no seu histograma onde as duas curvas normais parecem ter aproximadamente a mesma altura e amplitude.

##### 4. Humidade relativa diária em %
Varia entre ≈ 35.5% e 98.37% com uma média ≈ 75.63% e mediana ≈ 76.52%. Apresenta uma CV ≈ 0.13 e skew ≈ -0.6, indicando uma distribuição com muito pouca dispersão e consideravelmente enviesada à esquerda.
Isto consegue ser observado no histograma, que apresenta uma curva normal enviesada à esquerda.

##### 5. Pressão atmosférica diária em hPa
Varia entre ≈ 979.6 e 1037 hPa com uma média quase igual à mediana, com ambas ≈ 1014.4 hPa.
A CV é ≈ 0.01, indicando que não há praticamente dispersão nenhuma.
O skew é ≈ -0.33, indicando enviesamento á esquerda
Ao olhar para o histograma, vê-se que a cauda da esquerda é ligeiramente mais longa, explicando o enviesamento.

##### 6. Velocidade média do vento diária a 10m de altitude em m/s
Varia entre ≈ 0.09 e 11.04 m/s com uma média ≈ 4.03 m/s e mediana ≈ 3.95 m/s.
Tem uma CV ≈ 0.45, indicando considerável dispersão, e skew ≈ 0.26, indicando algum enviesamento à direita.
O histograma confirma tal, mostrando uma curva normal com a cauda direita mais forte.

##### 7. Direção média do vento diária a 10m de altitude, em graus (º)
Não faz sentido tentar interpretar os valores numéricos obtidos devido a os graus serem cíclicos.
Olhando então apenas para o histograma da direção em graus em forma de compasso, vê-se que é muito frequente o vento soprar para nor-noroeste.
Poderia-se possivelmente considerar esta distribuição como tendo uma curva normal centrada aproximadamente em nor-noroeste devido aos valores mais afastados desta direção serem cada vez menos frequentes.

##### 8. Nº de admissões diárias no hospital
Varia entre 9 e 76, e tem uma média ≈ 34.6 e mediana de 35.
A CV ≈ 0.38 indica alguma dispersão e o skew ≈ 0.14 indica um ligeiro enviesamento à direita.
Isto consegue-se observar no histograma onde, embora não se consiga observar uma curva normal muito bem formada, consegue-se ver um ligeiro enviesamento à direita devido à cauda direita ser um pouco mais forte.

📊 Valores: [tabela 55](docs/informacoes_tecnicas.md#tabela-55)

##### Admissões por dia da semana e por mês

**Dia da semana.** O número de admissões depende fortemente do dia da semana. Nos dias úteis, a mediana situa-se entre 39 e 43 admissões, com valores mais elevados à segunda e à terça-feira. Ao fim de semana, a mediana desce para cerca de 20 (19 ao sábado e 20 ao domingo), ou seja, aproximadamente metade. A dispersão também é maior nos dias úteis (amplitude interquartil de cerca de 15 admissões) do que ao fim de semana (cerca de 7), o que sugere que a variabilidade acompanha o nível da série. Os outliers concentram-se sobretudo no fim de semana (valores acima de 34, até 60). Como estes limites são calculados dentro de cada dia da semana, estes valores podem refletir fins de semana de inverno, com nível mais alto, e não necessariamente anomalias. Serão reavaliados na pergunta 7, a partir dos resíduos da decomposição.

**Mês.** Observa-se um padrão anual: as admissões são mais elevadas no inverno (medianas de 45 em janeiro e 46 em fevereiro) e mais baixas no verão, com o mínimo em agosto (mediana de 27). As caixas mensais são largas, porque cada mês mistura dias úteis e fins de semana, e não se identificam outliers.

**Conclusão.** A série apresenta duas sazonalidades: uma semanal, dominante, com o nível a cair para cerca de metade ao fim de semana, e uma anual, mais suave, com mais admissões no inverno. Esta estrutura explica a forma pouco definida do histograma e justifica a utilização de um período sazonal de 7 dias nas análises seguintes.

#### 3.2 Indique e caracterize a presença de outliers nos dados.

Os outliers foram identificados pela regra do boxplot: valores abaixo de Q1 − 1,5·IQ ou acima de Q3 + 1,5·IQ, e outliers extremos com 3·IQ.

**Série alvo.** As admissões hospitalares não apresentam outliers: todos os valores (entre 9 e 76) estão dentro dos limites [−10, 78]. No entanto, a série tem sazonalidade semanal e anual fortes, que podem mascarar valores anómalos. Um valor elevado num domingo, por exemplo, pode ser anómalo para um domingo sem sair dos limites globais. A presença de outliers será por isso reavaliada na pergunta 7, a partir dos resíduos da decomposição, onde a tendência e a sazonalidade já foram removidas.

**Variáveis explicativas.** Os outliers concentram-se em meses específicos, o que indica fenómenos meteorológicos reais e não erros de medição:

- **Pressão atmosférica:** 168 outliers, 13 deles extremos, concentrados entre dezembro e fevereiro. Corresponde a valores baixos associados a tempestades de inverno.
- **PM10 e PM2.5:** 77 e 58 outliers, sobretudo no outono e no inverno, períodos em que a menor dispersão atmosférica favorece episódios de poluição elevada.
- **Humidade relativa:** 51 outliers, valores baixos sobretudo em julho, setembro e março, compatíveis com dias secos.
- **Velocidade do vento:** 11 outliers no inverno, compatíveis com dias de vento forte.
- **Temperatura mínima:** 1 outlier em janeiro, um dia particularmente frio.

Por serem valores plausíveis e com explicação sazonal, estes outliers não foram corrigidos nem removidos.

📊 Valores: [tabela 56](docs/informacoes_tecnicas.md#tabela-56)

#### 4. Obtenha o cronograma e o correlograma da série e a partir destes gráficos, caracterize, justificando, a série no que diz respeito à tendência, sazonalidade e variância.

Foram obtidos o cronograma da série (completo e ampliado para janeiro a março de 2015) e o correlograma (lags até 49 e até 730 dias).

**Tendência: a série não tem tendência de longo prazo.**
- *Cronograma:* a série oscila em torno de um nível estável entre 2009 e 2012, desce entre meados de 2013 e o fim de 2014 e recupera a partir de 2015 para valores semelhantes aos iniciais. Não há crescimento ou decrescimento contínuo.
- *Correlograma:* as autocorrelações não decaem de forma contínua com o lag, como numa série com tendência. Oscilam com um período de 7 dias. O decaimento lento dos picos semanais (r₇ = 0,75 até r₄₉ = 0,61) deve-se à sazonalidade, não a uma tendência.

**Sazonalidade: a série tem sazonalidade semanal e anual.**
- *Cronograma:* no gráfico ampliado, cinco dias com 40 a 70 admissões alternam com dois dias perto de 20, correspondentes ao fim de semana. No gráfico completo, todos os anos têm picos no inverno e vales no verão.
- *Correlograma:* autocorrelações elevadas em todos os múltiplos de 7 (r₇ = 0,75, r₁₄ = 0,71, r₂₁ = 0,68) e próximas de zero nos lags intermédios, o que confirma o período de 7 dias. Nos lags longos, os picos semanais formam uma onda com mínimo perto do lag 182 (r = 0,39) e máximo perto do lag 364 (r = 0,56), o que confirma a sazonalidade mensal.

**Variância: a variância não é constante:** Consegue-se observar no Box-Plot semanal que os dias de fim-de-semana têm menor dispersão e, logo, menor variância do que nos dias úteis.

#### 5. A série é estacionária? Justifique.

**A série não é estacionária.**

Uma série é (fracamente) estacionária quando a média e a variância são constantes ao longo do tempo e a autocorrelação depende apenas do desfasamento. A série das admissões viola estas condições:

- **Média não constante:** o nível da série depende do dia da semana (cerca de 40 admissões nos dias úteis contra 20 ao fim de semana) e da época do ano (mais admissões no inverno), e sofre uma descida entre meados de 2013 e o fim de 2014. A presença de sazonalidade é, por si só, suficiente para concluir que a série não é estacionária.
- **Variância não constante:** a amplitude das oscilações diminui nos dias de fim-de-semana e aumenta nos dias úteis.
- **Correlograma:** numa série estacionária, as autocorrelações decaem rapidamente para zero. Aqui, as autocorrelações nos múltiplos de 7 mantêm-se elevadas e decaem muito lentamente (r₇ = 0,75, r₄₉ = 0,61), e nos lags longos surge uma oscilação anual.

#### 6. Apresente os resultados dos métodos de decomposição clássica e STL. Comente os resultados obtidos.

**Escolha do modelo.** Foi adotado o modelo aditivo (X_t = T_t + S_t + R_t), pois a série não aparenta ter tendência e a sazonalidade aparenta ser aditiva.

**Escolha da sazonalidade.** A série repete-se de semana para semana: nos dias úteis há cerca de 40 admissões, ao fim de semana cerca de 20, e o correlograma tem picos em todos os múltiplos de 7 (r₇ = 0,75, r₁₄ = 0,71, r₂₁ = 0,68 e r₂₈ = 0,67). Por isso, usámos um ciclo de 7 dias nos dois métodos. Existe também um ciclo anual, mais fraco, com mais admissões no inverno. Como estes métodos trabalham com um só ciclo, esse efeito fica incluído na tendência, que por isso sobe no inverno e desce no verão.

**Decomposição clássica.** O método separa a série em três partes: a tendência (o nível de fundo, calculado com uma média móvel de 7 dias), a sazonalidade (o padrão da semana) e o resíduo (o que sobra).

- Analisando o gráfico, a tendência varia entre 17,7 e 55,4 admissões, com o máximo em fevereiro de 2012 e o mínimo em agosto de 2014. Sobe no inverno e desce no verão, e fica claramente mais baixa entre 2013 e 2014. Não existe nos 3 primeiros nem nos 3 últimos dias da série.
- A sazonalidade dá um valor para cada dia da semana, igual em toda a série. De segunda a sexta há mais admissões do que o nível de fundo (entre +3,7 e +7,8, com o máximo à terça) e ao sábado e ao domingo há muito menos (-14,5 e -13,3).
- O resíduo tem média 0 e desvio padrão de 6,46, e 90% dos dias ficam entre -10,1 e 10,5. Os dias mais fora do normal são 9/2/2016 (-30,5), 1/5/2012 (-27,1) e 9/11/2014 (+27,3).

**Decomposição STL.** O método faz a mesma separação, mas permite que o padrão da semana vá mudando ao longo dos anos. Usámos uma janela sazonal "periodic" e uma janela de 15 dias para a tendência. Como a janela sazonal é muito larga, o padrão da semana varia apenas ligeiramente de ano para ano.

- A tendência é muito parecida com a da clássica (entre 18,2 e 54,3), mas existe em todos os dias. A média anual mostra o mesmo percurso: entre 36,5 e 37,2 de 2009 a 2012, uma descida para 27,7 em 2013 e 30,1 em 2014, e uma recuperação para 35,4 e 35,9 em 2015 e 2016.
- O padrão da semana é praticamente o mesmo, com pequenas mudanças ao longo dos anos: a terça passa de +8,5 (2009) para +7,0 (2016), a quinta de +5,9 para +2,9, a segunda de +6,2 para +7,8 e a quarta de +3,7 para +6,1. A sexta, o sábado e o domingo quase não mudam.
- O resíduo tem média 0 e desvio padrão de 6,49, e 90% dos dias ficam entre -10,0 e 10,3. Os dias mais fora do normal são os mesmos: 9/2/2016 (-30,5), 1/5/2012 (-27,1) e 9/11/2014 (+27,7).

**Comparação.** Os dois métodos contam a mesma história: o nível da série sobe no inverno e desce no verão, cai em 2013 e 2014 e recupera depois, há bastante mais admissões nos dias úteis do que ao fim de semana, e o que sobra, o resíduo, fica à volta de zero. As diferenças são pequenas. A clássica usa um único padrão semanal para todos os anos e não calcula a tendência nas pontas da série, enquanto a STL calcula-a em todos os dias e deixa o padrão da semana mudar um pouco. Como os dois métodos apontam para os mesmos dias fora do normal, esses dias estão mesmo nos dados e não são um efeito do método. Serão analisados no ponto 7.

📊 Valores: [tabela 57](docs/informacoes_tecnicas.md#tabela-57) · [tabela 58](docs/informacoes_tecnicas.md#tabela-58)

#### 7. A partir dos resultados obtidos em 6., reavalie a existência de outliers na série.

**Método.** Para a deteção de outliers, aplicou-se a regra do boxplot à componente residual das decomposições do ponto 6, na qual a tendência e a sazonalidade já foram removidas. Considera-se outlier um dia cujo resíduo se situe abaixo de Q1 - 1,5·IQ ou acima de Q3 + 1,5·IQ, em que IQ = Q3 - Q1 é a amplitude interquartil. Os limites calculados com 3·IQ identificam os outliers extremos. A regra foi aplicada aos resíduos da decomposição clássica e da STL. Como verificação complementar, foi também aplicada aos resíduos de uma MSTL, extensão da STL que admite mais do que uma sazonalidade (aqui, a semanal e a anual).

**O que mudou face ao ponto 3.** Nas admissões originais não havia nenhum outlier, e nos resíduos há 60 na clássica e 61 na STL. A sazonalidade escondia-os. As 14 admissões de 9/2/2016 (terça-feira), por exemplo, não se destacam na análise original, mas ficam 30,5 admissões abaixo do valor que a tendência e a sazonalidade indicam para esse dia, o que corresponde ao resíduo de -30,5. Os limites e a contagem de outliers por método são os seguintes.

📊 Valores: [tabela 59](docs/informacoes_tecnicas.md#tabela-59)

Cada método tem apenas 1 outlier extremo (regra de 3·IQ). Nos outliers da STL, nenhum dos que ficam abaixo do esperado cai num sábado ou domingo: todos caem de segunda a sexta.

**Os dias em que os três métodos concordam.** A MSTL marca 65 dias, mas só 24 são marcados também pela clássica e pela STL, e esses são os outliers mais fiáveis. Dos 24, 18 estão abaixo do esperado e 6 acima.

- **Abaixo do esperado (18 dias).** São todos dias úteis com entre 12 e 28 admissões, valores típicos de um fim de semana. Embora a informação disponibilizada não identifique a cidade, as datas coincidem com feriados e dias de tolerância em Portugal: Ano Novo (1/1/2010), Carnaval (16/2/2010, 8/3/2011 e 9/2/2016), Sexta-Feira Santa (6/4/2012 e 3/4/2015), 25 de Abril (2011 e 2012), 1 de Maio (2012), Corpo de Deus (23/6/2011 e 7/6/2012), Santo António (13/6/2011), Assunção (15/8/2011), 5 de Outubro (2012), Todos os Santos (1/11 de 2010, 2011 e 2012) e Natal (25/12/2012). Ou seja, nestes dias o hospital recebe menos doentes, como num fim de semana.
- **Acima do esperado (6 dias).** São 12/5/2010 (58 admissões), 7/2/2012 (76), 29/1/2013 (67), 4/1/2014 (41, num sábado), 9/11/2014 (60, num domingo) e 4/4/2016 (66). Não têm explicação de calendário: três ocorrem em janeiro e fevereiro, época de mais admissões, e dois caem ao fim de semana com valores muito acima do habitual (cerca de 20). Podem corresponder a episódios de procura excecional.

**Conclusão.** A reavaliação mostra que a série tem outliers que o ponto 3 não detetou, porque a sazonalidade os escondia. A maior parte dos dias em que os três métodos concordam (18 em 24) são dias úteis com poucas admissões que coincidem com feriados, e os restantes são picos de procura sem causa de calendário evidente. Como correspondem a acontecimentos reais, não foram removidos nem corrigidos. Terão de ser tidos em conta na previsão: o conjunto de teste (22 a 31 de dezembro de 2016) inclui o Natal, e métodos que assumem um padrão semanal fixo podem errar mais nos feriados.

📊 Valores: [tabela 60](docs/informacoes_tecnicas.md#tabela-60) · [tabela 61](docs/informacoes_tecnicas.md#tabela-61) · [tabela 62](docs/informacoes_tecnicas.md#tabela-62) · [tabela 63](docs/informacoes_tecnicas.md#tabela-63) · [tabela 64](docs/informacoes_tecnicas.md#tabela-64)

### 3ª Parte - Previsão do número de admissões
Comece por dividir os dados: Considere para teste os últimos dez dias, entre 22/12/2016 e 31/12/2016, inclusive. As restantes observações constituem a serie de treino.

📊 Valores: [tabela 65](docs/informacoes_tecnicas.md#tabela-65) · [tabela 66](docs/informacoes_tecnicas.md#tabela-66)

A cada dia, a previsão (Ŷt) é literalmente o valor real do dia anterior (Yt-1) — daí o "percurso" andar sempre um dia atrasado face ao real, como se vê no gráfico do ponto 8 abaixo (substitui ali o naïve "achatado").:

#### 8. Utilize um (ou mais) método(s) simples de previsão que considere adequado(s) para efetuar previsões para o conjunto de teste.

Usaram-se quatro métodos simples de referência (*benchmarks*): média, naïve, naïve sazonal (m=7) e deriva. Como a série tem sazonalidade semanal forte e não tem tendência, o candidato natural é o **naïve sazonal**, o único que reproduz o perfil da semana; os outros servem de comparação.

No conjunto de teste, o **naïve sazonal** é claramente o melhor (RMSE 8,93; MAPE 17%): copia a última semana do treino e acerta o padrão dias úteis/fim de semana. O **naïve** e a **deriva** falham (MAPE ≈ 54%), porque projetam a última observação (uma quarta-feira de pico, 66 admissões) achatada sobre toda a janela, incluindo os fins de semana; a deriva acrescenta apenas um declive quase nulo (≈ 0,012/dia, coerente com a ausência de tendência), ficando praticamente igual ao naïve. A **média** (34,6) ignora a sazonalidade, fica a meio do caminho e subestima os dias úteis (ME +10,5).

#### 9. Utilize um (ou mais) método(s) de alisamento exponencial que considere adequado(s) para efetuar previsões para o conjunto de teste.

O alisamento exponencial atribui maior peso às observações recentes e pesos progressivamente menores às observações mais antigas. Como a característica dominante da série é a sazonalidade semanal ($m = 7$) e não foi identificada uma tendência persistente, o método indicado é o Holt-Winters, que acrescenta uma componente sazonal ao alisamento do nível.

Conceitos e componentes do modelo:

- AES (Alisamento Exponencial Simples): método adequado para séries sem tendência nem sazonalidade; atualiza apenas o nível e produz previsões constantes para os períodos futuros.
- Nível ($\ell_t$): valor de base suavizado da série no instante $t$, depois de considerada a componente sazonal.
- Notação ETS (Error–Trend–Season): as três letras indicam, por esta ordem, o tipo de erro, de tendência e de sazonalidade. A significa aditivo, N significa ausente/nulo e M significa multiplicativo. Assim, $(A, A, A)$ representa erro, tendência e sazonalidade aditivos; $(A, N, A)$ representa erro aditivo, ausência de tendência e sazonalidade aditiva.
- Parâmetros de alisamento ($\alpha, \beta, \gamma$): valores entre 0 e 1 que controlam a atualização do nível ($\alpha$), da tendência ($\beta$) e da sazonalidade ($\gamma$); valores mais baixos dão menos peso à informação mais recente.
- Correção de viés ($e^{\hat{\sigma}^2/2}$): ao transformar previsões da escala logarítmica de volta para a escala original, este fator corrige o enviesamento introduzido pela exponencial. $\hat{\sigma}^2$ é a variância estimada dos resíduos na escala logarítmica.
- O parâmetro $\beta$ mede a atualização da tendência; como nesta série não há tendência clara, o seu valor tende a ser muito pequeno no modelo aditivo.

Variantes testadas:

| Modelo | ETS | O que assume |
|---|---|---|
| Holt-Winters aditivo | $(A, A, A)$ | nível + tendência + sazonalidade de amplitude fixa |
| Holt-Winters sem tendência | $(A, N, A)$ | nível + sazonalidade aditiva, sem tendência |
| Holt-Winters multiplicativo | $(A, A, M)$ | amplitude sazonal proporcional ao nível |
| HW aditivo sobre log | — | sazonalidade aditiva em $\ln(y)$, equivalente a uma sazonalidade multiplicativa na escala original |
| AES (referência) | $(A, N, N)$ | apenas nível, sem tendência nem sazonalidade |

Os parâmetros são estimados automaticamente por minimização do erro quadrático no conjunto de treino. O código apresenta os valores estimados para cada variante, em vez de os fixar manualmente. No Holt-Winters aditivo, $\beta$ fica praticamente nulo, o que indica que a componente de tendência pouco contribui para a previsão. Por isso, as previsões de $(A, A, A)$ e $(A, N, A)$ são praticamente coincidentes.

Para o período de teste (22 a 31 de dezembro de 2016), o efeito mais importante não é a tendência, mas a sazonalidade semanal e os dias de Natal e fim de ano, que têm comportamento distinto do restante período. Por isso, o modelo mais adequado deve capturar bem este padrão semanal, sem “forçar” a tendência.

Resultados no teste. A comparação quantitativa das variantes é apresentada no ponto 10, juntamente com os métodos simples do ponto 8.

📊 Valores: [tabela 67](docs/informacoes_tecnicas.md#tabela-67)

#### 10. Dos métodos considerados em 8. e 9., selecione aquele para o qual obteve melhores resultados de previsão.

O método selecionado foi o Holt-Winters aditivo com sazonalidade semanal ($m=7$). Na comparação conjunta dos métodos dos pontos 8 e 9, o Holt-Winters aditivo e a variante sem tendência $(A, N, A)$ são praticamente equivalentes: os erros são quase idênticos, e a diferença entre os dois modelos é muito pequena. O aditivo teve, em geral, RMSE e MAPE ligeiramente menores, mas a vantagem prática é desprezável. Por isso, o Holt-Winters sem tendência pode ser visto como uma alternativa mais parsimoniosa, dado que não inclui a componente de tendência.

A melhor referência de comparação continua a ser o naïve sazonal, porque reproduz o padrão semanal mais claramente. Face ao seu RMSE de 8,93, o Holt-Winters aditivo reduz o RMSE em cerca de 19%, e também reduz o MAE e o MAPE de forma relevante. Este ganho deve-se ao fato de o modelo aprender a sazonalidade semanal a partir de todo o treino, em vez de repetir apenas a última semana.

O modelo escolhido apresenta um bom desempenho nos dias úteis e também nos fins de semana, embora o período de teste inclua datas especiais de Natal e fim de ano, onde o comportamento pode desviar-se do padrão semanal usual. Os maiores desvios ocorrem precisamente nesses dias, o que sugere que, para melhorar ainda mais a previsão, seria útil incluir variáveis calendário (por exemplo, feriados e datas especiais).

Validação dos resíduos do modelo escolhido

Um modelo está adequadamente validado quando os resíduos se comportam aproximadamente como ruído branco: isto significa que não há informação sistemática restante no erro, sendo desejável uma média próxima de zero, variância estável e ausência de autocorrelação relevante. O ruído branco não implica necessariamente normalidade, embora a distribuição dos resíduos possa ser analisada separadamente.

O teste de Ljung-Box verifica se existem autocorrelações significativas nos resíduos até um certo lag. Se o p-valor for baixo, rejeita-se a hipótese de ausência de autocorrelação; nesse caso, ainda existe estrutura temporal nos erros. O teste de Jarque-Bera verifica se os resíduos seguem uma distribuição normal, usando a assimetria e a curtose. Se o p-valor for baixo, rejeita-se a hipótese de normalidade.

Conclui-se que o Holt-Winters aditivo é o melhor compromisso entre precisão e simplicidade, mas os resíduos continuam a mostrar alguma dependência temporal e não são perfeitamente normais. Isso não invalida o modelo, mas sugere que mais informação complementar (por exemplo, indicadores de feriado ou modelos com efeitos de calendário) poderia melhorar ainda mais a previsão.

📊 Valores: [tabela 68](docs/informacoes_tecnicas.md#tabela-68)

#### Validação pelos resíduos do método escolhido

Um modelo está devidamente validado quando os resíduos se comportam aproximadamente como **ruído branco**: uma sequência com média zero, variância constante e ausência de autocorrelação ao longo do tempo. A normalidade não faz parte da definição básica de ruído branco, mas pode ser analisada como uma propriedade adicional.

A verificação usa dois testes diferentes:
- **Teste de Ljung-Box:** verifica se existe autocorrelação conjunta dos resíduos até ao desfasamento (*lag*) definido. A hipótese nula é a ausência de autocorrelação nesses desfasamentos.
- **Teste de Jarque-Bera:** verifica se a distribuição dos resíduos é compatível com uma distribuição normal, usando a assimetria (*skewness*) e a curtose (*kurtosis*).

📊 Valores: [tabela 69](docs/informacoes_tecnicas.md#tabela-69)

**Interpretação.** Um valor-p baixo no Ljung-Box leva à rejeição da hipótese de ausência de autocorrelação: ainda existe estrutura temporal nos resíduos. Um valor-p baixo no Jarque-Bera leva à rejeição da hipótese de normalidade: a distribuição dos resíduos não é bem descrita por uma normal. Estes resultados não significam a mesma coisa e devem ser interpretados separadamente.

A ACF no *lag* 7 é calculada e impressa no código seguinte, permitindo verificar numericamente a redução da autocorrelação semanal. A significância estatística deve ser distinguida da dimensão prática da autocorrelação: com uma série de treino longa, correlações pequenas também podem produzir valores-p muito baixos.

**Conclusão.** Entre os métodos comparados nos pontos 8 e 9, o Holt-Winters aditivo apresenta o menor erro, embora seja praticamente equivalente à variante mais simples (A,N,A). Os diagnósticos dos resíduos mostram, contudo, que o modelo não elimina toda a dependência temporal nem garante normalidade. Modelos com componentes adicionais, como ARIMA/SARIMA, poderiam ser estudados numa análise posterior. O conjunto de teste tem apenas dez dias e inclui o Natal e o fim de ano; por isso, a avaliação deve ser interpretada tendo em conta esse horizonte curto.

</details>

## Conclusão

O Holt-Winters aditivo e o SARIMA em ln têm praticamente o mesmo erro na validação cruzada (RMSE de 7,11 e 7,08), e a diferença não é significativa. O modelo que melhora de facto as previsões é o **SARIMA em ln com a variável de feriado**, com RMSE 12,5% mais baixo (6,22), e é o recomendado. No teste de 2016, que não tem feriados em dias úteis, essa vantagem não aparece.

## Referências

1. ISEL (2026). *Métodos de Previsão*: enunciado do trabalho e materiais das aulas, ano letivo 2026/2027.
2. Hyndman, R. J. e Athanasopoulos, G. (2021). *Forecasting: Principles and Practice* (3.ª ed.). OTexts. <https://otexts.com/fpp3/>

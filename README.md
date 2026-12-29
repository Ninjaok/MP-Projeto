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
- [1ª Parte - Pré-processamento dos dados](#tp3--1ª-parte---pré-processamento-dos-dados)
  - [1. Caso seja necessário efetue transformações/correções nos dados…](#1-caso-seja-necessário-efetue-transformaçõescorreções-nos-dados-iniciais)
  - [2. Verifique se existem dados omissos e, em caso afirmativo,…](#2-verifique-se-existem-dados-omissos-e-em-caso-afirmativo-preencha-os-valores-em-falta)
- [2ª Parte - Análise e caracterização da série alvo](#tp3--2ª-parte---análise-e-caracterização-da-série-alvo)
  - [3. Efetue uma análise descritiva dos dados, comentado todos…](#3-efetue-uma-análise-descritiva-dos-dados-comentado-todos-os-valores-e-gráficos-apresentados-indique-e-caracterize-a-presença-de-outliers-nos-dados)
  - [4. Obtenha o cronograma e o correlograma da série e a partir…](#4-obtenha-o-cronograma-e-o-correlograma-da-série-e-a-partir-destes-gráficos-caracterize-justificando-a-série-no-que-diz-respeito-à-tendência-sazonalidade-e-variância)
  - [5. A série é estacionária? Justifique.](#5-a-série-é-estacionária-justifique)
  - [6. Apresente os resultados dos métodos de decomposição clássica e…](#6-apresente-os-resultados-dos-métodos-de-decomposição-clássica-e-stl-comente-os-resultados-obtidos)
  - [7. A partir dos resultados obtidos em 6., reavalie a existência de…](#7-a-partir-dos-resultados-obtidos-em-6-reavalie-a-existência-de-outliers-na-série)
- [3ª Parte - Previsão do número de admissões](#tp3--3ª-parte---previsão-do-número-de-admissões)
  - [8. Utilize um (ou mais) método(s) simples de previsão que…](#8-utilize-um-ou-mais-métodos-simples-de-previsão-que-considere-adequados-para-efetuar-previsões-para-o-conjunto-de-teste)
  - [9. Utilize um (ou mais) método(s) de alisamento exponencial que…](#9-utilize-um-ou-mais-métodos-de-alisamento-exponencial-que-considere-adequados-para-efetuar-previsões-para-o-conjunto-de-teste)
  - [10. Dos métodos considerados em 8. e 9., selecione aquele para o…](#10-dos-métodos-considerados-em-8-e-9-selecione-aquele-para-o-qual-obteve-melhores-resultados-de-previsão)
- [4ª Parte - Previsão do número de admissões utilizando modelos ARIMA ou SARIMA](#tp3--4ª-parte---previsão-do-número-de-admissões-utilizando-modelos-arima-ou-sarima)
  - [11. Utilize um modelo ARIMA ou SARIMA para obter previsões para o…](#11-utilize-um-modelo-arima-ou-sarima-para-obter-previsões-para-o-conjunto-de-teste-explique-detalhadamente-a-escolha-do-modelo-utilizado)
  - [12. Utilizando validação cruzada compare os métodos de previsão…](#12-utilizando-validação-cruzada-compare-os-métodos-de-previsão-selecionado-em-10-e-em-11)
- [5ª Parte - Previsão utilizando modelos de regressão dinâmica](#tp3--5ª-parte---previsão-utilizando-modelos-de-regressão-dinâmica)
  - [13. Utilizando um modelo de regressão dinâmica obtenha um…](#13-utilizando-um-modelo-de-regressão-dinâmica-obtenha-um-modelo-para-prever-ex-post-o-número-de-admissões-utilize-como-possíveis-variáveis-explicativas-as-restantes-variáveis-da-base-de-dados)
  - [14. Apresente a equação do modelo selecionado em 13.](#14-apresente-a-equação-do-modelo-selecionado-em-13)
  - [15. Como conclusão deste trabalho, apresente,…](#15-como-conclusão-deste-trabalho-apresente-fundamentadamente-o-modelo-que-recomenda-seja-utilizado-para-prever-o-número-de-admissões-para-10-dias-pode-ainda-apresentar-ideias-ou-sugestões-para-melhorar-as-previsões-obtidas)
- [Conclusão](#conclusão)
- [Referências](#referências)
- [Licença](#licença)

## Elementos da Equipa

- [Luan Ribeiro](https://github.com/Ninjaok) - 54993
- [Artur Albuquerque](https://www.linkedin.com/in/artur-albuquerque/) - 55793
- [Samuel Pires](https://www.linkedin.com/in/samuelcfpires/) - 55799

## Palavras-Chave

Palavras-chave: séries temporais; previsão; sazonalidade; admissões hospitalares; decomposição STL; alisamento exponencial; Holt-Winters; SARIMA; regressão dinâmica; validação cruzada; Python; pandas; statsmodels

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
jupyter notebook tp3.ipynb
```

### Linux / macOS

```bash
git clone https://github.com/Ninjaok/MP-Projeto.git
cd MP-Projeto

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cd notebooks
jupyter notebook tp3.ipynb
```

O `tp3.ipynb` foi executado com Python 3.9.6, numpy 2.0.2, pandas 2.3.3, scipy 1.13.1, statsmodels 0.14.6 e matplotlib 3.9.4. O notebook completo demora cerca de 30 minutos em paralelo, sobretudo nas validações cruzadas dos pontos 12 e 15; sem suporte para `fork` (Windows) corre em sequência e demora muito mais.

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

Segue a estrutura do TP3 (pontos 1 a 15): os pontos 1 a 12 são os do TP2 e os pontos 13 a 15 formam a 5ª parte, com modelos de regressão dinâmica.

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
    <td width="50%" valign="top"><img src="figures/parte2/ponto3/boxplot_no2.png" alt="Boxplot: NO2" width="100%"></td>
    <td width="50%" valign="top"><img src="figures/parte2/ponto3/boxplot_pm10.png" alt="Boxplot: PM10" width="100%"></td>
  </tr>
  <tr>
    <td width="50%" valign="top"><img src="figures/parte2/ponto3/boxplot_pm25.png" alt="Boxplot: PM2.5" width="100%"></td>
    <td width="50%" valign="top"><img src="figures/parte2/ponto3/boxplot_temperatura_minima.png" alt="Boxplot: temperatura mínima" width="100%"></td>
  </tr>
  <tr>
    <td width="50%" valign="top"><img src="figures/parte2/ponto3/boxplot_temperatura_media.png" alt="Boxplot: temperatura média" width="100%"></td>
    <td width="50%" valign="top"><img src="figures/parte2/ponto3/boxplot_temperatura_maxima.png" alt="Boxplot: temperatura máxima" width="100%"></td>
  </tr>
  <tr>
    <td width="50%" valign="top"><img src="figures/parte2/ponto3/boxplot_humidade.png" alt="Boxplot: humidade relativa" width="100%"></td>
    <td width="50%" valign="top"><img src="figures/parte2/ponto3/boxplot_pressao.png" alt="Boxplot: pressão à superfície" width="100%"></td>
  </tr>
  <tr>
    <td width="50%" valign="top"><img src="figures/parte2/ponto3/boxplot_vento.png" alt="Boxplot: velocidade do vento" width="100%"></td>
    <td width="50%" valign="top"><img src="figures/parte2/ponto3/boxplot_admissoes.png" alt="Boxplot: admissões diárias" width="100%"></td>
  </tr>
  <tr>
    <td colspan="2" align="center" valign="top"><img src="figures/parte2/ponto3/rosa_dos_ventos.png" alt="Rosa dos ventos da direção do vento" width="50%"></td>
  </tr>
</table>

📊 Valores: [tabela 6](docs/informacoes_tecnicas.md#tabela-6)

#### Admissões por dia da semana e por mês

**Dia da semana.** O número de admissões depende fortemente do dia da semana. Nos dias úteis, a mediana situa-se entre 39 e 43 admissões, com valores mais elevados à segunda e à terça-feira. Ao fim de semana, a mediana desce para cerca de 20 (19 ao sábado e 20 ao domingo), ou seja, aproximadamente metade. A dispersão também é maior nos dias úteis (amplitude interquartil de cerca de 15 admissões) do que ao fim de semana (cerca de 7), o que sugere que a variabilidade acompanha o nível da série. Os outliers concentram-se sobretudo no fim de semana (valores acima de 34, até 60). Como estes limites são calculados dentro de cada dia da semana, estes valores podem refletir fins de semana de inverno, com nível mais alto, e não necessariamente anomalias. Serão reavaliados na pergunta 7, a partir dos resíduos da decomposição.

**Mês.** Observa-se um padrão anual: as admissões são mais elevadas no inverno (medianas de 45 em janeiro e 46 em fevereiro) e mais baixas no verão, com o mínimo em agosto (mediana de 27). As caixas mensais são largas, porque cada mês mistura dias úteis e fins de semana, e não se identificam outliers.

**Conclusão.** A série apresenta duas sazonalidades: uma semanal, dominante, com o nível a cair para cerca de metade ao fim de semana, e uma anual, mais suave, com mais admissões no inverno. Esta estrutura explica a forma pouco definida do histograma e justifica a utilização de um período sazonal de 7 dias nas análises seguintes.

<table>
  <tr>
    <td><img src="figures/parte2/ponto3/dia_semana.png" alt="Admissões por dia da semana" width="100%"></td>
  </tr>
  <tr>
    <td><img src="figures/parte2/ponto3/mes.png" alt="Admissões por mês" width="100%"></td>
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

<p align="center"><img src="figures/parte2/ponto3/outliers_pressao.png" alt="Outliers: pressão à superfície" width="100%"></p>

<p align="center"><img src="figures/parte2/ponto3/outliers_pm10.png" alt="Outliers: PM10" width="100%"></p>

<p align="center"><img src="figures/parte2/ponto3/outliers_pm25.png" alt="Outliers: PM2.5" width="100%"></p>

<p align="center"><img src="figures/parte2/ponto3/outliers_humidade.png" alt="Outliers: humidade relativa" width="100%"></p>

<p align="center"><img src="figures/parte2/ponto3/outliers_vento.png" alt="Outliers: velocidade do vento" width="100%"></p>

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
    <td><img src="figures/parte2/ponto4/cronograma_completo.png" alt="Cronograma de 2009 a 2016" width="100%"></td>
  </tr>
  <tr>
    <td><img src="figures/parte2/ponto4/cronograma_2015.png" alt="Cronograma de janeiro a março de 2015" width="100%"></td>
  </tr>
</table>

<table>
  <tr>
    <td><img src="figures/parte2/ponto4/correlograma_49.png" alt="Correlograma até 49 dias" width="100%"></td>
  </tr>
  <tr>
    <td><img src="figures/parte2/ponto4/correlograma_730.png" alt="Correlograma até 730 dias" width="100%"></td>
  </tr>
</table>

<p align="center"><img src="figures/parte2/ponto4/sazonal.png" alt="Gráfico sazonal" width="100%"></p>

<p align="center"><img src="figures/parte2/ponto4/variancia_movel.png" alt="Média e desvio padrão móveis" width="100%"></p>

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

<p align="center"><img src="figures/parte2/ponto6/classica_admissoes.png" alt="Decomposição clássica: admissões" width="100%"></p>

<p align="center"><img src="figures/parte2/ponto6/classica_tendencia.png" alt="Decomposição clássica: tendência" width="100%"></p>

<p align="center"><img src="figures/parte2/ponto6/classica_sazonalidade.png" alt="Decomposição clássica: sazonalidade semanal" width="100%"></p>

<p align="center"><img src="figures/parte2/ponto6/classica_residuo.png" alt="Decomposição clássica: resíduo" width="100%"></p>

<p align="center"><img src="figures/parte2/ponto6/stl_admissoes.png" alt="Decomposição STL: admissões" width="100%"></p>

<p align="center"><img src="figures/parte2/ponto6/stl_tendencia.png" alt="Decomposição STL: tendência" width="100%"></p>

<p align="center"><img src="figures/parte2/ponto6/stl_sazonalidade.png" alt="Decomposição STL: sazonalidade semanal" width="100%"></p>

<p align="center"><img src="figures/parte2/ponto6/stl_residuo.png" alt="Decomposição STL: resíduo" width="100%"></p>

📊 Valores: [tabela 10](docs/informacoes_tecnicas.md#tabela-10) · [tabela 11](docs/informacoes_tecnicas.md#tabela-11) · [tabela 12](docs/informacoes_tecnicas.md#tabela-12)

<p align="center"><img src="figures/parte2/ponto6/mstl_admissoes.png" alt="Decomposição MSTL: admissões" width="100%"></p>

<p align="center"><img src="figures/parte2/ponto6/mstl_tendencia.png" alt="Decomposição MSTL: tendência" width="100%"></p>

<p align="center"><img src="figures/parte2/ponto6/mstl_sazonal_semanal.png" alt="Decomposição MSTL: sazonalidade semanal" width="100%"></p>

<p align="center"><img src="figures/parte2/ponto6/mstl_sazonal_anual.png" alt="Decomposição MSTL: sazonalidade anual" width="100%"></p>

<p align="center"><img src="figures/parte2/ponto6/mstl_residuo.png" alt="Decomposição MSTL: resíduo" width="100%"></p>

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

<p align="center"><img src="figures/parte2/ponto7/residuos_decomposicoes.png" alt="Resíduos das decomposições" width="100%"></p>

📊 Valores: [tabela 13](docs/informacoes_tecnicas.md#tabela-13)

<p align="center"><img src="figures/parte2/ponto7/outliers_stl.png" alt="Resíduo da STL com os outliers assinalados" width="100%"></p>

📊 Valores: [tabela 14](docs/informacoes_tecnicas.md#tabela-14) · [tabela 15](docs/informacoes_tecnicas.md#tabela-15) · [tabela 16](docs/informacoes_tecnicas.md#tabela-16) · [tabela 17](docs/informacoes_tecnicas.md#tabela-17) · [tabela 18](docs/informacoes_tecnicas.md#tabela-18) · [tabela 19](docs/informacoes_tecnicas.md#tabela-19)

## TP3 · 3ª Parte - Previsão do número de admissões
Comece por dividir os dados: Considere para teste os últimos dez dias, entre 22/12/2016 e 31/12/2016, inclusive. As restantes observações constituem a série de treino.

**Preparação: divisão treino/teste e correção dos outliers.** Os 24 outliers do ponto 7 são acontecimentos reais, mas distorcem a estimação dos modelos. Por isso, no treino, cada um é substituído pelo valor esperado da decomposição: a soma da tendência com a sazonalidade da STL periódica, isto é, o valor que a série teria se o resíduo desse dia fosse zero. Esta correção foi preferida a uma interpolação linear porque preserva o perfil semanal: substituir uma segunda-feira atípica (~17 admissões) pela média dos dias vizinhos esbateria a diferença normal entre dias úteis e fins de semana, enquanto o valor esperado repõe o nível típico de uma segunda-feira (~40 admissões).

Para que o teste não influencie nenhuma decisão, a deteção e a correção são refeitas só com o treino; a deteção dá os mesmos 24 dias do ponto 7. Ficam duas séries:

- `serie_ajuste`: a série com os 24 dias corrigidos, usada para **estimar** os modelos (`treino`);
- `serie_original`: os valores observados, usados sempre para **avaliar** as previsões (o `teste` e, na Q12, as janelas da validação cruzada).

Nenhum dos 24 dias cai no teste, pelo que o conjunto de teste é igual nas duas séries.

<p align="center"><img src="figures/parte3/ponto8/treino_corrigido.png" alt="Série de treino corrigida" width="100%"></p>

📊 Valores: [tabela 20](docs/informacoes_tecnicas.md#tabela-20)

### 8. Utilize um (ou mais) método(s) simples de previsão que considere adequado(s) para efetuar previsões para o conjunto de teste.

Usaram-se quatro métodos simples de referência (*benchmarks*): média, naïve, naïve sazonal (m=7) e deriva. Como a série tem sazonalidade semanal forte e não tem tendência, o candidato natural é o **naïve sazonal**, o único que reproduz o perfil da semana; os outros servem de comparação.

No conjunto de teste (tabela abaixo), o **naïve sazonal** é claramente o melhor (RMSE 8,933; MAPE 17,3%): copia a última semana do treino e acerta o padrão dias úteis/fim de semana. O **naïve** e a **deriva** falham (MAPE ≈ 54%), porque projetam a última observação (uma quarta-feira de pico, 66 admissões) sobre toda a janela, incluindo os fins de semana. A deriva acrescenta apenas um declive quase nulo (≈ 0,012/dia, coerente com a ausência de tendência) e fica praticamente igual ao naïve: no gráfico, as duas linhas sobrepõem-se. A **média** (34,65) ignora a sazonalidade, fica a meio do caminho e subestima os dias úteis (ME +10,45).

📊 Valores: [tabela 21](docs/informacoes_tecnicas.md#tabela-21)

<p align="center"><img src="figures/parte3/ponto8/metodos_simples.png" alt="Métodos simples" width="100%"></p>

**Intervalos de previsão do naïve sazonal** (Formulário, §4; Pasta 9, slides 4 a 7). O intervalo a 95% é $\hat y_{T+h} \pm 1{,}96\,\hat\sigma_h$, com $\hat\sigma_h = \hat\sigma\sqrt{k+1}$ e $k=\lfloor (h-1)/7 \rfloor$, em que $\hat\sigma$ é o desvio padrão dos resíduos do naïve sazonal no treino ($e_t = y_t - y_{t-7}$; nenhum parâmetro estimado). Com $\hat\sigma \approx 8{,}62$, a amplitude do intervalo é ≈ 33,8 para $h \le 7$ e ≈ 47,8 para $h \ge 8$. Os dez valores observados ficam todos dentro do intervalo, mas à custa de uma amplitude muito grande. O limite inferior de sábado, 31/12, é negativo (−3,9), o que não faz sentido para contagens: é um argumento a favor de trabalhar com o logaritmo (Q11).

Os resíduos do naïve sazonal não são ruído branco (Ljung-Box com $L=14$: $Q = 673$, valor-p ≈ 10⁻¹³⁴; Jarque-Bera: $JB = 352{,}5$, valor-p ≈ 10⁻⁷⁷), pelo que os intervalos são aproximados.

<p align="center"><img src="figures/parte3/ponto8/naive_intervalo.png" alt="Naïve sazonal com intervalo de previsão" width="100%"></p>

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

<p align="center"><img src="figures/parte3/ponto9/alisamento_exponencial.png" alt="Alisamento exponencial" width="100%"></p>

### 10. Dos métodos considerados em 8. e 9., selecione aquele para o qual obteve melhores resultados de previsão.

**Método selecionado: Holt-Winters aditivo ($m=7$).** Na comparação conjunta dos nove métodos (tabela abaixo, ordenada por RMSE), é o melhor em RMSE (7,293), MAE (5,519) e MAPE (13,12%) e é praticamente não enviesado (ME 0,80: uma subprevisão média inferior a 1 admissão por dia). No ME, o Holt-Winters multiplicativo (0,240), o Holt-Winters sobre o logaritmo (0,465) e o naïve sazonal (−0,600) ficam ligeiramente mais perto de zero.

**(A,A,A) ou (A,N,A).** A variante sem tendência tem erros quase idênticos (RMSE 7,295 contra 7,293): como $\beta^*\approx 0$, retirar a tendência não altera as previsões. A escolha segue o critério do enunciado (melhor resultado no teste), mas a (A,N,A), mais parcimoniosa (menos um parâmetro) e coerente com a ausência de tendência (ponto 4), seria igualmente defensável.

**Ganho sobre o *benchmark* natural.** O termo de comparação certo é o naïve sazonal, o único método simples que reproduz a semana. Com a melhoria relativa $\mathrm{Imp}=\frac{\gamma_{\text{ref}}-\gamma}{\gamma_{\text{ref}}}$ (MP5, slide 37; referência = naïve sazonal), o ganho é de 18,4% no RMSE $\big(\tfrac{8{,}933-7{,}293}{8{,}933}\big)$, 23,3% no MAE e 24,0% no MAPE. A vantagem está em não copiar cegamente a última semana: o Holt-Winters aprende o perfil médio da semana a partir de todo o treino e atualiza-o, suavizando o ruído.

**Aditivo melhor do que multiplicativo nesta janela** (RMSE 7,293 contra 9,085), apesar de os dados favorecerem uma estrutura multiplicativa (ponto 6). A razão é específica do período de teste: o multiplicativo e o modelo sobre o logaritmo encolhem a quebra de fim de semana proporcionalmente ao nível e preveem fins de semana de ≈ 24, enquanto o aditivo subtrai uma quebra fixa e prevê ≈ 28. Como os fins de semana do teste caem na quadra festiva e foram atipicamente altos (sábado 24/12: 29; domingo 25/12: 32; sábado 31/12: 39), a previsão menos agressiva do aditivo fica mais perto. Não há contradição com o ponto 6: a preferência multiplicativa diz respeito ao comportamento de 8 anos, e aqui avalia-se uma janela de 10 dias, curta e atípica.

**Previsão vs observado** (tabela dia a dia abaixo). Em oito dos dez dias o erro fica abaixo de 7 admissões em valor absoluto, e a previsão reproduz o padrão da semana (entre 48 e 55 admissões nos dias úteis e cerca de 28 ao fim de semana). Os dois maiores desvios caem em dias atípicos da quadra festiva, como antecipado no ponto 7:

- **segunda-feira 26/12** (prevê 55,4, observam-se 38): nesse dia houve tolerância de ponto na função pública ([Jornal Económico, 26/12/2016](https://jornaleconomico.sapo.pt/?p=185986)), e as admissões ficaram baixas como num feriado, mas o modelo, que só conhece o padrão semanal, espera uma segunda-feira normal;
- **sábado 31/12** (prevê 28,3, observam-se 39): véspera de Ano Novo, um fim de semana invulgarmente movimentado.

📊 Valores: [tabela 25](docs/informacoes_tecnicas.md#tabela-25) · [tabela 26](docs/informacoes_tecnicas.md#tabela-26)

<p align="center"><img src="figures/parte3/ponto10/previsoes_teste.png" alt="Melhores previsões contra o observado" width="100%"></p>

### Validação pelos resíduos do método escolhido

Um modelo está devidamente validado quando os resíduos se comportam aproximadamente como **ruído branco**: média zero, variância constante e ausência de autocorrelação ao longo do tempo. A normalidade não faz parte da definição de ruído branco, mas é analisada à parte, porque os intervalos de previsão habituais a pressupõem.

A verificação usa dois testes:
- **Teste de Ljung-Box:** verifica se existe autocorrelação conjunta dos resíduos até ao desfasamento (*lag*) definido, $L = 2m = 14$ (MP5, slide 21). A hipótese nula é a ausência de autocorrelação; `model_df` = 3 desconta os três parâmetros de alisamento estimados.
- **Teste de Jarque-Bera:** verifica se a distribuição dos resíduos é compatível com uma distribuição normal, usando a assimetria (*skewness*) e a curtose (*kurtosis*).

📊 Valores: [tabela 27](docs/informacoes_tecnicas.md#tabela-27)

**Leitura.** Os resíduos não são ruído branco, mas isso não invalida a escolha entre os métodos pedidos:
- A sazonalidade semanal foi quase toda removida: a autocorrelação no *lag* 7 cai de 0,75 (série) para 0,08 (resíduos). O que resta são autocorrelações pequenas que, com $T\approx 2900$, ficam fora da banda $\pm 1{,}96/\sqrt{T}\approx\pm 0{,}036$; o Ljung-Box, muito potente com tantas observações, rejeita por um efeito prático reduzido.
- A correção dos outliers (início da 3ª Parte) reduziu a não normalidade para cerca de metade: o Jarque-Bera passa de 535, com o modelo estimado sem a correção, para 285. O que sobra vem das caudas pesadas, sobretudo dos feriados que não chegaram a ser marcados como outliers. No histograma, a curva real (a densidade estimada a partir dos próprios resíduos) é mais alta ao centro do que a normal e tem a cauda esquerda mais comprida.

**Conclusão.** Entre os métodos pedidos (pontos 8 e 9), o Holt-Winters aditivo é a escolha fundamentada, embora seja praticamente equivalente à variante (A,N,A). A estrutura que ainda sobra nos resíduos (feriados, mudanças de nível) é tratada na 4ª Parte, com os modelos SARIMA. O teste tem apenas dez dias e cai num período atípico; para generalizar, a Q12 usa validação cruzada de origem móvel.

<p align="center"><img src="figures/parte3/ponto10/hw_residuos.png" alt="Resíduos do Holt-Winters aditivo" width="100%"></p>

<p align="center"><img src="figures/parte3/ponto10/hw_acf.png" alt="ACF dos resíduos" width="100%"></p>

<p align="center"><img src="figures/parte3/ponto10/hw_histograma.png" alt="Histograma dos resíduos" width="100%"></p>

## TP3 · 4ª Parte - Previsão do número de admissões utilizando modelos ARIMA ou SARIMA

Mantém-se a divisão da 3ª parte: os modelos são estimados com o treino até 21/12/2016 (2912 dias, com os 24 *outliers* do ponto 7 corrigidos) e avaliados no teste de 22/12/2016 a 31/12/2016 (10 dias, valores observados).

### 11. Utilize um modelo ARIMA ou SARIMA para obter previsões para o conjunto de teste. Explique detalhadamente a escolha do modelo utilizado.

**Modelo escolhido: SARIMA(1,0,2)(1,1,1)₇ aplicado ao logaritmo das admissões**, isto é, sem diferenciação regular ($d=0$) e com uma diferenciação sazonal semanal ($D=1$, $m=7$).

A escolha segue o procedimento de Box-Jenkins e usa apenas o conjunto de treino. O conjunto de teste só entra no fim, para avaliar as previsões, e não influenciou nenhuma decisão. Os passos foram: (1) estacionariedade e variância; (2) escolha de $d$ e $D$; (3) leitura da ACF e da PACF; (4) transformação logarítmica; (5) comparação de candidatos; (6) diagnóstico dos resíduos. No fim, testa-se uma extensão com uma variável binária de feriado.

<p align="center"><img src="figures/parte4/ponto11/treino_serie.png" alt="Série de treino" width="100%"></p>

<p align="center"><img src="figures/parte4/ponto11/treino_acf.png" alt="ACF da série de treino" width="100%"></p>

<p align="center"><img src="figures/parte4/ponto11/treino_pacf.png" alt="PACF da série de treino" width="100%"></p>

📊 Valores: [tabela 28](docs/informacoes_tecnicas.md#tabela-28) · [tabela 29](docs/informacoes_tecnicas.md#tabela-29)

**Cronograma, ACF e PACF do treino.** A série oscila em torno de cerca de 35 admissões por dia, sem tendência, mas com uma quebra de nível em 2013 e 2014: as médias anuais foram 27,7 e 30,0, contra cerca de 37 até 2012 e 35,5 em 2015 e 2016. A ACF decai devagar e mantém picos nos múltiplos de 7, o que indica sazonalidade semanal e afasta a estacionariedade.

**Variância.** O desvio padrão acompanha o nível. Nos dias úteis a média ronda 38 a 43 e o desvio padrão 10 a 11; ao fim de semana a média ronda 20 a 21 e o desvio padrão é 5,7. O quociente desvio padrão/média é quase constante (0,24 a 0,29): o desvio padrão é proporcional ao nível e, por isso, a variância é proporcional ao quadrado do nível, o que justifica testar o logaritmo (ponto 4 abaixo).

📊 Valores: [tabela 30](docs/informacoes_tecnicas.md#tabela-30)

**Raiz unitária e escolha de $d$ e $D$.** Na série original os testes contradizem-se. O ADF sequencial rejeita a raiz unitária logo no primeiro passo (ADF-3: valor-p = 0,036) e confirma no segundo (ADF-2: 0,005), enquanto o KPSS rejeita a estacionariedade (estatística 2,06, acima do valor crítico de 1%, 0,739). A ressalva do slide 30 da Pasta 10 aplica-se aqui: a sazonalidade semanal forte e a quebra de nível de 2013-2014 podem distorcer os dois testes. Os valores-p do KPSS aparecem limitados a 0,01 e 0,10 porque a tabela de referência do `statsmodels` não vai além desses valores.

Opta-se por $d=0$ e $D=1$:

- **Diferenciação sazonal ($D=1$).** Depois de ∇₇ o ADF rejeita a raiz unitária nas três especificações (valor-p < 0,001) e o KPSS deixa de rejeitar (0,036 com constante e 0,015 com tendência, abaixo dos valores críticos a 10%). Os dois testes passam a concordar, e o desvio padrão desce de 12,91 para 8,62.
- **Sem diferenciação regular ($d=0$).** Acrescentar ∇ à série já diferenciada sazonalmente faz o desvio padrão subir de 8,62 para 11,06, sinal de sobrediferenciação. A diferenciação regular isolada também aumenta o desvio padrão da série original (de 12,91 para 13,75).

<p align="center"><img src="figures/parte4/ponto11/diferenciada_acf.png" alt="ACF com diferenciação sazonal" width="100%"></p>

<p align="center"><img src="figures/parte4/ponto11/diferenciada_pacf.png" alt="PACF com diferenciação sazonal" width="100%"></p>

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

<p align="center"><img src="figures/parte4/ponto11/sarima_residuos.png" alt="Resíduos do SARIMA" width="100%"></p>

<p align="center"><img src="figures/parte4/ponto11/sarima_acf.png" alt="ACF dos resíduos" width="100%"></p>

<p align="center"><img src="figures/parte4/ponto11/sarima_pacf.png" alt="PACF dos resíduos" width="100%"></p>

<p align="center"><img src="figures/parte4/ponto11/sarima_qq.png" alt="Gráfico Q-Q dos resíduos" width="100%"></p>

📊 Valores: [tabela 37](docs/informacoes_tecnicas.md#tabela-37) · [tabela 38](docs/informacoes_tecnicas.md#tabela-38)

**Diagnóstico dos resíduos.** Os resíduos são as inovações em ln(Yt), sem as 7 primeiras, afetadas pela diferenciação sazonal.

📊 Valores: [tabela 39](docs/informacoes_tecnicas.md#tabela-39)

**Interpretação.** As propriedades essenciais do ruído branco verificam-se: média nula, variância estável e nenhuma autocorrelação (o valor da ACF no *lag* 14, 0,037, é praticamente igual ao limite da banda, ±0,036). Os resíduos não são normais: têm cauda pesada à esquerda, isto é, dias com muito menos admissões do que o previsto. Os 15 piores (tabela acima) são feriados em dias úteis (10 de junho, 15 de agosto, 5 de outubro, 25 de abril, 1 de maio, 1 de dezembro, Sexta-feira Santa, Corpo de Deus) e a véspera de Natal de 2015. Por isso os intervalos de previsão normais são aproximados e acrescentaram-se intervalos por *bootstrap* dos resíduos (Pasta 9, slide 8), que só são válidos porque os resíduos não têm autocorrelação nem variância instável.

Com 2905 observações o Jarque-Bera deteta desvios pequenos; aqui a assimetria (−0,70) e a curtose (4,97) são moderadas e vêm de poucos dias de calendário.

<p align="center"><img src="figures/parte4/ponto11/previsoes_sarima.png" alt="Previsões do SARIMA" width="100%"></p>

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

**Resultados agregados.** Em todas as origens e horizontes, os dois métodos pedidos ficam praticamente empatados: RMSE de 7,109 no Holt-Winters aditivo e de 7,089 no SARIMA em ln(Yt), uma diferença de 0,3%. O mesmo acontece no MAE (5,229 e 5,195) e no MAPE (18,8% e 18,7%), e o SARIMA em escala original fica igual ao Holt-Winters (RMSE de 7,108). O SARIMA em ln com a variável de feriado destaca-se: RMSE de 6,227 (12,4% abaixo do Holt-Winters), MAE de 4,71 e MAPE de 16,3%. O naïve sazonal fica claramente atrás (RMSE de 8,562). Todos têm ME pequeno, entre −0,43 (SARIMA em ln, que sobrestima ligeiramente) e −0,08 (Holt-Winters). Os 1032 ajustes com otimização (258 origens × 4 modelos) convergiram todos.

**Por horizonte.** O erro depende sobretudo do dia da semana que se prevê: $h=3$, $h=4$ e $h=10$ caem ao sábado e ao domingo e têm RMSE perto de 5 em todos os métodos; nos dias úteis, o RMSE do Holt-Winters e dos SARIMA sem feriado vai de 7,3 a 8,6. Entre os dois métodos pedidos, o SARIMA em ln é melhor nos fins de semana ($h=3$: 4,58 contra 4,99; $h=4$: 4,96 contra 5,48; $h=10$: 4,77 contra 5,15) e o Holt-Winters é ligeiramente melhor na maior parte dos dias úteis, e as duas coisas compensam-se. O modelo com feriado é o melhor, ou empata com o melhor, em todos os horizontes, com os maiores ganhos nos dias úteis ($h=1$: 6,54 contra 7,26 no Holt-Winters; $h=6$: 6,40 contra 7,79), que é quando os feriados contam.

**Comparação emparelhada.** O SARIMA em ln tem menor RMSE do que o Holt-Winters em 51,9% das origens, com uma diferença média por origem de 0,008, e o teste de Wilcoxon (valor-p = 0,562) não rejeita a igualdade. Com a escala original o resultado é o mesmo (55,0% das origens; valor-p = 0,374). O SARIMA com feriado é melhor do que o Holt-Winters em 65,9% das origens, com uma diferença média de 0,77 (valor-p ≈ 1 × 10⁻¹¹), e do que o SARIMA em ln sem a variável em 65,1% (valor-p ≈ 2 × 10⁻¹¹).

**Variável de feriado.** 58 das 258 janelas de previsão incluem pelo menos um feriado em dia útil. Nessas, o RMSE médio por origem desce de cerca de 9 (8,98 no Holt-Winters e 9,08 no SARIMA em ln) para 6,10 com a variável de feriado. Nas outras 200 janelas os modelos ficam próximos (5,95, 5,91 e 5,79). O ganho vem, portanto, quase todo dos feriados. A pequena vantagem que se mantém sem feriados na janela é coerente com o que se viu no teste: sem a variável, os feriados recentes do treino que não foram corrigidos (56 dos 74) puxam as previsões dos dias úteis para baixo.

<p align="center"><img src="figures/parte4/ponto12/rmse_horizonte.png" alt="RMSE por horizonte" width="100%"></p>

<p align="center"><img src="figures/parte4/ponto12/rmse_origem.png" alt="Distribuição do RMSE por origem" width="100%"></p>

<p align="center"><img src="figures/parte4/ponto12/rmse_ao_longo.png" alt="RMSE ao longo do tempo" width="100%"></p>

📊 Valores: [tabela 49](docs/informacoes_tecnicas.md#tabela-49)

**Janelas de Natal e fim de ano.** A tabela mostra o RMSE em cada ano para a mesma janela do teste (22 a 31 de dezembro). A variação entre anos é muito maior do que a variação entre métodos: de 5,5 (2011) a 16,1 (2012) no SARIMA em ln. Na média das seis janelas, o Holt-Winters tem 10,29, o SARIMA em ln 10,44 e o SARIMA em escala original 9,94; nenhuma destas diferenças é grande face à dispersão entre anos. Os 8,48 contra 7,29 do teste de 2016 são, assim, um resultado dentro do que varia de ano para ano. O modelo com feriado tem a menor média (9,30) e é o melhor de 2012 a 2015, anos em que o dia de Natal calhou num dia útil; em 2011 e 2016 o Natal foi a um domingo, não há feriados na janela, e o modelo não tem vantagem (5,71 e 8,99).

**Conclusão.** A validação cruzada não separa os dois métodos pedidos: o Holt-Winters aditivo da Q10 e o SARIMA(1,0,2)(1,1,1)₇ em ln(Yt) da Q11 têm o mesmo erro (RMSE de 7,11 e 7,09; diferença de 0,3%, não significativa), e o SARIMA em escala original também (7,11). A vantagem do Holt-Winters no teste de 2016 não se repete no conjunto das origens. Entre os dois, ficaríamos com o SARIMA em ln(Yt), porque fornece intervalos de previsão apoiados num diagnóstico dos resíduos validado; se a simplicidade pesar mais, o Holt-Winters, com três parâmetros de alisamento, é uma alternativa igualmente boa a prever.

O modelo que realmente melhora as previsões é o SARIMA em ln(Yt) com a variável binária de feriado: reduz o RMSE em 12,4% (6,23 contra 7,11), é melhor em cerca de dois terços das origens (valor-p ≈ 1 × 10⁻¹¹) e trata os feriados de forma explícita, em vez de os corrigir à mão. Como o calendário dos feriados é conhecido com antecedência, é o melhor modelo das partes 3 e 4 e o ponto de partida da 5ª parte. No teste de 2016, que não tem feriados em dias úteis, não mostra esta vantagem.

## TP3 · 5ª Parte - Previsão utilizando modelos de regressão dinâmica

O objetivo é obter um modelo que permita obter melhores previsões do que o modelo já obtido anteriormente na segunda e na terceira parte do trabalho. Deve continuar a considerar a divisão dos dados realizada na 3ª parte.

### 13. Utilizando um modelo de regressão dinâmica obtenha um modelo para prever ex-post o número de admissões. Utilize como possíveis variáveis explicativas as restantes variáveis da base de dados.

📐 Fórmula [F18](docs/formulas.md#f18-regressão-dinâmica-regressão-com-erros-sarima): Regressão dinâmica.

**Percurso até ao modelo final.** Todas as decisões foram tomadas só com o treino (até 21/12/2016). O teste serve apenas para avaliar, no passo 16.

<p align="center"><img src="figures/parte5/ponto13/resumo_fluxograma.png" alt="Fluxograma do ponto 13, da esquerda para a direita: os 16 passos e, por cima e por baixo, o que foi testado e ficou de fora" width="100%"></p>

<p align="center"><a href="figures/parte5/ponto13/resumo_fluxograma_linha.png">Ver o percurso numa só linha</a></p>

📊 Valores: [tabela 70](docs/informacoes_tecnicas.md#tabela-70)

**Modelo final:** admissões em logaritmo, com o NO2, a velocidade e a direção do vento do próprio dia, uma coluna de feriados em dia útil e erros SARIMA(1,0,2)(1,1,1)₇. A equação está no ponto 14.

#### Passo 1 · Observar as variáveis ao longo do tempo

**Porquê:** Antes de modelar, ver se alguma variável sobe e desce como as admissões. A média móvel centrada de 28 dias tira o ruído diário e o efeito do dia da semana.

```math
M_t = \frac{1}{28}\sum_{j=-14}^{13} x_{t+j}
```

**Observação das variáveis:** representaram-se, no conjunto de treino (01/01/2009 a 21/12/2016), as admissões e as 10 variáveis de poluição (NO2, PM10 e PM2.5) e de meteorologia (temperaturas mínima, média e máxima, humidade relativa, pressão à superfície, velocidade e direção do vento). Nas admissões, usou-se a série em que os 24 *outliers* do ponto 7 foram substituídos.

<p align="center"><img src="figures/parte5/ponto13/passo01_variaveis_admissoes.png" alt="Admissões diárias no treino" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto13/passo01_variaveis_no2.png" alt="NO2 no treino" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto13/passo01_variaveis_pm10.png" alt="PM10 no treino" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto13/passo01_variaveis_pm25.png" alt="PM2.5 no treino" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto13/passo01_variaveis_temp_minima.png" alt="Temperatura mínima no treino" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto13/passo01_variaveis_temp_media.png" alt="Temperatura média no treino" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto13/passo01_variaveis_temp_maxima.png" alt="Temperatura máxima no treino" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto13/passo01_variaveis_humidade.png" alt="Humidade relativa no treino" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto13/passo01_variaveis_pressao.png" alt="Pressão à superfície no treino" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto13/passo01_variaveis_vento_velocidade.png" alt="Velocidade do vento no treino" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto13/passo01_variaveis_vento_direcao.png" alt="Direção do vento no treino" width="100%"></p>

Com base na variável que queremos prever, as admissões, fomos ver a evolução das variáveis explicativas ao longo do tempo.

- **NO2:** conseguimos perceber que o NO2 apresenta um padrão semelhante ao das admissões, com valores mais altos no inverno e mais baixos no verão.

- **Partículas (PM10 e PM2.5):** são partículas em suspensão no ar, com diâmetro até 10 e até 2,5 micrómetros, respetivamente. As duas apresentam quase sempre o mesmo padrão, com picos soltos ao longo do ano e sem uma subida regular no inverno.

- **Temperaturas (mínima, média e máxima):** as três apresentam quase o mesmo padrão, contrário ao das admissões, com valores mais altos no verão.

- **Resto da meteorologia (humidade relativa, pressão à superfície, velocidade e direção do vento):** na humidade relativa, na pressão à superfície e na velocidade do vento, o padrão é bem menos claro. A direção do vento, por ser medida em graus, está representada apenas pelos valores diários.

Há ainda a descida de 2013 e 2014, que já tínhamos visto no ponto 6. Nenhuma variável desce e recupera da mesma forma, por isso dificilmente serão elas a explicá-la.

#### Passo 2 · Medir a ligação às admissões

**Porquê:** Quantificar a ligação linear de cada variável às admissões e entre si. A direção do vento é circular (359° e 1° são quase iguais), por isso passa a seno e cosseno.

```math
r_{xy} = \frac{\sum_{t=1}^{n}(x_t-\bar x)(y_t-\bar y)}{\sqrt{\sum_{t=1}^{n}(x_t-\bar x)^2}\,\sqrt{\sum_{t=1}^{n}(y_t-\bar y)^2}}
```

```math
S_t = \sin\left(\frac{\pi\, g_t}{180}\right), \qquad C_t = \cos\left(\frac{\pi\, g_t}{180}\right)
```

<p align="center"><img src="figures/parte5/ponto13/passo02_correlacoes.png" alt="Matriz de correlações no treino" width="100%"></p>

Como já visto nos gráficos ao longo do tempo, e agora com a análise das correlações, é possível perceber que:

- **Ligação às admissões:** confirma-se que o NO2 tem a ligação mais forte (0,37) e que as temperaturas (mínima, média e máxima) variam em sentido contrário (-0,26 a -0,28). As partículas (PM10 e PM2.5) ficam em 0,24 e 0,19. São correlações fracas a moderadas, que ainda incluem o efeito do dia da semana e da época do ano.

- **Vento e poluição:** as correlações mostram também que a velocidade do vento quase não se liga às admissões (-0,03), mas nos dias com mais vento há, em geral, menos NO2 (-0,57) e menos partículas (-0,42 no PM10 e -0,48 no PM2.5). O NO2 também está ligado às partículas (0,54 com o PM10 e 0,53 com o PM2.5).

- **Variáveis que se repetem:** as temperaturas (0,88 a 0,97 entre si) e o PM10 com o PM2.5 (0,87) dão quase a mesma informação. Com variáveis quase iguais, o modelo tem dificuldade em separar o efeito de cada uma e os coeficientes ficam instáveis.

#### Passo 3 · Retirar as variáveis repetidas

**Porquê:** Variáveis quase iguais tornam os coeficientes instáveis e não acrescentam informação.

```math
|r_{x_i x_j}| > 0{,}8 \;\Longrightarrow\; \text{fica só uma das duas}
```

Como há variáveis que são quase uma cópia de outras, ficámos com uma de cada grupo.

- **Temperaturas (mínima, média e máxima):** ficou a média, que está mais próxima da mínima (0,96) e da máxima (0,97) do que estas duas entre si (0,88). É, por isso, a que melhor representa as três.

- **Partículas (PM10 e PM2.5):** ficou a PM10, por ter uma ligação um pouco mais forte com as admissões (0,24 contra 0,19), embora a diferença seja pequena.

Ficam o NO2, a PM10, a temperatura média, a humidade relativa, a pressão à superfície e o vento (velocidade e direção).

#### Passo 4 · Separar o efeito do dia da semana e da época do ano

**Porquê:** Duas séries com o mesmo ritmo parecem ligadas mesmo sem relação entre elas. Tira-se a cada dia a média do seu ano e, depois, o normal do seu mês e dia da semana, e só então se mede a correlação.

```math
x^{*}_t = x_t - \bar x_{\text{ano}(t)}, \qquad \tilde x_t = x^{*}_t - \bar x^{*}_{\text{mês}(t),\,\text{dia}(t)}
```

<p align="center"><img src="figures/parte5/ponto13/passo04_admissoes_semana.png" alt="Admissões médias por dia da semana" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto13/passo04_admissoes_mes.png" alt="Admissões médias por mês" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto13/passo04_no2_semana.png" alt="NO2 médio por dia da semana" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto13/passo04_no2_mes.png" alt="NO2 médio por mês" width="100%"></p>

Tal como as admissões, o NO2 desce ao fim de semana, mas menos (cerca de um quinto, contra metade nas admissões). As duas séries têm também a média mais alta em janeiro e a mais baixa em agosto. Como as duas mudam com o dia da semana e com a altura do ano, podem parecer ligadas sem que uma cause a outra.

<p align="center"><img src="figures/parte5/ponto13/passo04_no2_baixo_alto.png" alt="Admissões em dias de NO2 baixo e alto" width="100%"></p>

Será que mais NO2 significa mesmo mais admissões?

Comparando dias do mesmo mês e do mesmo dia da semana, a diferença entre valores altos e baixos deste poluente é de cerca de 1 admissão (35,4 contra 34,0). Juntando todos os dias, é de quase 8 (38,6 contra 30,7).

Concluindo, quase toda a diferença inicial vinha do dia da semana e da época do ano. O modelo tem de contar com estes dois fatores.

<p align="center"><img src="figures/parte5/ponto13/passo04_correlacao_antes_depois.png" alt="Correlações antes e depois de retirar o ano, o mês e o dia da semana" width="100%"></p>

E as outras variáveis, estão mesmo ligadas às admissões?

Para o saber, tirámos a cada dia o que é normal nesse ano, nesse mês e nesse dia da semana. O ano entra por causa da descida de 2013 e 2014, vista no ponto 6. A correlação com as admissões passa de 0,24 para 0,08 na PM10, de 0,37 para 0,07 no NO2 e de -0,27 para 0,03 na temperatura média.

Concluindo, todas as ligações enfraquecem e nenhuma passa de 0,08. As dos dois poluentes são as mais altas, quase empatadas. É de esperar que estas variáveis ajudem pouco a prever, mas só o modelo o pode confirmar.

#### Passo 5 · Verificar a estacionariedade

**Porquê:** Com séries não estacionárias, a regressão pode mostrar ligações que não existem. Usam-se a ACF, a diferença de 7 dias e o teste ADF, cuja hipótese nula é a existência de raiz unitária (série não estacionária).

```math
r_k = \frac{\sum_{t=k+1}^{n}(x_t-\bar x)(x_{t-k}-\bar x)}{\sum_{t=1}^{n}(x_t-\bar x)^2}
```

```math
\nabla_7 x_t = x_t - x_{t-7} = (1-B^7)\,x_t
```

```math
\Delta x_t = \alpha + \beta t + \gamma\, x_{t-1} + \sum_{i=1}^{k}\delta_i\,\Delta x_{t-i} + \varepsilon_t, \qquad H_0:\ \gamma = 0
```

<p align="center"><img src="figures/parte5/ponto13/passo05_no2_serie.png" alt="NO2 ao longo do tempo" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto13/passo05_no2_acf.png" alt="Autocorrelação do NO2" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto13/passo05_no2_dif7_serie.png" alt="NO2 com diferença de 7 dias" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto13/passo05_no2_dif7_acf.png" alt="Autocorrelação do NO2 com diferença de 7 dias" width="100%"></p>

Sabemos que uma série é estacionária quando anda à volta do mesmo nível e com a mesma variação, seja qual for a altura. Isto importa para não confundirmos um ritmo parecido com uma ligação, como podia acontecer com o NO2 e as admissões.

No gráfico de cima, o NO2 sobe no inverno e desce no verão, todos os anos, por isso o nível vai mudando. Ao lado, a autocorrelação, que mede a ligação entre um dia e os anteriores, desce devagar: 0,61 com a véspera, 0,36 com uma semana antes e ainda 0,21 aos 56 dias, com pequenos picos de 7 em 7. São sinais de uma série que não é estacionária.

Para corrigir isto, tirámos a cada dia o valor do mesmo dia da semana anterior, por exemplo, uma segunda-feira menos a segunda-feira antes. No gráfico de baixo, desaparecem as subidas do inverno e as descidas do verão, e a autocorrelação cai depressa, ficando quase toda perto de zero. Ou seja, com esta diferença, o NO2 passa a comportar-se como uma série estacionária.

Até aqui vimos o NO2 no gráfico. Agora aplicamos o teste ADF a cada uma das 9 séries (as admissões e as 8 variáveis explicativas), duas vezes: na série original e depois da diferença de 7 dias. Um valor-p abaixo de 0,05 indica que a série é estacionária.

📊 Valores: [tabela 71](docs/informacoes_tecnicas.md#tabela-71)

**Vamos usar a diferença de 7 dias em todas as séries**, a mesma do ponto 11 (D = 1), apesar de o teste, sozinho, não a pedir.

Na [tabela 71](docs/informacoes_tecnicas.md#tabela-71), a coluna "ADF na série original" diz que todas as séries são estacionárias, até o NO2 (0,001). Só pelo teste, não era preciso fazer nada.

O gráfico do NO2, mais acima, mostra outra coisa. Com o ritmo de todos os anos e a autocorrelação a descer devagar, a série original não é estacionária.

Confiámos no gráfico porque o ADF, tal como está, não é fiável quando há sazonalidade, e é esse o caso. Na coluna "ADF com a diferença de 7 dias", todas continuam estacionárias, e no NO2 o gráfico já concorda com o teste.

Para cada variável, o fluxograma mostra o que se decidiu e porquê. Nas que vão ao modelo, os números são a correlação com as admissões, antes e depois de tirar o que é normal no ano, no mês e no dia da semana.

Saem três por repetição e nenhuma por ter uma correlação fraca, porque essa decisão cabe ao modelo. As que ficam entram com a diferença de 7 dias.

<p align="center"><img src="figures/parte5/ponto13/passo05_variaveis_fluxo.png" alt="Fluxograma das variáveis: as três que saem por repetição e as sete que vão ao modelo, com o porquê de cada decisão" width="100%"></p>

📊 Valores: [tabela 72](docs/informacoes_tecnicas.md#tabela-72)

#### Passo 6 · Regressão linear simples

**Porquê:** É o modelo mais simples e serve para perceber o que lhe falta. Estima-se por mínimos quadrados e avalia-se com o R² e com o teste de Ljung-Box aos resíduos (H₀: sem autocorrelação até ao lag h; K é o número de termos ARMA, aqui zero).

```math
\ln Y_t = \beta_0 + \sum_{j=1}^{8}\beta_j X_{j,t} + e_t, \qquad \hat{\boldsymbol\beta} = (X^{\top}X)^{-1}X^{\top}\boldsymbol y
```

```math
\hat Y_t = \exp\!\left(\widehat{\ln Y}_t + \frac{s^2}{2}\right), \qquad R^2 = 1 - \frac{\sum e_t^2}{\sum (y_t-\bar y)^2}
```

```math
Q = n(n+2)\sum_{k=1}^{h}\frac{r_k^2}{n-k} \;\sim\; \chi^2_{h-K}
```

**Construção do modelo**

Com as variáveis escolhidas, passamos à construção do modelo. O primeiro é uma regressão linear, que tenta explicar as admissões de cada dia só com a poluição e a meteorologia desse mesmo dia. É o modelo mais simples e serve para perceber o que lhe falta.

<p align="center"><img src="figures/parte5/ponto13/passo06_regressao_semana.png" alt="Admissões observadas e calculadas pela regressão, por dia da semana" width="100%"></p>

📊 Valores: [tabela 73](docs/informacoes_tecnicas.md#tabela-73)

Se a poluição e o tempo forem iguais, esta regressão não distingue um sábado de uma sexta.

Vejamos 23 e 24 de abril de 2010, na tabela acima. De um dia para o outro, o NO2 passou de 80 para 78 µg/m³ e a temperatura média só mudou 0,2 °C. A regressão calculou 33 admissões para cada dia. Na sexta houve 47 e no sábado 27.

Este par foi escolhido por os dois dias serem tão parecidos, já que em geral o NO2 até baixa ao sábado. O erro, porém, não ficou por esse fim de semana. No gráfico, a regressão dá em média 32 admissões aos sábados e domingos, quando houve 21.

O que lhe falta é saber em que dia da semana está. O SARIMA do ponto 11 já o sabe, e o próximo passo é juntar os dois modelos.

<p align="center"><img src="figures/parte5/ponto13/passo06_mqo_residuos.png" alt="Resíduos da regressão linear" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto13/passo06_mqo_acf.png" alt="ACF dos resíduos da regressão linear" width="100%"></p>

📊 Valores: [tabela 74](docs/informacoes_tecnicas.md#tabela-74)

A regressão explica cerca de 23% da variação das admissões (R² = 0,228). Na tabela abaixo do gráfico, todas as variáveis têm um valor-p abaixo de 0,001, menos a pressão à superfície (0,090).

Estes valores só são válidos se o erro de um dia não depender dos erros anteriores. No gráfico da direita, a autocorrelação dos resíduos anda à volta de 0,6 aos 7, 14, 21 e 28 dias. Quando o modelo falha numa segunda-feira, tende a falhar da mesma forma na seguinte, porque não conhece o ritmo da semana. No gráfico da esquerda, os resíduos também ficam mais abaixo em 2013 e 2014, na altura da descida vista no ponto 6.

No teste de Ljung-Box, a hipótese nula (H0) diz que os resíduos não têm autocorrelação. Com 14 lags, o valor-p é inferior a 0,001 (estatística 3620,5). Como fica abaixo do nível de significância de 0,05, rejeita-se a hipótese nula e conclui-se que os resíduos têm autocorrelação.

Com erros assim, os valores-p perdem a validade, mesmo os mais baixos, e não servem para escolher variáveis. É preciso um modelo que trate também os erros, já com a diferença de 7 dias.

#### Passo 7 · Juntar o SARIMA do ponto 11

**Porquê:** Os resíduos da regressão repetem-se de 7 em 7 dias. Os erros passam a ser descritos pelo SARIMA do ponto 11. Cada variável é dividida pelo seu desvio padrão do treino, o que só muda a unidade e ajuda a estimação. A diferença de 7 dias aplica-se também às variáveis.

```math
\ln Y_t = \sum_{j=1}^{8}\beta_j Z_{j,t} + \eta_t, \qquad Z_{j,t} = \frac{X_{j,t}}{s_j}
```

```math
(1-\varphi_1 B)(1-\Phi_1 B^7)(1-B^7)\,\eta_t = (1-\theta_1 B-\theta_2 B^2)(1-\Theta_1 B^7)\,\varepsilon_t
```

```math
\nabla_7 \ln Y_t = \sum_{j=1}^{8}\beta_j\,\nabla_7 Z_{j,t} + \nabla_7 \eta_t
```

📐 Porque não entram binárias de dia da semana: [demonstração](docs/provas_matematicas.md#ponto-13-modelo-de-regressão-dinâmica).

<p align="center"><img src="figures/parte5/ponto13/passo07_sarima_semana.png" alt="Admissões observadas e calculadas pelos dois modelos, por dia da semana" width="100%"></p>

📊 Valores: [tabela 75](docs/informacoes_tecnicas.md#tabela-75)

<p align="center"><img src="figures/parte5/ponto13/passo07_dia_a_dia.png" alt="Os dois modelos dia a dia, no fim de 2016" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto13/passo07_acf_so_regressao.png" alt="ACF dos resíduos, só a regressão" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto13/passo07_acf_com_sarima.png" alt="ACF dos resíduos, regressão com o SARIMA" width="100%"></p>

📊 Valores: [tabela 76](docs/informacoes_tecnicas.md#tabela-76)

**Regressão com o SARIMA**

<p align="center"><img src="figures/parte5/ponto13/passo07_arvore_sarima.png" alt="Árvore de seleção: da regressão linear e do SARIMA à regressão com o SARIMA" width="100%"></p>

A árvore resume este passo. A regressão com o SARIMA nasce dos dois modelos anteriores, e cada um dá-lhe o que sabe.

Juntar o SARIMA do ponto 11 à regressão pôs o modelo a acompanhar a descida do fim de semana. É esta junção, e não a regressão sozinha, que passa a ser a base dos modelos seguintes.

No primeiro gráfico, as barras laranja ficam ao nível das observadas em todos os dias. Ao sábado e ao domingo, o modelo novo calcula em média 20,7 admissões e houve 20,6, quando antes calculava 32,0.

Uma média certa pode esconder erros para cima e para baixo que se compensam, mas o gráfico seguinte mostra cada dia em separado. Nas últimas seis semanas completas do treino, a linha laranja desce em todos os fins de semana e volta a subir na segunda-feira, como as admissões observadas. A cinzenta raramente faz esse movimento.

Seis semanas são uma pequena parte do treino, e os resíduos permitem olhar para os oito anos. Os picos de 7 em 7 dias, tão altos à esquerda, desaparecem à direita. Quase todas as autocorrelações ficam agora dentro da faixa azul, que marca o que pode aparecer só por acaso.

No teste de Ljung-Box, a hipótese nula é a de que os resíduos não têm autocorrelação. Na tabela, o valor-p do modelo novo é 0,407, maior do que 0,05, e por isso não se rejeita. Isto não prova que a autocorrelação não exista, mas nos 14 lags testados não há sinais dela. O problema que, na regressão sozinha, tirava validade aos valores-p deixou de aparecer.

**Limites do resultado**

O mérito desta melhoria é do SARIMA. Na tabela do primeiro gráfico, a coluna "Só o SARIMA", sem poluição nem meteorologia, já dá 20,8 ao fim de semana. Com as variáveis o valor é 20,7, e nos dias úteis os dois são iguais. Estas médias não mostram que a poluição e a meteorologia ajudam a prever, nem que não ajudam.

O modelo continua a falhar nos feriados, porque não sabe quando são. A 1 de dezembro houve 23 admissões e calculou cerca de 43, e no dia 8 houve 28 contra perto de 38. No ponto 11, os dias com muito menos admissões do que o SARIMA previa também eram quase todos feriados.

Todos estes valores foram calculados dentro do treino, já a conhecer os dias anteriores, e não dizem qual será o erro nas previsões a 10 dias.

Falta saber se, com o ritmo da semana já tratado, as variáveis acrescentam alguma coisa ao que o SARIMA consegue sozinho. Só assim se justifica mantê-las no modelo.

#### Passo 8 · Medir o que acrescentam a poluição e a meteorologia

**Porquê:** Para separar o mérito do SARIMA do das variáveis, compara-se o modelo com e sem elas. Os erros medem-se em admissões e o AICc desconta os coeficientes a mais.

```math
\text{MAE} = \frac1n\sum_{t=1}^{n}|Y_t-\hat Y_t|, \qquad \text{RMSE} = \sqrt{\frac1n\sum_{t=1}^{n}(Y_t-\hat Y_t)^2}
```

```math
\text{AIC} = -2\ln L + 2k, \qquad \text{AICc} = \text{AIC} + \frac{2k(k+1)}{n-k-1}, \qquad \text{AIC}_Y = \text{AIC}_{\ln Y} + 2\sum \ln Y_t
```

<p align="center"><img src="figures/parte5/ponto13/passo08_erro_por_mes.png" alt="Erro médio absoluto por mês, sem e com as variáveis" width="100%"></p>

📊 Valores: [tabela 77](docs/informacoes_tecnicas.md#tabela-77)

<p align="center"><img src="figures/parte5/ponto13/passo08_dia_a_dia_variaveis.png" alt="SARIMA sem e com as variáveis, dia a dia" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto13/passo08_mudanca_variaveis.png" alt="Quanto as variáveis mudam o valor calculado" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto13/passo08_erro_sarima.png" alt="Erro do SARIMA sozinho" width="100%"></p>

📊 Valores: [tabela 78](docs/informacoes_tecnicas.md#tabela-78)

**Quanto acrescentam a poluição e o tempo**

O SARIMA faz as suas contas a partir das admissões dos dias anteriores. Ao juntar-lhe a poluição e a meteorologia do próprio dia, queríamos saber se o número calculado passa a ficar mais perto das admissões que houve. A resposta é que as variáveis quase não ajudam.

No primeiro dos três gráficos, cada barra mostra o erro médio de um mês nos oito anos de treino, ou seja, a distância média entre o calculado e o observado, para cima ou para baixo. A barra laranja, do modelo com as variáveis, fica abaixo da verde em 10 dos 12 meses. As maiores diferenças, em abril e em dezembro, são de apenas 0,12 admissões por dia. A tabela junta o treino todo, e o erro médio passa de 5,03 para 5,00. O RMSE, que dá mais peso aos erros grandes, passa de 6,706 para 6,646.

Uma média pode esconder dias em que os dois modelos se afastam muito, e para os ver é preciso ir dia a dia. No segundo gráfico, com as últimas seis semanas completas do treino, a linha verde e a laranja tracejada andam quase uma em cima da outra e falham nos mesmos dias. A 28 de novembro de 2016, uma segunda-feira, houve 64 admissões. O SARIMA sozinho calculou cerca de 48 e, com a poluição e o tempo, cerca de 49.

Seis semanas podiam ser um acaso, e o último gráfico junta os 2902 dias. À esquerda está quanto as variáveis mudam a conta do SARIMA em cada dia. À direita está quanto o SARIMA sozinho erra. Os dois lados têm os mesmos eixos, e a altura de cada barra é o número de dias. Do lado esquerdo, os dias concentram-se junto ao zero. Do lado direito, espalham-se por valores muito maiores.

Em média, a mudança é de 0,78 admissões e o erro é de 5,03. Só em 6,2% dos dias a mudança passa de 2 admissões, mas o erro passa esse valor em 72,8%. A mudança nunca vai além de 5, e o erro ultrapassa 5 em 39,8% dos dias. É isto que explica o primeiro gráfico, porque uma mudança de menos de 1 admissão não pode corrigir um erro de 5.

Falta perceber porque é que a conta muda 0,78 e o erro só baixa 0,03. Por baixo da última tabela vê-se que o erro fica menor com as variáveis em 52,7% dos dias, pouco mais de metade. Umas vezes a mudança aproxima o modelo do valor real, outras vezes afasta-o, e os dois efeitos quase se anulam.

A última coluna da primeira tabela, a do AICc, parece dizer o contrário. Este critério, que já usámos no ponto 11, mede o ajuste do modelo aos dados e desconta os coeficientes a mais. Quanto mais baixo, melhor, mas serve apenas para comparar modelos e não diz quantas admissões se acertam. Aqui desce de 19177,33 para 19137,99, cerca de 39 a menos.

Uma descida destas é possível com um ganho tão pequeno porque o ajuste é medido com todos os dias. Somada ao longo de 2902, até uma melhoria pequena pesa mais do que o desconto pelos coeficientes novos. O AICc diz qual dos modelos é preferível, e o erro médio mostra quanto se ganha em admissões com essa escolha.

Estes resultados não permitem dizer que a poluição e o tempo não influenciam a saúde ou as admissões. Só medimos quanto acrescentam, no próprio dia, a um modelo que já conhece as admissões anteriores. As contas também são todas dentro do treino, com os dias que serviram para estimar os modelos, o que favorece o modelo com mais variáveis.

As variáveis ficam por agora, porque o AICc prefere o modelo que as inclui e só testámos os valores do próprio dia. A seguir juntamos os dos três dias anteriores. Para as admissões de uma quinta-feira, passam a poder contar também os valores de quarta, terça e segunda, e até onde recuar escolhe-se com o AICc.

#### Passo 9 · Testar os lags de 1 a 3 dias

**Porquê:** O efeito da poluição e do tempo pode só aparecer nas admissões dias depois.

```math
\ln Y_t = \sum_{j=1}^{8}\sum_{k=0}^{m}\beta_{j,k}\,Z_{j,t-k} + \eta_t, \qquad m = 1, 2, 3
```

<p align="center"><img src="figures/parte5/ponto13/passo09_lags_aicc.png" alt="AICc com lags de 1 a 3 dias" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto13/passo09_lags_erro.png" alt="Erro médio com lags de 1 a 3 dias" width="100%"></p>

📊 Valores: [tabela 79](docs/informacoes_tecnicas.md#tabela-79)

O efeito da poluição e da meteorologia na saúde pode só aparecer nas admissões alguns dias depois. Para o verificar, comparámos quatro modelos de regressão com o SARIMA, que têm a mesma estrutura e as mesmas variáveis e diferem apenas nos lags. Usar um lag de 1 dia é juntar o valor da véspera, e com um lag de 2 dias entra também o da antevéspera.

O primeiro modelo usa só os valores do próprio dia. Cada um dos seguintes acrescenta mais um lag, até três, e os coeficientes das variáveis passam de 8 para 32. Todos foram estimados com os mesmos 2902 dias, condição necessária para comparar os valores do AICc.

O gráfico da esquerda mostra quanto o AICc de cada modelo fica acima do melhor, que aparece com zero. O melhor é o modelo sem lags, e a distância cresce com cada dia acrescentado, para 10,7, 19,9 e 29,7 pontos.

No gráfico da direita, o erro médio absoluto passa de 5,00 para 4,98 admissões por dia, e na tabela o RMSE desce de 6,646 para 6,628. São descidas muito pequenas e não bastam para mostrar que os dias anteriores trazem informação útil, porque acrescentar coeficientes melhora quase sempre o ajuste aos dados usados na estimação. O AICc desconta esse efeito e indica que o ganho não justifica os coeficientes a mais.

A tabela apresenta também o teste de Ljung-Box aos resíduos, cuja hipótese nula é a ausência de autocorrelação. Nos quatro modelos, o valor-p (entre 0,379 e 0,426) é superior a 0,05 e a hipótese não é rejeitada. Como todos passam neste ponto, o teste não altera a escolha.

Ficámos com o modelo que usa só os valores do próprio dia. Isto vale para o que testámos, ou seja, até três lags e com as variáveis todas juntas. Se o NO2, por exemplo, só tiver efeito ao fim de uma semana, este teste não o apanha. Temos isso em consideração e vamos verificá-lo mais à frente, com cada variável em separado.

#### Passo 10 · Retirar variáveis uma a uma

**Porquê:** Um modelo com menos coeficientes e o mesmo erro é preferível. Sai, de cada vez, a variável cuja saída mais baixa o AICc, até nenhuma o baixar.

```math
\Delta_j = \text{AICc}_{\text{sem } X_j} - \text{AICc}_{\text{com } X_j}, \qquad \Delta_j < 0 \;\Longrightarrow\; X_j \text{ sai}
```

<p align="center"><img src="figures/parte5/ponto13/passo10_arvore_variaveis.png" alt="Árvore de seleção: as variáveis que saem, uma de cada vez" width="100%"></p>

A árvore lê-se da esquerda para a direita. Em cada ronda experimenta-se tirar uma variável de cada vez; a caixa a laranja, ao meio, é a saída que mais baixa o AICc, e é dela que parte a ronda seguinte.

<p align="center"><img src="figures/parte5/ponto13/passo10_sem_cada_variavel.png" alt="Subida do AICc ao retirar cada variável" width="100%"></p>

📊 Valores: [tabela 80](docs/informacoes_tecnicas.md#tabela-80)

Até aqui, o modelo levava sete variáveis do próprio dia (NO2, PM10, temperatura média, humidade relativa, pressão à superfície, velocidade e direção do vento). Os coeficientes são 8 porque a direção do vento ocupa duas colunas, o seno e o cosseno, que entram e saem juntas. Para ver se todas faziam falta, tirámos uma de cada vez e deixámos de fora aquela cuja saída mais baixava o AICc, repetindo até nenhuma saída o melhorar.

Saíram, por esta ordem, a pressão à superfície, a temperatura média e a PM10, e o AICc passou de 19137,99 para 19136,04, depois 19134,29 e por fim 19134,12. São menos de 4 pontos no total. O ganho está em ter um modelo mais simples com praticamente o mesmo erro, já que a média continua em 5,00 admissões por dia e o RMSE passa de 6,646 para 6,653.

No gráfico, cada ponto mostra quanto o AICc sobe quando o modelo fica sem essa variável, por isso um valor acima de zero indica que ela faz falta. Os pontos laranja fazem essa comparação no modelo final e os cinzentos no modelo com as sete.

- **Fazem falta:** o NO2, cuja saída faz subir o AICc 45,2 pontos (34,0 no modelo com as sete), e a velocidade do vento, com 14,7 (15,8).
- **Ficam por pouco:** a direção do vento (1,4) e a humidade relativa (0,2). Mantêm-se porque o AICc é mais baixo com elas, mas um modelo sem a humidade seria praticamente igual.
- **Saíram:** voltar a pôr qualquer uma no modelo final faz subir o AICc, 0,2 com a PM10, 1,4 com a temperatura e 1,9 com a pressão. É por isso que os pontos laranja destas três ficam à esquerda de zero.

Uma variável que sai pode continuar a ser importante para a saúde. No caso da temperatura, o que este resultado mostra é que, num modelo que já trata o ritmo da semana e já inclui o NO2, a temperatura do próprio dia não traz informação nova sobre as admissões.

#### Passo 11 · Confirmar a ordem dos erros

**Porquê:** Com variáveis no modelo, os erros já não são os do ponto 11, e a ordem tem de ser confirmada.

```math
\phi_p(B)\,\Phi_P(B^7)\,\nabla_7\eta_t = \theta_q(B)\,\Theta_Q(B^7)\,\varepsilon_t, \qquad p, q \in \{0,1,2\},\ \ P, Q \in \{0,1\}
```

<p align="center"><img src="figures/parte5/ponto13/passo11_arvore_ordens.png" alt="Árvore de seleção: a ordem dos erros e as ordens vizinhas" width="100%"></p>

A árvore mostra a ordem de partida, as seis vizinhas testadas e a decisão de a manter.

<p align="center"><img src="figures/parte5/ponto13/passo11_ordens.png" alt="AICc por ordem dos erros" width="100%"></p>

📊 Valores: [tabela 81](docs/informacoes_tecnicas.md#tabela-81)

A ordem dos erros, (1,0,2)(1,1,1)7, foi escolhida no ponto 11 para as admissões sem variáveis. Com quatro variáveis no modelo, os erros passam a ser outros, e era preciso confirmar essa escolha. Com as variáveis finais e os mesmos dias, estimámos as 36 ordens da grelha do ponto 11 (p e q de 0 a 2, P e Q de 0 a 1). Todas convergiram e a de AICc mais baixo continua a ser a mesma. A grelha completa foi corrida à parte, e a célula mostra apenas essa ordem e seis vizinhas.

No gráfico está o que cada uma fica acima da melhor, numa escala comprimida, por isso as distâncias grandes parecem menores do que são. Tirar um termo à ordem escolhida custa entre 25,3 e 724,5 pontos e deixa autocorrelação nos resíduos, porque nesses quatro casos o valor-p do Ljung-Box é inferior a 0,001 e a hipótese nula é rejeitada.

Há duas alternativas praticamente empatadas, a (2,0,1)(1,1,1)7, a 0,8 pontos, e a (2,0,2)(1,1,1)7, a 1,6, ambas sem rejeição no mesmo teste (valores-p de 0,371 e 0,325, contra 0,419 da escolhida). Mantemos a do ponto 11, que tem o AICc mais baixo e permite comparar com o SARIMA desse ponto mudando apenas a presença das variáveis.

#### Passo 12 · Marcar os feriados

**Porquê:** O modelo calculava sempre a mais nos feriados em dia útil. Entra uma variável binária, e o seu coeficiente lê-se como uma variação percentual.

```math
F_t = \begin{cases} 1, & t \text{ é um feriado em dia útil não corrigido no ponto 7} \\ 0, & \text{nos outros dias} \end{cases}
```

```math
\ln Y_t = \sum_{j}\beta_j Z_{j,t} + \beta_F F_t + \eta_t, \qquad \text{efeito} = 100\,(e^{\beta_F}-1)\ \%
```

<p align="center"><img src="figures/parte5/ponto13/passo12_feriados.png" alt="Erro por tipo de dia, sem e com a coluna de feriados" width="100%"></p>

📊 Valores: [tabela 82](docs/informacoes_tecnicas.md#tabela-82)

**Os feriados entram no modelo**

Acrescentámos ao modelo uma coluna que vale 1 num feriado e 0 nos outros dias, e esta alteração melhora-o mais do que as quatro variáveis da poluição e da meteorologia juntas. A coluna não vem nos dados fornecidos. Foi construída por nós com os feriados nacionais, tendo em conta os quatro que estiveram suspensos de 2013 a 2015.

A necessidade já se via mais acima, no dia 1 de dezembro de 2016, com 23 admissões e cerca de 43 calculadas. O mesmo acontece nos 50 feriados em dia útil que ficaram na série sem correção. Em todos o modelo calcula a mais, com um erro médio de 15,6 admissões, quando num dia sem feriado é de 4,8.

A primeira ideia seria marcar os 90 feriados do treino, mas no gráfico, nas barras roxas, vê-se que isso estraga outros dias. O erro nos 50 feriados desce para 6,3, mas sobe de 4,3 para 6,1 nos 26 que calham ao fim de semana e de 2,5 para 9,5 nos 14 que o ponto 7 já tinha corrigido. A coluna passa a descontar admissões em dias onde a série não tem quebra. Ao fim de semana já há poucas, e nos dias corrigidos a série tem o valor de um dia normal.

Por isso, marcámos apenas os 50 feriados em dia útil não corrigidos (barras laranja). O erro nesses dias passa de 15,6 para 3,6 e nos restantes tipos de dia quase não muda. Segundo a tabela, no treino todo o erro médio desce de 5,00 para 4,71 admissões por dia e o RMSE de 6,653 para 6,177. O AICc fica 487 pontos abaixo do modelo sem a coluna e também abaixo da versão com os 90 feriados. No teste de Ljung-Box, o valor-p de 0,593 não leva a rejeitar a hipótese nula de ausência de autocorrelação nos resíduos.

Num feriado em dia útil, o modelo passa a contar com cerca de 45% menos admissões do que num dia igual sem feriado. Este valor pode ficar abaixo do efeito real, porque alguns dos feriados com as maiores quebras foram substituídos no ponto 7 e ficaram fora da estimativa. Foi o caso de 25 de abril de 2012, uma quarta-feira com 16 admissões. Também não estão marcadas as tolerâncias de ponto, como o Carnaval, nem os feriados municipais, como o Santo António. Todos estes resultados são calculados com os dias de treino.

#### Passo 13 · Voltar a avaliar as variáveis

**Porquê:** As variáveis foram escolhidas antes de haver a coluna dos feriados, por isso voltam a passar pela mesma regra. A humidade é a única que sai.

```math
\Delta_{\text{humidade}} = 18646{,}19 - 18647{,}03 = -0{,}84 < 0 \;\Longrightarrow\; \text{sai}
```

<p align="center"><img src="figures/parte5/ponto13/passo13_humidade.png" alt="Subida do AICc ao retirar cada variável, já com os feriados" width="100%"></p>

📊 Valores: [tabela 83](docs/informacoes_tecnicas.md#tabela-83)

A humidade relativa sai do modelo. Na primeira escolha tinha ficado por apenas 0,2 pontos de AICc, e essa escolha foi feita antes de os feriados estarem marcados. Com a nova coluna o modelo é outro, e as quatro variáveis tiveram de voltar a passar pela mesma regra.

No gráfico, a humidade é a única cuja saída baixa o AICc, em 0,8 pontos. Sem o NO2, o valor sobe 16,9 pontos, sem a velocidade do vento 3,2 e sem a direção 1,3, por isso estas três mantêm-se. A conclusão não depende do ponto de partida. Repetimos à parte a escolha a partir das sete variáveis iniciais, já com os feriados, e o modelo a que se chega é o mesmo. A ordem dos erros também se confirma, porque a (1,0,2)(1,1,1)7 continua a ter o AICc mais baixo das 36 da grelha.

A tabela mostra que nada se perde no ajuste. O erro médio absoluto passa de 4,709 para 4,708 admissões por dia e o RMSE de 6,177 para 6,176. O valor calculado para cada dia muda em média 0,10 admissões e no máximo 0,73. No teste de Ljung-Box, a hipótese nula de ausência de autocorrelação continua a não ser rejeitada, com um valor-p de 0,643.

Uma diferença de 0,8 pontos é pequena e não prova que a humidade seja indiferente para as admissões. Mostra que, neste modelo, o que ela acrescenta não compensa mais um coeficiente. O modelo final fica com o NO2, a velocidade e a direção do vento, a coluna dos feriados e os erros SARIMA do ponto 11.

#### Passo 14 · Testar um lag de cada vez, de 1 a 7 dias

**Porquê:** Uma variável sozinha pode ter um efeito atrasado que o teste com todas juntas não apanha. São 7 variáveis e 7 lags, 49 modelos.

```math
\ln Y_t = \sum_{j}\beta_j Z_{j,t} + \beta_F F_t + \gamma\, Z_{i,t-k} + \eta_t, \qquad i = 1,\dots,7,\ \ k = 1,\dots,7
```

<p align="center"><img src="figures/parte5/ponto13/passo14_lags_um_a_um.png" alt="AICc ao juntar cada variável com um lag de 1 a 7 dias" width="100%"></p>

📊 Valores: [tabela 84](docs/informacoes_tecnicas.md#tabela-84)

Ficou por ver se alguma variável, em separado, só faz efeito mais tarde. Ao modelo atual, já com os feriados, juntámos uma de cada vez com um só lag, de 1 a 7 dias, o que dá 49 modelos. Um lag é o número de dias que se recua. Com um lag de 3 dias, por exemplo, as admissões de quinta-feira passam a contar com o valor de segunda. Entraram também a PM10, a temperatura média, a pressão à superfície e a humidade relativa, que tinham saído mas podiam contar com lags. Todos estes modelos começam sete dias mais tarde, para haver sempre uma semana para trás, e por isso os seus valores do AICc só se comparam entre si.

No gráfico, cada casa mostra quanto muda o AICc ao juntar essa variável com esse lag, e as que ficam a laranja são as que o baixam. São 10 das 49, todas com descidas pequenas. A maior é a da temperatura média com um lag de 7 dias, de 3,9 pontos, quando a coluna dos feriados tinha baixado o AICc em 487. Essa temperatura reduz o erro médio de 4,71 admissões por dia em apenas 0,006. Com 49 comparações, é de esperar que algumas desçam uns pontos por acaso. O NO2 ao fim de uma semana, o exemplo dado mais acima, fica 0,2 pontos acima do modelo atual.

Na tabela, a última coluna resume o contributo de cada um, e nenhum passa de reduzido. Mantemos, por isso, o modelo como estava. A temperatura média baixa o AICc com lags de 5, 6 e 7 dias, pelo que pode haver um efeito pequeno e tardio, mas o que acrescenta em admissões é demasiado pouco para a juntarmos.

#### Passo 15 · Diagnóstico dos resíduos e maiores erros

**Porquê:** Resíduos sem autocorrelação indicam que não ficou informação dos dias anteriores por usar; a normalidade decide o tipo de intervalos. No Ljung-Box descontam-se os 5 termos ARMA.

```math
e_t = \ln Y_t - \widehat{\ln Y}_{t\mid t-1}, \qquad Q \sim \chi^2_{h-5}
```

```math
JB = \frac{n}{6}\left(S^2 + \frac{(\kappa-3)^2}{4}\right) \sim \chi^2_2 \qquad (S:\ \text{assimetria},\ \kappa:\ \text{curtose})
```

<p align="center"><img src="figures/parte5/ponto13/passo15_regressao_residuos.png" alt="Resíduos do modelo final" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto13/passo15_regressao_acf.png" alt="ACF dos resíduos do modelo final" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto13/passo15_regressao_histograma.png" alt="Histograma dos resíduos do modelo final" width="100%"></p>

📊 Valores: [tabela 85](docs/informacoes_tecnicas.md#tabela-85) · [tabela 86](docs/informacoes_tecnicas.md#tabela-86)

<p align="center"><img src="figures/parte5/ponto13/passo15_piores_dias.png" alt="Os 15 maiores erros do modelo final" width="100%"></p>

📊 Valores: [tabela 87](docs/informacoes_tecnicas.md#tabela-87)

**O modelo final está pronto para a previsão**

O modelo segue para a previsão ex-post sem alterações. Na primeira tabela, o teste de Ljung-Box não rejeita a hipótese nula de ausência de autocorrelação, com valores-p de 0,643 (14 lags) e 0,796 (28 lags), e no gráfico da autocorrelação nenhum lag sai da faixa azul. Não há sinais de informação dos dias anteriores que o modelo tenha deixado por usar, e estes resultados não justificam juntar mais termos à ordem dos erros.

Os intervalos de previsão têm de ser lidos como aproximados. O teste de Jarque-Bera rejeita a normalidade (valor-p < 0,001) e no histograma vê-se uma cauda à esquerda, com dias de muito menos admissões do que o calculado. Na mesma figura, a curva real (linha cheia, estimada a partir dos próprios resíduos) é um pouco mais alta ao centro do que a normal (tracejada) e passa por cima dela nessa cauda. O problema é bem menor do que no SARIMA em logaritmo do ponto 11, onde a estatística era de 705 e agora é de 157,4, mas não desapareceu.

A dispersão também conta para os intervalos. É parecida de ano para ano, mas maior ao fim de semana (desvio padrão de 0,211) do que nos dias úteis (0,177), como se vê na segunda tabela. Um intervalo calculado com um único desvio padrão deve, por isso, ficar um pouco largo de segunda a sexta e um pouco estreito ao sábado e ao domingo. O *bootstrap* do ponto 11 dispensa a normalidade, mas pressupõe variância constante (Pasta 9, slide 8) e não corrige esta diferença.

O erro mais claro do modelo está nas vésperas de Natal e de Ano Novo. Nas 12 que calharam em dia útil no treino, calculou sempre a mais, em média 15,5 admissões. A 24 de dezembro de 2015, por exemplo, houve 20 e o modelo calculou cerca de 45. Estas datas não são feriados nacionais e ficaram fora da coluna, tal como o Carnaval e o Santo António. Seis dos 15 maiores erros do último gráfico são dias destes. Os outros nove, incluindo o maior (10 de novembro de 2014, com 72 admissões e 39 calculadas), não coincidem com nenhuma data especial que tenhamos identificado.

O modelo que passa à previsão tem as admissões em logaritmo, o NO2, a velocidade e a direção do vento do próprio dia, a coluna dos feriados em dia útil e erros SARIMA(1,0,2)(1,1,1) com período 7. Marcar também as vésperas e as tolerâncias de ponto é a melhoria que estes erros sugerem.

#### Passo 16 · Previsão ex-post dos 10 dias

**Porquê:** O teste avalia o modelo escolhido. A variância cresce com o horizonte através dos pesos ψ, e o bootstrap sorteia resíduos do treino em vez de supor normalidade.

```math
\widehat{\ln Y}_{T+h} = \sum_{j}\hat\beta_j Z_{j,T+h} + \hat\beta_F F_{T+h} + \hat\eta_{T+h\mid T}, \qquad \hat Y_{T+h} = \exp\!\left(\widehat{\ln Y}_{T+h} + \frac{\hat\sigma_h^2}{2}\right)
```

```math
\hat\sigma_h^2 = \hat\sigma^2 \sum_{j=0}^{h-1}\psi_j^2, \qquad \text{IC}_{95\%} = \exp\!\left(\widehat{\ln Y}_{T+h} \pm 1{,}96\,\hat\sigma_h\right)
```

```math
\ln Y^{*(i)}_{T+h} = \widehat{\ln Y}_{T+h} + \sum_{j=0}^{h-1}\psi_j\, e^{*(i)}_{T+h-j}, \qquad i = 1,\dots,10\,000
```

📐 Variância da previsão a h dias: [demonstração](docs/provas_matematicas.md#ponto-13-modelo-de-regressão-dinâmica).

**Previsão *ex-post* dos 10 dias.** O modelo não volta a ser estimado. Os 10 dias (22 a 31/12/2016) são previstos de uma só vez a partir de 21/12, sem usar as admissões reais do teste. Por ser *ex-post*, usam-se o NO2 e o vento observados nesses dias (Pasta 11, slide 18), divididos pelo desvio padrão do **treino**. A coluna dos feriados fica a 0, porque o único feriado nacional, 25/12, é um domingo. Como a normalidade dos resíduos é rejeitada, além do intervalo normal calcula-se o intervalo por *bootstrap* dos resíduos (Pasta 9, slide 8).

<p align="center"><img src="figures/parte5/ponto13/passo16_previsoes_regressao.png" alt="Previsões ex-post da regressão dinâmica" width="100%"></p>

📊 Valores: [tabela 88](docs/informacoes_tecnicas.md#tabela-88) · [tabela 89](docs/informacoes_tecnicas.md#tabela-89)

**Resultados no teste.** Nos 10 dias, a regressão dinâmica tem RMSE de 8,73, MAE de 5,96 e MAPE de 15,9%, sem desvio sistemático (erro médio de -0,03). Em cinco dias o erro não passa de 2,1 admissões, mas dois dias somam 80% do erro quadrático: 26/12, segunda-feira de tolerância de ponto (38 admissões, 57,5 previstas), e 31/12, um sábado com muito mais admissões do que o previsto (39, contra 23,8). O intervalo a 95% por *bootstrap* contém 9 das 10 observações (só falha 31/12) e o intervalo normal contém 8.

No mesmo teste, o SARIMA na escala original (RMSE de 6,90) e o Holt-Winters aditivo (7,29) erram menos, o SARIMA em ln (8,48) fica perto, e o naïve sazonal (8,93) e o SARIMA com feriado (8,99) erram um pouco mais. A comparação favorece a regressão, porque usa o NO2 e o vento observados nos próprios dias; numa previsão real, esses valores também teriam de ser previstos. Dez dias, com o Natal e o Ano Novo, são poucos para escolher um método, e o modelo não é alterado por causa destes resultados. A escolha para prever o futuro faz-se no ponto 15, com a validação cruzada.

#### Resumo · As decisões do ponto 13

<p align="center"><img src="figures/parte5/ponto13/resumo_decisao.png" alt="Fluxograma de decisão do ponto 13: a pergunta inicial, as decisões em dois níveis e o desfecho de cada resposta" width="100%"></p>

Lê-se da esquerda para a direita: a pergunta de partida, as decisões em dois níveis e o desfecho de cada resposta.

### 14. Apresente a equação do modelo selecionado em 13.

É uma regressão dinâmica: uma regressão sobre o logaritmo das admissões cujos erros seguem o SARIMA(1,0,2)(1,1,1)₇ do ponto 11.

**Forma geral**

```math
\ln Y_t = \beta_1 \frac{N_t}{s_N} + \beta_2 \frac{V_t}{s_V} + \beta_3 \frac{\sin g_t}{s_S} + \beta_4 \frac{\cos g_t}{s_C} + \beta_5 F_t + \eta_t
```

```math
(1-\varphi_1 B)(1-\Phi_1 B^7)(1-B^7)\,\eta_t = (1-\theta_1 B-\theta_2 B^2)(1-\Theta_1 B^7)\,\varepsilon_t, \qquad \varepsilon_t \sim N(0,\sigma^2)
```

| Símbolo | Significado | Desvio padrão no treino (s) |
| --- | --- | ---: |
| Yₜ | Admissões no dia t | |
| Nₜ | NO2 (µg/m³) | 30,844080 |
| Vₜ | Velocidade média do vento a 10 m (m/s) | 1,832946 |
| gₜ | Direção média do vento (graus); entra pelo seno e pelo cosseno | 0,539391 e 0,672068 |
| Fₜ | 1 num feriado em dia útil não corrigido no ponto 7; 0 nos outros dias | não é dividida |
| ηₜ | Erro da regressão no dia t, que segue o SARIMA | |
| εₜ | Ruído branco, de média 0 e variância σ² | |
| B | Operador de atraso: B yₜ = yₜ₋₁ | |

**Com os valores estimados**

```math
\ln Y_t = 0{,}024089\,\frac{N_t}{30{,}844080} + 0{,}009572\,\frac{V_t}{1{,}832946} + 0{,}005322\,\frac{\sin g_t}{0{,}539391} - 0{,}008377\,\frac{\cos g_t}{0{,}672068} - 0{,}605578\,F_t + \eta_t
```

```math
(1-0{,}986499B)(1-0{,}094098B^7)(1-B^7)\,\eta_t = (1-0{,}817556B-0{,}060043B^2)(1-0{,}942188B^7)\,\varepsilon_t, \qquad \varepsilon_t \sim N(0;\,0{,}034891)
```

**Nas unidades originais** (cada coeficiente a dividir pelo seu desvio padrão)

```math
\ln Y_t = 0{,}000781\,N_t + 0{,}005222\,V_t + 0{,}009866\,\sin g_t - 0{,}012464\,\cos g_t - 0{,}605578\,F_t + \eta_t
```

**Os erros na forma recursiva** (produtos desenvolvidos)

```math
\begin{aligned}
\eta_t ={}& 0{,}986\,\eta_{t-1} + 1{,}094\,\eta_{t-7} - 1{,}079\,\eta_{t-8} - 0{,}094\,\eta_{t-14} + 0{,}093\,\eta_{t-15} \\
& + \varepsilon_t - 0{,}818\,\varepsilon_{t-1} - 0{,}060\,\varepsilon_{t-2} - 0{,}942\,\varepsilon_{t-7} + 0{,}770\,\varepsilon_{t-8} + 0{,}057\,\varepsilon_{t-9}
\end{aligned}
```

**Para obter admissões** (média da lognormal, como no ponto 11)

```math
\hat Y_{T+h} = \exp\!\left(\widehat{\ln Y}_{T+h} + \frac{\hat\sigma_h^2}{2}\right)
```

$\hat\sigma_h^2$ é a variância da previsão a $h$ dias (passo 16 do ponto 13). A um dia, é o $\sigma^2 = 0{,}034891$ da equação.

**Leitura dos coeficientes**, com o resto igual, em percentagem das admissões: 100 (e^β − 1).

| Alteração | Efeito nas admissões |
| --- | ---: |
| Feriado em dia útil | -45,4% |
| Mais 10 µg/m³ de NO2 | +0,78% |
| Mais 1 m/s de vento | +0,52% |

A direção do vento não se lê num só número: o seno e o cosseno juntos dão um efeito entre −1,6% e +1,6% nas admissões, o mais alto com a direção a cerca de 142° e o mais baixo a cerca de 322°.

Os sinais dos termos MA seguem o Formulário. O `statsmodels` mostra-os com o sinal contrário, e é assim que aparecem na equação do ponto 11. O modelo não tem constante.

📐 Fórmula [F21](docs/formulas.md#f21-modelo-de-regressão-dinâmica-selecionado): Modelo de regressão dinâmica selecionado.

**Coeficientes estimados**, com o erro padrão e o z de cada um (na convenção do `statsmodels`):

📊 Valores: [tabela 90](docs/informacoes_tecnicas.md#tabela-90)

### 15. Como conclusão deste trabalho, apresente, fundamentadamente, o modelo que recomenda seja utilizado para prever o número de admissões para 10 dias. Pode ainda apresentar ideias ou sugestões para melhorar as previsões obtidas.

Para recomendar um modelo não basta o teste de 2016, que é uma única janela de dez dias. É preciso medir o erro em muitas janelas e usar só informação que se conhece na origem da previsão. Por isso, comparam-se na validação cruzada, com as 258 origens do ponto 12, os métodos das partes 3 e 4, a regressão do ponto 13 (*ex-post* e *ex-ante*) e uma regressão só com variáveis de calendário.

📐 Fórmulas [F19](docs/formulas.md#f19-harmónicos-de-fourier-ciclo-anual), [F22](docs/formulas.md#f22-previsão-ex-ante-das-variáveis-climatologia) e [F23](docs/formulas.md#f23-modelo-só-com-o-calendário).

#### Uma alternativa que não precisa de prever o ar nem o tempo

O modelo da Q13 é *ex-post*: usa o NO2 e o vento observados. Para recomendar um modelo para os próximos 10 dias, comparámo-lo com uma regressão só com variáveis de calendário, que se conhecem com antecedência. As variáveis e o número de harmónicos são escolhidos pelo AICc, só com o treino.

📊 Valores: [tabela 91](docs/informacoes_tecnicas.md#tabela-91) · [tabela 92](docs/informacoes_tecnicas.md#tabela-92)

#### Validação cruzada com as 258 origens do ponto 12

Um teste de 10 dias não chega para recomendar um modelo. Cada regressão é reestimada em cada origem e prevê os 10 dias seguintes. A versão *ex-ante* do modelo da Q13 usa o NO2 e o vento previstos pela climatologia: a média dos dias a ±7 dias do mesmo dia do ano, até à origem.

<p align="center"><img src="figures/parte5/ponto15/rmse_horizonte.png" alt="RMSE por horizonte na validação cruzada" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto15/rmse_ao_longo.png" alt="RMSE por origem ao longo do tempo" width="100%"></p>

📊 Valores: [tabela 93](docs/informacoes_tecnicas.md#tabela-93) · [tabela 94](docs/informacoes_tecnicas.md#tabela-94) · [tabela 95](docs/informacoes_tecnicas.md#tabela-95) · [tabela 96](docs/informacoes_tecnicas.md#tabela-96)

#### Validação cruzada e teste lado a lado

<p align="center"><img src="figures/parte5/ponto15/comparacao_modelos.png" alt="RMSE na validação cruzada e no teste" width="100%"></p>

📊 Valores: [tabela 97](docs/informacoes_tecnicas.md#tabela-97)

#### O modelo só com o calendário: coeficientes e diagnóstico

📊 Valores: [tabela 98](docs/informacoes_tecnicas.md#tabela-98) · [tabela 99](docs/informacoes_tecnicas.md#tabela-99)

**Modelo recomendado: regressão dinâmica só com calendário.** Para prever as admissões dos próximos 10 dias, recomendamos uma regressão sobre ln(Yt) com variáveis de calendário e ciclo anual, com erros SARIMA(1,0,2)(1,1,1)₇:

```math
\ln Y_t = -0{,}724\,F_t - 0{,}580\,D_t - 0{,}116\,E_t - 0{,}079\,A_t + H_t + \eta_t
```

```math
\begin{aligned}
H_t ={}& 0{,}088\sin(\omega d_t) + 0{,}169\cos(\omega d_t) + 0{,}018\sin(2\omega d_t) + 0{,}040\cos(2\omega d_t)\\
&+ 0{,}025\sin(3\omega d_t) - 0{,}018\cos(3\omega d_t) + 0{,}012\sin(4\omega d_t) + 0{,}023\cos(4\omega d_t)
\end{aligned}
```

```math
(1-0{,}970B)(1-0{,}054B^7)(1-B^7)\,\eta_t = (1-0{,}832B-0{,}066B^2)(1-0{,}933B^7)\,\varepsilon_t, \qquad \varepsilon_t \sim N(0;\,0{,}0332)
```

$F_t$: feriado em dia útil (nacional, 13 de junho ou Carnaval); $D_t$: 24 ou 31 de dezembro em dia útil; $E_t$: véspera de feriado em dia útil; $A_t$: dia útil de agosto; $d_t$: dias desde 01/01/2009; $\omega = 2\pi/365{,}25$. Este modelo usa a série sem a correção de outliers do ponto 7, porque o calendário explica esses dias.

**Fundamentação.**

1. **Menor erro.** Na validação cruzada tem RMSE de 5,99, MAE de 4,53 e MAPE de 15,5%, os menores dos modelos comparados. Face ao melhor das partes 3 e 4, o SARIMA com feriado (6,23), o RMSE desce 3,8% e o modelo é melhor em 56% das origens (Wilcoxon, valor-p = 0,006). Face à regressão do ponto 13 (6,57), é melhor em 57% das origens (valor-p < 0,001).
2. **Não precisa de prever o ar nem o tempo.** Todas as variáveis se conhecem para qualquer data futura. A previsão *ex-post* do ponto 13 usa valores que, na prática, ainda não existem. Na versão *ex-ante*, com a climatologia, o RMSE é 6,61, quase igual ao *ex-post*: a 10 dias, conhecer o NO2 e o vento observados acrescenta muito pouco.
3. **Feriados.** Nas 58 janelas com feriado em dia útil, o RMSE médio é 5,47, contra 6,10 do SARIMA com feriado e 7,34 da regressão do ponto 13.
4. **Diagnóstico.** Os resíduos não têm autocorrelação (Ljung-Box com 14, 21 e 28 lags: valores-p de 0,76, 0,92 e 0,84). A normalidade é rejeitada, por isso os intervalos são aproximados.
5. **Interpretável.** Um feriado em dia útil reduz as admissões em cerca de 52%, o 24 ou 31 de dezembro em 44%, a véspera de feriado em 11% e um dia útil de agosto em 8%. O ciclo anual vai de -20% (21 de agosto) a +30% (22 de janeiro).

O modelo do ponto 13 responde ao que o enunciado pede (uma previsão *ex-post* com as variáveis da base). Para prever o futuro, preferimos o do calendário.

**Como usar.** Reestimar com todos os dados disponíveis, construir as variáveis de calendário dos 10 dias seguintes e prever $\hat Y_{T+h} = \exp(\widehat{\ln Y}_{T+h} + \hat\sigma_h^2/2)$, com o intervalo a 95% $\exp(\widehat{\ln Y}_{T+h} \pm 1{,}96\,\hat\sigma_h)$.

**Limitação.** No teste de 2016 é, dos modelos comparados, o que tem maior erro (RMSE de 9,82, contra 6,90 a 8,99 nos outros), sobretudo por causa de 26/12 (tolerância de ponto) e de 31/12. Uma só janela no Natal não chega para escolher um método: nas 258 janelas da validação cruzada este modelo é o melhor e, na média das seis janelas de 22 a 31 de dezembro (2011 a 2016), também (7,53, contra 9,30 a 12,62 nos métodos das partes 3 e 4 e 9,74 na regressão do ponto 13).

**Sugestões para melhorar as previsões.**

- Juntar ao calendário as tolerâncias de ponto e as pontes anunciadas (como 26/12/2016), que se conhecem com antecedência. Não o fizemos para não usar o teste na construção do modelo.
- Na regressão do ponto 13, marcar também os feriados que o ponto 7 corrigiu (estimando-a com a série sem essa correção) e as vésperas de Natal e de Ano Novo. A coluna atual não marca esses feriados, e nas janelas da validação cruzada com feriado o RMSE sobe para 7,34, contra 5,79 nas outras.
- Usar informação epidemiológica (vigilância da gripe e de outros vírus respiratórios, surtos) e avisos de calor ou frio extremos, que podem ter efeitos não lineares que a temperatura média não capta.
- Experimentar modelos para contagens (Poisson ou binomial negativa com componente autorregressiva) e combinar as previsões de vários modelos.
- Dar aos intervalos de previsão uma variância maior ao fim de semana (na regressão do ponto 13, o desvio padrão dos resíduos é 0,211 ao fim de semana e 0,177 nos dias úteis).
- Reestimar o modelo todas as semanas e vigiar os erros, porque o nível da série muda ao longo dos anos.

## Conclusão

O Holt-Winters aditivo e o SARIMA em ln têm praticamente o mesmo erro na validação cruzada (RMSE de 7,11 e 7,09), e a diferença não é significativa. A variável de feriado baixa o RMSE para 6,23. Na 5ª parte, a regressão dinâmica com o NO2, o vento e os feriados (ponto 13) tem RMSE de 6,57 *ex-post* e 6,61 *ex-ante*, e a regressão só com calendário desce para 5,99.

O modelo recomendado para prever 10 dias é a **regressão dinâmica só com calendário** (feriados, 24 e 31 de dezembro, vésperas, agosto e ciclo anual) com erros SARIMA(1,0,2)(1,1,1)₇. Tem o menor erro na validação cruzada e só usa variáveis conhecidas com antecedência. No teste de 2016 essa vantagem não aparece (RMSE de 9,82, contra 7,29 do Holt-Winters), sobretudo por causa de 26/12 (tolerância de ponto) e de 31/12.

<p align="center"><img src="figures/parte5/ponto15/conclusao_fluxograma.png" alt="Fluxograma da conclusão: do ponto de partida à regressão só com calendário, o modelo recomendado" width="100%"></p>

<p align="center"><img src="figures/parte5/ponto15/conclusao_arvore.png" alt="Árvore de conclusão completa: modelos da série em cima e regressão dinâmica em baixo, até ao modelo recomendado" width="100%"></p>

📊 Valores: [tabela 100](docs/informacoes_tecnicas.md#tabela-100) · [tabela 101](docs/informacoes_tecnicas.md#tabela-101)

## Referências

1. [Martins, A. A.](https://www.isel.pt/docentes/ana-alexandra-antunes-figueiredo-martins) (2026). *Métodos de Previsão*: enunciado, dados e materiais das aulas. ISEL. [Enunciado](docs/tp3/tp3_enunciado.pdf) · [Dados](data/dados_mp_202627.xlsx)
2. Hyndman, R. J. e Athanasopoulos, G. (2021). *Forecasting: Principles and Practice* (3.ª ed.). OTexts, Melbourne. <https://otexts.com/fpp3/>
3. Box, G. E. P., Jenkins, G. M., Reinsel, G. C. e Ljung, G. M. (2015). *Time Series Analysis: Forecasting and Control* (5.ª ed.). Wiley.
4. Cleveland, R. B., Cleveland, W. S., McRae, J. E. e Terpenning, I. (1990). STL: A seasonal-trend decomposition procedure based on loess. *Journal of Official Statistics*, 6(1), 3–73.
5. Seabold, S. e Perktold, J. (2010). Statsmodels: Econometric and statistical modeling with Python. *Proceedings of the 9th Python in Science Conference*, 92–96. <https://doi.org/10.25080/Majora-92bf1922-011>

## Licença

O código, os textos, as figuras e os relatórios deste projeto estão sob a [licença MIT](LICENSE): podem ser usados, modificados e distribuídos, incluindo para fins comerciais, desde que se mantenha o aviso de direitos de autor.

A licença MIT não abrange o material de terceiros incluído no repositório, que pertence aos respetivos titulares:

- **Dados** ([`data/dados_mp_202627.xlsx`](data/dados_mp_202627.xlsx)), fornecidos para o trabalho pela unidade curricular de Métodos de Previsão, incluindo os excertos mostrados nos notebooks, nos relatórios e nos documentos.
- **Enunciados** ([TP1](docs/tp1/tp1_enunciado.pdf), [TP2](docs/tp2/tp2_enunciado.pdf), [TP3](docs/tp3/tp3_enunciado.pdf) e a transcrição em [`docs/enunciados.md`](docs/enunciados.md)), incluindo as perguntas citadas noutros documentos.
- **Logótipo do ISEL** ([`docs/logo/logo_isel.png`](docs/logo/logo_isel.png) e [`docs/logo/logo_isel_compacto.png`](docs/logo/logo_isel_compacto.png)), também onde aparece noutros documentos.

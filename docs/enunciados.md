# Enunciados

Métodos de Previsão, ISEL. O texto segue os PDF originais.

| Trabalho | Pontos | Entrega | PDF |
| --- | --- | --- | --- |
| [TP1](#tp1) | 1 a 10 | 02/11/2026 | [tp1_enunciado.pdf](tp1/tp1_enunciado.pdf) |
| [TP2](#tp2) | 1 a 12 | 11/12/2026 | [tp2_enunciado.pdf](tp2/tp2_enunciado.pdf) |
| [TP3](#tp3) | 1 a 15 | 30/12/2026 | [tp3_enunciado.pdf](tp3/tp3_enunciado.pdf) |

Cada trabalho inclui os pontos do anterior e acrescenta novos. Os cabeçalhos de dois PDF têm gralhas: o do TP1 indica "2025/2026, 09 de janeiro 2026" e o do TP3 indica "2ª parte".

## Contexto comum

Os dados estão em [`data/dados_mp_202627.xlsx`](../data/dados_mp_202627.xlsx): número de admissões em seis unidades hospitalares de uma cidade, com variáveis meteorológicas e de poluição (descritas na folha `variaveis`). Cada grupo considera os dados de apenas um hospital.

As respostas são dadas em R ou Python, com justificação de todas as respostas e procedimentos, num ficheiro notebook (R Markdown ou Jupyter) com o número e o nome dos alunos no cabeçalho. O ficheiro e o respetivo PDF são submetidos no moodle.

## TP1

### 1ª Parte - Pré-processamento dos dados

1. Caso seja necessário efetue transformações/correções nos dados iniciais.
2. Verifique se existem dados omissos e, em caso afirmativo, preencha os valores em falta.

### 2ª Parte - Análise e caracterização da série alvo

3. Efetue uma análise descritiva dos dados, comentado todos os valores e gráficos apresentados. Indique e caracterize a presença de outliers nos dados.
4. Obtenha o cronograma e o correlograma da série e a partir destes gráficos, caracterize, justificando, a série no que diz respeito à tendência, sazonalidade e variância.
5. A séries é estacionária? Justifique.
6. Apresente os resultados dos métodos de decomposição clássica e STL. Comente os resultados obtidos.
7. A partir dos resultados obtidos em 6., reavalie a existência de outliers na série.

### 3ª Parte - Previsão do número de admissões

Comece por dividir os dados: considere para teste os últimos dez dias, entre 22/12/2016 e 31/12/2016, inclusive. As restantes observações constituem a série de treino.

8. Utilize um (ou mais) método(s) simples de previsão que considere adequado(s) para efetuar previsões para o conjunto de teste.
9. Utilize um (ou mais) método(s) de alisamento exponencial que considere adequado(s) para efetuar previsões para o conjunto de teste.
10. Dos métodos considerados em 8. e 9., selecione aquele para o qual obteve melhores resultados de previsão.

## TP2

Pontos 1 a 10 do [TP1](#tp1), mais:

### 4ª Parte - Previsão utilizando modelos ARIMA ou SARIMA

Deve continuar a considerar a divisão dos dados realizada na 3ª parte.

11. Utilize um modelo ARIMA ou SARIMA para obter previsões para o conjunto de teste. Explique detalhadamente a escolha do modelo utilizado.
12. Utilizando validação cruzada compare os métodos de previsão selecionado em 10. e em 11.

## TP3

Pontos 1 a 12 do [TP2](#tp2), mais:

### 5ª Parte - Previsão utilizando modelos de regressão dinâmica

O objetivo é obter um modelo que permita obter melhores previsões do que o modelo já obtido anteriormente na segunda e na terceira parte do trabalho. Deve continuar a considerar a divisão dos dados realizada na 3ª parte.

13. Utilizando um modelo de regressão dinâmica obtenha um modelo para prever *ex-post* o número de admissões. Utilize como possíveis variáveis explicativas as restantes variáveis da base de dados.
14. Apresente a equação do modelo selecionado em 13.
15. Como conclusão deste trabalho, apresente, fundamentadamente, o modelo que recomenda seja utilizado para prever o número de admissões para 10 dias. Pode ainda apresentar ideias ou sugestões para melhorar as previsões obtidas.

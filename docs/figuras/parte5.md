# Figuras · 5ª Parte - Modelos de regressão dinâmica

[← 4ª Parte](parte4.md) · [Índice das figuras](README.md)

- [Ponto 13. Modelo de regressão dinâmica](#ponto-13-modelo-de-regressão-dinâmica)
- [Ponto 14. Equação do modelo](#ponto-14-equação-do-modelo)
- [Ponto 15. Modelo recomendado](#ponto-15-modelo-recomendado)

## Ponto 13. Modelo de regressão dinâmica

<p align="center"><img src="../../figures/parte5/ponto13/resumo_fluxograma.png" alt="Fluxograma do ponto 13, da esquerda para a direita: os 16 passos e, por cima e por baixo, o que foi testado e ficou de fora" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/resumo_fluxograma_linha.png" alt="O mesmo percurso do ponto 13 numa só linha" width="90%"></p>

### Passo 1 · Observar as variáveis ao longo do tempo

<p align="center"><img src="../../figures/parte5/ponto13/passo01_variaveis_admissoes.png" alt="Admissões diárias no treino" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo01_variaveis_no2.png" alt="NO2 no treino" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo01_variaveis_pm10.png" alt="PM10 no treino" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo01_variaveis_pm25.png" alt="PM2.5 no treino" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo01_variaveis_temp_minima.png" alt="Temperatura mínima no treino" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo01_variaveis_temp_media.png" alt="Temperatura média no treino" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo01_variaveis_temp_maxima.png" alt="Temperatura máxima no treino" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo01_variaveis_humidade.png" alt="Humidade relativa no treino" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo01_variaveis_pressao.png" alt="Pressão à superfície no treino" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo01_variaveis_vento_velocidade.png" alt="Velocidade do vento no treino" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo01_variaveis_vento_direcao.png" alt="Direção do vento no treino" width="90%"></p>

### Passo 2 · Medir a ligação às admissões

<p align="center"><img src="../../figures/parte5/ponto13/passo02_correlacoes.png" alt="Matriz de correlações no treino" width="90%"></p>

### Passo 4 · Separar o efeito do dia da semana e da época do ano

<p align="center"><img src="../../figures/parte5/ponto13/passo04_admissoes_semana.png" alt="Admissões médias por dia da semana" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo04_admissoes_mes.png" alt="Admissões médias por mês" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo04_no2_semana.png" alt="NO2 médio por dia da semana" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo04_no2_mes.png" alt="NO2 médio por mês" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo04_no2_baixo_alto.png" alt="Admissões em dias de NO2 baixo e alto" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo04_correlacao_antes_depois.png" alt="Correlações antes e depois de retirar o ano, o mês e o dia da semana" width="90%"></p>

### Passo 5 · Verificar a estacionariedade

<p align="center"><img src="../../figures/parte5/ponto13/passo05_no2_serie.png" alt="NO2 ao longo do tempo" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo05_no2_acf.png" alt="Autocorrelação do NO2" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo05_no2_dif7_serie.png" alt="NO2 com diferença de 7 dias" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo05_no2_dif7_acf.png" alt="Autocorrelação do NO2 com diferença de 7 dias" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo05_variaveis_fluxo.png" alt="Fluxograma das variáveis: as três que saem por repetição e as sete que vão ao modelo, com o porquê de cada decisão" width="90%"></p>

### Passo 6 · Regressão linear simples

<p align="center"><img src="../../figures/parte5/ponto13/passo06_regressao_semana.png" alt="Admissões observadas e calculadas pela regressão, por dia da semana" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo06_mqo_residuos.png" alt="Resíduos da regressão linear" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo06_mqo_acf.png" alt="ACF dos resíduos da regressão linear" width="90%"></p>

### Passo 7 · Juntar o SARIMA do ponto 11

<p align="center"><img src="../../figures/parte5/ponto13/passo07_sarima_semana.png" alt="Admissões observadas e calculadas pelos dois modelos, por dia da semana" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo07_dia_a_dia.png" alt="Os dois modelos dia a dia, no fim de 2016" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo07_acf_so_regressao.png" alt="ACF dos resíduos, só a regressão" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo07_acf_com_sarima.png" alt="ACF dos resíduos, regressão com o SARIMA" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo07_arvore_sarima.png" alt="Árvore de seleção: da regressão linear e do SARIMA à regressão com o SARIMA" width="90%"></p>

### Passo 8 · Medir o que acrescentam a poluição e a meteorologia

<p align="center"><img src="../../figures/parte5/ponto13/passo08_erro_por_mes.png" alt="Erro médio absoluto por mês, sem e com as variáveis" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo08_dia_a_dia_variaveis.png" alt="SARIMA sem e com as variáveis, dia a dia" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo08_mudanca_variaveis.png" alt="Quanto as variáveis mudam o valor calculado" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo08_erro_sarima.png" alt="Erro do SARIMA sozinho" width="90%"></p>

### Passo 9 · Testar os lags de 1 a 3 dias

<p align="center"><img src="../../figures/parte5/ponto13/passo09_lags_aicc.png" alt="AICc com lags de 1 a 3 dias" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo09_lags_erro.png" alt="Erro médio com lags de 1 a 3 dias" width="90%"></p>

### Passo 10 · Retirar variáveis uma a uma

<p align="center"><img src="../../figures/parte5/ponto13/passo10_arvore_variaveis.png" alt="Árvore de seleção: as variáveis que saem, uma de cada vez" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo10_sem_cada_variavel.png" alt="Subida do AICc ao retirar cada variável" width="90%"></p>

### Passo 11 · Confirmar a ordem dos erros

<p align="center"><img src="../../figures/parte5/ponto13/passo11_arvore_ordens.png" alt="Árvore de seleção: a ordem dos erros e as ordens vizinhas" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo11_ordens.png" alt="AICc por ordem dos erros" width="90%"></p>

### Passo 12 · Marcar os feriados

<p align="center"><img src="../../figures/parte5/ponto13/passo12_feriados.png" alt="Erro por tipo de dia, sem e com a coluna de feriados" width="90%"></p>

### Passo 13 · Voltar a avaliar as variáveis

<p align="center"><img src="../../figures/parte5/ponto13/passo13_humidade.png" alt="Subida do AICc ao retirar cada variável, já com os feriados" width="90%"></p>

### Passo 14 · Testar um lag de cada vez, de 1 a 7 dias

<p align="center"><img src="../../figures/parte5/ponto13/passo14_lags_um_a_um.png" alt="AICc ao juntar cada variável com um lag de 1 a 7 dias" width="90%"></p>

### Passo 15 · Diagnóstico dos resíduos e maiores erros

<p align="center"><img src="../../figures/parte5/ponto13/passo15_regressao_residuos.png" alt="Resíduos do modelo final" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo15_regressao_acf.png" alt="ACF dos resíduos do modelo final" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo15_regressao_histograma.png" alt="Histograma dos resíduos do modelo final" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto13/passo15_piores_dias.png" alt="Os 15 maiores erros do modelo final" width="90%"></p>

### Passo 16 · Previsão ex-post dos 10 dias

<p align="center"><img src="../../figures/parte5/ponto13/passo16_previsoes_regressao.png" alt="Previsões ex-post da regressão dinâmica" width="90%"></p>

### Resumo · As decisões do ponto 13

<p align="center"><img src="../../figures/parte5/ponto13/resumo_decisao.png" alt="Fluxograma de decisão do ponto 13: a pergunta inicial, as decisões em dois níveis e o desfecho de cada resposta" width="90%"></p>

## Ponto 14. Equação do modelo

Sem figuras neste ponto; a equação está no [relatório](../../README.md#14-apresente-a-equação-do-modelo-selecionado-em-13).

## Ponto 15. Modelo recomendado

<p align="center"><img src="../../figures/parte5/ponto15/rmse_horizonte.png" alt="RMSE por horizonte na validação cruzada" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto15/rmse_ao_longo.png" alt="RMSE por origem ao longo do tempo" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto15/comparacao_modelos.png" alt="RMSE na validação cruzada e no teste" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto15/conclusao_fluxograma.png" alt="Fluxograma da conclusão: do ponto de partida à regressão só com calendário, o modelo recomendado" width="90%"></p>

<p align="center"><img src="../../figures/parte5/ponto15/conclusao_arvore.png" alt="Árvore de conclusão completa: modelos da série em cima e regressão dinâmica em baixo, até ao modelo recomendado" width="100%"></p>

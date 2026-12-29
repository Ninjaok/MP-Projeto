# Cálculos

Contas com os dados que dão os resultados do [relatório](../README.md). Fórmulas em [`formulas.md`](formulas.md) e demonstrações em [`provas_matematicas.md`](provas_matematicas.md).

## Índice

- [1ª Parte - Pré-processamento dos dados](#1ª-parte---pré-processamento-dos-dados)
  - [Ponto 1. Transformações e correções](#ponto-1-transformações-e-correções)
  - [Ponto 2. Dados omissos](#ponto-2-dados-omissos)
- [2ª Parte - Análise e caracterização da série alvo](#2ª-parte---análise-e-caracterização-da-série-alvo)
  - [Ponto 3. Análise descritiva e outliers](#ponto-3-análise-descritiva-e-outliers)
  - [Ponto 4. Cronograma e correlograma](#ponto-4-cronograma-e-correlograma)
  - [Ponto 5. Estacionariedade](#ponto-5-estacionariedade)
  - [Ponto 6. Decomposição clássica e STL](#ponto-6-decomposição-clássica-e-stl)
  - [Ponto 7. Outliers reavaliados](#ponto-7-outliers-reavaliados)
- [3ª Parte - Previsão do número de admissões](#3ª-parte---previsão-do-número-de-admissões)
  - [Ponto 8. Métodos simples](#ponto-8-métodos-simples)
  - [Ponto 9. Alisamento exponencial](#ponto-9-alisamento-exponencial)
  - [Ponto 10. Método selecionado](#ponto-10-método-selecionado)
- [4ª Parte - Modelos ARIMA ou SARIMA](#4ª-parte---modelos-arima-ou-sarima)
  - [Ponto 11. Modelo ARIMA ou SARIMA](#ponto-11-modelo-arima-ou-sarima)
  - [Ponto 12. Validação cruzada](#ponto-12-validação-cruzada)
- [5ª Parte - Previsão utilizando modelos de regressão dinâmica](#5ª-parte---previsão-utilizando-modelos-de-regressão-dinâmica)
  - [Ponto 13. Modelo de regressão dinâmica](#ponto-13-modelo-de-regressão-dinâmica)
  - [Ponto 14. Equação do modelo](#ponto-14-equação-do-modelo)
  - [Ponto 15. Modelo recomendado](#ponto-15-modelo-recomendado)

## 1ª Parte - Pré-processamento dos dados

### Ponto 1. Transformações e correções

**Temperaturas trocadas**

Numa série de temperaturas diárias tem de ser mínima ≤ média ≤ máxima. Nos dados lidos, "média" < "mínima" em **2922 de 2922** dias, logo a hipótese de que as colunas estão corretas é falsa.

Se os nomes estiverem trocados, a verdadeira média deve ficar perto do ponto médio (mínima + máxima)/2. A distância média a esse ponto é −4,43 °C sem a troca e −0,32 °C com a troca. Isto apoia a troca, mas não a prova: a causa deve ser confirmada com quem forneceu os dados.

**Partículas**

Fórmula [F01](formulas.md#f01-interpolação-linear).

O PM2.5 está contido no PM10, logo PM2.5 ≤ PM10. A condição falha em 13 dias. Nesses 13 dias, os dois valores são substituídos por interpolação linear entre os dias válidos vizinhos.

### Ponto 2. Dados omissos

Entre 2009 e 2016 há seis anos de 365 dias e dois de 366 (2012 e 2016):

```math
6 \times 365 + 2 \times 366 = 2922
```

O ficheiro tem 2922 linhas sem datas repetidas, logo não falta nenhum dia. Os únicos valores omissos são os 13 pares marcados no ponto 1.

## 2ª Parte - Análise e caracterização da série alvo

### Ponto 3. Análise descritiva e outliers

**Estatísticas das admissões**

Fórmula [F02](formulas.md#f02-média-variância-e-coeficiente-de-variação).

Com $n = 2922$ e $\sum y_t = 101068$:

```math
\bar y = \frac{101068}{2922} = 34{,}589, \qquad s^2 = \frac{\sum (y_t-\bar y)^2}{n-1} = \frac{496537{,}5}{2921} = 169{,}99, \qquad s = 13{,}038
```

O coeficiente de variação é $s/\bar y = 0{,}377$. A mediana é 35.

**Limites dos outliers**

Fórmula [F03](formulas.md#f03-regra-dos-outliers).

Com $Q_1 = 23$ e $Q_3 = 45$, a amplitude interquartil é $IQ = 22$ e os limites são

```math
[\,Q_1 - 1{,}5\,IQ,\; Q_3 + 1{,}5\,IQ\,] = [-10,\; 78]
```

Todos os valores estão entre 9 e 76, por isso a série original não tem outliers.

### Ponto 4. Cronograma e correlograma

**Autocorrelação**

Fórmula [F04](formulas.md#f04-autocorrelação).

| k | Numerador | r |
| ---: | ---: | ---: |
| 1 | 211 287,8 | 0,426 |
| 7 | 372 903,0 | 0,751 |

O valor alto em $k = 7$ é a sazonalidade semanal.

### Ponto 5. Estacionariedade

A autocorrelação nos múltiplos de 7 decai muito devagar ($r_7 = 0{,}75$ e $r_{49} = 0{,}61$). No treino, o ADF rejeita a raiz unitária (valores-p de 0,036 e 0,005), mas o KPSS rejeita a estacionariedade (2,06, acima do valor crítico de 1%, 0,739). A série não é estacionária por causa da sazonalidade e da quebra de nível de 2013-2014.

### Ponto 6. Decomposição clássica e STL

**Decomposição clássica**

Fórmula [F05](formulas.md#f05-decomposição-aditiva). Efeito de cada dia da semana:

| | seg | ter | qua | qui | sex | sáb | dom |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $\hat S$ | 6,98 | 7,77 | 4,93 | 4,40 | 3,68 | −14,50 | −13,26 |

**Exemplo: 09/02/2016, terça-feira.** Os sete dias centrados são 27, 23, 58, **14**, 52, 39 e 44:

```math
\hat T = \frac{257}{7} = 36{,}71, \qquad \hat R = 14 - 36{,}71 - 7{,}77 = -30{,}48
```

É o maior resíduo negativo e um dia de Carnaval.

### Ponto 7. Outliers reavaliados

| Decomposição | Limite inferior | Limite superior | Abaixo | Acima |
| --- | ---: | ---: | ---: | ---: |
| Clássica | −16,2 | 16,3 | 41 | 19 |
| STL | −16,4 | 16,5 | 43 | 19 |

São 60 outliers na clássica e 62 na STL. Os três métodos (com a MSTL) concordam em 24 dias: 18 abaixo do esperado e 6 acima.

## 3ª Parte - Previsão do número de admissões

### Ponto 8. Métodos simples

**Erros do naïve sazonal no teste**

Fórmula [F08](formulas.md#f08-métricas-de-erro).

| Dia | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Observado | 53 | 45 | 29 | 32 | 38 | 57 | 55 | 50 | 53 | 39 |
| Previsto | 57 | 51 | 20 | 32 | 49 | 54 | 66 | 57 | 51 | 20 |
| Erro | −4 | −6 | 9 | 0 | −11 | 3 | −11 | −7 | 2 | 19 |

```math
ME = -0{,}6, \quad RMSE = \sqrt{\tfrac{798}{10}} = 8{,}933, \quad MAE = 7{,}2, \quad MAPE = 17{,}26\%
```

**Intervalo do naïve sazonal e deriva**

Com $\hat\sigma = 8{,}62$, a amplitude a 95% é $2 \cdot 1{,}96 \cdot 8{,}62 = 33{,}8$ para $h \le 7$ e $33{,}8\sqrt2 = 47{,}8$ para $h \ge 8$. A deriva é $(66-30)/2911 = 0{,}0124$ por dia.

### Ponto 9. Alisamento exponencial

**Parâmetros do Holt-Winters**

Fórmulas [F10](formulas.md#f10-holt-winters-aditivo) e [F11](formulas.md#f11-previsão-de-holt-winters). Minimizando a soma dos quadrados dos erros no treino: $\alpha = 0{,}124$, $\beta^* = 0{,}000$ e $\gamma = 0{,}081$.

### Ponto 10. Método selecionado

No teste, o Holt-Winters aditivo tem RMSE de 7,293 e o naïve sazonal 8,933:

```math
\frac{8{,}933 - 7{,}293}{8{,}933} = 18{,}4\%
```

Nos resíduos, $Q = 74{,}5$ (valor-p 1,7 × 10⁻¹¹) e $JB = 284{,}6$: não são ruído branco.

## 4ª Parte - Modelos ARIMA ou SARIMA

### Ponto 11. Modelo ARIMA ou SARIMA

**Diferenciação**

Com $\nabla_7$ o desvio padrão desce de 12,91 para 8,62; uma segunda diferença sobe-o para 11,06.

**SARIMA na forma recursiva**

Fórmula [F14](formulas.md#f14-modelo-sarima102111₇).

```math
(1-\varphi B)(1-\Phi B^7)(1-B^7)\ln Y_t = (1+\theta_1 B+\theta_2 B^2)(1+\Theta B^7)\,\varepsilon_t
```

Desenvolvendo os produtos, com $z_t = \ln Y_t$:

```math
\begin{aligned}
z_t ={}& \varphi z_{t-1} + (1+\Phi)z_{t-7} - \varphi(1+\Phi)z_{t-8} - \Phi z_{t-14} + \varphi\Phi z_{t-15}\\
&+ \varepsilon_t + \theta_1\varepsilon_{t-1} + \theta_2\varepsilon_{t-2} + \Theta\varepsilon_{t-7} + \theta_1\Theta\varepsilon_{t-8} + \theta_2\Theta\varepsilon_{t-9}
\end{aligned}
```

Com os valores estimados:

```math
\begin{aligned}
z_t ={}& 0{,}986 z_{t-1} + 1{,}124 z_{t-7} - 1{,}108 z_{t-8} - 0{,}124 z_{t-14} + 0{,}122 z_{t-15}\\
&+ \varepsilon_t - 0{,}771\varepsilon_{t-1} - 0{,}111\varepsilon_{t-2} - 0{,}948\varepsilon_{t-7} + 0{,}731\varepsilon_{t-8} + 0{,}105\varepsilon_{t-9}
\end{aligned}
```

**Comparação de AIC**

O SARIMA em ln tem AICc corrigido de 19 205,01, contra 19 347,11 na escala original: 142 pontos abaixo. A correção das previsões, $e^{\sigma_h^2/2}$, com $\sigma_h$ entre 0,205 e 0,225, sobe-as entre 2,1% e 2,6%.

**Efeito dos feriados**

Fórmula [F17](formulas.md#f17-regressão-com-erros-sarima).

No modelo $\ln Y_t = \beta F_t + \eta_t$, com $F_t \in \{0, 1\}$, para o mesmo $\eta_t$:

```math
\frac{Y_t(F=1)}{Y_t(F=0)} = e^{\beta} = e^{-0{,}693} = 0{,}500
```

Num feriado em dia útil, as admissões ficam em metade.

**Diagnóstico dos resíduos**

Fórmula [F12](formulas.md#f12-testes-de-ljung-box-e-jarque-bera).

$Q$ compara-se com um qui-quadrado de $L$ menos o número de parâmetros; $JB$ com um qui-quadrado de 2 graus de liberdade.

| Modelo | Ljung-Box (L = 14) | Jarque-Bera | Conclusão |
| --- | --- | ---: | --- |
| Holt-Winters aditivo | Q = 74,5; valor-p 1,7 × 10⁻¹¹ | 284,6 | Há autocorrelação e não há normalidade |
| SARIMA em ln | valor-p 0,464 | 705 | Sem autocorrelação, não normal |
| SARIMA em ln com feriado | valor-p 0,819 | 180 | Sem autocorrelação, mais perto da normal |

Não rejeitar um teste não prova a hipótese nula; indica apenas que os dados não a contrariam.

### Ponto 12. Validação cruzada

**Validação cruzada**

As origens vão de 04/01/2012 a 07/12/2016 em passos de 7 dias: 258 origens, cada uma com 10 previsões, ou seja, 2580 erros por método.

| Método | RMSE | Redução face ao Holt-Winters |
| --- | ---: | ---: |
| Holt-Winters aditivo | 7,109 | |
| SARIMA em ln | 7,089 | 0,3% |
| SARIMA em ln com feriado | 6,227 | 12,4% |

```math
\frac{7{,}109 - 6{,}227}{7{,}109} = 12{,}4\%
```

O teste de Wilcoxon emparelhado não distingue os dois primeiros (valor-p 0,562) e distingue o modelo com feriado (valor-p 1 × 10⁻¹¹). As origens partilham dados de treino e as janelas sobrepõem-se, por isso estes valores-p são aproximados.

## 5ª Parte - Previsão utilizando modelos de regressão dinâmica

### Ponto 13. Modelo de regressão dinâmica

Fórmula [F18](formulas.md#f18-regressão-dinâmica-regressão-com-erros-sarima).

**Seleção por AICc** (na escala das admissões, só com o treino; quanto menor, melhor)

| Passo | AICc | Variação |
| --- | ---: | ---: |
| Só o SARIMA(1,0,2)(1,1,1)₇ em ln(Yt) | 19177,33 | |
| + as 8 variáveis do próprio dia | 19137,99 | −39,34 |
| − pressão à superfície | 19136,04 | −1,95 |
| − temperatura média | 19134,29 | −1,75 |
| − PM10 | 19134,12 | −0,17 |
| + feriados em dia útil não corrigidos | 18647,03 | −487,09 |
| − humidade relativa | 18646,19 | −0,84 |

Ficam o NO2, a velocidade e a direção do vento (seno e cosseno) e a coluna dos feriados.

**Efeitos em percentagem** (fórmula [F20](formulas.md#f20-efeito-percentual-de-uma-variável)). As variáveis entram divididas pelo desvio padrão do treino, por isso o coeficiente por unidade original é $\beta/s$: $0{,}024089/30{,}844080 = 0{,}000781$ para o NO2 e $0{,}009572/1{,}832946 = 0{,}005222$ para a velocidade do vento.

```math
\begin{aligned}
\text{feriado: } & 100\,(e^{-0{,}605578}-1) = -45{,}4\% \\
\text{+10 µg/m³ de NO2: } & 100\,(e^{10 \times 0{,}000781}-1) = +0{,}78\% \\
\text{+1 m/s de vento: } & 100\,(e^{0{,}005222}-1) = +0{,}52\%
\end{aligned}
```

**Diagnóstico dos resíduos**

Fórmula [F12](formulas.md#f12-testes-de-ljung-box-e-jarque-bera).

| Modelo | σ (ln) | Ljung-Box (L = 14), valor-p | Jarque-Bera |
| --- | ---: | ---: | ---: |
| SARIMA (Q11) | 0,206 | 0,464 | 705 |
| SARIMA com feriado (Q11) | 0,190 | 0,819 | 180 |
| Regressão dinâmica (Q13) | 0,187 | 0,643 | 157 |

**Erro no teste**

Os erros de 26/12 e 31/12 são $38 - 57{,}5 = -19{,}5$ e $39 - 23{,}8 = 15{,}2$. Com RMSE de 8,73 em 10 dias:

```math
\frac{19{,}5^2 + 15{,}2^2}{10 \times 8{,}73^2} = 80\%
```

### Ponto 14. Equação do modelo

Fórmula [F21](formulas.md#f21-modelo-de-regressão-dinâmica-selecionado).

**Os erros na forma recursiva**

Com $\eta_t = \ln Y_t - \sum_j \beta_j Z_{j,t} - \beta_F F_t$ e desenvolvendo os produtos:

```math
\begin{aligned}
\eta_t ={}& \varphi\eta_{t-1} + (1+\Phi)\eta_{t-7} - \varphi(1+\Phi)\eta_{t-8} - \Phi\eta_{t-14} + \varphi\Phi\eta_{t-15}\\
&+ \varepsilon_t - \theta_1\varepsilon_{t-1} - \theta_2\varepsilon_{t-2} - \Theta\varepsilon_{t-7} + \theta_1\Theta\varepsilon_{t-8} + \theta_2\Theta\varepsilon_{t-9}
\end{aligned}
```

Com os valores estimados ($\varphi = 0{,}986$, $\Phi = 0{,}094$, $\theta_1 = 0{,}818$, $\theta_2 = 0{,}060$, $\Theta = 0{,}942$):

```math
\begin{aligned}
\eta_t ={}& 0{,}986\eta_{t-1} + 1{,}094\eta_{t-7} - 1{,}079\eta_{t-8} - 0{,}094\eta_{t-14} + 0{,}093\eta_{t-15}\\
&+ \varepsilon_t - 0{,}818\varepsilon_{t-1} - 0{,}060\varepsilon_{t-2} - 0{,}942\varepsilon_{t-7} + 0{,}770\varepsilon_{t-8} + 0{,}057\varepsilon_{t-9}
\end{aligned}
```

**Previsão**

$\hat Y_{T+h} = e^{\widehat{\ln Y}_{T+h} + \hat\sigma_h^2/2}$. Com $\hat\sigma_h$ entre 0,187 (h = 1) e 0,202 (h = 10), a correção sobe as previsões entre 1,8% e 2,1%.

### Ponto 15. Modelo recomendado

Fórmulas [F22](formulas.md#f22-previsão-ex-ante-das-variáveis-climatologia) e [F23](formulas.md#f23-modelo-só-com-o-calendário).

**Modelo só com o calendário: variáveis por AICc** (em ln(Yt), sem o jacobiano: estes valores só servem para comparar entre si)

| Passo | AICc | Variação |
| --- | ---: | ---: |
| SARIMA(1,0,2)(1,1,1)₇ sem variáveis | −510,9 | |
| + feriado em dia útil | −1391,8 | −880,9 |
| + 24 e 31 de dezembro | −1497,7 | −105,9 |
| + véspera de feriado | −1516,9 | −19,2 |
| + agosto | −1537,1 | −20,2 |
| + ciclo anual ($K=4$) | −1599,3 | −62,2 |

**Validação cruzada** (258 origens, 10 dias)

| Método | RMSE | Face ao SARIMA com feriado |
| --- | ---: | ---: |
| Regressão só calendário | 5,991 | −3,8% |
| SARIMA em ln com feriado | 6,227 | |
| Regressão dinâmica do ponto 13 (*ex-post*) | 6,573 | +5,6% |
| Regressão dinâmica do ponto 13 (*ex-ante*) | 6,614 | +6,2% |
| SARIMA em ln | 7,089 | +13,8% |
| Holt-Winters aditivo | 7,109 | +14,2% |
| Naïve sazonal | 8,562 | +37,5% |

```math
\frac{6{,}227 - 5{,}991}{6{,}227} = 3{,}8\%
```

**Efeitos no modelo recomendado**

```math
\begin{aligned}
\text{feriado: } & 100\,(e^{-0{,}724}-1) = -51{,}5\% \\
\text{24 e 31/12: } & 100\,(e^{-0{,}580}-1) = -44{,}0\% \\
\text{véspera: } & 100\,(e^{-0{,}1158}-1) = -10{,}9\% \\
\text{agosto: } & 100\,(e^{-0{,}079}-1) = -7{,}6\%
\end{aligned}
```

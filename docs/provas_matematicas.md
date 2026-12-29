# Provas matemáticas

Demonstrações dos resultados usados no [relatório](../README.md). As fórmulas estão em [`formulas.md`](formulas.md) e as contas com os dados em [`calculos.md`](calculos.md). Notação: $y_t$ são as admissões no dia $t$, $T$ o último dia de treino e $h$ o horizonte.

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

Sem demonstrações neste ponto; ver as contas em [`calculos.md`](calculos.md#ponto-1-transformações-e-correções).

### Ponto 2. Dados omissos

Sem demonstrações neste ponto; ver as contas em [`calculos.md`](calculos.md#ponto-2-dados-omissos).

## 2ª Parte - Análise e caracterização da série alvo

### Ponto 3. Análise descritiva e outliers

Sem demonstrações neste ponto; ver as contas em [`calculos.md`](calculos.md#ponto-3-análise-descritiva-e-outliers).

### Ponto 4. Cronograma e correlograma

Sem demonstrações neste ponto; ver as contas em [`calculos.md`](calculos.md#ponto-4-cronograma-e-correlograma).

### Ponto 5. Estacionariedade

Sem demonstrações neste ponto; ver as contas em [`calculos.md`](calculos.md#ponto-5-estacionariedade).

### Ponto 6. Decomposição clássica e STL

**A média móvel de 7 dias elimina a sazonalidade semanal**

Fórmula [F05](formulas.md#f05-decomposição-aditiva). Como $S$ tem período 7 e sete dias consecutivos percorrem um período completo,

```math
\frac17 \sum_{j=-3}^{3} S_{t+j} = \frac17 \sum_{j=0}^{6} S_{j} = 0 \qquad \blacksquare
```

### Ponto 7. Outliers reavaliados

Sem demonstrações neste ponto; ver as contas em [`calculos.md`](calculos.md#ponto-7-outliers-reavaliados).

## 3ª Parte - Previsão do número de admissões

### Ponto 8. Métodos simples

**A média minimiza o erro quadrático**

```math
\sum (y_t - c)^2 = \sum (y_t-\bar y)^2 + n(\bar y - c)^2
```

O termo cruzado $2(\bar y - c)\sum (y_t - \bar y)$ é zero, por isso o mínimo é atingido em $c = \bar y$. $\blacksquare$

**A deriva é a reta entre a primeira e a última observação**

Fórmula [F06](formulas.md#f06-métodos-simples). A média das variações é uma soma telescópica:

```math
\frac{1}{T-1}\sum_{t=2}^{T}(y_t - y_{t-1}) = \frac{y_T - y_1}{T-1} \qquad \blacksquare
```

**Variância do erro do naïve sazonal**

Fórmula [F07](formulas.md#f07-intervalo-do-naïve-sazonal). Se $y_t = y_{t-7} + e_t$, com $e_t$ independentes de variância $\sigma^2$, aplicando a recursão $k+1$ vezes:

```math
y_{T+h} - \hat y_{T+h} = \sum_{j=0}^{k} e_{T+h-7j}
```

É uma soma de $k+1$ erros independentes, logo a variância é $(k+1)\sigma^2$. $\blacksquare$

**O RMSE nunca é menor do que o MAE**

```math
0 \le \operatorname{Var}(|e|) = \overline{e^2} - (\overline{|e|})^2 \quad\Rightarrow\quad RMSE \ge MAE \qquad \blacksquare
```

### Ponto 9. Alisamento exponencial

**O alisamento exponencial dá pesos geométricos**

Fórmula [F09](formulas.md#f09-alisamento-exponencial-simples). Substituindo sucessivamente:

```math
\ell_t = \alpha\sum_{j=0}^{t-1}(1-\alpha)^j y_{t-j} + (1-\alpha)^t \ell_0 \qquad \blacksquare
```

### Ponto 10. Método selecionado

Sem demonstrações neste ponto; ver as contas em [`calculos.md`](calculos.md#ponto-10-método-selecionado).

## 4ª Parte - Modelos ARIMA ou SARIMA

### Ponto 11. Modelo ARIMA ou SARIMA

**A diferenciação sazonal elimina um padrão fixo**

Fórmula [F13](formulas.md#f13-diferenciação-sazonal). Com $S_t = S_{t-7}$:

```math
\nabla_7 y_t = \nabla_7 T_t + (S_t - S_{t-7}) + \nabla_7 R_t = \nabla_7 T_t + \nabla_7 R_t \qquad \blacksquare
```

**O logaritmo estabiliza a variância**

Se $\sigma_Y = c\,\mu$, pela aproximação de Taylor de primeira ordem $\ln Y \approx \ln\mu + (Y-\mu)/\mu$. Logo

```math
\operatorname{Var}(\ln Y) \approx \frac{\operatorname{Var}(Y)}{\mu^2} = \frac{c^2\mu^2}{\mu^2} = c^2 \qquad \blacksquare
```

**Média de uma variável lognormal**

Fórmula [F15](formulas.md#f15-média-lognormal).

```math
E[e^Z] = \int \frac{e^z}{\sigma\sqrt{2\pi}}\, e^{-\frac{(z-\mu)^2}{2\sigma^2}} dz
```

Completando o quadrado no expoente:

```math
z - \frac{(z-\mu)^2}{2\sigma^2} = \mu + \frac{\sigma^2}{2} - \frac{(z-\mu-\sigma^2)^2}{2\sigma^2}
```

O integral que resta é o de uma densidade normal, que vale 1. $\blacksquare$ Assim, $e^\mu$ é a mediana de $Y$ e a média é maior.

**Comparar AIC entre escalas**

Fórmula [F16](formulas.md#f16-aic-aicc-e-jacobiano). Pela mudança de variável, $f_Y(y) = f_{\ln Y}(\ln y)\cdot \frac1y$. Logo $\ln L_Y = \ln L_{\ln Y} - \sum \ln y_t$. Como $AIC = -2\ln L + 2k$, obtém-se $AIC_Y = AIC_{\ln Y} + 2\sum \ln y_t$. $\blacksquare$

### Ponto 12. Validação cruzada

Sem demonstrações neste ponto; ver as contas em [`calculos.md`](calculos.md#ponto-12-validação-cruzada).

## 5ª Parte - Previsão utilizando modelos de regressão dinâmica

### Ponto 13. Modelo de regressão dinâmica

**Diferenciar os erros é diferenciar a variável alvo e as explicativas** (Pasta 11, slide 25)

Fórmula [F18](formulas.md#f18-regressão-dinâmica-regressão-com-erros-sarima). Com $\eta_t = \ln Y_t - \beta' Z_t$ e $D=1$:

```math
\phi(B)\,\Phi(B^7)\,\nabla_7 \eta_t = \theta(B)\,\Theta(B^7)\,\varepsilon_t
```

Como $\nabla_7$ é linear, $\nabla_7\eta_t = \nabla_7 \ln Y_t - \beta'\,\nabla_7 Z_t$. O modelo é, portanto, uma regressão de $\nabla_7 \ln Y_t$ sobre $\nabla_7 Z_t$ com erros ARMA estacionários. $\blacksquare$

**As binárias de dia da semana desaparecem com a diferença sazonal**

Seja $D_t = 1$ se o dia $t$ é uma segunda-feira (e $0$ caso contrário). O dia $t-7$ calha no mesmo dia da semana, logo $D_t = D_{t-7}$ e

```math
\nabla_7 D_t = D_t - D_{t-7} = 0 \quad \text{para todo o } t
```

O coeficiente de $D_t$ multiplica uma coluna de zeros e não é identificável. O padrão semanal fica a cargo da parte sazonal dos erros. $\blacksquare$

**Dividir uma variável pelo desvio padrão só muda a unidade do coeficiente**

Com $Z_{j,t} = X_{j,t}/s_j$,

```math
\beta_j Z_{j,t} = \frac{\beta_j}{s_j}\,X_{j,t}
```

Os valores ajustados, os erros e a verosimilhança são os mesmos. O coeficiente por unidade original é $\beta_j/s_j$. $\blacksquare$

**Variância da previsão a $h$ dias**

Escrevendo os erros do modelo como $\eta_t = \psi(B)\,\varepsilon_t$, com $\psi_0 = 1$ e

```math
\phi(B)\,\Phi(B^7)\,\nabla_7\,\psi(B) = \theta(B)\,\Theta(B^7)
```

o erro da previsão feita em $T$ reúne os choques que ainda não aconteceram:

```math
\eta_{T+h} - \hat\eta_{T+h\mid T} = \sum_{j=0}^{h-1}\psi_j\,\varepsilon_{T+h-j}
```

Como os $\varepsilon_t$ são independentes e têm variância $\sigma^2$, a variância é $\sigma_h^2 = \sigma^2\sum_{j=0}^{h-1}\psi_j^2$. Numa previsão *ex-post* as variáveis explicativas são conhecidas e não acrescentam variância; a incerteza dos coeficientes não é contada. O *bootstrap* usa a mesma soma, com resíduos sorteados no lugar de $\varepsilon$. $\blacksquare$

### Ponto 14. Equação do modelo

**Leitura de um coeficiente num modelo em logaritmo**

Fórmula [F20](formulas.md#f20-efeito-percentual-de-uma-variável). Se só $X_j$ muda em uma unidade, com o mesmo $\eta_t$:

```math
\ln Y_t(x+1) - \ln Y_t(x) = \beta_j \;\Longrightarrow\; \frac{Y_t(x+1)}{Y_t(x)} = e^{\beta_j} \qquad \blacksquare
```

A variação percentual é $100\,(e^{\beta_j}-1)$.

**Os produtos dos operadores**

Fórmula [F21](formulas.md#f21-modelo-de-regressão-dinâmica-selecionado). Multiplicando os fatores:

```math
(1-\varphi_1 B)(1-\Phi_1 B^7)(1-B^7) = 1 - \varphi_1 B - (1+\Phi_1)B^7 + \varphi_1(1+\Phi_1)B^8 + \Phi_1 B^{14} - \varphi_1\Phi_1 B^{15}
```

```math
(1-\theta_1 B-\theta_2 B^2)(1-\Theta_1 B^7) = 1 - \theta_1 B - \theta_2 B^2 - \Theta_1 B^7 + \theta_1\Theta_1 B^8 + \theta_2\Theta_1 B^9
```

Passando para o segundo membro tudo menos $\eta_t$ obtém-se a forma recursiva do [ponto 14 do relatório](../README.md#14-apresente-a-equação-do-modelo-selecionado-em-13). $\blacksquare$

### Ponto 15. Modelo recomendado

Sem demonstrações neste ponto; ver as contas em [`calculos.md`](calculos.md#ponto-15-modelo-recomendado).

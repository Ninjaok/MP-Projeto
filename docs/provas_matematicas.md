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

_Por resolver._

### Ponto 14. Equação do modelo

_Por resolver._

### Ponto 15. Modelo recomendado

_Por resolver._

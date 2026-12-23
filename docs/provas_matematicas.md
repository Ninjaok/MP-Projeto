# Provas matemáticas

Demonstrações dos resultados usados no [relatório](../README.md). As fórmulas estão em [`formulas.md`](formulas.md) e as contas com os dados em [`calculos.md`](calculos.md). Notação: $y_t$ são as admissões no dia $t$, $T$ o último dia de treino e $h$ o horizonte.

## 1. A média móvel de 7 dias elimina a sazonalidade semanal

Fórmula [F05](formulas.md#f05-decomposição-aditiva). Como $S$ tem período 7 e sete dias consecutivos percorrem um período completo,

```math
\frac17 \sum_{j=-3}^{3} S_{t+j} = \frac17 \sum_{j=0}^{6} S_{j} = 0 \qquad \blacksquare
```

## 2. A diferenciação sazonal elimina um padrão fixo

Fórmula [F06](formulas.md#f06-diferenciação-sazonal). Com $S_t = S_{t-7}$:

```math
\nabla_7 y_t = \nabla_7 T_t + (S_t - S_{t-7}) + \nabla_7 R_t = \nabla_7 T_t + \nabla_7 R_t \qquad \blacksquare
```

## 3. O logaritmo estabiliza a variância

Se $\sigma_Y = c\,\mu$, pela aproximação de Taylor de primeira ordem $\ln Y \approx \ln\mu + (Y-\mu)/\mu$. Logo

```math
\operatorname{Var}(\ln Y) \approx \frac{\operatorname{Var}(Y)}{\mu^2} = \frac{c^2\mu^2}{\mu^2} = c^2 \qquad \blacksquare
```

## 4. A média minimiza o erro quadrático

```math
\sum (y_t - c)^2 = \sum (y_t-\bar y)^2 + n(\bar y - c)^2
```

O termo cruzado $2(\bar y - c)\sum (y_t - \bar y)$ é zero, por isso o mínimo é atingido em $c = \bar y$. $\blacksquare$

## 5. A deriva é a reta entre a primeira e a última observação

Fórmula [F07](formulas.md#f07-métodos-simples). A média das variações é uma soma telescópica:

```math
\frac{1}{T-1}\sum_{t=2}^{T}(y_t - y_{t-1}) = \frac{y_T - y_1}{T-1} \qquad \blacksquare
```

## 6. Variância do erro do naïve sazonal

Fórmula [F08](formulas.md#f08-intervalo-do-naïve-sazonal). Se $y_t = y_{t-7} + e_t$, com $e_t$ independentes de variância $\sigma^2$, aplicando a recursão $k+1$ vezes:

```math
y_{T+h} - \hat y_{T+h} = \sum_{j=0}^{k} e_{T+h-7j}
```

É uma soma de $k+1$ erros independentes, logo a variância é $(k+1)\sigma^2$. $\blacksquare$

## 7. O RMSE nunca é menor do que o MAE

```math
0 \le \operatorname{Var}(|e|) = \overline{e^2} - (\overline{|e|})^2 \quad\Rightarrow\quad RMSE \ge MAE \qquad \blacksquare
```

## 8. O alisamento exponencial dá pesos geométricos

Fórmula [F10](formulas.md#f10-alisamento-exponencial-simples). Substituindo sucessivamente:

```math
\ell_t = \alpha\sum_{j=0}^{t-1}(1-\alpha)^j y_{t-j} + (1-\alpha)^t \ell_0 \qquad \blacksquare
```

## 9. Média de uma variável lognormal

Fórmula [F14](formulas.md#f14-média-lognormal).

```math
E[e^Z] = \int \frac{e^z}{\sigma\sqrt{2\pi}}\, e^{-\frac{(z-\mu)^2}{2\sigma^2}} dz
```

Completando o quadrado no expoente:

```math
z - \frac{(z-\mu)^2}{2\sigma^2} = \mu + \frac{\sigma^2}{2} - \frac{(z-\mu-\sigma^2)^2}{2\sigma^2}
```

O integral que resta é o de uma densidade normal, que vale 1. $\blacksquare$ Assim, $e^\mu$ é a mediana de $Y$ e a média é maior.

## 10. Comparar AIC entre escalas

Fórmula [F15](formulas.md#f15-aic-aicc-e-jacobiano). Pela mudança de variável, $f_Y(y) = f_{\ln Y}(\ln y)\cdot \frac1y$. Logo $\ln L_Y = \ln L_{\ln Y} - \sum \ln y_t$. Como $AIC = -2\ln L + 2k$, obtém-se $AIC_Y = AIC_{\ln Y} + 2\sum \ln y_t$. $\blacksquare$

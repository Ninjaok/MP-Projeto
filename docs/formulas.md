# Fórmulas

Fórmulas usadas no [relatório](../README.md). As demonstrações estão em [`provas_matematicas.md`](provas_matematicas.md) e as contas em [`calculos.md`](calculos.md).

| ID | Fórmula |
| :---: | --- |
| [F01](#f01-interpolação-linear) | Interpolação linear |
| [F02](#f02-média-variância-e-coeficiente-de-variação) | Média, variância e coeficiente de variação |
| [F03](#f03-regra-dos-outliers) | Regra dos outliers |
| [F04](#f04-autocorrelação) | Autocorrelação |
| [F05](#f05-decomposição-aditiva) | Decomposição aditiva |
| [F06](#f06-diferenciação-sazonal) | Diferenciação sazonal |
| [F07](#f07-métodos-simples) | Métodos simples |
| [F08](#f08-intervalo-do-naïve-sazonal) | Intervalo do naïve sazonal |
| [F09](#f09-métricas-de-erro) | Métricas de erro |
| [F10](#f10-alisamento-exponencial-simples) | Alisamento exponencial simples |
| [F11](#f11-holt-winters-aditivo) | Holt-Winters aditivo |
| [F12](#f12-previsão-de-holt-winters) | Previsão de Holt-Winters |
| [F13](#f13-modelo-sarima102111₇) | Modelo SARIMA(1,0,2)(1,1,1)₇ |
| [F14](#f14-média-lognormal) | Média lognormal |
| [F15](#f15-aic-aicc-e-jacobiano) | AIC, AICc e jacobiano |
| [F16](#f16-regressão-com-erros-sarima) | Regressão com erros SARIMA |
| [F17](#f17-testes-de-ljung-box-e-jarque-bera) | Testes de Ljung-Box e Jarque-Bera |

## F01. Interpolação linear

```math
\hat x_t = x_a + \frac{t-a}{b-a}\,(x_b - x_a)
```

$a$ e $b$: dias válidos antes e depois do dia omisso $t$.

## F02. Média, variância e coeficiente de variação

```math
\bar y = \frac1n\sum_{t=1}^{n} y_t, \qquad s^2 = \frac{1}{n-1}\sum_{t=1}^{n}(y_t-\bar y)^2, \qquad CV = \frac{s}{\bar y}
```

$n$: número de observações.

## F03. Regra dos outliers

```math
\big[\,Q_1 - 1{,}5\,IQ,\; Q_3 + 1{,}5\,IQ\,\big], \qquad IQ = Q_3 - Q_1
```

Outliers extremos: o mesmo com $3\,IQ$.

## F04. Autocorrelação

```math
r_k = \frac{\sum_{t=k+1}^{n} (y_t-\bar y)(y_{t-k}-\bar y)}{\sum_{t=1}^{n} (y_t-\bar y)^2}
```

$k$: desfasamento em dias.

## F05. Decomposição aditiva

```math
y_t = T_t + S_t + R_t, \qquad S_t = S_{t+7}, \qquad \sum_{j=0}^{6} S_{t+j} = 0, \qquad \hat T_t = \frac17\sum_{j=-3}^{3} y_{t+j}
```

Tendência $T$, sazonalidade $S$ e resíduo $R$.

## F06. Diferenciação sazonal

```math
\nabla_7 y_t = y_t - y_{t-7} = (1-B^7)\,y_t
```

$B$: operador de atraso, $B y_t = y_{t-1}$.

## F07. Métodos simples

```math
\text{média: } \hat y_{T+h}=\bar y \qquad \text{naïve: } \hat y_{T+h}=y_T \qquad \text{naïve sazonal: } \hat y_{T+h}=y_{T+h-7(k+1)} \qquad \text{deriva: } \hat y_{T+h}=y_T+h\,\frac{y_T-y_1}{T-1}
```

$T$: último dia de treino, $h$: horizonte, $k=\lfloor (h-1)/7 \rfloor$.

## F08. Intervalo do naïve sazonal

```math
\hat y_{T+h} \pm 1{,}96\,\hat\sigma\sqrt{k+1}
```

$\hat\sigma$: desvio padrão de $y_t - y_{t-7}$ no treino.

## F09. Métricas de erro

```math
e_t = y_t - \hat y_t, \quad ME = \overline{e}, \quad RMSE = \sqrt{\overline{e^2}}, \quad MAE = \overline{|e|}, \quad MAPE = 100\,\overline{|e|/y}
```

A barra é a média sobre os dias avaliados.

## F10. Alisamento exponencial simples

```math
\ell_t = \alpha y_t + (1-\alpha)\,\ell_{t-1}, \qquad \hat y_{t+h\mid t} = \ell_t
```

$\ell_t$: nível, $0 \le \alpha \le 1$.

## F11. Holt-Winters aditivo

```math
\begin{aligned}
\ell_t &= \alpha\,(y_t - s_{t-m}) + (1-\alpha)(\ell_{t-1}+b_{t-1})\\
b_t &= \beta^*(\ell_t-\ell_{t-1}) + (1-\beta^*)\,b_{t-1}\\
s_t &= \gamma\,(y_t - \ell_{t-1} - b_{t-1}) + (1-\gamma)\,s_{t-m}
\end{aligned}
```

Nível $\ell_t$, tendência $b_t$, índices sazonais $s_t$ e $m = 7$.

## F12. Previsão de Holt-Winters

```math
\hat y_{t+h\mid t} = \ell_t + h\,b_t + s_{t+h-m(k+1)}, \qquad k=\left\lfloor \frac{h-1}{m} \right\rfloor
```

$h$: horizonte.

## F13. Modelo SARIMA(1,0,2)(1,1,1)₇

```math
(1-\varphi_1 B)(1-\Phi_1 B^7)(1-B^7)\ln Y_t = (1+\theta_1 B+\theta_2 B^2)(1+\Theta_1 B^7)\,\varepsilon_t
```

Sinais MA segundo o `statsmodels`.

## F14. Média lognormal

```math
E[e^Z] = e^{\mu+\sigma^2/2}, \qquad Z \sim N(\mu,\sigma^2)
```

Usada para voltar da escala logarítmica.

## F15. AIC, AICc e jacobiano

```math
AIC = -2\ln L + 2k, \qquad AICc = AIC + \frac{2k(k+1)}{n-k-1}, \qquad AIC_Y = AIC_{\ln Y} + 2\sum \ln Y_t
```

$L$: verosimilhança, $k$: parâmetros.

## F16. Regressão com erros SARIMA

```math
\ln Y_t = \beta\,F_t + \eta_t, \qquad \eta_t \sim \text{SARIMA}(1,0,2)(1,1,1)_7
```

$F_t = 1$ num feriado em dia útil e 0 nos outros dias.

## F17. Testes de Ljung-Box e Jarque-Bera

```math
Q = n(n+2)\sum_{k=1}^{L}\frac{r_k^2}{n-k}, \qquad JB = \frac{n}{6}\left(S^2 + \frac{(K-3)^2}{4}\right)
```

$S$: assimetria, $K$: curtose.

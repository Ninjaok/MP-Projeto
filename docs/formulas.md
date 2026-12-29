# Fórmulas

Fórmulas usadas no [relatório](../README.md). As demonstrações estão em [`provas_matematicas.md`](provas_matematicas.md) e as contas em [`calculos.md`](calculos.md).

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

#### F01. Interpolação linear

```math
\hat x_t = x_a + \frac{t-a}{b-a}\,(x_b - x_a)
```

$a$ e $b$: dias válidos antes e depois do dia omisso $t$.

### Ponto 2. Dados omissos

Este ponto não usa fórmulas próprias.

## 2ª Parte - Análise e caracterização da série alvo

### Ponto 3. Análise descritiva e outliers

#### F02. Média, variância e coeficiente de variação

```math
\bar y = \frac1n\sum_{t=1}^{n} y_t, \qquad s^2 = \frac{1}{n-1}\sum_{t=1}^{n}(y_t-\bar y)^2, \qquad CV = \frac{s}{\bar y}
```

$n$: número de observações.

#### F03. Regra dos outliers

```math
\big[\,Q_1 - 1{,}5\,IQ,\; Q_3 + 1{,}5\,IQ\,\big], \qquad IQ = Q_3 - Q_1
```

Outliers extremos: o mesmo com $3\,IQ$.

### Ponto 4. Cronograma e correlograma

#### F04. Autocorrelação

```math
r_k = \frac{\sum_{t=k+1}^{n} (y_t-\bar y)(y_{t-k}-\bar y)}{\sum_{t=1}^{n} (y_t-\bar y)^2}
```

$k$: desfasamento em dias.

### Ponto 5. Estacionariedade

Este ponto usa a autocorrelação (ponto 4).

### Ponto 6. Decomposição clássica e STL

#### F05. Decomposição aditiva

```math
y_t = T_t + S_t + R_t, \qquad S_t = S_{t+7}, \qquad \sum_{j=0}^{6} S_{t+j} = 0, \qquad \hat T_t = \frac17\sum_{j=-3}^{3} y_{t+j}
```

Tendência $T$, sazonalidade $S$ e resíduo $R$.

### Ponto 7. Outliers reavaliados

Este ponto usa a regra dos outliers (ponto 3) sobre os resíduos da decomposição (ponto 6).

## 3ª Parte - Previsão do número de admissões

### Ponto 8. Métodos simples

#### F06. Métodos simples

```math
\text{média: } \hat y_{T+h}=\bar y \qquad \text{naïve: } \hat y_{T+h}=y_T \qquad \text{naïve sazonal: } \hat y_{T+h}=y_{T+h-7(k+1)} \qquad \text{deriva: } \hat y_{T+h}=y_T+h\,\frac{y_T-y_1}{T-1}
```

$T$: último dia de treino, $h$: horizonte, $k=\lfloor (h-1)/7 \rfloor$.

#### F07. Intervalo do naïve sazonal

```math
\hat y_{T+h} \pm 1{,}96\,\hat\sigma\sqrt{k+1}
```

$\hat\sigma$: desvio padrão de $y_t - y_{t-7}$ no treino.

#### F08. Métricas de erro

```math
e_t = y_t - \hat y_t, \quad ME = \overline{e}, \quad RMSE = \sqrt{\overline{e^2}}, \quad MAE = \overline{|e|}, \quad MAPE = 100\,\overline{|e|/y}
```

A barra é a média sobre os dias avaliados.

### Ponto 9. Alisamento exponencial

#### F09. Alisamento exponencial simples

```math
\ell_t = \alpha y_t + (1-\alpha)\,\ell_{t-1}, \qquad \hat y_{t+h\mid t} = \ell_t
```

$\ell_t$: nível, $0 \le \alpha \le 1$.

#### F10. Holt-Winters aditivo

```math
\begin{aligned}
\ell_t &= \alpha\,(y_t - s_{t-m}) + (1-\alpha)(\ell_{t-1}+b_{t-1})\\
b_t &= \beta^*(\ell_t-\ell_{t-1}) + (1-\beta^*)\,b_{t-1}\\
s_t &= \gamma\,(y_t - \ell_{t-1} - b_{t-1}) + (1-\gamma)\,s_{t-m}
\end{aligned}
```

Nível $\ell_t$, tendência $b_t$, índices sazonais $s_t$ e $m = 7$.

#### F11. Previsão de Holt-Winters

```math
\hat y_{t+h\mid t} = \ell_t + h\,b_t + s_{t+h-m(k+1)}, \qquad k=\left\lfloor \frac{h-1}{m} \right\rfloor
```

$h$: horizonte.

### Ponto 10. Método selecionado

#### F12. Testes de Ljung-Box e Jarque-Bera

```math
Q = n(n+2)\sum_{k=1}^{L}\frac{r_k^2}{n-k}, \qquad JB = \frac{n}{6}\left(S^2 + \frac{(K-3)^2}{4}\right)
```

$S$: assimetria, $K$: curtose.

## 4ª Parte - Modelos ARIMA ou SARIMA

### Ponto 11. Modelo ARIMA ou SARIMA

#### F13. Diferenciação sazonal

```math
\nabla_7 y_t = y_t - y_{t-7} = (1-B^7)\,y_t
```

$B$: operador de atraso, $B y_t = y_{t-1}$.

#### F14. Modelo SARIMA(1,0,2)(1,1,1)₇

```math
(1-\varphi_1 B)(1-\Phi_1 B^7)(1-B^7)\ln Y_t = (1+\theta_1 B+\theta_2 B^2)(1+\Theta_1 B^7)\,\varepsilon_t
```

Sinais MA segundo o `statsmodels`.

#### F15. Média lognormal

```math
E[e^Z] = e^{\mu+\sigma^2/2}, \qquad Z \sim N(\mu,\sigma^2)
```

Usada para voltar da escala logarítmica.

#### F16. AIC, AICc e jacobiano

```math
AIC = -2\ln L + 2k, \qquad AICc = AIC + \frac{2k(k+1)}{n-k-1}, \qquad AIC_Y = AIC_{\ln Y} + 2\sum \ln Y_t
```

$L$: verosimilhança, $k$: parâmetros.

#### F17. Regressão com erros SARIMA

```math
\ln Y_t = \beta\,F_t + \eta_t, \qquad \eta_t \sim \text{SARIMA}(1,0,2)(1,1,1)_7
```

$F_t = 1$ num feriado em dia útil e 0 nos outros dias.

### Ponto 12. Validação cruzada

Este ponto usa as métricas de erro (ponto 8).

## 5ª Parte - Previsão utilizando modelos de regressão dinâmica

### Ponto 13. Modelo de regressão dinâmica

#### F18. Regressão dinâmica (regressão com erros SARIMA)

```math
\ln Y_t = \sum_{j=1}^{m}\beta_j X_{j,t} + \eta_t, \qquad \eta_t \sim \text{SARIMA}(p,d,q)(P,D,Q)_7
```

$X_{j,t}$: variáveis explicativas no dia $t$; $\eta_t$: erros autocorrelacionados. Com $D=1$, a diferença sazonal $\nabla_7$ aplica-se a $\ln Y_t$ e a todos os $X_{j,t}$. No modelo estimado, cada variável contínua é dividida pelo seu desvio padrão no treino, o que só muda a unidade do coeficiente.

As equações de cada passo até ao modelo final estão no [ponto 13 do relatório](../README.md#13-utilizando-um-modelo-de-regressão-dinâmica-obtenha-um-modelo-para-prever-ex-post-o-número-de-admissões-utilize-como-possíveis-variáveis-explicativas-as-restantes-variáveis-da-base-de-dados).

#### F19. Harmónicos de Fourier (ciclo anual)

```math
H_t = \sum_{k=1}^{K}\left[a_k \sin\left(\frac{2\pi k\, d_t}{365{,}25}\right) + b_k\cos\left(\frac{2\pi k\, d_t}{365{,}25}\right)\right]
```

$d_t$: dias decorridos desde 01/01/2009; $K$: número de harmónicos, escolhido pelo AICc. Usados no modelo só com o calendário ([F23](#f23-modelo-só-com-o-calendário)).

#### F20. Efeito percentual de uma variável

```math
\text{efeito}_j = 100\,(e^{\beta_j}-1)\ \%
```

Variação das admissões por cada unidade de $X_j$, com o resto igual. Se a variável entrou dividida pelo desvio padrão $s_j$, o coeficiente por unidade original é $\beta_j/s_j$.

### Ponto 14. Equação do modelo

#### F21. Modelo de regressão dinâmica selecionado

```math
\ln Y_t = \beta_1 \frac{N_t}{s_N} + \beta_2 \frac{V_t}{s_V} + \beta_3 \frac{\sin g_t}{s_S} + \beta_4 \frac{\cos g_t}{s_C} + \beta_5 F_t + \eta_t
```

```math
(1-\varphi_1 B)(1-\Phi_1 B^7)(1-B^7)\,\eta_t = (1-\theta_1 B-\theta_2 B^2)(1-\Theta_1 B^7)\,\varepsilon_t
```

$N_t$: NO2 (µg/m³); $V_t$: velocidade média do vento (m/s); $g_t$: direção média do vento (graus); $F_t$: feriado em dia útil não corrigido no ponto 7. Os sinais MA seguem o Formulário, contrários aos do `statsmodels` usados em [F14](#f14-modelo-sarima102111₇). Os valores estimados estão no [ponto 14 do relatório](../README.md#14-apresente-a-equação-do-modelo-selecionado-em-13).

### Ponto 15. Modelo recomendado

#### F22. Previsão ex-ante das variáveis (climatologia)

```math
\hat X_{T+h} = \text{média}\,\{X_s : s \le T,\ \text{dist}(\text{dia do ano}_s,\ \text{dia do ano}_{T+h}) \le 7\}
```

A média dos valores passados em dias a $\pm 7$ dias do mesmo dia do ano. Aplica-se ao NO2 e ao vento (velocidade, seno e cosseno da direção).

#### F23. Modelo só com o calendário

```math
\ln Y_t = \beta_1 F_t + \beta_2 D_t + \beta_3 E_t + \beta_4 A_t + H_t + \eta_t
```

```math
(1-\varphi_1 B)(1-\Phi_1 B^7)(1-B^7)\,\eta_t = (1-\theta_1 B-\theta_2 B^2)(1-\Theta_1 B^7)\,\varepsilon_t
```

$F_t$: feriado em dia útil (nacional, 13 de junho ou tolerância de Carnaval); $D_t$: 24 ou 31 de dezembro em dia útil; $E_t$: véspera de feriado; $A_t$: dia útil de agosto; $H_t$: [F19](#f19-harmónicos-de-fourier-ciclo-anual). Os valores estimados estão no [ponto 15 do relatório](../README.md#15-como-conclusão-deste-trabalho-apresente-fundamentadamente-o-modelo-que-recomenda-seja-utilizado-para-prever-o-número-de-admissões-para-10-dias-pode-ainda-apresentar-ideias-ou-sugestões-para-melhorar-as-previsões-obtidas).

# Cálculos

Contas com os dados que dão os resultados do [relatório](../README.md). Fórmulas em [`formulas.md`](formulas.md) e demonstrações em [`provas_matematicas.md`](provas_matematicas.md).

## Temperaturas trocadas

Numa série de temperaturas diárias tem de ser mínima ≤ média ≤ máxima. Nos dados lidos, "média" < "mínima" em **2922 de 2922** dias, logo a hipótese de que as colunas estão corretas é falsa.

Se os nomes estiverem trocados, a verdadeira média deve ficar perto do ponto médio (mínima + máxima)/2. A distância média a esse ponto é −4,43 °C sem a troca e −0,32 °C com a troca. Isto apoia a troca, mas não a prova: a causa deve ser confirmada com quem forneceu os dados.

## Partículas

Fórmula [F01](formulas.md#f01-interpolação-linear).

O PM2.5 está contido no PM10, logo PM2.5 ≤ PM10. A condição falha em 13 dias. Nesses 13 dias, os dois valores são substituídos por interpolação linear entre os dias válidos vizinhos.

## Estatísticas das admissões

Fórmula [F02](formulas.md#f02-média-variância-e-coeficiente-de-variação).

Com $n = 2922$ e $\sum y_t = 101068$:

```math
\bar y = \frac{101068}{2922} = 34{,}589, \qquad s^2 = \frac{\sum (y_t-\bar y)^2}{n-1} = \frac{496537{,}5}{2921} = 169{,}99, \qquad s = 13{,}038
```

O coeficiente de variação é $s/\bar y = 0{,}377$. A mediana é 35.

## Limites dos outliers

Fórmula [F03](formulas.md#f03-regra-dos-outliers).

Com $Q_1 = 23$ e $Q_3 = 45$, a amplitude interquartil é $IQ = 22$ e os limites são

```math
[\,Q_1 - 1{,}5\,IQ,\; Q_3 + 1{,}5\,IQ\,] = [-10,\; 78]
```

Todos os valores estão entre 9 e 76, por isso a série original não tem outliers.

## Autocorrelação

Fórmula [F04](formulas.md#f04-autocorrelação).

| k | Numerador | r |
| ---: | ---: | ---: |
| 1 | 211 287,8 | 0,426 |
| 7 | 372 903,0 | 0,751 |

O valor alto em $k = 7$ é a sazonalidade semanal.

## Decomposição clássica

Fórmula [F05](formulas.md#f05-decomposição-aditiva). Efeito de cada dia da semana:

| | seg | ter | qua | qui | sex | sáb | dom |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $\hat S$ | 6,98 | 7,77 | 4,93 | 4,40 | 3,68 | −14,50 | −13,26 |

**Exemplo: 09/02/2016, terça-feira.** Os sete dias centrados são 27, 23, 58, **14**, 52, 39 e 44:

```math
\hat T = \frac{257}{7} = 36{,}71, \qquad \hat R = 14 - 36{,}71 - 7{,}77 = -30{,}48
```

É o maior resíduo negativo e um dia de Carnaval.

## Erros do naïve sazonal no teste

Fórmula [F09](formulas.md#f09-métricas-de-erro).

| Dia | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Observado | 53 | 45 | 29 | 32 | 38 | 57 | 55 | 50 | 53 | 39 |
| Previsto | 57 | 51 | 20 | 32 | 49 | 54 | 66 | 57 | 51 | 20 |
| Erro | −4 | −6 | 9 | 0 | −11 | 3 | −11 | −7 | 2 | 19 |

```math
ME = -0{,}6, \quad RMSE = \sqrt{\tfrac{798}{10}} = 8{,}933, \quad MAE = 7{,}2, \quad MAPE = 17{,}26\%
```

## Intervalo do naïve sazonal e diferenciação

Com $\hat\sigma = 8{,}62$, a amplitude a 95% é $2 \cdot 1{,}96 \cdot 8{,}62 = 33{,}8$ para $h \le 7$ e $33{,}8\sqrt2 = 47{,}8$ para $h \ge 8$. A deriva é $(66-30)/2911 = 0{,}0124$ por dia. Com $\nabla_7$ o desvio padrão desce de 12,91 para 8,62; uma segunda diferença sobe-o para 11,06.

## Parâmetros do Holt-Winters

Fórmulas [F11](formulas.md#f11-holt-winters-aditivo) e [F12](formulas.md#f12-previsão-de-holt-winters). Minimizando a soma dos quadrados dos erros no treino: $\alpha = 0{,}124$, $\beta^* = 0{,}000$ e $\gamma = 0{,}081$.

## SARIMA na forma recursiva

Fórmula [F13](formulas.md#f13-modelo-sarima102111₇).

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

## Efeito dos feriados

Fórmula [F16](formulas.md#f16-regressão-com-erros-sarima).

No modelo $\ln Y_t = \beta F_t + \eta_t$, com $F_t \in \{0, 1\}$, para o mesmo $\eta_t$:

```math
\frac{Y_t(F=1)}{Y_t(F=0)} = e^{\beta} = e^{-0{,}693} = 0{,}500
```

Num feriado em dia útil, as admissões ficam em metade.

## Diagnóstico dos resíduos

Fórmula [F17](formulas.md#f17-testes-de-ljung-box-e-jarque-bera).

$Q$ compara-se com um qui-quadrado de $L$ menos o número de parâmetros; $JB$ com um qui-quadrado de 2 graus de liberdade.

| Modelo | Ljung-Box (L = 14) | Jarque-Bera | Conclusão |
| --- | --- | ---: | --- |
| Holt-Winters aditivo | Q = 74,5; valor-p 1,7 × 10⁻¹¹ | 284,6 | Há autocorrelação e não há normalidade |
| SARIMA em ln | valor-p 0,464 | 705 | Sem autocorrelação, não normal |
| SARIMA em ln com feriado | valor-p 0,819 | 180 | Sem autocorrelação, mais perto da normal |

Não rejeitar um teste não prova a hipótese nula; indica apenas que os dados não a contrariam.

## Validação cruzada

As origens vão de 04/01/2012 a 07/12/2016 em passos de 7 dias: 258 origens, cada uma com 10 previsões, ou seja, 2580 erros por método.

| Método | RMSE | Redução face ao Holt-Winters |
| --- | ---: | ---: |
| Holt-Winters aditivo | 7,109 | |
| SARIMA em ln | 7,079 | 0,4% |
| SARIMA em ln com feriado | 6,220 | 12,5% |

```math
\frac{7{,}109 - 6{,}220}{7{,}109} = 12{,}5\%
```

O teste de Wilcoxon emparelhado não distingue os dois primeiros (valor-p 0,383) e distingue o modelo com feriado (valor-p 7 × 10⁻¹²). As origens partilham dados de treino e as janelas sobrepõem-se, por isso estes valores-p são aproximados.

## Comparação de AIC

O SARIMA em ln tem AICc corrigido de 19 205,01, contra 19 347,11 na escala original: 142 pontos abaixo. A correção das previsões, $e^{\sigma_h^2/2}$, com $\sigma_h$ entre 0,205 e 0,225, sobe-as entre 2,1% e 2,6%.

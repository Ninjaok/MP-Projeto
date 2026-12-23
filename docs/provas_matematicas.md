# Provas matemáticas e cálculo dos resultados

Cada secção mostra de onde vem um resultado: a definição, a demonstração quando existe e a conta com os dados. A configuração do código está em [`informacoes_tecnicas.md`](informacoes_tecnicas.md). Notação: $y_t$ são as admissões no dia $t$, $T$ o último dia de treino, $h$ o horizonte e $m = 7$.

## 1. As temperaturas estão trocadas

Numa série de temperaturas diárias tem de ser mínima ≤ média ≤ máxima. Nos dados lidos, "média" < "mínima" em **2922 de 2922** dias, logo a hipótese de que as colunas estão corretas é falsa.

Se os nomes estiverem trocados, a verdadeira média deve ficar perto do ponto médio (mínima + máxima)/2. A distância média a esse ponto é −4,43 °C sem a troca e −0,32 °C com a troca. Isto apoia a troca, mas não a prova: a causa deve ser confirmada com quem forneceu os dados.

## 2. Partículas: interpolação linear

O PM2.5 está contido no PM10, logo PM2.5 ≤ PM10. A condição falha em 13 dias. Para um dia omisso $t$ entre os dias válidos $a < t < b$:

```math
\hat x_t = x_a + \frac{t-a}{b-a}\,(x_b - x_a)
```

## 3. Estatísticas descritivas das admissões

Com $n = 2922$ e $\sum y_t = 101068$:

```math
\bar y = \frac{101068}{2922} = 34{,}589, \qquad s^2 = \frac{\sum (y_t-\bar y)^2}{n-1} = \frac{496537{,}5}{2921} = 169{,}99, \qquad s = 13{,}038
```

O coeficiente de variação é $s/\bar y = 0{,}377$. A mediana é 35.

## 4. Regra dos outliers

Com $Q_1 = 23$ e $Q_3 = 45$, a amplitude interquartil é $IQ = 22$ e os limites são

```math
[\,Q_1 - 1{,}5\,IQ,\; Q_3 + 1{,}5\,IQ\,] = [-10,\; 78]
```

Todos os valores estão entre 9 e 76, por isso a série original não tem outliers.

## 5. Autocorrelação

```math
r_k = \frac{\sum_{t=k+1}^{n} (y_t-\bar y)(y_{t-k}-\bar y)}{\sum_{t=1}^{n} (y_t-\bar y)^2}
```

| k | Numerador | r |
| ---: | ---: | ---: |
| 1 | 211 287,8 | 0,426 |
| 7 | 372 903,0 | 0,751 |

O valor alto em $k = 7$ é a sazonalidade semanal.

## 6. Decomposição aditiva

O modelo é $y_t = T_t + S_t + R_t$, com $S_t = S_{t+7}$ e $\sum_{j=0}^{6} S_{t+j} = 0$.

**Proposição.** A média móvel centrada de 7 dias elimina a sazonalidade.

**Prova.** Como $S$ tem período 7 e sete dias consecutivos percorrem um período completo,

```math
\frac17 \sum_{j=-3}^{3} S_{t+j} = \frac17 \sum_{j=0}^{6} S_{j} = 0 \qquad \blacksquare
```

Por isso $\hat T_t = \frac17\sum_{j=-3}^{3} y_{t+j}$. O efeito de cada dia é a média de $y_t - \hat T_t$ nesse dia da semana, centrada para somar zero.

| | seg | ter | qua | qui | sex | sáb | dom |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $\hat S$ | 6,98 | 7,77 | 4,93 | 4,40 | 3,68 | −14,50 | −13,26 |

**Exemplo: 09/02/2016, terça-feira.** Os sete dias centrados são 27, 23, 58, **14**, 52, 39 e 44:

```math
\hat T = \frac{257}{7} = 36{,}71, \qquad \hat R = 14 - 36{,}71 - 7{,}77 = -30{,}48
```

É o maior resíduo negativo e um dia de Carnaval.

## 7. A diferenciação sazonal elimina um padrão fixo

Com $\nabla_7 y_t = y_t - y_{t-7}$ e $S_t = S_{t-7}$:

```math
\nabla_7 y_t = \nabla_7 T_t + (S_t - S_{t-7}) + \nabla_7 R_t = \nabla_7 T_t + \nabla_7 R_t \qquad \blacksquare
```

Nos dados, o desvio padrão desce de 12,91 para 8,62. Uma segunda diferença ($\nabla$) sobe-o para 11,06, sinal de sobrediferenciação, daí $d = 0$ e $D = 1$.

## 8. Porque se usa o logaritmo

**Proposição.** Se o desvio padrão de $Y$ é proporcional ao nível, $\sigma_Y = c\,\mu$, então $\ln Y$ tem variância aproximadamente constante.

**Prova.** Pela aproximação de Taylor de primeira ordem, $\ln Y \approx \ln\mu + (Y-\mu)/\mu$. Logo

```math
\operatorname{Var}(\ln Y) \approx \frac{\operatorname{Var}(Y)}{\mu^2} = \frac{c^2\mu^2}{\mu^2} = c^2 \qquad \blacksquare
```

O desvio padrão de $\nabla_7 y_t$ é 9,57 nos dias úteis e 5,59 ao fim de semana; o de $\nabla_7 \ln y_t$ é 0,262 e 0,267.

## 9. Métodos simples

### 9.1 A média minimiza o erro quadrático

```math
\sum (y_t - c)^2 = \sum (y_t-\bar y)^2 + n(\bar y - c)^2
```

O termo cruzado $2(\bar y - c)\sum (y_t - \bar y)$ é zero. O mínimo é atingido em $c = \bar y$. $\blacksquare$ No treino, $\bar y = 34{,}55$.

### 9.2 Deriva

A inclinação média das variações é uma soma telescópica:

```math
\frac{1}{T-1}\sum_{t=2}^{T}(y_t - y_{t-1}) = \frac{y_T - y_1}{T-1} = \frac{66-30}{2911} = 0{,}0124
```

Logo $\hat y_{T+h} = y_T + 0{,}0124\,h$, a reta que une a primeira à última observação.

### 9.3 Naïve sazonal e a variância do erro

$\hat y_{T+h} = y_{T+h-7(k+1)}$, com $k = \lfloor (h-1)/7 \rfloor$.

**Proposição.** Se $y_t = y_{t-7} + e_t$, com $e_t$ independentes de variância $\sigma^2$, então $\operatorname{Var}(y_{T+h}-\hat y_{T+h}) = (k+1)\sigma^2$.

**Prova.** Aplicando a recursão $k+1$ vezes:

```math
y_{T+h} - \hat y_{T+h} = \sum_{j=0}^{k} e_{T+h-7j}
```

É uma soma de $k+1$ erros independentes. $\blacksquare$ Com $\hat\sigma = 8{,}62$, a amplitude do intervalo a 95% é $2 \cdot 1{,}96 \cdot 8{,}62 = 33{,}8$ para $h \le 7$ e $33{,}8\sqrt2 = 47{,}8$ para $h \ge 8$.

### 9.4 Erros no teste

| Dia | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Observado | 53 | 45 | 29 | 32 | 38 | 57 | 55 | 50 | 53 | 39 |
| Previsto | 57 | 51 | 20 | 32 | 49 | 54 | 66 | 57 | 51 | 20 |
| Erro | −4 | −6 | 9 | 0 | −11 | 3 | −11 | −7 | 2 | 19 |

```math
ME = -0{,}6, \quad RMSE = \sqrt{\tfrac{798}{10}} = 8{,}933, \quad MAE = 7{,}2, \quad MAPE = 17{,}26\%
```

**Nota.** $RMSE \ge MAE$ sempre, porque $\operatorname{Var}(|e|) = \overline{e^2} - (\overline{|e|})^2 \ge 0$.

## 10. Alisamento exponencial

### 10.1 Pesos exponenciais

Com $\ell_t = \alpha y_t + (1-\alpha)\ell_{t-1}$, substituindo sucessivamente:

```math
\ell_t = \alpha\sum_{j=0}^{t-1}(1-\alpha)^j y_{t-j} + (1-\alpha)^t \ell_0 \qquad \blacksquare
```

O peso de uma observação decai geometricamente com a idade.

### 10.2 Holt-Winters aditivo

```math
\begin{aligned}
\ell_t &= \alpha (y_t - s_{t-7}) + (1-\alpha)(\ell_{t-1}+b_{t-1})\\
b_t &= \beta^*(\ell_t-\ell_{t-1}) + (1-\beta^*)\,b_{t-1}\\
s_t &= \gamma (y_t - \ell_{t-1} - b_{t-1}) + (1-\gamma)\,s_{t-7}\\
\hat y_{t+h} &= \ell_t + h\,b_t + s_{t+h-7(k+1)}
\end{aligned}
```

Os parâmetros minimizam a soma dos quadrados dos erros no treino: $\alpha = 0{,}124$, $\beta^* = 0{,}000$, $\gamma = 0{,}081$. Como $\beta^* = 0$, a tendência não se atualiza, e a variante sem tendência dá quase as mesmas previsões.

## 11. SARIMA

### 11.1 Modelo e forma recursiva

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

### 11.2 Regresso à escala original: média lognormal

**Proposição.** Se $Z \sim N(\mu, \sigma^2)$, então $E[e^Z] = e^{\mu+\sigma^2/2}$.

**Prova.**

```math
E[e^Z] = \int \frac{e^z}{\sigma\sqrt{2\pi}}\, e^{-\frac{(z-\mu)^2}{2\sigma^2}} dz
```

Completando o quadrado no expoente:

```math
z - \frac{(z-\mu)^2}{2\sigma^2} = \mu + \frac{\sigma^2}{2} - \frac{(z-\mu-\sigma^2)^2}{2\sigma^2}
```

O integral que resta é o de uma densidade normal, que vale 1. $\blacksquare$

Assim, $e^{\mu}$ é a mediana de $Y$ e a média é maior. Com $\sigma_h$ entre 0,205 e 0,225, a correção $e^{\sigma_h^2/2}$ sobe as previsões entre 2,1% e 2,6%.

### 11.3 Comparar AIC entre escalas

**Proposição.** $AIC_Y = AIC_{\ln Y} + 2\sum \ln Y_t$.

**Prova.** Pela mudança de variável, $f_Y(y) = f_{\ln Y}(\ln y)\cdot \frac1y$. Logo $\ln L_Y = \ln L_{\ln Y} - \sum \ln y_t$. Como $AIC = -2\ln L + 2k$, obtém-se o resultado. $\blacksquare$

Também $AICc = AIC + \frac{2k(k+1)}{n-k-1}$. O SARIMA em ln tem AICc corrigido de 19 205,01, contra 19 347,11 na escala original: 142 pontos abaixo.

## 12. Efeito dos feriados

No modelo $\ln Y_t = \beta F_t + \eta_t$, com $F_t \in \{0, 1\}$, para o mesmo $\eta_t$:

```math
\frac{Y_t(F=1)}{Y_t(F=0)} = e^{\beta} = e^{-0{,}693} = 0{,}500
```

Num feriado em dia útil, as admissões ficam em metade.

## 13. Diagnóstico dos resíduos

```math
Q = n(n+2)\sum_{k=1}^{L}\frac{r_k^2}{n-k}, \qquad JB = \frac{n}{6}\left(S^2 + \frac{(K-3)^2}{4}\right)
```

$Q$ compara-se com um qui-quadrado de $L$ menos o número de parâmetros; $JB$ com um qui-quadrado de 2 graus de liberdade.

| Modelo | Ljung-Box (L = 14) | Jarque-Bera | Conclusão |
| --- | --- | ---: | --- |
| Holt-Winters aditivo | Q = 74,5; valor-p 1,7 × 10⁻¹¹ | 284,6 | Há autocorrelação e não há normalidade |
| SARIMA em ln | valor-p 0,464 | 705 | Sem autocorrelação, não normal |
| SARIMA em ln com feriado | valor-p 0,819 | 180 | Sem autocorrelação, mais perto da normal |

Não rejeitar um teste não prova a hipótese nula; indica apenas que os dados não a contrariam.

## 14. Validação cruzada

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

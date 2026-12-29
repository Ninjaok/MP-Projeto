# Figuras · 2ª Parte - Análise e caracterização da série alvo

[← 1ª Parte](parte1.md) · [Índice das figuras](README.md) · [3ª Parte →](parte3.md)

- [Ponto 3. Análise descritiva e outliers](#ponto-3-análise-descritiva-e-outliers)
- [Ponto 4. Cronograma e correlograma](#ponto-4-cronograma-e-correlograma)
- [Ponto 5. Estacionariedade](#ponto-5-estacionariedade)
- [Ponto 6. Decomposição clássica e STL](#ponto-6-decomposição-clássica-e-stl)
- [Ponto 7. Outliers reavaliados](#ponto-7-outliers-reavaliados)

## Ponto 3. Análise descritiva e outliers

### Boxplots das variáveis

<table>
  <tr>
    <td align="center"><img src="../../figures/parte2/ponto3/boxplot_no2.png" alt="Boxplot: NO2"></td>
    <td align="center"><img src="../../figures/parte2/ponto3/boxplot_pm10.png" alt="Boxplot: PM10"></td>
  </tr>
  <tr>
    <td align="center"><img src="../../figures/parte2/ponto3/boxplot_pm25.png" alt="Boxplot: PM2.5"></td>
    <td align="center"><img src="../../figures/parte2/ponto3/boxplot_temperatura_minima.png" alt="Boxplot: temperatura mínima"></td>
  </tr>
  <tr>
    <td align="center"><img src="../../figures/parte2/ponto3/boxplot_temperatura_media.png" alt="Boxplot: temperatura média"></td>
    <td align="center"><img src="../../figures/parte2/ponto3/boxplot_temperatura_maxima.png" alt="Boxplot: temperatura máxima"></td>
  </tr>
  <tr>
    <td align="center"><img src="../../figures/parte2/ponto3/boxplot_humidade.png" alt="Boxplot: humidade relativa"></td>
    <td align="center"><img src="../../figures/parte2/ponto3/boxplot_pressao.png" alt="Boxplot: pressão à superfície"></td>
  </tr>
  <tr>
    <td align="center"><img src="../../figures/parte2/ponto3/boxplot_vento.png" alt="Boxplot: velocidade do vento"></td>
    <td align="center"><img src="../../figures/parte2/ponto3/boxplot_admissoes.png" alt="Boxplot: admissões diárias"></td>
  </tr>
</table>

### Rosa dos ventos da direção do vento

<p align="center"><img src="../../figures/parte2/ponto3/rosa_dos_ventos.png" alt="Rosa dos ventos da direção do vento" width="90%"></p>

### Admissões por dia da semana

<p align="center"><img src="../../figures/parte2/ponto3/dia_semana.png" alt="Admissões por dia da semana" width="90%"></p>

### Admissões por mês

<p align="center"><img src="../../figures/parte2/ponto3/mes.png" alt="Admissões por mês" width="90%"></p>

### Outliers das variáveis explicativas ao longo do tempo

<p align="center"><img src="../../figures/parte2/ponto3/outliers_pressao.png" alt="Outliers: pressão à superfície" width="90%"></p>

<p align="center"><img src="../../figures/parte2/ponto3/outliers_pm10.png" alt="Outliers: PM10" width="90%"></p>

<p align="center"><img src="../../figures/parte2/ponto3/outliers_pm25.png" alt="Outliers: PM2.5" width="90%"></p>

<p align="center"><img src="../../figures/parte2/ponto3/outliers_humidade.png" alt="Outliers: humidade relativa" width="90%"></p>

<p align="center"><img src="../../figures/parte2/ponto3/outliers_vento.png" alt="Outliers: velocidade do vento" width="90%"></p>


## Ponto 4. Cronograma e correlograma

### Cronograma de 2009 a 2016

<p align="center"><img src="../../figures/parte2/ponto4/cronograma_completo.png" alt="Cronograma de 2009 a 2016" width="90%"></p>

### Cronograma de janeiro a março de 2015

<p align="center"><img src="../../figures/parte2/ponto4/cronograma_2015.png" alt="Cronograma de janeiro a março de 2015" width="90%"></p>

### Correlograma até 49 dias

<p align="center"><img src="../../figures/parte2/ponto4/correlograma_49.png" alt="Correlograma até 49 dias" width="90%"></p>

### Correlograma até 730 dias

<p align="center"><img src="../../figures/parte2/ponto4/correlograma_730.png" alt="Correlograma até 730 dias" width="90%"></p>

### Gráfico sazonal e variância móvel

<p align="center"><img src="../../figures/parte2/ponto4/sazonal.png" alt="Gráfico sazonal" width="90%"></p>

<p align="center"><img src="../../figures/parte2/ponto4/variancia_movel.png" alt="Média e desvio padrão móveis" width="90%"></p>


## Ponto 5. Estacionariedade

Este ponto não tem figuras.

## Ponto 6. Decomposição clássica e STL

### Decomposição clássica

<p align="center"><img src="../../figures/parte2/ponto6/classica_admissoes.png" alt="Decomposição clássica: admissões" width="90%"></p>

<p align="center"><img src="../../figures/parte2/ponto6/classica_tendencia.png" alt="Decomposição clássica: tendência" width="90%"></p>

<p align="center"><img src="../../figures/parte2/ponto6/classica_sazonalidade.png" alt="Decomposição clássica: sazonalidade semanal" width="90%"></p>

<p align="center"><img src="../../figures/parte2/ponto6/classica_residuo.png" alt="Decomposição clássica: resíduo" width="90%"></p>

### Decomposição STL

<p align="center"><img src="../../figures/parte2/ponto6/stl_admissoes.png" alt="Decomposição STL: admissões" width="90%"></p>

<p align="center"><img src="../../figures/parte2/ponto6/stl_tendencia.png" alt="Decomposição STL: tendência" width="90%"></p>

<p align="center"><img src="../../figures/parte2/ponto6/stl_sazonalidade.png" alt="Decomposição STL: sazonalidade semanal" width="90%"></p>

<p align="center"><img src="../../figures/parte2/ponto6/stl_residuo.png" alt="Decomposição STL: resíduo" width="90%"></p>

### Decomposição MSTL

<p align="center"><img src="../../figures/parte2/ponto6/mstl_admissoes.png" alt="Decomposição MSTL: admissões" width="90%"></p>

<p align="center"><img src="../../figures/parte2/ponto6/mstl_tendencia.png" alt="Decomposição MSTL: tendência" width="90%"></p>

<p align="center"><img src="../../figures/parte2/ponto6/mstl_sazonal_semanal.png" alt="Decomposição MSTL: sazonalidade semanal" width="90%"></p>

<p align="center"><img src="../../figures/parte2/ponto6/mstl_sazonal_anual.png" alt="Decomposição MSTL: sazonalidade anual" width="90%"></p>

<p align="center"><img src="../../figures/parte2/ponto6/mstl_residuo.png" alt="Decomposição MSTL: resíduo" width="90%"></p>


## Ponto 7. Outliers reavaliados

### Resíduos das decomposições

<p align="center"><img src="../../figures/parte2/ponto7/residuos_decomposicoes.png" alt="Resíduos das decomposições" width="90%"></p>

### Resíduo da STL com os outliers assinalados

<p align="center"><img src="../../figures/parte2/ponto7/outliers_stl.png" alt="Resíduo da STL com os outliers assinalados" width="90%"></p>

---

[← 1ª Parte](parte1.md) · [Índice das figuras](README.md) · [3ª Parte →](parte3.md)

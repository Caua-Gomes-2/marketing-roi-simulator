# Simulador de ROI de Campanhas de Marketing Digital
#
# Este notebook apresenta uma análise exploratória e simulações de cenários
# para apoiar decisões de alocação de orçamento em campanhas de marketing digital.
#
# Perguntas respondidas:
# - Quais canais apresentam melhor desempenho relativo?
# - Onde o orçamento está sendo mal alocado?
# - Como decisões simples podem reduzir prejuízo operacional?

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")

df = pd.read_parquet("../data/processed/marketing_campanhas_enriched.parquet")
cenarios = pd.read_parquet("../data/processed/simulacao_cenarios_resumo.parquet")

df.head()

# Visão Geral do Dataset
#
# Os dados representam campanhas simuladas por canal ao longo do tempo,
# incluindo custo, receita, conversões e métricas de eficiência.
df.describe()

# ROI por Canal
#
# Comparação do retorno médio sobre investimento entre os canais analisados.

roi_canal = (
    df.groupby("canal", as_index=False)
      .agg(roi=("roi", "mean"))
      .sort_values("roi", ascending=False)
)

plt.figure(figsize=(7,4))
sns.barplot(data=roi_canal, x="canal", y="roi")
plt.title("ROI médio por canal")
plt.ylabel("ROI")
plt.xlabel("")
plt.show()

# Interpretação
#
# Observa-se que todos os canais apresentam ROI negativo, indicando um cenário
# de investimento voltado a crescimento e aquisição de mercado.
#
# TikTok Ads apresenta o melhor desempenho relativo, enquanto Afiliados
# apresenta o pior ROI médio.



# CAC por Canal
#
# Análise do custo médio por aquisição entre os canais.

cac_canal = (
    df.groupby("canal", as_index=False)
      .agg(cac=("cac", "mean"))
      .sort_values("cac")
)

plt.figure(figsize=(7,4))
sns.barplot(data=cac_canal, x="canal", y="cac")
plt.title("CAC médio por canal")
plt.ylabel("CAC")
plt.xlabel("")
plt.show()

# Observação
#
# Canais com CAC mais elevado tendem a pressionar negativamente o ROI,
# especialmente quando a taxa de conversão não acompanha o aumento de custo.


# Receita versus Custo por Canal
#
# Comparação entre o volume total investido e a receita gerada.

rc = (
    df.groupby("canal", as_index=False)
      .agg(custo=("custo", "sum"), receita=("receita", "sum"))
)

rc_melt = rc.melt(id_vars="canal", value_vars=["custo", "receita"])

plt.figure(figsize=(7,4))
sns.barplot(data=rc_melt, x="canal", y="value", hue="variable")
plt.title("Receita vs Custo por Canal")
plt.ylabel("Valor total")
plt.xlabel("")
plt.show()

# Simulação de Cenários de Alocação de Orçamento
#
# Foram simulados diferentes cenários de redistribuição de orçamento
# com foco em redução de prejuízo e melhoria do ROI total.

plt.figure(figsize=(7,4))
sns.barplot(data=cenarios, x="cenario", y="roi_total")
plt.xticks(rotation=45, ha="right")
plt.title("ROI total por cenário")
plt.ylabel("ROI")
plt.xlabel("")
plt.show()

# Conclusão
#
# A análise demonstrou que a redistribuição de orçamento entre canais,
# priorizando aqueles com melhor desempenho relativo, é capaz de reduzir
# significativamente o prejuízo operacional.
#
# No entanto, os resultados indicam que realocação de verba, por si só,
# não é suficiente para gerar ROI positivo.
#
# Para alcançar break-even ou lu2cratividade, são necessárias ações
# adicionais de eficiência, como melhoria de conversão e redução de CAC.


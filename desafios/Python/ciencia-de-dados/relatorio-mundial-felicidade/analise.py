
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('2019.csv', sep=',')

# Normalização dos nomes das colunas
df.columns = df.columns.str.replace('\n', ' ', regex=False)

# Medidas de tendência central
mean_score = df['Ladder'].mean()
df.rename(columns={'Log of GDP per capita': 'PIB per capita'}, inplace=True)
median_pib = df['PIB per capita'].median()
mode_social_support = df['Social support'].mode()[0]

# Medidas de dispersão
std_dev_score = df['Ladder'].std()
variance_healthy_life = df['Healthy life expectancy'].var()

amplitude_freedom = (
    df['Freedom'].max() - df['Freedom'].min()
)

iqr_generosity = (
    df['Generosity'].quantile(0.75)
    - df['Generosity'].quantile(0.25)
)

# Matriz de correlação
corrmap = df.corr(method='spearman', numeric_only=True)

# Visualização
plt.figure(figsize=(12, 8))
sns.heatmap(corrmap, annot=True, cmap='coolwarm', fmt='.2f')

plt.title('Matriz de Correlação - 2019')
plt.tight_layout()
plt.show()

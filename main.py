import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Importação e compreensão dos dados:
# pd.set_option('display.max_columns', None) # Permite visualizar todas as colunas do DataFrame
df = pd.read_csv('./Sample - Superstore.csv', encoding='latin-1')
#print(df.head())

# 2. Tratamento e preparação dos dados:
# 2.1. Verificação e tratamento de valores nulos/duplicados:
# print(df.isnull().sum())
# print(df.duplicated().sum()) 
# Não temos dados nulos ou duplicados.

# 2.2. Conversão de tipos de dados:
# print(f"Tipos de dados:\n{df.dtypes}")
# print(f"Primeiras linhas do DataFrame:\n{df.head()}")
# Identifiquei que as colunas 'Order Date' e 'Ship Date' estão como strings, então vamos convertê-las para datetime:
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])
# print(f"Novos tipos de dados:\n{df.dtypes}")

# 2.3. Organização e padronização das colunas:
# Renomeando colunas para facilitar o acesso:
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
# print(f"DataSet após padronização:\n{df.head()}")

# 2.4. Identificação e tratamento de possíveis outliers:
# print(f"Resumo estatístico:\n{df.describe()}")
# Cria limites usando quantis (ex: top 5% são considerados 'baleias')
limite_superior = df['profit'].quantile(0.95)
# Cria uma nova coluna categorizando os tipos de lucro com base nos limites definidos:
condicoes = [
    (df['profit'] < 0),
    (df['profit'] >= 0) & (df['profit'] <= limite_superior),
    (df['profit'] > limite_superior)
]
categorias = ['Prejuízo', 'Normal', 'Extremo (Baleia)']
df['categoria_lucro'] = np.select(condicoes, categorias, default='Outro')
# print(f"DataSet com nova coluna de categoria de lucro:\n{df.head()}")

# 3. Análise exploratória dos dados:
# 3.1 Análise de prejuízos ao longo do tempo:

# Filtra apenas os registros de prejuízo
df_prejuizo = df[df['categoria_lucro'] == 'Prejuízo'].copy()

# Cria uma coluna 'mes_ano' para agrupar os dados por mês e ano utilizando o df_prejuizo.
df_prejuizo['mes_ano'] = df_prejuizo['order_date'].dt.strftime('%Y-%m')

# Agrupa os dados por mês e ano, somando os prejuízos de cada mês.
agg_mes = df_prejuizo.groupby('mes_ano')['profit'].sum().reset_index()

# Criar o Gráfico de Linhas
sns.set_style('whitegrid')
plt.figure(figsize=(12, 5))
sns.lineplot(data=agg_mes, x='mes_ano', y='profit', color='#C44E52', marker='o', linewidth=2)

# Configurações de texto
plt.title('Evolução do Valor Total de Prejuízo por Mês', fontsize=14, pad=15)
plt.xlabel('Mês e Ano')
plt.ylabel('Prejuízo Total (US$)')

# Rotacionar as datas em 45 graus para os textos não ficarem sobrepostos
plt.xticks(rotation=45) 

# Ajustar o layout e exibir
plt.tight_layout()
plt.show()

# Gráfico de barras para analisar a relação entre desconto e lucro.
sns.set_style('whitegrid')
df['faixa_desconto'] = pd.cut(df['discount'], bins=[0, 0.10, 0.20, 0.30, 0.40, 0.50, 1.0], 
                              labels=['Até 10%', '11% a 20%', '21% a 30%', '31% a 40%', '41% a 50%', 'Acima de 50%'])

# Cria e mostra o gráfico de barras
sns.barplot(data=df, x='faixa_desconto', y='profit', errorbar=None)
plt.title('Lucro por Faixa de Desconto')
plt.xlabel('Faixa de Desconto')
plt.ylabel('Média de Lucro')
plt.show()
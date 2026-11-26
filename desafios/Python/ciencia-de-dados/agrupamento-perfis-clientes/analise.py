from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

df = pd.read_csv('Mall_Customers.csv')
# Selecionar as variáveis para a clusterização
df = df.drop(['CustomerID', 'Gender'], axis=1)
# Executar o algoritmo K-means
kmeans = KMeans(n_clusters=5, random_state=42)
kmeans.fit(df)
# Adicionar os rótulos dos clusters ao DataFrame original
df['Cluster'] = kmeans.labels_
sns.pairplot(df, hue="Cluster", palette="Dark2")
plt.show()


import pandas as pd
import matplotlib.pyplot as plt
import os
import seaborn as sns

# Criar pasta para guardar os gráficos
if not os.path.exists("graficos"):
    os.makedirs("graficos")

# Carregar dataset limpo
df = pd.read_csv("Teen_Mental_Health_Clean.csv")

print("\n--- Distribuição da variável alvo ---")
print(df["depression_label"].value_counts())

print("\n--- Percentagem da variável alvo ---")
print(df["depression_label"].value_counts(normalize=True) * 100)

# 1. Distribuição da idade
plt.figure(figsize=(6, 4))
plt.hist(df["age"], bins=7)
plt.title("Distribuição da Idade")
plt.xlabel("Idade")
plt.ylabel("Frequência")
plt.savefig("graficos/idade_distribution.png")
plt.show()

# 2. Uso diário de redes sociais
plt.figure(figsize=(6, 4))
plt.hist(df["daily_social_media_hours"], bins=10)
plt.title("Horas Diárias em Redes Sociais")
plt.xlabel("Horas")
plt.ylabel("Frequência")
plt.savefig("graficos/social_media_hours.png")
plt.show()

# 3. Distribuição do nível de stress
plt.figure(figsize=(6, 4))
plt.hist(df["stress_level"], bins=10)
plt.title("Distribuição do Nível de Stress")
plt.xlabel("Nível de Stress")
plt.ylabel("Frequência")
plt.savefig("graficos/stress_level.png")
plt.show()

# 4. Distribuição do nível de ansiedade
plt.figure(figsize=(6, 4))
plt.hist(df["anxiety_level"], bins=10)
plt.title("Distribuição do Nível de Ansiedade")
plt.xlabel("Nível de Ansiedade")
plt.ylabel("Frequência")
plt.savefig("graficos/anxiety_level.png")
plt.show()

# 5. Distribuição da variável depressão
plt.figure(figsize=(6, 4))
df["depression_label"].value_counts().plot(kind="bar")
plt.title("Distribuição da Variável Depressão")
plt.xlabel("Depressão")
plt.ylabel("Número de Registos")
plt.savefig("graficos/depression_distribution.png")
plt.show()

# 6. Distribuição por género
plt.figure(figsize=(6, 4))
df["gender"].value_counts().plot(kind="bar")
plt.title("Distribuição por Género")
plt.xlabel("Género")
plt.ylabel("Quantidade")
plt.savefig("graficos/gender_distribution.png")
plt.show()

# 7. Plataformas utilizadas
plt.figure(figsize=(8, 5))
df["platform_usage"].value_counts().plot(kind="bar")
plt.title("Plataformas de Redes Sociais Utilizadas")
plt.xlabel("Plataforma")
plt.ylabel("Quantidade")
plt.savefig("graficos/platform_distribution.png")
plt.show()

# 8. Correlação entre variáveis numéricas
corr = df.select_dtypes(include=["int64", "float64"]).corr()

print("\n--- Correlação com depressão ---")
print(corr["depression_label"].sort_values(ascending=False))

plt.figure(figsize=(10, 8))
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Matriz de Correlação")
plt.savefig("graficos/correlation_matrix.png")
plt.show()
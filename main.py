import pandas as pd

# 1. Carregar dataset
df = pd.read_csv("Teen_Mental_Health_Dataset.csv")

# 2. Ver primeiras linhas
print("\n--- Primeiras linhas ---")
print(df.head())

# 3. Informações gerais
print("\n--- Informações do dataset ---")
print(df.info())

# 4. Estatísticas descritivas
print("\n--- Estatísticas descritivas ---")
print(df.describe())

# 5. Ver dimensões
print("\n--- Dimensão do dataset ---")
print(f"Linhas: {df.shape[0]}")
print(f"Colunas: {df.shape[1]}")

# 6. Ver colunas
print("\n--- Colunas ---")
print(df.columns.tolist())

# 7. Valores nulos
print("\n--- Valores nulos por coluna ---")
print(df.isnull().sum())

# 8. Duplicados
print("\n--- Registos duplicados ---")
print(df.duplicated().sum())

## PRÉ PROCESSAMENTO
# remover duplicados
df = df.drop_duplicates()

# tratar valores nulos
df = df.dropna()

# guardar dataset limpo
df.to_csv("Teen_Mental_Health_Clean.csv", index=False)
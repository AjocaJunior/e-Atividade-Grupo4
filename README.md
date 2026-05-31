# e-Atividade Grupo 4

## Business Intelligence – Universidade Aberta

### Pré-processamento e Análise Exploratória de Dados

#### Tema

A Relação Entre o Uso de Redes Sociais e Saúde Mental de Adolescentes

### Objetivo

Este projeto tem como objetivo realizar o pré-processamento e a análise exploratória de um conjunto de dados sobre saúde mental de adolescentes, identificando possíveis relações entre:

* Uso de redes sociais;
* Níveis de ansiedade;
* Níveis de stress;
* Horas de sono;
* Atividade física;
* Desempenho académico;
* Diagnóstico de depressão.

### Dataset

Teen Mental Health Dataset

Fonte:
https://www.kaggle.com/datasets/algozee/teenager-menthal-healy

### Estrutura do Projeto

* `main.py` – carregamento e pré-processamento dos dados
* `analysis.py` – análise exploratória e geração de gráficos
* `Teen_Mental_Health_Dataset.csv` – dataset original
* `Teen_Mental_Health_Clean.csv` – dataset tratado
* `/graficos` – gráficos gerados automaticamente

### Tecnologias Utilizadas

* Python 3
* Pandas
* Matplotlib
* Seaborn

### Como Executar

Instalar dependências:

```bash
pip install pandas matplotlib seaborn
```

Executar pré-processamento:

```bash
python main.py
```

Executar análise exploratória:

```bash
python analysis.py
```

### Resultados Produzidos

O sistema gera automaticamente:

* Distribuição da idade
* Distribuição por género
* Distribuição da variável depressão
* Distribuição do nível de stress
* Distribuição do nível de ansiedade
* Distribuição do uso diário de redes sociais
* Distribuição das plataformas utilizadas
* Matriz de correlação entre variáveis

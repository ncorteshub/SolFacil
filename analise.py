import pandas as pd
print(pd.__version__)

import matplotlib
matplotlib.use('Agg')

import matplotlib.pyplot as plt
print('instalado e funcionando')

df = pd.read_excel(r"C:\Users\Natan\Downloads\vgsales.xlsx")

# 1- Carregamento e Limpeza
df['Ano'] = pd.to_numeric(df['Ano'], errors='coerce')
df = df.dropna(subset=['Ano'])
df['Ano'] = df['Ano'].astype(int)

# 2- Análise Descritiva
genero_vendas = df.groupby('Gênero')['Vendas Globais (milhões)'].sum().sort_values(ascending=False)
print(genero_vendas.head(20))

plataforma_contagem = df['Plataforma'].value_counts()
print(plataforma_contagem.head(20))

def classificar_decada(ano):
    if 1990 <= ano <= 1999:
        return 'Anos 90'
    elif 2000 <= ano <= 2009:
        return 'Anos 2000'
    elif 2010 <= ano <= 2016:
        return 'Anos 2010'
    else:
        return 'Outro'

df['Decada'] = df['Ano'].apply(classificar_decada)
print(df[['Nome', 'Ano', 'Decada']].head(20))


# 3- Visualização de Dados: Gráfico de barras com os 5 gêneros mais vendidos
top5_generos = genero_vendas.head(5)


plt.figure(figsize=(8,5))
top5_generos.sort_values().plot(kind='barh', color='lightgreen')

plt.title('Top 5 Gêneros Mais Vendidos Globalmente')
plt.xlabel('Vendas Globais (milhões)')
plt.ylabel('Gênero')
plt.tight_layout()

# Salva o gráfico como imagem
plt.savefig(r"C:\VSCode pasta\Solfacil\grafico_generos.png")

print("✅ Gráfico salvo com sucesso em: C:\\VSCode pasta\\Solfacil\\grafico_generos.png")

# descobrir que da pra fazer o ETL utilizando bibliotevas e codigos em python e 
# criação de graficos






import csv

def ler_dados_normalizados(arquivo_csv):
    dados = []
    with open(arquivo_csv, encoding='utf-8-sig') as f:
        reader = csv.DictReader(f, delimiter=';')      
        for row in reader:
            dados.append({
                'codigo': row['Código Município'],
                'uf': row['Nome da Unidade da Federação'],
                'esperanca_vida': float(row['Esperança de vida ao nascer'].replace(',', '.')),
                'mortalidade_infantil': float(row['Mortalidade infantil'].replace(',', '.'))
            }) 
    return dados  

def salvar_top10(dados, chave, arquivo_saida, maior=True):
    dados_ordenados = sorted(dados, key=lambda x: x[chave], reverse=maior)
    top10 = dados_ordenados[:10]
    with open(arquivo_saida, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=top10[0].keys())
        writer.writeheader()
        writer.writerows(top10)

dados = ler_dados_normalizados('IDH2010.csv')

salvar_top10(dados, 'esperanca_vida', 'maior_esperanca_vida.csv', maior=True)
salvar_top10(dados, 'esperanca_vida', 'menor_esperanca_vida.csv', maior=False)
salvar_top10(dados, 'mortalidade_infantil', 'maior_mortalidade_infantil.csv', maior=True)
salvar_top10(dados, 'mortalidade_infantil', 'menor_mortalidade_infantil.csv', maior=False)

print("Arquivos CSV gerados com sucesso!")

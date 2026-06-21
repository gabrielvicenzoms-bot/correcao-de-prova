from pathlib import Path

# Pega o diretório exato onde este arquivo Python está localizado
diretorio_atual = Path(__file__).parent

# Junta o caminho do diretório com o nome do arquivo
candidatos = diretorio_atual / 'candidatos.txt' 

#lista de candidatos com os ids, nome e resposta
gabarito = diretorio_atual / 'gabarito.txt'

#lista das respostas corretas
# .read_text() lê o arquivo, .strip() remove espaços e .split(',') separa pelas vírgulas
respostas_gabarito = gabarito.read_text(encoding='utf-8').strip().split(',')
#Lê o arquivo
with open(candidatos, 'r', encoding='utf-8') as arquivo:
    candidatos = arquivo.readlines()
resultados = []

for candidatos in candidatos:
    candidatos = candidatos.strip()

    # Divide a linha pelas vírgulas
    dados = candidatos.split(',')
    
    id_candidato = dados[0]
    
    nome_candidato = dados[1]
    
    respostas_candidato = dados[2:] # Pega do índice 2 até o fim da linha
    
    nota = 0
    
    #vai ser usado o zip
    #A função zip() pode ser usada para combinar elementos de duas ou mais listas. 
    #basicamente, combina as listas
    #  Compara as respostas usando o zip()
    # O zip combina a resposta 1 do candidato com a resposta 1 do gabarito, e assim por diante
    for resp_cand, resp_gab in zip(respostas_candidato, respostas_gabarito):
    
        if resp_cand == resp_gab:
            nota += 1
    resultados.append([id_candidato, nome_candidato, nota])
    
    print(f"ID: {id_candidato} | Nome: {nome_candidato:<20} | Nota: {nota:02d}/20")

# Gera o classificacao.txt

with open('classificacao.txt', 'w', encoding='utf-8') as saida:
    for r in resultados:
        saida.write(f"{r[0]},{r[1]},{r[2]}\n")
print("\nclassificacao.txt gerado com sucesso!")

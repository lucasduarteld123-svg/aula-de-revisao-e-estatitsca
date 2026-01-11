import re
texto_sujo = "Olá! Este é um texto: com pontuação, @símbolos # & números 123."
texto_limpo = re.sub(r'[^a-zA-Z\s]', '', texto_sujo)
print(texto_limpo)
def converter_para_numeros_float(dados_brutos):
    return [float(x) if x != '' else 0.0 for x in dados_brutos]
dados_brutos = ['10.5', '22', '', '4.5', '30']
resultado = converter_para_numeros_float(dados_brutos)
print(resultado)  # [10.5, 22.0, 0.0, 4.5, 30.0

def encontrar_extremos(lista_temperaturas):
    if not lista_temperaturas:
        return (0.0, 0.0)
    temperatura_minima = min(lista_temperaturas)
    temperatura_maxima = max(lista_temperaturas)
    return temperatura_minima, temperatura_maxima
temperaturas = [28.5, 32.1, 25.9, 30.0, 27.8, 32.1]
print(f"lista de temperaturas:{temperaturas}")
print(f"Extremos (Mínimo, Máximo): {encontrar_extremos(temperaturas)}")

import csv
dados = [
    {'Nome': 'Ana', 'Salario': 1200.00, 'Faixa_Etaria': 'Jovem'},
    {'Nome': 'Bruno', 'Salario': 3500.00, 'Faixa_Etaria': 'Adulto'},
    {'Nome': 'Carla', 'Salario': 1500.00, 'Faixa_Etaria': 'Jovem'},
]
agrupamento = {}
for registro in dados:
    grupo = registro['Faixa_Etaria']
    salario = registro['Salario']
    if grupo not in agrupamento:
        agrupamento[grupo] = {'soma_salario': 0.0, 'contagem': 0}
    agrupamento[grupo]['soma_salario'] += salario
    agrupamento[grupo]['contagem'] += 1
resultado_final = []
print("--- Relatório de Médias Salariais ---")
for grupo, dados_grupo in agrupamento.items():
    media = dados_grupo['soma_salario'] / dados_grupo['contagem']
    resultado_final.append({'Faixa_Etaria': grupo, 'Media_Salarial': media})
    print(f"Grupo: {grupo} | Média Salarial: R$ {media:.2f}")
nome_arquivo = 'media_salarial_por_faixa.csv'
try:
    with open(nome_arquivo, mode='w', newline='', encoding='utf-8') as arquivo_csv:
        colunas = ['Faixa_Etaria', 'Media_Salarial']
        escritor = csv.DictWriter(arquivo_csv, fieldnames=colunas)
        escritor.writeheader()
        for linha in resultado_final:
            escritor.writerow(linha)
except IOError as e:
    print(f"Erro ao salvar o arquivo: {e}")

import statistics
dados_consumo = [10, 12, 12, 15, 14, 11, 200]
media = statistics.mean(dados_consumo)
mediana = statistics.median(dados_consumo)
moda = statistics.mode(dados_consumo)
desvio_padrao = statistics.stdev(dados_consumo)
print("-"*30)
print("relatorio estatistico de consumo")
print("-"*30)
print(f"dados analisados: {dados_consumo}\n")
print(f"Média: {media:.2f}")
print(f"Mediana: {mediana:.2f}")
print(f"Moda: {moda}")
print(f"Desvio Padrão Amostral: {desvio_padrao:.2f}")
print("-" * 30)
print("\nINTERPRETAÇÃO DOS DADOS:")
print(
    "A média significativamente maior que a mediana indica uma distribuição "
    "assimétrica à direita, onde o valor extremo (200) distorce a média para cima. "
    "O alto desvio padrão reflete baixa consistência, indicando que o consumo "
    "varia drasticamente em relação à média."
)
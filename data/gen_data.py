import pandas as pd
from faker import Faker
import random

# Inicializar faker
fake = Faker('pt_BR')

# Parâmetros
num_registros = 100000
percentual_min_desconto = 0.05

# Exemplos de produtos
produtos = ['Desktop', 'All-in-One', 'Notebook', 'Mouse', 'Teclado', 'Monitor', 'Headset', 'Webcam']
produtos_hardware = {'Desktop', 'All-in-One', 'Notebook'}

# Garante que pelo menos 20% dos registros recebam desconto
percentual_desconto = random.uniform(percentual_min_desconto, 0.15)
qtd_registros_desconto = int(num_registros * percentual_desconto)
indices_com_desconto = set(random.sample(range(num_registros), qtd_registros_desconto))

# Gerar dados
dados = []
for i in range(num_registros):
    dtref = fake.date_between(start_date='-3y', end_date='today')
    produto = random.choice(produtos)
    qtde = random.randint(1, 10)
    vunit = round(random.uniform(1.99, 99.9), 2)
    if i in indices_com_desconto:
        fator_desconto = random.uniform(0.70, 0.95)
        vunit = round(vunit * fator_desconto, 2)
    # Anos ímpares: Hardware com 15% a mais no valor unitário
    if produto in produtos_hardware and dtref.year % 2 != 0:
        vunit = round(vunit * 1.40, 2)
    total = round(qtde * vunit, 2)
    registro = {
        'DtRef': dtref,
        'NomeCliente': fake.name(),
        'Cidade': fake.city(),
        'Produto': produto,
        'Quantidade': qtde,
        'ValorUnitario': vunit,
        'ValorTotal': total,
        'Categoria': 'Hardware' if produto in produtos_hardware else 'Acessórios'
    }
    dados.append(registro)

# Criar DataFrame e exportar para CSV
df = pd.DataFrame(dados)
df.to_csv('dados_vendas.csv', index=False, sep=';')

print("Arquivo 'dados_vendas.csv' gerado com sucesso!")
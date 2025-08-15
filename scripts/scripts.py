import os
import pandas as pd
import random
import uuid
from datetime import datetime, timedelta

# Criar pasta bases
os.makedirs("bases", exist_ok=True)

# Função para gerar datas aleatórias
def random_date(start, end):
    delta = end - start
    random_days = random.randrange(delta.days)
    return start + timedelta(days=random_days)

# Função para adicionar dados ao CSV
def append_to_csv(filename, new_data):
    path = os.path.join("bases", filename)
    if os.path.exists(path):
        df_existing = pd.read_csv(path)
        df = pd.concat([df_existing, pd.DataFrame(new_data)], ignore_index=True)
    else:
        df = pd.DataFrame(new_data)
    df.to_csv(path, index=False)
    print(f"✅ Base atualizada: {path}")

# 1. Registro
ativos = ["CCB", "Duplicata", "Nota Promissória"]
novos_registros = []
for _ in range(1000):
    ativo = random.choice(ativos)
    novos_registros.append({
        "Tipo do Ativo": ativo,
        "Data de criação": random_date(datetime(2025, 1, 1), datetime(2027, 12, 31)).strftime("%d/%m/%Y"),
        "Id do Ativo": str(uuid.uuid4()),
        "Número do Ativo": "".join(random.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789", k=6)),
        "Código de Interop": "".join(random.choices("abcdefghijklmnopqrstuvwxyz", k=6)),
        "Valor do Ativo": round(random.uniform(100, 10000), 2),
        "% do Valor do Ativo": round(random.uniform(1, 20), 2),
        "Taxa de interoperabilidade": round(random.uniform(5, 15), 2)
    })
append_to_csv("registro.csv", novos_registros)

# 2. Saldo CCB
novos_saldos = []
for _ in range(1000):
    novos_saldos.append({
        "Data": random_date(datetime(2024, 5, 1), datetime(2027, 5, 30)).strftime("%d/%m/%Y"),
        "Quantidade CCB": random.randint(100, 4000000),
        "Saldo devedor do dia": round(random.uniform(100000, 13000000), 2)
    })
append_to_csv("saldo_ccb.csv", novos_saldos)

# 3. Consulta Unicidade Duplicata
novos_unicidade_dup = []
for _ in range(1000):
    novos_unicidade_dup.append({
        "Tipo de Ativo": "Duplicata",
        "Data da consulta": random_date(datetime(2024, 1, 1), datetime(2026, 12, 31)).strftime("%d/%m/%Y"),
        "Status da consulta": random.choice(["comprometido", "não comprometido"]),
        "Número do Ativo": random.randint(1000, 9999),
        "Documento Cedente": "05.570.714/0008-25",
        "Documento Sacado": "567.245.945/53",
        "Data Vencimento": random_date(datetime(2024, 7, 1), datetime(2024, 12, 31)).strftime("%d/%m/%Y"),
        "Valor do Ativo": round(random.uniform(1000, 50000), 2)
    })
append_to_csv("unicidade_duplicata.csv", novos_unicidade_dup)

# 4. Consulta Unicidade CCB
novos_unicidade_ccb = []
for _ in range(1000):
    novos_unicidade_ccb.append({
        "Tipo de Ativo": "CCB",
        "Data da consulta": random_date(datetime(2025, 1, 1), datetime(2027, 12, 31)).strftime("%d/%m/%Y"),
        "Status da consulta": random.choice(["comprometido", "não comprometido"]),
        "IPOC": "".join(random.choices("0123456789", k=24))
    })
append_to_csv("unicidade_ccb.csv", novos_unicidade_ccb)

# 5. Consulta Unicidade Nota Promissória
novos_unicidade_np = []
for _ in range(1000):
    novos_unicidade_np.append({
        "Tipo de Ativo": "Nota Promissória",
        "Data da consulta": random_date(datetime(2024, 1, 1), datetime(2026, 12, 31)).strftime("%d/%m/%Y"),
        "Status da consulta": random.choice(["comprometido", "não comprometido"]),
        "Número do Ativo": random.randint(1000, 999999),
        "Documento Cedente": "05.570.714/0008-25",
        "Documento Sacado": "567.245.945/53",
        "Data Emissão": random_date(datetime(2024, 1, 1), datetime(2024, 12, 31)).strftime("%d/%m/%Y"),
        "Valor do Ativo": round(random.uniform(1000, 30000), 2)
    })
append_to_csv("unicidade_nota_promissoria.csv", novos_unicidade_np)

# 6. Emissão de Certidão
novos_certidoes = []
for _ in range(1000):
    novos_certidoes.append({
        "Tipo de Ativo": random.choice(ativos),
        "Data da emissão": random_date(datetime(2024, 1, 1), datetime(2026, 12, 31)).strftime("%d/%m/%Y"),
        "Id do Ativo": str(uuid.uuid4())
    })
append_to_csv("emissao_certidao.csv", novos_certidoes)

# 7. Alteração/Cancelamento
novos_alteracoes = []
for _ in range(1000):
    novos_alteracoes.append({
        "Tipo de Ativo": random.choice(ativos),
        "Data de alteração/cancelamento": random_date(datetime(2024, 1, 1), datetime(2026, 12, 31)).strftime("%d/%m/%Y"),
        "Id do Ativo": str(uuid.uuid4()),
        "Tipo da alteração": random.choice(["alteração", "cancelamento"])
    })
append_to_csv("alteracao_cancelamento.csv", novos_alteracoes)

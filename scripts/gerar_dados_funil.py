"""
Projeto: AutoNova - Funil de Marketing (portfólio)
Parte 1 - Geração de dados fictícios

Gera uma base diária de performance de funil de marketing para uma
marca automotiva fictícia ("AutoNova"), região Grande São Paulo,
simulando uma queda de eficiência nos últimos meses do período:
a partir de maio/2025 a empresa aumenta o investimento em mídia paga,
mas CTR, conversão de leads e taxa de visita à loja caem. Essa é a
"queda" que a análise (Parte 2 - EDA) vai precisar investigar e explicar.

Período: jan-jun/2025 (6 meses), granularidade diária
Canais: Meta Ads, Google Ads, CRM/Email, Display

Saída:
  dados/funil_marketing.parquet
  dados/funil_marketing.csv
"""

import os
from pathlib import Path
from datetime import datetime

import numpy as np
import pandas as pd

np.random.seed(42)

# ---------------------------------------------------------
# 1. Configuração do cenário
# ---------------------------------------------------------

DATA_INICIO = "2025-01-01"
DATA_FIM = "2025-06-30"
MES_QUEBRA = 5  # a partir de maio a eficiência cai

CANAIS = ["Meta Ads", "Google Ads", "CRM/Email", "Display"]

# Parâmetros-base por canal (antes da queda)
# impressoes_media: volume médio diário de impressões
# ctr_base: taxa de clique média (%)
# custo_base: custo diário médio de mídia (R$) -- CRM/Email não tem custo de mídia paga
PARAMS_CANAL = {
    "Meta Ads":  {"impressoes_media": 45000, "ctr_base": 0.018, "custo_base": 850,  "cvr_lead_base": 0.045, "visita_loja_base": 0.12},
    "Google Ads":{"impressoes_media": 30000, "ctr_base": 0.025, "custo_base": 1100, "cvr_lead_base": 0.060, "visita_loja_base": 0.15},
    "CRM/Email": {"impressoes_media": 12000, "ctr_base": 0.032, "custo_base": 0,    "cvr_lead_base": 0.070, "visita_loja_base": 0.18},
    "Display":   {"impressoes_media": 60000, "ctr_base": 0.006, "custo_base": 500,  "cvr_lead_base": 0.020, "visita_loja_base": 0.08},
}

TAXA_VENDA_SOBRE_VISITA = 0.22  # % das visitas à loja que viram venda


# ---------------------------------------------------------
# 2. Geração da base diária
# ---------------------------------------------------------

def gerar_dados_funil() -> pd.DataFrame:
    datas = pd.date_range(DATA_INICIO, DATA_FIM, freq="D")
    linhas = []

    for data in datas:
        mes = data.month
        # Após a "quebra": aumenta budget mas piora eficiência
        pos_quebra = mes >= MES_QUEBRA

        for canal in CANAIS:
            p = PARAMS_CANAL[canal]

            # Ruído diário (variação natural)
            ruido = np.random.normal(1.0, 0.08)

            # Sazonalidade de fim de semana (menos tráfego comercial)
            fator_fds = 0.75 if data.dayofweek >= 5 else 1.0

            # --- Efeito da queda de eficiência (mai-jun) ---
            if pos_quebra:
                fator_budget = np.random.uniform(1.25, 1.45)   # +25% a +45% de investimento
                fator_ctr = np.random.uniform(0.65, 0.80)      # CTR cai 20-35%
                fator_cvr_lead = np.random.uniform(0.70, 0.85) # conversão de lead cai
                fator_visita = np.random.uniform(0.70, 0.85)   # visita à loja cai
            else:
                fator_budget = 1.0
                fator_ctr = 1.0
                fator_cvr_lead = 1.0
                fator_visita = 1.0

            impressoes = max(0, int(p["impressoes_media"] * ruido * fator_fds * fator_budget))
            ctr = max(0.001, p["ctr_base"] * fator_ctr * np.random.normal(1.0, 0.05))
            cliques = int(impressoes * ctr)

            # Sessões: nem todo clique vira sessão válida (bots, bounce imediato)
            taxa_sessao = np.random.uniform(0.82, 0.94)
            sessoes = int(cliques * taxa_sessao)

            cvr_lead = max(0.001, p["cvr_lead_base"] * fator_cvr_lead * np.random.normal(1.0, 0.06))
            leads = int(sessoes * cvr_lead)

            taxa_visita = max(0.001, p["visita_loja_base"] * fator_visita * np.random.normal(1.0, 0.06))
            test_drives = int(leads * taxa_visita)

            # Sorteio binomial em vez de truncar (int() zerava vendas quando
            # test_drives diário era baixo, ex: pós-queda de eficiência em mai/jun)
            vendas = int(np.random.binomial(test_drives, TAXA_VENDA_SOBRE_VISITA)) if test_drives > 0 else 0

            custo = round(p["custo_base"] * fator_budget * ruido, 2) if p["custo_base"] > 0 else 0.0

            linhas.append({
                "data": data,
                "canal": canal,
                "impressoes": impressoes,
                "cliques": cliques,
                "ctr": round(ctr, 4),
                "sessoes": sessoes,
                "leads": leads,
                "test_drives": test_drives,
                "vendas": vendas,
                "custo_midia": custo,
            })

    df = pd.DataFrame(linhas)
    return df


# ---------------------------------------------------------
# 3. Validação básica antes de salvar (padrão DSA)
# ---------------------------------------------------------

def validar_dados(df: pd.DataFrame) -> None:
    print(f"\n{'='*50}")
    print(f"[VALIDAÇÃO] Shape: {df.shape}")
    print(f"[VALIDAÇÃO] Período: {df['data'].min().date()} a {df['data'].max().date()}")
    print(f"[VALIDAÇÃO] Canais: {df['canal'].unique().tolist()}")
    print(f"[VALIDAÇÃO] Nulls:\n{df.isnull().sum()[df.isnull().sum() > 0]}")
    print(f"[VALIDAÇÃO] Duplicatas (data+canal): {df.duplicated(subset=['data','canal']).sum()}")

    # Checagem de coerência do funil (cada etapa <= etapa anterior)
    inconsistencias = df[
        (df["cliques"] > df["impressoes"]) |
        (df["sessoes"] > df["cliques"]) |
        (df["leads"] > df["sessoes"]) |
        (df["test_drives"] > df["leads"]) |
        (df["vendas"] > df["test_drives"])
    ]
    print(f"[VALIDAÇÃO] Linhas com funil inconsistente: {len(inconsistencias)}")
    print(f"{'='*50}\n")


# ---------------------------------------------------------
# 4. Execução
# ---------------------------------------------------------

if __name__ == "__main__":
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Gerando dados do funil AutoNova...")

    df = gerar_dados_funil()
    validar_dados(df)

    # Diretório de saída (relativo à raiz do projeto, não à pasta scripts/)
    pasta_dados = Path(__file__).resolve().parent.parent / "dados"
    pasta_dados.mkdir(parents=True, exist_ok=True)

    caminho_parquet = pasta_dados / "funil_marketing.parquet"
    caminho_csv = pasta_dados / "funil_marketing.csv"

    df.to_parquet(caminho_parquet, index=False, compression="snappy")
    df.to_csv(caminho_csv, index=False, encoding="utf-8-sig")

    print(f"[{datetime.now().strftime('%H:%M:%S')}] Arquivos salvos em:")
    print(f"  - {caminho_parquet}")
    print(f"  - {caminho_csv}")
    print(f"\nTotal de registros: {len(df)}")
    print(df.head(10))

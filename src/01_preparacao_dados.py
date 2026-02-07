import numpy as np
import pandas as pd
from pathlib import Path

# Paths
BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

RAW_DIR.mkdir(parents=True, exist_ok=True)
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

np.random.seed(42)

datas = pd.date_range("2024-01-01", "2024-03-31", freq="D")
canais = ["Google Ads", "Meta Ads", "TikTok Ads", "Email", "Afiliados"]

linhas = []

for data in datas:
    for canal in canais:
        imp = np.random.randint(1000, 20000)
        ctr = np.random.uniform(0.005, 0.05)
        cliques = int(imp * ctr)
        cvr = np.random.uniform(0.01, 0.08)
        conv = max(1, int(cliques * cvr))
        custo = round(np.random.uniform(300, 5000), 2)
        receita = round(conv * np.random.uniform(50, 300), 2)

        linhas.append([
            data, canal, f"{canal} - Q1", imp, cliques, conv, custo, receita
        ])

df = pd.DataFrame(
    linhas,
    columns=[
        "data", "canal", "campanha", "impressoes",
        "cliques", "conversoes", "custo", "receita"
    ]
)

df.to_csv(RAW_DIR / "marketing_campanhas_raw.csv", index=False)

print("Dataset bruto gerado:", df.shape)


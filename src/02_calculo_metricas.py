from pathlib import Path
import numpy as np
import pandas as pd


def safe_div(a, b):
    """Divisão segura (evita inf e divisão por zero)."""
    a = a.astype(float)
    b = b.astype(float)
    return np.where(b == 0, np.nan, a / b)


def main():
    base_dir = Path(__file__).resolve().parents[1]
    raw_path = base_dir / "data" / "raw" / "marketing_campanhas_raw.csv"
    out_dir = base_dir / "data" / "processed"
    out_dir.mkdir(parents=True, exist_ok=True)

    if not raw_path.exists():
        raise FileNotFoundError(f"Não encontrei o arquivo raw em: {raw_path}")

    print("Lendo:", raw_path)
    df = pd.read_csv(raw_path, parse_dates=["data"])

    # Tipos numéricos
    num_cols = ["impressoes", "cliques", "conversoes", "custo", "receita"]
    for c in num_cols:
        df[c] = pd.to_numeric(df[c], errors="coerce")

    # Regras simples de validação (profissional)
    # Remover linhas claramente inválidas
    df = df.dropna(subset=["data", "canal", "campanha"])
    df = df[(df["impressoes"] >= 0) & (df["cliques"] >= 0) & (df["conversoes"] >= 0)]
    df = df[(df["custo"] >= 0) & (df["receita"] >= 0)]

    # Métricas (nível negócio)
    df["ctr"] = safe_div(df["cliques"], df["impressoes"])           # Click-through rate
    df["cvr"] = safe_div(df["conversoes"], df["cliques"])           # Conversion rate
    df["cpc"] = safe_div(df["custo"], df["cliques"])                # Cost per click
    df["cac"] = safe_div(df["custo"], df["conversoes"])             # Cost per acquisition
    df["ticket_medio"] = safe_div(df["receita"], df["conversoes"])  # Revenue per conversion
    df["lucro"] = df["receita"] - df["custo"]
    df["margem"] = safe_div(df["lucro"], df["receita"])             # Profit margin
    df["roi"] = safe_div(df["lucro"], df["custo"])                  # ROI

    # Salvar base enriquecida (nível linha)
    out_enriched_csv = out_dir / "marketing_campanhas_enriched.csv"
    out_enriched_parquet = out_dir / "marketing_campanhas_enriched.parquet"
    df.to_csv(out_enriched_csv, index=False, encoding="utf-8")
    df.to_parquet(out_enriched_parquet, index=False)

    print("Salvo dataset enriquecido:")
    print("-", out_enriched_csv)
    print("-", out_enriched_parquet)
    print("Shape:", df.shape)

    # Agregações por canal (para decisão)
    by_canal = (
        df.groupby("canal", as_index=False)
          .agg(
              dias=("data", "nunique"),
              impressoes=("impressoes", "sum"),
              cliques=("cliques", "sum"),
              conversoes=("conversoes", "sum"),
              custo=("custo", "sum"),
              receita=("receita", "sum"),
              lucro=("lucro", "sum"),
          )
    )

    # Métricas agregadas por canal
    by_canal["ctr"] = safe_div(by_canal["cliques"], by_canal["impressoes"])
    by_canal["cvr"] = safe_div(by_canal["conversoes"], by_canal["cliques"])
    by_canal["cac"] = safe_div(by_canal["custo"], by_canal["conversoes"])
    by_canal["margem"] = safe_div(by_canal["lucro"], by_canal["receita"])
    by_canal["roi"] = safe_div(by_canal["lucro"], by_canal["custo"])
    by_canal["ticket_medio"] = safe_div(by_canal["receita"], by_canal["conversoes"])

    # Ranking simples (quanto maior ROI melhor)
    by_canal["rank_roi"] = by_canal["roi"].rank(ascending=False, method="dense")
    by_canal = by_canal.sort_values(["rank_roi", "cac"], ascending=[True, True])

    out_canal_csv = out_dir / "metricas_por_canal.csv"
    out_canal_parquet = out_dir / "metricas_por_canal.parquet"
    by_canal.to_csv(out_canal_csv, index=False, encoding="utf-8")
    by_canal.to_parquet(out_canal_parquet, index=False)

    print("\nSalvo agregações por canal:")
    print("-", out_canal_csv)
    print("-", out_canal_parquet)

    # Mostrar resumo no console (pra você validar rápido)
    print("\nTOP canais por ROI:")
    print(by_canal[["canal", "roi", "cac", "margem", "receita", "custo", "conversoes"]].head(10).to_string(index=False))

    print("\nPiores canais por ROI:")
    print(by_canal[["canal", "roi", "cac", "margem", "receita", "custo", "conversoes"]].tail(10).to_string(index=False))


if __name__ == "__main__":
    main()

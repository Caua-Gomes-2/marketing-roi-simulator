from pathlib import Path
import numpy as np
import pandas as pd


def safe_div(a, b):
    a = a.astype(float)
    b = b.astype(float)
    return np.where(b == 0, np.nan, a / b)


def summarize(df):
    custo = df["custo"].sum()
    receita = df["receita"].sum()
    lucro = receita - custo
    roi = lucro / custo if custo != 0 else np.nan
    margem = lucro / receita if receita != 0 else np.nan
    return custo, receita, lucro, roi, margem


def apply_budget_multiplier(df, multipliers):
    """
    multipliers: dict {canal: fator}
    Ajusta custo e receita proporcionalmente (modelo simples, defendível).
    """
    out = df.copy()
    out["mult"] = out["canal"].map(multipliers).fillna(1.0)
    out["custo_sim"] = out["custo"] * out["mult"]
    out["receita_sim"] = out["receita"] * out["mult"]
    out["lucro_sim"] = out["receita_sim"] - out["custo_sim"]
    out["roi_sim"] = safe_div(out["lucro_sim"], out["custo_sim"])
    return out


def main():
    base_dir = Path(__file__).resolve().parents[1]
    processed_dir = base_dir / "data" / "processed"

    enriched_path = processed_dir / "marketing_campanhas_enriched.parquet"
    if not enriched_path.exists():
        raise FileNotFoundError("Rode o 02_calculo_metricas.py antes (arquivo enriched não encontrado).")

    df = pd.read_parquet(enriched_path)

    # Baseline (situação atual)
    base_custo, base_receita, base_lucro, base_roi, base_margem = summarize(df)

    print("\n=== BASELINE (atual) ===")
    print(f"Custo:   {base_custo:,.2f}")
    print(f"Receita: {base_receita:,.2f}")
    print(f"Lucro:   {base_lucro:,.2f}")
    print(f"ROI:     {base_roi:.4f}")
    print(f"Margem:  {base_margem:.4f}")

    # Performance por canal (para embasar cenários)
    by_canal = (
        df.groupby("canal", as_index=False)
          .agg(custo=("custo", "sum"), receita=("receita", "sum"), conversoes=("conversoes", "sum"))
    )
    by_canal["lucro"] = by_canal["receita"] - by_canal["custo"]
    by_canal["roi"] = safe_div(by_canal["lucro"], by_canal["custo"])
    by_canal["cac"] = safe_div(by_canal["custo"], by_canal["conversoes"])
    by_canal = by_canal.sort_values("roi", ascending=False)

    print("\n=== Performance por canal (baseline) ===")
    print(by_canal[["canal", "roi", "cac", "custo", "receita", "lucro"]].to_string(index=False))

    # Define cenários (simples e defendíveis)
    # Cenário 1: corta 30% do pior canal e distribui pro melhor
    best = by_canal.iloc[0]["canal"]
    worst = by_canal.iloc[-1]["canal"]

    scenarios = []

    # Baseline
    scenarios.append(("Baseline", {c: 1.0 for c in df["canal"].unique()}))

    # Rebalanceamento 30% worst -> best
    mult = {c: 1.0 for c in df["canal"].unique()}
    mult[worst] = 0.7
    mult[best] = 1.3
    scenarios.append((f"Rebalance 30%: -{worst} +{best}", mult))

    # Cortar 20% de todos e focar +40% no melhor (eficiência)
    mult2 = {c: 0.8 for c in df["canal"].unique()}
    mult2[best] = 1.4
    scenarios.append((f"Otimização: -20% geral e +40% em {best}", mult2))

    # Pausar pior canal (0) e redistribuir +15% nos outros
    mult3 = {c: 1.15 for c in df["canal"].unique()}
    mult3[worst] = 0.0
    scenarios.append((f"Pausar {worst} e +15% nos demais", mult3))

    # Rodar cenários
    results = []
    for name, multipliers in scenarios:
        sim = apply_budget_multiplier(df, multipliers)
        custo = sim["custo_sim"].sum()
        receita = sim["receita_sim"].sum()
        lucro = receita - custo
        roi = lucro / custo if custo != 0 else np.nan
        margem = lucro / receita if receita != 0 else np.nan

        results.append({
            "cenario": name,
            "custo_total": custo,
            "receita_total": receita,
            "lucro_total": lucro,
            "roi_total": roi,
            "margem_total": margem
        })

    res = pd.DataFrame(results).sort_values("roi_total", ascending=False)

    out_csv = processed_dir / "simulacao_cenarios_resumo.csv"
    out_parquet = processed_dir / "simulacao_cenarios_resumo.parquet"
    res.to_csv(out_csv, index=False, encoding="utf-8")
    res.to_parquet(out_parquet, index=False)

    print("\n=== RESULTADOS (melhor ROI primeiro) ===")
    print(res.to_string(index=False))

    print("\nSalvo em:")
    print("-", out_csv)
    print("-", out_parquet)


if __name__ == "__main__":
    main()

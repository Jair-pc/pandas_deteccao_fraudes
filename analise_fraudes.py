"""
Detecção de Fraudes em Cartão de Crédito
========================================

Análise exploratória de 1,3 milhão de transações para identificar onde a fraude
se concentra. Lida com classes fortemente desbalanceadas (taxa global ~0,52%).

Dataset: https://www.kaggle.com/datasets/kartik2112/fraud-detection (fraudTrain.csv)

Saídas:
  - Taxa de fraude global
  - Top 10 categorias com maior incidência
  - Distribuição de valores por classe
"""
from __future__ import annotations
import pandas as pd

CSV_PATH = "fraudTrain.csv"


def carregar(csv_path: str = CSV_PATH) -> pd.DataFrame:
    """Carrega apenas as colunas necessárias e com tipos compactos."""
    return pd.read_csv(
        csv_path,
        usecols=["category", "amt", "is_fraud"],
        dtype={"category": "category", "amt": "float32", "is_fraud": "int8"},
    )


def taxa_global(df: pd.DataFrame) -> float:
    """Retorna a taxa de fraude global em %."""
    return float(df["is_fraud"].mean() * 100)


def fraude_por_categoria(df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    """Top N categorias por taxa de fraude (% de transações fraudulentas)."""
    g = df.groupby("category", observed=True)["is_fraud"].agg(["mean", "count"])
    g["taxa_fraude_pct"] = g["mean"] * 100
    g = g.rename(columns={"count": "n_transacoes"}).drop(columns="mean")
    return g.sort_values("taxa_fraude_pct", ascending=False).head(top_n)


def estatisticas_por_classe(df: pd.DataFrame) -> pd.DataFrame:
    """Comparativo de valor médio, mediano e total entre transações normais e fraudes."""
    return df.groupby("is_fraud")["amt"].agg(["count", "mean", "median", "sum"]).round(2)


def main() -> None:
    df = carregar()
    print(f"Total de transacoes: {len(df):,}".replace(",", "."))
    print(f"Taxa de fraude global: {taxa_global(df):.3f}%\n")

    print("=== Top 10 categorias por taxa de fraude ===")
    print(fraude_por_categoria(df).to_string())

    print("\n=== Estatisticas por classe (0=normal, 1=fraude) ===")
    print(estatisticas_por_classe(df).to_string())


if __name__ == "__main__":
    main()

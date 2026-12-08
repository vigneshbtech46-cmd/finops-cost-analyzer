
import argparse
from pathlib import Path
import pandas as pd


def analyze(input_file: Path, output_dir: Path, threshold: float):
    df = pd.read_csv(input_file)

    required = {"date", "service", "resource", "cost_eur"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {', '.join(sorted(missing))}")

    df["date"] = pd.to_datetime(df["date"], errors="raise")
    df["cost_eur"] = pd.to_numeric(df["cost_eur"], errors="raise")

    if (df["cost_eur"] < 0).any():
        raise ValueError("Costs cannot be negative.")

    output_dir.mkdir(parents=True, exist_ok=True)

    total = df["cost_eur"].sum()
    service_summary = (
        df.groupby("service", as_index=False)["cost_eur"]
        .sum()
        .sort_values("cost_eur", ascending=False)
    )
    daily_summary = (
        df.groupby("date", as_index=False)["cost_eur"]
        .sum()
        .sort_values("date")
    )
    flagged = df[df["cost_eur"] >= threshold].copy()

    service_summary.to_csv(output_dir / "service_summary.csv", index=False)
    daily_summary.to_csv(output_dir / "daily_summary.csv", index=False)
    flagged.to_csv(output_dir / "cost_review.csv", index=False)

    print(f"Total cost: €{total:,.2f}")
    print("\nCost by service:")
    print(service_summary.to_string(index=False))
    print(f"\nResources flagged for review: {len(flagged)}")
    print(f"Reports saved in: {output_dir.resolve()}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Analyze a synthetic cloud billing CSV."
    )
    parser.add_argument("--input", default="data/sample_billing.csv")
    parser.add_argument("--output", default="reports")
    parser.add_argument("--threshold", type=float, default=100.0)
    args = parser.parse_args()

    analyze(Path(args.input), Path(args.output), args.threshold)

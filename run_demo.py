"""
Run both tools end to end and generate the example charts used in the README.

    python run_demo.py

Produces four PNGs in examples/ and prints a summary to the console.
"""

from __future__ import annotations

import os

import numpy as np

from portfolio import analyze, per_asset_summary
from portfolio.plots import plot_correlation, plot_drawdown, plot_risk_return
from portfolio.sample_data import DEMO_WEIGHTS, generate
from retirement import RetirementPlan, simulate
from retirement.plots import plot_ending_distribution, plot_fan

HERE = os.path.dirname(os.path.abspath(__file__))
EX = os.path.join(HERE, "examples")
os.makedirs(EX, exist_ok=True)


def run_retirement() -> None:
    print("=" * 60)
    print("RETIREMENT MONTE CARLO")
    print("=" * 60)

    plan = RetirementPlan(
        current_age=30,
        retirement_age=65,
        end_age=95,
        starting_balance=60_000,
        annual_contribution=24_000,
        annual_withdrawal=58_000,
        expected_return=0.07,
        volatility=0.12,
        inflation=0.025,
    )
    result = simulate(plan, n_sims=10_000, seed=42)

    bands = result.percentile_bands()
    print(f"Simulated paths        : {result.balances.shape[0]:,}")
    print(f"Horizon                : age {plan.current_age} to {plan.end_age}")
    print(f"Probability of success : {result.success_rate:.1%}")
    print(f"Median ending balance  : ${np.median(result.ending_balances()):,.0f}")
    print(f"10th pct ending balance: ${bands[10][-1]:,.0f}")
    print(f"90th pct ending balance: ${bands[90][-1]:,.0f}")

    plot_fan(result, os.path.join(EX, "retirement_fan.png"))
    plot_ending_distribution(result, os.path.join(EX, "retirement_distribution.png"))
    print("Saved: retirement_fan.png, retirement_distribution.png\n")


def run_portfolio() -> None:
    print("=" * 60)
    print("PORTFOLIO RISK ANALYSIS")
    print("=" * 60)

    returns = generate(years=8, seed=7)
    weights = DEMO_WEIGHTS

    metrics = analyze(returns, weights=weights, risk_free_rate=0.02)
    print("Balanced portfolio (40/20/25/10/5):")
    for name, val in metrics.as_series().items():
        if "ratio" in name.lower():
            print(f"  {name:<20}: {val:6.2f}")
        else:
            print(f"  {name:<20}: {val:6.2%}")

    summary = per_asset_summary(returns)
    plot_correlation(returns, os.path.join(EX, "portfolio_correlation.png"))
    plot_risk_return(summary, os.path.join(EX, "portfolio_risk_return.png"))
    plot_drawdown(returns, weights, os.path.join(EX, "portfolio_drawdown.png"))
    print("Saved: portfolio_correlation.png, portfolio_risk_return.png, portfolio_drawdown.png\n")


if __name__ == "__main__":
    run_retirement()
    run_portfolio()
    print("Done. Charts are in the examples/ folder.")

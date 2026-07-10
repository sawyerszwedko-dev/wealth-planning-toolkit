# Wealth Planning Toolkit

A small Python toolkit for two of the questions that sit at the center of financial planning and wealth management:

1. **Will a client's money last through retirement?** A Monte Carlo engine that simulates thousands of possible market paths instead of relying on a single average-return guess.
2. **How much risk is a portfolio actually carrying?** A risk analyzer that turns a set of holdings into the metrics an advisor uses to explain a portfolio, such as volatility, Sharpe ratio, drawdown, Value at Risk, and correlation.

The goal is not to predict markets. It is to quantify uncertainty and communicate it clearly, which is what sound planning is built on.

---

## 1. Monte Carlo Retirement Planner

A single "you will have $X at retirement" number hides the range of outcomes a real portfolio can produce. This engine runs 10,000 simulated paths, drawing a fresh random return for every year, and reports the full distribution of results plus the headline number a client cares about: the probability their money lasts.

Everything is expressed in today's dollars. Rather than inflating spending each year, the model works in real terms (nominal return minus inflation), so the output maps directly to present-day purchasing power.

```python
from retirement import RetirementPlan, simulate

plan = RetirementPlan(
    current_age=30, retirement_age=65, end_age=95,
    starting_balance=60_000,
    annual_contribution=24_000,   # while working
    annual_withdrawal=58_000,     # spending in retirement (today's $)
    expected_return=0.07, volatility=0.12, inflation=0.025,
)

result = simulate(plan, n_sims=10_000)
print(f"Probability of success: {result.success_rate:.0%}")
```

**Projected portfolio value over time** — median outcome with 10th-90th and 25th-75th percentile bands:

![Retirement fan chart](examples/retirement_fan.png)

**Distribution of ending balances** across all 10,000 paths, including the share that run out of money:

![Ending balance distribution](examples/retirement_distribution.png)

---

## 2. Portfolio Risk Analyzer

Give it a set of asset return streams and portfolio weights, and it produces the standard risk and return measures used to size and explain a portfolio.

```python
from portfolio import analyze
from portfolio.sample_data import generate, DEMO_WEIGHTS

returns = generate(years=8)                      # or load your own returns
metrics = analyze(returns, weights=DEMO_WEIGHTS)
print(metrics.as_series())
```

Metrics computed:

- **Annualized return and volatility**
- **Sharpe ratio** — return earned per unit of risk
- **Maximum drawdown** — worst peak-to-trough decline
- **Value at Risk** — both historical and parametric, so the two can be compared
- **Correlation matrix** — how diversifying each holding really is

**Risk vs. return by holding**, colored by Sharpe ratio:

![Risk return scatter](examples/portfolio_risk_return.png)

**Correlation across holdings** — stocks move together, bonds and gold diversify:

![Correlation heatmap](examples/portfolio_correlation.png)

**Portfolio drawdown over time**:

![Drawdown chart](examples/portfolio_drawdown.png)

---

## Running it

```bash
pip install -r requirements.txt
python run_demo.py
```

This runs both tools end to end and regenerates every chart in `examples/`.

## A note on data

The portfolio module ships with a simulated multi-asset return panel so the repo runs offline and reproducibly. The return assumptions and correlation structure are realistic but illustrative. Swapping in real data is a one-line change: pass any `DataFrame` of periodic returns (from a CSV or a market-data API) into `analyze()`. Nothing in the risk math is tied to the sample data.

The retirement figures are Monte Carlo projections based on the assumptions you provide, not forecasts. They are a planning aid, not investment advice.

## Project layout

```
wealth-planning-toolkit/
├── retirement/          Monte Carlo retirement engine + charts
│   ├── monte_carlo.py
│   └── plots.py
├── portfolio/           Portfolio risk analytics + charts
│   ├── risk.py
│   ├── sample_data.py
│   └── plots.py
├── examples/            Generated charts used above
└── run_demo.py          Runs everything, regenerates charts
```

## Built by

Sawyer Szwedko — Finance student at Montana State University, focused on quantitative analysis and risk management.

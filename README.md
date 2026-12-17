# Marketing Campaign ROI Analysis

Analyze synthetic campaign performance from spend through attributed revenue. The dataset is generated locally and deterministically; the attribution is deliberately simple and must not be interpreted as causal lift.

## Run
```bash
python -m pip install -r requirements.txt
python src/analyze.py
```

The script creates campaign-level synthetic observations, exports channel KPIs and an overall summary to `outputs/`, and saves a channel ROI chart.

## KPIs
Click-through rate (clicks / impressions), conversion rate (conversions / clicks), customer acquisition cost (spend / conversions), return on ad spend (revenue / spend), and net ROI ((revenue - spend) / spend). Compare channels alongside conversion volume and sample size before reallocating budget.

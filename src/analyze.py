from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"


def main():
    rng = np.random.default_rng(24)
    n = 240
    channel = rng.choice(["Search", "Social", "Email", "Display"], n, p=[.32, .30, .20, .18])
    spend = rng.uniform(500, 9000, n)
    impressions = (spend * rng.uniform(45, 130, n)).astype(int)
    clicks = rng.binomial(impressions, rng.uniform(.008, .055, n))
    conversions = rng.binomial(clicks, rng.uniform(.025, .16, n))
    order_value = rng.normal(92, 24, n).clip(25, 220)
    df = pd.DataFrame({"channel": channel, "spend": spend, "impressions": impressions, "clicks": clicks, "conversions": conversions, "revenue": conversions * order_value})
    grouped = df.groupby("channel", as_index=False).agg(spend=("spend", "sum"), impressions=("impressions", "sum"), clicks=("clicks", "sum"), conversions=("conversions", "sum"), revenue=("revenue", "sum"))
    grouped["ctr"] = grouped.clicks / grouped.impressions
    grouped["conversion_rate"] = grouped.conversions / grouped.clicks.replace(0, np.nan)
    grouped["cac"] = grouped.spend / grouped.conversions.replace(0, np.nan)
    grouped["roas"] = grouped.revenue / grouped.spend
    grouped["net_roi"] = (grouped.revenue - grouped.spend) / grouped.spend
    OUT.mkdir(exist_ok=True)
    grouped.to_csv(OUT / "channel_kpis.csv", index=False)
    df.to_csv(OUT / "campaigns.csv", index=False)
    ax = grouped.sort_values("net_roi").plot.barh(x="channel", y="net_roi", legend=False, title="Net ROI by channel (synthetic)", color="#59a14f")
    ax.set_xlabel("(Revenue - spend) / spend")
    ax.figure.tight_layout()
    ax.figure.savefig(OUT / "channel_roi.png", dpi=150)
    plt.close(ax.figure)
    print(grouped.sort_values("net_roi", ascending=False).to_string(index=False))


if __name__ == "__main__":
    main()

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
df = pd.read_parquet(ROOT / "data" / "gold" / "reddito_provincia.parquet")

top = df.nlargest(10, "reddito_medio")
bottom = df.nsmallest(10, "reddito_medio")
sel = pd.concat([top, bottom]).sort_values("reddito_medio")
colors = ["#2a9d8f" if s in set(top["sigla"]) else "#e76f51" for s in sel["sigla"]]

fig, ax = plt.subplots(figsize=(8, 8))
ax.barh(sel["provincia"], sel["reddito_medio"], color=colors)
ax.axvline(25818, linestyle="--", color="gray")
ax.text(25818, -0.9, " media Italia: 25.818", color="gray", va="top")
ax.set_xlabel("Reddito complessivo medio per contribuente (euro, 2024)")
ax.set_title("Reddito medio: 10 province più alte e 10 più basse")
fig.tight_layout()

out = ROOT / "docs" / "reddito_provincia.png"
out.parent.mkdir(exist_ok=True)
fig.savefig(out, dpi=150)
print("salvato", out)
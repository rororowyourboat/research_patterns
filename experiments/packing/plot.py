"""Draw the budget curves and the highest scoring certified witnesses."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from matplotlib.ticker import MaxNLocator
from statistics import mean

from audit import CHECKS, POLICIES, SIZES, UNIT, validate

COLORS = ("#627286", "#05796a", "#ac4c00", "#5145af")
NAMES = ("Fresh starts", "Greedy", "Four chains", "Elite archive")


def plot(runs, output):
    fig, axes = plt.subplots(2, 3, figsize=(12, 8), height_ratios=[1, 1.05])
    fig.subplots_adjust(left=.065, right=.975, top=.80, bottom=.09,
                        wspace=.29, hspace=.47)
    fig.text(.04, .933, "Circle packing under a fixed search budget", fontsize=22,
             weight="bold", color="#132e40")
    fig.text(.04, .886, "Mean best sum of radii across paired runs  /  Higher is better",
             color="#435464", fontsize=13)
    for col, n in enumerate(SIZES):
        ax, witness = axes[:, col]
        group = [r for r in runs.values() if r["n"] == n]
        for policy, color, name, marker in zip(POLICIES, COLORS, NAMES, "o^sD"):
            subset = [r for r in group if r["policy"] == policy]
            means = [mean(r["trace"][str(k)] for r in subset) / UNIT for k in CHECKS]
            ax.plot(CHECKS, means, color=color, marker=marker, markersize=4, lw=2, label=name)
        ax.set_xscale("log", base=2)
        ax.set_title(f"{n} disks", loc="left", weight="bold", fontsize=14)
        ax.set_xticks([1, 16, 256, 8192], ["1", "16", "256", "8,192"])
        ax.set_xlabel("Evaluations (log scale)", color="#435464")
        ax.yaxis.set_major_locator(MaxNLocator(5))
        ax.tick_params(length=0, pad=5, labelcolor="#435464")
        ax.grid(axis="y", color="#dce3e7")
        ax.spines[:].set_visible(False)
        best = max(group, key=lambda r: r["trace"]["8192"])
        idx = POLICIES.index(best["policy"])
        for x, y, radius in best["disks"]:
            witness.add_patch(Circle((x/UNIT, y/UNIT), radius/UNIT, edgecolor=COLORS[idx],
                                     lw=1.3, facecolor=COLORS[idx] + "26"))
        witness.set(xlim=(0, 1), ylim=(0, 1), xticks=[], yticks=[], aspect="equal")
        witness.spines[:].set_color("#80949f")
        witness.set_title(f"Best witness  ·  {best['trace']['8192']/UNIT:.5f}",
                          fontsize=12, color="#132e40")
        witness.set_xlabel(f"{NAMES[idx]}  /  Seed {best['seed']}", color=COLORS[idx])
    fig.legend(*axes[0, 0].get_legend_handles_labels(), ncol=4, loc="upper left",
               bbox_to_anchor=(.034, .878), frameon=False, fontsize=11)
    fig.savefig(output, dpi=150)


if __name__ == "__main__":
    here = Path(__file__).parent
    plot(validate([here / "results.jsonl"]), here / "packing.png")

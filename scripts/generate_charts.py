#!/usr/bin/env python3
"""
Generate CC BY 4.0 charts from data/summary_stats.json (2400x1500 px at 200 DPI):
- Branded 101Cert editions saved in charts/
- Clean, logo-free Wikimedia Commons editions saved in charts/wikimedia/
"""
import json
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import matplotlib as mpl

REPO_ROOT = Path(__file__).resolve().parent.parent
STATS_PATH = REPO_ROOT / "data" / "summary_stats.json"
CHARTS_DIR = REPO_ROOT / "charts"
WIKIMEDIA_DIR = CHARTS_DIR / "wikimedia"
LOGO_PATH = REPO_ROOT / "assets" / "101cert-wordmark.png"
CHARTS_DIR.mkdir(parents=True, exist_ok=True)
WIKIMEDIA_DIR.mkdir(parents=True, exist_ok=True)

mpl.rcParams["font.family"] = "DejaVu Sans"
mpl.rcParams["axes.unicode_minus"] = False

BG = "#FAF8F5"
INK = "#1C1917"
MUTED = "#57534E"
GRID = "#E7E5E4"
CORAL = "#C84B31"
TEAL = "#2A6F68"
SLATE = "#475569"
AMBER = "#B45309"


def add_footer_and_brand(fig: plt.Figure, branded: bool) -> None:
    if branded:
        fig.text(
            0.045,
            0.032,
            "Source: 101Cert (101cert.com) · Verified Dec 30, 2026 against state statutes & .gov portals · CC BY 4.0",
            fontsize=9.2,
            color=MUTED,
        )
        logo_img = mpimg.imread(LOGO_PATH)
        logo_ax = fig.add_axes([0.815, 0.015, 0.135, 0.062])
        logo_ax.imshow(logo_img, aspect="equal")
        logo_ax.axis("off")
    else:
        fig.text(
            0.045,
            0.032,
            "Data verified Dec 30, 2026 against official state statutes & health department portals. License: CC BY 4.0 (logo-free edition).",
            fontsize=9.2,
            color=MUTED,
        )


def save_provider_rules_chart(stats: dict, branded: bool = True) -> Path:
    buckets = stats["by_bbp_provider_category"]
    total = stats["total_jurisdictions"]

    rows = [
        (
            "Pre-approved list,\nlocal approval, or pending\nstate-level verification",
            buckets["preapproved_or_local_approval"]["count"],
            SLATE,
            "39 jurisdictions  (e.g., CA 2-Hr LEA rules, FL, NY, OR)",
        ),
        (
            "Open OSHA 29 CFR 1910.1030\nin select counties only",
            buckets["open_osha_select_counties"]["count"],
            AMBER,
            "AZ (excl. Coconino), CO (El Paso), NV (Clark & Washoe)",
        ),
        (
            "Open OSHA 29 CFR 1910.1030\nstatewide (no closed vendor list)",
            buckets["open_osha_statewide"]["count"],
            TEAL,
            "IL, IN, KY, MN (5-Hr rule), MO, NC, TX, UT, WA",
        ),
    ]

    labels = [r[0] for r in rows]
    counts = [r[1] for r in rows]
    colors = [r[2] for r in rows]
    callouts = [r[3] for r in rows]

    fig, ax = plt.subplots(figsize=(12, 7.5), dpi=200)
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)

    y_pos = list(range(len(rows)))
    bars = ax.barh(y_pos, counts, height=0.52, color=colors, edgecolor="none", zorder=3)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels, fontsize=11.5, color=INK, fontweight="bold")
    ax.set_xlim(0, 51)
    ax.set_xticks([0, 10, 20, 30, 40, 50])
    ax.tick_params(axis="x", colors=MUTED, labelsize=10.5)
    ax.tick_params(axis="y", length=0, pad=12)
    ax.xaxis.grid(True, linestyle="--", linewidth=0.8, color=GRID, zorder=0)
    ax.set_axisbelow(True)

    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    ax.spines["left"].set_color(GRID)
    ax.spines["bottom"].set_color(GRID)

    for i, (bar, count, note) in enumerate(zip(bars, counts, callouts)):
        pct = count / total * 100
        label_x = count + 0.8
        ax.text(
            label_x,
            bar.get_y() + bar.get_height() / 2 + 0.08,
            f"{count} of {total}  ({pct:.1f}%)",
            va="center",
            ha="left",
            fontsize=12.5,
            fontweight="bold",
            color=INK,
        )
        # Put short callout either inside the wide bar or neatly beneath the count
        if count >= 25:
            ax.text(
                1.0,
                bar.get_y() + bar.get_height() / 2,
                "Includes CA (2-Hr LEA), FL, IA, OK, OR, NY, NJ, and 32 others",
                va="center",
                ha="left",
                fontsize=9.8,
                color="#FFFFFF",
                fontweight="medium",
                zorder=4,
            )
        else:
            ax.text(
                label_x,
                bar.get_y() + bar.get_height() / 2 - 0.14,
                note,
                va="center",
                ha="left",
                fontsize=9.5,
                color=MUTED,
            )

    fig.text(
        0.045,
        0.92,
        "U.S. Body Art Bloodborne Pathogens Provider Rules (50 States + DC, 2026)",
        fontsize=17.5,
        fontweight="bold",
        color=INK,
    )
    fig.text(
        0.045,
        0.875,
        "Number of U.S. jurisdictions by whether online OSHA 29 CFR 1910.1030 BBP training requires a pre-approved vendor list",
        fontsize=11,
        color=MUTED,
    )
    ax.set_xlabel("Number of Jurisdictions (Total = 51: 50 States + DC)", fontsize=10.5, color=MUTED, labelpad=10)

    add_footer_and_brand(fig, branded)

    plt.subplots_adjust(left=0.31, right=0.95, top=0.81, bottom=0.15 if branded else 0.14)
    out_dir = CHARTS_DIR if branded else WIKIMEDIA_DIR
    out_path = out_dir / "us_body_art_bbp_provider_rules_2026.png"
    fig.savefig(out_path, dpi=200, facecolor=BG)
    plt.close(fig)
    return out_path


def save_licensing_models_chart(stats: dict, branded: bool = True) -> Path:
    models = stats["by_licensing_model"]
    total = stats["total_jurisdictions"]

    ordered = sorted(models.items(), key=lambda kv: kv[1]["count"])
    color_map = {
        "STUDIO_ONLY_STATE": AMBER,
        "LOCAL_COUNTY_OR_CITY": SLATE,
        "ARTIST_PERMIT_LOCAL": TEAL,
        "ARTIST_AND_STUDIO": CORAL,
    }

    labels = [
        f"{item['label']}\n({', '.join(item['states'][:6])}{'...' if len(item['states']) > 6 else ''})"
        for _, item in ordered
    ]
    counts = [item["count"] for _, item in ordered]
    colors = [color_map.get(k, SLATE) for k, _ in ordered]

    fig, ax = plt.subplots(figsize=(12, 7.5), dpi=200)
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)

    y_pos = list(range(len(ordered)))
    bars = ax.barh(y_pos, counts, height=0.54, color=colors, edgecolor="none", zorder=3)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels, fontsize=11, color=INK, fontweight="bold")
    ax.set_xlim(0, 32)
    ax.set_xticks([0, 5, 10, 15, 20, 25, 30])
    ax.tick_params(axis="x", colors=MUTED, labelsize=10.5)
    ax.tick_params(axis="y", length=0, pad=12)
    ax.xaxis.grid(True, linestyle="--", linewidth=0.8, color=GRID, zorder=0)
    ax.set_axisbelow(True)

    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    ax.spines["left"].set_color(GRID)
    ax.spines["bottom"].set_color(GRID)

    for bar, (key, item) in zip(bars, ordered):
        count = item["count"]
        pct = count / total * 100
        ax.text(
            count + 0.5,
            bar.get_y() + bar.get_height() / 2,
            f"{count} jurisdictions  ({pct:.1f}%)",
            va="center",
            ha="left",
            fontsize=12,
            fontweight="bold",
            color=INK,
        )

    fig.text(
        0.045,
        0.92,
        "How U.S. States & DC License Body Art Practitioners and Studios (2026)",
        fontsize=17.5,
        fontweight="bold",
        color=INK,
    )
    fig.text(
        0.045,
        0.875,
        "Primary regulatory model governing tattoo, body piercing, and permanent makeup (PMU) practitioners across all 50 states + DC",
        fontsize=11,
        color=MUTED,
    )
    ax.set_xlabel("Number of Jurisdictions (Total = 51: 50 States + DC)", fontsize=10.5, color=MUTED, labelpad=10)

    add_footer_and_brand(fig, branded)

    plt.subplots_adjust(left=0.31, right=0.95, top=0.81, bottom=0.15 if branded else 0.14)
    out_dir = CHARTS_DIR if branded else WIKIMEDIA_DIR
    out_path = out_dir / "us_body_art_licensing_models_2026.png"
    fig.savefig(out_path, dpi=200, facecolor=BG)
    plt.close(fig)
    return out_path


def main() -> None:
    stats = json.loads(STATS_PATH.read_text(encoding="utf-8"))
    paths = [
        save_provider_rules_chart(stats, branded=True),
        save_licensing_models_chart(stats, branded=True),
        save_provider_rules_chart(stats, branded=False),
        save_licensing_models_chart(stats, branded=False),
    ]
    print("Generated:")
    for p in paths:
        print(f"- {p}")


if __name__ == "__main__":
    main()

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INPUT = ROOT / "reports" / "task1_comparison.csv"
OUTPUT = ROOT / "reports" / "task1_comparison_chart.svg"

metrics = [
    ("faithfulness", "Faithfulness"),
    ("answer_relevancy", "Answer Relevancy"),
    ("context_precision", "Context Precision"),
    ("context_recall", "Context Recall")
]

with open(INPUT, newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

colors = ["#3977C3", "#28A078", "#D58A35"]
width, height = 1000, 570
left, top = 100, 100
chart_width, chart_height = 820, 340
group_width = chart_width / len(metrics)
bar_width = 48

svg = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
    '<rect width="100%" height="100%" fill="white"/>',
    '<text x="500" y="42" text-anchor="middle" font-size="25" font-weight="bold">Task 1 - Configuration Comparison</text>',
    '<text x="500" y="70" text-anchor="middle" font-size="14">Custom evaluation metrics (not RAGAS)</text>'
]

# Y-axis and grid
for tick in range(0, 11, 2):
    value = tick / 10
    y = top + chart_height * (1 - value)

    svg.append(
        f'<line x1="{left}" y1="{y}" x2="{left + chart_width}" y2="{y}" stroke="#dddddd"/>'
    )
    svg.append(
        f'<text x="{left - 15}" y="{y + 5}" text-anchor="end" font-size="13">{value:.1f}</text>'
    )

# Bars
for metric_index, (key, label) in enumerate(metrics):
    center = left + group_width * (metric_index + 0.5)

    for variant_index, row in enumerate(rows):
        value = float(row[key])
        x = center + (variant_index - 1) * 65 - bar_width / 2
        bar_height = value * chart_height
        y = top + chart_height - bar_height

        svg.append(
            f'<rect x="{x}" y="{y}" width="{bar_width}" height="{bar_height}" fill="{colors[variant_index]}"/>'
        )
        svg.append(
            f'<text x="{x + bar_width / 2}" y="{y - 8}" text-anchor="middle" font-size="12">{value:.2f}</text>'
        )

    svg.append(
        f'<text x="{center}" y="{top + chart_height + 30}" text-anchor="middle" font-size="14">{label}</text>'
    )

# Legend
for index, row in enumerate(rows):
    x = 360 + index * 110

    svg.append(
        f'<rect x="{x}" y="505" width="17" height="17" fill="{colors[index]}"/>'
    )
    svg.append(
        f'<text x="{x + 24}" y="519" font-size="14">Variant {row["variant"]}</text>'
    )

svg.append("</svg>")

OUTPUT.write_text("\n".join(svg), encoding="utf-8")

print("CHART GENERATED SUCCESSFULLY!")
print("Location:", OUTPUT)


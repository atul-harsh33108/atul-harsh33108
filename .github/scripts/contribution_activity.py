"""Render the latest 31 days from GitHub's contribution calendar as an SVG."""

import json
import sys
from datetime import date
from pathlib import Path
from xml.etree import ElementTree as ET


def render_activity(records):
    days = sorted(
        (date.fromisoformat(record["date"]), record["contributionCount"])
        for record in records
    )[-31:]
    if not days:
        raise ValueError("GitHub returned an empty contribution calendar")

    width, height = 800, 240
    left, right, top, bottom = 58, 778, 64, 199
    max_count = max(count for _, count in days)
    tick = max(1, (max_count + 3) // 4)
    grid_max = max(tick, ((max_count + tick - 1) // tick) * tick)
    step = (right - left) / len(days)
    bar_width = min(16, step * 0.7)
    start_label = f"{days[0][0]:%b} {days[0][0].day}"
    end_label = f"{days[-1][0]:%b} {days[-1][0].day}"
    total = sum(count for _, count in days)
    total_label = f"{total:,} contribution" + ("s" if total != 1 else "")

    svg = ET.Element("svg", {
        "xmlns": "http://www.w3.org/2000/svg",
        "viewBox": f"0 0 {width} {height}",
        "width": str(width),
        "height": str(height),
        "role": "img",
        "aria-labelledby": "title description",
        "font-family": "system-ui, sans-serif",
    })
    ET.SubElement(svg, "title", {"id": "title"}).text = "Daily GitHub contributions"
    ET.SubElement(svg, "desc", {"id": "description"}).text = (
        f"{total_label} from {days[0][0]} to {days[-1][0]}. "
        f"The highest daily count was {max_count:,}."
    )
    ET.SubElement(svg, "rect", {"width": "100%", "height": "100%", "rx": "12", "fill": "#0d1117"})
    ET.SubElement(svg, "text", {
        "x": "24", "y": "31", "fill": "#f0f6fc", "font-size": "18", "font-weight": "600",
    }).text = f"{total_label} in the last {len(days)} days"

    for value in range(0, grid_max + 1, tick):
        y = bottom - (bottom - top) * value / grid_max
        ET.SubElement(svg, "path", {"d": f"M{left} {y:g}H{right}", "stroke": "#30363d"})
        ET.SubElement(svg, "text", {
            "x": str(left - 8), "y": f"{y + 4:g}", "text-anchor": "end",
            "fill": "#b1bac4", "font-size": "12",
        }).text = f"{value:,}"

    for index, (day, count) in enumerate(days):
        bar_height = max(1, (bottom - top) * count / grid_max)
        x = left + (index + 0.5) * step - bar_width / 2
        bar = ET.SubElement(svg, "rect", {
            "x": f"{x:.2f}", "y": f"{bottom - bar_height:.2f}",
            "width": f"{bar_width:.2f}", "height": f"{bar_height:.2f}",
            "rx": "2", "fill": "#58a6ff" if count else "#484f58",
        })
        ET.SubElement(bar, "title").text = f"{day}: {count:,}"

    for x, anchor, label in ((left, "start", start_label), (right, "end", end_label)):
        ET.SubElement(svg, "text", {
            "x": str(x), "y": "221", "text-anchor": anchor,
            "fill": "#b1bac4", "font-size": "12",
        }).text = label

    ET.indent(svg, space="  ")
    return ET.tostring(svg, encoding="unicode") + "\n"


if __name__ == "__main__":
    chart = render_activity(json.load(sys.stdin))
    Path(sys.argv[1]).write_text(chart, encoding="utf-8", newline="\n")

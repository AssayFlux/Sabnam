"""Generate deterministic, source-controlled SVG figures for the SABNAM paper.

The geometry figures are explanatory schematics. The convergence figure is
computed from the exact JSON output of benchmarks/run_benchmarks.py.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def svg(width, height, body, title):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
<title id="title">{title}</title><desc id="desc">SABNAM research schematic; not physical measurement data.</desc>
<rect width="100%" height="100%" fill="white"/>
<style>text{{font-family:Arial,sans-serif;fill:#202020}} .line{{stroke:#202020;stroke-width:2;fill:none}} .dash{{stroke:#777;stroke-width:1.5;stroke-dasharray:6 5;fill:none}} .accent{{stroke:#245a86;stroke-width:3;fill:none}} .point{{fill:#202020}}</style>
{body}
</svg>
'''


def support_modes():
    body = '''
<text x="30" y="35" font-size="21" font-weight="bold">Exposed support-face modes</text>
<text x="155" y="75" font-size="16" text-anchor="middle">Point face</text>
<circle cx="155" cy="160" r="58" class="dash"/>
<circle cx="155" cy="160" r="5" class="point"/>
<path d="M155 88 L155 135" class="accent"/><path d="M148 125 L155 137 L162 125" class="accent"/>
<text x="155" y="245" font-size="13" text-anchor="middle">strict support minimum</text>
<text x="470" y="75" font-size="16" text-anchor="middle">Segment face</text>
<circle cx="405" cy="160" r="58" class="dash"/>
<circle cx="535" cy="160" r="58" class="dash"/>
<path d="M405 160 L535 160" class="accent"/>
<circle cx="405" cy="160" r="5" class="point"/><circle cx="535" cy="160" r="5" class="point"/>
<path d="M470 88 L470 135" class="accent"/><path d="M463 125 L470 137 L477 125" class="accent"/>
<text x="470" y="245" font-size="13" text-anchor="middle">tie of the two circle minima</text>
<text x="30" y="285" font-size="12">Schematic only: exact support values and minimizers are defined analytically in the manuscript.</text>
'''
    return svg(700, 310, body, "Point and segment support-face modes")


def segment_twist():
    body = '''
<text x="30" y="35" font-size="21" font-weight="bold">Instantaneous no-slip on a contact segment</text>
<path d="M150 185 L550 185" class="line"/>
<circle cx="150" cy="185" r="6" class="point"/><circle cx="550" cy="185" r="6" class="point"/>
<text x="145" y="210" font-size="14">x₀</text><text x="545" y="210" font-size="14">x₁</text>
<path d="M150 135 L550 135" class="accent"/><path d="M535 127 L552 135 L535 143" class="accent"/>
<text x="350" y="120" font-size="15" text-anchor="middle">d = x₁ − x₀</text>
<path d="M150 95 L290 95" class="accent"/><path d="M275 87 L292 95 L275 103" class="accent"/>
<text x="300" y="100" font-size="14">ωₛ ∥ d</text>
<path d="M150 185 L150 250" class="dash"/><text x="170" y="250" font-size="14">vₛ = −ωₛ × x₀</text>
<text x="30" y="290" font-size="13">The endpoint equations are necessary and sufficient for the full straight segment.</text>
'''
    return svg(700, 330, body, "Segment contact twist compatibility")


def convergence(benchmark):
    case = next(x for x in benchmark["campaigns"]
                if x["case"] == "compliant_contact_step_refinement")
    values = [(case["base_steps"], case["coarse_to_fine_state_error"]),
              (case["doubled_steps"], case["fine_to_reference_state_error"])]
    positive = [(n, e) for n, e in values if e > 0]
    if len(positive) != 2:
        raise ValueError("convergence plot requires two positive refinement errors")
    logs = [(n, __import__("math").log10(e)) for n, e in positive]
    xmin, xmax = 32, 128
    ymin = min(v for _, v in logs) - 0.5
    ymax = max(v for _, v in logs) + 0.5
    def px(n): return 100 + (n-xmin)/(xmax-xmin)*480
    def py(v): return 240 - (v-ymin)/(ymax-ymin)*170
    p1, p2 = [(px(n), py(v)) for n, v in logs]
    body = f'''
<text x="30" y="35" font-size="21" font-weight="bold">Compliant ODE step-refinement diagnostic</text>
<path d="M100 70 L100 240 L600 240" class="line"/>
<path d="M{p1[0]} {p1[1]} L{p2[0]} {p2[1]}" class="accent"/>
<circle cx="{p1[0]}" cy="{p1[1]}" r="5" class="point"/><circle cx="{p2[0]}" cy="{p2[1]}" r="5" class="point"/>
<text x="350" y="275" font-size="14" text-anchor="middle">Base step count N</text>
<text x="25" y="150" font-size="13" transform="rotate(-90 25 150)">log₁₀(final-state difference)</text>
<text x="{p1[0]}" y="{p1[1]-12}" font-size="12" text-anchor="middle">N={positive[0][0]}</text>
<text x="{p2[0]}" y="{p2[1]-12}" font-size="12" text-anchor="middle">N={positive[1][0]}</text>
<text x="110" y="305" font-size="12">Single smooth active-contact scenario; not a universal error bound or a proof of order.</text>
'''
    return svg(700, 330, body, "Compliant ODE step refinement")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--benchmark-json", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    args = parser.parse_args()
    data = json.loads(args.benchmark_json.read_text(encoding="utf-8"))
    args.output_dir.mkdir(parents=True, exist_ok=True)
    figures = {
        "figure_01_support_face_modes.svg": support_modes(),
        "figure_02_segment_twist.svg": segment_twist(),
        "figure_03_compliant_refinement.svg": convergence(data),
    }
    for name, content in figures.items():
        (args.output_dir / name).write_text(content, encoding="utf-8")
    manifest = {
        "source_commit": data.get("source_commit"),
        "package_version": data.get("package_version"),
        "benchmark_case": "compliant_contact_step_refinement",
        "figures": list(figures),
        "schematics_are_physical_measurements": False,
    }
    (args.output_dir / "figure_manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n",
        encoding="utf-8")


if __name__ == "__main__":
    main()

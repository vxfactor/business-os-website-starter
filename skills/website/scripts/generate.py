#!/usr/bin/env python3
"""Render index.html + style.css for a single-page site from site.json + a design system.

Usage:
    python3 scripts/generate.py active/websites/<slug>/

Expects:
    <site_dir>/site.json
    <site_dir>/build/   (created if missing)
"""

from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path


def render_section(section: dict) -> str:
    kind = section.get("kind", "")
    if kind == "hero":
        eyebrow = section.get("eyebrow", "")
        headline = section.get("headline", "")
        sub = section.get("sub", "")
        cta_text = section.get("cta_text", "Get started")
        cta_url = section.get("cta_url", "#")
        image = section.get("image", "")
        image_html = f'<img class="hero-image" src="{html.escape(image)}" alt="">' if image else ""
        return f"""
<section class="hero">
  <div class="container">
    <div class="eyebrow">{html.escape(eyebrow)}</div>
    <h1>{html.escape(headline)}</h1>
    <p class="sub">{html.escape(sub)}</p>
    <a class="btn btn-primary" href="{html.escape(cta_url)}">{html.escape(cta_text)}</a>
    {image_html}
  </div>
</section>
"""
    if kind == "value_proof":
        eyebrow = section.get("eyebrow", "")
        headline = section.get("headline", "")
        cards = section.get("cards", [])
        card_html = "\n".join(
            f'<div class="card"><h3>{html.escape(c.get("title",""))}</h3><p>{html.escape(c.get("body",""))}</p></div>'
            for c in cards
        )
        return f"""
<section class="value-proof">
  <div class="container">
    <div class="eyebrow">{html.escape(eyebrow)}</div>
    <h2>{html.escape(headline)}</h2>
    <div class="cards">{card_html}</div>
  </div>
</section>
"""
    if kind == "how_it_works":
        eyebrow = section.get("eyebrow", "")
        headline = section.get("headline", "")
        steps = section.get("steps", [])
        steps_html = "\n".join(
            f'<li><span class="step-n">{i+1:02d}</span><div><h3>{html.escape(s.get("title",""))}</h3><p>{html.escape(s.get("body",""))}</p></div></li>'
            for i, s in enumerate(steps)
        )
        return f"""
<section class="how-it-works">
  <div class="container">
    <div class="eyebrow">{html.escape(eyebrow)}</div>
    <h2>{html.escape(headline)}</h2>
    <ol class="steps">{steps_html}</ol>
  </div>
</section>
"""
    if kind == "cta_band":
        headline = section.get("headline", "")
        sub = section.get("sub", "")
        cta_text = section.get("cta_text", "Get started")
        cta_url = section.get("cta_url", "#")
        return f"""
<section class="cta-band">
  <div class="container">
    <h2>{html.escape(headline)}</h2>
    <p>{html.escape(sub)}</p>
    <a class="btn btn-primary" href="{html.escape(cta_url)}">{html.escape(cta_text)}</a>
  </div>
</section>
"""
    if kind == "footer":
        line = section.get("line", "")
        cta_text = section.get("cta_text", "")
        cta_url = section.get("cta_url", "#")
        cta_html = f'<a href="{html.escape(cta_url)}">{html.escape(cta_text)}</a>' if cta_text else ""
        return f'<footer><div class="container"><p>{html.escape(line)} {cta_html}</p></div></footer>'
    return ""


def render_css(spec: dict) -> str:
    p = spec["palette"]
    f = spec["fonts"]
    s = spec["spacing"]
    t = spec["type_scale"]
    return f"""
:root {{
  --bg: {p['background']};
  --fg: {p['foreground']};
  --accent: {p['accent_primary']};
  --accent2: {p['accent_secondary']};
  --muted: {p['muted']};
  --container: {s['container_max']};
}}
* {{ box-sizing: border-box; }}
html, body {{ margin: 0; padding: 0; background: var(--bg); color: var(--fg); font-family: '{f['body']}', system-ui, sans-serif; font-size: {t['body']['size']}; line-height: {t['body']['line']}; }}
.container {{ max-width: var(--container); margin: 0 auto; padding: 0 {s['gutter']}; }}
h1, h2, h3 {{ font-family: '{f['display']}', Georgia, serif; }}
h1 {{ font-size: {t['h1_display']['size']}; line-height: {t['h1_display']['line']}; letter-spacing: {t['h1_display']['letter_spacing']}; margin: 0 0 16px; }}
h2 {{ font-size: {t['h2']['size']}; line-height: {t['h2']['line']}; margin: 0 0 16px; }}
h3 {{ font-size: {t['h3']['size']}; line-height: {t['h3']['line']}; margin: 0 0 8px; }}
.eyebrow {{ font-family: '{f['mono']}', monospace; font-size: {t['eyebrow']['size']}; letter-spacing: {t['eyebrow']['letter_spacing']}; text-transform: uppercase; color: var(--accent); margin-bottom: 12px; }}
.sub {{ font-size: 19px; color: var(--muted); max-width: 640px; margin: 0 0 32px; }}
section {{ padding: {s['section_y']} 0; border-bottom: 1px solid rgba(61,43,31,0.18); }}
.btn {{ display: inline-block; padding: 14px 28px; border-radius: 9999px; text-decoration: none; font-weight: 500; }}
.btn-primary {{ background: var(--accent); color: var(--bg); }}
.cards {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; margin-top: 32px; }}
.card {{ padding: 24px; background: rgba(255,255,255,0.6); }}
.steps {{ list-style: none; padding: 0; }}
.steps li {{ display: flex; gap: 24px; margin-bottom: 32px; align-items: flex-start; }}
.step-n {{ font-family: '{f['display']}', Georgia, serif; font-size: 36px; color: var(--accent); }}
.hero-image {{ display: block; width: 100%; margin-top: 48px; }}
footer {{ padding: 48px 0; border-top: 1px solid rgba(61,43,31,0.18); color: var(--muted); }}
@media (max-width: 720px) {{
  h1 {{ font-size: {t['h1_display']['size_mobile']}; }}
  h2 {{ font-size: {t['h2']['size_mobile']}; }}
  section {{ padding: {s['section_y_mobile']} 0; }}
  .cards {{ grid-template-columns: 1fr; }}
}}
""".strip()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site_dir", type=Path)
    parser.add_argument("--system", default="silver-ai-spec")
    args = parser.parse_args()

    site_json = args.site_dir / "site.json"
    if not site_json.is_file():
        print(f"Missing site.json at {site_json}", file=sys.stderr)
        return 1

    site = json.loads(site_json.read_text())
    spec_path = Path(__file__).resolve().parent.parent / "design-systems" / f"{args.system}.json"
    if not spec_path.is_file():
        print(f"Design system not found: {spec_path}", file=sys.stderr)
        return 1
    spec = json.loads(spec_path.read_text())

    build_dir = args.site_dir / "build"
    build_dir.mkdir(parents=True, exist_ok=True)
    (build_dir / "assets").mkdir(exist_ok=True)

    sections_html = "\n".join(render_section(s) for s in site.get("sections", []))
    title = site.get("title", site.get("name", "Site"))
    meta_desc = site.get("meta_description", "")

    family_display = spec["fonts"]["display"].replace(" ", "+")
    family_body = spec["fonts"]["body"].replace(" ", "+")
    family_mono = spec["fonts"]["mono"].replace(" ", "+")
    fonts_url = (
        "https://fonts.googleapis.com/css2"
        f"?family={family_display}:wght@700&family={family_body}:wght@400;500;600&family={family_mono}:wght@500"
        "&display=swap"
    )

    index_html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(meta_desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{fonts_url}">
<link rel="stylesheet" href="style.css">
</head>
<body>
{sections_html}
</body>
</html>
"""

    (build_dir / "index.html").write_text(index_html)
    (build_dir / "style.css").write_text(render_css(spec))

    print(f"Wrote {build_dir / 'index.html'} and {build_dir / 'style.css'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Build a static, SEO-friendly bilingual site from README.md and README_zh.md."""

from __future__ import annotations

import datetime as dt
import html
import json
import pathlib
import re
import shutil
import sys

import markdown

ROOT = pathlib.Path(__file__).resolve().parents[2]
SITE_URL = "https://skys-mission.github.io/open-power"
REPO_URL = "https://github.com/skys-mission/open-power"


def github_slug(text: str, counts: dict[str, int]) -> str:
    """Generate GitHub-style heading anchor slugs."""
    slug = text.strip().lower()
    slug = re.sub(r"[^\w\s\-\u4e00-\u9fff]", "", slug)
    slug = re.sub(r"\s+", "-", slug)
    count = counts.get(slug, 0)
    counts[slug] = count + 1
    return slug if count == 0 else f"{slug}-{count}"


def render_markdown(md_text: str) -> str:
    """Convert README markdown to HTML with GitHub-compatible heading IDs."""
    # Strip leading centered HTML header block up to first horizontal rule (`---`)
    # because the page template renders a clean semantic header.
    parts = re.split(r"\n---\n", md_text, maxsplit=1)
    body_md = parts[1] if len(parts) == 2 else md_text

    # Rewrite relative links to repo files where appropriate
    body_md = body_md.replace("](README_zh.md)", "](./zh/)")
    body_md = body_md.replace("](README.md)", "](../)")
    body_md = body_md.replace("](CHANGELOG.md)", f"]({REPO_URL}/blob/main/CHANGELOG.md)")
    body_md = body_md.replace("](CONTRIBUTING.md)", f"]({REPO_URL}/blob/main/CONTRIBUTING.md)")

    counts: dict[str, int] = {}

    def slugify(value: str, _separator: str) -> str:
        return github_slug(value, counts)

    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "toc"],
        extension_configs={"toc": {"slugify": slugify}},
    )
    return md.convert(body_md)


def extract_items(md_text: str) -> list[dict[str, str]]:
    """Extract curated project entries for JSON-LD ItemList structured data."""
    items: list[dict[str, str]] = []
    pattern = re.compile(r"^\|\s*\[\*\*([^*]+)\*\*\]\((https?://[^)]+)\)\s*\|", re.MULTILINE)
    seen: set[str] = set()
    for name, url in pattern.findall(md_text):
        if url in seen:
            continue
        seen.add(url)
        items.append({"name": name.strip(), "url": url.strip()})
    return items


def build_page(
    *,
    lang: str,
    title: str,
    h1: str,
    description: str,
    canonical: str,
    alt_lang: str,
    alt_href: str,
    alt_label: str,
    search_placeholder: str,
    body_html: str,
    asset_prefix: str,
    items: list[dict[str, str]],
) -> str:
    json_ld = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": title,
        "description": description,
        "url": canonical,
        "inLanguage": lang,
        "isPartOf": {
            "@type": "WebSite",
            "name": "open-power",
            "url": f"{SITE_URL}/",
        },
        "mainEntity": {
            "@type": "ItemList",
            "numberOfItems": len(items),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": idx + 1,
                    "name": item["name"],
                    "url": item["url"],
                }
                for idx, item in enumerate(items[:100])
            ],
        },
    }
    og_image = f"{SITE_URL}/assets/social-preview.png"
    return f"""<!DOCTYPE html>
<html lang="{html.escape(lang)}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="google-site-verification" content="AA6_JWoKIh3gHbjd9HGtqP3qk9DJnkUzU_1E250ZVoA">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(description)}">
  <link rel="canonical" href="{html.escape(canonical)}">
  <link rel="alternate" hreflang="en" href="{SITE_URL}/">
  <link rel="alternate" hreflang="zh-Hans" href="{SITE_URL}/zh/">
  <link rel="alternate" hreflang="x-default" href="{SITE_URL}/">
  <link rel="icon" type="image/svg+xml" href="{asset_prefix}assets/logo.svg">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(description)}">
  <meta property="og:url" content="{html.escape(canonical)}">
  <meta property="og:image" content="{og_image}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(title)}">
  <meta name="twitter:description" content="{html.escape(description)}">
  <meta name="twitter:image" content="{og_image}">
  <script type="application/ld+json">{json.dumps(json_ld, ensure_ascii=False)}</script>
  <style>
    :root {{
      --bg: #ffffff;
      --surface: #f8fafc;
      --border: #e2e8f0;
      --text: #0f172a;
      --muted: #475569;
      --accent: #d97706;
      --link: #0369a1;
    }}
    @media (prefers-color-scheme: dark) {{
      :root {{
        --bg: #0d1117;
        --surface: #161b22;
        --border: #30363d;
        --text: #e6edf3;
        --muted: #8b949e;
        --accent: #fbbf24;
        --link: #58a6ff;
      }}
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Noto Sans SC", sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.65;
    }}
    .wrap {{ max-width: 1080px; margin: 0 auto; padding: 2rem 1.25rem 4rem; }}
    header {{
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      gap: 0.75rem;
      padding-bottom: 1.5rem;
      border-bottom: 1px solid var(--border);
      margin-bottom: 1.5rem;
    }}
    header img {{ width: 72px; height: 72px; }}
    header h1 {{ margin: 0; font-size: clamp(1.4rem, 2.6vw, 2rem); line-height: 1.3; }}
    header p {{ margin: 0; max-width: 760px; color: var(--muted); }}
    .nav {{ display: flex; flex-wrap: wrap; gap: 0.75rem; justify-content: center; margin-top: 0.25rem; }}
    .nav a {{
      text-decoration: none;
      color: var(--text);
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 999px;
      padding: 0.35rem 0.9rem;
      font-size: 0.9rem;
    }}
    .nav a:hover {{ border-color: var(--accent); }}
    .search-bar {{
      position: sticky;
      top: 0;
      z-index: 10;
      background: var(--bg);
      padding: 0.75rem 0;
      margin-bottom: 1rem;
      border-bottom: 1px solid var(--border);
    }}
    .search-bar input {{
      width: 100%;
      padding: 0.7rem 1rem;
      font-size: 1rem;
      color: var(--text);
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 10px;
      outline: none;
    }}
    .search-bar input:focus {{ border-color: var(--accent); }}
    a {{ color: var(--link); }}
    h2 {{ margin-top: 2.2rem; padding-bottom: 0.35rem; border-bottom: 1px solid var(--border); }}
    h3 {{ margin-top: 1.6rem; }}
    blockquote {{
      margin: 1rem 0;
      padding: 0.75rem 1rem;
      background: var(--surface);
      border-left: 4px solid var(--accent);
      border-radius: 0 8px 8px 0;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      margin: 1rem 0 1.5rem;
      display: block;
      overflow-x: auto;
    }}
    th, td {{
      text-align: left;
      padding: 0.65rem 0.8rem;
      border: 1px solid var(--border);
      vertical-align: top;
    }}
    th {{ background: var(--surface); white-space: nowrap; }}
    td:first-child {{ white-space: nowrap; }}
    .hidden-row {{ display: none; }}
    footer {{
      margin-top: 3rem;
      padding-top: 1.25rem;
      border-top: 1px solid var(--border);
      text-align: center;
      color: var(--muted);
      font-size: 0.9rem;
    }}
  </style>
</head>
<body>
  <div class="wrap">
    <header>
      <img src="{asset_prefix}assets/logo.svg" alt="open-power logo">
      <h1>{html.escape(h1)}</h1>
      <p>{html.escape(description)}</p>
      <nav class="nav" aria-label="Primary">
        <a href="{html.escape(alt_href)}" hreflang="{html.escape(alt_lang)}">{html.escape(alt_label)}</a>
        <a href="{REPO_URL}" target="_blank" rel="noopener">GitHub Repo</a>
        <a href="{REPO_URL}/blob/main/CHANGELOG.md" target="_blank" rel="noopener">Changelog</a>
        <a href="{REPO_URL}/blob/main/CONTRIBUTING.md" target="_blank" rel="noopener">Contributing</a>
      </nav>
    </header>
    <div class="search-bar">
      <input id="filter" type="search" placeholder="{html.escape(search_placeholder)}" aria-label="{html.escape(search_placeholder)}">
    </div>
    <main id="content">
      {body_html}
    </main>
    <footer>
      open-power · MIT License · <a href="{REPO_URL}" target="_blank" rel="noopener">skys-mission/open-power</a>
    </footer>
  </div>
  <script>
    const input = document.getElementById('filter');
    const rows = Array.from(document.querySelectorAll('#content tbody tr'));
    input.addEventListener('input', () => {{
      const q = input.value.trim().toLowerCase();
      for (const row of rows) {{
        const match = !q || row.textContent.toLowerCase().includes(q);
        row.classList.toggle('hidden-row', !match);
      }}
    }});
  </script>
</body>
</html>
"""


def main() -> int:
    out_dir = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "_site"
    if out_dir.exists():
        shutil.rmtree(out_dir)
    (out_dir / "zh").mkdir(parents=True, exist_ok=True)
    (out_dir / "assets").mkdir(parents=True, exist_ok=True)

    for asset in ("logo.svg", "social-preview.png"):
        src = ROOT / ".images" / asset
        if src.exists():
            shutil.copy2(src, out_dir / "assets" / asset)

    en_md = (ROOT / "README.md").read_text(encoding="utf-8")
    zh_md = (ROOT / "README_zh.md").read_text(encoding="utf-8")

    en_html = build_page(
        lang="en",
        title="open-power — Curated Open-Source AI Models, MCP, Coding Agents & Infrastructure",
        h1="open-power — Curated Open-Source AI Models, MCP, Coding Agents & Infrastructure",
        description=(
            "Curated bilingual awesome list of open-source AI models, LLM inference engines "
            "(vLLM/SGLang/LMDeploy), MCP/A2A protocols, coding agents, and cloud-native infrastructure."
        ),
        canonical=f"{SITE_URL}/",
        alt_lang="zh-Hans",
        alt_href="./zh/",
        alt_label="简体中文",
        search_placeholder="Filter projects by name, keyword, or license (e.g., vLLM, MCP, Rust, Apache 2.0)...",
        body_html=render_markdown(en_md),
        asset_prefix="./",
        items=extract_items(en_md),
    )

    zh_html = build_page(
        lang="zh-Hans",
        title="open-power — 精选开源 AI 模型、MCP 协议、编码代理与基础设施技术选型清单",
        h1="open-power — 精选开源 AI 模型、MCP 协议、编码代理与基础设施技术选型清单",
        description=(
            "人工精选、持续迭代淘汰的中英双语开源技术选型索引，聚焦开源大模型、LLM 推理框架"
            "（vLLM/SGLang/LMDeploy）、MCP/A2A 协议、编码代理与云原生基础设施。"
        ),
        canonical=f"{SITE_URL}/zh/",
        alt_lang="en",
        alt_href="../",
        alt_label="English",
        search_placeholder="按项目名、关键词或协议筛选（例如：vLLM、MCP、向量数据库、Apache 2.0）...",
        body_html=render_markdown(zh_md),
        asset_prefix="../",
        items=extract_items(zh_md),
    )

    (out_dir / "index.html").write_text(en_html, encoding="utf-8")
    (out_dir / "zh" / "index.html").write_text(zh_html, encoding="utf-8")

    today = dt.date.today().isoformat()
    sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:xhtml="http://www.w3.org/1999/xhtml">
  <url>
    <loc>{SITE_URL}/</loc>
    <xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}/" />
    <xhtml:link rel="alternate" hreflang="zh-Hans" href="{SITE_URL}/zh/" />
    <lastmod>{today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>1.0</priority>
  </url>
  <url>
    <loc>{SITE_URL}/zh/</loc>
    <xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}/" />
    <xhtml:link rel="alternate" hreflang="zh-Hans" href="{SITE_URL}/zh/" />
    <lastmod>{today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.9</priority>
  </url>
</urlset>
"""
    (out_dir / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    (out_dir / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n",
        encoding="utf-8",
    )
    (out_dir / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Built site into {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

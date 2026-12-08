"""
Builds the static PhotonArxiv GitHub Pages site (_site/) from submissions/*/metadata.yml,
README.md, and optional paper.pdf files, and exports manuscripts.json for embedding on
https://haimabati-dey.github.io/publications.html.
"""
import html
import json
import os
import shutil
from pathlib import Path
import markdown
import yaml

ROOT = Path(__file__).resolve().parent.parent
SUBMISSIONS_DIR = ROOT / "submissions"
TEMPLATE_PATH = ROOT / "templates" / "paper_reader.html"
SITE_DIR = ROOT / "_site"

REPO_SLUG = os.environ.get("GITHUB_REPOSITORY", "haimabati-dey/photonarxiv")
OWNER, REPO_NAME = (REPO_SLUG.split("/", 1) + ["photonarxiv"])[:2]
REPO_URL = f"https://github.com/{REPO_SLUG}"
PAGES_BASE_URL = f"https://{OWNER}.github.io/{REPO_NAME}"


def render_authors(authors):
    parts = []
    meta_tags = []
    bibtex_names = []
    for author in authors:
        if isinstance(author, dict):
            name = author.get("name", "Unknown Author")
            orcid = str(author.get("orcid", "")).strip()
            affil = author.get("affiliation", "")
        else:
            name = str(author)
            orcid = ""
            affil = ""

        esc_name = html.escape(name)
        meta_tags.append(f'<meta name="citation_author" content="{esc_name}" />')
        bibtex_names.append(name)

        title_attr = f' title="{html.escape(affil)}"' if affil else ""
        if orcid:
            orcid_url = orcid if orcid.startswith("http") else f"https://orcid.org/{orcid}"
            parts.append(
                f'<span{title_attr}>{esc_name} '
                f'<a href="{html.escape(orcid_url)}" target="_blank" rel="noopener" aria-label="ORCID">'
                f'<span class="orcid-badge">iD</span></a></span>'
            )
        else:
            parts.append(f"<span{title_attr}>{esc_name}</span>")

    return ", ".join(parts), "\n  ".join(meta_tags), " and ".join(bibtex_names)


def build():
    if SITE_DIR.exists():
        shutil.rmtree(SITE_DIR)
    (SITE_DIR / "papers").mkdir(parents=True, exist_ok=True)
    (SITE_DIR / ".nojekyll").write_text("", encoding="utf-8")

    template_html = TEMPLATE_PATH.read_text(encoding="utf-8")
    records = []

    if SUBMISSIONS_DIR.exists():
        for sub_dir in sorted(SUBMISSIONS_DIR.iterdir(), reverse=True):
            if not sub_dir.is_dir():
                continue
            meta_file = sub_dir / "metadata.yml"
            if not meta_file.exists():
                continue

            meta = yaml.safe_load(meta_file.read_text(encoding="utf-8")) or {}
            slug = sub_dir.name
            title = str(meta.get("title", slug))
            status = str(meta.get("status", "Working Manuscript"))
            date = str(meta.get("date", ""))
            domain = str(meta.get("domain", "Nanophotonics & FDTD"))
            solver = str(meta.get("solver", "Not specified"))
            license_id = str(meta.get("license", "CC-BY-4.0"))
            abstract = str(meta.get("abstract", "")).strip()
            keywords = meta.get("keywords", []) or []
            doi = str(meta.get("doi", "")).strip()
            authors = meta.get("authors", []) or []

            paper_out_dir = SITE_DIR / "papers" / slug
            paper_out_dir.mkdir(parents=True, exist_ok=True)

            pdf_src = sub_dir / "paper.pdf"
            has_pdf = pdf_src.is_file()
            if has_pdf:
                shutil.copy2(pdf_src, paper_out_dir / "paper.pdf")
                meta_pdf = '<meta name="citation_pdf_url" content="paper.pdf" />'
                pdf_button = '<a class="btn btn-primary" href="paper.pdf" target="_blank" rel="noopener">Download / Open PDF</a>'
                pdf_section = (
                    '<section class="card">'
                    '<h2 style="margin-top:0;">Full Paper (PDF)</h2>'
                    '<iframe class="pdf-frame" src="paper.pdf" title="Paper PDF Viewer"></iframe>'
                    '</section>'
                )
            else:
                meta_pdf = ""
                pdf_button = '<span class="btn btn-secondary" style="opacity:0.65; cursor:default;">HTML &amp; Code Artifact (No PDF Attached)</span>'
                pdf_section = ""

            readme_file = sub_dir / "README.md"
            readme_md = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""
            readme_html = markdown.markdown(readme_md, extensions=["fenced_code", "tables"])

            authors_html, meta_authors, bibtex_authors = render_authors(authors)
            keywords_html = "".join(f'<span class="tag">{html.escape(str(k))}</span>' for k in keywords)

            if doi:
                doi_url = doi if doi.startswith("http") else f"https://doi.org/{doi}"
                doi_html = f'<a href="{html.escape(doi_url)}" target="_blank" rel="noopener">{html.escape(doi)}</a>'
            else:
                doi_html = "Pending Zenodo Release"

            year = date[:4] if len(date) >= 4 else "2026"
            bib_key = slug.replace("-", "_")
            bibtex = (
                f"@misc{{{bib_key},\n"
                f"  title        = {{{title}}},\n"
                f"  author       = {{{bibtex_authors}}},\n"
                f"  year         = {{{year}}},\n"
                f"  howpublished = {{PhotonArxiv ({REPO_URL}/tree/main/submissions/{slug})}},\n"
                f"  note         = {{Status: {status}; Solver: {solver}; License: {license_id}}}\n"
                f"}}"
            )

            page_html = template_html
            replacements = {
                "{{TITLE}}": html.escape(title),
                "{{STATUS}}": html.escape(status),
                "{{DATE}}": html.escape(date),
                "{{SLUG}}": html.escape(slug),
                "{{DOMAIN}}": html.escape(domain),
                "{{SOLVER}}": html.escape(solver),
                "{{LICENSE}}": html.escape(license_id),
                "{{ABSTRACT}}": html.escape(abstract),
                "{{AUTHORS_HTML}}": authors_html,
                "{{META_AUTHORS}}": meta_authors,
                "{{META_PDF}}": meta_pdf,
                "{{KEYWORDS_HTML}}": keywords_html,
                "{{PDF_BUTTON}}": pdf_button,
                "{{PDF_SECTION}}": pdf_section,
                "{{README_HTML}}": readme_html,
                "{{BIBTEX}}": html.escape(bibtex),
                "{{DOI_HTML}}": doi_html,
                "{{REPO_URL}}": html.escape(REPO_URL),
                "{{GITHUB_REPOSITORY}}": html.escape(REPO_SLUG),
            }
            for token, val in replacements.items():
                page_html = page_html.replace(token, val)

            (paper_out_dir / "index.html").write_text(page_html, encoding="utf-8")

            plain_authors = ", ".join(
                a.get("name", "Unknown") if isinstance(a, dict) else str(a) for a in authors
            )
            records.append({
                "slug": slug,
                "title": title,
                "status": status,
                "authors": plain_authors,
                "date": date,
                "domain": domain,
                "solver": solver,
                "license": license_id,
                "doi": doi,
                "abstract": abstract,
                "has_pdf": has_pdf,
                "html_url": f"{PAGES_BASE_URL}/papers/{slug}/index.html",
                "pdf_url": f"{PAGES_BASE_URL}/papers/{slug}/paper.pdf" if has_pdf else "",
                "code_url": f"{REPO_URL}/tree/main/submissions/{slug}",
                "keywords": [str(k) for k in keywords],
            })

    # Export JSON feed for embedding under "Working Manuscript" tab on publications.html
    (SITE_DIR / "manuscripts.json").write_text(
        json.dumps(records, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    cards_html = []
    for rec in records:
        pdf_pill = (
            f'<a class="pill pill-pdf" href="papers/{html.escape(rec["slug"])}/paper.pdf" target="_blank" rel="noopener">PDF</a>'
            if rec["has_pdf"]
            else ""
        )
        kw_str = " ".join(rec["keywords"]).lower()
        search_blob = html.escape(
            f'{rec["title"]} {rec["authors"]} {rec["domain"]} {rec["solver"]} {rec["status"]} {kw_str}'.lower()
        )
        cards_html.append(f"""
        <article class="paper-card" data-search="{search_blob}" data-domain="{html.escape(rec['domain'])}">
          <div class="paper-meta">
            <span class="id-badge">PhotonArxiv:{html.escape(rec['slug'])}</span>
            <span class="status-badge">{html.escape(rec['status'])}</span>
            <span>{html.escape(rec['date'])}</span>
            <span>&bull; {html.escape(rec['domain'])}</span>
            <span>&bull; Solver: {html.escape(rec['solver'])}</span>
          </div>
          <h2><a href="papers/{html.escape(rec['slug'])}/index.html">{html.escape(rec['title'])}</a></h2>
          <div class="paper-authors">{html.escape(rec['authors'])}</div>
          <p class="paper-abstract">{html.escape(rec['abstract'])}</p>
          <div class="paper-actions">
            <a class="pill pill-html" href="papers/{html.escape(rec['slug'])}/index.html">HTML Reader &amp; Reviews</a>
            {pdf_pill}
            <a class="pill pill-code" href="{html.escape(REPO_URL)}/tree/main/submissions/{html.escape(rec['slug'])}" target="_blank" rel="noopener">Code &amp; Data ({html.escape(rec['license'])})</a>
          </div>
        </article>
        """)

    domains = sorted({r["domain"] for r in records})
    domain_options = "".join(
        f'<option value="{html.escape(d)}">{html.escape(d)}</option>' for d in domains
    )

    index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>PhotonArxiv &mdash; Open FDTD &amp; Nanophotonics Research Catalog</title>
  <style>
    :root {{
      --bg: #f8fafc;
      --surface: #ffffff;
      --border: #e2e8f0;
      --text: #0f172a;
      --muted: #475569;
      --accent: #1d4ed8;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.6;
    }}
    header {{
      background: #0f172a;
      color: #f8fafc;
      padding: 2rem 1.5rem;
      border-bottom: 4px solid var(--accent);
    }}
    .container {{
      max-width: 980px;
      margin: 0 auto;
    }}
    .hero-top {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 1rem;
    }}
    h1 {{
      margin: 0;
      font-size: 2rem;
      letter-spacing: -0.02em;
    }}
    h1 span {{ color: #60a5fa; }}
    .subtitle {{
      color: #cbd5e1;
      margin: 0.5rem 0 0;
      max-width: 720px;
    }}
    .cta-group a {{
      display: inline-block;
      background: var(--accent);
      color: #ffffff;
      text-decoration: none;
      padding: 0.6rem 1rem;
      border-radius: 6px;
      font-weight: 600;
      font-size: 0.92rem;
      margin-left: 0.5rem;
    }}
    .cta-group a.secondary {{
      background: #1e293b;
      border: 1px solid #334155;
    }}
    main {{
      max-width: 980px;
      margin: 1.75rem auto;
      padding: 0 1.25rem 3rem;
    }}
    .controls {{
      display: flex;
      gap: 0.75rem;
      margin-bottom: 1.25rem;
      flex-wrap: wrap;
    }}
    .controls input, .controls select {{
      padding: 0.65rem 0.85rem;
      border: 1px solid var(--border);
      border-radius: 6px;
      font-size: 0.95rem;
      background: var(--surface);
    }}
    .controls input {{ flex: 1; min-width: 240px; }}
    .paper-card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 1.35rem 1.5rem;
      margin-bottom: 1rem;
    }}
    .paper-meta {{
      font-size: 0.83rem;
      color: var(--muted);
      display: flex;
      flex-wrap: wrap;
      gap: 0.45rem;
      align-items: center;
    }}
    .id-badge {{
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      background: #eff6ff;
      color: var(--accent);
      padding: 0.15rem 0.45rem;
      border-radius: 4px;
      font-weight: 600;
    }}
    .status-badge {{
      background: #fef3c7;
      color: #92400e;
      padding: 0.15rem 0.45rem;
      border-radius: 4px;
      font-weight: 600;
    }}
    .paper-card h2 {{
      margin: 0.45rem 0 0.3rem;
      font-size: 1.25rem;
    }}
    .paper-card h2 a {{
      color: var(--text);
      text-decoration: none;
    }}
    .paper-card h2 a:hover {{ color: var(--accent); }}
    .paper-authors {{
      font-size: 0.92rem;
      color: var(--muted);
      margin-bottom: 0.6rem;
    }}
    .paper-abstract {{
      font-size: 0.94rem;
      margin: 0 0 0.9rem;
      color: #334155;
    }}
    .paper-actions {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.5rem;
    }}
    .pill {{
      text-decoration: none;
      font-size: 0.82rem;
      font-weight: 600;
      padding: 0.3rem 0.7rem;
      border-radius: 5px;
      border: 1px solid var(--border);
    }}
    .pill-html {{ background: var(--accent); color: #ffffff; border-color: var(--accent); }}
    .pill-pdf {{ background: #fef2f2; color: #b91c1c; border-color: #fecaca; }}
    .pill-code {{ background: #f8fafc; color: var(--text); }}
    footer {{
      text-align: center;
      font-size: 0.85rem;
      color: var(--muted);
      margin-top: 2.5rem;
    }}
  </style>
</head>
<body>
  <header>
    <div class="container">
      <div class="hero-top">
        <div>
          <h1>Photon<span>Arxiv</span></h1>
          <p class="subtitle">
            Community-operated open-access repository for FDTD, computational electromagnetics, and nanophotonics working manuscripts, datasets, and reproducible solver workflows.
          </p>
        </div>
        <div class="cta-group">
          <a href="{html.escape(REPO_URL)}/issues/new?template=submission.yml" target="_blank" rel="noopener">+ Submit Research</a>
          <a class="secondary" href="https://haimabati-dey.github.io/publications.html" target="_blank" rel="noopener">Publications Homepage</a>
          <a class="secondary" href="{html.escape(REPO_URL)}" target="_blank" rel="noopener">GitHub Repo</a>
        </div>
      </div>
    </div>
  </header>

  <main>
    <div class="controls">
      <input id="searchInput" type="search" placeholder="Filter by title, author, solver (Meep, FDTD...), or keyword..." />
      <select id="domainFilter">
        <option value="">All Domains ({len(records)})</option>
        {domain_options}
      </select>
    </div>

    <div id="catalogList">
      {"".join(cards_html)}
    </div>

    <footer>
      Archived with persistent DOIs via Zenodo &bull; Automated catalog &amp; <code>manuscripts.json</code> generated from <code>submissions/</code>
    </footer>
  </main>

  <script>
    const searchInput = document.getElementById("searchInput");
    const domainFilter = document.getElementById("domainFilter");
    const cards = Array.from(document.querySelectorAll(".paper-card"));

    function filterCards() {{
      const q = searchInput.value.trim().toLowerCase();
      const d = domainFilter.value;
      for (const card of cards) {{
        const matchesQuery = !q || card.dataset.search.includes(q);
        const matchesDomain = !d || card.dataset.domain === d;
        card.style.display = matchesQuery && matchesDomain ? "" : "none";
      }}
    }}

    searchInput.addEventListener("input", filterCards);
    domainFilter.addEventListener("change", filterCards);
  </script>
</body>
</html>
"""
    (SITE_DIR / "index.html").write_text(index_html, encoding="utf-8")
    print(f"Built PhotonArxiv catalog with {len(records)} submission(s) in {SITE_DIR}/")


if __name__ == "__main__":
    build()

#!/usr/bin/env python3
"""Build the static project site from the public companion repository."""
import argparse
import re
from datetime import date
from html import escape
from pathlib import Path
from shutil import copyfile
from string import Template

from render import ROLES, ROOT, load

REPOSITORY = "https://github.com/YishuaiGeng/Solver-in-the-Loop-Survey"
PUBLIC_DOWNLOADS = (
    "assets/branding/solver-in-the-loop.svg",
    "assets/branding/solver-in-the-loop-mascot.svg",
    "assets/figures/overview.png",
    "data/papers.csv",
    "data/papers.json",
    "references/references.bib",
)


def figures():
    """Manuscript figures in order, as listed in assets/README.md."""
    rows = re.findall(r"^\| (\d+(?:\([a-z]\))?) \| \[([^\]]+)\]\((figures/[^)]+\.png)\) \|$",
                      (ROOT / "assets/README.md").read_text(encoding="utf-8"), re.M)
    return [(number, name, f"assets/{path}") for number, name, path in rows]


def figure_slides(captions):
    groups = {}
    for number, name, path in figures():
        groups.setdefault(number.split("(", 1)[0], []).append((number, name, path))
    slides = []
    for index, (number, panels) in enumerate(groups.items()):
        artwork = []
        for panel_number, name, path in panels:
            artwork.append(
                f'<a href="{path}"><img src="{path}" '
                f'alt="Figure {panel_number}: {escape(name)}" '
                f'loading="{"eager" if index == 0 else "lazy"}"></a>'
            )
        if len(panels) > 1:
            artwork = ['<div class="figure-panels">' + ''.join(
                f'<div class="figure-panel">{image}'
                f'<p class="panel-label">{escape(panel_number[len(number):])} '
                f'{escape(name)}</p></div>'
                for image, (panel_number, name, _) in zip(artwork, panels)
            ) + '</div>']
        slides.append(
            f'<figure class="slide" aria-roledescription="slide" aria-label="Figure {number}">'
            + ''.join(artwork)
            + f'<figcaption><strong>Figure {number}.</strong> '
              f'{escape(captions[number])}</figcaption></figure>'
        )
    return "\n          ".join(slides)


def make_index():
    snapshot = load("data/snapshot.json")
    manuscript = load("manuscript/links.json")
    start = date.fromisoformat(snapshot["eligibility_start"]).strftime("%B %Y")
    end = date.fromisoformat(snapshot["eligibility_end"]).strftime("%B %Y")
    paper_url = next(
        (manuscript[key] for key in ("doi_url", "pdf_url") if manuscript[key] != "not_reported"),
        None,
    )
    paper_link = (
        f'<a class="button" href="{escape(paper_url)}">Paper</a>'
        if paper_url
        else '<span class="button pending" aria-disabled="true">Paper · coming soon</span>'
    )

    citation = (ROOT / "README.md").read_text(encoding="utf-8").split("```bibtex\n", 1)[1]
    bibtex = citation.split("\n```", 1)[0]
    captions = load("site/captions.json")
    slides = figure_slides(captions)
    template = Template((ROOT / "site/index.html").read_text(encoding="utf-8"))
    return template.substitute(
        repository=REPOSITORY,
        study_count=f'{snapshot["studies"]:,}',
        coverage=f"{start}–{end}",
        paper_links=paper_link,
        role_links="\n        ".join(
            f'<a class="role-card" href="{REPOSITORY}/blob/main/papers/roles/{slug}.md">'
            f'<span class="role-code">{code}</span><strong>{escape(name)}</strong>'
            f'<span class="role-count">{snapshot["roles"][code]:,} studies</span>'
            f'<span class="role-summary">{escape(summary)}</span></a>'
            for code, (slug, name, summary) in ROLES.items()
        ),
        role_options="\n                ".join(
            f'<option value="{code}">{escape(name)}</option>'
            for code, (_, name, _) in ROLES.items()
        ),
        resource_count=f'{snapshot["benchmark_resources"]:,}',
        reference_count=f'{snapshot["manuscript_references"]:,}',
        bibtex=escape(bibtex, quote=False),
        figure_slides=slides,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Empty directory for the generated site")
    output = parser.parse_args().output
    output.mkdir(parents=True, exist_ok=True)
    if any(output.iterdir()):
        parser.error(f"Output directory must be empty: {output}")
    (output / "index.html").write_text(make_index(), encoding="utf-8")
    for name in ("style.css", "catalogue.js", "figures.js"):
        copyfile(ROOT / "site" / name, output / name)
    for name in PUBLIC_DOWNLOADS + tuple(path for _, _, path in figures()):
        target = output / name
        target.parent.mkdir(parents=True, exist_ok=True)
        copyfile(ROOT / name, target)
    (output / ".nojekyll").touch()


if __name__ == "__main__":
    main()

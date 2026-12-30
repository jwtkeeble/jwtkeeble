#!/usr/bin/env python3
"""Draw the README language chart from local git clones.

List one repository path per line in scripts/repos.txt (git-ignored, so private
names stay private), then run: python3 scripts/language_chart.py
Only tracked files count, unless the line ends in "+untracked", which also counts
new files that git does not ignore. Files with identical content count once.
"""
import subprocess
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"
TOP = 3
LANGUAGES = {
    ".py": "Python", ".jl": "Julia", ".sh": "Shell", ".cu": "CUDA",
    ".f": "Fortran", ".f90": "Fortran", ".c": "C/C++", ".cpp": "C/C++",
    ".h": "C/C++", ".js": "JavaScript", ".ts": "TypeScript",
    ".tsx": "TypeScript", ".rs": "Rust",
}
FONT = "-apple-system,Segoe UI,Helvetica,Arial,sans-serif"
THEMES = {
    "light": ("#ffffff", "#1f2937", "#59636e", "#d1d9e0",
              ["#1d4ed8", "#7c3aed", "#0f766e", "#9ca3af"]),
    "dark": ("#0d1117", "#e6edf3", "#9198a1", "#30363d",
             ["#60a5fa", "#a78bfa", "#2dd4bf", "#6b7280"]),
}


def git(repo, *args, stdin=None):
    return subprocess.run(["git", "-C", str(repo), *args], input=stdin,
                          capture_output=True, text=True, check=True).stdout


def count(repo, seen, untracked=False):
    entries = []
    for entry in filter(None, git(repo, "ls-files", "-s", "-z").split("\0")):
        meta, name = entry.split("\t", 1)
        mode, blob, _ = meta.split()
        if mode.startswith("100"):
            entries.append((name, blob))
    if untracked:
        names = [n for n in git(repo, "ls-files", "-o", "--exclude-standard", "-z").split("\0")
                 if Path(n).suffix.lower() in LANGUAGES and not (repo / n).is_symlink()]
        if names:
            hashes = git(repo, "hash-object", "--stdin-paths", stdin="\n".join(names) + "\n")
            entries += zip(names, hashes.split())
    sizes = Counter()
    for name, blob in entries:
        language = LANGUAGES.get(Path(name).suffix.lower())
        path = repo / name
        if not language or blob in seen or not path.is_file():
            continue
        seen.add(blob)
        sizes[language] += path.stat().st_size
    return sizes


def draw(shares, theme):
    bg, fg, muted, border, colours = THEMES[theme]
    label = ", ".join(f"{k} {v:.1f}%" for k, v in shares)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="560" height="104" role="img" '
        f'aria-label="Languages by code size: {label}" font-family="{FONT}">',
        f'<rect x=".5" y=".5" width="559" height="103" rx="6" fill="{bg}" stroke="{border}"/>',
        f'<text x="20" y="30" font-size="14" font-weight="600" fill="{fg}">Languages by code size</text>',
        '<clipPath id="bar"><rect x="20" y="44" width="520" height="10" rx="5"/></clipPath>',
        '<g clip-path="url(#bar)">',
    ]
    x = 20
    for i, ((_, share), colour) in enumerate(zip(shares, colours)):
        width = 5.2 * share
        gap = 2 if i < len(shares) - 1 else 0
        parts.append(f'<rect x="{x:.1f}" y="44" width="{max(width - gap, 1):.1f}" height="10" fill="{colour}"/>')
        x += width
    parts.append("</g>")
    for i, ((name, share), colour) in enumerate(zip(shares, colours)):
        x = 20 + 133 * i
        parts.append(f'<circle cx="{x + 5}" cy="78" r="5" fill="{colour}"/>'
                     f'<text x="{x + 17}" y="82" font-size="13" fill="{fg}">{name} '
                     f'<tspan fill="{muted}">{share:.1f}%</tspan></text>')
    return "\n".join(parts) + "\n</svg>\n"


def main():
    lines = (HERE / "repos.txt").read_text().splitlines()
    total, seen = Counter(), set()
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        untracked = line.endswith("+untracked")
        repo = Path(line.removesuffix("+untracked").strip()).expanduser()
        sizes = count(repo, seen, untracked)
        total += sizes
        print(f"{repo.name}: {dict(sizes)}")
    size = sum(total.values())
    if not size:
        raise SystemExit("No code found in the listed repositories.")
    shares = [(k, 100 * v / size) for k, v in total.most_common(TOP)]
    other = 100 - sum(v for _, v in shares)
    if other > 0.05:
        shares.append(("Other", other))
    print(shares)
    ASSETS.mkdir(exist_ok=True)
    for theme in THEMES:
        (ASSETS / f"languages-{theme}.svg").write_text(draw(shares, theme))


if __name__ == "__main__":
    main()

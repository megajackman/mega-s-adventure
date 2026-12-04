from pathlib import Path
import shutil


build_dir = Path("build/web")
index_path = build_dir / "index.html"
css_source = Path("chromebook.css")
css_destination = build_dir / css_source.name
site_dir = Path("docs")
archive_paths = list(build_dir.glob("*.tar.gz"))

if not index_path.is_file():
    raise FileNotFoundError(f"Pygbag output not found: {index_path}")
if len(archive_paths) != 1:
    raise RuntimeError(f"Expected one Pygbag game archive in {build_dir}, found {len(archive_paths)}")

html = index_path.read_text(encoding="utf-8")
stylesheet = '<link rel="stylesheet" href="chromebook.css">'
if stylesheet not in html:
    html = html.replace("</head>", f"    {stylesheet}\n</head>", 1)

index_path.write_text(html, encoding="utf-8")
css_destination.write_bytes(css_source.read_bytes())

site_dir.mkdir(exist_ok=True)
for source in (index_path, css_destination, archive_paths[0], build_dir / "favicon.png"):
    if not source.is_file():
        raise FileNotFoundError(f"Pygbag output not found: {source}")
    shutil.copy2(source, site_dir / source.name)

(site_dir / ".nojekyll").touch()

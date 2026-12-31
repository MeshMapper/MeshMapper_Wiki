# MeshMapper Wiki

Source for [wiki.meshmapper.net](https://wiki.meshmapper.net), the documentation for MeshMapper, built with [Zensical](https://zensical.org/).

## Editing

Pages live in `docs/` and the sidebar is defined by `nav` in `mkdocs.yml`. Link between pages with relative links (e.g. `[Backbone](backbone.md)`) so broken links are caught by the build.

## Building Locally

```bash
python -m pip install zensical pyyaml
zensical serve  # preview at http://127.0.0.1:8000
ZENSICAL=zensical python tools/release_notes.py check  # validate navigation and build as in CI
```

Pushing to `main` builds and deploys the site to GitHub Pages.

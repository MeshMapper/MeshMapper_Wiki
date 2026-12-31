# MeshMapper Wiki

Source for [wiki.meshmapper.net](https://wiki.meshmapper.net), the documentation for MeshMapper, built with [Zensical](https://zensical.org/).

## Editing

Pages live in `docs/`, in one folder per menu section. Images go in the matching folder under `docs/assets/`.

- **New page:** add the file to the right folder and it shows up at the end of that section. To choose its place or give it a shorter name, list it in `docs/.nav.yml`.
- **New folder:** add it to `docs/.nav.yml`, otherwise its pages are not in the menu.
- **Moved or renamed page:** add its old path to `redirect_maps` in `zensical.toml` so old links keep working.
- **Links:** use relative links between pages (e.g. `[Backbone](../map/backbone.md)`) so broken links are caught by the build.
- **Release notes:** see [RELEASE_NOTES.md](RELEASE_NOTES.md).

## Building Locally

```bash
python -m pip install zensical pyyaml
zensical serve  # preview at http://127.0.0.1:8000
ZENSICAL=zensical python tools/release_notes.py check  # validate navigation and build as in CI
```

Pull requests are built and checked automatically, without being published. Pushing to `main` builds and deploys the site to GitHub Pages.

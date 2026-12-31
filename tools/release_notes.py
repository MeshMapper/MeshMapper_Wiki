#!/usr/bin/env python3
"""Write MeshMapper release-notes pages.

`add` uses only the standard library. `check` uses PyYAML from Zensical's
environment. See RELEASE_NOTES.md at the wiki root for the rules.

    tools/release_notes.py add --product app|server --version vX.Y.Z \\
        --date YYYY-MM-DD --notes-file FILE [--covers vA..vB] [--replace]
    tools/release_notes.py check

`add` writes docs/release-notes/<product>/<version>.md. The menu picks the page
up by itself: docs/.nav.yml lists every file in that folder, newest first.

`check` looks for menu entries without a page, then runs `zensical build
--strict` (the wiki deploy's own gate).
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent

PRODUCTS = {'app': 'App', 'server': 'Server'}

DEFAULT_ZENSICAL = '~/.venvs/zensical/bin/zensical'

MONTHS = ('January', 'February', 'March', 'April', 'May', 'June', 'July',
          'August', 'September', 'October', 'November', 'December')

SECTIONS = ('## ✨ New', '## 🐛 Fixes')

_VERSION_RE = re.compile(r'v([0-9]+)\.([0-9]+)\.([0-9]+)')
_COVERS_RE = re.compile(r'(v[0-9]+\.[0-9]+\.[0-9]+)\.\.(v[0-9]+\.[0-9]+\.[0-9]+)')
_ISO_DATE_RE = re.compile(r'[0-9]{4}-[0-9]{2}-[0-9]{2}')


def version_key(v: str) -> tuple[int, int, int]:
    """Numeric sort key for `vX.Y.Z`; anything else raises ValueError."""
    m = _VERSION_RE.fullmatch(v) if isinstance(v, str) else None
    if m is None:
        raise ValueError('version must look like v1.2.3, got %r' % (v,))
    return int(m.group(1)), int(m.group(2)), int(m.group(3))


def _product_name(product: str) -> str:
    try:
        return PRODUCTS[product]
    except KeyError:
        raise ValueError('product must be one of %s, got %r'
                         % (', '.join(PRODUCTS), product)) from None


def _long_date(d: date) -> str:
    return '%s %d, %d' % (MONTHS[d.month - 1], d.day, d.year)


def page_text(product: str, version: str, released: date, body: str,
              covers: tuple[str, str] | None) -> str:
    """The full page: menu label, title, release line, then the notes body."""
    name = _product_name(product)
    version_key(version)
    line = 'Released ' + _long_date(released)
    if covers is not None:
        first, last = covers
        if version_key(first) > version_key(last):
            raise ValueError('covers range runs backwards: %s to %s'
                             % (first, last))
        line += '. Covers %s to %s.' % (first, last)
    body = body.replace('\r\n', '\n').strip()
    return ('---\ntitle: %s\n---\n\n# MeshMapper %s %s\n\n*%s*\n\n%s\n'
            % (version, name, version, line, body))


def check_body(body: str) -> None:
    """Raise ValueError if the notes body is not safe or not in house shape."""
    lines = body.splitlines()
    for n, line in enumerate(lines, 1):
        if line.startswith('# '):
            raise ValueError(
                'line %d starts a title ("# "); the page title is added for '
                'you, use "## " sections' % n)
    if '—' in body:
        raise ValueError('notes contain an em dash; use a comma, colon or '
                         'a new sentence')
    present = {line.rstrip() for line in lines}
    if not any(s in present for s in SECTIONS):
        raise ValueError('notes need a "%s" or "%s" section'
                         % SECTIONS)


def _fail(message: str) -> int:
    print('error: %s' % message, file=sys.stderr)
    return 1


def _cmd_add(args: argparse.Namespace) -> int:
    try:
        version_key(args.version)
        if not _ISO_DATE_RE.fullmatch(args.date):
            raise ValueError('date must look like 2026-11-01, got %r'
                             % args.date)
        released = date.fromisoformat(args.date)
        covers = None
        if args.covers is not None:
            if args.product != 'server':
                raise ValueError('--covers only applies to --product server')
            m = _COVERS_RE.fullmatch(args.covers)
            if m is None:
                raise ValueError('--covers must look like v1.5.10..v1.5.100, '
                                 'got %r' % args.covers)
            covers = (m.group(1), m.group(2))

        page = ROOT / 'docs' / 'release-notes' / args.product / (args.version + '.md')
        rel = page.relative_to(ROOT)
        if page.exists() and not args.replace:
            raise ValueError('page exists: %s (use --replace to overwrite)'
                             % rel)

        body = Path(args.notes_file).read_bytes().decode('utf-8')
        check_body(body)
        text = page_text(args.product, args.version, released, body, covers)
    except (ValueError, OSError) as exc:
        return _fail(str(exc))

    try:
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_bytes(text.encode('utf-8'))
    except OSError as exc:
        return _fail(str(exc))
    print('wrote %s' % rel)
    return 0


def _nav_pages(entry):
    """Walk both titled and bare links in nested navigation groups."""
    if isinstance(entry, dict):
        for child in entry.values():
            yield from _nav_pages(child)
    elif isinstance(entry, list):
        for child in entry:
            yield from _nav_pages(child)
    elif isinstance(entry, str):
        url = urlsplit(entry)
        path = unquote(url.path).lstrip('/')
        # A pattern such as map/*.md adds pages by itself, it names none.
        if (not url.scheme and not url.netloc and path.endswith('.md')
                and '*' not in path):
            yield path


def _cmd_check(_args: argparse.Namespace) -> int:
    """Run `zensical build --strict`, the same gate the wiki deploy uses.

    Zensical does not warn about a menu entry for a missing page, so that is
    checked here first.
    """
    zensical = os.path.expanduser(os.environ.get('ZENSICAL') or DEFAULT_ZENSICAL)
    try:
        import yaml
    except ModuleNotFoundError:
        # Keep the standalone CLI usable without activating the virtualenv.
        executable = shutil.which(zensical)
        if not executable:
            print('error: cannot run %s' % zensical, file=sys.stderr)
            return 127
        python = Path(executable).absolute().with_name('python')
        if python.is_file() and python.parent != Path(sys.executable).parent:
            return subprocess.run([str(python), __file__, 'check']).returncode
        return _fail('run check in the Zensical environment with PyYAML installed')

    try:
        docs = ROOT / 'docs'
        menu = yaml.load((docs / '.nav.yml').read_text(encoding='utf-8'),
                         Loader=yaml.BaseLoader)
        if not isinstance(menu, dict):
            return _fail('expected a mapping in docs/.nav.yml')
        missing = [page for page in _nav_pages(menu.get('nav'))
                   if not (docs / page).is_file()]
    except (OSError, ValueError, yaml.YAMLError) as exc:
        return _fail(str(exc))
    if missing:
        return _fail('menu lists missing pages: %s' % ', '.join(missing))

    try:
        proc = subprocess.run(
            [zensical, 'build', '--strict'],
            cwd=str(ROOT), stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, universal_newlines=True)
    except OSError as exc:
        print('error: cannot run %s: %s' % (zensical, exc), file=sys.stderr)
        return 127
    if proc.returncode != 0:
        sys.stdout.write(proc.stdout or '')
        sys.stderr.write(proc.stderr or '')
    return proc.returncode


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog='release_notes.py',
        description='Write MeshMapper release-notes pages.')
    sub = parser.add_subparsers(dest='command', required=True)

    add = sub.add_parser('add', help='write a page')
    add.add_argument('--product', required=True, choices=sorted(PRODUCTS))
    add.add_argument('--version', required=True, help='vX.Y.Z')
    add.add_argument('--date', required=True, help='release date, YYYY-MM-DD')
    add.add_argument('--notes-file', required=True,
                     help='markdown body with ## ✨ New / ## 🐛 Fixes')
    add.add_argument('--covers', help='server roll-up range, vA..vB')
    add.add_argument('--replace', action='store_true',
                     help='overwrite an existing page')
    add.set_defaults(func=_cmd_add)

    check = sub.add_parser('check', help='run zensical build --strict')
    check.set_defaults(func=_cmd_check)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return exc.code if isinstance(exc.code, int) else 2
    return args.func(args)


if __name__ == '__main__':
    sys.exit(main())

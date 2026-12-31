"""Tests for tools/release_notes.py. Run from the wiki root, with the Python
that has Zensical and PyYAML installed:

    ~/.venvs/zensical/bin/python -m unittest discover -s tools/tests -t .
"""
from __future__ import annotations

import contextlib
import io
import os
import shutil
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest import mock

from tools import release_notes as rn

BODY = '## ✨ New\n- **Thing:** it does a thing.\n\n## 🐛 Fixes\n- **Bug:** fixed.\n'

# A small docs/.nav.yml: named pages, an untitled overview and a release folder.
NAV_YML = """\
nav:
  - Help:
    - Troubleshooting: help/troubleshooting.md
    - help/*

  - Release Notes:
    - release-notes/index.md
    - App:
      - glob: release-notes/app/*
"""


class PageTextTests(unittest.TestCase):
    def test_app_header(self) -> None:
        text = rn.page_text('app', 'v1.4.1', date(2026, 11, 1), BODY, None)
        self.assertTrue(text.startswith(
            '---\ntitle: v1.4.1\n---\n\n'
            '# MeshMapper App v1.4.1\n\n*Released November 1, 2026*\n\n'))
        self.assertIn('## ✨ New', text)
        self.assertTrue(text.endswith('\n'))
        self.assertFalse(text.endswith('\n\n'))

    def test_server_covers_line(self) -> None:
        text = rn.page_text('server', 'v1.5.100', date(2026, 11, 1), BODY,
                            ('v1.5.10', 'v1.5.100'))
        self.assertIn('\n---\n\n# MeshMapper Server v1.5.100\n\n', text)
        self.assertIn(
            '*Released November 1, 2026. Covers v1.5.10 to v1.5.100.*', text)

    def test_day_is_not_zero_padded(self) -> None:
        text = rn.page_text('app', 'v1.4.1', date(2026, 3, 5), BODY, None)
        self.assertIn('*Released March 5, 2026*', text)

    def test_unknown_product_raises(self) -> None:
        with self.assertRaises(ValueError):
            rn.page_text('web', 'v1.0.0', date(2026, 1, 1), BODY, None)


class CheckBodyTests(unittest.TestCase):
    def test_refuses_bad_bodies(self) -> None:
        for bad in ('# Title', 'a — b', '- no sections'):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    rn.check_body(bad)

    def test_title_line_refused_inside_valid_body(self) -> None:
        with self.assertRaises(ValueError):
            rn.check_body('# Title\n## ✨ New\n- **A:** b.')

    def test_hash_without_space_and_deeper_headings_are_fine(self) -> None:
        rn.check_body('## ✨ New\n- **A:** see #123.\n\n### Detail\n- x\n')

    def test_one_section_is_enough(self) -> None:
        rn.check_body('## ✨ New\n- **A:** b.')
        rn.check_body('## 🐛 Fixes\n- **A:** b.')

    def test_valid_body_passes(self) -> None:
        rn.check_body('## ✨ New\n- **A:** b.')
        rn.check_body(BODY)


class VersionKeyTests(unittest.TestCase):
    def test_rejects_malformed(self) -> None:
        for bad in ('1.4.1', 'v1.4', 'v1.4.1.2', 'v1.4.x', 'v1.4.1\n',
                    ' v1.4.1', 'V1.4.1', ''):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    rn.version_key(bad)

    def test_numeric_order(self) -> None:
        self.assertEqual(rn.version_key('v1.4.10'), (1, 4, 10))
        self.assertTrue(rn.version_key('v1.4.10') > rn.version_key('v1.4.9'))
        self.assertTrue(rn.version_key('v1.10.0') > rn.version_key('v1.9.9'))


class CliTests(unittest.TestCase):
    """Drive main() against a scratch wiki tree."""

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / 'docs' / 'release-notes').mkdir(parents=True)
        (self.root / 'docs' / 'help').mkdir()
        (self.root / 'docs' / '.nav.yml').write_text(NAV_YML, encoding='utf-8')
        for page in ('help/troubleshooting', 'release-notes/index'):
            (self.root / 'docs' / (page + '.md')).touch()
        self.notes = self.root / 'notes.md'
        self.notes.write_text(BODY, encoding='utf-8')
        patcher = mock.patch.object(rn, 'ROOT', self.root)
        patcher.start()
        self.addCleanup(patcher.stop)

    def run_cli(self, *argv: str) -> tuple[int, str]:
        err = io.StringIO()
        with contextlib.redirect_stderr(err), \
                contextlib.redirect_stdout(io.StringIO()):
            code = rn.main(list(argv))
        return code, err.getvalue()

    def add(self, product: str = 'app', version: str = 'v1.4.1',
            *extra: str) -> tuple[int, str]:
        return self.run_cli(
            'add', '--product', product, '--version', version,
            '--date', '2026-11-01', '--notes-file', str(self.notes), *extra)

    def page(self, product: str, version: str) -> Path:
        return self.root / 'docs' / 'release-notes' / product / f'{version}.md'

    def test_add_writes_only_the_page(self) -> None:
        code, _ = self.add()
        self.assertEqual(code, 0)
        text = self.page('app', 'v1.4.1').read_text(encoding='utf-8')
        self.assertTrue(text.startswith(
            '---\ntitle: v1.4.1\n---\n\n'
            '# MeshMapper App v1.4.1\n\n*Released November 1, 2026*\n\n'))
        self.assertEqual(
            (self.root / 'docs' / '.nav.yml').read_text(encoding='utf-8'),
            NAV_YML)

    def test_add_server_with_covers(self) -> None:
        code, _ = self.add('server', 'v1.5.100', '--covers', 'v1.5.10..v1.5.100')
        self.assertEqual(code, 0)
        text = self.page('server', 'v1.5.100').read_text(encoding='utf-8')
        self.assertIn('Covers v1.5.10 to v1.5.100.*', text)

    def test_existing_page_refused_without_replace(self) -> None:
        self.assertEqual(self.add()[0], 0)
        page_before = self.page('app', 'v1.4.1').read_text(encoding='utf-8')
        self.notes.write_text('## ✨ New\n- **Other:** text.\n', encoding='utf-8')
        code, err = self.add()
        self.assertNotEqual(code, 0)
        self.assertIn('exists', err)
        self.assertEqual(self.page('app', 'v1.4.1').read_text(encoding='utf-8'),
                         page_before)

    def test_replace_rewrites_page(self) -> None:
        self.assertEqual(self.add()[0], 0)
        self.notes.write_text('## ✨ New\n- **Other:** text.\n', encoding='utf-8')
        code, _ = self.add('app', 'v1.4.1', '--replace')
        self.assertEqual(code, 0)
        self.assertIn('**Other:**',
                      self.page('app', 'v1.4.1').read_text(encoding='utf-8'))

    def test_bad_body_writes_nothing(self) -> None:
        self.notes.write_text('## ✨ New\n- a — b\n', encoding='utf-8')
        code, err = self.add()
        self.assertNotEqual(code, 0)
        self.assertIn('em dash', err)
        self.assertFalse(self.page('app', 'v1.4.1').exists())

    def test_bad_arguments_fail(self) -> None:
        self.assertNotEqual(self.add('app', '1.4.1')[0], 0)
        self.assertNotEqual(
            self.run_cli('add', '--product', 'app', '--version', 'v1.4.1',
                         '--date', '01/11/2026', '--notes-file',
                         str(self.notes))[0], 0)
        self.assertNotEqual(
            self.add('server', 'v1.5.100', '--covers', 'v1.5.10-v1.5.100')[0], 0)
        self.assertNotEqual(
            self.add('app', 'v1.4.1', '--covers', 'v1.4.0..v1.4.1')[0], 0)
        self.assertNotEqual(
            self.run_cli('add', '--product', 'app', '--version', 'v1.4.1',
                         '--date', '2026-11-01', '--notes-file',
                         str(self.root / 'missing.md'))[0], 0)

    def run_cli_both(self, *argv: str) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = rn.main(list(argv))
        return code, out.getvalue(), err.getvalue()

    def fake_zensical(self, returncode: int, stdout: str = '',
                      stderr: str = '') -> tuple[dict, object]:
        seen: dict = {}

        def fake_run(cmd, **kwargs):
            seen['cmd'] = cmd
            seen['cwd'] = kwargs.get('cwd')
            seen['kwargs'] = kwargs
            return mock.Mock(returncode=returncode, stdout=stdout,
                             stderr=stderr)

        return seen, fake_run

    def test_check_catches_missing_pages_in_nested_yaml(self) -> None:
        (self.root / 'docs' / '.nav.yml').write_text("""\
nav:
  - Guides:
      - First: "missing.md"  # quoted path
      - 'second page.md'
      - More: [third.md, 'fourth.md#section']
""", encoding='utf-8')
        with mock.patch.object(rn.subprocess, 'run') as build:
            code, _, err = self.run_cli_both('check')
        self.assertEqual(code, 1)
        for page in ('missing.md', 'second page.md', 'third.md', 'fourth.md'):
            self.assertIn(page, err)
        build.assert_not_called()

    def test_check_only_validates_local_menu_pages(self) -> None:
        (self.root / 'docs' / '.nav.yml').write_text("""\
nav:
  - Help: 'help/troubleshooting.md#general'
  - help/*.md
  - glob: release-notes/app/*.md
  - External: https://example.org/guide.md
  - //example.org/other.md
""", encoding='utf-8')
        _, fake_run = self.fake_zensical(0)
        with mock.patch.object(rn.subprocess, 'run', fake_run):
            self.assertEqual(self.run_cli_both('check'), (0, '', ''))

    def test_check_runs_zensical_strict(self) -> None:
        seen, fake_run = self.fake_zensical(3, 'BUILD OUT', 'BUILD ERR')
        with mock.patch.dict(os.environ, {'ZENSICAL': '/x/zensical'}), \
                mock.patch.object(rn.subprocess, 'run', fake_run):
            code, out, err = self.run_cli_both('check')
        self.assertEqual(code, 3)
        self.assertEqual(seen['cmd'], ['/x/zensical', 'build', '--strict'])
        self.assertEqual(seen['cwd'], str(self.root))
        # A failing build shows what Zensical said.
        self.assertIn('BUILD OUT', out)
        self.assertIn('BUILD ERR', err)

    def test_check_is_silent_when_the_build_passes(self) -> None:
        _, fake_run = self.fake_zensical(0, 'noisy info lines', 'warning banner')
        with mock.patch.dict(os.environ, {'ZENSICAL': '/x/zensical'}), \
                mock.patch.object(rn.subprocess, 'run', fake_run):
            code, out, err = self.run_cli_both('check')
        self.assertEqual(code, 0)
        self.assertEqual(out, '')
        self.assertEqual(err, '')

    def test_check_reports_a_missing_zensical(self) -> None:
        with mock.patch.dict(os.environ, {'ZENSICAL': '/nonexistent/zensical'}):
            code, _, err = self.run_cli_both('check')
        self.assertEqual(code, 127)
        self.assertIn('cannot run', err)


REAL_ROOT = Path(__file__).resolve().parents[2]
REAL_ZENSICAL = os.path.expanduser(os.environ.get('ZENSICAL') or rn.DEFAULT_ZENSICAL)


@unittest.skipUnless(
    shutil.which(REAL_ZENSICAL),
    'zensical not found at %s (set ZENSICAL or create ~/.venvs/zensical)'
    % REAL_ZENSICAL)
class CheckRunsRealZensicalTests(unittest.TestCase):
    """No mocking of zensical: `check` must fail on what `--strict` fails on."""

    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / 'wiki'
        shutil.copytree(
            REAL_ROOT, self.root,
            ignore=shutil.ignore_patterns('.git', '__pycache__', 'site',
                                          '.DS_Store'))
        patcher = mock.patch.object(rn, 'ROOT', self.root)
        patcher.start()
        self.addCleanup(patcher.stop)

    def run_check(self) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = rn.main(['check'])
        return code, out.getvalue(), err.getvalue()

    def add_page(self, body: str, version: str = 'v9.9.9') -> None:
        notes = self.root / 'notes.md'
        notes.write_text(body, encoding='utf-8')
        with contextlib.redirect_stdout(io.StringIO()):
            code = rn.main(['add', '--product', 'app', '--version', version,
                            '--date', '2026-11-01',
                            '--notes-file', str(notes)])
        self.assertEqual(code, 0)

    def test_clean_tree_passes(self) -> None:
        self.add_page('## ✨ New\n- **Fine:** nothing wrong here.\n')
        code, out, err = self.run_check()
        self.assertEqual(code, 0, out + err)

    def test_broken_link_fails_the_check(self) -> None:
        self.add_page('## ✨ New\n- **Bad:** see [this](nope.md).\n')
        code, out, err = self.run_check()
        self.assertNotEqual(code, 0)
        # The link itself is split up by colour codes, its location is not.
        self.assertIn('release-notes/app/v9.9.9.md:10', out + err)

    def test_untitled_nav_entry_for_a_missing_page_fails_the_check(self) -> None:
        (self.root / 'docs' / 'release-notes' / 'index.md').unlink()
        code, out, err = self.run_check()
        self.assertNotEqual(code, 0)
        self.assertIn('release-notes/index.md', out + err)

    def test_nav_entry_for_a_missing_page_fails_the_check(self) -> None:
        (self.root / 'docs' / 'map' / 'backbone.md').unlink()
        code, out, err = self.run_check()
        self.assertNotEqual(code, 0)
        self.assertIn('menu lists missing pages: map/backbone.md', out + err)

    def test_menu_lists_releases_newest_first(self) -> None:
        for version in ('v9.9.9', 'v9.9.10'):
            self.add_page('## ✨ New\n- **Fine:** nothing wrong here.\n', version)
        code, out, err = self.run_check()
        self.assertEqual(code, 0, out + err)
        home = (self.root / 'site' / 'index.html').read_text(encoding='utf-8')
        found = [home.find('release-notes/app/%s/' % v)
                 for v in ('v9.9.10', 'v9.9.9', 'v1.5.0', 'v1.4.1')]
        self.assertNotIn(-1, found)
        self.assertEqual(found, sorted(found))


if __name__ == '__main__':
    unittest.main()

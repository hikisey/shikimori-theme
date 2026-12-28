"""Проверки сборки без сети: python3 tools/test_build.py."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import build
import build_themes


class BuildTests(unittest.TestCase):
    def test_indent_preserves_continuations(self):
        source = ('.a,\n    .b {\n    --value: first,\n        second;\n'
                  '    content: "a;\\\n    b";\n        color: red;\n}')
        result = build.normalize_indent(source)
        self.assertIn('\n\t--value: first,\n        second;', result)
        self.assertIn('\n\t\tcolor: red;', result)
        self.assertIn('.a,\n    .b', result)
        self.assertIn('"a;\\\n    b"', result)
        self.assertEqual(source, result.expandtabs(4))

    def test_cuts_use_utf8_and_keep_media_whole(self):
        first = '@media screen { .a { content: "ёж}"; } }'
        last = '.b{color:red}'
        self.assertEqual(build.split(first + last, len((first + last).encode()) - 1),
                         [first + '\n', last + '\n'])

    def test_failed_build_preserves_previous_files_and_version(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'src').mkdir()
            (root / 'tools').mkdir()
            (root / 'src/manifest.txt').write_text('test.css\n')
            script = root / 'tools/build.py'
            script.write_bytes(Path(build.__file__).read_bytes())
            source = root / 'src/test.css'
            version = ':root { --theme-version: "1.0.0"; }\n'
            source.write_text(version)
            command = [sys.executable, str(script), '--max', '300']
            subprocess.run(command, check=True, capture_output=True)

            def outputs():
                return {f.name: f.read_bytes() for f in (root / 'css').glob('*.css')}

            previous = outputs()
            for extra, message in [('.x{color:red}\n' * 80, '4 первых'),
                                   ('.x{content:"' + 'я' * 100 + '"}', 'не помещается'),
                                   ('/*', 'незакрытый комментарий')]:
                source.write_text(version + extra)
                result = subprocess.run(command + ['--version', '2.0.0'], capture_output=True, text=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(message, result.stderr)
                self.assertEqual(source.read_text(), version + extra)
                self.assertEqual(outputs(), previous)

    def test_update_block(self):
        site = (build_themes.ROOT / 'site.css').read_text()
        ver, imports = build_themes.update_info(site)
        for invalid in [site.replace(ver + '/css/part_03', 'v0.0.0/css/part_03'),
                        site.replace(imports, ''), site + '\n' + imports]:
            with self.assertRaises(SystemExit):
                build_themes.update_info(invalid)
        for name in ['README.md', *build_themes.CLUBS]:
            text = (build_themes.ROOT / name).read_text()
            blocks = [part.split('\n```')[0] for part in text.split('```css\n')[1:]]
            self.assertEqual(blocks[0], imports)
            for slug, block in zip(build_themes.THEMES, blocks[-len(build_themes.THEMES):], strict=True):
                style = (build_themes.ROOT / 'themes' / slug / 'site.css').read_text().rstrip()
                self.assertEqual(block, style)
                self.assertIn(imports, style)

    def test_club_guide(self):
        readme = (build_themes.ROOT / 'README.md').read_text()
        guide = build_themes.palette_guide(readme)
        guides = set()
        for name, topic in build_themes.CLUBS.items():
            club = (build_themes.ROOT / name).read_text()
            self.assertIn(guide, club)
            self.assertIn(f'[url={topic}]Баги и предложения[/url]', club)
            guides.add(club.replace(topic, 'TOPIC'))
        self.assertEqual(len(guides), 1)
        self.assertNotIn('`', guide)
        self.assertNotIn('[!WARNING]', guide)
        for key in ('--accent', '--bg-image-mobile', '--profile-banner-height', '--glass-blur', '--text-2'):
            self.assertIn(f'[b]{key}[/b]', guide)


if __name__ == '__main__':
    unittest.main()

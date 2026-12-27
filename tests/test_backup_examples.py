"""Exercise both editions' backup scripts without a daemon or a database."""
from html import unescape
from pathlib import Path
import re
import shutil
import subprocess
import tarfile
import tempfile
import textwrap
import unittest

from tools.build_html_reader import process_file


ROOT = Path(__file__).resolve().parents[1]
EDITIONS = (ROOT, ROOT / "en")
POSTGRES = "21_case_devops/21.7_practical_examples.md"


def snippet(path, needle, language="bash"):
    blocks = re.findall(r"^```" + language + r"\n(.*?)^```", path.read_text(), re.S | re.M)
    block, = [block for block in blocks if needle in block]
    return re.sub(r"^\$ ", "", block, flags=re.M)


def run(script, cwd):
    return subprocess.run(
        ["/bin/bash", "-c", script], cwd=cwd, capture_output=True, text=True,
        env={"PATH": "/usr/bin:/bin"}, timeout=5,
    )


class BackupTest(unittest.TestCase):
    def test_mysql_commits_only_complete_dumps(self):
        for root in EDITIONS:
            script = snippet(root / "11_compose/11.8_wordpress.md", "mysqldump")
            with self.subTest(root=root), tempfile.TemporaryDirectory() as work:
                previous = Path(work, "backup.sql")
                previous.write_bytes(b"previous")
                for stub in ("return 1", "echo partial; return 1", "echo partial", ":"):
                    result = run("docker() { " + stub + "; }\n" + script, work)
                    self.assertNotEqual(0, result.returncode)
                    self.assertEqual(b"previous", previous.read_bytes())
                    self.assertEqual([previous], list(Path(work).rglob("*.sql")))
                for number in (1, 2):
                    stub = f"docker() {{ echo {number}; echo '-- Dump completed on 2026-01-01'; }}\n"
                    self.assertEqual(0, run(stub + script, work).returncode)
                self.assertEqual(b"previous", previous.read_bytes())
                dumps = [p.read_text().splitlines()[0] for p in Path(work).glob("backups/*/*.sql")]
                self.assertCountEqual(["1", "2"], dumps)

    def test_reset_checks_only_inspect_the_engine(self):
        for root in EDITIONS:
            page = (root / "appendix/debug.md").read_text()
            section = page.split("$ docker system prune", 1)[1].split("\n### ", 1)[0]
            with self.subTest(root=root):
                commands = re.findall(r"^\$ (.+)$", section, re.M)
                self.assertTrue(commands)
                for command in commands:
                    self.assertRegex(command, r"^docker (info|ps)\b")
                self.assertNotRegex(section, r"systemctl stop|rm -rf")
                self.assertIn("live restore", section.lower())

    def test_postgres_failed_move_does_not_report_success(self):
        for root in EDITIONS:
            compose = snippet(root / POSTGRES, "if pg_dump", "yaml")
            body = textwrap.dedent(compose.split("while true; do\n")[1].split("sleep 86400")[0])
            body = body.replace("$$", "$").replace("/backups/", "./")
            for fail in ("pg_dump", "mv", None):
                with self.subTest(root=root, fail=fail), tempfile.TemporaryDirectory() as work:
                    stubs = "pg_dump() { echo test; }\n"
                    if fail:
                        stubs += fail + "() { return 1; }\n"
                    result = run(stubs + body, work)
                    self.assertEqual(not fail, "Backup completed" in result.stdout)
                    self.assertEqual(bool(fail), "Backup failed" in result.stderr)
                    self.assertEqual(not fail, bool(list(Path(work).rglob("*.sql"))))

    def test_reader_preserves_compose_and_inline_dollars(self):
        for root in EDITIONS:
            compose = snippet(root / POSTGRES, "if pg_dump", "yaml")
            source = "`$$first $$second`\n\n```yaml\n" + compose + "```\n"
            prepared = process_file(source, ".", [], {})
            with self.subTest(root=root):
                self.assertEqual(source, prepared)
                if shutil.which("pandoc"):
                    html = subprocess.check_output(
                        ["pandoc", "-f", "markdown", "-t", "html5", "--mathml"],
                        input=prepared, text=True,
                    )
                    code = unescape(re.sub("<[^>]+>", "", html))
                    self.assertIn(compose.rstrip(), code)
                    self.assertIn("$$first $$second", code)

    def test_backup_script_preserves_previous_and_publishes_only_valid_archives(self):
        stubs = """
date() { echo 20261225_111111; }
archive() {
    if [ "$MODE" = partial ]; then echo truncated; return 1; fi
    if [ "$MODE" = corrupt ]; then echo truncated; return 0; fi
    # A separate gzip process avoids padding after the gzip stream on macOS.
    tar cf - sample.txt | gzip
}
docker() {
    if [ "$1" = volume ]; then return 0; fi
    case "$*" in
        *" /backup/"*) archive > "backups/${10##*/}" ;;
        *) archive ;;
    esac
}
"""
        for root in EDITIONS:
            script = snippet(root / "08_data/8.1_volume.md", "backup-volume.sh")
            with self.subTest(root=root), tempfile.TemporaryDirectory() as work:
                backups = Path(work, "backups")
                backups.mkdir()
                Path(work, "sample.txt").write_text("original")
                previous = {}
                for mode, count in (("ok", 1), ("partial", 1), ("corrupt", 1), ("ok", 2)):
                    result = run(stubs + f"set -- sample backups\nMODE={mode}\n" + script, work)
                    self.assertEqual(result.returncode == 0, mode == "ok", result.stderr)
                    files = [p for p in backups.rglob("*") if p.is_file()]
                    self.assertEqual(len(files), count)
                    for path, content in previous.items():
                        self.assertEqual(path.read_bytes(), content)
                    for archive in files:
                        self.assertTrue(archive.name.endswith(".tar.gz"))
                        with tarfile.open(archive, "r:gz") as tar:
                            self.assertEqual(tar.extractfile("sample.txt").read(), b"original")
                        previous[archive] = archive.read_bytes()

    def test_missing_volume_stops_before_run(self):
        for root in EDITIONS:
            script = (
                (root / "08_data/8.1_volume.md").read_text().split("### 8.1.8 ", 1)[1]
                .split("```bash\n")[1].split("```")[0]
            )
            stubs = """
docker() {
    case "$1" in
        volume) return 1 ;;
        inspect) echo shared-data ;;
        run) echo unintended ;;
    esac
}
"""
            with self.subTest(root=root), tempfile.TemporaryDirectory() as work:
                result = run(stubs + re.sub(r"^\$ ", "", script, flags=re.M), work)
                self.assertNotIn("unintended", result.stdout)
                self.assertNotEqual(0, result.returncode)

"""Check publication parity and the installer's integrity gate offline."""

import hashlib
import io
import json
import os
import shutil
import subprocess
import tarfile
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools/install-mdpress-ci.sh"
LOCK = ROOT / "tools/mdpress.lock.json"


class MdPressLockTests(unittest.TestCase):
    def test_publishing_uses_only_lock_and_canary_is_ci_only(self):
        lock = json.loads(LOCK.read_text(encoding="utf-8"))
        self.assertRegex(lock["version"], r"^\d+\.\d+\.\d+$")
        self.assertRegex(lock["commit"], r"^[a-f0-9]{40}$")
        self.assertEqual({"linux_amd64", "darwin_arm64"}, set(lock["sha256"]))
        for sha in lock["sha256"].values():
            self.assertRegex(sha, r"^[a-f0-9]{64}$")
        flows = ROOT / ".github/workflows"
        for name in ("auto-release.yml", "preview-pdf.yml", "pages.yml", "ci.yaml"):
            file = flows / name
            if not file.exists():
                self.assertEqual(name, "pages.yml")
                continue
            text = file.read_text(encoding="utf-8")
            self.assertNotIn("/releases/latest", text, name)
            if name == "ci.yaml":
                self.assertIn("bash tools/install-mdpress-ci.sh \"$MDPRESS_CHANNEL\"", text)
                self.assertIn("inputs.latest_mdpress_canary", text)
                self.assertIn("default: false", text)
            else:
                self.assertIn("bash tools/install-mdpress-ci.sh locked", text)
                self.assertNotIn("latest_mdpress_canary", text)

    @unittest.skipUnless(shutil.which("jq") and shutil.which("bash"), "needs jq and bash")
    def test_installer_authenticates_before_admitting_bin(self):
        for scenario in ("match", "bad_digest", "bad_commit"):
            with self.subTest(scenario=scenario), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                tools = root / "tools"
                tools.mkdir()
                bin_dir = root / "stub-bin"
                bin_dir.mkdir()
                shutil.copyfile(SCRIPT, tools / SCRIPT.name)
                fake_commit = "a" * 40
                content = (
                    '#!/bin/sh\nprintf x > "$RUNNER_TEMP/engine-executed"\n'
                    + f"printf '%s\\n' '{json.dumps({'version': '1.2.3', 'commit': fake_commit})}'\n"
                ).encode("utf-8")
                archive = root / "fixture.tar.gz"
                with tarfile.open(archive, "w:gz") as package:
                    entry = tarfile.TarInfo("mdpress")
                    entry.mode = 0o755
                    entry.size = len(content)
                    package.addfile(entry, io.BytesIO(content))

                digest = hashlib.sha256(archive.read_bytes()).hexdigest()
                expected = "b" * 64 if scenario == "bad_digest" else digest
                lock = {
                    "version": "1.2.3",
                    "commit": "c" * 40 if scenario == "bad_commit" else fake_commit,
                    "sha256": {"linux_amd64": expected, "darwin_arm64": expected},
                }
                (tools / LOCK.name).write_text(json.dumps(lock), encoding="utf-8")
                for name, source in {
                    "curl": '#!/bin/sh\nwhile [ "$1" != "-o" ]; do shift; done\ncp "$FIXTURE" "$2"\n',
                    "uname": '#!/bin/sh\ncase "$1" in -s) echo Linux;; -m) echo x86_64;; *) exit 2;; esac\n',
                }.items():
                    executable = bin_dir / name
                    executable.write_text(source, encoding="utf-8")
                    executable.chmod(0o755)

                gh_path = root / "gh-path"
                proc = subprocess.run(
                    ["bash", str(tools / SCRIPT.name), "locked"],
                    env={
                        **os.environ,
                        "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}",
                        "FIXTURE": str(archive),
                        "RUNNER_TEMP": tmp,
                        "GITHUB_PATH": str(gh_path),
                    },
                    capture_output=True,
                    text=True,
                    timeout=10,
                )
                self.assertEqual(scenario == "match", proc.returncode == 0, proc.stdout + proc.stderr)
                self.assertEqual(scenario != "bad_digest", (root / "engine-executed").exists())
                self.assertEqual(scenario == "match", gh_path.exists())
                self.assertEqual(scenario == "match", (root / "mdpress-bin/mdpress").is_file())

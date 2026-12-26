"""Offline checks for the shell examples, including resources shared across steps."""
from pathlib import Path
import re
import shlex
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
EDITIONS = ROOT, ROOT / "en"


class Walkthroughs(unittest.TestCase):
    def test_export_preserves_the_working_tree_on_success_and_failure(self):
        script = (ROOT / "04_image/demo/multistage-builds/build.sh").read_text()
        # Stub only the daemon, leaving copies, renames and cleanup to the script.
        stub = """
docker() {
  case "$1" in
    build) if [ "$2" = --no-cache ]; then return "$SECOND_BUILD"; fi ;;
    create) echo container-id ;;
    cp) printf binary > "$3" ;;
    rm) echo "$*" >> removed ;;
    *) return 1 ;;
  esac
}
"""
        for status in (0, 1):
            with self.subTest(status=status), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                app = root / "app"
                app.write_bytes(b"local")
                result = subprocess.run(
                    ["/bin/sh", "-c", stub + script], cwd=root, timeout=5,
                    env={"PATH": "/bin:/usr/bin", "TMPDIR": temp, "SECOND_BUILD": str(status)},
                    text=True, capture_output=True,
                )
                self.assertEqual(status, result.returncode, result.stderr)
                self.assertTrue(app.is_file())
                self.assertEqual(b"local", app.read_bytes())
                self.assertIn("container-id", (root / "removed").read_text())
                self.assertFalse([entry for entry in root.iterdir() if entry.is_dir()])

    def test_network_exercises_own_their_resources(self):
        for edition in EDITIONS:
            for chapter in sorted((edition / "09_network").glob("9.[13456]_*.md")):
                with self.subTest(chapter=chapter):
                    networks, containers = set(), set()
                    for line in chapter.read_text().splitlines():
                        if not line.startswith("$ docker "):
                            continue
                        args = shlex.split(line)[2:]
                        if args[:2] == ["network", "create"]:
                            self.assertNotIn(args[2], networks)
                            networks.add(args[2])
                        elif args[:2] == ["network", "rm"]:
                            for name in args[2:]:
                                self.assertIn(name, networks)
                                networks.remove(name)
                        elif args[:2] in (["network", "connect"], ["network", "disconnect"]):
                            self.assertIn(args[2], networks)
                            self.assertIn(args[3], containers)
                        elif args[0] == "run":
                            if "--network" in args:
                                self.assertIn(args[args.index("--network") + 1], networks)
                            if "--name" in args and "-d" in args:
                                name = args[args.index("--name") + 1]
                                self.assertIn("--rm", args)
                                self.assertNotIn(name, containers)
                                containers.add(name)
                        elif args[0] == "stop":
                            for name in args[1:]:
                                self.assertIn(name, containers)
                                containers.remove(name)
                        elif args[0] in ("exec", "port"):
                            self.assertIn(args[1], containers)
                    self.assertFalse(networks or containers)

    def test_etcd_uses_the_cluster_for_online_operations(self):
        for edition in EDITIONS:
            with self.subTest(edition=edition):
                page = (edition / "15_etcd/15.4_etcdctl.md").read_text()
                self.assertNotRegex(page, r"(?m)^\$ etcdctl (?:put|get|watch|del|snapshot)")
                self.assertRegex(page, r"node1 etcdctl [^\n]*snapshot save")
                self.assertLess(page.index("endpoint status"), page.index("snapshot save /etcd-data/"))
                self.assertLess(page.index("docker compose cp node1:"), page.index("etcdutl snapshot status"))

    def test_concurrent_publications_have_distinct_tags_and_log_the_digest(self):
        for edition in EDITIONS:
            with self.subTest(edition=edition):
                chapter = (edition / "21_case_devops/21.2_github_actions.md").read_text()
                job = chapter.split("name: Build and Push", 1)[1].split("```")[0]
                self.assertIn("${{ github.sha }}", job)
                self.assertNotRegex(job, r":main\b")
                self.assertIn("outputs.digest", job)
                self.assertIn("GITHUB_STEP_SUMMARY", job)

    def test_single_platform_can_also_use_an_index(self):
        for edition in EDITIONS:
            page = (edition / "04_image/4.2_list.md").read_text()
            self.assertNotRegex(page, "单平台镜像没有清单索引|single-platform image has no index")

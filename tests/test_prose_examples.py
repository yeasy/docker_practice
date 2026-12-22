import re
import subprocess
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FENCE_RE = re.compile(r"^([ \t]*)```([\w-]*)[^\n]*\n(.*?)^[ \t]*```", re.S | re.M)
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\((?!https?:|mailto:|#)([^)\s#]+)")
NON_RUN = r"(?:FROM|ARG|ENV|LABEL|COPY|ADD|WORKDIR|USER|EXPOSE|VOLUME|CMD|ENTRYPOINT|STOPSIGNAL)"


def tracked_markdown():
    output = subprocess.check_output(
        ["git", "ls-files", "--", "*.md"], cwd=ROOT, text=True
    )
    return [ROOT / name for name in output.splitlines() if (ROOT / name).is_file()]


def fences(path):
    text = path.read_text(encoding="utf-8")
    for match in FENCE_RE.finditer(text):
        yield text[: match.start()].count("\n") + 1, match[2], match[3]


class ProseExampleTest(unittest.TestCase):
    def test_links_stay_inside_each_edition(self):
        """mdPress builds en/ as its own book and rejects files outside it."""
        problems = []
        for path in tracked_markdown():
            relative = path.relative_to(ROOT)
            if relative.name == "LANGS.md":
                continue
            edition = ROOT / "en" if relative.parts[0] == "en" else ROOT
            text = path.read_text(encoding="utf-8")
            text = FENCE_RE.sub(lambda m: "\n" * m[0].count("\n"), text)
            for match in LINK_RE.finditer(text):
                target = (path.parent / match[1]).resolve()
                line = text[: match.start()].count("\n") + 1
                if not target.is_relative_to(edition):
                    problems.append(f"{relative}:{line}: {match[1]} leaves the edition")
                elif target.suffix != ".md":
                    problems.append(f"{relative}:{line}: {match[1]} is not a chapter")
        self.assertEqual([], problems)

    def test_dockerfile_comments_have_their_own_line(self):
        """A trailing # is an argument, not a comment, outside RUN."""
        problems = []
        for path in tracked_markdown():
            for start, language, body in fences(path):
                if language not in {"docker", "dockerfile"}:
                    continue
                for offset, line in enumerate(body.splitlines(), start=1):
                    if re.match(rf"^{NON_RUN}\b[^\"']*\s#", line):
                        problems.append(f"{path.relative_to(ROOT)}:{start + offset}: {line}")
        self.assertEqual([], problems)

    def test_multistage_chapter_matches_the_demo_files(self):
        demo = ROOT / "04_image/demo/multistage-builds"
        names = ["Dockerfile", "Dockerfile.build", "Dockerfile.copy", "Dockerfile.one", "app.go", "build.sh"]
        for prefix in ("", "en/"):
            chapter = ROOT / f"{prefix}07_dockerfile/7.17_multistage_builds.md"
            blocks = [body.strip() for _, _, body in fences(chapter)]
            for name in names:
                with self.subTest(edition=prefix or "zh", file=name):
                    self.assertIn((demo / name).read_text(encoding="utf-8").strip(), blocks)


if __name__ == "__main__":
    unittest.main()

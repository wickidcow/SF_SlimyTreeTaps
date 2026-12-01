"""Static regression checks for the separately approved release-marker route."""
from pathlib import Path
import unittest

class MarkerPolicy(unittest.TestCase):
    def test_exact_version_and_source_required(self):
        w = (Path(__file__).resolve().parents[1] / ".github/workflows/maven.yml").read_text()
        step = w.split("      - name: Publish explicitly authorized new version after successful build\n", 1)[1]
        for value in ("github.event_name == 'push'", "github.ref == 'refs/heads/master'", "contains(github.event.head_commit.message, '[release-slimytreetaps-1.0.6]')", "git log -1 --format=%B | grep -Fq '[release-slimytreetaps-1.0.6]'", "git rev-parse HEAD", "git/ref/heads/master", "HTTP 404", "--verify-tag", "cmp \"$JAR\""):
            self.assertIn(value, step)
        self.assertNotIn("--clobber", step)
        self.assertNotIn("release upload", step)
        self.assertIn("bash scripts/publish_immutable_release.sh", w)

if __name__ == "__main__":
    unittest.main()

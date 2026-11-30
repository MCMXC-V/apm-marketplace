"""Secret scan, YAML/JSON parsing and marketplace metadata checks."""
import json
import tempfile
import unittest
from pathlib import Path

from helpers import RepoCopy

import packlib as pl
import scan_secrets
import validate_yaml_json


class SecretScanTest(unittest.TestCase):
    # Fake credentials are assembled at runtime so the repository itself never
    # contains a string the scanner (or GitHub push protection) would flag.
    FAKES = {
        "GitHub token": "gh" + "p_" + "a1B2c3D4e5" * 4,
        "AWS access key ID": "AKIA" + "ABCDEFGHIJ234567",
        "private key block": "-----BEGIN " + "RSA PRIVATE KEY-----",
        "Anthropic API key": "sk-" + "ant-" + "x9Y8z7W6v5U4t3S2r1Q0",
        "Slack token": "xox" + "b-" + "1234567890-abcdefghij",
    }

    def test_detects_known_formats(self) -> None:
        for label, value in self.FAKES.items():
            with self.subTest(label=label):
                findings = scan_secrets.scan_text("config = %s\n" % value)
                self.assertTrue(any(label == f[1] for f in findings), findings)

    def test_detects_high_entropy_assignment(self) -> None:
        findings = scan_secrets.scan_text("api" + '_key = "Zx81Kq0Lm2Np9' + 'Rt4Vw7Ys3Bc6Df"\n')
        self.assertIn("high-entropy credential assignment", [f[1] for f in findings])

    def test_ignores_ordinary_text(self) -> None:
        text = "token: see docs/security.md\npassword_policy = never_store_passwords\nThe secret is good tests.\n"
        self.assertEqual(scan_secrets.scan_text(text), [])

    def test_allow_marker(self) -> None:
        line = "x = %s  # secret-scan:allow documented test vector\n" % self.FAKES["AWS access key ID"]
        self.assertEqual(scan_secrets.scan_text(line), [])

    def test_repository_is_clean(self) -> None:
        self.assertEqual(scan_secrets.scan(scan_secrets.repo_files()), 0)


class YamlJsonTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="yaml-json-"))

    def write(self, name: str, text: str) -> Path:
        p = self.tmp / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        return p

    def test_valid_files(self) -> None:
        paths = [self.write("a.yml", "a: 1\nb: [1, 2]\n"), self.write("b.json", '{"a": 1}')]
        self.assertEqual(validate_yaml_json.validate(paths), 0)

    def test_duplicate_yaml_key(self) -> None:
        self.assertEqual(validate_yaml_json.validate([self.write("dup.yml", "a: 1\na: 2\n")]), 1)

    def test_invalid_yaml_and_json(self) -> None:
        self.assertEqual(validate_yaml_json.validate([self.write("bad.yml", "a: [1, 2\n")]), 1)
        self.assertEqual(validate_yaml_json.validate([self.write("bad.json", "{a: 1}")]), 1)

    def test_skill_frontmatter(self) -> None:
        self.assertEqual(validate_yaml_json.validate([self.write("s/SKILL.md", "# no frontmatter\n")]), 1)

    def test_repository_is_valid(self) -> None:
        self.assertEqual(validate_yaml_json.validate(validate_yaml_json.repo_files()), 0)


class MarketplaceTest(unittest.TestCase):
    def setUp(self) -> None:
        self.repo = RepoCopy(init_git=False)

    def tearDown(self) -> None:
        self.repo.cleanup()

    def test_repository_marketplace_valid(self) -> None:
        proc = self.repo.python("validate_marketplace.py")
        self.assertEqual(proc.returncode, 0, proc.stdout)
        self.assertEqual(self.repo.python("sync_marketplace.py", "--check").returncode, 0)

    def test_unlisted_package_detected(self) -> None:
        pack = self.repo.root / "packages" / "zoe-delivery-pack"
        pack.mkdir()
        (pack / "apm.yml").write_text("name: zoe-delivery-pack\nversion: 0.1.0\n", encoding="utf-8")
        proc = self.repo.python("validate_marketplace.py")
        self.assertEqual(proc.returncode, 1)
        self.assertIn("not listed", proc.stdout)
        drift = self.repo.python("sync_marketplace.py", "--check")
        self.assertEqual(drift.returncode, 1)
        self.assertIn("apm marketplace package add ./packages/zoe-delivery-pack", drift.stdout)

    def test_version_drift_detected(self) -> None:
        manifest = self.repo.root / "packages" / "example-delivery-pack" / "apm.yml"
        manifest.write_text(manifest.read_text(encoding="utf-8").replace("version: 0.1.0", "version: 0.2.0"), encoding="utf-8")
        proc = self.repo.python("validate_marketplace.py")
        self.assertEqual(proc.returncode, 1)
        self.assertIn("differs from package version", proc.stdout)
        self.assertIn("package set example-delivery-pack --version 0.2.0", self.repo.python("sync_marketplace.py", "--check").stdout)

    def test_template_listed_rejected(self) -> None:
        apm = self.repo.root / "apm.yml"
        apm.write_text(apm.read_text(encoding="utf-8") + "  - name: template\n    source: ./packages/_template\n    version: 0.1.0\n", encoding="utf-8")
        proc = self.repo.python("validate_marketplace.py")
        self.assertEqual(proc.returncode, 1)
        self.assertIn("_template must not be listed", proc.stdout)

    def test_stale_marketplace_json_detected(self) -> None:
        mj = self.repo.root / pl.MARKETPLACE_JSON_REL
        data = json.loads(mj.read_text(encoding="utf-8"))
        data["plugins"] = []
        mj.write_text(json.dumps(data), encoding="utf-8")
        proc = self.repo.python("validate_marketplace.py")
        self.assertEqual(proc.returncode, 1)
        self.assertIn("run `make pack`", proc.stdout)


if __name__ == "__main__":
    unittest.main()

import os
import shutil
import tempfile
import unittest
from pathlib import Path

from helpers import REPO_ROOT

import validate_pack


class ValidatePackTest(unittest.TestCase):
    """Mutates a copy of example-delivery-pack and checks each rule fires."""

    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="validate-pack-"))
        self.pack = self.tmp / "example-delivery-pack"
        shutil.copytree(str(REPO_ROOT / "packages" / "example-delivery-pack"), str(self.pack))

    def tearDown(self) -> None:
        shutil.rmtree(str(self.tmp), ignore_errors=True)

    def errors(self, submission: bool = False):
        return validate_pack.validate(self.pack, submission=submission, use_apm=False).errors

    def edit(self, rel: str, old: str, new: str) -> None:
        path = self.pack / rel
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def assertErrorContains(self, fragment: str, submission: bool = False) -> None:
        errs = self.errors(submission)
        self.assertTrue(any(fragment in e for e in errs), "expected error containing %r, got %r" % (fragment, errs))

    def test_example_is_valid(self) -> None:
        self.assertEqual(self.errors(), [])

    def test_template_is_valid_in_template_mode(self) -> None:
        rep = validate_pack.validate(REPO_ROOT / "packages" / "_template", use_apm=False)
        self.assertEqual(rep.errors, [])

    def test_missing_required_files(self) -> None:
        for rel in ("CHANGELOG.md", "PERMISSIONS.md", "README.md", "tests/smoke-install.sh"):
            with self.subTest(rel=rel):
                data = (self.pack / rel).read_bytes()
                (self.pack / rel).unlink()
                self.assertErrorContains("missing required file %s" % rel)
                (self.pack / rel).write_bytes(data)

    def test_missing_skill(self) -> None:
        shutil.rmtree(str(self.pack / ".apm" / "skills" / "deliver-item"))
        self.assertErrorContains("missing required file .apm/skills/deliver-item/SKILL.md")

    def test_bad_version(self) -> None:
        self.edit("apm.yml", "version: 0.1.0", "version: v1")
        self.assertErrorContains("semantic version")

    def test_name_must_match_directory(self) -> None:
        self.edit("apm.yml", "name: example-delivery-pack", "name: other-delivery-pack")
        self.assertErrorContains("must equal the directory name")

    def test_unknown_top_level_key(self) -> None:
        with open(str(self.pack / "apm.yml"), "a", encoding="utf-8") as fh:
            fh.write("permissions: all\n")
        self.assertErrorContains("unknown top-level key 'permissions'")

    def test_duplicate_key(self) -> None:
        with open(str(self.pack / "apm.yml"), "a", encoding="utf-8") as fh:
            fh.write("version: 0.2.0\n")
        self.assertErrorContains("duplicate key")

    def test_targets_must_include_claude(self) -> None:
        self.edit("apm.yml", "  - claude", "  - copilot")
        self.assertErrorContains("targets must include claude")

    def test_includes_must_publish_skill(self) -> None:
        self.edit("apm.yml", "  - .apm/skills/deliver-item/", "  - README.md")
        self.assertErrorContains("includes must publish .apm/skills/deliver-item/")

    def test_owner_required(self) -> None:
        self.edit("apm.yml", "    github: calum-tomeny-epam", "    github: '@not valid'")
        self.assertErrorContains("owner.github")

    def test_unpinned_dependency(self) -> None:
        with open(str(self.pack / "apm.yml"), "a", encoding="utf-8") as fh:
            fh.write("dependencies:\n  apm:\n    - someone/some-skills\n")
        self.assertErrorContains("must be pinned")

    def test_skill_name(self) -> None:
        self.edit(".apm/skills/deliver-item/SKILL.md", "name: deliver-item", "name: deliver")
        self.assertErrorContains("frontmatter name must be 'deliver-item'")

    def test_changelog_needs_current_version(self) -> None:
        self.edit("CHANGELOG.md", "## [0.1.0]", "## [0.0.9]")
        self.assertErrorContains("CHANGELOG.md has no '## [0.1.0]'")

    def test_permissions_sections(self) -> None:
        self.edit("PERMISSIONS.md", "## Network", "## Internet")
        self.assertErrorContains("'## Network'")

    def test_tests_need_a_fixture(self) -> None:
        shutil.rmtree(str(self.pack / "tests" / "fixtures"))
        (self.pack / "tests" / "check-report-fixture.sh").unlink()
        self.assertErrorContains("tests/ must contain at least one test or fixture")

    def test_hidden_unicode(self) -> None:
        self.edit(".apm/skills/deliver-item/SKILL.md", "Step 1", "Step‮ 1")
        self.assertErrorContains("hidden Unicode")

    def test_credentials_and_binaries(self) -> None:
        (self.pack / ".env").write_text("X=1\n", encoding="utf-8")
        (self.pack / "tool.exe").write_bytes(b"MZ")
        errs = self.errors()
        self.assertTrue(any("credentials file" in e for e in errs), errs)
        self.assertTrue(any("compiled binary" in e for e in errs), errs)

    def test_forbidden_directories(self) -> None:
        (self.pack / "node_modules").mkdir()
        (self.pack / "node_modules" / "x.js").write_text("1", encoding="utf-8")
        self.assertErrorContains("forbidden directory")

    def test_placeholders_outside_template(self) -> None:
        self.edit("README.md", "# example-delivery-pack", "# __PACK_NAME__")
        self.assertErrorContains("template placeholder __PACK_NAME__")

    def test_todo_markers_warn_then_block_submission(self) -> None:
        self.edit("README.md", "## Known limitations", "## Known limitations\n\nTODO(participant): write")
        self.assertEqual(self.errors(), [])
        self.assertErrorContains("TODO(participant)", submission=True)

    @unittest.skipIf(os.name == "nt", "symlinks need privileges on Windows")
    def test_symlinks_rejected(self) -> None:
        os.symlink("/etc/passwd", str(self.pack / "link"))
        self.assertErrorContains("symlink")


if __name__ == "__main__":
    unittest.main()

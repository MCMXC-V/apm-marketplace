import unittest

from helpers import BASH, RepoCopy, run  # noqa: F401

import packlib as pl


@unittest.skipIf(BASH is None, "bash is required")
class CreatePackTest(unittest.TestCase):
    def setUp(self) -> None:
        self.repo = RepoCopy(init_git=False)
        self.packages = self.repo.root / "packages"

    def tearDown(self) -> None:
        self.repo.cleanup()

    def test_creates_customised_package(self) -> None:
        proc = self.repo.bash("create-pack.sh", "alice", "--github", "alice-gh", "--display-name", "Alice A.")
        self.assertEqual(proc.returncode, 0, proc.stdout)
        pack = self.packages / "alice-delivery-pack"
        self.assertTrue((pack / "apm.yml").is_file())
        manifest = pl.load_yaml_file(pack / "apm.yml")
        self.assertEqual(manifest["name"], "alice-delivery-pack")
        self.assertEqual(manifest["author"], "Alice A.")
        self.assertEqual(manifest["x-delivery-pack"]["owner"]["github"], "alice-gh")
        for path in pack.rglob("*"):
            if path.is_file():
                text = path.read_text(encoding="utf-8")
                for ph in ("__PACK_NAME__", "__PARTICIPANT__", "__OWNER_GITHUB__", "__CREATED_DATE__"):
                    self.assertNotIn(ph, text, "%s still contains %s" % (path, ph))
        self.assertIn("Next steps", proc.stdout)
        self.assertIn("make validate-pack PACK=alice-delivery-pack", proc.stdout)
        # Template itself is untouched.
        self.assertIn("__PACK_NAME__", (self.packages / "_template" / "apm.yml").read_text(encoding="utf-8"))

    def test_scaffold_passes_validation_but_not_submission(self) -> None:
        self.assertEqual(self.repo.bash("create-pack.sh", "bob").returncode, 0)
        self.assertEqual(self.repo.python("validate_pack.py", "bob-delivery-pack", "--no-apm").returncode, 0)
        proc = self.repo.python("validate_pack.py", "bob-delivery-pack", "--no-apm", "--submission")
        self.assertEqual(proc.returncode, 1, proc.stdout)
        self.assertIn("TODO(participant)", proc.stdout)

    def test_rejects_unsafe_names(self) -> None:
        for name in ("", "Alice", "../evil", "a/b", "x", "a--b", "-x", "x-", "x_y", "has space",
                     "1abc", "a" * 31, "template", "example", "foo-delivery-pack", "_template", "$(id)", "a;b"):
            with self.subTest(name=name):
                proc = self.repo.bash("create-pack.sh", name) if name else self.repo.bash("create-pack.sh")
                self.assertNotEqual(proc.returncode, 0, "accepted %r:\n%s" % (name, proc.stdout))
        self.assertEqual(sorted(p.name for p in self.packages.iterdir()), ["_template", "example-delivery-pack"])

    def test_rejects_bad_github_and_display_name(self) -> None:
        self.assertNotEqual(self.repo.bash("create-pack.sh", "carol", "--github", "@carol").returncode, 0)
        self.assertNotEqual(self.repo.bash("create-pack.sh", "carol", "--display-name", "a&b|c").returncode, 0)
        self.assertNotEqual(self.repo.bash("create-pack.sh", "carol", "--unknown").returncode, 0)
        self.assertFalse((self.packages / "carol-delivery-pack").exists())

    def test_never_overwrites_existing_package(self) -> None:
        existing = self.packages / "dave-delivery-pack"
        existing.mkdir()
        sentinel = existing / "KEEP.md"
        sentinel.write_text("participant work", encoding="utf-8")
        proc = self.repo.bash("create-pack.sh", "dave")
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("refusing to overwrite", proc.stdout)
        self.assertEqual(sentinel.read_text(encoding="utf-8"), "participant work")
        self.assertEqual([p.name for p in existing.iterdir()], ["KEEP.md"])

    def test_rejects_duplicate_package_name_in_other_directory(self) -> None:
        other = self.packages / "renamed-dir"
        other.mkdir()
        (other / "apm.yml").write_text("name: erin-delivery-pack\nversion: 0.1.0\n", encoding="utf-8")
        proc = self.repo.bash("create-pack.sh", "erin")
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("already declares", proc.stdout)
        self.assertFalse((self.packages / "erin-delivery-pack").exists())

    def test_second_run_is_rejected(self) -> None:
        self.assertEqual(self.repo.bash("create-pack.sh", "frank").returncode, 0)
        before = (self.packages / "frank-delivery-pack" / "apm.yml").read_text(encoding="utf-8")
        self.assertNotEqual(self.repo.bash("create-pack.sh", "frank").returncode, 0)
        self.assertEqual((self.packages / "frank-delivery-pack" / "apm.yml").read_text(encoding="utf-8"), before)


if __name__ == "__main__":
    unittest.main()

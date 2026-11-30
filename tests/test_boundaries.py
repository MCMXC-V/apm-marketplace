import json
import unittest

from helpers import RepoCopy, git


class BoundariesTest(unittest.TestCase):
    def setUp(self) -> None:
        self.repo = RepoCopy()
        root = self.repo.root
        # Two participant packages on the base branch.
        for who in ("alice", "bob"):
            pack = root / "packages" / ("%s-delivery-pack" % who)
            pack.mkdir()
            (pack / "apm.yml").write_text(
                "name: %s-delivery-pack\nversion: 0.1.0\nx-delivery-pack:\n  owner:\n    github: %s\n" % (who, who),
                encoding="utf-8",
            )
            (pack / "README.md").write_text("# %s\n" % who, encoding="utf-8")
        self._append_entries(["alice", "bob"], version="0.1.0")
        self.repo.commit_all("base packages")
        git(root, "checkout", "-q", "-b", "feature")

    def tearDown(self) -> None:
        self.repo.cleanup()

    def _append_entries(self, who_list, version):
        apm = self.repo.root / "apm.yml"
        text = apm.read_text(encoding="utf-8")
        for who in who_list:
            text += "  - name: %s-delivery-pack\n    source: ./packages/%s-delivery-pack\n    version: %s\n" % (who, who, version)
        apm.write_text(text, encoding="utf-8")
        mj = self.repo.root / ".claude-plugin" / "marketplace.json"
        data = json.loads(mj.read_text(encoding="utf-8"))
        for who in who_list:
            data["plugins"].append({"name": "%s-delivery-pack" % who, "version": version, "source": "./packages/%s-delivery-pack" % who})
        mj.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")

    def check(self, author=None):
        self.repo.commit_all()
        args = ["--base", "main"] + (["--author", author] if author else [])
        return self.repo.python("check_boundaries.py", *args)

    def touch(self, rel, text="changed\n"):
        path = self.repo.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def test_own_package_only(self) -> None:
        self.touch("packages/alice-delivery-pack/README.md")
        proc = self.check(author="alice")
        self.assertEqual(proc.returncode, 0, proc.stdout)

    def test_new_package_with_generated_files(self) -> None:
        self.touch("packages/carol-delivery-pack/apm.yml", "name: carol-delivery-pack\nversion: 0.1.0\n")
        self._append_entries(["carol"], version="0.1.0")
        proc = self.check()
        self.assertEqual(proc.returncode, 0, proc.stdout)

    def test_two_packages_rejected(self) -> None:
        self.touch("packages/alice-delivery-pack/README.md")
        self.touch("packages/bob-delivery-pack/README.md")
        proc = self.check()
        self.assertEqual(proc.returncode, 1, proc.stdout)
        self.assertIn("only one participant package", proc.stdout)

    def test_shared_file_rejected(self) -> None:
        self.touch("packages/alice-delivery-pack/README.md")
        self.touch("scripts/validate_pack.py", "# tampered\n")
        proc = self.check()
        self.assertEqual(proc.returncode, 1, proc.stdout)
        self.assertIn("shared file scripts/validate_pack.py", proc.stdout)

    def test_template_change_in_package_pr_rejected(self) -> None:
        self.touch("packages/alice-delivery-pack/README.md")
        self.touch("packages/_template/README.md")
        proc = self.check()
        self.assertEqual(proc.returncode, 1, proc.stdout)
        self.assertIn("maintainer-owned", proc.stdout)

    def test_apm_yml_change_for_other_package_rejected(self) -> None:
        self.touch("packages/alice-delivery-pack/README.md")
        apm = self.repo.root / "apm.yml"
        text = apm.read_text(encoding="utf-8")
        apm.write_text(text.replace("./packages/bob-delivery-pack\n    version: 0.1.0", "./packages/bob-delivery-pack\n    version: 9.9.9"), encoding="utf-8")
        proc = self.check()
        self.assertEqual(proc.returncode, 1, proc.stdout)
        self.assertIn("other than alice-delivery-pack", proc.stdout)

    def test_apm_yml_change_outside_packages_rejected(self) -> None:
        self.touch("packages/alice-delivery-pack/README.md")
        apm = self.repo.root / "apm.yml"
        apm.write_text(apm.read_text(encoding="utf-8").replace("strategy: per_package", "strategy: lockstep"), encoding="utf-8")
        proc = self.check()
        self.assertEqual(proc.returncode, 1, proc.stdout)
        self.assertIn("outside marketplace.packages", proc.stdout)

    def test_author_mismatch_warns(self) -> None:
        self.touch("packages/alice-delivery-pack/README.md")
        proc = self.check(author="mallory")
        self.assertEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("not the package owner", proc.stdout)

    def test_maintainer_change_accepted(self) -> None:
        self.touch("docs/new.md")
        self.touch("packages/_template/README.md")
        proc = self.check()
        self.assertEqual(proc.returncode, 0, proc.stdout)
        self.assertIn("maintainer change", proc.stdout)

    def test_changed_packs_lists_directories(self) -> None:
        self.touch("packages/alice-delivery-pack/README.md")
        self.touch("docs/x.md")
        self.repo.commit_all()
        proc = self.repo.python("changed_packs.py", "--base", "main", "--json")
        self.assertEqual(proc.returncode, 0, proc.stdout)
        self.assertEqual(json.loads(proc.stdout), ["alice-delivery-pack"])


if __name__ == "__main__":
    unittest.main()

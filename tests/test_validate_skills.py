"""Deterministic validator tests, not model behavior tests."""

import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.validate_skills import anchors, frontmatter, invocation_policy, validate


class ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.skill = self.root / "skills/engflow-example"
        self.skill.mkdir(parents=True)
        (self.skill / "README.md").write_text("User guide: [contract](SKILL.md).\n")
        self.manifest = self.skill / "SKILL.md"
        self.manifest.write_text(
            "---\nname: engflow-example\ndescription: >\n  A valid\n  description.\n"
            "disable-model-invocation: true\n---\n# Example\n"
        )
        self.policy = self.skill / "agents/openai.yaml"
        self.policy.parent.mkdir()
        self.policy.write_text("policy:\n  allow_implicit_invocation: false\n")
        (self.root / "README.md").write_text(
            "[Example](skills/engflow-example/SKILL.md#example)\n"
        )

    def errors(self):
        return validate(self.root)[0]

    def test_valid_repository(self):
        self.assertEqual(self.errors(), [])

    def test_missing_user_guide(self):
        (self.skill / "README.md").unlink()
        self.assertTrue(any("missing user guide" in e for e in self.errors()))

    def test_user_guide_requires_contract_link(self):
        (self.skill / "README.md").write_text("A guide without an entrypoint link.\n")
        self.assertTrue(any("must link to SKILL.md" in e for e in self.errors()))

    def test_user_guide_accepts_relative_contract_link_with_anchor(self):
        (self.skill / "README.md").write_text("[contract](./SKILL.md#example)\n")
        self.assertEqual(self.errors(), [])

    def test_name_mismatch(self):
        self.manifest.write_text(self.manifest.read_text().replace("engflow-example", "other"))
        self.assertTrue(any("match directory" in e for e in self.errors()))

    def test_duplicate_frontmatter(self):
        with self.assertRaises(ValueError):
            frontmatter("---\nname: one\nname: two\n---\n")

    def test_missing_frontmatter_end(self):
        with self.assertRaises(ValueError):
            frontmatter("---\nname: one\n")

    def test_quoted_boolean_is_not_policy_boolean(self):
        self.policy.write_text('policy:\n  allow_implicit_invocation: "false"\n')
        self.assertTrue(any("allow_implicit_invocation" in e for e in self.errors()))

    def test_duplicate_policy_or_field_rejected(self):
        for text in ["policy:\npolicy:\n", "policy:\n  a: false\n  a: true\n"]:
            with self.assertRaises(ValueError):
                invocation_policy(text)

    def test_implicit_invocation_disabled_in_both_places(self):
        self.manifest.write_text(self.manifest.read_text().replace(": true", ": false"))
        self.assertTrue(any("disable-model-invocation" in e for e in self.errors()))

    def test_design_remains_explicit_only(self):
        design = self.root / "skills/engflow-design"
        design.mkdir()
        (design / "README.md").write_text("[contract](SKILL.md).\n")
        manifest = self.manifest.read_text().replace("engflow-example", "engflow-design")
        (design / "SKILL.md").write_text(manifest)
        (design / "agents").mkdir()
        policy = design / "agents/openai.yaml"
        policy.write_text("policy:\n  allow_implicit_invocation: false\n")
        self.assertEqual(self.errors(), [])
        policy.write_text("policy:\n  allow_implicit_invocation: true\n")
        self.assertTrue(any("allow_implicit_invocation" in e for e in self.errors()))

    def test_missing_policy(self):
        self.policy.unlink()
        self.assertTrue(self.errors())

    def test_empty_or_oversized_description(self):
        original = self.manifest.read_text()
        for value in ['""', '"' + 'a' * 1025 + '"']:
            self.manifest.write_text(original.replace(
                "description: >\n  A valid\n  description.", "description: " + value))
            self.assertTrue(any("description" in e for e in self.errors()))

    def test_broken_path_and_anchor(self):
        (self.root / "README.md").write_text(
            "[Missing](absent.md)\n[Wrong](skills/engflow-example/SKILL.md#absent)\n"
        )
        self.assertEqual(len(self.errors()), 2)

    def test_links_ignore_fences_and_external_urls(self):
        (self.root / "README.md").write_text(
            "```md\n[Example](not-a-file.md)\n```\n"
            "[Web](https://example.invalid/no-network)\n"
        )
        self.assertEqual(self.errors(), [])

    def test_reference_link_and_encoded_path(self):
        (self.root / "some file.md").write_text("# Heading\n")
        (self.root / "README.md").write_text("[ref]: some%20file.md#heading\n")
        self.assertEqual(self.errors(), [])

    def test_shared_method_link_requires_sibling_reference(self):
        reference = self.root / "skills/engflow-peer/references/core.md"
        reference.parent.mkdir(parents=True)
        reference.write_text("# Shared method\n")
        self.manifest.write_text(self.manifest.read_text() +
                                 "\n[Method](../engflow-peer/references/core.md)\n")
        self.assertEqual(self.errors(), [])
        reference.unlink()
        self.assertTrue(any("broken link ../engflow-peer/references/core.md" in e
                            for e in self.errors()))

    def test_duplicate_and_explicit_anchors(self):
        self.assertEqual(anchors('# One\n# One\n<a id="special"></a>\n'),
                         {"one", "one-1", "special"})

    def test_handoff_installs_alone_and_requires_explicit_invocation(self):
        source = Path(__file__).resolve().parents[1] / "skills/handoff"
        installed = self.root / "standalone"
        skill = installed / "skills/handoff"
        shutil.copytree(source, skill)
        errors, count, _ = validate(installed)
        self.assertEqual(errors, [])
        self.assertEqual(count, 1)
        meta = frontmatter((skill / "SKILL.md").read_text())
        self.assertIs(meta["disable-model-invocation"], True)
        self.assertIs(invocation_policy((skill / "agents/openai.yaml").read_text()), False)

    def test_stale_paths_but_historical_names_allowed(self):
        (self.root / "CHANGELOG.md").write_text("Previously called engflow-handoff.\n")
        self.assertEqual(self.errors(), [])
        (self.root / "README.md").write_text("Copy `skills/engflow-handoff/` today.\n")
        self.assertTrue(any("stale" in e for e in self.errors()))


    def test_retired_engflow_code_review_entrypoint_is_rejected(self):
        (self.root / "README.md").write_text("Use engflow-code-review for changes.\n")
        self.assertTrue(any("retired engflow-code-review" in e for e in self.errors()))
        (self.root / "README.md").write_text("No retired Skill reference.\n")
        (self.root / "CHANGELOG.md").write_text("engflow-code-review was retired.\n")
        self.assertEqual(self.errors(), [])

    def test_clarify_is_integrated_into_specify(self):
        clarify = self.root / "skills/engflow-clarify"
        clarify.mkdir()
        (clarify / "README.md").write_text("[contract](SKILL.md).\n")
        (clarify / "SKILL.md").write_text(
            "---\nname: engflow-clarify\ndescription: >\n  Retired capability.\n"
            "disable-model-invocation: true\n---\n# Clarify\n"
        )
        (clarify / "agents").mkdir()
        (clarify / "agents/openai.yaml").write_text(
            "policy:\n  allow_implicit_invocation: false\n"
        )
        self.assertTrue(any("retired invocation/folder name" in e for e in self.errors()))

    def test_converge_remains_explicit_only(self):
        converge = self.root / "skills/engflow-converge"
        converge.mkdir()
        (converge / "README.md").write_text("[contract](SKILL.md).\n")
        (converge / "SKILL.md").write_text(
            "---\nname: engflow-converge\ndescription: >\n  Read-only convergence.\n"
            "disable-model-invocation: true\n---\n# Converge\n"
        )
        (converge / "agents").mkdir()
        policy = converge / "agents/openai.yaml"
        policy.write_text("policy:\n  allow_implicit_invocation: false\n")
        self.assertEqual(self.errors(), [])
        policy.write_text("policy:\n  allow_implicit_invocation: true\n")
        self.assertTrue(any("allow_implicit_invocation" in e for e in self.errors()))


if __name__ == "__main__":
    unittest.main()

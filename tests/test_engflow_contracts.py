"""Structural integration checks for Engflow's composed methods and contracts.

Runtime agent behavior is covered by the host-level scenarios in
docs/engflow/README.md, not by these repository text checks.
"""

import re
import shutil
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

from scripts.validate_skills import validate


ROOT = Path(__file__).resolve().parents[1]


def read(relative_path):
    return (ROOT / relative_path).read_text(encoding="utf-8")


def markdown_link_targets(relative_path):
    """Return inline Markdown link targets from one repository file."""
    source = ROOT / relative_path
    pattern = re.compile(r"!?\[[^\]]*\]\((<[^>]+>|[^\s)]+)(?:\s+\"[^\"]*\")?\)")
    for match in pattern.finditer(source.read_text(encoding="utf-8")):
        yield match.group(1).strip("<>")


def resolve_local_target(source_path, target):
    parts = urlsplit(target)
    if parts.scheme or parts.netloc:
        return None, parts.fragment
    destination = (
        (ROOT / source_path).parent / unquote(parts.path)
        if parts.path else ROOT / source_path
    ).resolve()
    return destination, unquote(parts.fragment)


class EngflowIntegrationContracts(unittest.TestCase):
    def test_group_install_resolves_local_links(self):
        with tempfile.TemporaryDirectory() as directory:
            installed = Path(directory)
            for skill in (ROOT / "skills").glob("engflow-*"):
                shutil.copytree(skill, installed / "skills" / skill.name)
            errors, _, _ = validate(installed)
            self.assertTrue((installed / "skills/engflow-common/README.md").is_file())
            self.assertFalse((installed / "skills/engflow-common/SKILL.md").exists())
            self.assertEqual(errors, [])

    def test_specify_links_authoritative_interaction_and_methods(self):
        skill_path = Path("skills/engflow-specify/SKILL.md")
        skill_links = {
            resolve_local_target(skill_path, target)[0]
            for target in markdown_link_targets(skill_path)
        }
        expected = {
            ROOT / "skills/engflow-specify/references/interaction.md",
            ROOT / "skills/engflow-common/references/decision-core.md",
            ROOT / "skills/engflow-specify/references/specification-core.md",
        }
        self.assertTrue(expected.issubset(skill_links))

        decision_path = Path("skills/engflow-common/references/decision-core.md")
        specification_path = Path("skills/engflow-specify/references/specification-core.md")
        decision_links = {
            resolve_local_target(decision_path, target)[0]
            for target in markdown_link_targets(decision_path)
        }
        specification_links = {
            resolve_local_target(specification_path, target)[0]
            for target in markdown_link_targets(specification_path)
        }
        interaction = ROOT / "skills/engflow-specify/references/interaction.md"
        self.assertIn(interaction, decision_links)
        self.assertIn(interaction, specification_links)

    def test_implement_and_review_share_the_design_contract_anchor(self):
        design_path = (ROOT / "skills/engflow-design/references/design-core.md").resolve()
        sources = [
            "skills/engflow-implement/SKILL.md",
            "skills/engflow-implement/references/review-core.md",
        ]
        fragments = []
        for source in sources:
            matches = set()
            for target in markdown_link_targets(source):
                destination, fragment = resolve_local_target(Path(source), target)
                if destination == design_path and fragment:
                    matches.add(fragment)
            self.assertTrue(matches, f"{source} must link to the design contract reference")
            fragments.append(matches)
        self.assertEqual(fragments[0], fragments[1])

    def test_design_contracts_cover_stable_architectural_concepts(self):
        concepts = {
            "state ownership": r"\b(?:state\s+ownership|ownership\s+of\s+state|state\s+owner(?:ship)?)\b",
            "responsibility": r"\bresponsibilit(?:y|ies)\b",
            "invariants": r"\binvariants?\b",
        }
        sources = [
            "skills/engflow-design/references/design-core.md",
            "skills/engflow-implement/references/review-core.md",
        ]
        for source in sources:
            content = read(source)
            for concept, pattern in concepts.items():
                with self.subTest(source=source, concept=concept):
                    self.assertRegex(content, re.compile(pattern, re.IGNORECASE))

    def test_specify_validation_rules_have_single_authority(self):
        spec_core = Path("skills/engflow-specify/references/specification-core.md")
        interaction = (ROOT / "skills/engflow-specify/references/interaction.md").resolve()
        anchors_linked = {
            fragment
            for target in markdown_link_targets(spec_core)
            for dest, fragment in [resolve_local_target(spec_core, target)]
            if dest == interaction and fragment
        }
        self.assertIn("independent-validation-and-revision-re-check", anchors_linked)

    def test_read_only_delegation_is_shared_without_duplicate_context(self):
        assess_skill = Path("skills/engflow-refactor-assess/SKILL.md")
        delegation = (ROOT / "skills/engflow-research/references/delegation.md").resolve()
        linked = {
            resolve_local_target(assess_skill, target)[0]
            for target in markdown_link_targets(assess_skill)
        }
        self.assertIn(delegation, linked)
        self.assertFalse((ROOT / "skills/engflow-refactor-assess/references/context.md").exists())

    def test_stage_record_ownership_has_single_authority(self):
        feature_records = (ROOT / "skills/engflow-common/references/feature-records.md").resolve()
        for rel in [
            "skills/engflow-specify/SKILL.md",
            "skills/engflow-design/SKILL.md",
            "skills/engflow-plan/SKILL.md",
            "skills/engflow-implement/SKILL.md",
            "skills/engflow-implement/references/continuity.md",
        ]:
            source = Path(rel)
            linked = {
                resolve_local_target(source, target)[0]
                for target in markdown_link_targets(source)
            }
            with self.subTest(source=rel):
                self.assertIn(feature_records, linked)

        self.assertNotRegex(read("skills/engflow-design/references/design-core.md"), r"(?m)^## Authority\s*$")
        self.assertNotRegex(read("skills/engflow-implement/references/continuity.md"), r"(?m)^## Ownership\s*$")

    def test_implement_craft_and_review_integrity_contracts(self):
        impl_skill = Path("skills/engflow-implement/SKILL.md")
        linked = {
            resolve_local_target(impl_skill, target)[0]
            for target in markdown_link_targets(impl_skill)
        }
        self.assertIn((ROOT / "skills/engflow-implement/references/execution-core.md").resolve(), linked)
        self.assertIn((ROOT / "skills/engflow-implement/references/review-core.md").resolve(), linked)
        self.assertIn((ROOT / "skills/engflow-implement/references/scope.md").resolve(), linked)

        exec_core = read("skills/engflow-implement/references/execution-core.md")
        for concept, pattern in {
            "repo calibration": r"\brepository(?:'s)?\s+(?:conventions|live\s+contracts)\b",
            "root-cause debugging": r"\broot-cause\s+debugging\b",
            "circuit breaker": r"\bcircuit\s+breaker\b",
            "verification integrity": r"\bverification\s+integrity\b",
            "no assertion weakening": r"\bweaken\s+assertions\b",
        }.items():
            with self.subTest(file="execution-core.md", concept=concept):
                self.assertRegex(exec_core, re.compile(pattern, re.IGNORECASE))

        review_core = read("skills/engflow-implement/references/review-core.md")
        for concept, pattern in {
            "anti-gaming": r"\bverification\s+integrity\b",
            "neutral brief": r"\btarget\s+and\s+baseline\b",
            "perspective split": r"\bdefect\s+perspective\b",
        }.items():
            with self.subTest(file="review-core.md", concept=concept):
                self.assertRegex(review_core, re.compile(pattern, re.IGNORECASE))

    def test_code_quality_method_is_shared_across_responsibilities(self):
        method = ROOT / "skills/engflow-implement/references/code-quality.md"
        sources = [
            "skills/engflow-implement/SKILL.md",
            "skills/engflow-implement/references/execution-core.md",
            "skills/engflow-implement/references/review-core.md",
            "skills/engflow-refactor-assess/SKILL.md",
        ]
        for source in sources:
            links = {resolve_local_target(Path(source), target)[0]
                     for target in markdown_link_targets(source)}
            with self.subTest(source=source):
                self.assertIn(method, links)
        implement = read(sources[0])
        self.assertIn("throughout coding", implement)
        completion = implement.split("## Completion", 1)[1]
        self.assertIn("maintainable", completion)
        self.assertIn("Passing tests alone is insufficient", completion)
        review = read(sources[2])
        self.assertIn("demonstrated maintenance burden", review)
        self.assertIn("Do not require an existing runtime failure", review)
        self.assertRegex(review, r"including\s+maintainability\s+defects")
        self.assertIn("Strictly **read-only**", read(sources[3]))
        self.assertRegex(
            read(method.relative_to(ROOT)),
            r"not\s+mandatory\s+class",
        )

    def test_plan_and_design_engineering_depth_contracts(self):
        plan_skill = Path("skills/engflow-plan/SKILL.md")
        plan_core_path = (ROOT / "skills/engflow-plan/references/planning-core.md").resolve()
        linked = {
            resolve_local_target(plan_skill, target)[0]
            for target in markdown_link_targets(plan_skill)
        }
        self.assertIn(plan_core_path, linked)

        plan_core = read("skills/engflow-plan/references/planning-core.md")
        for concept, pattern in {
            "risk-first": r"\brisk-first\b",
            "contract-first": r"\bcontract-first\b",
            "rollback": r"\brollback\b",
        }.items():
            with self.subTest(file="planning-core.md", concept=concept):
                self.assertRegex(plan_core, re.compile(pattern, re.IGNORECASE))

        design_core = read("skills/engflow-design/references/design-core.md")
        for concept, pattern in {
            "blast radius": r"\bblast\s+radius\b",
            "compatibility": r"\bcompatibility\s+and\s+evolution\b",
            "retirement": r"\bretirement\b",
        }.items():
            with self.subTest(file="design-core.md", concept=concept):
                self.assertRegex(design_core, re.compile(pattern, re.IGNORECASE))

    def test_design_skeleton_method_and_optional_blueprint(self):
        skill = Path("skills/engflow-design/SKILL.md")
        core = (ROOT / "skills/engflow-design/references/design-core.md").resolve()
        guide = Path("docs/engflow/README.md")
        anchor = "reason-through-an-evolving-skeleton"
        for source in (skill, guide):
            links = {resolve_local_target(source, target)
                     for target in markdown_link_targets(source)}
            self.assertIn((core, anchor), links, str(source))

        method = read(core.relative_to(ROOT)).split(
            "## Reason through an evolving skeleton\n", 1
        )[1].split("\n## ", 1)[0]
        for concept in ("critical", "state ownership", "invariants",
                        "execution authority", "runtime", "evidence"):
            with self.subTest(concept=concept):
                self.assertIn(concept, method)
        self.assertIn("not a required artifact", read(guide))

        contract = read("skills/engflow-common/references/artifact-contract.md")
        self.assertIn("| Implementation Blueprint | Conditional |", contract)
        self.assertIn("material feasibility reasoning", contract)

    def test_shared_foundation_is_resource_only_and_complete(self):
        common = ROOT / "skills/engflow-common"
        self.assertTrue((common / "README.md").is_file())
        self.assertFalse((common / "SKILL.md").exists())
        for name in (
            "principles.md", "terminology.md", "feature-records.md",
            "artifact-contract.md", "decision-core.md",
        ):
            with self.subTest(reference=name):
                self.assertTrue((common / "references" / name).is_file())
                self.assertFalse(
                    (ROOT / "skills/engflow-specify/references" / name).exists()
                )

    def test_shared_principles_and_artifact_contract(self):
        base = ROOT / "skills/engflow-common/references"
        for skill in sorted((ROOT / "skills").glob("engflow-*/SKILL.md")):
            rel = skill.relative_to(ROOT)
            linked = {resolve_local_target(rel, target)[0]
                      for target in markdown_link_targets(rel)}
            self.assertIn(base / "principles.md", linked, str(rel))
            if skill.parent.name in {
                "engflow-specify", "engflow-design", "engflow-plan",
                "engflow-implement", "engflow-converge",
            }:
                self.assertIn(base / "artifact-contract.md", linked, str(rel))

    def test_artifact_templates_follow_contract_heading_order(self):
        contract = read("skills/engflow-common/references/artifact-contract.md")
        templates = {
            "Spec": "skills/engflow-specify/assets/spec.md",
            "Design": "skills/engflow-design/assets/design.md",
            "Plan": "skills/engflow-plan/assets/execution-plan.md",
        }
        for kind, path in templates.items():
            section = contract.split(f"## {kind}\n", 1)[1].split("\n## ", 1)[0]
            expected = re.findall(r"^\| ([^|]+?) \| (?:Required|Conditional) \|",
                                  section, re.MULTILINE)
            actual = re.findall(r"^## (.+)$", read(path), re.MULTILINE)
            linked = {
                resolve_local_target(Path(path), target)[0]
                for target in markdown_link_targets(path)
            }
            with self.subTest(kind=kind):
                self.assertTrue(expected)
                self.assertEqual(expected, actual)
                self.assertIn(
                    ROOT / "skills/engflow-common/references/artifact-contract.md",
                    linked,
                    f"{kind} template must link to the shared artifact contract",
                )
        for path in (templates["Plan"], "skills/engflow-plan/assets/tasks.md"):
            self.assertIn("T-001 | M-001", read(path))
        self.assertIn("REQ-001", read(templates["Spec"]))

    def test_engflow_entrypoints_stay_concise_and_wrapped(self):
        for skill_md in sorted((ROOT / "skills").glob("engflow-*/SKILL.md")):
            text = skill_md.read_text(encoding="utf-8")
            lines = text.splitlines()
            words = len(text.split())
            rel = skill_md.relative_to(ROOT)
            with self.subTest(skill=str(rel)):
                self.assertLessEqual(len(lines), 75, f"{rel} has {len(lines)} lines (max 75)")
                self.assertLessEqual(words, 550, f"{rel} has {words} words (max 550)")
                for idx, line in enumerate(lines, 1):
                    # Allow long Markdown links or frontmatter metadata lines.
                    if "](" in line or line.startswith("description:"):
                        continue
                    self.assertLessEqual(
                        len(line),
                        110,
                        f"{rel}:{idx} has an unwrapped prose line ({len(line)} chars)",
                    )


if __name__ == "__main__":
    unittest.main()

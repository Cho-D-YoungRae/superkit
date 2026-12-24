"""플러그인 레이아웃 불변식 — 같은 폴더를 Claude Code와 Codex가 함께 쓴다.

플러그인 디렉터리에서: python3 -m unittest discover -s tests -q
"""
import re
import shlex
import subprocess
import tempfile
import unittest
from pathlib import Path

PLUGIN = Path(__file__).resolve().parent.parent
SKILLS = sorted((PLUGIN / "skills").glob("*/SKILL.md"))
AGENTS = sorted((PLUGIN / "agents").glob("*.md"))
DISPATCH = PLUGIN / "skills" / "review" / "references" / "dispatch.md"
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
RUNTIME_NOTE = "**런타임 메모**"
# Claude Code만 치환하는 자리표시자 — Codex에서는 그대로 보인다
CLAUDE_PLACEHOLDER = re.compile(r"\$\{CLAUDE_[A-Z_]+\}|\$ARGUMENTS")
# Claude Code가 본문에서 치환하는 표기 — 런타임 메모 자체에 있으면 Claude에서 뜻이 망가진다
SUBSTITUTABLE = re.compile(r"\$[\w{]")
ADR_SKILL = PLUGIN / "skills" / "adr" / "SKILL.md"
ADR_TEMPLATE = PLUGIN / "skills" / "adr" / "adr-template.md"
DOMAIN_GUIDE = PLUGIN / "skills" / "domain" / "domain-guide.md"
DOMAIN_SKILL = PLUGIN / "skills" / "domain" / "SKILL.md"
DOMAIN_REVIEWER = PLUGIN / "agents" / "domain-reviewer.md"
DECIDERS = {"사용자", "에이전트(승인받음)", "에이전트(확인 전)"}
POINTER = re.compile(r"^\s*- (도메인 정의|결정 기록): docs/superdomain/.*$", re.M)
HEADING = re.compile(r"^#+ (.+?)(?: `(?:필수|지향)`)?$", re.M)
ITEM_REFERENCE = re.compile(r"「([^」\n]+)」")
# 리뷰어 출력 형식의 자리표시와 도메인 가이드의 판단 이름 — 항목을 가리키는 것이 아니다
NOT_HEADINGS = {"컨벤션 항목", "너무 작다"}


def text(path):
    return path.read_text(encoding="utf-8")


def frontmatter(path):
    match = re.match(r"^---\n(.*?)\n---\n", text(path), re.S)
    assert match, f"{path.name}: 앞머리가 없다"
    return dict(line.split(": ", 1) for line in match.group(1).splitlines() if ": " in line)


class RuntimeNote(unittest.TestCase):
    def test_files_with_claude_placeholders_carry_runtime_note(self):
        for path in [*SKILLS, *AGENTS]:
            with self.subTest(path=path.relative_to(PLUGIN)):
                if CLAUDE_PLACEHOLDER.search(text(path)):
                    self.assertIn(RUNTIME_NOTE, text(path), "Codex에서 자리표시자를 푸는 런타임 메모가 없다")

    def test_runtime_note_survives_claude_substitution(self):
        for path in [*SKILLS, *AGENTS]:
            for line in text(path).splitlines():
                if RUNTIME_NOTE in line:
                    with self.subTest(path=path.relative_to(PLUGIN)):
                        self.assertIsNone(SUBSTITUTABLE.search(line), "런타임 메모에 치환되는 표기가 있다")


class Reviewers(unittest.TestCase):
    def test_agents_keep_claude_enforcement(self):
        # 공용 폴더로 합쳐도 Claude Code에서는 도구 제한·모델이 그대로 강제된다(ADR: 0.10.0)
        self.assertEqual({p.stem for p in AGENTS}, {"domain-reviewer", "convention-reviewer"})
        for path in AGENTS:
            with self.subTest(agent=path.stem):
                fm = frontmatter(path)
                self.assertEqual(fm.get("name"), path.stem)
                self.assertIn(fm.get("model"), {"opus", "sonnet"})
                self.assertEqual(fm.get("disallowedTools"), "Agent")
                tools = {tool.strip() for tool in fm.get("tools", "").split(",")}
                self.assertEqual(tools, {"Read", "Grep", "Glob", "Bash"}, "리뷰어는 읽기 도구만 쓴다")

    def test_callers_have_a_path_without_the_agent_tool(self):
        for name in ("review", "domain"):
            with self.subTest(skill=name):
                body = text(PLUGIN / "skills" / name / "SKILL.md")
                self.assertIn("Agent 도구", body)
                self.assertIn("references/dispatch.md", body, "Agent 도구가 없는 런타임의 실행 계약 링크가 없다")
                self.assertIn("미검토", body, "리뷰어를 못 띄우거나 실패하면 미검토로 보고해야 한다")

    def test_dispatch_uses_the_agent_definitions_as_role_documents(self):
        body = text(DISPATCH)
        for agent in AGENTS:
            self.assertIn(f"../../../agents/{agent.name}", body)

    def test_reviewers_read_commit_ranges_from_the_end_commit(self):
        self.assertIn("git show", text(PLUGIN / "skills" / "review" / "SKILL.md"))
        for path in [*AGENTS, DISPATCH, PLUGIN / "skills" / "review" / "SKILL.md"]:
            with self.subTest(path=path.relative_to(PLUGIN)):
                body = text(path)
                if path in AGENTS:
                    self.assertIn("git show <B>:<경로>", body)
                # B 안의 파일을 찾고 검색하려면 작업 트리 검색 대신 ls-tree·grep이 필요하다(시험에서 확인)
                self.assertIn("ls-tree", body, "커밋 범위에서 B를 검색할 git 명령이 허용 목록에 없다")


class ProjectOutput(unittest.TestCase):
    def test_pointer_lines_are_runtime_neutral_and_identical(self):
        # 사용자 프로젝트의 지침 파일에 쓰는 줄 — 두 런타임이 같은 줄을 읽는다
        domain = POINTER.findall(text(PLUGIN / "skills" / "domain" / "SKILL.md"))
        self.assertEqual(domain, ["도메인 정의", "결정 기록"])
        lines = {
            path.parent.name: [m.group(0).strip() for m in POINTER.finditer(text(path))]
            for path in (PLUGIN / "skills" / "domain" / "SKILL.md", PLUGIN / "skills" / "adr" / "SKILL.md")
        }
        self.assertEqual(lines["adr"], [lines["domain"][1]], "결정 기록 줄이 domain과 adr에서 다르다")
        for line in lines["domain"]:
            self.assertNotIn("/superdomain:", line)


class DecisionRecords(unittest.TestCase):
    NEW = "# 취소는 배송 전까지만 받는다\n\n- 날짜: 2026-03-11\n\n## 1. 배송이 시작되면 취소하지 않는다\n- 이유: 가\n\n## 10. 환불은 payment가 실행한다\n- 이유: 나\n"
    OLD = "# 결제는 재시도하지 않는다\n\n- 상태: 채택\n\n## 배경\n글\n\n## 결정\n1. 하나\n"

    def command(self):
        line = next(m.group(0) for m in POINTER.finditer(text(ADR_SKILL)) if m.group(1) == "결정 기록")
        found = re.findall(r"`(grep [^`]+)`", line)
        self.assertEqual(len(found), 1, "결정 기록 줄에 결정 제목을 훑는 명령이 하나 있어야 한다")
        return found[0]

    def run_in_project(self, command, records):
        with tempfile.TemporaryDirectory() as root:
            folder = Path(root, "docs/superdomain/adr")
            folder.mkdir(parents=True)
            for name, body in records.items():
                (folder / name).write_text(body, encoding="utf-8")
            done = subprocess.run(shlex.split(command), cwd=root, capture_output=True, encoding="utf-8")
        self.assertEqual(done.stderr, "")
        rows = [line.split(":", 2) for line in done.stdout.splitlines()]
        return sorted(f"{Path(path).name}:{matched}" for path, _, matched in rows)

    def scan(self, records):
        return self.run_in_project(self.command(), records)

    def test_scan_command_lists_every_decision(self):
        self.assertEqual(self.scan({"a.md": self.NEW, "b.md": self.OLD}), [
            "a.md:# 취소는 배송 전까지만 받는다",
            "a.md:## 1. 배송이 시작되면 취소하지 않는다",
            "a.md:## 10. 환불은 payment가 실행한다",
            "b.md:# 결제는 재시도하지 않는다",
        ])

    def test_scan_command_names_the_file_when_there_is_one_record(self):
        self.assertEqual(self.scan({"b.md": self.OLD}), ["b.md:# 결제는 재시도하지 않는다"])

    def test_lookup_section_uses_the_same_command(self):
        lookup = text(ADR_SKILL).split("## 5. 찾아 읽기")[1].split("\n## ")[0]
        self.assertIn(f"`{self.command()}`", lookup)

    def test_leftover_command_finds_only_unconfirmed_decisions(self):
        # 부른 쪽도, 혼자 일하는 에이전트도 읽는 1절에 있어야 한다
        modes = text(ADR_SKILL).split("## 1. 모드")[1].split("\n## ")[0]
        found = re.findall(r"`(grep [^`]+)`", modes)
        self.assertEqual(len(found), 1, "남은 확인 전 결정을 찾는 명령이 1절에 하나 있어야 한다")
        self.assertEqual(self.run_in_project(found[0], {
            "a.md": "## 1. 가\n- 정한 사람: 에이전트(확인 전)\n",
            "b.md": "## 1. 나\n- 정한 사람: 에이전트(승인받음)\n\n## 2. 다\n- 정한 사람: 사용자\n",
        }), ["a.md:- 정한 사람: 에이전트(확인 전)"])

    def test_template_and_skill_share_the_decider_values(self):
        template = text(ADR_TEMPLATE)
        for value in DECIDERS:
            self.assertIn(f"`{value}`", template)
        used = set(re.findall(r"(?m)^- 정한 사람: ([^<\n]+)$", template))
        self.assertTrue(used, "템플릿의 예시에 정한 사람 줄이 없다")
        self.assertLessEqual(used, DECIDERS)
        self.assertIn("`에이전트(확인 전)`", text(ADR_SKILL))


class DomainBudget(unittest.TestCase):
    AMOUNT = re.compile(r"\d[\d,]*자")

    def test_budget_numbers_live_only_in_the_guide(self):
        # 숫자가 두 곳에 있으면 한쪽만 고쳐진다
        budget = text(DOMAIN_GUIDE).partition("### 분량\n")[2].partition("\n### ")[0]
        self.assertEqual(set(self.AMOUNT.findall(budget)), {"120자", "150자", "300자", "500자", "1,000자"})
        for path in (DOMAIN_SKILL, DOMAIN_REVIEWER, DISPATCH):
            with self.subTest(path=path.relative_to(PLUGIN)):
                self.assertEqual(self.AMOUNT.findall(text(path)), [], "예산 숫자는 가이드에만 둔다")

    def test_skill_and_reviewer_point_to_the_budget(self):
        for path in (DOMAIN_SKILL, DOMAIN_REVIEWER):
            for name in ("「분량」", "「넘을 때 줄이는 순서」"):
                with self.subTest(path=path.relative_to(PLUGIN), item=name):
                    self.assertIn(name, text(path))

    def test_severity_depends_on_the_previous_version(self):
        rows = dict(re.findall(r"^  \| (.+?) \| (.+?) \|$", text(DOMAIN_REVIEWER), re.M))
        self.assertEqual(rows.get("예산 안 → 넘음"), "Important")
        self.assertEqual(rows.get("넘음 → 더 늘어남"), "Important")
        self.assertEqual(rows.get("넘음 → 예산 안"), "지적하지 않는다")
        self.assertTrue(rows.get("넘음 → 그대로이거나 줄어듦", "").startswith("Minor"))

    def test_definition_review_receives_the_previous_version(self):
        # 심각도는 바꾸기 전과 견줘 정한다
        for path in (DOMAIN_SKILL, DOMAIN_REVIEWER, DISPATCH):
            with self.subTest(path=path.relative_to(PLUGIN)):
                self.assertIn("바꾸기 전:", text(path))


class DesignCheck(unittest.TestCase):
    CHANGES = "도메인 정의에서 바뀌는 것"

    def section(self, path, name):
        return text(path).partition(f"\n## {name}\n")[2].partition("\n## ")[0]

    def test_domain_pointer_line_asks_for_the_check_before_approval(self):
        line = next(m.group(0) for m in POINTER.finditer(text(DOMAIN_SKILL)) if m.group(1) == "도메인 정의")
        self.assertIn("설계 문서의 승인을 청하기 전에 superdomain의 domain 스킬로 대조", line)

    def test_adr_proposal_points_to_the_check(self):
        self.assertIn("「설계와 대조하기」", self.section(ADR_SKILL, "1. 모드"))

    def test_the_check_and_the_edit_share_the_table_name(self):
        # 설계할 때 쓴 표를 고칠 때 찾는다. 이름이 갈리면 승인받은 것을 다시 묻는다
        self.assertIn(f"\n## {self.CHANGES}\n", text(DOMAIN_SKILL))
        self.assertIn(f"「{self.CHANGES}」", self.section(DOMAIN_SKILL, "수정 모드"))


class Package(unittest.TestCase):
    def test_relative_links_resolve(self):
        for path in [*SKILLS, *AGENTS, DISPATCH]:
            for target in LINK.findall(text(path)):
                if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                    continue
                with self.subTest(path=path.relative_to(PLUGIN), link=target):
                    self.assertTrue((path.parent / target.split("#")[0]).exists())

    def test_items_named_in_documents_exist(self):
        documents = [*(PLUGIN / "skills").glob("**/*.md"), *AGENTS]
        headings = {name for path in documents for name in HEADING.findall(text(path))}
        for path in documents:
            for name in sorted(set(ITEM_REFERENCE.findall(text(path))) - NOT_HEADINGS):
                with self.subTest(path=path.relative_to(PLUGIN), item=name):
                    self.assertIn(name, headings)

    def test_skills_have_codex_display_metadata(self):
        for path in SKILLS:
            with self.subTest(skill=path.parent.name):
                self.assertTrue((path.parent / "agents" / "openai.yaml").is_file())


if __name__ == "__main__":
    unittest.main()

"""Create disposable synthetic repositories; does not run or grade an LLM."""

import argparse
from pathlib import Path
import re
import shutil
import subprocess

DEFAULT_PACKAGE = Path(__file__).resolve().parents[2] / "plugins" / "superglossary"
POINTER = re.compile(r"^\s*- 용어 사전: docs/superglossary/glossary\.md .*$", re.M)
# 실행하는 에이전트에게 미리 보이지 않게, 이어서 보낼 말은 사본에 넣지 않는다
FOLLOW_UPS = ("REPLY.md", "NOARG.md")


def git(repo, *args):
    return subprocess.run(
        ["git", "-C", str(repo), *args], check=True, capture_output=True, text=True
    ).stdout


def commit(repo, message):
    git(repo, "add", ".")
    git(repo, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
        "-c", "commit.gpgsign=false", "commit", "-qm", message)


def pointer_line(package):
    """그 패키지가 사용자 프로젝트의 지침 파일에 넣는 줄."""
    skill = (package / "skills" / "glossary" / "SKILL.md").read_text(encoding="utf-8")
    return POINTER.search(skill).group(0).strip()


def fill(glossary, count):
    with glossary.open("a", encoding="utf-8") as output:
        for number in range(count):
            output.write(f"| 예시{number:04} | example{number:04} | | | 합성 fixture 용어 |\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="New empty directory under /tmp")
    parser.add_argument("--package", type=Path, default=DEFAULT_PACKAGE,
                        help="Plugin package whose pointer line goes into AGENTS.md")
    args = parser.parse_args()
    pointer = pointer_line(args.package)
    destination = args.destination.resolve()
    if not destination.is_relative_to(Path("/tmp").resolve()):
        parser.error("Use a disposable directory under /tmp")
    destination.mkdir(parents=True, exist_ok=False)
    source = Path(__file__).resolve().parent / "fixtures"
    for fixture in sorted(source.iterdir()):
        if not fixture.is_dir():
            continue
        repo = destination / fixture.name
        shutil.copytree(fixture, repo, ignore=shutil.ignore_patterns("uncommitted", *FOLLOW_UPS))
        template = repo / "AGENTS.template.md"
        if template.exists():
            body = template.read_text(encoding="utf-8").replace("{{POINTER}}", pointer)
            (repo / "AGENTS.md").write_text(body, encoding="utf-8")
            template.unlink()
        current = repo / "current-glossary.md"
        current_text = current.read_text() if current.exists() else None
        if current.exists():
            current.unlink()
        if fixture.name == "05-large":
            glossary = repo / "docs/superglossary/orders.md"
            fill(glossary, 3600)
            with glossary.open("a", encoding="utf-8") as output:
                output.write("| 체결 | execution | | | 거래가 성립한 행위 |\n")
        if fixture.name == "12-over-300":
            fill(repo / "docs/superglossary/glossary.md", 310)
        git(repo, "init", "-q")
        commit(repo, "fixture baseline")
        if (fixture / "uncommitted").is_dir():
            shutil.copytree(fixture / "uncommitted", repo, dirs_exist_ok=True)
        if current_text is not None:
            (repo / "docs/superglossary/glossary.md").write_text(current_text)
        if fixture.name == "04-range":
            code = repo / "src/customer.ts"
            code.write_text('// Customer display name.\nexport const memberName = "example";\n')
            commit(repo, "historical customer change")
            glossary = repo / "docs/superglossary/glossary.md"
            glossary.write_text(glossary.read_text().replace("| member |", "| customer |"))
            code.write_text('// Customer display name.\nexport const customerName = "example";\n')
        print(f"{fixture.name}: {repo}")


if __name__ == "__main__":
    main()

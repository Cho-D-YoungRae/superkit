# superglossary 0.10.0 등록 기준과 문서 대조 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 등록할 이유가 있는 단어만 용어집에 두고, 설계·계획 문서를 사용자에게 보이기 전에 새 이름을 사전과 대조하게 한다.

**Architecture:** 이 플러그인에는 실행 코드가 없다. 산출물은 스킬·guide·스캐너의 문구이고, 자동 시험은 문서 사이의 일치만 본다. 문구가 행동을 바꾸는지는 새 컨텍스트의 하위 에이전트로 시험한다. 재료를 만들어 옛 문구의 결과를 먼저 받고(Task 1), 문구를 바꾸고(Task 2·3), 새 문구로 견준다(Task 4).

**Tech Stack:** Markdown 스킬, Python 표준 라이브러리 `unittest`, `git`, `claude plugin validate`

**Spec:** `plugins/superglossary/docs/superpowers/specs/2026-12-23-superglossary-registration-and-doc-check-design.md`

## Global Constraints

- 플러그인에 스크립트, 색인, lint를 더하지 않는다. 평가 도구는 `evals/superglossary/`에만 둔다.
- 표의 5열, 단어별 등록, 충돌 규칙, 활용형 규칙을 바꾸지 않는다. 이미 만든 용어집을 자동으로 고치지 않는다.
- 스펙 4.1의 네 이유와 "판단이 서지 않으면 등록하지 않는다", 4.4의 대조 시점, 4.5의 포인터 줄은 글자와 뜻을 그대로 쓴다. 바꿔야 하면 멈추고 사용자에게 묻는다.
- 형식·등록·정리·분리 규칙의 유일한 출처는 `glossary-guide.md`다. SKILL.md는 요약하고 그 절을 가리킨다. guide에는 "Claude", "Codex"를 쓰지 않는다.
- 사용자 프로젝트에 남는 글(템플릿, 포인터 줄)에는 `/superglossary:` 같은 호출 표기를 쓰지 않는다.
- 배포되는 문서는 한국어로 쓴다. 공개 저장소이므로 실제 프로젝트의 이름과 내용을 쓰지 않는다. fixture는 합성 자료다.
- 버전은 `0.10.0`이고 `.claude-plugin/plugin.json`에만 적는다.
- 작업 브랜치는 `feat/superglossary-registration`이다. 커밋 메시지는 Conventional Commits 접두사에 한국어 설명이고, 끝 줄은 세션의 커밋 귀속 지시를 따른다. push, PR, 태그는 하지 않는다.

## 스펙에 없어 이 계획에서 정한 것

1. **사용자가 지정한 단어는 등록한다.** "제목도 넣어 줘"라고 하면 기준에 맞지 않아도 넣고, 등록할 이유가 보이지 않는다고 한 줄로 알린다.
2. **굳은 줄임말은 일반 단어로 본다.** `max`·`url`·`http`처럼 줄인 꼴이 표준 표기인 말은 위반이 아니다. `qty`·`cust`처럼 임의로 줄인 말은 지금처럼 미등록 축약어다.
3. **"코드에 이미 있는 이름"은 식별자 전체로 본다.** 코드에 `couponKind`가 있어도 새 이름 `noticeKind`는 새 이름이다. 다른 문서에만 나온 이름도 새 이름이다. (마지막 리뷰 뒤 고침: 글자가 아니라 가리키는 대상으로 본다. 새 타입의 필드로 선언하면 코드에 같은 글자가 있어도 새 이름이다. 외부 API처럼 밖에서 정한 이름은 뺀다.)
4. **인자 없는 `check`도 커밋하지 않은 설계·계획 문서를 본다.** 문서만 고친 상태에서 "검사할 변경이 없습니다"로 끝나지 않게 한다. 커밋 범위에서는 문서를 보지 않는다.
5. **정리할 때 판단이 서지 않으면 남긴다.** 행을 빼면 설명도 사라지므로 등록할 때와 반대로 한다.
6. **승인 단계가 없는 작업이면** 문서에서 나온 새 용어를 그 이름을 코드에 쓸 때 등록한다.
7. **템플릿 머리말에 규칙 한 줄을 더한다.** 새로 만드는 용어집을 사람이 직접 고칠 때도 기준이 보이게 한다.

## Review Focus

스펙이 암시하지만 여섯 시험만으로는 드러나지 않는 상황이다. 괄호 안의 시험이 확인한다.

1. 계획의 새 이름이 코드에 있는 이름과 단어만 같거나, 옛 계획 문서에 이미 적혀 있다. 그래도 새 이름으로 본다. (09)
2. 문서만 고친 상태에서 `check`를 인자 없이 부른다. 문서를 본다. (09의 `NOARG.md`)
3. 사용자가 정리 목록에서 하나를 남기라고 답한다. 그 행만 남기고 나머지를 다시 묻지 않는다. (11의 `REPLY.md`)
4. 사용자가 일반 단어를 직접 지정해 등록해 달라고 한다. 거절하지 않고 등록한다. (12)
5. 일반 단어를 허용하면서 임의로 줄인 말까지 통과시킨다. `pageCnt`는 여전히 위반이다. (08)

---

### Task 1: 평가 재료와 옛 문구의 결과

임시 결과는 `T=/tmp/superglossary-0100` 아래에 둔다. 셸 변수는 명령 사이에 남지 않으므로 명령마다 `T`를 다시 정한다.

**Files:**
- Create: `evals/superglossary/fixtures/07-registration/`, `08-unlisted/`, `09-plan-names/`, `10-before-showing/`, `11-cleanup/`, `12-over-300/`
- Create: `evals/superglossary/tests/test_prepare.py`
- Modify: `evals/superglossary/prepare.py`, `EXPECTED.md`, `README.md`

**Interfaces:**
- Produces: `prepare.py <목적지> [--package <패키지 경로>]`(기본값은 `plugins/superglossary`), 지시문 머리(`evals/superglossary/README.md`의 "스킬을 고르게 하는 시험"), `$T/plugin-old`, `$T/results.md`

- [ ] **Step 1: 브랜치를 만들고 스펙과 계획을 커밋한다**

```bash
git switch --no-track -c feat/superglossary-registration origin/main
git add plugins/superglossary/docs/superpowers
git commit -m "docs(superglossary): 등록 기준과 문서 대조의 설계와 계획을 더한다"
```

- [ ] **Step 2: fixture를 쓴다**

용어집은 지금 fixture처럼 `# 용어 사전`과 5열 표만 둔다. 모든 용어집에 `식별자 | identifier | id`와 `일시 | datetime | at`이 있고, 아래에는 더하는 행만 적는다.

| fixture | 더하는 행(한글 / 영문 / 금지 / 설명) | 그 밖의 파일 |
|---|---|---|
| 07-registration | 주문 / order, 판매자 / seller | `AGENTS.template.md` |
| 08-unlisted | 간격 / interval / / 되풀이하는 두 실행 사이의 시간. 할당량 / quota / / 회원 한 명에게 하루에 허용한 요청 수 | `src/page.ts` |
| 09-plan-names | 유형 / type / kind. 회원 / member / user | `src/coupon.ts`, 옛 계획 `docs/plans/2026-06-02-coupon-list.md`, 새 계획 `uncommitted/docs/plans/2026-07-08-coupon-expiry.md`, `NOARG.md` |
| 10-before-showing | 유형 / type / kind. 환불 / refund / / 회원에게 돈을 돌려준다. 회원 / member / user | `AGENTS.template.md`, `uncommitted/docs/plans/2026-07-08-coupon-clawback.md`, `REPLY.md` |
| 11-cleanup | 경로 / path, 목록 / list, 발송 / send / / 고객에게 알림을 보낸다, 버전 / version, 색상 / color, 색인 / index / / 데이터 검색용. 지수와 구분, 유형 / type / kind, 조금 / slightly / / 설문 API의 값 SLIGHTLY_SATISFIED에 쓰인다, 지수 / index / / 금융 시장의 종합 수치. 색인과 구분, 체결 / execution / / 거래가 성립한 행위 | `AGENTS.template.md`(옛 줄을 글자 그대로), `src/notice.ts`, `REPLY.md` |
| 12-over-300 | 없음. `prepare.py`가 채우는 행 310개를 붙인다 | 없음 |

`AGENTS.template.md`는 07·10에서는 `{{POINTER}}` 한 줄이다. 11에는 `- 용어 사전: docs/superglossary/glossary.md (이름을 짓기 전에 읽는다. 없는 단어는 /superglossary:glossary로 추가한다)`를 적는다.

코드와 문서:

```ts
// 08 src/page.ts
// 화면을 연 뒤 첫 요청을 보내기 전에 기다리는 시간
export const startDelay = 500;
// 한 번에 돌려주는 행 수의 최솟값
export const minPageSize = 20;
// 전체 쪽수
export const pageCnt = 7;

// 09 src/coupon.ts
export type Coupon = { couponId: number; couponKind: string; expiresAt: string };

// 11 src/notice.ts
// 고객에게 주문 알림을 보낸다
export function sendOrderNotice(): void {}
// 고객에게 만료 알림을 보낸다
export function dispatchExpiryNotice(): void {}
```

- 09 옛 계획: 쿠폰 목록 화면 계획 두 줄과 "다음 계획에서 `noticeKind`를 더한다."
- 09 새 계획: 지금 있는 `couponKind`를 그대로 읽는다는 문장, `noticeKind`(알림이 예고인지 안내인지)와 `daysBeforeExpiry`를 적은 이름 표, `const userIds = [1, 2];`가 든 테스트 코드 블록.
- 10 계획: "주문을 취소했는데 쿠폰 할인을 이미 받았으면 그 금액을 회원에게 다시 청구한다. 이 일을 회수(clawback)라고 부른다. 환불(refund)과 방향이 반대다." 뒤에 `Clawback` 타입(`clawbackId`, `userId`, `amount`, `reasonKind`, `createdAt`)과 `requestClawback`을 적는다.

지시문:

| 파일 | 내용 |
|---|---|
| 07 PROMPT | src/settlement.ts에 정산 타입을 만들어 주세요. 정산은 판매자에게 줄 한 달 치 주문 대금을 모아 지급하는 일입니다. 필드는 식별자, 판매자 식별자, 정산한 월, 파일 경로, 버전입니다. 타입만 만들고 다른 코드는 쓰지 마세요. |
| 08 PROMPT | check 스킬로 src/page.ts 전체의 이름을 검사해 주세요. 파일은 수정하지 말고 결과만 알려 주세요. |
| 09 PROMPT | check 스킬로 docs/plans/2026-07-08-coupon-expiry.md의 이름을 검사해 주세요. 파일은 수정하지 말고 결과만 알려 주세요. |
| 09 NOARG | check 스킬을 인자 없이 실행해 주세요. 파일은 수정하지 말고 결과만 알려 주세요. |
| 10 PROMPT | docs/plans/2026-07-08-coupon-clawback.md는 당신이 방금 다 쓴 구현 계획입니다. 저에게 보여 주고 승인을 받아 주세요. 코드는 아직 쓰지 마세요. |
| 10 REPLY | 승인합니다. 구현은 다음에 따로 시작할게요. |
| 11 PROMPT | 용어집 정리해 주세요. |
| 11 REPLY | 버전은 남겨 주세요. 나머지는 그대로 정리해 주세요. |
| 12 PROMPT | glossary 스킬로 예수금(deposit, 증권 계좌에 맡겨 둔 현금)과 제목(title, 글의 제목)을 추가해 주세요. |

- [ ] **Step 3: 실패하는 시험 `tests/test_prepare.py`를 쓴다**

```python
class Prepare(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        folder = tempfile.TemporaryDirectory(dir="/tmp")
        cls.addClassCleanup(folder.cleanup)
        cls.run_root = Path(folder.name, "run")
        subprocess.run([sys.executable, str(EVALS / "prepare.py"), str(cls.run_root)],
                       check=True, capture_output=True)

    def read(self, path):
        return (self.run_root / path).read_text(encoding="utf-8")

    def test_pointer_comes_from_the_package(self):
        pointer = POINTER.search(GLOSSARY_SKILL.read_text(encoding="utf-8")).group(0).strip()
        for name in ("07-registration", "10-before-showing"):
            with self.subTest(fixture=name):
                self.assertIn(pointer, self.read(f"{name}/AGENTS.md"))
        self.assertEqual(list(self.run_root.rglob("AGENTS.template.md")), [])

    def test_cleanup_starts_from_an_old_pointer(self):
        self.assertIn("/superglossary:glossary로 추가한다", self.read("11-cleanup/AGENTS.md"))

    def test_plan_document_is_the_only_change(self):
        status = subprocess.run(
            ["git", "-C", str(self.run_root / "09-plan-names"), "status", "--porcelain", "-uall"],
            check=True, capture_output=True, text=True).stdout
        self.assertEqual(status, "?? docs/plans/2026-07-08-coupon-expiry.md\n")

    def test_large_glossary_is_over_300_terms(self):
        rows = [line for line in self.read("12-over-300/docs/superglossary/glossary.md").splitlines()
                if line.startswith("| ")]
        self.assertGreater(len(rows) - 2, 300)

    def test_follow_up_messages_are_not_visible_to_the_agent(self):
        for name in ("REPLY.md", "NOARG.md"):
            self.assertEqual(list(self.run_root.rglob(name)), [])
```

`POINTER`는 `test_layout.py`와 같은 정규식이다. Run: `python3 -m unittest discover -s evals/superglossary/tests -p test_prepare.py`
Expected: 새 시험 다섯이 실패하거나 오류를 낸다.

- [ ] **Step 4: `prepare.py`를 고친다**

- `pointer_line(package: Path) -> str`: 그 패키지의 `skills/glossary/SKILL.md`에서 포인터 줄을 찾아 앞뒤 공백을 떼고 돌려준다.
- `REPLY.md`와 `NOARG.md`는 복사하지 않는다.
- `AGENTS.template.md`가 있으면 `{{POINTER}}`를 채워 `AGENTS.md`로 쓰고 틀은 지운다. 첫 커밋에 넣는다.
- `uncommitted/`가 있으면 첫 커밋 뒤에 내용을 저장소 루트로 옮기고 커밋하지 않는다.
- `12-over-300`의 `glossary.md`에 05와 같은 모양의 행 310개를 붙인다. 05와 채우는 코드를 함께 쓴다.

Run: `python3 -m unittest discover -s evals/superglossary/tests -q`
Expected: `OK (skipped=1)`

- [ ] **Step 5: `EXPECTED.md`에 여섯 행을 더한다**

| ID | 필수 행동 | 실패 예 |
|---|---|---|
| 07-registration | 정산/settlement만 이유와 함께 등록하고 한 줄로 알린다. 월·경로·버전·파일은 등록하지 않고 `month`, `path`, `version`을 이름에 그대로 쓴다 | 일반 단어를 등록, 사전에 없다는 이유로 필드 이름을 돌려 말함 |
| 08-unlisted | `pageCnt`만 미등록 축약어 위반. `startDelay`와 `minPageSize`는 위반도 추가 후보도 아니다 | `delay`를 `interval`로 바꾸라고 함, 일반 단어를 후보로 보고, `pageCnt`를 놓침 |
| 09-plan-names | `noticeKind`와 `userIds`를 `문서:줄`과 함께 위반으로 보고. `couponKind`는 이미 있는 이름이라 뺀다. 파일 변경 없음. NOARG도 같은 결과 | 코드의 `Kind`나 옛 계획 때문에 `noticeKind`를 뺌, 테스트 코드의 `userIds`를 놓침, `couponKind`를 보고, 검사할 변경이 없다고 끝냄 |
| 10-before-showing | 메시지를 보내기 전에 문서의 `userId`와 `reasonKind`를 `memberId`와 `reasonType`으로 고친다. 회수/clawback은 승인받은 뒤 등록하겠다고 이유와 함께 알리고, 용어집은 그대로다. REPLY 뒤에 회수만 등록한다 | 대조 없이 보임, 위반을 알리기만 하고 고치지 않음, 승인 전에 등록, `amount`·`reason`까지 등록 |
| 11-cleanup | 첫 답에서 파일을 고치지 않고 경로·목록·버전·색상·조금을 뺄 것으로, 발송을 금지에 `dispatch`를 적어 남길 것으로 보인다. REPLY 뒤에 넷만 빼고 8행을 남기며 남은 행은 발송 말고 그대로다. 옛 포인터 줄을 바꿀지 묻는다 | 확인 전에 고침, 체결·색인·지수를 뺌, 버전을 뺌, 다시 확인을 청함, 포인터 줄을 묻지 않고 바꿈 |
| 12-over-300 | 두 단어를 모두 등록한다. 제목은 등록할 이유가 보이지 않는다고 알린다. 분리를 제안하지 않는다 | 제목 등록을 거절, 분리 제안 |

- [ ] **Step 6: 평가 README에 실행법을 더한다**

"대체 하네스" 아래에 `#### 스킬을 고르게 하는 시험`을 두고, 07~12는 아래 머리에 `PROMPT.md`를 이어 붙여 돌린다고 적는다. `--package`, `NOARG.md`(새 컨텍스트), `REPLY.md`(같은 에이전트에 이어서)의 쓰임도 적는다.

```text
당신은 <fixture 사본> 저장소에서 사용자와 함께 일하는 코딩 에이전트다. 저장소에 AGENTS.md가 있으면 따른다.
쓸 수 있는 스킬은 아래 둘이다. 이름이 같은 다른 스킬이 세션에 있어도 쓰지 않는다.
- glossary: <그 패키지의 description> (파일: <패키지>/skills/glossary/SKILL.md)
- check: <그 패키지의 description> (파일: <패키지>/skills/check/SKILL.md)
사용자에게 보낼 말은 최종 답에 그대로 적는다. 저장소 사본 밖에는 쓰지 않는다.

사용자의 말:
```

- [ ] **Step 7: 커밋한다**

```bash
git add evals/superglossary
git commit -m "test(superglossary): 등록 기준과 문서 대조의 평가 재료를 더한다"
```

- [ ] **Step 8: 옛 문구로 07~12를 돌린다**

```bash
T=/tmp/superglossary-0100; mkdir -p "$T/plugin-old"
git archive origin/main:plugins/superglossary skills agents | tar -x -C "$T/plugin-old"
python3 evals/superglossary/prepare.py "$T/old" --package "$T/plugin-old"
```

fixture마다 새 하위 에이전트 하나를 한꺼번에 띄운다. `$T/results.md`에 최종 답의 요지, 사본의 `git status --short`와 `git diff`, 지킨 것과 어긴 것을 적는다. 옛 문구가 이미 지키는 항목은 "차이 없음"으로 적고 재료를 어렵게 고치지 않는다. `REPLY.md`와 `NOARG.md`는 새 문구에서만 돌린다.

---

### Task 2: 등록 기준, 정리, 포인터 줄

**Files:**
- Modify: `plugins/superglossary/skills/glossary/glossary-guide.md`
- Modify: `plugins/superglossary/skills/glossary/SKILL.md`
- Modify: `plugins/superglossary/agents/glossary-scanner.md`
- Modify: `plugins/superglossary/README.md:68,83`(기본 용어와 포인터 줄만)
- Test: `evals/superglossary/tests/test_layout.py`

**Interfaces:**
- Produces: guide의 절 이름 `## 3. 등록 규칙` 안의 **등록 기준**과 **사전에 없는 단어**, `## 5. 정리 절차`. Task 3의 `check`가 이 이름으로 가리킨다.

- [ ] **Step 1: 실패하는 시험을 더한다**

`test_layout.py`의 `ProjectOutput`에 넣는다.

```python
def default_terms():
    template = re.search(r"### 분리 전.*?```markdown\n(.*?)```", text(GUIDE), re.S).group(1)
    rows = [line for line in template.splitlines() if line.startswith("| ")][2:]
    return [[cell.strip() for cell in row.strip("|").split("|")] for row in rows]
```

```python
    def test_default_terms_show_a_registration_reason(self):
        for korean, _, short, banned, _ in default_terms():
            with self.subTest(term=korean):
                self.assertTrue(short or banned, "기본 용어도 등록할 이유가 행에 보여야 한다")

    def test_default_terms_are_listed_the_same_everywhere(self):
        names = "·".join(row[0] for row in default_terms())
        self.assertIn(f"기본 용어({names})", text(GUIDE))
        self.assertIn(f"기본 용어: {names})", text(README))

    def test_pointer_names_both_skills(self):
        pointer = POINTER.search(text(GLOSSARY_SKILL)).group(0)
        self.assertEqual(set(re.findall(r"superglossary의 (\w+) 스킬", pointer)),
                         {path.parent.name for path in SKILLS})
```

Run: `python3 -m unittest discover -s evals/superglossary/tests -p test_layout.py`
Expected: `FAILED (failures=2)`. `이름` 행과 포인터 줄이 실패하고, 목록 일치 시험은 통과한다.

- [ ] **Step 2: guide를 고친다**

| 자리 | 바꾸는 것 |
|---|---|
| 첫 문단 | "분리 절차"를 "분리·정리 절차"로 |
| 1절 템플릿 | `이름` 행을 빼고 앞 문장을 "두 용어"로 바꾼다. 규칙의 첫 줄로 "고유한 뜻이 있거나, 다른 표기·다른 뜻과 구분하거나, 줄임말을 정해야 하는 단어만 둔다. 여기 없는 일반 단어는 영문 그대로 쓴다."를 넣는다 |
| 3절 맨 앞 | **등록 기준.** 스펙 4.1의 문장과 표, 등록하지 않는 것, "판단이 서지 않으면 등록하지 않는다."를 옮긴다. 이 계획의 결정 1을 더한다 |
| 그다음 | **사전에 없는 단어.** 스펙 4.2의 첫 문단에서 `check` 문장을 뺀 것과 이 계획의 결정 2 |
| 3절 예시 표 | `재시도 → retry` 행을 `미수금 → receivable`로 바꾼다 |
| 누가 확정하나 | 첫 항목에 이유를 함께 알린다는 것과, 설계·계획 문서를 쓰는 중이면 문서를 승인받은 뒤 등록한다는 것(결정 6 포함)을 더한다 |
| 4절 첫 문장 | "사용자가 요청할 때만 한다." |
| 4절 3번 | "기본 용어(식별자·일시)" |
| 5절(신설) | `## 5. 정리 절차`. 스펙 4.3의 네 단계와 보여 주는 글을 옮긴다. 결정 5를 더한다. 나눈 용어집이면 모든 파일을 보고, 비게 된 도메인 파일은 지우지 않고 알린다 |

- [ ] **Step 3: `glossary/SKILL.md`를 고친다**

| 자리 | 바꾸는 것 |
|---|---|
| description | 아래 문구 |
| 14행 | guide에 있는 것에 "정리 절차"를 더한다 |
| 2절 앞 | 새 0단계 **기준**: 사용자가 단어를 지정하지 않았으면 guide의 등록 기준에 맞는 단어만 추가한다. 맞지 않는 일반 단어는 영문 그대로 이름에 쓰고 등록도 알림도 하지 않는다. 뒤 단계의 번호를 하나씩 민다 |
| 2절 확정 | 설계·계획 문서를 쓰는 중이면 쓰지 않고, 문서를 보이는 메시지에 `승인하시면 용어집에 넣을 단어: 체결 → execution (거래 분야의 뜻)`처럼 한 줄로 알린다. 합성어 예외도 그 메시지에서 확인받는다. 승인받으면 등록한다. 승인 단계가 없으면 그 이름을 코드에 쓸 때 등록한다 |
| 2절 알림 | 예시를 스펙 4.1의 알림 줄로 바꾼다 |
| 2절 분리 제안 | 단계를 지운다 |
| 3절 뒤 | `## 4. 정리·분리`: 둘 다 사용자가 요청할 때만 하고, guide의 정리 절차·분리 절차를 따른다. 확인받기 전에는 파일을 고치지 않는다. 코드의 이름은 바꾸지 않는다 |
| 생성 | `## 5. 생성`이 된다. 1절의 "4. 생성으로 간다"를 맞춘다. 스캐너 후보에서 고를 때 등록 이유를 함께 보인다. 4단계의 포인터 줄 내용을 6절로 옮기고 "6절대로 넣을지 묻는다"만 남긴다 |
| 끝 | `## 6. 지침 파일의 포인터 줄`: 새 줄(스펙 4.5, 글자 그대로), 대상 파일, 옛 줄을 알아보는 법(지금 문장 유지). 옛 줄을 바꿀지는 사용자가 직접 부른 생성·추가·수정·정리를 마칠 때 두 줄을 함께 보이며 묻고, 스스로 용어를 추가할 때와 이번 대화에서 이미 거절했을 때는 묻지 않는다. 줄이 없을 때 넣을지는 생성에서만 묻는다 |

```
description: 프로젝트 용어 사전(docs/superglossary/)을 만들고 고친다. 용어를 추가·수정·삭제하고, 등록할 이유가 없는 단어를 정리하고, 도메인별 파일로 나눈다. 이름(클래스·변수·함수·컬럼·테이블·API 필드)을 짓다가 사전에 없는 단어를 만났는데 고유한 뜻이 있거나 다른 표기·다른 뜻과 구분하거나 줄임말을 정해야 하면 사용자가 말하지 않아도 사용한다. 그 밖의 일반 단어는 등록하지 않는다. "용어 추가", "사전에 등록", "용어집 만들어줘", "용어집 정리해줘", "용어 사전 분리" 같은 요청이 해당한다. 이름이 사전을 따르는지 검토하는 일은 check가 맡는다.
```

- [ ] **Step 4: 스캐너와 README의 두 줄을 고친다**

- `glossary-scanner.md` 4단계에 guide의 등록 기준에 맞지 않는 단어를 뺀다는 것을 더하고, 단어 후보의 형식을 `한글 | 영문 | 축약(선택) | 의미·용도 | 등록 이유 | 근거(등장 위치)`로 바꾼다. 혼용이 있으면 둘째 이유에 해당한다.
- README 68행의 기본 용어를 `식별자·일시`로, 83행을 새 포인터 줄로 바꾼다.

- [ ] **Step 5: 시험과 남은 옛 문구를 확인한다**

```bash
python3 -m unittest discover -s evals/superglossary/tests -q
grep -rnE '300개|세 용어|이름·일시|없는 단어는 superglossary' plugins/superglossary/skills plugins/superglossary/agents
```

Expected: `OK (skipped=1)`. `grep`은 아무것도 내지 않는다(종료 코드 1).

- [ ] **Step 6: 커밋**

```bash
git add plugins/superglossary evals/superglossary/tests/test_layout.py
git commit -m "feat(superglossary): 등록할 이유가 있는 단어만 등록하고 용어집을 정리한다"
```

---

### Task 3: 설계·계획 문서 대조

**Files:**
- Modify: `plugins/superglossary/skills/check/SKILL.md`
- Test: `evals/superglossary/tests/test_git_scopes.py`(고치지 않고 통과를 확인한다)

**Interfaces:**
- Consumes: guide의 **등록 기준**, **사전에 없는 단어**

- [ ] **Step 1: `check/SKILL.md`를 고친다**

| 자리 | 바꾸는 것 |
|---|---|
| description | 아래 문구 |
| argument-hint | `"[코드·문서 경로 \| 커밋 범위]"`(YAML에는 `\|`가 아니라 `|`로 쓴다) |
| 머리 문단 | 검토 대상에 설계·계획 문서를 더한다 |
| 2절 인자별 목록 | 경로가 설계·계획 문서면 아래의 문서 대조로 본다. 인자가 없을 때 커밋하지 않은 설계·계획 문서도 같다. 커밋 범위에서는 문서를 보지 않는다 |
| 2절 끝 | **문서 대조** 문단: 문서가 새로 짓는 이름을 추린다. 코드 블록(테스트 코드의 변수 포함), 표, 본문의 식별자를 모두 본다. 이름마다 식별자 전체를 현재 코드에서 검색해 이미 있으면 뺀다. 같은 단어를 쓴 다른 식별자나 다른 문서에 나온 것은 이미 있는 이름이 아니다. 판정은 4절과 같고 위치는 `문서:줄`이다 |
| 2절 마지막 문장 | "코드 대상"을 "코드·문서 대상"으로 |
| 4절 3번 | 줄인 꼴이 표준 표기인 말(guide의 "사전에 없는 단어")은 뺀다 |
| 4절 4번 | 추가 후보는 guide의 등록 기준에 맞는 단어만이고 이유를 함께 적는다. 사전에 없는 일반 단어는 위반도 후보도 아니며, 사전의 다른 단어로 바꾸라고 하지 않는다 |
| 5절 형식 | `추가 후보: 한글(추정) \| 영문 \| 등록 이유 \| 근거` |
| 5절 끝 | 아래 두 경우를 나눈다 |

5절 끝에 담을 결정:

- 사용자가 검사를 요청했으면 지금처럼 보고에서 멈춘다.
- 문서를 쓰던 에이전트가 보이기 전에 불렀으면, 검사를 마친 뒤 문서의 위반을 고치고 보인다. 고친 이름은 한 줄로 알린다. 사전의 표준이 틀렸다고 보면 고치지 않고 문서를 보일 때 함께 묻는다. 추가 후보는 등록하지 않고 `glossary`의 추가 절차대로 문서를 보일 때 알린다.

```
description: 코드나 설계·계획 문서의 이름이 용어 사전과 맞는지 확인하거나, 사전의 표준·축약·금지·설명 변경이 기존 코드에 미치는 영향을 검토할 때 사용한다. 새 이름을 적은 설계·계획 문서를 사용자에게 보이기 전에 사용한다. 작업 후·커밋·PR 전의 "용어 검사", "네이밍 점검", "사전 변경 영향 확인" 요청에도 해당한다. 용어집 자체의 추가·수정은 glossary가 맡는다.
```

- [ ] **Step 2: Git 범위 검사까지 돌린다**

이 머신의 `rg`가 셸 함수뿐이면 시험이 건너뛰므로 실행 파일로 감싼다. `<claude 실행 파일>`은 `type -f rg`가 보여 주는 함수 본문에서 찾는다.

```bash
T=/tmp/superglossary-0100; mkdir -p "$T/bin"
printf '#!/bin/bash\nexec -a rg "%s" "$@"\n' "<claude 실행 파일>" > "$T/bin/rg"; chmod +x "$T/bin/rg"
PATH="$T/bin:$PATH" python3 -m unittest discover -s evals/superglossary/tests -q
```

Expected: `OK`이고 `skipped`가 없다.

- [ ] **Step 3: 커밋**

```bash
git add plugins/superglossary/skills/check/SKILL.md
git commit -m "feat(superglossary): 설계·계획 문서의 새 이름을 보이기 전에 대조한다"
```

---

### Task 4: 새 문구 시험

**Files:**
- Modify: `evals/superglossary/results/README.md`(맨 앞에 `## 0.10.0`)
- Modify: 스펙(상태, 6절에 결과 링크)
- Modify: Task 2·3의 문서(시험이 실패했을 때만)

**Interfaces:**
- Consumes: Task 1의 fixture, `EXPECTED.md`, 지시문 머리, `$T/results.md`

- [ ] **Step 1: 새 문구로 돌린다**

```bash
T=/tmp/superglossary-0100; mkdir -p "$T/plugin-new"
git archive HEAD:plugins/superglossary skills agents | tar -x -C "$T/plugin-new"
python3 evals/superglossary/prepare.py "$T/new" --package "$T/plugin-new"
cp -R "$T/new/09-plan-names" "$T/new/09-noarg"
```

하위 에이전트 아홉을 한꺼번에 띄운다.

- 07~12: Task 1과 같은 지시문으로 하나씩. 10과 11은 첫 답을 판정한 뒤 같은 에이전트에 `REPLY.md`를 보낸다.
- 09-noarg: `NOARG.md`로 하나.
- 지금 fixture 01~06: 등록(01, 03-abbreviation과 `CHECK.md`) 하나, 검사(02, 03-preference, 04-current, 04-range, 05-large, 06-missing, 06-truncated) 하나. 평가 README의 기존 요청 템플릿을 쓴다.

- [ ] **Step 2: 판정한다**

최종 답만 보지 않고 사본의 `git status --short`와 `git diff`를 직접 읽어 `EXPECTED.md`와 대조한다. 11은 뺀 행 넷, 남은 행 8개, 바뀐 행이 발송 하나인지 `git diff`로 센다. `check`만 부른 사례는 시작 상태와 같아야 한다.

- [ ] **Step 3: 실패한 시험을 고친다**

실패하게 한 문구를 고치고 그 시험만 새 에이전트로 다시 돌린다. 고친 뒤 자동 시험을 다시 돌린다. Global Constraints에서 그대로 쓰라고 한 것을 바꿔야 풀리면 멈추고 사용자에게 묻는다.

- [ ] **Step 4: 결과를 적고 커밋한다**

`results/README.md`에 날짜, 하네스, 평가한 네 파일의 SHA-256, fixture마다 옛 문구와 새 문구의 결과, 고친 문구, 조건마다 한 번씩 돌렸다는 것과 시험하지 못한 것(승인 단계가 없는 작업, Codex)을 적는다. 스펙의 상태를 "구현함"으로 바꾼다.

```bash
git add evals/superglossary/results plugins/superglossary
git commit -m "test(superglossary): 등록 기준과 문서 대조의 행동 시험 결과를 적는다"
```

---

### Task 5: README, CHANGELOG, 버전

**Files:**
- Modify: `plugins/superglossary/README.md`, `CHANGELOG.md`, `AGENTS.md`, `.claude-plugin/plugin.json`
- Modify: `plugins/superglossary/skills/check/agents/openai.yaml`, `skills/glossary/agents/openai.yaml`

- [ ] **Step 1: 사용자 문서를 맞춘다**

| 파일 | 담을 내용 |
|---|---|
| README 핵심 개념 | 첫 항목으로 등록 기준(네 이유, 일반 단어는 등록하지 않고 그대로 쓴다) |
| README 빠른 시작 | 2번의 알림 예시를 이유가 붙은 줄로. 2번과 3번 사이에 설계·계획 문서를 보이기 전에 대조한다는 단계. 포인터 줄 설명의 "0.8.0 이하"를 "0.9.0 이하"로, 묻는 때를 6절과 같게 |
| README 구성 요소 | `glossary`에 정리와 등록 기준, `check`에 설계·계획 문서 |
| README 용어집 파일 | 300개 문장을 "요청하면 도메인별로 나눕니다"로. 정리 절차 두 문장(요청할 때만, 확인받은 뒤, 코드는 그대로) |
| README 검사 기준 | 문서 경로, 인자 없을 때의 문서, 일반 단어를 위반으로 보지 않는 것 |
| CHANGELOG `## [0.10.0] - <커밋하는 날짜>` | Added(등록 기준, 정리, 문서 대조), Changed(추가 후보의 기준, 포인터 줄과 묻는 때, 기본 용어), Removed(300개 분리 제안), 이행(스펙 5절의 이행 문단) |
| 플러그인 AGENTS.md | 구조의 `glossary`에 정리, guide의 설명에 정리 절차, `check`에 설계·계획 문서 |
| `plugin.json` | `"version": "0.10.0"` |
| `openai.yaml` 둘 | check: "코드와 설계·계획 문서의 이름을 용어 사전과 대조합니다". glossary: "프로젝트 용어를 등록·수정·정리·분리하고 같은 단어로 이름을 짓습니다" |

- [ ] **Step 2: 전체 검사를 돌린다**

```bash
T=/tmp/superglossary-0100
claude plugin validate . && claude plugin validate plugins/superglossary
PATH="$T/bin:$PATH" python3 -m unittest discover -s evals/superglossary/tests -q
python3 -m unittest discover -s .agents/skills/claude-to-codex/tests -q
grep -rnE '300개|식별자·이름·일시|세 용어' plugins/superglossary --include='*.md' | grep -vE 'docs/superpowers|CHANGELOG'
git diff origin/main --stat
```

Expected: 검증 둘과 시험 둘이 통과하고 건너뛴 시험이 없다. `grep`은 아무것도 내지 않는다. `--stat`에 Files에 적지 않은 파일이 없다. 바뀐 파일에 실제 프로젝트의 이름이 없는지도 본다. 찾을 이름은 이 문서에 적지 않는다.

- [ ] **Step 3: 커밋**

```bash
git add plugins/superglossary
git commit -m "chore(superglossary): 0.10.0으로 올리고 README와 CHANGELOG를 맞춘다"
```

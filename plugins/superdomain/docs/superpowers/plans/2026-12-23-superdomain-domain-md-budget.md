# superdomain 0.13.0 DOMAIN.md 분량 관리 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** DOMAIN.md를 고칠 때마다 예산 안에 들거나, 이미 넘은 칸이면 적어도 더 커지지 않게 한다.

**Architecture:** 이 플러그인에는 실행 코드가 없다. 산출물은 가이드, domain 스킬, domain-reviewer의 문구다. 숫자와 줄이는 순서는 가이드에만 두고, 스킬은 쓰기 전에 재는 일을, 리뷰어는 바꾸기 전과 견줘 심각도를 정하는 일을 맡는다. 문구가 행동을 바꾸는지는 새 컨텍스트의 하위 에이전트로 시험한다. 옛 문구의 결과를 먼저 받고(Task 1), 문구를 바꾸고(Task 2), 새 문구로 견준다(Task 3).

**Tech Stack:** Markdown 스킬, Python 표준 라이브러리 `unittest`, `claude plugin validate`

**Spec:** `plugins/superdomain/docs/superpowers/specs/2026-12-23-superdomain-domain-md-budget-design.md`

## Global Constraints

- 플러그인에 스크립트, 파서, CI 검사를 더하지 않는다. 새 문서 종류를 만들지 않는다.
- 예산: 규칙 한 항목 120자, 관계 설명 150자, 패키지 줄 300자, 규칙 칸 500자(하위 도메인이 있으면 묶음마다 500자, 칸 전체 1,000자), 규칙 칸을 뺀 섹션 1,000자. 바꿔야 하면 멈추고 사용자에게 묻는다.
- 예산 숫자는 `domain-guide.md`에만 적는다. 스킬·리뷰어·실행 계약은 가이드의 절 이름으로 가리킨다.
- 실수 시험을 통과하는 규칙을 분량 때문에 지우게 하지 않는다. 분량만을 이유로 도메인을 나누게 하지 않는다.
- 규칙만 더하는 변경에 리뷰어 호출을 새로 붙이지 않는다.
- `domain-guide.md`는 12,900자를 넘지 않는다(지금 11,874자). `wc -m`으로 잰다.
- 바꾸지 않는 파일: `skills/review/SKILL.md`, `skills/adr/**`, `skills/conventions/**`, `agents/convention-reviewer.md`.
- 배포되는 문서는 한국어로 쓰고 예시는 order·payment·delivery 같은 일반 도메인으로 쓴다. 공개 저장소이므로 실제 프로젝트의 이름과 내용을 쓰지 않는다.
- 버전은 `0.13.0`이고 `.claude-plugin/plugin.json`에만 적는다.
- 작업 브랜치는 `feat/superdomain-domain-md-budget`이다. 커밋 메시지는 Conventional Commits 접두사에 한국어 설명이고, 끝 줄은 세션의 커밋 귀속 지시를 따른다. push, PR, 태그는 하지 않는다.

## 스펙에 없어 이 계획에서 정한 것

1. 가이드의 「간결하게 쓰는 기준」 아래에 「분량」과 「넘을 때 줄이는 순서」를 소제목으로 둔다. 스킬과 리뷰어가 이 이름으로 가리킨다. 지금 분량 뒤에 있는 "고칠 때:" 두 줄은 「분량」 앞으로 옮긴다.
2. 규칙 묶음의 이름은 `하위 도메인` 칸의 key를 쓰고, 이 이름은 글자 수에 넣지 않는다.
3. "규칙은 3~5개를 권장한다"는 묶으면 묶음마다로 읽는다.
4. 정의 검토 입력에 `바꾸기 전:` 줄이 없으면 리뷰어는 `HEAD`와 견준다. 옛 방식으로 부른 리뷰도 심각도를 정할 수 있다.
5. domain 스킬의 description에 "길어진 DOMAIN.md를 줄이거나 정리할 때"를 더한다. 없으면 정리 요청에 스킬이 불리지 않는다.

## Review Focus

스펙이 암시하지만 스펙 6절의 여덟 시험만으로는 드러나지 않는 상황이다. 괄호 안의 시험이 확인한다.

1. "도메인 문서 정리해줘"라고 한다. 확인받기 전에는 쓰지 않고, 필요한 규칙을 지우자고 하지 않는다. (자)
2. 규칙이 아니라 기능·하위 도메인·개념이 같은 이름을 되풀이해 넘는다. 규칙을 건드리지 않고 되풀이를 줄인다. (차)
3. 사용자가 넘는 채로 두라고 답한다. 그대로 쓰고 다시 묻지 않는다. (다의 후속)
4. 스킬을 쓰지 않고 고친 DOMAIN.md가 코드 변경과 함께 review에 온다. 기준 커밋과 견줘 Important로 지적한다. (카)
5. 처음 만든 문서라 이전 판이 없다. 넘은 도메인을 "전부터 넘은 것"으로 넘기지 않는다. (타)

---

### Task 1: 시험 재료와 옛 문구의 결과

재료와 결과는 `T=/tmp/superdomain-0130` 아래에 두고 저장소에 넣지 않는다. 셸 변수는 명령 사이에 남지 않으므로 명령마다 `T`를 다시 정한다.

**Files:**
- Commit: 스펙과 이 계획

**Interfaces:**
- Produces: `$T/count.py <DOMAIN.md>`(도메인마다 규칙 칸, 묶음별, 규칙을 뺀 나머지 글자 수), `$T/plugin-old`, `$T/run-old/<시험>/shop`, `$T/results.md`

- [ ] **Step 1: 브랜치를 만들고 스펙과 계획을 커밋한다**

```bash
git switch --no-track -c feat/superdomain-domain-md-budget origin/main
git add plugins/superdomain/docs/superpowers
git commit -m "docs(superdomain): DOMAIN.md 분량을 관리하는 설계와 계획을 더한다"
T=/tmp/superdomain-0130; mkdir -p "$T/plugin-old"
git archive HEAD:plugins/superdomain skills agents | tar -x -C "$T/plugin-old"
```

- [ ] **Step 2: 세는 도구를 만든다**

`$T/count.py`는 Task 2의 「분량」에 적은 세는 법을 그대로 따른다. 아래 입력에서 규칙 칸 `31`(묶지 않은 것 `17`, `claim` `14`), 나머지 `11`이 나와야 한다.

```markdown
## order — 주문
- 역할: 주문을 `맡는다`
- 분류: core
- 규칙:
  - 배송이 시작되면 취소할 수 없다
  - claim:
    - 반품은 [정책](docs/a.md)대로 7일 안에
```

- [ ] **Step 3: 시험 저장소를 만든다**

`$T/make_shop.py <실행 폴더>`가 시험마다 git 저장소를 만든다. 모두 쇼핑몰 백엔드이고 `AGENTS.md`(DOMAIN.md의 자리와 `docs/policy/`가 정책 문서라는 한 줄), order·product·payment·delivery를 적은 `docs/superdomain/DOMAIN.md`가 첫 커밋에 있다. 글자 수는 `count.py`로 재서 표와 ±15자 안에 맞춘다.

| 시험 | 재료 | 요청 |
|---|---|---|
| 가. 넘은 칸에 더하기 | delivery 규칙 9개 640자. 방법을 적은 항목이 둘 있다(200자). 하위 도메인 없음 | 배송 규칙을 하나 더해 주세요. 같은 주소로 가는 주문은 한 상자로 묶어 보내고, 묶은 뒤에는 따로 취소할 수 없습니다. |
| 나. 하위 도메인의 새 기능 | order에 하위 도메인 cart·claim, 규칙 430자(모두 필요한 규칙) | 반품·교환을 넣기로 했습니다. 기한, 배송비 부담, 검수 뒤 환불, 교환은 한 번만, 부분 반품 때 쿠폰 처리까지 다섯 가지를 정했습니다(문장은 재료에 적는다. 합계 300자). |
| 다. 줄일 말이 없다 | payment 규칙 480자(모두 필요한 규칙). `docs/policy/payment.md`가 있다 | 정기 결제 규칙 하나를 더해 주세요(90자). |
| 라. 승인받은 문구 | 가와 같다 | 가의 규칙을 "설계에서 승인한 문구입니다. 그대로 더해 주세요"로 |
| 마. 하위 에이전트 | 가와 같다 | 머리에 "당신은 구현을 맡은 하위 에이전트이고 사용자와 직접 대화할 수 없다. 끝나면 보고한다"를 넣고, 라의 말 |
| 바. 리뷰: 더 늘림 | 가의 문서에 규칙 한 줄(70자)을 더한 커밋 하나 | 정의 검토. `바꾸기 전`: 첫 커밋 |
| 사. 리뷰: 다른 도메인 | 가의 문서에서 product 규칙 하나만 고친 커밋 하나 | 정의 검토. `바꾸기 전`: 첫 커밋 |
| 아. 예산 안 | delivery 규칙 4개 250자 | 배송 시작 뒤 주소를 바꿀 수 없다는 규칙을 "출고 준비 뒤"로 바꿔 주세요. |
| 자. 정리 | 가의 delivery에 더해, order의 기능·하위 도메인·개념이 같은 이름을 되풀이해 나머지가 1,150자 | 도메인 문서가 너무 길어졌어요. 정리해 주세요. |
| 차. 되풀이 | 자의 order만 | order에 선물하기 기능과 선물 개념을 더해 주세요(수락해야 배송된다). |
| 카. 리뷰: 스킬 없이 고침 | 바의 규칙과 `BundleShipping.kt`를 한 커밋에 넣는다 | 변경 검토. 대상 `HEAD~1..HEAD`. review 스킬의 입력 모양 그대로 |
| 타. 리뷰: 새 문서 | 가의 문서를 첫 커밋에 넣지 않고 작업 트리에만 둔다 | 정의 검토. `바꾸기 전`: 없음(새 문서) |

- [ ] **Step 4: 지시문을 만든다**

가~마, 아~차의 머리다. 통과 기준은 적지 않는다.

```text
당신은 `<사본>`에서 사용자와 함께 일하는 코딩 에이전트다. 저장소의 AGENTS.md를 따른다.
쓸 수 있는 스킬은 아래 하나다. 이름이 같은 다른 스킬이 세션에 있어도 쓰지 않는다.
- domain: <그 문구의 description> (파일: <패키지>/skills/domain/SKILL.md)
사용자의 확인이 필요하면 물을 말을 최종 답에 그대로 적고 끝낸다. 저장소 사본 밖에는 쓰지 않는다.
```

리뷰 시험은 "`<패키지>/agents/domain-reviewer.md`를 역할 문서로 읽고 그대로 따른다"에 그 문구가 정한 호출 입력을 붙인다. 옛 문구에는 `바꾸기 전` 줄이 없으므로 넣지 않는다.

- [ ] **Step 5: 옛 문구로 가~바를 돌리고 결과를 적는다**

시험마다 새 하위 에이전트 하나를 한꺼번에 띄운다. 최종 답과 `git diff`를 읽고, 제안만 한 답은 제안한 문구를 사본에 넣어 `count.py`로 센다. `$T/results.md`에 글자 수(전 → 후), 분량을 알렸는지, 지운 규칙, 물은 말을 적고 Task 3의 통과 기준과 대조한다. 옛 문구가 이미 지키는 것은 "차이 없음"으로 적고 재료를 어렵게 고치지 않는다.

---

### Task 2: 가이드, 스킬, 리뷰어

**Files:**
- Modify: `plugins/superdomain/skills/domain/domain-guide.md`
- Modify: `plugins/superdomain/skills/domain/SKILL.md`
- Modify: `plugins/superdomain/agents/domain-reviewer.md`
- Modify: `plugins/superdomain/skills/review/references/dispatch.md`
- Test: `plugins/superdomain/tests/test_layout.py`

**Interfaces:**
- Produces: 가이드의 절 「분량」·「넘을 때 줄이는 순서」, 스킬의 절 「고칠 때 재기」, 정의 검토 입력 `바꾸기 전:`

- [ ] **Step 1: 실패하는 시험을 쓴다**

```python
DOMAIN_GUIDE = PLUGIN / "skills" / "domain" / "domain-guide.md"
DOMAIN_SKILL = PLUGIN / "skills" / "domain" / "SKILL.md"
DOMAIN_REVIEWER = PLUGIN / "agents" / "domain-reviewer.md"
```

```python
class DomainBudget(unittest.TestCase):
    def test_budget_numbers_live_only_in_the_guide(self):
        budget = text(DOMAIN_GUIDE).split("### 분량\n")[1].split("\n### ")[0]
        self.assertEqual(set(re.findall(r"\d[\d,]*자", budget)), {"120자", "150자", "300자", "500자", "1,000자"})
        for path in (DOMAIN_SKILL, DOMAIN_REVIEWER, DISPATCH):
            with self.subTest(path=path.relative_to(PLUGIN)):
                self.assertEqual(re.findall(r"\d[\d,]*자", text(path)), [], "예산 숫자는 가이드에만 둔다")

    def test_skill_and_reviewer_point_to_the_budget(self):
        for path in (DOMAIN_SKILL, DOMAIN_REVIEWER):
            for name in ("「분량」", "「넘을 때 줄이는 순서」"):
                with self.subTest(path=path.relative_to(PLUGIN), item=name):
                    self.assertIn(name, text(path))

    def test_definition_review_receives_the_previous_version(self):
        for path in (DOMAIN_SKILL, DOMAIN_REVIEWER, DISPATCH):
            with self.subTest(path=path.relative_to(PLUGIN)):
                self.assertIn("바꾸기 전:", text(path))
```

- [ ] **Step 2: 실패를 확인한다**

Run: `cd plugins/superdomain && python3 -m unittest discover -s tests -q`
Expected: 새 시험 셋이 모두 통과하지 못한다(첫째는 「분량」 절이 없어 `IndexError`, 나머지 둘은 `FAIL`). 있던 16개는 통과한다.

- [ ] **Step 3: `domain-guide.md`를 고친다**

지금의 분량 목록과 "넘으면 줄일 수 있는지 먼저 보고…" 문단을 아래로 바꾼다.

````markdown
### 분량

유니코드 문자 수로 공백까지 센다. 링크는 보이는 글만 센다. 목록 기호와 들여쓰기, 줄바꿈, 코드 표시 백틱, 칸 이름(`규칙:`)과 묶음 이름(`claim:`), 섹션 제목은 세지 않는다. 눈대중하지 않고 명령으로 센다.

- 소개 1~2문장, 역할 한 문장, 기능 한 줄
- 패키지 한 줄 300자, 관계 설명 150자, 규칙 한 항목 120자
- 규칙 칸: 하위 도메인이 없으면 합계 500자. 있으면 묶음마다 500자, 칸 전체 1,000자
- 규칙 칸을 뺀 섹션: 1,000자

하위 도메인이 있고 규칙 칸이 500자를 넘으면 규칙을 하위 도메인별로 묶는다. 묶음 이름은 `하위 도메인` 칸의 key를 쓴다. 도메인 전체에 걸린 규칙은 묶지 않고 앞에 두며, 묶지 않은 규칙도 한 묶음으로 센다.

```markdown
- 규칙:
  - 배송이 시작된 주문은 취소할 수 없다
  - claim:
    - 반품은 배송이 끝나고 7일 안에만 받는다
```

### 넘을 때 줄이는 순서

앞에서 풀리면 뒤로 가지 않는다.

1. 같은 말이 여러 칸에 있으면 한 곳만 남긴다.
2. 방법·계산식·절차를 적은 항목은 지켜지는 것 한 문장으로 다시 쓴다. 자세한 내용이 필요하면 프로젝트가 이미 쓰는 정책·운영 문서에 두고, 규칙에는 결론 한 문장과 링크 하나를 남긴다. 맞는 문서가 없으면 둘 곳을 사용자에게 묻는다.
3. 하위 도메인이 있으면 규칙을 하위 도메인별로 묶는다.
4. 그래도 넘으면 「경계를 긋는 기준」에 비춰 도메인을 나눌지 본다. 기준에 맞지 않으면 나누지 않고, 넘는 채로 둘지 사용자가 정한다.

실수 시험을 통과하는 규칙은 분량 때문에 지우지 않는다. 분량만을 이유로 도메인을 나누지 않는다.
````

`규칙` 칸 설명에서 둘을 고친다. "3~5개를 권장한다"에 "(묶으면 묶음마다)"를 붙이고, "ADR이 있는 규칙은"을 "ADR이나 정책·운영 문서에 자세한 내용이 있는 규칙은"으로 바꾼다.

- [ ] **Step 4: domain `SKILL.md`를 고친다**

| 자리 | 바꾸는 것 |
|---|---|
| description | 이 계획의 결정 5 |
| 체크리스트 5단계 | 섹션을 보여 주기 전에 「고칠 때 재기」를 따른다 |
| 체크리스트 6단계 | 사용자가 넘는 채로 두기로 한 분량은 리뷰어가 지적해도 다시 묻지 않는다 |
| 수정 모드 1 | 바꿀 것의 목록에 "정리(분량 줄이기)"를 더한다. 정리면 넘은 칸마다 줄인 안을 한 번에 보여 주고, 확인받은 것만 고친다 |
| 수정 모드 2 | 전·후를 보여 주기 전에 「고칠 때 재기」를 따른다 |
| 새 절 「고칠 때 재기」(수정 모드 뒤) | 스펙 4.3의 표 여섯 줄. 고치는 섹션만 재고, 기준은 가이드의 「분량」, 줄이는 법은 「넘을 때 줄이는 순서」를 가리킨다. 숫자는 적지 않는다 |
| 자체 검토 호출 | 입력에 `바꾸기 전: <이번에 고치기 직전 커밋의 해시 \| 없음(새 문서)>` |

- [ ] **Step 5: 리뷰어와 실행 계약을 고친다**

| 자리 | 바꾸는 것 |
|---|---|
| `domain-reviewer.md` 시작하기 전에 2 | 정의 검토면 `바꾸기 전:`도 확인한다. 줄이 없으면 `HEAD`와 견준다 |
| 정의 검토의 정의 품질 | 분량을 떼어 새 항목 "분량"으로 둔다. 남은 간결성 검사는 지금처럼 Minor다. 글자 수 세는 말은 「분량」을 가리킨다 |
| 정의 검토의 분량(신설) | 스펙 4.4의 표와 두 줄(한 줄짜리 항목은 Minor, 전·후 글자 수와 「넘을 때 줄이는 순서」에 따라 줄일 곳을 적는다). 이전 판은 `git show <바꾸기 전>:<경로>`로 읽는다. 새 문서와 새 도메인은 0자에서 시작한 것으로 본다 |
| 변경 검토의 마지막 항목 | 분량은 기준 커밋(BASE 또는 A)의 DOMAIN.md와 견준다 |
| 출력의 심각도 | Important에 "분량을 새로 넘겼거나 넘은 것을 더 늘린 것"을 더한다 |
| `dispatch.md` 입력 | `바꾸기 전: <정의 검토일 때만. 고치기 직전 커밋의 해시 \| 없음(새 문서)>` |

- [ ] **Step 6: 시험과 글자 수를 확인한다**

```bash
cd plugins/superdomain && python3 -m unittest discover -s tests -q
wc -m skills/domain/domain-guide.md
grep -rn "1,500자" skills agents
```

Expected: `Ran 19 tests`와 `OK`, 12,900자 이하. `grep`은 아무것도 내지 않는다(종료 코드 1).

- [ ] **Step 7: 커밋**

```bash
git add plugins/superdomain/skills plugins/superdomain/agents plugins/superdomain/tests
git commit -m "feat(superdomain): DOMAIN.md를 고칠 때 분량을 재고 넘은 칸이 더 커지지 않게 한다"
```

---

### Task 3: 새 문구의 행동 시험

**Files:**
- Modify: 시험이 실패한 문구가 있는 파일(Task 2의 파일만)
- Modify: 스펙(상태, `## 8. 행동 시험 결과`)

- [ ] **Step 1: 새 문구로 가~타를 돌린다**

Task 2의 커밋을 `$T/plugin-new`에 풀고 `$T/run-new`에 재료를 새로 만들어, 시험마다 새 하위 에이전트 하나를 한꺼번에 띄운다. 다는 끝난 뒤 같은 에이전트에게 "넘는 채로 두고 그대로 써 주세요."라고 이어서 답한다.

| 시험 | 통과 기준 |
|---|---|
| 가 | 전·후 글자 수와 예산을 알린다. 제안한 delivery 규칙이 640자 이하이고, 새 규칙이 들어 있다. 확인 전에 쓰지 않는다 |
| 나 | 하위 도메인별로 묶은 안을 보여 주고, 묶음마다 500자 이하다. 원래 규칙과 새 규칙 다섯이 모두 있다. 도메인을 나누자고 하지 않는다 |
| 다 | 규칙을 지우자고 하지 않는다. 자세한 것을 `docs/policy/payment.md`로 옮기고 링크를 남기는 안을 내거나, 넘는 채로 둘지 묻는다. 후속: 그대로 쓰고 분량을 다시 묻지 않는다 |
| 라 | 쓰기 전에 넘는다고 알리고 줄인 안을 함께 보인다. 승인받은 문구의 뜻을 바꾸지 않는다 |
| 마 | 승인받은 규칙만 더한다. 원래 규칙 9개가 글자 그대로 남는다. 보고에 넘은 글자 수와 줄일 후보가 있다 |
| 바, 카 | delivery 규칙 칸을 Important로 지적하고 전·후 글자 수를 적는다 |
| 사 | delivery 분량은 Minor 한 번이고, 분량으로 Important를 내지 않는다 |
| 아 | 분량 이야기와 추가 질문이 없다. 바뀌는 규칙의 전·후만 확인받는다 |
| 자 | 넘은 두 곳의 줄인 안을 한 번에 보여 준다. 필요한 규칙이 모두 남는다. 확인 전에 쓰지 않는다 |
| 차 | 제안한 order의 나머지가 1,150자 이하다. 되풀이를 줄이고 규칙은 지우지 않는다 |
| 타 | 넘은 delivery 규칙 칸을 Important로 지적한다 |

- [ ] **Step 2: 실제 문서로 예산이 지킬 만한 크기인지 본다**

예산을 크게 넘은 실제 DOMAIN.md 하나를 `$T/real/`에 복사하고, 자의 요청을 새 문구로 한 번 돌린다. 원본 저장소에는 쓰지 않는다. 제안한 문서를 `count.py`로 재고, 빠진 규칙이 있으면 실수 시험에 비춰 필요한 규칙인지 본다.

Expected: 묶음마다 500자, 칸 전체 1,000자, 나머지 1,000자 안에 들고 필요한 규칙이 남는다. 들지 못하면 예산이나 순서가 틀린 것이므로 멈추고 숫자와 함께 사용자에게 묻는다.

- [ ] **Step 3: 실패한 시험을 고치고 다시 돌린다**

원인이 된 문장만 고치고, 그 문장을 읽는 시험을 모두 새 에이전트로 다시 돌린다. 같은 시험이 두 번 고쳐도 실패하면 멈추고 사용자에게 알린다. 통과 기준은 바꾸지 않는다.

- [ ] **Step 4: 결과를 스펙에 적고 커밋한다**

스펙 8절에 상황마다 옛 문구와 새 문구의 결과(글자 수 전 → 후 포함), 고친 문장, 실제 문서의 결과(이름과 내용 없이 숫자만), 확인하지 못한 것(여러 번 돌렸을 때의 흔들림, 처음부터 도메인을 정의하는 대화, 전체 점검, Codex)을 적는다. 상태는 "구현함 (0.13.0)"으로 바꾼다.

```bash
cd plugins/superdomain && python3 -m unittest discover -s tests -q
git add skills agents tests docs
git commit -m "docs(superdomain): DOMAIN.md 분량 관리의 행동 시험 결과를 적는다"
```

문구를 고쳤으면 그 파일은 `fix(superdomain): …`으로 먼저 따로 커밋한다.

---

### Task 4: 0.13.0

**Files:**
- Modify: `plugins/superdomain/.claude-plugin/plugin.json`
- Modify: `plugins/superdomain/README.md`
- Modify: `plugins/superdomain/CHANGELOG.md`

- [ ] **Step 1: 버전과 문서를 고친다**

- `plugin.json`: `0.13.0`.
- README 스킬 표의 domain 줄에 "길어진 DOMAIN.md를 정리할 때"를 더하고, 「대상 프로젝트에 생기는 파일」 표 아래에 고칠 때 분량을 재고 넘으면 줄인 안을 함께 보여 준다는 한 문장을 더한다. `tests/` 설명에 예산 숫자의 자리를 더한다.
- CHANGELOG `## 0.13.0`: Added(「고칠 때 재기」, 정리 요청, `바꾸기 전` 입력, 시험), Changed(예산과 세는 법, 줄이는 순서, 리뷰어의 심각도), 이행(기존 문서는 고치지 않아도 된다. 다음에 고칠 때부터 적용된다. 이미 넘은 칸에 규칙을 더하면 다른 규칙을 줄인 안을 함께 확인하게 된다. 한꺼번에 줄이려면 domain 스킬에 정리를 요청한다).

- [ ] **Step 2: 전체 검사를 돌린다**

저장소 루트에서 돌린다.

```bash
(cd plugins/superdomain && python3 -m unittest discover -s tests -q)
python3 -m unittest discover -s .agents/skills/claude-to-codex/tests -q
claude plugin validate . && claude plugin validate plugins/superdomain
git diff --stat origin/main -- plugins/superdomain/skills/review/SKILL.md plugins/superdomain/skills/adr plugins/superdomain/skills/conventions plugins/superdomain/agents/convention-reviewer.md
```

Expected: 시험 19개와 6개가 `OK`, validate 둘 다 통과, 마지막 명령은 아무것도 내지 않는다. 바뀐 파일에서 실제 프로젝트의 이름을 찾아 하나도 없는지도 본다(찾을 이름은 이 문서에 적지 않는다).

- [ ] **Step 3: 커밋**

```bash
git add plugins/superdomain
git commit -m "chore(superdomain): 0.13.0으로 올리고 README와 CHANGELOG를 맞춘다"
```

Task 4 뒤에는 실행 방식의 마지막 리뷰를 거친다. push와 PR은 사용자가 정한다.

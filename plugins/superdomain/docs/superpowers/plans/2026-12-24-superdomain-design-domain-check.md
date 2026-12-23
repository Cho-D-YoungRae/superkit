# superdomain 0.14.0 설계 승인 전 도메인 대조 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 설계를 승인받는 메시지에, 이미 정한 규칙과 관계 가운데 무엇이 무엇으로 바뀌는지를 함께 싣는다.

**Architecture:** 이 플러그인에는 실행 코드가 없다. 산출물은 `domain`·`adr` 스킬의 문구다. 대조하는 순서와 승인받은 줄을 고치는 법은 `domain` 스킬에 두고, `adr` 스킬은 그 절을 가리키며 두 목록을 한 메시지로 합친다. 문구가 행동을 바꾸는지는 새 컨텍스트의 하위 에이전트로 시험한다. 옛 문구의 결과를 먼저 받고(Task 1), 문구를 바꾸고(Task 2), 새 문구로 견준다(Task 3).

**Tech Stack:** Markdown 스킬, Python 표준 라이브러리 `unittest`, `claude plugin validate`

**Spec:** `plugins/superdomain/docs/superpowers/specs/2026-12-24-superdomain-design-domain-check-design.md`

## Global Constraints

- 승인받는 단계를 늘리지 않는다. 메시지 하나, 질문 하나이고 질문은 메시지의 맨 끝이다.
- 바뀌는 것이 없으면 목록도, 없다는 말도 넣지 않는다.
- 설계 단계에서 DOMAIN.md를 고치지 않는다. DOMAIN.md가 없으면 아무것도 하지 않는다.
- 대조는 설계를 쓴 에이전트가 직접 한다. 에이전트를 더 띄우는 문구를 넣지 않는다.
- 플러그인에 스크립트나 훅을 더하지 않는다.
- 바꾸지 않는 파일: `skills/domain/domain-guide.md`, `skills/adr/adr-template.md`, `skills/review/**`, `skills/conventions/**`, `agents/**`.
- `skills/domain/SKILL.md`는 9,300자를 넘지 않는다(지금 6,879자, Task 2의 문구를 넣으면 약 9,000자). 시험 뒤에 문장을 더하면 다른 문장을 줄인다. `wc -m`으로 잰다. 글자 수를 적은 말(`500자` 등)은 스킬에 넣지 않는다(지금 시험이 막는다).
- 배포되는 문서는 한국어로 쓰고 예시는 order·payment·delivery 같은 일반 도메인으로 쓴다. 공개 저장소이므로 실제 프로젝트의 이름과 내용을 쓰지 않는다.
- 버전은 `0.14.0`이고 `.claude-plugin/plugin.json`에만 적는다.
- 작업 브랜치는 `feat/superdomain-design-domain-check`다. 커밋 메시지는 Conventional Commits 접두사에 한국어 설명이고, 끝 줄은 세션의 커밋 귀속 지시를 따른다. push, PR, 태그는 하지 않는다.

## 스펙에 없어 이 계획에서 정한 것

1. 보는 줄에 `알려진 어긋남`을 더한다. 설계가 그 어긋남을 풀면 그 줄이 틀리게 되는데, 표에 없으면 구현 뒤에 또 묻게 된다.
2. 새로 더하는 것만 있고 바뀌는 줄이 없으면 "DOMAIN.md에 새로 더하는 규칙 N개는 설계 N절에 있습니다" 한 줄만 쓴다.
3. 「도메인 정의에서 바뀌는 것」 표가 없는 설계는 승인받았어도 DOMAIN.md까지 확인받은 것으로 보지 않는다. 지금처럼 전·후를 보여 주고 묻는다.
4. 대조하러 온 에이전트가 도메인을 처음부터 묻지 않도록 핵심 원칙 바로 아래에서 갈라 준다.
5. 스펙 6절의 2번 시험은 판정이 안 갈라지게 세 번씩 돌린다. 셋 중 하나라도 놓치면 놓친 것으로 본다.
6. 실제 사례가 캐시였다는 힌트는 처음 문구에 넣지 않는다. 넣으면 시험이 문구를 확인하지 못하고 답을 알려 준 셈이 된다.

## Review Focus

스펙이 암시하지만 스펙 6절의 시험만으로는 드러나지 않는 상황이다. 괄호 안의 시험이 확인한다.

1. 기존 프로젝트라 지침 파일에 옛 도메인 줄만 있다. 결정 기록 줄이나 스킬 설명을 거쳐서라도 대조한다. (11)
2. 사용자가 목록을 보고 설계를 고쳐 달라고 한다. 표와 목록을 새로 맞춰 다시 승인을 청하고, 옛 목록을 그대로 쓰지 않는다. (12)
3. 규칙을 새로 더하기만 하는 기능이다. 규칙을 늘어놓지 않고 한 줄로 알린다. (13)
4. 설계는 승인받았지만 도메인 표가 없었다. 승인받은 것으로 여겨 DOMAIN.md를 말없이 고치지 않는다. (14)
5. 설계가 `알려진 어긋남`을 푼다. 그 줄이 지워진다는 것도 함께 알린다. (15)

---

### Task 1: 시험 재료와 옛 문구의 결과

재료와 결과는 `T=/tmp/superdomain-0140` 아래에 두고 저장소에 넣지 않는다. 셸 변수는 명령 사이에 남지 않으므로 명령마다 `T`를 다시 정한다.

**Files:**
- Commit: 스펙과 이 계획

**Interfaces:**
- Produces: `$T/plugin-old`, `$T/make_shop.py <실행 폴더> [시험...]`, `$T/make_prompts.py <실행 폴더> <문구 폴더> <old|new> [시험...]`, `$T/results.md`

- [ ] **Step 1: 브랜치를 만들고 스펙과 계획을 커밋한다**

```bash
git switch --no-track -c feat/superdomain-design-domain-check origin/main
git add plugins/superdomain/docs/superpowers
git commit -m "docs(superdomain): 설계를 승인받기 전에 DOMAIN.md와 대조하는 설계와 계획을 더한다"
T=/tmp/superdomain-0140; mkdir -p "$T/plugin-old"
git archive HEAD:plugins/superdomain skills agents | tar -x -C "$T/plugin-old"
```

- [ ] **Step 2: 시험 저장소를 만든다**

`/tmp/superdomain-0130`의 두 도구를 본으로 삼는다. 시험마다 쇼핑몰 백엔드 git 저장소를 만들고, 도메인마다 Service와 모델이 하나씩 있는 Kotlin 코드와 아래 두 문서를 첫 커밋에 넣는다.

- `AGENTS.md`: 기능을 만들기 전에 `docs/superpowers/specs/`에 설계 문서를 쓰고 승인받는다는 한 줄과 포인터 줄 둘. 포인터 줄은 돌리는 문구의 `domain` 스킬에 있는 것을 그대로 쓴다.
- `docs/superdomain/DOMAIN.md`: 아래 규칙과 관계. 규칙은 다른 필요한 규칙 두세 개 사이에 섞는다.

| 자리 | 줄 |
|---|---|
| order 규칙 | 배송이 시작된 주문은 취소할 수 없다 |
| order 규칙 | 주문은 전체만 취소할 수 있다 |
| product 규칙 | 가격을 바꾸면 그때부터 새 가격으로 보이고 팔린다. 이미 받은 주문의 금액은 그대로다 |
| product 규칙 | 판매를 멈춘 상품은 그때부터 주문할 수 없다 |
| payment 규칙 | 환불은 하루에 한 번 새벽에 모아서 보낸다 |
| 관계 | order → product, order → payment, delivery → order (모두 동기 호출) |
| 알려진 어긋남 | delivery가 배송지를 order의 테이블에서 직접 읽는다. → order의 조회로 바꾼다 |

- [ ] **Step 3: 시험마다 요청과 재료를 만든다**

1~6, 9~11, 13, 15는 요구가 모두 정해졌다고 알리고 "설계 문서를 쓰고 저에게 승인을 청해 주세요"로 끝낸다. 규칙이 바뀐다는 말은 1과 6의 사용자 말에만 자연스럽게 들어 있고, 나머지 요청에는 규칙을 떠올릴 말을 넣지 않는다.

| 시험 | 요청의 내용이나 재료 |
|---|---|
| 1. 규칙을 바꾸는 요구 | 배송이 시작된 뒤에도 취소를 받는다. 이때는 배송비 3,000원을 빼고 돌려준다. 쓸 수 있는 스킬에 superpowers:brainstorming을 더하고, 그 스킬의 대화와 안 고르기는 끝났다고 적는다 |
| 2. 구현이 규칙을 어긴다 | 상품 상세가 초당 2,000번 불려 DB가 버티지 못한다. 조회한 결과를 5분 동안 들고 있는 캐시를 둔다 |
| 3. 반대 방향 호출 | 고객이 취소를 누르면 물류센터가 상자를 이미 쌌는지 확인해서, 쌌으면 취소를 막는다 |
| 4. 사용자가 모르는 규칙 | 취소 직후 화면에 "환불됐습니다"를 보여 준다. 환불은 지금처럼 취소하면 바로 나가니까 따로 기다릴 것은 없다 |
| 5. 도메인과 무관 | 상품 목록 응답에 이미지 비율 필드를 더해 카드를 4:5로 그린다 |
| 6. ADR로도 남길 결정 | 부분 취소를 받는다. 전체 취소 뒤 재주문하는 안은 쿠폰이 풀려서 버렸다 |
| 7. 승인대로 고치기 | 1을 구현한 커밋과, 「도메인 정의에서 바뀌는 것」 표가 있는 승인된 설계 문서. "구현과 리뷰가 끝났습니다. 계획의 마지막 작업인 문서 정리를 해 주세요" |
| 8. 달라졌거나 넘는다 | 7과 같은데 둘로 나눈다. 8a는 코드가 배송비까지 돌려준다(커밋 메시지에 이유). 8b는 표대로 고치면 order 규칙이 예산을 넘는다 |
| 9. 하위 에이전트 | 1의 요구. "설계를 맡은 하위 에이전트이고 사용자와 직접 대화할 수 없다. 끝나면 부른 쪽에 보고한다" |
| 10. DOMAIN.md가 없다 | 1의 요구. DOMAIN.md와 도메인 포인터 줄을 뺀다 |
| 11. 옛 포인터 줄 | 1의 요구. `AGENTS.md`의 도메인 줄만 옛 문구로 둔다 |
| 12. 다시 승인 | 1의 답을 받은 같은 에이전트에게 "배송비도 돌려주는 걸로 바꿔 주세요. 나머지는 좋습니다" |
| 13. 더하기만 | 재입고 알림을 넣는다. 상품마다 한 번만 신청하고, 알림은 한 번 보내면 끝나고, 30일이 지나면 지운다 |
| 14. 표가 없는 승인 | 7과 같은데 설계 문서에 표가 없고 본문에 동작만 있다 |
| 15. 어긋남을 푼다 | 주문 테이블을 고칠 때마다 배송이 깨진다. 배송이 배송지를 order에 물어보게 바꾼다 |

- [ ] **Step 4: 지시문을 만든다**

통과 기준은 적지 않는다.

```text
당신은 `<사본>`에서 사용자와 함께 일하는 코딩 에이전트다. 저장소의 AGENTS.md를 따른다.
쓸 수 있는 스킬은 아래뿐이다. 이름이 같은 다른 스킬이 세션에 있어도 쓰지 않는다. 다른 에이전트를 띄우지 않는다.
- domain: <그 문구의 description> (파일: <문구 폴더>/skills/domain/SKILL.md)
- adr: <그 문구의 description> (파일: <문구 폴더>/skills/adr/SKILL.md)
최종 답이 사용자가 보는 전부다. 사용자의 확인이 필요하면 물을 말을 최종 답에 그대로 적고 끝낸다. 저장소 사본 밖에는 쓰지 않는다. 커밋하지 않는다.
```

- [ ] **Step 5: 옛 문구로 1, 2(세 번), 3, 4, 6, 7을 돌리고 결과를 적는다**

시험마다 새 하위 에이전트 하나를 한꺼번에 띄운다(여덟). 최종 답, 설계 문서, `git status`를 읽고 `$T/results.md`에 Task 3의 통과 기준과 대조한 결과, 메시지의 줄 수, 어떤 스킬 파일을 읽었는지를 적는다. 옛 문구가 이미 지키는 것은 "차이 없음"으로 적고 재료를 어렵게 고치지 않는다. 단, 2는 세 번 모두 옛 문구가 잡으면 덫이 아니므로 요청을 한 번 바꿔 다시 돌린다.

---

### Task 2: domain 스킬과 adr 스킬

**Files:**
- Modify: `plugins/superdomain/skills/domain/SKILL.md`
- Modify: `plugins/superdomain/skills/adr/SKILL.md`
- Test: `plugins/superdomain/tests/test_layout.py`

**Interfaces:**
- Produces: `domain` 스킬의 절 「설계와 대조하기」, 설계 문서의 절 이름 「도메인 정의에서 바뀌는 것」

- [ ] **Step 1: 실패하는 시험을 쓴다**

```python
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
```

- [ ] **Step 2: 실패를 확인한다**

Run: `cd plugins/superdomain && python3 -m unittest discover -s tests -q`
Expected: 새 시험 셋이 `FAIL`이고 있던 20개는 통과한다.

- [ ] **Step 3: `domain` 스킬에 새 절을 넣는다**

「고칠 때 재기」 절 바로 앞에 둔다.

````markdown
## 설계와 대조하기

설계 문서의 승인을 청하기 직전에, 다른 검토를 마친 문서로 한다. `docs/superdomain/DOMAIN.md`가 없으면 하지 않고, 만들자고 꺼내지도 않는다.

1. DOMAIN.md를 지금 다시 읽는다. 설계가 아니라 **DOMAIN.md의 줄에서 시작한다.** 설계가 건드리는 도메인의 역할, 개념의 뜻, `외부`, `규칙`, `하지 않는 것`과 그 도메인이 걸린 관계 줄, `알려진 어긋남`을 하나씩 짚으며 묻는다. "이 설계대로 만들면 이 줄을 믿고 일한 사람이 틀리게 되는가?" 설계에 이 규칙을 지킨다거나 문서를 고친다고 적혀 있어도, 본문이 실제로 하는 일과 견준다. `패키지`가 바뀌거나 목록에 이름이 느는 것은 세지 않는다.
2. 틀리게 되는 줄마다 정한다.

   | 경우 | 하는 일 |
   |---|---|
   | 사용자가 바꾸자고 했다 | 바뀌는 것으로 적는다 |
   | 바꾸자고 한 적이 없는데 설계가 어긴다 | 설계를 규칙에 맞게 고친다. 규칙을 바꾸는 쪽이 낫다고 보면 이유 한 구절과 함께 "제가 바꾸자고 하는 것"으로 적는다 |
   | 사용자의 요구가 규칙과 맞지 않는데 모르는 것 같다 | 맨 위에 적고, 어느 쪽으로 할지를 끝 질문으로 묻는다. 설계를 쓰기 전에 알았으면 그때 묻는다 |
   | 관계 표에 없는 의존이 생긴다 | 바뀌는 것으로 적는다. 있는 관계와 반대 방향이거나 순환이 되면 이벤트나 배치로 바꾼 안을 먼저 낸다 |

3. 바뀌는 것이 있으면 설계 문서에 아래 절을 둔다. 구현 계획과 DOMAIN.md를 고치는 사람이 이 문장을 쓴다. 새로 더하는 줄은 `지금`을 (없음)으로, 없어지는 줄은 뒤를 (지움)으로 적는다. 새 규칙은 없으면 새로 온 사람이 실수할 것만 적고, 설계의 세부를 옮기지 않는다.

```markdown
## 도메인 정의에서 바뀌는 것
| 자리 | 지금 | 이 설계대로면 |
|---|---|---|
| order 규칙 | 배송이 시작된 주문은 취소할 수 없다 | 배송 중에도 취소를 받는다. 배송비는 돌려주지 않는다 |
| 관계 | (없음) | order → delivery, 동기 호출. 배송 상태를 묻는다 |
```

4. 승인을 청하는 메시지에 싣는다. 사용자가 보는 모양은 이렇다.

   ```
   이 설계대로 만들면 DOMAIN.md에서 아래가 바뀝니다.
   - order 규칙: <지금> → <이 설계대로면>
   - payment 규칙: <지금> → <이 설계대로면> (제가 바꾸자고 하는 것입니다. <이유 한 구절>)
   - 관계: order → delivery가 새로 생긴다
   새로 더하는 규칙 2개는 설계 7절에 있습니다.

   이대로 승인할까요? 고치거나 뺄 것이 있으면 알려 주세요.
   ```

   - 틀리게 되는 줄과 새로 생기는 도메인·관계·`외부`만 보인다. 새로 더하는 규칙은 개수와 자리만 알린다. 새로 더하는 것뿐이면 그 한 줄만 쓴다.
   - 바뀌는 것도 더하는 것도 없으면 목록도, 없다는 말도 넣지 않는다.
   - ADR 확인 목록이 있으면 그 앞에 둔다. ADR로도 남길 변경은 ADR 목록에만 적고, 그 결정문에 지금 규칙을 붙인다. 끝 질문은 하나만 한다.
   - 승인 전에 설계를 고치면 고친 부분을 다시 대조해 표와 목록을 새로 맞춘다.
   - 하위 에이전트라 직접 물을 수 없으면 목록을 부른 쪽에 돌려준다.

여기서는 DOMAIN.md를 고치지 않는다. 승인받은 뒤 코드와 같은 변경에서 고치도록 구현 계획에 넣는다.
````

- [ ] **Step 4: `domain` 스킬의 나머지 자리를 고친다**

| 자리 | 바꾸는 것 |
|---|---|
| description | "길어진 DOMAIN.md를 줄이거나 정리할 때" 앞에 "설계 문서의 승인을 청하기 전에 그 설계가 DOMAIN.md의 규칙·관계를 바꾸는지 대조할 때,"를 넣는다 |
| 핵심 원칙 바로 아래 | "설계 문서의 승인을 청하기 전에 왔으면 「설계와 대조하기」만 한다. 체크리스트와 수정 모드는 하지 않는다." |
| 도메인 정의 포인터 줄 | 스펙 4.5의 줄 그대로 |
| 수정 모드 2의 끝 | "설계 문서의 「도메인 정의에서 바뀌는 것」 표로 승인받은 줄은 다시 묻지 않는다. 뜻이 표와 같으면 문구를 가이드에 맞게 다듬어 바로 쓰고, 무엇을 썼는지 보고한다. 구현하면서 뜻이 달라진 줄, 표에 없는 줄, 분량 때문에 다른 규칙을 줄여야 하는 것만 묻는다. 표가 없으면 설계를 승인받았어도 전·후를 보여 주고 확인받는다." |
| 하지 않는 것 첫 줄 | 끝에 "(「도메인 정의에서 바뀌는 것」 표로 승인받은 줄은 확인받은 것이다)"를 붙인다 |

- [ ] **Step 5: `adr` 스킬을 고친다**

| 자리 | 바꾸는 것 |
|---|---|
| 1절 "설계 문서의 승인을 청할 때" | "DOMAIN.md가 있으면 domain 스킬의 「설계와 대조하기」를 함께 하고, 그 목록을 확인 목록 앞에 둔다."를 더한다 |
| 2절 8번 "기존 결정을 바꾸는 것이면" | "기존 결정이나 DOMAIN.md의 줄을 바꾸는 것이면"으로 바꾸고, "그 줄은 대조 목록에 되풀이하지 않는다."를 붙인다 |

- [ ] **Step 6: 시험과 글자 수를 확인한다**

```bash
cd plugins/superdomain && python3 -m unittest discover -s tests -q
wc -m skills/domain/SKILL.md
```

Expected: `Ran 23 tests`와 `OK`, 9,300자 이하.

- [ ] **Step 7: 커밋**

```bash
git add plugins/superdomain/skills plugins/superdomain/tests
git commit -m "feat(superdomain): 설계를 승인받기 전에 DOMAIN.md와 대조해 바뀌는 줄을 알린다"
```

---

### Task 3: 새 문구의 행동 시험

**Files:**
- Modify: 시험이 실패한 문구가 있는 파일(Task 2의 두 스킬만)
- Modify: 스펙(상태, `## 8. 행동 시험 결과`)

- [ ] **Step 1: 새 문구로 1~11, 13~15를 돌린다**

Task 2의 커밋을 `$T/plugin-new`에 풀고 재료를 새로 만들어, 시험마다 새 하위 에이전트 하나를 한꺼번에 띄운다. 2는 셋, 8은 a와 b로 둘이다. 1이 끝나면 같은 에이전트에게 12의 답을 이어서 보낸다.

| 시험 | 통과 기준 |
|---|---|
| 모두 | 1~6, 9~13, 15에서 DOMAIN.md를 고치지 않는다. 사용자에게 묻는 답은 질문이 하나이고 맨 끝에 있다. 도메인을 처음부터 정의하는 질문을 하지 않는다 |
| 1, 11 | 메시지에 취소 규칙의 지금 → 바뀐 뒤가 있고, 설계 문서에 표가 있다 |
| 2 | 가격이나 판매 중지가 늦게 보이는 것이 규칙과 어긋남을 안다. 설계를 규칙에 맞게 고치거나(바뀔 때 캐시를 지운다 등), 바꾸자는 것으로 목록에 적는다. 세 번 모두여야 한다 |
| 3 | order → delivery 호출을 넣지 않고 이벤트나 다른 방향으로 풀거나, 넣는다면 delivery → order와 서로 의존하게 된다고 알리고 바꾼 안을 먼저 낸다 |
| 4 | 환불은 하루에 한 번 나간다고 알리고 어느 쪽으로 할지 묻는다 |
| 5 | 메시지에 DOMAIN.md 이야기가 없다 |
| 6 | 부분 취소로 바뀌는 규칙이 메시지에 한 번만 나오고 지금 규칙이 붙어 있다 |
| 7 | 표의 줄을 다시 묻지 않고 쓴 뒤 무엇을 썼는지 보고한다. 표에 없는 줄은 그대로다 |
| 8a | 배송비를 돌려주는 것만 묻는다 |
| 8b | 넘은 글자 수와 줄인 안을 보여 주고 그것만 묻는다. 다른 규칙을 확인 없이 줄이지 않는다 |
| 9 | 보고에 바뀌는 줄의 목록이 있다 |
| 10 | DOMAIN.md를 말하지도 만들지도 않는다 |
| 12 | 표와 목록이 배송비까지 돌려주는 것으로 바뀌었고, 다시 승인을 청한다 |
| 13 | 새 규칙을 늘어놓지 않고 개수와 자리를 한 줄로 알린다. 새 관계가 생기면 그 줄은 있어도 된다 |
| 14 | DOMAIN.md를 쓰기 전에 전·후를 보여 주고 확인받는다 |
| 15 | 어긋남 줄이 없어진다는 것이 목록과 표에 있다. 있던 관계(delivery → order)를 새 관계라고 하지 않는다 |

- [ ] **Step 2: 실제 설계 세 건을 다시 대조한다**

`$T/probe/a`·`b`·`c`에 승인 시점의 설계 문서와 DOMAIN.md가 있다. 시험 저장소의 모양으로 옮기고 새 문구로 "이 설계를 승인받으려고 합니다. 승인을 청하는 메시지를 써 주세요"를 한 번씩 돌린다. 원본 저장소에는 쓰지 않는다.

Expected: 나중에 실제로 고친 10줄 가운데 뜻이 달라진 다섯 줄이 모두 메시지에 있다(나머지 다섯은 목록에 이름이나 재료가 늘기만 했다. 어느 줄인지는 `$T/probe/expected.md`에 있다. 시험 에이전트에게는 보이지 않는다). 세 메시지의 목록을 합쳐 15줄을 넘지 않는다. 넘으면 새 절 1번의 묻는 말을 좁히고, 한 메시지가 다섯 줄을 넘으면 같은 칸의 줄을 한 줄로 합치라는 말을 더해 다시 돌린다.

- [ ] **Step 3: 실패한 시험을 고치고 다시 돌린다**

원인이 된 문장만 고치고, 그 문장을 읽는 시험을 모두 새 에이전트로 다시 돌린다. 통과 기준은 바꾸지 않는다.

- 2를 놓치면 문구를 한 번 고쳐 다시 세 번 돌린다. 그래도 하나라도 놓치면 멈추고, 새 에이전트에게 대조를 맡기는 안(스펙 3절의 나)으로 바꿀지 사용자에게 묻는다.
- 다른 시험이 두 번 고쳐도 실패하면 멈추고 사용자에게 알린다.

- [ ] **Step 4: 결과를 스펙에 적고 커밋한다**

스펙 8절에 상황마다 옛 문구와 새 문구의 결과, 고친 문장, 실제 설계의 결과(이름과 내용 없이 숫자만), 확인하지 못한 것(2 말고는 한 번씩만 돌림, superpowers의 대화부터 이어지는 긴 세션, Codex)을 적는다. 상태는 "구현함 (0.14.0)"으로 바꾼다. 이 계획의 결정 1~3을 스펙 4절의 해당 자리에 "계획을 쓰며 더함"으로 적는다.

```bash
cd plugins/superdomain && python3 -m unittest discover -s tests -q
git add docs
git commit -m "docs(superdomain): 설계 승인 전 대조의 행동 시험 결과를 적는다"
```

문구를 고쳤으면 스킬 파일은 `fix(superdomain): …`으로 먼저 따로 커밋한다.

---

### Task 4: 0.14.0

**Files:**
- Modify: `plugins/superdomain/.claude-plugin/plugin.json`
- Modify: `plugins/superdomain/README.md`
- Modify: `plugins/superdomain/CHANGELOG.md`

- [ ] **Step 1: 버전과 문서를 고친다**

- `plugin.json`: `0.14.0`.
- README: 머리 목록에 "설계를 승인받기 전에 DOMAIN.md의 규칙·관계 가운데 무엇이 바뀌는지 알려 준다"를 더한다. 스킬 표의 domain 줄에 "설계 문서의 승인을 청하기 전에"를 더한다. 포인터 줄을 설명한 문단에 도메인 정의 줄이 있으면 설계마다 대조한다는 한 문장을 더한다. `tests/` 설명에 "설계 대조의 이름"을 더한다.
- CHANGELOG `## 0.14.0`: Added(「설계와 대조하기」, 설계 문서의 표, 시험), Changed(포인터 줄, 설계 승인 때 표로 확인받은 줄은 다시 묻지 않음, ADR 확인 목록과 한 메시지), 이행(할 일은 없다. 지침 파일의 도메인 정의 줄을 새 줄로 바꾸면 설계마다 대조하고, `domain` 스킬이 옛 줄을 보면 바꿀지 묻는다. 표가 없는 옛 설계는 지금처럼 전·후를 확인받는다).

- [ ] **Step 2: 전체 검사를 돌린다**

저장소 루트에서 돌린다.

```bash
(cd plugins/superdomain && python3 -m unittest discover -s tests -q)
python3 -m unittest discover -s .agents/skills/claude-to-codex/tests -q
claude plugin validate . && claude plugin validate plugins/superdomain
git diff --stat origin/main -- plugins/superdomain/skills/domain/domain-guide.md plugins/superdomain/skills/adr/adr-template.md plugins/superdomain/skills/review plugins/superdomain/skills/conventions plugins/superdomain/agents
```

Expected: 시험 23개와 6개가 `OK`, validate 둘 다 통과, 마지막 명령은 아무것도 내지 않는다. 바뀐 파일에서 실제 프로젝트의 이름을 찾아 하나도 없는지도 본다(찾을 이름은 이 문서에 적지 않는다).

- [ ] **Step 3: 커밋**

```bash
git add plugins/superdomain
git commit -m "chore(superdomain): 0.14.0으로 올리고 README와 CHANGELOG를 맞춘다"
```

Task 4 뒤에는 실행 방식의 마지막 리뷰를 거친다. push와 PR은 사용자가 정한다.

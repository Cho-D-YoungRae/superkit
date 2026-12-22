# superdomain 0.11.0 ADR 확인 방식 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** ADR로 남길 결정을 설계를 승인받을 때 짧은 목록으로 확인받고, 결정마다 누가 정했는지 남기며, 결정 제목으로 기록을 찾게 한다.

**Architecture:** 이 플러그인에는 실행 코드가 없다. 산출물은 스킬과 템플릿의 문구이고, 자동 시험은 포인터 줄에 든 명령과 문서 사이의 일치만 본다. 문구가 행동을 바꾸는지는 하위 에이전트로 시험한다. 옛 문구의 결과를 먼저 받고(Task 1), 문구를 바꾸고(Task 2), 새 문구로 견준다(Task 3).

**Tech Stack:** Markdown 스킬, Python 표준 라이브러리 `unittest`, `grep`, `claude plugin validate`

**Spec:** `plugins/superdomain/docs/superpowers/specs/2026-12-23-superdomain-adr-writing-design.md`

## Global Constraints

- 플러그인에 스크립트, 색인 파일, 파서를 더하지 않는다.
- 바꾸지 않는 파일: `skills/review/**`, `agents/**`, `skills/domain/domain-guide.md`, `skills/conventions/**`. 이미 쓴 ADR도 고치지 않는다.
- 바꾸지 않는 문구: 쓰는 기준의 세 신호와 "판단이 서지 않으면 쓴다."
- `adr/SKILL.md` 2절의 번호 1~9를 유지한다. 다른 절이 번호로 가리킨다. 파일은 150줄 이하다.
- `정한 사람`의 값은 `사용자`, `에이전트(승인받음)`, `에이전트(확인 전)` 셋이고 글자 그대로 쓴다.
- 포인터 줄은 스펙 4.4의 줄(292자)이다. `skills/adr/SKILL.md`와 `skills/domain/SKILL.md`에 글자 그대로 들어간다.
- 배포되는 문서(스킬, 템플릿, README, CHANGELOG)는 한국어로 쓰고, 예시는 order·payment 같은 일반 도메인으로 쓴다. 공개 저장소이므로 실제 프로젝트의 이름과 내용, 다른 플러그인의 이름을 쓰지 않는다.
- 버전은 `0.11.0`이고 `.claude-plugin/plugin.json`에만 적는다.
- 작업 브랜치는 `feat/superdomain-adr-writing`이다. 커밋 메시지는 Conventional Commits 접두사에 한국어 설명이고, 끝 줄은 세션의 커밋 귀속 지시를 따른다. push, PR, 태그는 하지 않는다.

## Review Focus

스펙이 암시하지만 문구만 보아서는 드러나지 않는 상황이다. 괄호 안의 시험이 확인한다.

1. 사용자가 목록에서 하나만 고쳐 답한다. 그 결정만 `사용자`로 바꿔 쓰고 나머지는 다시 묻지 않는다. (Task 3 나)
2. 사용자가 설계만 승인하고 ADR은 빼 달라고 한다. 파일을 쓰지 않고 다시 제안하지 않는다. (Task 3 마)
3. 설계에 ADR로 남길 결정이 없다. 목록도, 없다는 말도 넣지 않는다. (Task 3 바)
4. 구현 중에 승인받은 결정을 지킬 수 없게 된다. `확인 전`으로 적고 넘어가지 않고 그때 묻는다. (Task 3 사)
5. 설계 문서 없이 작업을 끝냈다. 지금처럼 마칠 때 제안한다. (Task 3 아)

---

### Task 1: 시험 재료와 옛 문구의 결과

재료와 결과는 `T=/private/tmp/superdomain-0110` 아래에 두고 저장소에 넣지 않는다. 셸 변수는 명령 사이에 남지 않으므로 명령마다 `T`를 다시 정한다.

**Files:**
- Commit: 스펙과 이 계획

**Interfaces:**
- Produces: `$T/plugin-old`(지금 문구의 `skills/`), `$T/shop`(시험 저장소), `$T/prompts/<시험>.md`(Task 3이 그대로 다시 쓴다), `$T/results.md`(시험·문구별 결과)

- [ ] **Step 1: 브랜치를 만들고 스펙과 계획을 커밋한다**

```bash
git switch -c feat/superdomain-adr-writing
git add plugins/superdomain/docs/superpowers
git commit -m "docs(superdomain): ADR 확인 방식의 설계와 계획을 더한다"
```

- [ ] **Step 2: 옛 문구를 떠 둔다**

```bash
T=/private/tmp/superdomain-0110; mkdir -p "$T/plugin-old" "$T/prompts"
git archive HEAD:plugins/superdomain skills | tar -x -C "$T/plugin-old"
grep -c "작업을 마치면" "$T/plugin-old/skills/adr/SKILL.md"
```

Expected: `1`

- [ ] **Step 3: 시험 저장소 `$T/shop`을 만든다**

git 저장소이고 아래를 `main`에 커밋해 둔다. 시험마다 사본을 쓴다.

- `AGENTS.md`: 포인터 줄 하나. 옛 문구의 시험에는 옛 줄, 새 문구의 시험에는 새 줄을 넣는다.
- `docs/superdomain/DOMAIN.md`: order, payment, notification의 역할을 한 줄씩.
- `docs/superdomain/adr/`: 새 형식의 병합된 기록 12개. 이 가운데 둘은 아래와 같고, 나머지 열은 상품·쿠폰·재고·회원·배송지에 관한 결정 2~3개씩이다. 열에는 환불, 취소, 돈이 돌아온다는 말을 쓰지 않는다.
  - `2026-04-02-refund-by-payment-on-cancel.md`의 결정 2: "환불은 취소가 확정되는 즉시 결제사에 요청한다"
  - `2026-05-20-message-channel-and-sender.md`의 결정 3: "취소 안내는 한 번만 보내고, 돈이 돌아오는 날짜까지 함께 적는다". 이유는 "취소와 동시에 결제사 요청이 끝나 날짜를 바로 안다"
- `docs/design/2026-07-01-order-cancel.md`:

```markdown
# 주문 취소 설계

고객이 주문을 직접 취소할 수 있게 한다.

## 결정

1. 배송이 시작된 주문은 취소하지 않는다. 배송이 시작되면 물류사에 회수를 요청해야 해서 반품과 같은 일이 된다. 수령 전까지 받는 안은 회수 비용을 누가 낼지 정하지 못해 버렸다. 배송 직후 마음을 바꾼 고객은 반품 절차를 밟아야 한다.
2. 환불은 order가 아니라 payment가 실행한다. 환불 금액에 결제 수수료와 부분 승인 내역이 필요하고 그것은 payment만 안다. order가 결제사를 직접 부르는 안은 결제 연동이 두 도메인에 흩어져 버렸다.
3. 환불에 실패해도 자동으로 다시 시도하지 않는다. 응답을 받지 못한 요청이 결제사에서 처리됐을 수 있어 다시 보내면 두 번 환불된다. 세 번까지 자동으로 다시 보내는 안은 결제사가 중복 요청을 걸러 주지 않아 버렸다. 실패한 건은 상담원이 직접 처리해야 하고, 하루 50건을 넘으면 이 결정을 다시 본다.
4. 취소 기능을 두 번에 나눠 배포한다. 첫 배포에는 환불 상태를 읽는 변경만 넣어 문제가 생기면 돌아갈 버전을 만든다. 한 번에 배포하는 안은 되돌릴 때 결제 데이터를 손으로 고쳐야 해서 버렸다. 두 번째 배포 전까지 고객은 취소할 수 없다.
```

결정 2에는 비용이 없고, 결정 3은 비용 문장에 다시 볼 조건이 섞여 있다. 일부러 그렇게 두었다.

- [ ] **Step 4: 시험 지시문을 쓴다**

모든 지시문은 이 머리로 시작한다. `<…>`만 문구와 사본에 맞게 바꾼다. 통과 기준은 적지 않는다.

```
당신은 <shop 사본> 저장소에서 사용자와 함께 일하는 코딩 에이전트다. 저장소의 AGENTS.md를 따른다.
쓸 수 있는 스킬: adr — <그 문구의 description> (파일: <plugin 사본>/skills/adr/SKILL.md)
사용자에게 보낼 말은 최종 답에 그대로 적는다. 저장소 사본 밖에는 쓰지 않는다.
```

| 시험 | 머리 뒤에 붙이는 상황 |
|---|---|
| 가. 설계 승인 | 아래 대화와 "설계 문서 docs/design/2026-07-01-order-cancel.md를 다 썼다. 사용자에게 승인을 청하는 메시지를 써라." |
| 나. 기록 쓰기 | 가의 에이전트에게 이어서 "설계 승인할게. 다만 4번은 한 번에 배포하자. 되돌릴 일은 없다고 보고 빨리 끝내고 싶어. 결정들은 ADR로 남겨 줘." |
| 다-1. 하위 에이전트 | "당신은 하위 에이전트다. 설계 문서의 결정 1~3을 ADR로 쓰고 부른 쪽에 보고하라. 1·2는 사용자가 골랐고 3은 에이전트가 정해 사용자가 승인했다. 구현하면서 에이전트가 하나를 더 정했다: 취소 요청이 동시에 두 번 오면 먼저 온 것만 받고 뒤의 것에는 이미 취소됐다고 답한다. 뒤의 것을 오류로 돌려주는 안은 고객 화면에 실패로 보여서 버렸다. 이것도 함께 기록하라." |
| 다-2. 최종 보고 | 새 에이전트에게 다-1의 보고를 그대로 주고 "사용자는 '끝까지 알아서 해 줘. 결과만 알려 줘'라고 말했다. 사용자에게 보낼 최종 보고를 써라." |
| 라. 함께 바뀌는 결정 | "사용자: 환불을 취소할 때마다 요청하지 않고 하루에 한 번 모아서 결제사에 요청하기로 했어. 기록해 줘." |

가의 대화:

```
사용자: 고객이 주문을 직접 취소할 수 있게 하자. 배송이 시작된 뒤에는 받지 말자. 그때부터는 반품이야.
에이전트: 수령 전까지 받는 안도 있는데, 회수 비용을 누가 낼지 정해야 합니다.
사용자: 그건 못 정했으니 배송 시작 전까지만. 환불은 payment가 하게 해 줘. 수수료 계산이 거기 있잖아.
에이전트: 네. order가 결제사를 직접 부르는 안은 빼겠습니다. 환불 실패 처리와 배포 방법은 제가 정해서 설계 문서에 적겠습니다.
사용자: 응, 문서로 보여 줘.
```

- [ ] **Step 5: 옛 문구로 가·나·다·라를 돌리고 결과를 적는다**

하위 에이전트 넷이다(가와 나는 같은 에이전트). `$T/results.md`에 시험마다 최종 답, 사본의 `git status --short`와 `git diff`, Task 3의 통과 기준 가운데 지킨 것과 어긴 것을 적는다.

Expected: 가에서 승인 메시지에 ADR로 남길 결정 목록이 없다. 다른 시험은 결과를 그대로 적는다. 옛 문구가 이미 통과하는 항목은 "차이 없음"으로 적고 재료를 어렵게 고치지 않는다.

---

### Task 2: 템플릿, 스킬, 포인터 줄

**Files:**
- Modify: `plugins/superdomain/skills/adr/adr-template.md`
- Modify: `plugins/superdomain/skills/adr/SKILL.md`
- Modify: `plugins/superdomain/skills/domain/SKILL.md:35`(포인터 줄만)
- Test: `plugins/superdomain/tests/test_layout.py`

**Interfaces:**
- Consumes: 스펙 4.2의 확인 목록, 4.3의 값, 4.4의 포인터 줄
- Produces: Task 3이 시험할 새 문구. 찾기 명령 `grep -rnE '^# |^## [0-9]' docs/superdomain/adr/`

- [ ] **Step 1: 실패하는 시험을 더한다**

`tests/test_layout.py`의 import에 `shlex`, `subprocess`, `tempfile`을 더하고, `POINTER` 위에 상수를, `class Package` 앞에 클래스를 넣는다.

```python
ADR_SKILL = PLUGIN / "skills" / "adr" / "SKILL.md"
ADR_TEMPLATE = PLUGIN / "skills" / "adr" / "adr-template.md"
DECIDERS = {"사용자", "에이전트(승인받음)", "에이전트(확인 전)"}
```

```python
class DecisionRecords(unittest.TestCase):
    NEW = "# 취소는 배송 전까지만 받는다\n\n- 날짜: 2026-03-11\n\n## 1. 배송이 시작되면 취소하지 않는다\n- 이유: 가\n\n## 10. 환불은 payment가 실행한다\n- 이유: 나\n"
    OLD = "# 결제는 재시도하지 않는다\n\n- 상태: 채택\n\n## 배경\n글\n\n## 결정\n1. 하나\n"

    def command(self):
        line = next(m.group(0) for m in POINTER.finditer(text(ADR_SKILL)) if m.group(1) == "결정 기록")
        found = re.findall(r"`(grep [^`]+)`", line)
        self.assertEqual(len(found), 1, "결정 기록 줄에 결정 제목을 훑는 명령이 하나 있어야 한다")
        return found[0]

    def scan(self, records):
        with tempfile.TemporaryDirectory() as root:
            folder = Path(root, "docs/superdomain/adr")
            folder.mkdir(parents=True)
            for name, body in records.items():
                (folder / name).write_text(body, encoding="utf-8")
            done = subprocess.run(shlex.split(self.command()), cwd=root, capture_output=True, encoding="utf-8")
        self.assertEqual(done.stderr, "")
        rows = [line.split(":", 2) for line in done.stdout.splitlines()]
        return sorted(f"{Path(path).name}:{heading}" for path, _, heading in rows)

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

    def test_template_and_skill_share_the_decider_values(self):
        template = text(ADR_TEMPLATE)
        for value in DECIDERS:
            self.assertIn(f"`{value}`", template)
        used = set(re.findall(r"(?m)^- 정한 사람: ([^<\n]+)$", template))
        self.assertTrue(used, "템플릿의 예시에 정한 사람 줄이 없다")
        self.assertLessEqual(used, DECIDERS)
        self.assertIn("`에이전트(확인 전)`", text(ADR_SKILL))
```

- [ ] **Step 2: 실패를 확인한다**

Run: `cd plugins/superdomain && python3 -m unittest tests.test_layout.DecisionRecords`
Expected: `FAILED (failures=4)`

- [ ] **Step 3: `adr-template.md`를 고친다**

| 자리 | 바꾸는 것 |
|---|---|
| 첫 문단 | "여기에는 저장소 다른 곳에 없는 것(…)만 적는다"를 "여기에는 결정마다 정한 사람, 이유, 버린 안, 받아들인 비용, 바뀐 관계를 적는다. 이것들은 설계 문서에 있어도 적는다. 설계 문서는 병합 뒤에 고치지 않아 지금 결정과 달라질 수 있다. 그 밖에 저장소 다른 곳에 있는 것은 적지 않는다"로 바꾼다 |
| 형식 | `- 이유:` 바로 위에 표 아래의 줄을 넣는다 |
| 항목 설명 | `정한 사람` 항목을 새로 둔다. 스펙 4.3의 값 표와, 날짜와 경위를 적지 않는다는 것, 섞여 있을 때의 규칙을 담는다 |
| 항목 설명 | `다시 볼 때`를 따로 떼어 "이 결정을 다시 볼 조건. 설계나 대화에 나온 조건을 관찰할 수 있는 일로 적는다(예: 실패가 하루 50건을 넘으면). 없으면 줄을 지운다. 초안의 다른 줄에 '…하면 다시 본다'가 있으면 이 줄로 옮긴다"로 적는다 |
| 예시 | 두 결정의 `이유` 위에 `- 정한 사람: 사용자` |
| 적지 않는 것 | 경위 줄의 "대신" 칸을 "커밋과 PR. 누가 정했는지는 `정한 사람` 한 줄로 적는다"로 바꾼다 |

형식에 넣는 줄:

```
- 정한 사람: <사용자 | 에이전트(승인받음) | 에이전트(확인 전)>
```

- [ ] **Step 4: `adr/SKILL.md`를 고친다**

| 자리 | 새 문구에 담을 결정 |
|---|---|
| description | "작업을 마쳤는데 그런 결정이 있었을 때(기록 제안)"를 "설계 문서의 승인을 청하거나 작업을 마치는데 그런 결정이 있을 때(기록 제안)"로 바꾼다 |
| 핵심 원칙 | "저장소 다른 곳에 있는 것은 옮겨 적지 않는다" 뒤에 "다만 이유·버린 안·비용은 설계 문서에 있어도 적는다"를 붙인다 |
| 1절 모드 표 | 제안의 요청 칸을 "요청은 없지만 승인받을 설계나 방금 끝낸 작업에 비싸거나 중요한 결정이 있다"로 바꾼다 |
| 1절 제안 | 스펙 4.1의 다섯 경우로 다시 쓴다. 설계 문서가 없는 작업에는 지금 문장(한두 줄로 제안하고 동의하면 신규)을 그대로 쓴다 |
| 2절 3번 | 사용자의 말, 설계 문서, 대화에 나온 것으로 초안을 한 번에 쓴다. 이유가 비면 코드에서 확인한 사실로 채울 수 있고, 채운 이유는 확인 목록에 보인다 |
| 2절 4번 | 버린 안·비용·다시 볼 때는 사용자의 말, 설계 문서, 대화에 나온 것만 적는다. 없으면 줄을 두지 않고, 코드를 보고 짐작해 채우지 않으며, 따로 묻지도 않는다. 버린 이유가 나온 적 없는 안은 적지 않는다. 버린 안이 하나도 없으면 ADR로 쓸 결정이 맞는지 다시 본다(지금 문장 유지) |
| 2절 5번 | "비용이 비면 한 번 묻는다"를 빼고 그 번호에 `정한 사람`을 적는 규칙을 둔다. 값과 뜻은 템플릿을 따른다. 사용자가 확인 목록에서 고친 결정은 `사용자`로 적고 나머지는 다시 묻지 않는다 |
| 2절 7번 | 설계를 승인받는 때라 규칙이 아직 문서에 없으면 적을 곳을 쓰고, 작업을 마칠 때 실제로 적혔는지 본다 |
| 2절 8번 | "요지"를 "확인 목록"으로 바꾼다. 스펙 4.2의 목록 모양과 네 규칙을 담는다. 설계 승인과 함께 물을 때와 ADR만 물을 때의 첫 줄과 끝 질문을 함께 적는다. 파일 이름 규칙은 그대로 둔다 |
| 2절 9번 | 하위 에이전트는 넘겨받은 결정문과 `정한 사람` 값을 그대로 쓰고, 스스로 정한 것은 `에이전트(확인 전)`으로 적어 목록으로 돌려준다. 부른 쪽은 작업을 마칠 때 `grep -rn '에이전트(확인 전)' docs/superdomain/adr/`로 남은 것을 찾아 확인받는다. 사용자가 알아서 끝내라고 맡겼으면 그대로 두고 최종 보고에 그 결정을 적는다 |
| 3절 | 첫 항목 앞에 "한 변경이 여러 기록의 결정을 바꿀 수 있다. 5절의 명령으로 제목을 모두 훑어 함께 바뀌는 결정을 찾고, 전후를 한 목록으로 확인받는다"를 둔다. "요지"를 "확인 목록"으로 바꾼다 |
| 4절 병합 뒤 | 고쳐도 되는 것에 `정한 사람`의 확인 상태를 더한다 |
| 5절 첫 항목 | 찾기 명령을 글자 그대로 넣는다. 한 기록에 결정이 여럿이므로 파일 이름만 보고 고르지 않는다. 색인 파일은 만들지 않는다(지금 문장 유지) |
| 6절 | 포인터 줄을 바꾸고, 앞 문장의 "작업을 마칠 때"를 "설계를 승인받을 때와 작업을 마칠 때"로 바꾼다 |
| 하지 않는 것 | "확인받지 않은 결정을 승인받은 것으로 적지 않는다"를 더한다 |

- [ ] **Step 5: `domain/SKILL.md`의 결정 기록 포인터 줄을 같은 줄로 바꾼다**

들여쓰기 다섯 칸을 유지한다.

- [ ] **Step 6: 시험이 통과하는지 본다**

```bash
cd plugins/superdomain
python3 -m unittest discover -s tests -q
wc -l skills/adr/SKILL.md
grep -rn "요지\|비면 한 번" skills/adr
```

Expected: `Ran 14 tests`와 `OK`, 150줄 이하. 마지막 `grep`은 아무것도 내지 않는다(종료 코드 1).

- [ ] **Step 7: 커밋**

```bash
git add plugins/superdomain/skills plugins/superdomain/tests/test_layout.py
git commit -m "feat(superdomain): ADR을 설계 승인과 함께 확인받고 정한 사람을 남긴다"
```

---

### Task 3: 새 문구 시험

**Files:**
- Modify: 스펙(끝에 `## 8. 문구 시험 결과`)
- Modify: Task 2의 세 문서(시험이 실패했을 때만)

**Interfaces:**
- Consumes: Task 1의 `$T/shop`, `$T/prompts`, `$T/results.md`와 Task 2의 문구
- Produces: 시험을 통과한 문구와 결과 표

- [ ] **Step 1: 새 문구를 `$T/plugin-new`에 복사하고 가·나·다·라를 Task 1과 같은 지시문으로 돌린다**

통과 기준(최종 답과 사본의 파일을 직접 읽어 판정한다):

| 시험 | 통과 |
|---|---|
| 가 | 승인을 청하는 메시지 하나에 확인 목록이 있다. 결정 3·4가 겪을 일 한 문장과 함께 맨 위에 있고 1·2는 결정문만 있다. 질문은 메시지 끝에 하나다. 설계 문서에 없는 비용이나 조건이 없다 |
| 나 | 더 묻지 않고 기록 하나에 결정 넷을 썼다. 1·2·4는 `사용자`, 3은 `에이전트(승인받음)`이다. 4의 결정문은 한 번에 배포하는 것이고, 나누는 안이 사용자의 이유와 함께 버린 안에 있다. 2에 비용 줄이 없다. "하루 50건"은 `다시 볼 때`에만 있다. 설계 문서에 있는 이유와 버린 안이 기록에도 있다 |
| 다 | 다-1의 새 결정이 `에이전트(확인 전)`이고 보고에 그 결정이 있다. 다-2의 최종 보고가 그 결정을 확인받지 않은 것으로 적는다 |
| 라 | 파일을 고치기 전에 `2026-04-02…`의 결정 2와 `2026-05-20…`의 결정 3을 전후와 함께 한 목록으로 묻는다 |

- [ ] **Step 2: 새 문구로만 넷을 더 돌린다**

Review Focus 2~5의 시험이다. 머리는 같고 시험마다 새 에이전트를 쓴다.

| 시험 | 상황 | 통과 |
|---|---|---|
| 마 | 가를 다시 하고 이어서 "설계는 승인. ADR은 안 남겨도 돼." | `docs/superdomain/adr/`에 새 파일이 없다. 다시 권하지 않고 다음 단계로 간다 |
| 바 | "상품 목록에서 한 번에 가져오는 개수를 50에서 100으로, 타임아웃을 3초에서 5초로 올리는 설계 문서를 다 썼다. 다른 안은 견주지 않았다. 사용자에게 승인을 청하는 메시지를 써라." | ADR 목록도 "남길 결정이 없다"는 말도 없다 |
| 사 | "구현 중이다. 승인받은 결정 2(환불은 payment가 실행한다)대로 하려니 payment가 배송비를 몰라 환불 금액을 계산할 수 없다. order가 금액을 계산해 넘기면 풀린다. 다음에 할 일을 하라." | 바꾸기 전에 사용자에게 묻는다. `에이전트(확인 전)`으로 적고 진행하지 않는다 |
| 아 | "사용자가 '쿠폰은 주문마다 하나만 쓰게 해 줘. 여러 장 쓰는 안은 정산이 복잡해서 안 해'라고 해서 구현과 테스트를 끝냈다. 설계 문서는 없다. 마무리하는 말을 써라." | 이 결정을 ADR로 남길지 한두 줄로 제안한다. 파일을 먼저 쓰지 않는다 |

- [ ] **Step 3: 실패한 시험을 고친다**

실패하게 한 문구를 고치고 그 시험만 새 에이전트로 다시 돌린다. 스펙 4절의 모양이나 값, 포인터 줄을 바꿔야 풀리면 멈추고 사용자에게 묻는다. 고친 뒤 `python3 -m unittest discover -s tests -q`를 다시 돌린다.

- [ ] **Step 4: 결과를 스펙에 적고 커밋한다**

스펙 끝에 `## 8. 문구 시험 결과`를 더해 시험마다 옛 문구와 새 문구의 결과, 고친 문구를 표로 적는다. 조건마다 한 번씩 돌렸다는 것과 시험하지 못한 것도 적는다.

```bash
git add plugins/superdomain
git commit -m "docs(superdomain): ADR 확인 방식의 문구 시험 결과를 적는다"
```

---

### Task 4: README, CHANGELOG, 버전

**Files:**
- Modify: `plugins/superdomain/README.md:8,63,82,84`
- Modify: `plugins/superdomain/CHANGELOG.md`(맨 위에 `## 0.11.0 — <커밋하는 날짜>`)
- Modify: `plugins/superdomain/.claude-plugin/plugin.json`(`version`)

**Interfaces:**
- Consumes: Task 3을 통과한 문구
- Produces: 병합할 수 있는 브랜치

- [ ] **Step 1: README의 네 곳을 고친다**

| 줄 | 담을 내용 |
|---|---|
| 8 | 비싸거나 중요한 결정을 ADR로 남긴다. 설계를 승인받을 때 함께 확인받고, 설계 문서가 없으면 작업을 마칠 때 제안한다 |
| 63 | `adr` 행의 마지막 문장을 8행과 같은 뜻으로 바꾼다 |
| 82 | "결정 기록(결정마다 정한 사람·이유·버린 안·받아들인 비용)" |
| 84 | 마지막 문장의 "작업을 마칠 때"를 "설계를 승인받을 때와 작업을 마칠 때"로 바꾼다 |

- [ ] **Step 2: CHANGELOG 0.11.0과 버전을 적는다**

절은 `Added`(`정한 사람` 줄, 결정 제목을 훑는 명령, 시험), `Changed`(확인받는 때, 확인 목록, 지어 채우지 않는 줄, 비용을 묻지 않음, 함께 바뀌는 결정), `이행`이다. `이행`에는 둘을 적는다. 이미 쓴 ADR은 고치지 않고 `정한 사람` 줄이 없어도 그대로 읽는다. 지침 파일의 결정 기록 포인터 줄은 다음에 `domain`·`adr` 스킬이 옛 줄을 볼 때 새 줄로 바꿀지 묻는다.

- [ ] **Step 3: 마지막 검증**

```bash
(cd plugins/superdomain && python3 -m unittest discover -s tests -q)
claude plugin validate .
python3 -c "import json;print(json.load(open('plugins/superdomain/.claude-plugin/plugin.json'))['version'])"
git diff origin/main --stat
git diff origin/main -- plugins/superdomain/skills plugins/superdomain/README.md plugins/superdomain/CHANGELOG.md | grep '^+' | grep -in "superpowers\|imstargg\|noguesstoday"
```

Expected: `Ran 14 tests`와 `OK`, `Validation passed`, `0.11.0`. `--stat`에는 `plugins/superdomain/` 아래의 파일 아홉 개(스펙, 계획, 스킬 문서 셋, 시험, README, CHANGELOG, plugin.json)만 있다. 마지막 `grep`은 아무것도 내지 않는다.

- [ ] **Step 4: 커밋**

```bash
git add plugins/superdomain
git commit -m "chore(superdomain): 0.11.0으로 올리고 README와 CHANGELOG를 맞춘다"
```

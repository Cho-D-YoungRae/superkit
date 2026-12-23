# superglossary

프로젝트 용어사전 — 이름에 쓰는 단어를 md 표 하나로 관리하고, 에이전트가 같은 단어로 이름을 짓도록 돕는 [Claude Code](https://code.claude.com)·Codex 플러그인입니다. 개발자와 에이전트가 **같은 용어집**을 보고 이름을 지어, 같은 개념을 매번 다르게 번역하는 일(청구 → claim / billing / charge)을 막습니다.

스크립트나 중간 형식 없이, 에이전트가 `docs/superglossary/glossary.md`를 직접 읽고 고칩니다. Claude Code와 Codex는 같은 플러그인 폴더와 같은 용어집을 씁니다.

## 핵심 개념

- **등록할 이유가 있는 단어만.** 이 프로젝트나 그 분야에서 통하는 뜻이 따로 있거나(체결 `execution`), 같은 뜻의 다른 영문과 헷갈리거나(유형 `type`, 금지 `kind`), 같은 말이 다른 뜻으로도 쓰이거나(색인과 지수의 `index`), 줄임말을 정해야 할 때(`identifier` / `id`)만 등록합니다. `title`·`retry` 같은 일반 단어는 등록하지 않고 영문 그대로 씁니다. 직접 지정한 단어는 기준에 맞지 않아도 등록합니다.
- **단어별 등록.** 합성어를 통째로 등록하지 않고 단어마다 한 행을 둡니다 — `체결수량`이 아니라 `체결`(execution) + `수량`(quantity) → `execution_quantity`. 이미 있는 단어는 조합해 씁니다.
- **나누는 기준은 영문.** 합성어의 영문이 부분 영문의 조합과 다르거나 전체 개념의 통용 약어가 있으면 한 항목으로 둘 수 있습니다. `매도호가` → `ask`, `투자자 관계` → 영문 `investorRelations`·축약 `ir`이 예입니다. 이런 예외는 근거와 함께 확인받습니다.
- **영문과 축약 구분.** 기본 영문과 허용된 줄임말을 각각 적습니다. 둘 다 사용할 수 있으며 특정 용도의 표기는 설명을 따릅니다. 새 약어를 영문 열에만 넣거나 모든 이름에 축약을 강제하지 않습니다.
- **문맥별 표준.** 같은 개념은 재사용하고, 표기가 같아도 뜻이 다르면 설명으로 구분합니다. 색인과 주가지수의 `index`는 각각 등록할 수 있습니다.
- **금지 단어.** 해당 항목의 의미·용도에서 금지된 표기를 둡니다. 토큰 발급의 `issue` 금지는 증권 발행의 `issue`에 적용하지 않습니다. 의미·적용 범위가 불명확하면 확인이 필요한 이유를 보고합니다.

## 설치

### Claude Code

Claude Code 세션 안에서:

```
/plugin marketplace add Cho-D-YoungRae/superkit
/plugin install superglossary@superkit
```

superglossary는 superkit 마켓플레이스로 배포됩니다.

로컬 개발용으로는 superkit 저장소 루트에서 `claude --plugin-dir plugins/superglossary`로 띄우고, 고친 뒤 `/reload-plugins`로 반영합니다.

### Codex에서 쓰기

Codex도 같은 플러그인 폴더를 읽습니다. 터미널에서:

```bash
codex plugin marketplace add Cho-D-YoungRae/superkit
```

```bash
codex plugin add superglossary@superkit
```

데스크톱 앱은 Plugins Directory의 **superkit for Codex**에서 설치합니다. 프로젝트 범위로 쓰려면 프로젝트 `.codex/config.toml`에 아래를 합칩니다. 이미 `marketplaces.superkit`이 있으면 테이블을 중복해서 만들지 않습니다.

```toml
[marketplaces.superkit]
source_type = "git"
source = "https://github.com/Cho-D-YoungRae/superkit.git"
ref = "main"

[plugins."superglossary@superkit"]
enabled = true
```

0.8.0 이하의 Codex 전환본(`plugins/superglossary-codex`)을 설치했다면 설치 ID는 그대로이니 0.9.0으로 다시 설치합니다(`codex plugin marketplace upgrade superkit` 뒤 `codex plugin add superglossary@superkit`). 스킬은 `superglossary:glossary`·`superglossary:check`로 나열되므로, 스킬 목록에서 고르거나 "용어집 만들어줘", "이름을 용어집과 대조해줘 main..HEAD"처럼 요청합니다.

Claude Code와 다른 점:

- glossary-scanner는 Claude Code 에이전트로 등록되지 않습니다. glossary 스킬이 [스캐너 실행 계약](skills/glossary/references/scanner-dispatch.md)대로 새 컨텍스트의 서브에이전트를 띄워 `agents/glossary-scanner.md`를 역할 문서로 넘깁니다.
- 스캐너의 읽기 전용·재위임 금지는 지시문으로만 지킵니다. Claude Code처럼 도구를 막지 않으며, 샌드박스나 custom agent를 자동으로 설치하지 않습니다.
- 스캐너 모델은 지정하지 않고 세션 설정을 물려받습니다(`sonnet`은 Claude 모델 별칭입니다).
- 스킬 머리의 `allowed-tools`(도구 사전 허용)와 `argument-hint`는 Codex에서 쓰이지 않습니다. 검색은 Grep 도구 대신 `rg` 같은 읽기 전용 검색을 씁니다.
- Codex에서는 설치와 스킬 목록까지 확인했고(CLI 0.160.0), 실제 세션에서 스캐너를 띄워 돌려 보지는 않았습니다.

## 빠른 시작

```
1. /superglossary:glossary 용어집 만들어줘       (Codex: superglossary:glossary를 고르고 "용어집 만들어줘")
   → docs/superglossary/glossary.md 생성(기본 용어: 식별자·일시)
   → 코드가 이미 있으면 기존 이름에서 용어를 찾아볼지 묻습니다(glossary-scanner)
   → 지침 파일(AGENTS.md, CLAUDE.md가 있으면 그 파일)에 포인터 줄을 넣을지 묻습니다

2. (작업)  에이전트가 이름을 짓기 전에 규칙·인덱스를 읽고 관련 용어를 검색합니다.
           사전에 없고 등록할 이유가 있는 단어면 그 자리에서 등록하고 한 줄로 알립니다 — "용어 등록: 체결 → execution (거래 분야의 뜻)"

3. (설계·계획) 에이전트가 설계·계획 문서를 보여 주기 전에 check로 새 이름을 용어집과 대조해 고칩니다.
           문서에서 나온 새 용어는 알리기만 하고, 문서를 승인받은 뒤에 등록합니다.

4. /superglossary:check
   → 현재 사전으로 코드와 사전 변경의 기존 코드 영향을 검토합니다(파일은 고치지 않습니다)
   → 위반·추가 후보·확인 필요·미검토를 구분해 보고합니다
```

포인터 줄은 이렇게 들어갑니다. `@import`를 쓰지 않으므로 용어집은 매 세션이 아니라 이름을 지을 때만 읽힙니다. 두 런타임이 같은 줄을 읽으므로 호출 표기 대신 스킬 이름을 씁니다. 0.9.0 이하가 넣은 옛 줄이 있으면 새로 넣지 않고, `glossary` 스킬을 직접 부른 작업을 마칠 때 바꿀지 묻습니다.

```
- 용어 사전: docs/superglossary/glossary.md (이름을 짓기 전에 관련 용어를 검색해 따른다. 설계·계획 문서에 새 이름을 적었으면 사용자에게 보이기 전에 superglossary의 check 스킬로 대조한다. 사전에 없는 일반 단어는 그대로 쓰고, 고유한 뜻이 있거나 다른 표기·다른 뜻과 구분하거나 줄임말을 정해야 하는 단어만 superglossary의 glossary 스킬로 추가한다)
```

## 구성 요소

| 종류 | 이름 | 역할 |
|------|------|------|
| 스킬 | `/superglossary:glossary` | 용어집 생성·추가·수정·삭제·정리·분리. 이름을 짓다 등록할 이유가 있는 단어가 사전에 없으면 에이전트가 스스로 씁니다 |
| 스킬 | `/superglossary:check` | 코드, 설계·계획 문서의 새 이름, 사전 변경의 기존 코드 영향을 현재 용어집으로 검토 |
| 서브에이전트 | `glossary-scanner` | 기존 코드에서 용어 후보와 혼용(영문 변형·빈도)을 찾음 (Claude Code: model sonnet, 도구 Read·Grep·Glob. Codex: 실행 계약대로 띄우는 서브에이전트) |

## 용어집 파일

```markdown
| 한글 | 영문 | 축약 | 금지 | 설명 |
| --- | --- | --- | --- | --- |
| 식별자 | identifier | id |  | 데이터를 고유하게 식별하는 값. {엔티티}_id 형식 |
| 투자자 관계 | investorRelations | ir |  | URL 필드는 irUrl을 사용 |
| 회원 | member |  | customer, user | 서비스 가입자 |
```

행은 한글 가나다순입니다. 사람이 직접 고쳐도 됩니다.

**정리**: "용어집 정리해줘"라고 하면 등록할 이유가 없는 단어를 골라 한 번에 보여 주고, 확인받은 행만 뺍니다. 코드의 이름은 바뀌지 않습니다.

**분리**: 요청하면 도메인별 파일로 나눕니다.

```
docs/superglossary/
  glossary.md   ← 규칙 + 도메인 index(도메인·파일·코드 범위) + 공통 용어
  order.md      ← 주문 도메인 용어
  member.md     ← 회원 도메인 용어
```

에이전트는 규칙·인덱스를 먼저 읽고 사전 전체에서 한글 의미·영문·축약·금지·활용형을 검색합니다. 일치한 행은 설명까지 읽으며, 부족하면 관련 구간으로 넓힙니다. 검색 결과가 없다는 이유만으로 미등록을 확정하지 않습니다. 별도 Markdown 파서나 색인은 만들지 않습니다. 형식과 규칙은 [glossary-guide.md](skills/glossary/glossary-guide.md)에 있습니다.

**팀 공유**: `docs/superglossary/`와 포인터 줄이 든 지침 파일을 git에 커밋하세요.

## 검사 기준

- 인자 없는 검사는 staged·unstaged·untracked 변경, 경로 인자는 해당 현재 코드, 커밋 범위는 그 diff와 종료 리비전 코드를 봅니다.
- 설계·계획 문서는 경로로 주거나 아직 커밋하지 않았을 때 봅니다. 그 문서가 새로 짓는 이름만 보고, 지금 코드에 있는 것을 가리키는 이름과 외부 API처럼 밖에서 정한 이름은 뺍니다.
- 사전에 없는 일반 단어는 위반도 추가 후보도 아닙니다. 임의로 줄인 말(`qty`, `cnt`)은 위반입니다.
- **사전은 언제나 현재 작업 트리 기준**입니다. 현재 표준으로 옛 코드도 위반이 될 수 있으며, 명시적 사전 규칙은 기존 코드 관례보다 우선합니다.
- 사전의 표준·축약·금지·의미·용도가 바뀌면 관련 표기의 기존 사용을 현재 프로젝트 전체에서 찾습니다. 사전만 수정했어도 영향 검사를 합니다.
- 읽지 못한 범위는 미검토로 보고합니다. 요청 범위와 영향 검사를 마쳤을 때만 이상 없음을 알립니다.

구버전 JSON·CLI·약어 전용 영문 항목을 위한 호환 처리나 자동 마이그레이션은 제공하지 않습니다. 용어집은 현재 형식과 규칙으로 관리합니다.

## 출처

이 플러그인의 용어사전 개념은 강의 **[「김영한의 실전 데이터베이스 - 설계 1편, 현대적 데이터 모델링 완전 정복」](https://www.inflearn.com/course/김영한-실전-데이터베이스-설계1편/dashboard?cid=338886)** 의 '용어 사전' 파트를 참고했습니다.

## 라이선스

[MIT](LICENSE)

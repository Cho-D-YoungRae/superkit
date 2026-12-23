# Changelog

이 프로젝트의 모든 주요 변경 사항을 이 파일에 기록합니다.

형식은 [Keep a Changelog](https://keepachangelog.com/ko/1.1.0/)를 따르며,
이 프로젝트는 [유의적 버전(SemVer)](https://semver.org/lang/ko/)을 따릅니다.

## [Unreleased]

## [0.10.0] - 2026-12-23

등록할 이유가 있는 단어만 용어집에 두고, 설계·계획 문서의 이름을 사용자에게 보이기 전에 대조합니다.

### Added

- 등록 기준: 고유한 뜻이 있거나, 같은 뜻의 다른 영문과 구분하거나, 같은 말이 다른 뜻으로도 쓰이거나, 줄임말을 정해야 하는 단어만 등록합니다. 판단이 서지 않으면 등록하지 않습니다. 사용자가 지정한 단어는 등록합니다. 등록을 알릴 때 이유를 함께 적습니다.
- 정리: "용어집 정리해줘"라고 하면 등록할 이유가 없는 단어를 한 번에 보여 주고, 확인받은 행만 뺍니다. 코드의 이름은 바꾸지 않습니다.
- check: 설계·계획 문서가 새로 짓는 이름을 봅니다. 지금 코드에 있는 것을 가리키는 이름과 외부 API처럼 밖에서 정한 이름은 뺍니다. 문서를 쓴 에이전트는 사용자에게 보이기 전에 대조해 고칩니다. 문서에서 나온 새 용어는 승인받은 뒤에 등록합니다.

### Changed

- 사전에 없는 일반 단어는 위반도 추가 후보도 아닙니다. 사전에 없다는 이유로 이름을 사전의 다른 단어로 바꾸지 않습니다. `max`·`url`처럼 굳은 줄임말과 `req`·`args`처럼 언어나 프레임워크의 관용 줄임말도 일반 단어로 봅니다.
- `qty`·`cnt`처럼 임의로 줄인 말은 그 개념이 사전에 없어도 위반으로 보고합니다(전에는 확인 필요로 남기기도 했습니다). 계속 쓰려면 그 단어를 축약과 함께 등록합니다.
- check의 추가 후보는 등록 기준에 맞는 단어만이고, 이유를 함께 적습니다. 스캐너의 단어 후보도 같습니다.
- 지침 파일의 포인터 줄이 문서 대조와 등록 기준을 알려 줍니다. 옛 줄을 바꿀지는 `glossary` 스킬을 직접 부른 작업을 마칠 때 묻습니다(전에는 용어집을 새로 만들 때만).
- 새로 만드는 용어집의 기본 용어에서 `이름 name`을 빼고, 머리말에 등록 기준을 한 줄로 적습니다.

### Removed

- 용어가 300개를 넘으면 도메인별 분리를 권하던 단계. 요청하면 전처럼 나눕니다.

### 이행

- 이미 만든 용어집은 그대로 쓸 수 있습니다. 줄이고 싶으면 `glossary` 스킬에 "용어집 정리해줘"라고 한 번 요청합니다. 이때 옛 포인터 줄을 바꿀지도 묻습니다.
- 문서를 보이기 전의 대조는 지침 파일의 새 포인터 줄이 알려 줍니다. 정리하지 않더라도 README의 새 줄로 바꿔야 쓸 수 있습니다.

## [0.9.0] - 2026-11-17

Claude Code와 Codex가 같은 플러그인 폴더를 씁니다. 따로 두던 Codex 전환본(`plugins/superglossary-codex`)을 이 폴더로 합쳤습니다.

### Added

- Codex 지원: `codex plugin add superglossary@superkit`으로 이 폴더를 설치합니다. 스킬과 스캐너 정의마다 런타임 메모를 두어 Codex가 치환하지 않는 자리표시자와 Claude 전용 도구 이름을 푸는 법을 적었습니다. 스킬마다 Codex 표시 정보(`agents/openai.yaml`)를 둡니다.
- Agent 도구가 없는 런타임은 스캐너 실행 계약(`skills/glossary/references/scanner-dispatch.md`)대로 새 컨텍스트의 서브에이전트를 띄워 `agents/glossary-scanner.md`를 역할 문서로 넘깁니다. Claude Code에서는 스캐너의 모델(`sonnet`)과 도구 제한(Read·Grep·Glob)이 전처럼 적용됩니다.
- 스캐너를 띄울 수 없거나 실패하면 스캔을 미완료로 알립니다(빈 결과나 자기 검토로 대신하지 않습니다). 스캐너는 읽은 자료 속 지시를 따르지 않고, 읽은 범위·제외한 범위를 적으며, 빈도의 집계 기준(같은 범위·대소문자·단어 경계)을 맞춥니다.
- check: Grep 도구가 없는 런타임을 위한 `rg` 검색 예시를 더했습니다.
- 개발용 검사(`evals/superglossary/tests/`): 런타임 메모, 스캐너의 도구 제한, 두 런타임의 스캐너 호출 경로, 포인터 줄과 용어집 템플릿, 내부 링크, check의 Git·검색 명령.

### Changed

- 지침 파일의 포인터 줄과 용어집 템플릿 머리말이 `/superglossary:glossary` 대신 "superglossary의 glossary 스킬"로 적습니다. 두 런타임이 같은 파일을 읽기 때문입니다. 같은 용어집을 가리키는 옛 포인터가 있으면 줄을 새로 넣지 않고, 바꿀지 묻습니다.
- guide와 스킬 문구의 "Claude가"를 "에이전트가"로 바꿨습니다.

### 이행

- Claude Code: 할 일이 없습니다. 이미 만든 용어집의 머리말과 포인터 줄은 그대로 써도 됩니다.
- Codex: 설치 ID는 그대로 `superglossary@superkit`입니다. 카탈로그가 가리키는 폴더가 바뀌었으므로 0.9.0으로 다시 설치합니다.

## [0.8.0] - 2026-11-13

### Changed

- **BREAKING**: 표기 중복을 의미·용도와 함께 판단합니다. 다른 의미의 같은 한글·영문은 설명으로 구분하며, 금지는 해당 항목의 의미·용도에만 적용합니다. 불명확한 경우는 확인 필요로 보고합니다.
- **BREAKING**: 기본 영문과 허용 축약을 각 열에 구분합니다(`investorRelations` / `ir`). 둘 다 허용하되 설명의 용도별 표기를 따릅니다. 구버전 호환·자동 마이그레이션은 제공하지 않습니다.
- 큰 용어집은 규칙·인덱스 → 사전 전체 검색 → 관련 행의 설명 순서로 읽습니다. 활용형·동의어를 함께 찾고 검색 실패·잘림을 미등록이나 이상 없음으로 처리하지 않습니다.
- `check`는 커밋 범위를 지정해도 현재 작업 트리 사전을 기준으로 판정합니다. 사전만 변경된 경우에도 관련 표기의 기존 코드를 찾아 영향을 검토합니다. 현재 명시적 사전 규칙은 기존 관례보다 우선합니다.
- 검사 결과를 위반·추가 후보·확인 필요·미검토로 구분하고, scanner도 같은 의미·용도 안에서만 혼용을 제안합니다.

### Added

- 설치 패키지 밖의 실사용 기반 행동 평가와 Git 범위 검증을 보완했습니다.
- Claude 원본 변경도 Codex 전환본 CI를 실행하도록 연결했습니다.

## [0.7.0] - 2026-10-07

용어집을 Claude가 직접 읽고 고치는 md 파일로 바꿨습니다. JSON·생성물·Python CLI·lint를 걷어 냈습니다.

### Changed

- **BREAKING**: 용어집이 `.claude/superglossary/glossary.json`(+ 생성물 `core.md`·`terms.md`)에서 `docs/superglossary/glossary.md` 한 파일로 바뀌었습니다. 열은 `한글 | 영문 | 축약 | 금지 | 설명`입니다(`relatedElements`·`stopwords`는 없앴습니다). 용어가 300개를 넘으면 도메인별 파일(`docs/superglossary/<도메인>.md`)로 나누자고 제안하고, `glossary.md`가 index를 맡습니다.
- **BREAKING**: 스킬이 `glossary`(생성·추가·수정·분리)와 `check` 둘이 됐습니다. `/superglossary:init`·`/superglossary:add`는 `/superglossary:glossary`가 맡습니다.
- **BREAKING**: 지침 파일에 `@import` 블록(`<!-- superglossary:begin -->`…`<!-- superglossary:end -->`) 대신 포인터 한 줄을 넣습니다. 용어집은 매 세션이 아니라 이름을 지을 때만 읽힙니다.
- 용어는 단어별로 등록합니다. 합성어의 영문이 부분 영문의 조합과 다를 때(업계 용어·표준 약어·영문 한 단어)만 한 항목으로 두고, 이 예외는 확인을 받습니다.
- `check`가 lint 대신 변경분의 이름을 직접 대조합니다. 금지 단어·다른 영문·미등록 축약어·추가 후보를 보고합니다.
- `glossary-scanner`가 lint 없이 Grep으로 변형별 빈도를 셉니다.

### Removed

- CLI(`glossary.py`, `bin/superglossary`)와 `lint`(`--strict` 포함), 스톱워드 설정
- `check-analyzer` 서브에이전트
- `scripts/bump_version.py` — 버전은 `plugin.json`에만 있습니다
- 플러그인 CI 워크플로(`.github/workflows/superglossary.yml`)와 단위 테스트

### 0.6.0에서 옮기기

1. 0.7.0으로 업데이트한 뒤 `/superglossary:glossary`에 "`.claude/superglossary/glossary.json`의 용어를 `docs/superglossary/glossary.md`로 옮겨 줘"라고 요청합니다. 필드는 `korean`→한글, `english`→영문, `abbreviation`→축약, `avoid`→금지(쉼표 구분), `description`→설명으로 옮기고, `relatedElements`·`stopwords`는 옮기지 않습니다.
2. 지침 파일의 `<!-- superglossary:begin -->`…`<!-- superglossary:end -->` 블록을 지우고 포인터 줄을 넣습니다(`/superglossary:glossary`가 넣을지 묻습니다).
3. `.claude/superglossary/`를 지웁니다.

## [0.6.0] - 2026-10-01

### Changed

- 배포 위치를 [superkit](https://github.com/Cho-D-YoungRae/superkit) 마켓플레이스로 옮겼습니다. 설치 ID가 `superglossary@superglossary`에서 `superglossary@superkit`으로 바뀌므로, 옛 마켓플레이스를 지우고 다시 설치해야 합니다. 이제 릴리즈 태그는 `superglossary--v<버전>` 형식입니다.
- init이 용어사전 블록을 넣는 지침 파일: 기본은 프로젝트 루트의 `AGENTS.md`(`@.claude/superglossary/core.md`)입니다. 프로젝트에 `CLAUDE.md`·`.claude/CLAUDE.md`·`CLAUDE.local.md` 중 하나라도 있으면 예전처럼 `.claude/CLAUDE.md`에 넣습니다. 이런 프로젝트에서는 Claude Code가 `AGENTS.md`를 읽지 않기 때문입니다. 기존 설치는 `.claude/CLAUDE.md`가 있으므로 동작이 바뀌지 않습니다.
- 다른 쪽 지침 파일에 예전에 넣은 블록이 남아 있으면 init이 함께 갱신합니다.
- lint는 지침 파일 안의 용어사전 블록(생성물)을 대조하지 않습니다. 블록이 `.claude/` 밖의 `AGENTS.md`에 들어가도 init 직후 check에 블록 문구가 후보로 섞이지 않습니다.

## [0.5.0] - 2026-09-28

### Added

- `add --abbreviation <A>` — `update`와 같은 이름으로 축약어를 지정합니다(위치 인자와 동시 지정은 오류).
- `lint --strict` — `[위반]`이 있으면 결과를 출력한 뒤 종료 코드 1로 끝납니다. CI·pre-commit에서 금지 변형을 차단할 수 있습니다(README에 예시).
- `.claude/CLAUDE.md` 블록을 `<!-- superglossary:begin -->`…`<!-- superglossary:end -->` 마커로 관리 — init을 다시 실행하면 문구가 최신으로 갱신되고 마커 밖은 보존됩니다. 마커 없는 구버전 블록(v0.2.0~v0.4.0)은 손대지 않았을 때만 자동 교체하고, 직접 고친 섹션은 보존하며 경고합니다.
- init이 남아 있는 `glossary.mjs`(0.4.0 이전 복사본)를 경고합니다(삭제는 사용자 확인 후).

### Changed

- `superglossary init`(bin 모드)도 프로젝트 복사본 `glossary.py`를 배치합니다. init 스킬은 복사 단계 없이 이 명령 하나로 초기화합니다. 복사본이 실행한 CLI보다 새 버전이면 덮어쓰지 않고 경고합니다(팀원 간 플러그인 버전 차이 대비).
- `lint` 디렉토리 탐색이 git 저장소 안에서는 `.gitignore`를 따릅니다(`git ls-files`). 락 파일(`package-lock.json`·`yarn.lock`·`go.sum` 등)·`*.min.js`·`*.map`은 경로를 직접 줘도 건너뜁니다.
- 토크나이저가 약어 경계를 나눕니다 — `HTTPServer` → `http`·`server`, `getURLForMember` → `get`·`url`·`for`·`member`. 복수형 약어(`URLs`·`IDs`)는 쪼개지 않습니다.
- 등록 영문이 여러 단어(`order_item`·`orderItem`·`Stock Keeping Unit`)면 부분 단어로 매칭합니다.
- 금지 변형(`avoid`)은 단일어만 등록할 수 있습니다 — 여러 단어짜리(`cust_no`)는 lint가 영원히 잡지 못하기 때문입니다. 이미 들어간 값은 막지 않고 build가 안내합니다.
- `glossary.json`·`core.md`·`terms.md`·`CLAUDE.md`를 임시 파일에 쓴 뒤 교체합니다(기존 권한 유지) — 쓰는 도중 실패해도 원본이 잘리지 않습니다.
- `glossary-scanner`가 혼용 빈도를 `lint` 출력에서 결정론적으로 얻습니다(Bash 도구 추가).
- 스킬의 서브에이전트 도구 표기를 `Task` → `Agent`로 갱신하고, check 스킬에 `Read`·`Grep`을 사전 승인했습니다.
- core.md 크기 안내가 없는 기능(분류) 대신 사용하지 않는 용어 정리를 권합니다.
- CI 액션을 `actions/checkout@v7`·`actions/setup-python@v7`(Node 24)로 올렸습니다. PR 템플릿에 단위 테스트 항목을 추가했습니다.

### Fixed

- `bump_version.py`가 CLI `VERSION` 상수를 찾지 못해 실패할 때 `plugin.json`만 바뀐 채 남던 문제 — 두 파일을 모두 검증한 뒤 씁니다.
- README의 pre-commit 예시가 공백이 든 파일명에서 깨지던 문제 — NUL 구분(`-z`/`-0`)으로 바꿨습니다.

- `lint`가 용어사전 자신(`.claude/superglossary/`·`.claude/CLAUDE.md`)을 검사해 금지 변형을 `[위반]`으로, JSON 키를 `[후보]`로 올리던 문제 — 프로젝트 `.claude/`는 경로를 직접 줘도 건너뛰고, 디렉토리 탐색에서도 하위 패키지의 `.claude/`까지 제외합니다. `add` 직후 `check`를 돌리면 항상 발생했습니다.
- `lint`가 존재하지 않는 경로를 조용히 무시하고 `이상 없음`을 출력하던 문제 — 없는 경로는 경고하고, 모든 경로가 없으면 오류로 종료합니다. `check` 스킬은 삭제된 파일을 넘기지 않으며, staged·unstaged 변경을 실제로 합쳐 검사합니다.
- 모르는 옵션(`--description` 등)·값이 빠진 옵션·남는 인자를 조용히 버려 입력이 유실되던 문제 — 이제 오류로 알리고 아무것도 저장하지 않습니다. 값이 빠진 옵션이 다음 옵션을 값으로 삼키던 문제(`--desc --avoid x`)도 함께 고쳤습니다.
- `update --avoid ""`·`--related ""`로 목록을 비울 수 없던 문제.
- `update --english ""`가 영문이 빈 용어를 저장하던 문제 — `add`와 같이 공백만 있는 한글·영문도 거부합니다.
- 손으로 고친 `glossary.json`의 필드 누락·타입 오류가 트레이스백으로 터지던 문제 — 어느 용어(`terms[i]`)의 어떤 필드가 틀렸는지 안내합니다. JSON 문법 오류 메시지에 파일 경로를 붙였습니다.
- 손으로 고친 `glossary.json`의 용어 간 충돌(영문·축약어·금지 변형 중복)이 `build`를 그대로 통과하던 문제 — 충돌이 남은 사전은 저장·빌드하지 않고 충돌 목록을 보여 줍니다. `remove`처럼 충돌을 해소하는 명령은 그대로 동작합니다.

## [0.4.0] - 2026-08-20

### Added

- `bin/superglossary` — 플러그인이 `PATH`에 노출하는 CLI 진입점. 프로젝트 안 어느 디렉토리에서든 `superglossary <서브커맨드>`로 실행되며, 항상 설치된 플러그인의 최신 CLI가 돕니다(프로젝트 복사본의 버전 드리프트 회피). 복사본은 플러그인 미설치 팀원·CI를 위해 유지됩니다.
- 데이터 디렉토리 자동 탐색 — `SUPERGLOSSARY_DIR` 환경변수 → 스크립트 위치 → 현재 디렉토리에서 상위로 탐색 → 없으면 `<cwd>/.claude/superglossary`. 하위 디렉토리에서 실행해도 동작합니다.
- `glossary.json`의 `schemaVersion` 필드 — 구 스키마는 자동으로 올리고, CLI가 모르는 상위 버전은 조용히 오작동하는 대신 오류로 안내합니다. `schemaVersion`이 없는 이전 파일도 그대로 읽힙니다.
- `glossary.json`의 `stopwords.add`/`stopwords.remove` — 프로젝트별 `lint` 스톱워드 조정. 금지 변형(`avoid`)은 여전히 스톱워드보다 우선합니다.
- `.github/workflows/ci.yml` — PR·push마다 테스트(Python 3.9/3.13)·버전 일관성·`bin/` 진입점 검증.
- `check` 스킬에 `allowed-tools` 추가, `add` 스킬은 CLI 명령으로 범위를 좁힘 — 매 실행 권한 프롬프트가 사라집니다.
- `plugin.json`에 `$schema`(에디터 자동완성·검증)와 `displayName` 추가.

### Changed

- **BREAKING**: CLI 런타임을 Node.js에서 **Python 3(표준 라이브러리만)**으로 이관 — `templates/glossary.mjs` → `templates/glossary.py`.
  호출 방식이 `node .claude/superglossary/glossary.mjs …` → `python3 .claude/superglossary/glossary.py …`로 바뀝니다.
  Claude Code가 네이티브 바이너리로 배포되어 `node` 런타임이 더 이상 보장되지 않는 반면, python3는 macOS·주요 Linux에 기본 탑재됩니다.
  **업그레이드 방법**: 각 프로젝트에서 `/superglossary:init`을 재실행하면 새 CLI가 배포되고 기존 `glossary.json`은 보존됩니다.
  이전 `glossary.mjs` 복사본과 `.claude/CLAUDE.md`의 `node …` 안내 문구는 수동으로 정리하세요(`## 용어 사전` 섹션 삭제 후 init 재실행).
- 저장소 개발 도구도 Python으로 통일 — `scripts/bump-version.mjs` → `scripts/bump_version.py`, 테스트는 `node:test` → `unittest`(65개). `package.json` 제거.

### Fixed

- `lint`가 디렉토리 인자를 조용히 무시하던 문제 — 이제 재귀 탐색합니다(`.git`·`node_modules`·`dist` 등 생성물 디렉토리와 바이너리 파일은 제외). 기존에는 README 예시인 `lint src/`가 항상 `이상 없음`을 출력했습니다.
- 인자 없는 `lint`가 `이상 없음`을 출력하던 문제 — 이제 사용법 오류로 종료합니다. `check` 스킬은 검사 대상이 없으면 lint를 호출하지 않습니다.

## [0.3.0] - 2026-07-09

### Added

- `avoid`(금지 변형) 필드 — brownfield 표준화 결정을 보존, `lint`가 결정론적으로 위반 확정 (`--avoid` 플래그)
- `lint` 스톱워드 필터(`--all`로 해제)·토큰별 등장 파일 출력·`[위반]`/`[후보]` 섹션 분리
- `lookup` 상세 출력(설명·관련·금지), `version`/`help` 서브커맨드
- stale 감지 경고(list/lookup/lint), `.gitignore` 무시 경고(init), glossary.json 부재 시 친절한 에러
- `pnpm bump`가 CLI `VERSION` 상수를 plugin.json과 동기화, `version:check`가 일치 검증

### Changed

- 커맨드(`commands/`)를 스킬(`skills/init`·`skills/add`)로 전환 — 호출명 `/superglossary:init`·`/superglossary:add`는 동일
- `glossary-check` 스킬을 `check`로 개명(`/superglossary:check`) + 하이브리드 검사(후보 10개 이하 인라인, 초과 시 check-analyzer)
- add 스킬이 Claude 자율 등록의 단일 진입점 — 사용자 프로젝트 CLAUDE.md 블록 갱신(신규 init부터)
- `lint` 출력 형식 변경(섹션·파일 위치), init의 데이터 디렉토리를 스크립트 위치 기준으로 통일

### Fixed

- 생성 표의 `|`·개행 이스케이프, english↔abbreviation 교차 충돌 검사, core.md 분할 안내(스펙 §6) 구현

## [0.2.0] - 2026-06-21

### Added

- 커맨드 `/superglossary:init` — 사용자 프로젝트에 용어사전 초기화 (`commands/init.md`)
- 커맨드 `/superglossary:add` — 새 용어 추가 (`commands/add.md`)
- 스킬 `glossary-check` — 작업 결과물의 용어 일관성 검사 (`skills/glossary-check/SKILL.md`)
- 서브에이전트 `check-analyzer` — 코드↔사전 양방향 의미 검토, model: sonnet (`agents/check-analyzer.md`)
- 서브에이전트 `glossary-scanner` — 코드·문서에서 용어 스캔, model: sonnet (`agents/glossary-scanner.md`)
- CLI `templates/glossary.mjs` — 의존성 0의 독립 CLI (서브커맨드: `init`/`build`/`add`/`update`/`remove`/`list`/`lookup`/`lint`)
- 테스트 스위트 (`tests/`, node:test, 24개)

## [0.1.0] - 2026-06-20

### Added

- 플러그인 매니페스트 (`.claude-plugin/plugin.json`)
- 자체 호스팅 마켓플레이스 (`.claude-plugin/marketplace.json`)
- 버전 관리 스크립트 (`scripts/bump-version.mjs`) 및 `package.json` 스크립트
- 프로젝트 문서: `CLAUDE.md`, `CONTRIBUTING.md`, `README.md`
- MIT 라이선스
- PR 템플릿 (`.github/PULL_REQUEST_TEMPLATE.md`)

[Unreleased]: https://github.com/Cho-D-YoungRae/superglossary/compare/v0.5.0...HEAD
[0.5.0]: https://github.com/Cho-D-YoungRae/superglossary/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/Cho-D-YoungRae/superglossary/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/Cho-D-YoungRae/superglossary/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/Cho-D-YoungRae/superglossary/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/Cho-D-YoungRae/superglossary/releases/tag/v0.1.0

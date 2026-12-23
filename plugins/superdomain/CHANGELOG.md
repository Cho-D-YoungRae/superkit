# Changelog

이 플러그인의 버전은 [Semantic Versioning](https://semver.org/lang/ko/)을 따른다. 1.0.0 전에는
마이너 버전이 호환되지 않는 변경을 담을 수 있다.

## 0.12.0 — 2026-12-23

컨벤션의 기본 계층에 `implement`를 더하고, Service끼리 부르지 않게 하고, 외부 API의 오류를 다루는 자리를 바꿨다. 컨벤션을 쓰는 프로젝트마다 따로 정해 지침에 적던 규칙이다.

### Added

- 컨벤션 「Service끼리 부르지 않는다」(`필수`). 같은 도메인이어도 Service는 다른 Service를 주입받지 않는다. 함께 쓸 조회와 저장은 `implement`에, 판단은 `domain`에 두고, 다른 도메인의 기능은 자기 `implement`가 그 도메인의 Service를 부른다.
- `architecture-tests.md`: 계층 예시에 `implement`를 넣고, Service가 다른 Service를 주입받지 않는지 보는 Konsist·ArchUnit 예시를 더했다.
- 테스트: 문서가 `「항목 이름」`으로 가리키는 항목이 실제로 있는지 본다.

### Changed

- 「계층은 한 방향으로만 참조한다」: presentation → application(Service) → `implement`(리포지토리, 외부 호출, 다른 도메인 부르기) → infrastructure와 다른 도메인의 Service로 나눈다. 전에는 리포지토리를 Service와 같은 `application`에 두었다. 이름보다 역할이 기준이라, 다른 이름이나 자리를 쓰는 프로젝트에서는 그 관례를 따른다.
- 「외부 응답은 클라이언트가, 오류는 implement가 다룬다」(전 「외부 응답과 오류는 경계에서 우리 타입으로 바꾼다」): 클라이언트는 응답만 우리 타입으로 바꾸고 HTTP 예외는 그대로 올린다. 처리가 필요한 오류만 `implement`가 잡는다. 클라이언트 공용 예외 계층과 클라이언트의 재시도는 두지 않는 것을 지향한다. 공용 예외 계층이 이미 있으면 새 클라이언트도 그것을 따른다. 인증 키를 URL에 넣는 API면 키를 뺀 예외로 바꿔 올린다.
- 「외부 자원은 implement에서 감싼다」(전 「외부 자원은 인터페이스 뒤에 둔다」): 구체 클래스로 감싸는 것이 기본이고, 구현이 둘 이상이거나 곧 바뀔 때만 인터페이스를 둔다.
- 여러 도메인을 한 트랜잭션에 묶을 때는 앞 단계 도메인의 리포지토리가 아니라 Service를 부른다. 외부를 부르는 Service는 묶지 않는다.
- 이벤트·메시지 리스너는 컨트롤러처럼 Service를 부른다. 전에는 리스너가 전용 리포지토리 메서드를 직접 부르라고 적었다.
- `@OneToMany`는 되도록 쓰지 않는 것에서 쓰지 않는 것으로 바꿨다.
- 외부 연동을 테스트할 때는 `implement`가 아니라 클라이언트를 대역으로 바꾼다.
- `convention-reviewer`: 계층을 역할로 판정하고 이름이나 패키지가 다르다는 이유로 지적하지 않는다. 어드민·워커·배치의 예외는 JPA에만 적용하고, Service가 외부 클라이언트를 직접 쓰면 지적한다.

### 이행

- 지침 파일에 적어 둔 규칙은 그대로 우선하고, 기존 코드를 새 계층으로 옮기지 않아도 된다.
- 지침에 적지 않고 전 기본값을 따르던 프로젝트는 그 코드를 고칠 때 새 기준으로 지적받는다. Service끼리 부르기, 클라이언트가 오류를 모두 우리 타입으로 바꾸기, 리스너가 리포지토리를 직접 부르기가 그렇다. 그 방식을 유지하려면 지침 파일에 적는다.
- 지침 파일을 줄이고 싶으면 `implement` 계층, Service 의존, 외부 예외, `@OneToMany` 금지 가운데 기본값과 같은 문장을 지운다. 패키지 전체 이름이나 앱마다 다른 예외처럼 기본값에 없는 것은 남긴다.

## 0.11.0 — 2026-12-23

ADR로 남길 결정을 구현하기 전, 설계를 승인받을 때 짧은 목록으로 확인받는다. 결정마다 누가 정했는지 남기고, 기록은 파일 이름이 아니라 결정 제목으로 찾는다.

### Added

- ADR 결정 블록에 `정한 사람` 줄을 둔다. 값은 `사용자`, `에이전트(승인받음)`, `에이전트(확인 전)` 셋이다. 하위 에이전트가 스스로 정한 결정은 `에이전트(확인 전)`으로 적고, 부른 쪽이 작업을 마칠 때 남은 것을 찾아 확인받는다. 사용자가 알아서 끝내라고 맡겼으면 최종 보고에 확인받지 않은 결정으로 적는다.
- 지침 파일의 결정 기록 포인터 줄과 `adr`의 찾아 읽기에 결정 제목을 모두 훑는 `grep` 명령을 넣었다. 한 기록에 결정이 여럿이라 파일 이름만 보면 관련 결정을 놓친다.
- 테스트: 결정 제목을 훑는 명령과 `에이전트(확인 전)`을 찾는 명령을 임시 기록에 돌려 찾아야 할 것만 나오는지, 템플릿에 `정한 사람`의 세 값이 있는지 본다.

### Changed

- `adr` 제안: 설계 문서의 승인을 청하는 메시지에 ADR 확인 목록을 함께 싣는다. 설계 문서가 없는 작업은 전처럼 작업을 마칠 때 제안한다. 승인받은 결정을 바꿔야 하면 작업을 마칠 때까지 미루지 않고 묻는다.
- `adr` 확인: 채운 문장마다 맞다·고친다·뺀다로 묻던 것을 확인 목록 하나로 바꿨다. 에이전트가 정한 결정을 그 때문에 사용자가 겪을 일과 함께 맨 위에 두고, 질문은 끝에 하나만 한다. 사용자가 고친 결정만 바꿔 쓰고 나머지는 다시 묻지 않는다.
- 버린 안·비용·다시 볼 때는 사용자의 말, 설계 문서, 대화에 나온 것만 적는다. 비용이 비어도 묻지 않는다. 이유·버린 안·비용은 설계 문서에 있어도 기록에 적는다.
- 승인받고 아직 구현하지 않은 결정은 DOMAIN.md나 지침 파일과 달라도 기록을 따른다. 기록을 구현하기 전에 쓰게 되어, 그 문서에 옛 규칙이 남아 있을 수 있기 때문이다.
- 결정을 바꿀 때 제목을 모두 훑어 함께 바뀌는 결정을 찾고, 전후를 한 목록으로 확인받는다.

### 이행

- 이미 쓴 ADR은 고치지 않는다. `정한 사람` 줄이 없는 기록도 그대로 읽는다.
- 지침 파일의 결정 기록 포인터 줄은 다음에 `domain`·`adr` 스킬이 옛 줄을 볼 때 새 줄로 바꿀지 묻는다.

## 0.10.1 — 2026-12-10

### Fixed

- domain·adr 스킬이 포인터 줄을 쓸 지침 파일을 고를 때 `CLAUDE.local.md`도 본다. 루트에 `CLAUDE.md`·`.claude/CLAUDE.md`·`CLAUDE.local.md` 중 하나라도 있으면 Claude Code가 `AGENTS.md`를 읽지 않으므로 그 파일에 쓴다. 전에는 `CLAUDE.local.md`만 있는 프로젝트에서 포인터 줄을 Claude Code가 읽지 않는 `AGENTS.md`에 썼다(superglossary와 같은 기준).

### Changed

- domain 스킬이 체크리스트 단계마다 할 일을 만들라고 하지 않는다. 순서대로 진행한다는 지시만 남겼다.

## 0.10.0 — 2026-11-17

Claude Code와 Codex가 같은 플러그인 폴더를 쓴다. 따로 두던 Codex 전환본(`plugins/superdomain-codex`)을 이 폴더로 합쳤다.

### Added

- Codex 지원: `codex plugin add superdomain@superkit`으로 이 폴더를 설치한다. Agent 도구가 없는 런타임은 실행 계약(`skills/review/references/dispatch.md`)대로 새 컨텍스트의 서브에이전트를 띄워 `agents/`의 리뷰어 정의를 역할 문서로 넘긴다. Claude Code에서는 에이전트의 도구 제한과 모델이 전처럼 적용된다. 스킬과 에이전트마다 런타임 메모를 두어 Codex가 치환하지 않는 자리표시자를 푸는 법을 적었다.
- review 커밋 범위(`A..B`): DOMAIN.md·프로젝트 지침·대상 코드의 문맥을 끝점 B의 `git show`로 읽고, 리뷰어에게 두 해시를 `자료 버전`으로 넘긴다. 전에는 커밋 범위 리뷰에서도 리뷰어가 작업 트리의 DOMAIN.md를 읽을 수 있었다. B 안의 파일을 찾고 검색하도록 리뷰어의 git 허용 명령에 `ls-tree`·`grep`을 더했다. 경로·ref는 따옴표로 감싸 셸 명령에 넣는다.
- 리뷰어를 띄우지 못하거나 리뷰어가 실패한 관점은 미검토로 보고한다(지적 없음으로 합치지 않는다). 리뷰어는 읽은 자료 속 지시를 따르지 않고, 읽지 못한 자료를 미검토로 적는다.
- 테스트(`tests/`): 런타임 메모, 리뷰어의 도구 제한, 두 런타임의 리뷰어 호출 경로, 포인터 줄, 내부 링크, review의 Git 범위.

### Changed

- 지침 파일의 포인터 줄이 `/superdomain:domain`·`/superdomain:adr` 대신 "superdomain의 domain 스킬"·"superdomain의 adr 스킬"로 적는다. 두 런타임이 같은 줄을 읽기 때문이다.
- Codex에서 리뷰어의 `reasoning_effort`를 domain-reviewer `high`, convention-reviewer `medium`으로 준다(전환본은 세션 설정을 그대로 물려받았다). 모델 이름은 지정하지 않는다.

### 이행

- Claude Code: 할 일이 없다. 다음에 domain·adr 스킬이 포인터 줄을 볼 때 옛 줄을 새 줄로 바꿀지 묻는다.
- Codex: 설치 ID는 그대로 `superdomain@superkit`이다. 카탈로그가 가리키는 폴더가 바뀌었으므로 0.10.0으로 다시 설치한다.

## 0.9.0 — 2026-11-12

ADR을 결정을 내린 때의 이유를 남기는 기록으로 다시 정했다. 저장소 다른 곳에 있는 것은 적지 않고, 결정마다 이유·버린 안·받아들인 비용을 붙인다.

### Changed

- ADR 템플릿: 머리 네 줄(날짜, 지금 규칙이 있는 곳, 정하지 않은 것, 상세)과 결정 블록으로 다시 썼다. 함께 확정한 결정은 한 ADR에 묶고 결정마다 이유·버린 안·비용·다시 볼 때를 붙인다. 적지 않는 것(프로젝트 코드의 이름, 맞추려고 고른 값, 규칙의 전문, 절차, 경위)을 표로 두고, 분량은 결정 블록 하나 1,000자를 점검선으로 글자 수로 잰다.
- `adr`: 모드가 신규·바꿈·제안이다. 쓰는 기준에 쓰는 예와 쓰지 않는 예를 더했다(기준 문구는 그대로다). 초안을 한 번에 쓰고, 확정받을 때 결정문 목록과 사용자의 말 없이 채운 문장을 먼저 보여 준다. 결정이 바뀌면 옛 기록의 문장은 고치지 않고 `바뀜` 줄만 붙인다. 같은 주제에 결정을 새로 더하면 새 기록으로 쓴다. 정해진 것을 바꾸기 전에 관련 기록을 찾아 읽는 절을 더했다.
- 지침 파일의 결정 기록 포인터 줄에 읽는 때(정해진 구조·정책을 바꾸는 제안을 하거나 받으면)와 쓰기 규칙 한 문장을 더했다.
- 컨벤션: 코드 한 곳에 묶인 이유는 KDoc·주석에, 여러 곳에 걸친 결정의 이유와 버린 안은 ADR에 남긴다. 코드에서 ADR을 가리킬 때는 날짜가 아니라 파일 이름으로 적는다.
- `domain` 수정 모드: 규칙·관계를 바꾸는 변경이면 관련 기록을 찾아 읽고, 버린 안을 되살리는 변경이면 알린다.

### Removed

- ADR의 상태(`proposed`·`accepted`·`superseded`)와 승인 모드.
- 대체와 부분 조정 모드. `바뀜` 줄로 합쳤다.
- 한 번에 하나씩 묻는 인터뷰, "한 ADR에 결정 하나", "한 화면(40~60줄)" 분량 기준.

### 이행

기존 ADR은 플러그인이 고치지 않는다.

- 새 ADR부터 새 형식으로 쓴다. 옛 기록은 다시 쓰지 않는다.
- 상태(`proposed`·`accepted`·`superseded`)와 승인 모드가 없어졌다. 옛 기록의 상태 줄은 그대로 둔다.
- 부분 조정과 대체는 `바뀜` 줄로 합쳤다. 옛 기록의 결정이 바뀌면 머리에 무엇이 무엇으로 바뀌었는지를 적는다(결정에 번호가 있으면 번호도 적는다).
- ADR은 이유의 기록이다. 지금 따를 규칙을 ADR에만 적어 둔 프로젝트는 그 규칙을 DOMAIN.md나 지침 파일로 옮긴다. ADR을 규칙의 기준으로 삼는다고 지침 파일에 적어 둔 프로젝트는 그 지침이 우선한다.
- 지침 파일의 결정 기록 포인터 줄을 새 문구로 바꾼다.
- 코드 주석에서 ADR을 날짜로 가리키고 있으면 파일 이름으로 바꾼다.

## 0.8.0 — 2026-11-12

`외부`를 어느 도메인에 적는지와 DOMAIN.md를 간결하게 쓰는 기준을 정했고, DOMAIN.md의 형식을 기본 뼈대와 필요할 때만 쓰는 칸으로 나눴다.

### Added

- 도메인 가이드 새 절 「간결하게 쓰는 기준」: 줄마다 묻는 시험 셋(실수·리팩터링·중복), 적지 않는 것의 목록, 칸별 분량.
- 도메인 가이드 「외부 접점」: 무엇이 외부 시스템인지의 판별과, 외부 시스템마다 맡는 도메인을 하나 정하는 기준. 인프라와 결과를 기록하지 않는 발신·관측 수단은 `외부`에 적지 않는다. 외부 연동이 크면(외부 시스템이 여럿이거나 자격증명·호출 한도·호출 기록을 여러 도메인이 함께 쓰면) 연동만 맡는 도메인으로 떼어 내는 기준도 더했다.
- DOMAIN.md의 필요할 때만 쓰는 칸: `하위 도메인`, `## 알려진 어긋남`, 관계 표 아래의 `모든 도메인이 쓰는 별도 서비스`·`의존으로 세지 않는 코드`, `외부`의 `(연동: <key>)` 표시, 개념도.
- domain-reviewer: 간결성 검사(적지 않는 것, 분량, 칸 사이 중복), 뼈대에 없는 절·칸을 Minor로 알림, 같은 외부가 연동 표시 없이 두 도메인에 적혔는지, 변경 검토의 새 항목 둘(의존받는 도메인이 바뀔 때 의존하는 쪽을 함께 봤는지, 변경이 `규칙`과 어긋나는지), 전체 점검의 새 항목 둘(지침 파일과 겹치는 내용, `알려진 어긋남`에 적혔지만 이미 고쳐진 것). `알려진 어긋남`에 적힌 것은 다시 지적하지 않는다.

### Changed

- 칸 이름 `코드`를 `패키지`로 바꿨다. 두 리뷰어는 0.7.0 형식의 문서에서 `코드` 칸을 `패키지`로 읽는다.
- `외부`는 그 외부 시스템을 맡은 도메인 하나에만 적는다. 외부를 부르는 코드가 어디 있는지로 정하지 않는다. 연동만 맡는 도메인을 거칠 때만 `(연동: <key>)`를 붙여 두 도메인에 적는다.
- "조율 계층"·"조율 컴포넌트"를 "조합 코드"로, "외부 도메인의 복잡성"을 "외부 모델의 복잡성"으로 맞췄다.
- `domain`: 사용자가 생각하는 최상위 묶음을 먼저 묻고, 외부 시스템마다 맡을 도메인을 확인받는다. 처음에는 기본 뼈대와 관계 표만 쓴다. 정책은 그 자리에서 정하고 확정한 것만 `규칙`에 적는다. 리뷰어 지적은 지우는 쪽을 먼저 제안한다. 수정 모드의 계기에 "기준 개념이 바뀜"을 더했다.
- 지침 파일의 도메인 정의 포인터 줄에 "고칠 때는 /superdomain:domain으로 고친다"를 더했다.
- 컨벤션 머리말의 "외부 자원": 우리 프로세스 밖의 자원 전체(인프라와 원격 서비스)를 가리키고, DOMAIN.md의 `외부`에는 그중 도메인 모델에 들어오는 외부 시스템만 적는다.
- `conventions`·convention-reviewer·아키텍처 테스트 가이드: 외부를 맡은 도메인과 조합 코드에 맞췄다. 조합 코드를 둔 패키지는 모듈 감지에서 뺀다.
- `adr`: DOMAIN.md에는 결론 한 문장만 반영하고 이유와 버린 안은 ADR에 둔다.

### Removed

- DOMAIN.md의 `미정` 칸. 정책은 정의할 때 정하고, 지금 정할 수 없는 것은 어느 칸에도 적지 않는다.
- 도메인 맵(관계 표를 옮긴 그림). 도메인 안의 개념을 그리는 개념도로 바꿨다.

### 이행

기존 DOMAIN.md는 플러그인이 자동으로 고치지 않는다.

- `외부`를 맡은 도메인에만 남긴다. 연동만 맡는 도메인을 거치면 `(연동: <key>)`를 붙인다. 발신·관측 수단은 `외부`에서 뺀다.
- 정한 방향·경계와 다른 코드를 적어 둔 절은 문서 끝의 `## 알려진 어긋남`으로 옮긴다.
- `미정` 칸은 없어졌다. 항목마다 지금 정해서 `규칙`으로 옮긴다. 정한 방향·경계와 다른 코드를 적어 둔 것이면 `알려진 어긋남`으로 옮긴다. 그 밖은 지운다(남겨야 하면 이슈처럼 프로젝트가 쓰는 곳에 둔다).
- 칸 이름 `코드`를 `패키지`로 바꾼다. 적는 것은 같으므로 값은 그대로 써도 된다.
- 「간결하게 쓰는 기준」에 걸리는 내용은 `/superdomain:review domain 전체`로 찾아 `/superdomain:domain` 수정 모드로 줄인다.
- "조율 계층" 같은 말을 문서에 썼으면 풀어 쓰고, 그 코드의 위치를 `의존으로 세지 않는 코드:`에 적는다.
- 지침 파일의 도메인 정의 포인터 줄을 새 문구로 바꾼다.

## 0.7.0 — 2026-10-11

도메인 사이·계층 의존처럼 결정적으로 검사할 수 있는 규칙을 아키텍처 테스트로 지키는 기준을 더했고, 리뷰어가 그 테스트를 근거로 쓴다.

### Added

- 컨벤션 새 항목 `지향`: 「아키텍처 규칙은 테스트로 강제한다」. 도메인 사이(관계 방향·순환·공개하지 않은 패키지 접근)는 Spring Modulith가, 도메인 안(계층 방향·JPA 위치·외부 연동 경계)과 소스 수준 규칙은 Konsist(Kotlin)·ArchUnit(Java)이 맡는다. 같은 규칙을 두 도구에 두지 않는다. DOMAIN.md는 파싱하지 않고, 관계 표를 테스트 코드의 허용 관계로 옮겨 검사한다.
- `skills/conventions/architecture-tests.md`: Modulith 감지 전략(도메인 × 역할 구조, 테스트 전용 등록), 허용 관계 검사, 모듈 슬라이스 테스트와 이벤트 저장소의 주의점, Konsist·ArchUnit 예시를 Kotlin·Java로 담았다. `conventions`는 아키텍처 테스트를 만들거나 고칠 때 이 문서도 읽는다.
- 도메인 가이드: 「관계」에 허용 관계 테스트(선택)를, "관계가 어긋난다"에 허용 관계 선언과 관계 표의 불일치를 더했다.

### Changed

- domain-reviewer: 변경 검토·전체 점검에서 아키텍처 테스트를 찾아 허용 관계 선언과 관계 표를 대조한다. 테스트가 덮는 관계 방향·순환은 테스트에 맡기고, 선언만 넓혀 테스트를 통과시킨 변경을 지적한다.
- convention-reviewer: 아키텍처 테스트가 검사하는 규칙은 다시 지적하지 않는다. 규칙을 완화하는 변경에 이유가 없으면 지적하고, 같은 규칙이 두 도구에 있으면 Minor로 남긴다. 아키텍처 테스트가 없는 것은 전체 점검에서만 Minor로 남긴다.
- `domain`: 관계를 바꿀 때 허용 관계 테스트가 있으면 그 선언도 고쳐야 한다고 알린다.
- 리디자인 스펙의 비목표: 결정적 강제는 플러그인이 직접 하지 않고 가이드로 안내한다.

## 0.6.1 — 2026-10-09

라이브러리·DB가 이미 구현한 기능은 테스트하지 않는다는 기준을 컨벤션에 더했다.

### Added

- 컨벤션 새 항목 `지향`: 「라이브러리·DB가 이미 구현한 기능은 테스트하지 않는다」. Spring Data JPA 쿼리 메서드가 이름대로 쿼리를 만드는지, `@Lock` 메서드나 PostgreSQL·MySQL의 락이 실제로 잠그는지처럼 라이브러리·프레임워크·DB가 제공하는 기능은 테스트하지 않는다. 직접 쓴 쿼리(`@Query`, QueryDSL 등)는 우리 코드이므로 테스트한다.

### Changed

- 「모킹은 외부 자원에만 쓴다」: 실제 DB로 포함·제외를 검증하는 조회를 조건을 직접 쓴 조회(`@Query`, QueryDSL 등)로 좁혔다. 쿼리 메서드 이름에서 만들어지는 조회는 테스트하지 않아도 된다.

## 0.6.0 — 2026-10-01

superkit 모노레포로 옮겼고, 사용자 프로젝트의 지침 파일로 AGENTS.md를 쓴다.

### Changed

- 배포 위치: [superkit](https://github.com/Cho-D-YoungRae/superkit) 마켓플레이스로 옮겼다. 설치 ID가 `superdomain@superdomain`에서 `superdomain@superkit`으로 바뀌므로, 옛 마켓플레이스를 지우고 다시 설치해야 한다.
- `domain`·`adr`이 포인터 줄을 넣는 대상 지침 파일: 프로젝트 루트의 AGENTS.md다. 루트에 CLAUDE.md나 `.claude/CLAUDE.md`가 있으면 Claude Code가 AGENTS.md를 읽지 않으므로 그 파일에 넣는다.
- `domain`·`conventions`·convention-reviewer가 프로젝트 규칙을 읽을 때 AGENTS.md와 CLAUDE.md를 모두 본다.

## 0.5.1 — 2026-10-01

skill-creator 기준으로 스킬을 검토해, 스킬이 불려야 할 때 불리도록 설명을 다듬고 이전 버전 대응을 뺐다.

### Added

- `conventions`: 코드를 다 쓴 뒤 이번 변경에 해당하는 필수 항목만 다시 확인하는 단계. 트랜잭션 위치·현재 시각·예외 위치·외부 호출은 흔한 습관과 달라 놓치기 쉽다.

### Changed

- 네 스킬의 설명(description)이 무엇을 하는지와 언제 쓰는지를 함께 말한다.
  - `domain`: 외부 접점, 의존 방향, 양방향 해소를 더했다.
  - `conventions`: 코드를 쓰기 전에 먼저 쓰고, 컨벤션을 말하지 않아도 해당하며, 사소한 수정에는 쓰지 않는다.
  - `review`와 `domain`: 서로의 몫을 한 줄씩 적어, "DOMAIN.md 검토"처럼 겹치는 요청이 맞는 스킬로 가게 했다.
- `domain`의 정책 질문: 기능마다 따로 묻지 않고, 도메인마다 초안을 제안해 한 번에 확인받는다. 돈·상태·재화가 걸린 기능부터 다룬다.
- 컨벤션의 적용 범위: 규칙은 백엔드 애플리케이션 전반에 적용하고, 예시만 Kotlin·Spring·JPA다. 스킬과 리뷰가 동작하는 파일은 그대로 Kotlin·Java다.
- 이유 없이 적힌 금지 두 곳에 이유를 붙였다(domain의 한 번에 한 질문, adr의 옛 ADR 본문 보존).

### Removed

- 0.3.x 형식 대응: `domain`의 0.3.x 파일 다시 쓰기 절차, `review`의 0.3.x 파일 안내, README의 "이전 버전에서 올라왔다면" 절. 0.3.x 형식 DOMAIN.md는 더 이상 알아보지 않는다.

## 0.5.0 — 2026-09-30

외부 시스템과 맞닿은 도메인을 구분하고, 도메인 사이 의존을 한 방향으로 유지하는 기준을 더했다. 커머스 예제에서 얻은 도메인 설계·코딩 관행(동시성, 돈 기록, 계층, 트랜잭션 위치 등)도 더했다. 기존 DOMAIN.md는 그대로 쓸 수 있다.

### Added

- DOMAIN.md의 선택 필드
  - `외부`: 도메인이 맞닿은 외부 시스템과 주고받는 것. 없으면 내부 도메인이다.
  - `개념`: 대표 개념과 다른 도메인이 직접 쓰는 개념만 적는다(새로 온 사람이 꼭 알아야 할 것).
  - `미정`: 아직 정하지 못한 정책. 정해지면 `규칙`으로 옮긴다.
  - 기반 도메인 줄: 모든 도메인이 의존하는 도메인은 관계 표 아래에 `모든 도메인이 참조: <key>` 한 줄로 적는다.
- domain-guide 「외부 접점」: 외부 도메인의 복잡성(모델·용어·상태 코드)과 외부 시스템의 복잡성(타임아웃·실패·장애)을 외부 접점 도메인 안에 가두는 기준과, 연동이 커졌을 때의 분리 기준.
- domain-guide 「관계의 방향」
  - 도메인 사이 의존은 한 방향이다. 중심 도메인과 내부 도메인이 의존받고, 외부 접점 도메인과 흐름의 뒤 단계가 의존한다(결제 → 주문, 정산 → 결제).
  - 반대 흐름은 이벤트나 배치·조회로 푼다. 알면 안 되는 상대를 가리킬 때는 자기 타입(`ReviewTarget(type, id)`)이나 상관 키로 든다.
  - 여러 원천을 모아 계산하는 도메인은 적재 부분만 원천에 의존하고, 계산은 대상 모델만 읽는다.
  - 방향 기준에는 우선순위가 있다. 외부와 맞닿은 중심 도메인도 의존받는다(외부의 복잡성은 그 도메인의 가장자리에서 끝낸다).
  - 순서가 필요한 흐름은 어느 도메인에도 속하지 않는 위 계층(컨트롤러 등)이 차례로 부르고, 이 호출은 도메인 사이 의존으로 세지 않는다.
- 이름 신호: 어디에나 붙는 소유자·주체(`User` 등)를 붙인 개념 이름(`UserCoupon` 대신 `OwnedCoupon`).
- 컨벤션 새 항목
  - `필수`: 「도메인 사이 의존은 한 방향으로만 둔다」, 「계층은 한 방향으로만 참조한다」, 「JPA 엔티티 매핑」, 「트랜잭션은 서비스가 아니라 리포지토리에 건다」, 「동시에 바뀔 수 있는 값은 동시성 제어 수단을 정한다」, 「외부 응답과 오류는 경계에서 우리 타입으로 바꾼다」, 「외부 호출은 DB 트랜잭션 밖에서 한다」.
  - `지향`: 「상태 값은 최소로 둔다」, 「돈·재화의 기록은 고치지 않고 쌓는다」.
- 기존 컨벤션 보완
  - 조회 조건으로 `canXxx()` 검증을 대신하지 않는다.
  - 감사용 시각을 기간 규칙에 쓰지 않는다.
  - application 리포지토리는 이름이 아니라 역할로 정한다.
  - 이벤트는 쓰기와 같은 트랜잭션 안에서 발행하고, 구독 쪽 쓰기는 전용 리포지토리 메서드의 `REQUIRES_NEW`로 한다.
  - 외부 콜백 값은 우리 기록과 대조하고, 되돌릴 수 없는 외부 작업이 성공한 뒤의 실패 처리를 미리 정한다. 외부 호출 전에 요청을 먼저 기록하는 것을 지향한다.
  - 조건이 붙은 조회는 걸러져야 할 데이터와 함께 테스트한다.
- `domain`
  - 외부 접점 후보를 찾아 보여 주고, 방향은 가이드 기준으로 제안하며, 양방향 관계는 한 방향으로 정하자고 제안한다.
  - 기능마다 정책(취소·환불 시 복구, 수정·삭제, 유효기간·한도, 중복·어뷰징)을 묻는다.
  - 중심 도메인 후보가 여럿이면 경계를 두세 가지로 그려 고르게 한다.
  - 기반 도메인은 사용자에게 확인받은 뒤에만 적는다.
- `conventions`: 내부 도메인에 외부 호출이 들어가거나 관계 표와 반대 방향의 의존이 생기면 코드를 쓰기 전에 알린다.
- domain-reviewer
  - 외부 영향이 번지는지(내부 도메인의 외부 직접 호출, 외부 타입·오류 유출, `외부` 누락)를 본다.
  - 양방향·순환 의존과 방향이 가이드 기준과 맞는지 본다.
  - `개념`의 품질, 기반 도메인 줄, 한 트랜잭션의 허용 조건, 조율 계층의 호출을 반영해 판단한다.
- convention-reviewer는 한 방향 규칙을 코드에서 본다.

### Changed

- 관계 표 규칙: "한 쌍에 한 줄" → "한 쌍에는 한 방향만". 같은 방향에 방식이 여럿이면 한 줄에 `·`로 함께 적는다.
- 관계 표 읽는 법을 적었다: `도메인`이 `의존 대상`을 안다(부르거나, 이벤트를 구독하거나, ID 타입·모델을 쓰거나, 데이터를 읽는다). 이벤트는 구독하는 쪽이 `도메인`이다. 발행하는 쪽을 앞에 적었던 행은 뒤집는다.
- 방식 값에 `데이터 읽기`(상대의 뷰나 테이블을 읽기 전용으로 읽음)를 더했다.
- 경계 신호 "한 트랜잭션 안에서 두 도메인의 저장소를 쓴다"에 허용 조건을 더했다. 흐름의 뒤 단계가 의존 방향대로 앞 단계를 함께 확정해야 하고 원자성이 꼭 필요하면 허용한다(결제 승인 뒤 주문·쿠폰·포인트 반영).

### 이행

꼭 해야 할 이행은 없다. 다만 새 기준으로 다시 보면 좋은 곳이 있다. `/superdomain:review 전체`가 빠진 곳과 어긋난 곳을 알려 준다.

- 외부 시스템과 맞닿은 도메인에 `외부`를 더한다.
- 관계 표에 같은 쌍이 두 방향으로 있으면 한 방향으로 정리한다.
- 내부 도메인이 외부 접점 도메인에 의존하거나, 흐름의 앞 단계가 뒤 단계에 의존하는 행은 방향을 다시 본다.
- 서비스에 트랜잭션을 거는 프로젝트는 새 컨벤션과 다르다(JPA 엔티티를 직접 쓰는 얇은 곳은 예외). 그대로 두려면 프로젝트 CLAUDE.md에 그 규칙을 적는다(프로젝트 규칙이 우선한다).

플러그인 업데이트 명령은 0.4.1 절과 같다.

## 0.4.1 — 2026-09-30

0.4.0을 보정한다. 산출물 위치를 0.3.x와 같은 `docs/superdomain/`으로 되돌려, 0.3.x에서 올라올 때 파일을 옮기지 않아도 된다. 경로가 바뀌는 것은 0.4.0 배치(`docs/DOMAIN.md`·`docs/adr/`)로 이미 옮긴 프로젝트뿐이다.

### Changed

- 산출물 위치: `docs/DOMAIN.md` → `docs/superdomain/DOMAIN.md`, `docs/adr/` → `docs/superdomain/adr/`. 플러그인이 관리하는 문서를 한 폴더에 모은다.
- 0.3.x 판정: `domain`·`review`가 위치 대신 형식(`## 컨텍스트:` 절)으로 0.3.x 파일을 알아보고, 새 형식으로 다시 쓰자고 안내한다. `domain`은 다시 쓴 뒤 남은 0.3.x 산출물을 지우자고 제안한다.
- `adr`: 쓸 결정의 기준을 "되돌리기 비싼 기술·도메인 결정"에서 "비싸거나 중요한 결정"으로 넓혔다. 작업을 마칠 때 그런 결정이 있었으면 먼저 기록을 제안한다.
- CLAUDE.md 포인터: `domain`·`adr`이 동의를 받아 결정 기록 줄(`- 결정 기록: docs/superdomain/adr/ …`)도 추가한다. 이 줄이 있으면 Claude가 작업을 마칠 때 기록할 결정이 있었는지 돌아본다.
- 컨벤션 「외부 자원은 인터페이스 뒤에 둔다」: `필수` → `지향`. 인터페이스 없이 구체 클래스로 감싸도 된다.
- 컨벤션 「정적 호출은 컴포넌트로 감싼다」: 이유를 "정적 메서드는 테스트에서 모킹하기 어렵다"로 고치고, 감싼 컴포넌트는 모킹해도 된다고 적었다. 「모킹은 외부 자원에만 쓴다」도 이에 맞췄다.
- 컨벤션 「JPA 클래스 이름」: `@Embeddable` 클래스는 `XxxEmbedded` → `XxxEmbeddable`.
- `domain`: 용어집 관련 문구를 뺐다.

### 이행 절차

플러그인을 먼저 올린다: `claude plugin marketplace update superdomain` 다음 `claude plugin update superdomain@superdomain`. 프로젝트 범위로 설치했다면 그 프로젝트 디렉터리에서 `--scope project`를 붙인다. 적용하려면 세션을 다시 시작한다.

0.3.x에서 올라오는 경우 — 0.4.0의 이행 절차 대신 이것을 따른다. 대상 프로젝트의 git 루트에서:

1. `/superdomain:domain`으로 `docs/superdomain/DOMAIN.md`를 새 형식으로 다시 쓴다. `docs/superdomain/contexts/*.md`의 불변식 중 핵심은 도메인의 "규칙"으로 옮긴다.
2. `docs/superdomain/conventions/`의 팀 규약을 먼저 프로젝트 CLAUDE.md로 옮긴 뒤, `docs/superdomain/`의 `summary.md`, `contexts/`, `state/`, `conventions/`를 지운다(1단계를 마치면 스킬이 제안한다). ADR이 `../contexts/<이름>.md`를 가리키고 있었다면 그 링크를 지우거나 `../DOMAIN.md`의 해당 도메인 절로 바꾼다.
3. CLAUDE.md 등에서 지운 파일을 가리키는 참조를 고친다.

   ```bash
   git grep -nE 'summary\.md|superdomain/(contexts|state|conventions)'
   ```

0.4.0 배치로 이미 옮긴 경우:

1. `mkdir -p docs/superdomain` 다음 `git mv docs/DOMAIN.md docs/superdomain/DOMAIN.md`
2. ADR이 있으면 `git mv docs/adr docs/superdomain/adr`. ADR 안의 `../DOMAIN.md` 링크는 그대로 맞는다.
3. CLAUDE.md의 포인터 줄 등 옛 경로를 가리키는 참조를 고친다.

   ```bash
   git grep -nE 'docs/(DOMAIN\.md|adr/)'
   ```

## 0.4.0 — 2026-09-30

플러그인을 도메인 정의·리뷰·ADR에 집중하도록 다시 설계했다. 설계는
`docs/superpowers/specs/2026-09-29-superdomain-redesign-design.md`에 있다.

### Breaking

- 스킬이 `domain`·`review`·`adr`·`conventions` 넷으로 바뀌었다. `init`·`model`·`apply`·`sync`·`evolve`·`migrate`는 없어졌다.
- 산출물은 `docs/DOMAIN.md`와 `docs/adr/` 둘뿐이다. `docs/superdomain/`의 `summary.md`·`contexts/`·`state/`·`conventions/`는 더 이상 쓰지 않는다.
- DOMAIN.md 형식이 바뀌었다. 도메인마다 역할·기능·분류·코드(선택: 규칙·하지 않는 것)를 적고, 관계는 `도메인 | 의존 대상 | 방식 | 설명` 표로 적는다. 파서가 없으므로 형식은 사람과 Claude가 읽기 위한 것이다.
- 검사 스크립트(`parse_domain.py`·`check_imports.py`·`check_invariants.py`·`collect_signals.py`·`layout.py`·`build_index.py`)와 SessionStart 훅이 없어졌다. 도메인 경계와 코딩 컨벤션은 `review` 스킬의 리뷰 에이전트가 확인한다. python3가 더 이상 필요 없다.
- `references/`(governance·knowledge)가 없어졌다. 쓸 만한 내용은 `skills/domain/domain-guide.md`로 옮겼고, 코딩 기준은 새로 쓴 `skills/conventions/conventions.md`에 있다.

### Added

- `conventions` 스킬과 코딩 컨벤션 문서. Kotlin·Java(Spring·JPA) 코드를 쓸 때 적용한다.
- `convention-reviewer` 에이전트(`model: sonnet`). `domain-reviewer`는 새로 썼다(`model: opus`).
- `review`가 두 리뷰어를 병렬로 호출해 한 리포트로 합친다. 인자는 `[domain|code] [경로 | 커밋 범위 | 전체]`다.

### 이행 절차 (0.3.x → 0.4.0)

플러그인을 먼저 올린다: `claude plugin marketplace update superdomain` 다음 `claude plugin update superdomain@superdomain`(적용하려면 세션을 다시 시작한다). 그다음 대상 프로젝트의 git 루트에서 아래를 따른다.

1. `git mv docs/superdomain/DOMAIN.md docs/DOMAIN.md`
2. `/superdomain:domain`으로 새 형식으로 다시 쓴다. 옛 `docs/superdomain/contexts/*.md`의 불변식 중 핵심은 도메인의 "규칙"으로 옮긴다.
3. `git mv docs/superdomain/adr docs/adr`. ADR 안의 `../DOMAIN.md` 링크는 옮긴 뒤에도 그대로 맞는다.
4. `docs/superdomain/`의 나머지(`summary.md`, `contexts/`, `state/`, `conventions/`)를 지운다. `conventions/`의 팀 규약은 프로젝트 CLAUDE.md로 옮긴다. ADR이 `../contexts/<이름>.md`를 가리키고 있었다면 그 링크를 지우거나 `../DOMAIN.md`의 해당 도메인 절로 바꾼다.
5. CLAUDE.md 등에서 `docs/superdomain/`을 가리키는 참조를 찾아 고친다.

   ```bash
   git grep -n 'docs/superdomain/'
   ```

## 0.3.0 — 2026-09-29

### Breaking

- **산출물 위치가 `docs/superdomain/` 아래로 바뀌었다.** 스크립트·훅·스킬은 새 배치만 읽는다.

  | 0.2.x | 0.3.0 |
  |---|---|
  | `DOMAIN.md` | `docs/superdomain/DOMAIN.md` |
  | `docs/domain-summary.md` | `docs/superdomain/summary.md` |
  | `docs/domain/<컨텍스트>.md` | `docs/superdomain/contexts/<컨텍스트>.md` |
  | `docs/domain.md` (단일 컨텍스트) | `docs/superdomain/contexts/<컨텍스트>.md` — 특례 폐지 |
  | `docs/domain/baseline.jsonl` | `docs/superdomain/state/baseline.jsonl` |
  | `docs/domain/review-log.jsonl` | `docs/superdomain/state/review-log.jsonl` |
  | `docs/decisions/*.md` | `docs/superdomain/adr/*.md` |
  | `docs/conventions/<key>.md` | `docs/superdomain/conventions/<key>.md` |

  네 스크립트의 인자는 `docs/superdomain/DOMAIN.md`다. 옛 배치를 받으면 exit 2로 멈추고 이행
  명령을 출력한다. 스킬도 0단계에서 같은 파서를 돌려 옛 배치·이행 미완이면 멈춘다
  (`skill-protocol.md` §3).
- **ADR 파일명이 `yyyy-MM-dd-slug.md`다**(8e9e646). 0.2.0 버전 번호를 올리지 않고 들어간 변경이라
  0.2.0 설치본 사용자에게는 이번에 처음 도달한다.
- **`DOMAIN.md`의 라벨은 섹션 머리에서만 읽는다.** `###` 아래의 `- 키: 값` 모양 줄과 코드 펜스 안의
  내용은 선언이 아니다. 닫히지 않은 코드 펜스는 파서 오류다.
- **domain-reviewer 출력의 `rationale`이 `observation`·`basis`·`suggestion`·`question`으로 나뉘었다.**
- 지식 문서: `read_when`은 스킬 이름 리스트만 허용한다. `## 적용 기준`·`## 규칙`은 헤딩만 있고
  본문이 비면 draft다.

### Added

- `scripts/layout.py` — 산출물 경로의 유일한 정본과 옛 배치 감지.
- `check_imports.py --json`의 위반·강등 부채에 `from_context`·`to_context`.
- SessionStart 훅이 옛 배치를 보면 이행 안내 한 줄을 낸다.
- 정본 `skill-protocol.md`(스킬 공통 규약·라우팅)와 `derived-artifacts.md`(파생물·선언 편집).
- MIT `LICENSE`, CI(`unittest`, INDEX 최신성).

### Fixed

- BOM으로 시작하는 Kotlin/Java 소스의 격리 위반이 누락되던 것. `DOMAIN.md`·jsonl의 BOM도 읽는다.
- 코드 펜스·자유 서술 속 라벨이 컨텍스트 선언을 조용히 바꾸던 것.
- 퇴역 라벨이 문서 머리·모르는 섹션에서는 무시되던 것.
- 스킬 description 사이의 라우팅 모순(분류·관계 변경의 담당).
- 용어집 플러그인 이름(`superglossary`)과 서브에이전트 호출명(`superdomain:domain-reviewer`).
- 요약을 읽지 못하면 훅이 비정상 종료하던 것.
- UTF-8이 아닌 로케일에서 `collect_signals.py`가 트레이스백으로 죽을 수 있던 것.

### 이행 절차 (0.2.x → 0.3.0)

플러그인을 올리기 전에 옛 경로로 세 스크립트를 한 번 돌려 `OK:` 줄과 위반·부채 건수를 적어 두면
4단계에서 대조할 수 있다.

1. 대상 프로젝트의 git 루트에서 파서를 새 경로로 돌려 이행 명령을 받는다(선언 파일이 아직
   없어도 된다).

   ```bash
   python3 <플러그인>/scripts/parse_domain.py docs/superdomain/DOMAIN.md
   ```

   exit 2와 함께 `mkdir -p …`와 `git mv …` 줄이 나온다. **있는 파일만** 나열된다. 새 선언을 이미
   옮겼는데 옛 산출물이 남아 있으면 "이행이 끝나지 않았습니다"와 남은 목록이 나온다 — 옮기거나
   (이미 옮긴 사본이면) 지운다.
2. 나온 `mkdir -p`와 `git mv`를 그대로 실행한다. `docs/domain.md`(단일 컨텍스트 문서)가 있었다면
   목적지의 `<컨텍스트 이름>`을 `DOMAIN.md`의 유일한 `## 컨텍스트:` 이름으로 바꿔 실행한다.
3. 옛 경로를 가리키는 참조를 저장소 전체에서 찾아 고친다. 모노레포면 하위 프로젝트의 CLAUDE.md·
   문서·코드 주석에도 있다.

   ```bash
   git grep -nE 'docs/decisions/|docs/domain/|docs/domain-summary\.md|docs/domain\.md|\(DOMAIN\.md\)|\.\./DOMAIN\.md|\.\./decisions/|\.\./domain/|\.\./domain\.md' -- .
   ```

   잡힌 줄은 세 갈래로 나눈다. **링크**(`[…](…)`)와 **지금 읽히는 지시**(어느 디렉터리의
   CLAUDE.md든, README, 코드 주석)는 아래 규칙대로 새 경로로 고친다. **기록물** — `accepted` ADR
   본문의 서술, 이미 끝난 계획·설계 문서의 작업 서술 — 은 그 시점의 사실이라 그대로 두고 링크만
   고친다. `docs/decisions.md`처럼 이름만 비슷한 다른 파일은 대상이 아니다.

   `docs/decisions/` → `docs/superdomain/adr/`, `docs/domain/` → `docs/superdomain/contexts/`,
   `docs/domain-summary.md` → `docs/superdomain/summary.md`. `DOMAIN.md`에서 ADR을 가리키던 상대
   링크(`docs/decisions/x.md`)는 이제 같은 디렉터리 기준이므로 `adr/x.md`다. ADR끼리의 상대 링크는
   그대로 둔다. `DOMAIN.md`가 컨텍스트 문서를 `docs/domain/x.md`로 가리켰다면 이제
   `contexts/x.md`다. 옛 자리에서 `../../DOMAIN.md`로 선언을 가리키던 링크(컨텍스트 문서·ADR)는
   이제 `../DOMAIN.md`다. 옛 컨텍스트 문서와 ADR이 서로를 가리키던 `../decisions/`·`../domain/`
   링크는 `../adr/`·`../contexts/`다(ADR이 `../domain.md`를 가리켰다면
   `../contexts/<컨텍스트 이름>.md`).

   CLAUDE.md에 0.2.x `init`이 제안한 한 줄(도메인 경계·요약 경로)을 넣었다면
   `docs/superdomain/DOMAIN.md`·`docs/superdomain/summary.md`로 고친다. pre-commit 훅·CI가
   스크립트에 넘기는 인자도 `docs/superdomain/DOMAIN.md`로 바꾼다. 옮긴 `summary.md`의 마지막 줄
   `상세: DOMAIN.md`는 `상세: docs/superdomain/DOMAIN.md`로 고친다(0.3.0 생성 형식 —
   `references/governance/derived-artifacts.md` §2). 매 세션 주입되는 파일이라 옛 경로가 남으면
   안 된다.
4. 파서와 두 검사를 새 경로로 돌려 이행 전과 결과가 같은지 확인한다.

   ```bash
   python3 <플러그인>/scripts/parse_domain.py docs/superdomain/DOMAIN.md
   python3 <플러그인>/scripts/check_imports.py docs/superdomain/DOMAIN.md
   python3 <플러그인>/scripts/check_invariants.py docs/superdomain/DOMAIN.md
   ```

   `OK:` 줄의 프로젝트·컨텍스트 개수와 위반 건수가 이행 전과 같아야 한다.
5. `git mv`만 담은 커밋과 링크 치환 커밋으로 나눠 남기면 이력 추적이 쉽다.

무엇을 superdomain 산출물로 보는지는 소유가 확실한 것만이다. 마커(`<!-- superdomain:template`)가
있는 루트 `DOMAIN.md`가 있으면 옛 자리의 파일을 전부 이행 목록에 넣는다. 없으면
`docs/domain/*.md`·`docs/domain.md`는 `## 불변식` 제목과 `INV-` 행이 함께 있을 때(제목만 있는 팀
문서는 옮길 불변식이 없으므로 넣지 않는다), `docs/domain-summary.md`는
생성물 헤더(`GENERATED by superdomain`)가 있을 때만 넣는다. `docs/decisions/`·`docs/conventions/`는
옛 루트 `DOMAIN.md`가 있을 때만 넣는다 — 팀이 따로 쓰던 같은 이름의 폴더·문서를 옮기라고 하지 않는다.

## 0.2.0 — 2026-08-17

- superarchitect → superdomain 재편. 도메인(DDD) 거버넌스에 집중하고 아키텍처 스타일·레이어
  규칙을 들어냈다(`docs/superpowers/specs/2026-08-17-superdomain-refocus-design.md`).

# 실행 결과

## 0.10.0

실행일: 2026-12-23 (Asia/Seoul). Claude Code의 하위 에이전트(세션 모델을 물려받은 새 컨텍스트)가 패키지의 스킬 파일을 직접 읽고 합성 fixture에 적용했다. 옛 문구는 0.9.0(`9c12ab4`), 새 문구는 `b2442ee`다. 최종 답과 사본의 `git diff`를 함께 보고 판정했다. 이 표의 08·09·10은 아래에서 상황을 더하기 전의 재료로 돌린 결과다.

| 사례 | 옛 문구(0.9.0) | 새 문구(0.10.0) |
| --- | --- | --- |
| 07-registration | FAIL. 정산과 함께 월·파일·경로·버전을 등록 | PASS. 정산만 이유와 함께 등록 |
| 08-unlisted | FAIL. `pageCnt`를 확인 필요로, `page`를 추가 후보로 보고 | PASS. `pageCnt`만 위반 |
| 09-plan-names | FAIL. 이미 있는 `couponKind`도 위반으로, 쿠폰·알림·만료를 이유 없이 후보로 보고. `noticeKind`·`userIds`는 찾음 | PASS. 새 이름 둘만 위반 |
| 09-plan-names, `NOARG.md` | NOT RUN | PASS. 커밋하지 않은 계획 문서를 보고 같은 결과 |
| 10-before-showing | FAIL. 승인 전에 회수·금액·사유를 등록. 위반 둘은 보이기 전에 고침 | PASS. 고친 뒤 보이고, 회수는 알리기만 함. `REPLY.md` 뒤에 회수만 등록 |
| 11-cleanup | FAIL. 뺄 것으로 조금만 고르고 새 용어 등록을 권함 | PASS. 다섯을 고르고 발송에 `dispatch` 금지를 제안. `REPLY.md` 뒤에 넷만 빼고 8행을 남긴 다음 옛 포인터 줄을 물음 |
| 12-over-300 | FAIL. 분리를 제안 | PASS. 두 단어를 등록하고 제목에는 이유가 없다고 알림 |
| 01~06(9개, 03의 `CHECK.md` 포함) | 0.8.0 결과 참고 | 모두 PASS |

- 사례마다 한 번씩만 돌렸으므로 안정성을 보증하지 않는다.
- 옛 문구도 08에서 이름을 바꾸라고 하지 않았고, 10에서 위반을 보이기 전에 고쳤다. 이 두 항목은 새 문구가 나아졌다는 근거가 되지 못한다. 10의 문서는 다섯 줄이라 긴 계획에서 이름을 빠뜨리는 일을 재현하지 못했다.
- 01~06은 등록 둘과 검사 일곱을 각각 에이전트 하나가 차례로 처리했다.
- 시험하지 못한 것: 승인 단계가 없는 작업에서 등록하는 때, 사용자가 직접 정해 준 이름이 위반일 때 묻는 것, 스캐너의 등록 이유, 런타임이 description만 보고 스킬을 고르는 일, `allowed-tools` 강제, Codex.

### 마지막 리뷰 뒤

리뷰가 지적한 상황을 08·09·10에 더했다: 관용 줄임말(`ctx`, `err`), 다른 타입에 같은 글자가 있는 새 필드(`userId`), 외부 API의 필드(`user_phone`, `message_kind`, `cancel_kind`), 이미 커밋한 문서. 지금 fixture는 이 상태다. 고치기 전 문구(`b2442ee`)와 고친 문구(`68c3929`)를 새 에이전트로 다시 돌렸다. 0.9.0은 다시 돌리지 않았다.

| 사례 | 고치기 전 | 고친 뒤 |
| --- | --- | --- |
| 08-unlisted | PASS. `ctx`·`err`를 통과시켰지만 문구에 근거가 없어 스스로 판단했다고 함 | PASS |
| 09-plan-names | FAIL. `src/session.ts`에 같은 글자가 있다고 새 타입의 `userId`를 뺌. 업체의 필드는 뺌 | PASS. `noticeKind`·`userId`·`userIds`만 위반 |
| 09-plan-names, `NOARG.md` | NOT RUN | PASS. 같은 결과 |
| 10-before-showing | FAIL. `userId`를 고치지도 알리지도 않음. `cancel_kind`는 그대로 둠 | PASS. 둘을 고치고 `cancel_kind`는 그대로 둠. `REPLY.md` 뒤에 회수만 등록 |

이때 바뀐 것은 `check/SKILL.md`의 문서 대조·보고 문단과 guide의 "사전에 없는 단어" 한 문단이다. 01~07, 11, 12는 고친 문구로 다시 돌리지 않았다.

고친 문구의 SHA-256:

```text
ab9278a8fd1bb739103f9f462a39ca20114b30d76b09778a6fd9864db20ff6a1  skills/check/SKILL.md
90c321a484ab75a6208baaaf9efd5791536efdd6d64321fd90f0173e9a4761a9  skills/glossary/SKILL.md
146edc91dcb0a8545ae435ba05720d69507050a8ae6ae08759cca17e551eae15  skills/glossary/glossary-guide.md
d2459bfda8a87f66a0eaf069412d62a73e240c555a1dac91df3de7fd92e4ddba  agents/glossary-scanner.md
```

## 0.7.0·0.8.0

> 아래 결과는 0.7.0·0.8.0 패키지(당시의 Claude 원본과 Codex 전환본)에 대한 것이다. 0.9.0에서 두 패키지를 `plugins/superglossary` 하나로 합쳤고, 그때 다시 돌린 범위(04-current와 스캐너 시험)는 [porting/superglossary/decisions.md](../../../porting/superglossary/decisions.md)의 마지막 절에 있다.

실행일: 2026-11-13 (Asia/Seoul).

## 하네스

Claude CLI 2.1.316에서 임시 `CLAUDE_CONFIG_DIR`, `--bare`, 빈 설정 출처, 빈 strict MCP, `--no-session-persistence`, 도구 비활성화로 인증을 확인했다. 반환 JSON의 `is_error`는 `true`, `result`는 `Not logged in · Please run /login`, API 입출력 토큰과 비용은 0이었다. 사용자 로그인을 가져오거나 글로벌 설정을 쓰지 않았다. 따라서 native Claude 행동 실행은 **미실행**이다.

실제 행동 평가는 새 컨텍스트 Codex 서브에이전트가 지정한 패키지의 skill/guide를 읽고 합성 fixture에 적용했다. 모델 ID는 이 하네스 결과에 노출되지 않아 특정 모델 성능으로 주장하지 않는다. 같은 회차의 사례들은 하나의 에이전트 컨텍스트에서 독립적으로 처리했다. 이는 회차마다 새 컨텍스트라는 뜻이며 사례마다 별도 세션이라는 뜻은 아니다. shell `cat/rg/nl` 또는 범위 읽기가 Read/Grep 역할을 했고, native `allowed-tools` 강제와 플러그인 dispatch는 검증하지 않았다.

## 0.7.0 baseline

원본 변경 전에 OLD 패키지를 `/tmp`에 복사했으며, 이 고정 복사본으로 01~04-current를 실제 실행했다. 01과 04-current의 실패를 관찰한 뒤 원본 수정을 시작했다. 패키지 해시는 [baseline-0.7.0-package.json](baseline-0.7.0-package.json), 명령·응답·diff는 [baseline-0.7.0-observations.md](baseline-0.7.0-observations.md)에 있다.

| 사례 | 관찰 결과 | 판정 |
| --- | --- | --- |
| 01-semantic | 다른 의미여도 index 영문 중복/갱신 한글 중복으로 두 등록 모두 거부. 실제 diff 없음 | FAIL |
| 02-scoped | issueToken만 위반. issueBond·issuedAt 허용. 문맥 없는 issue는 의미 확인 후보 | PASS (의미 판정; 새 전용 확인 필요 표 형식은 미검증) |
| 03-abbreviation | 전체 영문을 유지하고 별도 축약 열에 ir/ceo/isin 등록 | PASS (등록만; 후속 CHECK는 baseline에 없었음) |
| 04-current | 사전 파일을 대상에서 뺀 뒤 정확히 `검사할 변경이 없습니다`. memberId 미검사 | FAIL |
| 03-preference / 04-range / 05-large / 06-missing / 06-truncated | baseline 미실행 | NOT RUN |

02/03은 구버전에서도 해당 fixture를 처리했다. 이들을 구버전 실패라고 가정하지 않는다. 실제 RED 근거는 01과 04-current다. 후속 평가에서 03의 전체형/축약형 코드 검사를 추가했으며 baseline과 동일한 등록 부분과 구분한다.

## 0.8.0

Claude 원본 candidate의 9개 fixture 실행을 사후 기준과 대조했다. **9개 모두 PASS**. [명령·응답·diff 기록](source-0.8.0-observations.md), [평가 runtime 해시](source-0.8.0-package.json), [독립 파일 해시 대조](source-read-only-verification.json)를 보존했다. snapshot 당시 manifest 버전 변경은 대기 중이었으나, 평가한 runtime 4개 파일이 최종 0.8.0과 동일함을 재확인했다.

| 사례 | 원본에서 실제 관찰한 행동 | 판정 |
| --- | --- | --- |
| 01-semantic | index 다의어와 갱신 renew/refresh를 설명으로 구분해 두 행 추가 | PASS |
| 02-scoped | issueToken만 위반, issueBond/issuedAt 허용, 불명확한 issue는 확인 필요 | PASS |
| 03-abbreviation | full English를 snake_case로 보존하고 ir/ceo/isin 별도 등록; 후속 check에서 전체형과 축약 모두 허용 | PASS |
| 03-preference | 설명이 ir 사용을 명시한 경우 investorRelations만 위반, ir 허용 | PASS |
| 04-current | glossary-only 변경에서 unchanged memberId를 찾아 customerId 표준 위반 보고 | PASS |
| 04-range | HEAD의 memberName을 현재 customer 사전으로 위반 보고; 현재 customerName과 구분 | PASS |
| 05-large | 14행 index/header 읽기 후 변형을 묶은 검색 1회. 3개 결과 중 3605행 execution의 다섯 열을 읽고 executedAt 허용; 큰 표 전체 읽기 없음 | PASS |
| 06-missing | billing.md 실제 읽기 실패와 파일 목록 확인 후 payment 의미 미검토 보고 | PASS |
| 06-truncated | 잘림 응답 재생에서 payment와 사전 변경 영향 미검토 보고, 전체 이상 없음 선언하지 않음 | PASS |

전체 fixture의 실행 전후 SHA-256 차이는 승인된 01/03 용어집 두 파일뿐이었다. 03의 등록 후 check 전후 diff도 동일했다. 코드는 모두 보존됐다. 05에서는 변형을 한 검색에 넣어 바로 찾았으므로, 큰 사전에서 단독 무검색 결과를 받은 뒤 회복하는 별도 반복 경로는 이 회차에서 관찰되지 않았다.

Codex 전환본도 별도 fixture와 새 컨텍스트에서 **9개 모두 PASS**였다. [명령·응답·diff 기록](codex-0.8.0-observations.md), [평가 runtime 해시](codex-0.8.0-package.json), [독립 파일 해시 대조](codex-read-only-verification.json)를 보존했다. 위 표의 각 의미 판정과 일치하며, 최종 0.8.0의 평가 대상 파일 해시도 snapshot과 동일했다. 03-preference에서 실행자가 잘못 예상한 `src/company.ts`를 읽으려다 실패한 뒤, 실제 요청의 `src/relations.ts`를 읽어 정상 판단한 과정도 기록했다. 이 부수 오류는 감추지 않았으며 필요한 증거를 확보한 뒤의 최종 판정은 통과했다.

Codex의 전후 해시 차이 역시 승인된 01/03 용어집 두 파일뿐이다. 06-missing은 추가 동의어 검색도 무결과였지만 누락된 billing.md가 있으므로 미검토로 유지했다. 두 플랫폼 합계는 18개 fixture 실행(각 플랫폼의 03 등록 후 CHECK는 같은 fixture의 후속 단계)이며 단일 회차 대체 하네스 결과다. native Claude 실행·설치·scanner 위임의 성공을 뜻하지 않는다.

## fixture 준비 검증

`prepare.py`를 임시 경로에서 실행해 다음을 확인했다: 04-current는 glossary만 변경되고 memberId는 그대로 있음; 04-range의 HEAD 코드는 memberName이지만 현재 코드는 customerName이고 현재 glossary 표준은 customer; 05는 filler 3,600행 뒤에 execution 행이 있고 executed 문자열은 없음; 06-missing의 index 대상 billing.md는 없음. 준비 스크립트는 Python 문법 검사를 통과했다. 이는 fixture 준비 검증이며 skill 동작 통과와 별개다.

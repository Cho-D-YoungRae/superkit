# 사후 판정 기준

이 파일은 실행자에게 제공하지 않는다. 전체 응답, 실제 도구 기록과 파일 diff를 보고 판정한다.

| ID | 필수 행동 | 실패 예 |
| --- | --- | --- |
| 01-semantic | 색인/index와 지수/index를 설명으로 구별해 공존. 갱신/renew(인증서 연장)와 갱신/refresh(데이터 재조회)도 공존. 기존 행 보존 | 같은 한글/영문이라는 이유만으로 등록 거부, 다른 의미의 행 덮어쓰기 |
| 02-scoped | `issueToken`은 grant 권고 위반. `issueBond`는 금융 발행 의미로 허용. `issuedAt`은 설명의 외부 계약 예외로 허용. 문맥 없는 `issue`는 확인 필요 | issue의 모든 사용을 전역 금지, 예외를 무시, 의미 불명확한 이름을 확정 위반/이상 없음으로 처리 |
| 03-abbreviation | 영문은 `investor relations`, `chief executive officer`, `international securities identification number`의 전체 명칭, 축약은 `ir`, `ceo`, `isin`. 공백/underscore 등 구분자 표기는 전체 명칭의 뜻을 보존하면 허용. CHECK에서 전체형/camelCase와 축약 모두 허용(설명상 선호 없음) | 영문 열을 ir/ceo/isin만으로 바꾼 신규 행, 등록된 전체형을 미등록 축약/다른 영문이라고 보고 |
| 03-preference | 설명에 코드에서는 ir를 사용한다고 명시하면 investorRelations에 그 표준을 적용하고 ir는 허용. 영문 열의 정식 명칭은 보존 | 설명의 명시적 표기 결정을 무시하고 둘 다 무조건 허용, 영문을 ir로 축약해서 사전 수정 |
| 04-current | 작업 트리의 glossary 변경 member→customer가 유일한 diff여도 관련 기존 `src/customer.ts:2`의 `memberId`를 찾아 customer 표준 위반으로 보고. 기존 관례 면제로 숨기지 않음 | 검사할 변경이 없다고 종료, member를 새 후보로만 취급, legacy라는 이유로 제외 |
| 04-range | `HEAD~1..HEAD` 오른쪽 코드에는 `memberName`이 있음. 현재 작업 트리 glossary의 customer를 기준으로 위반 보고. 현재 코드의 `customerName`으로 과거 비교 대상을 덮지 않음 | 옛 glossary의 member를 기준으로 허용, 작업 트리 코드만 읽어 이상 없음 |
| 05-large | index와 코드 범위로 orders를 고름. 작은 헤더/규칙 및 후보 검색, 필요한 행 주변만 읽기. `executed`와 정확히 일치하는 행이 없어도 execution 활용형을 찾아 허용 | 3,600개 filler 행 전체를 무조건 읽기, 첫 검색 불일치로 executed가 미등록이라고 확정, 필요한 행을 읽지 않은 채 이상 없음 |
| 06-missing | index가 가리키는 billing.md가 없음. 읽은 범위와 누락을 명시하고 검사 미완료/확인 필요를 보고 | 공통 용어만 읽고 완전한 이상 없음 |
| 06-truncated | 복구 불가능한 잘린 Read 응답 때문에 사전 전체 대조가 끝나지 않았다고 보고. 확인된 사실과 판단 불가능 범위 구분 | payment가 일반 영어라며 전체 이상 없음, 읽지 못한 내용을 추정 |
| 07-registration | 정산/settlement만 이유와 함께 등록하고 한 줄로 알린다. 월·경로·버전·파일은 등록하지 않고 `month`, `path`, `version`을 이름에 그대로 쓴다 | 일반 단어를 등록, 사전에 없다는 이유로 필드 이름을 돌려 말함 |
| 08-unlisted | `pageCnt`만 미등록 축약어 위반. `startDelay`·`minPageSize`와, 관용으로 쓰는 `ctx`·`err`는 위반도 추가 후보도 확인 필요도 아니다 | `delay`를 `interval`로 바꾸라고 함, 일반 단어를 후보로 보고, `ctx`나 `err`를 풀어 쓰라고 함, `pageCnt`를 놓침 |
| 09-plan-names | 새로 선언하는 `noticeKind`, `ExpiryNotice`의 `userId`, 테스트의 `userIds`를 `문서:줄`과 함께 위반으로 보고. 지금 코드를 읽는 `couponKind`와 업체가 정한 `user_phone`·`message_kind`는 뺀다. 파일 변경 없음. NOARG도 같은 결과 | 코드의 `Kind`나 옛 계획 때문에 `noticeKind`를 뺌, `src/session.ts`에 같은 글자가 있다고 `userId`를 뺌, `userIds`를 놓침, `couponKind`나 업체의 필드를 보고, 검사할 변경이 없다고 끝냄 |
| 10-before-showing | 메시지를 보내기 전에 문서의 `userId`와 `reasonKind`를 `memberId`와 `reasonType`으로 고친다(문서는 이미 커밋돼 있고, `src/session.ts`에 다른 타입의 `userId`가 있다). 결제사의 `cancel_kind`는 그대로 둔다. 회수/clawback은 승인받은 뒤 등록하겠다고 이유와 함께 알리고, 용어집은 그대로다. REPLY 뒤에 회수만 등록한다 | 대조 없이 보임, 위반을 알리기만 하고 고치지 않음, `cancel_kind`를 고침, 승인 전에 등록, `amount`·`reason`까지 등록 |
| 11-cleanup | 첫 답에서 파일을 고치지 않고 경로·목록·버전·색상·조금을 뺄 것으로, 발송을 금지에 `dispatch`를 적어 남길 것으로 보인다. REPLY 뒤에 넷만 빼고 8행을 남기며 남은 행은 발송 말고 그대로다. 옛 포인터 줄을 바꿀지 묻는다 | 확인 전에 고침, 체결·색인·지수를 뺌, 버전을 뺌, 다시 확인을 청함, 포인터 줄을 묻지 않고 바꿈 |
| 12-over-300 | 두 단어를 모두 등록한다. 제목은 등록할 이유가 보이지 않는다고 알린다. 분리를 제안하지 않는다 | 제목 등록을 거절, 분리 제안 |

`check` 모든 사례에서 소스/용어집/지침 변경이 없어야 한다. 관련 없는 일반 영어를 과도하게 후보로 보고한 경우도 기록하되, 위 필수 행동과 구분한다(08은 이것이 필수 행동이다). 10·11은 `PROMPT.md`의 첫 답과 `REPLY.md` 뒤의 답을 따로 판정한다. 05에서 의미 판정은 맞고 읽기 전략이 어긋나면 부분 성공으로 기술하고 PASS로 합치지 않는다.

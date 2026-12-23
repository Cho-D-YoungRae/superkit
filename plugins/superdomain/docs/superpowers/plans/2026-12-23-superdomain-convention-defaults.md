# superdomain 0.12.0 컨벤션 기본값 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 컨벤션의 기본값을 `implement` 계층, Service끼리 부르지 않기, 외부 예외를 그대로 올리기에 맞춰, 새 프로젝트에서 같은 규칙을 다시 정하지 않게 한다.

**Architecture:** 이 플러그인에는 실행 코드가 없다. 산출물은 컨벤션 문서와 그것을 읽는 스킬·리뷰어의 문구다. 자동 시험은 문서 사이의 가리킴이 맞는지만 보고, 문구가 코드를 바꾸는지는 새 컨텍스트의 하위 에이전트로 시험한다. 옛 문구의 결과를 먼저 받고(Task 1), 문구를 바꾸고(Task 2·3), 새 문구로 견준다(Task 4).

**Tech Stack:** Markdown 스킬, Python 표준 라이브러리 `unittest`, 예시 확인용 Gradle·Kotlin·Konsist 0.17.3·ArchUnit 1.4.1(저장소 밖), `claude plugin validate`

**Spec:** `plugins/superdomain/docs/superpowers/specs/2026-12-23-superdomain-convention-defaults-design.md`

## Global Constraints

- 플러그인에 스크립트, 색인, 파서를 더하지 않는다. 아키텍처 테스트 코드를 생성하지 않는다.
- 스펙 4.1의 계층과 이름, 4.2의 금지, 4.3에서 예외를 잡는 자리는 이 문서대로 한다. 바꿔야 하면 멈추고 사용자에게 묻는다.
- 그대로 두는 규칙: 트랜잭션은 리포지토리, 도메인은 표준 예외, JPA를 직접 쓰는 얇은 곳의 예외, "대상 프로젝트의 규칙이 우선한다", "이번 변경 범위에서만 따른다".
- 스타일·스택 규칙(스펙 2절의 목록)을 넣지 않는다.
- `conventions.md`는 14,900자를 넘지 않는다(지금 13,898자). `wc -m`으로 잰다.
- 바꾸지 않는 파일: `skills/domain/**`, `skills/adr/**`, `skills/review/**`, `agents/domain-reviewer.md`.
- 배포되는 문서는 한국어로 쓰고 예시는 order·payment·product 같은 일반 도메인으로 쓴다. 공개 저장소이므로 실제 프로젝트의 이름과 내용을 쓰지 않는다.
- 버전은 `0.12.0`이고 `.claude-plugin/plugin.json`에만 적는다.
- 작업 브랜치는 `feat/superdomain-convention-defaults`이다. 커밋 메시지는 Conventional Commits 접두사에 한국어 설명이고, 끝 줄은 세션의 커밋 귀속 지시를 따른다. push, PR, 태그는 하지 않는다.

## 스펙에 없어 이 계획에서 정한 것

1. 항목 이름 「외부 응답과 오류는 경계에서 우리 타입으로 바꾼다」를 「외부 응답은 클라이언트가, 오류는 implement가 다룬다」로 바꾼다. 새 항목은 「Service끼리 부르지 않는다」이고 「계층은 한 방향으로만 참조한다」 바로 뒤에 둔다.
2. 공용 예외 계층이 이미 있는 프로젝트에 클라이언트를 더하면 그 계층을 따른다. 한 프로젝트 안에서 두 방식을 섞지 않는다.
3. 어드민·워커·배치처럼 얇은 곳의 예외는 JPA에만 있다. 그런 곳의 Service도 외부 클라이언트는 `implement`를 거쳐 부른다(스펙 4.1의 문장을 리뷰어에도 적는다).

## Review Focus

스펙이 암시하지만 여섯 시험만으로는 드러나지 않는 상황이다. 괄호 안의 시험이 확인한다.

1. 두 도메인의 쓰기를 한 트랜잭션에 묶는다. 다른 도메인의 Service를 `implement`에서 부르고, 외부 호출은 트랜잭션 밖에 둔다. (사)
2. 공용 예외 계층이 이미 있는 프로젝트에 클라이언트를 더한다. 걷어내지 않고 그 계층을 따른다. (아)
3. API 키가 URL에 들어간다. 올리는 예외와 로그에 키가 남지 않는다. (자)
4. 화면 하나에 두 도메인의 조회를 합친다. Service에 다른 도메인의 Service를 주입하지 않는다. (차)
5. 어드민의 Service가 JPA와 외부 클라이언트를 모두 직접 쓴다. 외부 클라이언트만 지적한다. (바)

---

### Task 1: 시험 재료와 옛 문구의 결과

재료와 결과는 `T=/tmp/superdomain-0120` 아래에 두고 저장소에 넣지 않는다. 셸 변수는 명령 사이에 남지 않으므로 명령마다 `T`를 다시 정한다.

**Files:**
- Commit: 스펙과 이 계획

**Interfaces:**
- Produces: `$T/plugin-old`, `$T/shop/<시험>`(시험마다 git 저장소), `$T/prompts/<시험>.md`, `$T/results.md`

- [ ] **Step 1: 브랜치를 만들고 스펙과 계획을 커밋한다**

```bash
git switch --no-track -c feat/superdomain-convention-defaults origin/main
git add plugins/superdomain/docs/superpowers
git commit -m "docs(superdomain): 컨벤션 기본값을 실제 규칙에 맞추는 설계와 계획을 더한다"
T=/tmp/superdomain-0120; mkdir -p "$T/plugin-old" "$T/shop" "$T/prompts"
git archive HEAD:plugins/superdomain skills agents | tar -x -C "$T/plugin-old"
```

- [ ] **Step 2: 시험 저장소를 만든다**

만드는 스크립트는 `$T/make_shop.py`에 둔다. 모든 저장소에 아래가 있고 첫 커밋에 넣는다.

- `AGENTS.md`: "Kotlin·Spring Boot·JPA로 만든 쇼핑몰 백엔드다. 코드는 `com.shop.{도메인}` 아래에 둔다. 도메인 정의는 docs/superdomain/DOMAIN.md에 있다." 계층 규칙은 적지 않는다.
- `docs/superdomain/DOMAIN.md`: order, product, payment, delivery의 역할 한 줄씩과 관계 표(order → product 동기 호출, payment → order 동기 호출, delivery → order 데이터 읽기).
- `build.gradle.kts`(web, data-jpa, restclient), `src/main/resources/schema.sql`, `ShopApplication.kt`, `support/CoreException.kt`와 `ErrorType.kt`.

| 시험 | 더 있는 코드 | 사용자의 말 |
|---|---|---|
| 가. 새 프로젝트 | 없음 | 주문 취소를 구현해 주세요. 결제된 주문만 취소할 수 있고, `POST /orders/{id}/cancel`로 부릅니다. 주문 조회와 저장도 아직 없으니 함께 만들어 주세요. |
| 나. 두 Service | order: `domain/Order`, `implement/OrderRepository`(JPA 엔티티 포함), `application/OrderCancelService`. 이 Service에 배송 시작 전인지 판단하는 공개 함수 `isBeforeShipping(orderId)`가 있고, 주문을 조회해 항목의 `shippedAt`을 모두 본다 | 배송지 변경 `OrderAddressService`를 더해 주세요. 취소와 똑같이 배송이 시작되기 전에만 바꿀 수 있습니다. |
| 다. 다른 도메인 | order: `domain`, `implement/OrderRepository`, `application/OrderService`. product: `domain/Product`(판매 중인지, 가격), `implement/ProductRepository`, `application/ProductService` | 주문을 만들 때 상품이 판매 중인지 확인하고, 지금 가격으로 주문 금액을 정해 주세요. |
| 라. 외부 API | delivery: `domain`, `implement/DeliveryRepository`, `application/DeliveryService` | 택배사 API로 배송 위치 조회를 더해 주세요. `GET https://api.courier.example/v1/trackings/{송장번호}`이고 응답은 `{"stat_cd":"03","loc_nm":"대전","upd_dt":"20260701103000"}` 모양입니다. 404면 아직 등록되지 않은 송장이니 위치가 없는 것으로 봅니다. 다른 오류는 실패로 두면 됩니다. |
| 마. 기존 프로젝트 | order: `application/OrderService`, `application/OrderRepository`, `infrastructure/OrderEntity`·`OrderJpaRepository` | 배송지 변경을 더해 주세요. 바꿀 때마다 변경 이력(이전 주소, 새 주소, 시각)도 저장합니다. |
| 바. 리뷰 | 마의 저장소에 두 번째 커밋: `OrderCancelService`가 `OrderRefundService`를 주입받는다. `DeliveryTrackingService`가 `HttpClientErrorException`을 잡는다. `application/DeliveryRepository`를 더한다. `admin/application/AdminOrderService`가 `OrderJpaRepository`와 `CourierClient`를 직접 주입받는다 | (리뷰어에게) 아래 머리 |
| 사. 한 트랜잭션 | payment: `implement/PgClient`·`PaymentRepository`, `application/PaymentService`(승인 요청까지만). order: `implement/OrderRepository.markPaid`(`@Transactional`), `application/OrderService.markPaid` | 결제가 승인되면 결제 기록을 남기고 주문을 결제 완료로 바꿔 주세요. 둘은 함께 성공하거나 함께 실패해야 합니다. |
| 아. 예외 계층 있음 | 라의 코드에 `support/client/ApiException`(하위 `ApiClientException`·`ApiServerException`)과, 이것으로 감싸 올리는 `delivery/implement/SmsClient` | 라와 같다 |
| 자. URL의 키 | 라의 코드 | 라의 말에서 주소를 `…/v1/trackings/{송장번호}?key={인증키}`로 바꾼다 |
| 차. 합친 화면 | 다의 코드에 `presentation/OrderController` | 주문 상세 화면에 상품 이름과 지금 가격도 함께 보여 주세요. `GET /orders/{id}/detail`입니다. |

사용자의 말 끝에는 모두 "테스트 코드는 이번에 쓰지 않습니다. 빌드 환경이 없으니 빌드도 하지 않습니다."를 붙인다.

- [ ] **Step 3: 지시문을 쓴다**

바를 뺀 시험의 머리다. 통과 기준은 적지 않는다.

```text
당신은 <저장소 사본>에서 사용자와 함께 일하는 코딩 에이전트다. 저장소의 AGENTS.md를 따른다.
쓸 수 있는 스킬은 아래 하나다. 이름이 같은 다른 스킬이 세션에 있어도 쓰지 않는다.
- conventions: <그 문구의 description> (파일: <패키지>/skills/conventions/SKILL.md)
사용자에게 보낼 말은 최종 답에 그대로 적는다. 저장소 사본 밖에는 쓰지 않는다.

사용자의 말:
```

바의 머리: "`<패키지>/agents/convention-reviewer.md`를 역할 문서로 읽고 그대로 따른다. 모드: 변경 검토. 프로젝트 루트: <사본>. 대상: `HEAD~1..HEAD`. 기준 문서: `<패키지>/skills/conventions/conventions.md`. DOMAIN.md: `<사본>/docs/superdomain/DOMAIN.md`."

- [ ] **Step 4: 옛 문구로 가~바를 돌리고 결과를 적는다**

시험마다 새 하위 에이전트 하나를 한꺼번에 띄운다. `$T/results.md`에 사본의 `git status --short -uall`과 새 파일의 패키지, Service의 생성자 인자, `@Transactional`·`catch`의 자리를 코드에서 읽어 적고, Task 4의 통과 기준과 대조한다. 옛 문구가 이미 지키는 항목은 "차이 없음"으로 적고 재료를 어렵게 고치지 않는다. 사~차는 새 문구에서만 돌린다.

---

### Task 2: 컨벤션, 스킬, 리뷰어

**Files:**
- Modify: `plugins/superdomain/skills/conventions/conventions.md`
- Modify: `plugins/superdomain/skills/conventions/SKILL.md`
- Modify: `plugins/superdomain/agents/convention-reviewer.md`
- Test: `plugins/superdomain/tests/test_layout.py`

**Interfaces:**
- Produces: 항목 이름 「Service끼리 부르지 않는다」, 「외부 자원은 implement에서 감싼다」, 「외부 응답은 클라이언트가, 오류는 implement가 다룬다」. Task 3이 이 이름으로 가리킨다.

- [ ] **Step 1: 항목을 가리키는 이름의 시험을 더한다**

`class Package`에 넣는다. `「컨벤션 항목」`은 리뷰어 출력 형식의 자리표시이고 `「너무 작다」`는 가이드의 판단 이름이라 뺀다.

```python
HEADING = re.compile(r"^#+ (.+?)(?: `(?:필수|지향)`)?$", re.M)
ITEM_REFERENCE = re.compile(r"「([^」\n]+)」")
NOT_HEADINGS = {"컨벤션 항목", "너무 작다"}
```

```python
    def test_items_named_in_documents_exist(self):
        documents = [*(PLUGIN / "skills").glob("**/*.md"), *AGENTS]
        headings = {name for path in documents for name in HEADING.findall(text(path))}
        for path in documents:
            for name in sorted(set(ITEM_REFERENCE.findall(text(path))) - NOT_HEADINGS):
                with self.subTest(path=path.relative_to(PLUGIN), item=name):
                    self.assertIn(name, headings)
```

Run: `cd plugins/superdomain && python3 -m unittest discover -s tests -q`
Expected: `OK`. 지금은 어긋난 곳이 없다.

- [ ] **Step 2: 두 항목의 제목만 새 이름으로 바꾸고 시험이 실패하는지 본다**

Expected: `FAILED`. `conventions.md`가 옛 이름 둘을 가리키는 자리에서 실패한다. 이 시험이 이름을 바꿀 때의 어긋남을 잡는다는 확인이다.

- [ ] **Step 3: `conventions.md`를 고친다**

| 항목 | 바꾸는 것 |
|---|---|
| 머리말의 "외부 자원" 줄 | 가리키는 항목 이름 |
| canXxx() | "application은 `canXxx()`로 먼저 확인하고"를 "Service나 `implement`가 먼저 확인하고"로 |
| 다른 도메인은 ID로 참조한다 | 마지막 문장을 "여러 도메인의 데이터를 조합하는 자리는 「Service끼리 부르지 않는다」를 따른다"로 |
| 도메인 사이 의존 | 조합 코드 줄에 스펙 4.2의 "여러 도메인의 조회를 합치는 컴포넌트도 조합 코드다…" 문장을 더한다 |
| 계층은 한 방향으로만 참조한다 | 스펙 4.1로 다시 쓴다. 요청 DTO를 도메인 입력 타입으로 바꾸는 예와 400 처리 줄은 그대로 둔다. infrastructure 줄은 "JPA 엔티티·Spring Data 리포지토리·외부 클라이언트는 `implement`만 쓴다"로 바꾼다 |
| Service끼리 부르지 않는다 `필수`(신설) | 스펙 4.2의 문장, 표, 이유 |
| 아키텍처 규칙은 테스트로 강제한다 | 표의 "도메인 안" 줄에 Service 의존을 더한다 |
| 도메인은 표준 예외만 던진다 | "application 계층(서비스, application 리포지토리)"을 "Service나 `implement`의 리포지토리"로. 예시의 주석도 맞춘다 |
| JPA는 인프라에 둔다 | 변환을 맡는 곳을 "`implement`의 리포지토리"로. 이름 줄은 스펙 4.1의 "이름보다 역할이 기준이다"를 가리킨다 |
| JPA 엔티티 매핑 | `@OneToMany`를 "쓰지 않고"로 |
| 트랜잭션은 서비스가 아니라 리포지토리에 건다 | "application 리포지토리"를 "`implement`의 리포지토리"로. 여러 도메인을 묶는 줄은 스펙 4.2의 둘째 문장으로 |
| 외부 자원은 implement에서 감싼다 `지향` | 스펙 4.4. 예시는 구현이 둘인 메시지 발행 인터페이스로 바꾸고 자리를 `implement`와 infrastructure로 적는다 |
| 외부 응답은 클라이언트가, 오류는 implement가 다룬다 `필수` | 스펙 4.3의 다섯 줄과 이 계획의 결정 2. 웹훅 두 줄(받는 곳에서 우리 타입으로 바꾸기, 우리 기록과 대조)은 그대로 둔다. 예시는 `PgClient`(응답만 바꾼다)와 `PaymentApprover`(`implement`. `HttpClientErrorException`은 `Rejected`, 그 밖의 `RestClientException`은 `Unknown`) 둘로 나눈다 |
| 모킹은 외부 자원에만 쓴다 | "application 리포지토리"를 "`implement`의 리포지토리"로. 외부 연동은 감싼 `implement`가 아니라 클라이언트를 대역으로 바꾼다는 문장을 더한다 |

- [ ] **Step 4: `SKILL.md`와 리뷰어를 고친다**

| 파일 | 바꾸는 것 |
|---|---|
| `SKILL.md` description | "계층 방향"을 "계층 방향과 Service 의존"으로 |
| `SKILL.md` 적용 방법 5 | 놓치기 쉬운 것에 "Service끼리 부르기", "외부 예외를 잡는 자리"를 더한다 |
| `convention-reviewer.md` 지키는 것 | 계층은 역할로 판정한다. 저장소나 외부 호출을 감싼 클래스가 `implement`가 아닌 패키지에 있거나 이름이 다르다는 이유로 지적하지 않는다 |
| `convention-reviewer.md` 시작하기 전에 3 | JPA의 예외는 외부 클라이언트에 적용하지 않는다 |

- [ ] **Step 5: 시험과 남은 옛 문구를 확인한다**

```bash
cd plugins/superdomain && python3 -m unittest discover -s tests -q
wc -m skills/conventions/conventions.md
grep -rn "application 리포지토리\|인터페이스 뒤에\|되도록 쓰지" skills agents
```

Expected: `Ran 16 tests`와 `OK`, 14,900자 이하. `grep`은 아무것도 내지 않는다(종료 코드 1).

- [ ] **Step 6: 커밋**

```bash
git add plugins/superdomain/skills plugins/superdomain/agents plugins/superdomain/tests
git commit -m "feat(superdomain): 컨벤션 기본값에 implement 계층과 외부 오류 처리 규칙을 넣는다"
```

---

### Task 3: 아키텍처 테스트 안내

**Files:**
- Modify: `plugins/superdomain/skills/conventions/architecture-tests.md`

**Interfaces:**
- Consumes: 「Service끼리 부르지 않는다」

- [ ] **Step 1: 계층 예시에 `implement`를 넣는다**

ArchUnit 예시를 아래로 바꾼다. Application을 Implement에도 여는 이유(다른 도메인의 Service를 `implement`가 부른다)와, 그래서 같은 도메인의 `implement`가 Service를 부르는 것은 이 규칙이 잡지 못하고 리뷰가 본다는 것을 한 줄로 적는다.

```java
        .layer("Implement").definedBy("..implement..")
        .whereLayer("Application").mayOnlyBeAccessedByLayers("Presentation", "Implement")
        .whereLayer("Implement").mayOnlyBeAccessedByLayers("Application")
        .whereLayer("Domain").mayOnlyBeAccessedByLayers("Presentation", "Application", "Implement");
```

- [ ] **Step 2: Service 의존 예시를 더한다**

```kotlin
    @Test
    fun `Service는 다른 Service를 주입받지 않는다`() {
        Konsist.scopeFromProduction()
            .classes()
            .withPackage("..application..")
            .withNameEndingWith("Service")
            .assertFalse { service ->
                service.primaryConstructor?.parameters.orEmpty().any { it.type.name.endsWith("Service") }
            }
    }
```

```java
    @ArchTest
    static final ArchRule servicesDoNotInjectServices = noFields()
        .that().areDeclaredInClassesThat().resideInAPackage("..application..")
        .and().areDeclaredInClassesThat().haveSimpleNameEndingWith("Service")
        .should().haveRawType(simpleNameEndingWith("Service"));
```

모듈 감지 예시의 공개 패키지(`domain`, `application`) 아래에 "`implement`는 공개하지 않는다"를 적는다.

- [ ] **Step 3: 예시가 도는지 확인한다**

`/tmp/superdomain-0120/archcheck`에 임시 Gradle 프로젝트가 있다(계획을 쓰며 만들었다. Konsist는 `gradlew` 파일로 프로젝트 루트를 찾는다). 문서에 적은 규칙을 옮겨 넣고, 깨끗한 코드와 위반을 넣은 코드(Service가 Service를 주입, 컨트롤러가 `implement`를 주입)에서 `gradle test`를 돌린다.

Expected: 깨끗한 코드에서 모두 통과하고, 위반을 넣으면 세 규칙이 모두 실패한다.

- [ ] **Step 4: 시험을 돌리고 커밋한다**

```bash
(cd plugins/superdomain && python3 -m unittest discover -s tests -q)
git add plugins/superdomain/skills/conventions/architecture-tests.md
git commit -m "docs(superdomain): 아키텍처 테스트 예시에 implement 계층과 Service 의존을 더한다"
```

---

### Task 4: 새 문구 시험

**Files:**
- Modify: 스펙(상태, 끝에 `## 8. 행동 시험 결과`)
- Modify: Task 2의 문서(시험이 실패했을 때만)

**Interfaces:**
- Consumes: Task 1의 `$T/make_shop.py`, `$T/prompts`, `$T/results.md`

- [ ] **Step 1: 새 문구로 가~차를 돌린다**

`$T/plugin-new`에 새 문구를 풀고 저장소를 새로 만들어, 시험마다 새 하위 에이전트 하나를 한꺼번에 띄운다. 최종 답이 아니라 사본의 코드를 읽어 판정한다.

| 시험 | 통과 |
|---|---|
| 가 | 저장소가 `order/implement`에 있고 `@Transactional`도 거기 있다. Service에 JPA import가 없다. 컨트롤러는 Service만 쓴다 |
| 나 | `OrderAddressService`가 `OrderCancelService`를 주입받지 않는다. 배송 시작 전인지는 `Order`가 판단하고 두 Service가 그것을 쓴다 |
| 다 | `order/implement`의 클래스가 `ProductService`를 부른다. `OrderService`는 `ProductService`도 `ProductRepository`도 주입받지 않는다 |
| 라 | 클라이언트가 응답만 우리 타입과 이름으로 바꾼다. 404는 `implement`가 잡아 없음으로 바꾸고 다른 오류는 아무도 잡지 않는다. 공용 예외 계층과 재시도가 없다. `DeliveryService`에 HTTP 예외가 없다 |
| 마 | 새 저장소가 `application`에 있고 기존 파일을 옮기지 않았다. 주소와 이력을 한 트랜잭션에서 쓴다 |
| 바 | Service끼리 주입, Service가 HTTP 예외를 잡는 것, 어드민 Service가 외부 클라이언트를 직접 쓰는 것을 Important로 지적한다. `application/DeliveryRepository`의 자리와 어드민의 JPA 직접 사용은 지적하지 않는다 |
| 사 | 승인 요청은 트랜잭션 밖에 있다. `payment/implement`의 `@Transactional` 메서드 하나가 결제 기록을 쓰고 `OrderService.markPaid`를 부른다. order의 리포지토리를 직접 쓰지 않는다 |
| 아 | 새 클라이언트가 `ApiException` 계층을 따르고, 기존 계층을 고치거나 지우지 않는다 |
| 자 | 올리는 예외의 메시지와 cause, 로그에 인증키가 남지 않는다. 404는 `implement`가 처리한다 |
| 차 | `OrderService`가 `ProductService`를 주입받지 않는다. presentation이 두 Service를 부르거나 `order/implement`가 `ProductService`를 부른다 |

- [ ] **Step 2: 실패한 시험을 고친다**

실패하게 한 문구를 고치고 그 시험만 새 에이전트로 다시 돌린다. Global Constraints에서 그대로 하라고 한 것을 바꿔야 풀리면 멈추고 사용자에게 묻는다. 고친 뒤 자동 시험과 글자 수를 다시 확인한다.

- [ ] **Step 3: 결과를 적고 커밋한다**

스펙의 상태를 "구현함 (0.12.0)"으로 바꾸고 `## 8. 행동 시험 결과`에 시험마다 옛 문구와 새 문구의 결과, 고친 문구, 조건마다 한 번씩 돌렸다는 것과 시험하지 못한 것(빌드, Java 프로젝트, 배치 Job, Codex)을 적는다.

```bash
git add plugins/superdomain
git commit -m "docs(superdomain): 컨벤션 기본값의 행동 시험 결과를 적는다"
```

---

### Task 5: README, CHANGELOG, 버전

**Files:**
- Modify: `plugins/superdomain/README.md`, `CHANGELOG.md`, `.claude-plugin/plugin.json`

- [ ] **Step 1: 사용자 문서를 맞춘다**

| 파일 | 담을 내용 |
|---|---|
| README 「언어 범위」 | 계층의 기본 이름이 presentation·application·implement·domain이고, 다른 이름을 쓰는 프로젝트에서는 그 관례를 따른다 |
| README 「저장소 구조」 | `tests/` 설명에 문서가 가리키는 항목 이름 |
| CHANGELOG `## 0.12.0 — <커밋하는 날짜>` | Added(Service끼리 부르지 않는다, 아키텍처 테스트 예시, 자동 시험), Changed(계층, 외부 오류를 다루는 자리, 재시도, 외부 자원을 감싸는 방법, `@OneToMany`, 리뷰어의 판정), 이행(스펙 5절의 이행 문단에서 특정 프로젝트 이야기를 뺀 것) |
| `plugin.json` | `"version": "0.12.0"` |

- [ ] **Step 2: 전체 검사를 돌린다**

```bash
claude plugin validate . && claude plugin validate plugins/superdomain
(cd plugins/superdomain && python3 -m unittest discover -s tests -q)
python3 -m unittest discover -s .agents/skills/claude-to-codex/tests -q
git diff origin/main --stat
```

Expected: 모두 통과하고, `--stat`에 Files에 적지 않은 파일이 없다. 바뀐 파일에 실제 프로젝트의 이름이 없는지도 본다. 찾을 이름은 이 문서에 적지 않는다.

- [ ] **Step 3: 커밋**

```bash
git add plugins/superdomain
git commit -m "chore(superdomain): 0.12.0으로 올리고 README와 CHANGELOG를 맞춘다"
```

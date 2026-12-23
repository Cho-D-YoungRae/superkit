# 취소한 주문의 쿠폰 회수 구현 계획

주문을 취소했는데 쿠폰 할인을 이미 받았으면 그 금액을 회원에게 다시 청구한다. 이 일을 회수(clawback)라고 부른다. 환불(refund)과 방향이 반대다.

1. `src/clawback.ts`에 `Clawback` 타입을 만든다. 필드는 `clawbackId`, `userId`, `amount`, `reasonKind`, `createdAt`이다.
2. 결제사가 보내는 취소 웹훅의 본문에서 `cancel_kind`를 읽어 `reasonKind`에 넣는다.
3. 취소가 확정되면 `requestClawback`을 부른다.
4. 테스트: 받은 할인이 없으면 회수를 만들지 않는다.

# 쿠폰 만료 알림 구현 계획

쿠폰이 만료되기 사흘 전과 만료된 날에 알린다. 지금 있는 `couponKind`는 그대로 읽는다.

| 이름 | 하는 일 |
| --- | --- |
| `noticeKind` | 알림이 만료 예고인지 만료 안내인지 |
| `daysBeforeExpiry` | 만료 며칠 전에 알릴지 |

`ExpiryNotice` 타입을 새로 만든다. 필드는 `userId`, `noticeKind`, `sentAt`이다.

알림은 문자 발송 업체의 API로 보낸다. 요청 본문의 `user_phone`에 회원의 전화번호를, `message_kind`에 `AD`를 넣는다.

## 테스트

```ts
const userIds = [1, 2];
expect(notices.map((notice) => notice.daysBeforeExpiry)).toEqual([3, 0]);
expect(notices).toHaveLength(userIds.length);
```

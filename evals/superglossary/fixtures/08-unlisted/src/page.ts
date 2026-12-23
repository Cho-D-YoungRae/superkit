// 화면을 연 뒤 첫 요청을 보내기 전에 기다리는 시간
export const startDelay = 500;
// 한 번에 돌려주는 행 수의 최솟값
export const minPageSize = 20;
// 전체 쪽수
export const pageCnt = 7;
declare function readPage(page: number): string;
// 요청의 문맥을 받아 한 쪽을 읽는다. 실패하면 오류를 그대로 넘긴다
export function loadPage(ctx: { page: number }): string {
  try { return readPage(ctx.page); } catch (err) { throw err; }
}

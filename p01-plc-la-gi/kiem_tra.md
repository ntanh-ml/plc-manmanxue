# EP01 檢查紀錄 Check log

日期：2026-11-17；工具：ISPSoft 3.25 ＋ COMMGR 模擬器，機種 DVP-ES2；操作：作者本人。

EN: Run by the author in the ISPSoft 3.25 simulator (DVP-ES2) on 2026-11-17. INC added hundreds per press; INCP added exactly one.

| 步驟 | 操作 | 看到的結果 |
|---|---|---|
| 1 | 編譯 | 0 錯誤，9 steps |
| 2 | 下載、RUN、開監控 | D0 = 0，D1 = 0 |
| 3 | M1304 設成 ON | 可以從電腦切換 X0、X1 |
| 4 | X0 ON，約 1～2 秒後 OFF | D0 = 479 |
| 5 | 再重複幾次 | D0 = 1700；每次增加幾百，數量不固定（沒有逐次記錄） |
| 6 | X1 ON，保持不放 | D1 = 1，不再增加 |
| 7 | X1 OFF 再 ON | D1 = 2 |

- 狀態列的掃描時間是 0.2 ms（RUN），那是模擬器的數字，不能拿它和按住的 1～2 秒去推算掃描了幾圈，也不代表實機。
- 沒有做的：把 X0 那一行也改成 `INCP` 再測一次；沒有讀 D1010（掃描時間）。

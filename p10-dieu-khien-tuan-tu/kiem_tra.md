# EP10 檢查紀錄 Check log

日期：2026-11-24；工具：WPLSoft 模擬模式，機種 ES2；操作：作者本人。

EN: Run by the author in the WPLSoft simulator (ES2) on 2026-11-24. Versions A, B and B2 all behaved as expected.

| 版本 | 步驟 | 操作 | 看到的結果 |
|---|---|---|---|
| A | 1 | 編譯、下載、RUN | D0 = 0，Y0～Y2 都 OFF（steps 數沒有記錄） |
| A | 2 | X0、X1、X2、X3 依序各 ON→OFF | D0：1、2、3、0；每一步只有一個 Y 是 ON（Y0、Y1、Y2，最後全 OFF） |
| A | 2b | X1、X2 先保持 ON，再 X0 ON→OFF | 最後 D0 = 3，只有 Y2 ON；中間幾圈太快，看不到 |
| B | 3 | 編譯、下載、RUN | 24 steps；S0 ON，Y 都 OFF |
| B | 4 | X0、X1、X2 依序 | S20 時 Y0 ON；S30 時 Y1 ON；進 S40 後 **Y1 OFF**、Y2 ON |
| B | 5 | X3 | 回到 S0，Y2 OFF |
| B2 | 6 | 編譯後，X0、X1、X2 依序 | 28 steps；進 S40 後 **Y1 仍是 ON**、Y2 ON |
| B2 | 7 | X3 | 回到 S0，Y1、Y2 都 OFF |

版本 A 的例外（後退到底時 X0 還按著）是從程式順序推出來的，沒有在模擬器上另外測。

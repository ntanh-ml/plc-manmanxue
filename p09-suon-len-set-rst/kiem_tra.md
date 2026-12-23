# EP09 檢查紀錄 Check log

日期：2026-11-24；工具：WPLSoft 模擬模式，機種 ES2；操作：作者本人。

EN: Run by the author in the WPLSoft simulator (ES2) on 2026-11-24. All steps as expected.

| 步驟 | 操作 | 看到的結果 |
|---|---|---|
| 1 | 編譯 | 0 錯誤，28 steps；Y3 寫了兩次，但 WPLSoft 沒有警告 |
| 2 | 下載、RUN | 所有 Y 都 OFF |
| 3 | X1 ON、X2 OFF | **Y3 OFF、Y4 ON**、Y5 ON |
| 4 | X1 OFF、X2 ON | Y3 ON、Y4 OFF、Y5 ON |
| 5 | X0 ON→OFF，3 次 | Y1：ON、OFF、ON |
| 6 | 依序按 X5、X6、X7、X6 | Y7：ON、OFF、ON、OFF |

步驟 3 的監控畫面上，第二行的 Y3 接點沒有亮，Y4 卻是 ON：畫面顯示的是一圈掃描結束後的狀態，不是執行到那一行當下的狀態。

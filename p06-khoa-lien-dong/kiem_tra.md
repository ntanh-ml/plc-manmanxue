# EP06 檢查紀錄 Check log

日期：2026-11-24；工具：WPLSoft 模擬模式，機種 ES2；操作：作者本人。

EN: Run by the author in the WPLSoft simulator (ES2) on 2026-11-24. All steps as expected.

| 步驟 | 操作 | 看到的結果 |
|---|---|---|
| 1 | 編譯、下載、RUN | 0 錯誤，19 steps；Y1～Y4 都 OFF |
| 2 | X1 ON→OFF | Y1 ON 並保持 |
| 3 | Y1 ON 時，X2 ON→OFF | Y2 還是 OFF |
| 4 | X3 ON→OFF，再 X2 ON→OFF | Y1 OFF；Y2 ON 並保持 |
| 5 | X4 關掉 Y2；STOP；X1、X2 都設 ON；RUN | Y1 ON、Y2 OFF（寫在上面的先算）；放開 X1、X2 後 Y1 保持 |
| 6 | 沒有互鎖的那一組：X5 ON→OFF，X6 ON→OFF | **Y3、Y4 同時 ON** |
| 7 | X7 ON→OFF，X10 ON→OFF | Y3、Y4 都 OFF |

沒有檢查的：外部接線的互鎖、接觸器接點熔住的情況。模擬器做不到。

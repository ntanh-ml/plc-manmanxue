# EP05 檢查紀錄 Check log

日期：2026-11-24；工具：WPLSoft 模擬模式，機種 ES2；操作：作者本人。

EN: Run by the author in the WPLSoft simulator (ES2) on 2026-11-24. All steps as expected.

| 步驟 | 操作 | 看到的結果 |
|---|---|---|
| 1 | 編譯 | 0 錯誤，19 steps |
| 2 | 下載、RUN、開監控 | Y1～Y4 都 OFF |
| 3 | X1 ON→OFF | Y1 ON，放開後保持 |
| 4 | X2 ON→OFF | Y1 OFF |
| 5 | X2 ON 不放，再讓 X1 ON | Y1 OFF（停止優先） |
| 6 | X3 啟動、X4 停止，重做 3～5 | X3、X4 同時 ON 時，Y2 ON（啟動優先） |
| 7 | X5 ON→OFF；X6 ON→OFF；X5、X6 同時 ON | Y3 ON 並保持；OFF；同時 ON 時 OFF |
| 8 | X11 先設 ON，X10 ON→OFF | Y4 ON 並保持 |
| 9 | X11 OFF，再回到 ON | Y4 OFF，不會自己再啟動 |
| 10a | Y1 ON 時，當作 X2 斷線（X2 不會變 ON） | Y1 一直 ON，按停止沒有用 |
| 10b | Y4 ON 時，X11 設成 OFF 當作斷線 | Y4 馬上 OFF；X11 還是 OFF 時，X10 也不能啟動 |

「斷線」是用切換 X 來代替，沒有在真的配線上試。

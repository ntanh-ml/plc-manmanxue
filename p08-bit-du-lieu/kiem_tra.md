# EP08 檢查紀錄 Check log

日期：2026-11-24；工具：WPLSoft 模擬模式，機種 ES2；操作：作者本人。

EN: Run by the author in the WPLSoft simulator (ES2) on 2026-11-24. 32767 + 1 gave D0 = 0 with M1022 and M1020 on.

| 步驟 | 操作 | 看到的結果 |
|---|---|---|
| 1 | 編譯 | 0 錯誤；原本的程式顯示 30 steps，檢查版 63 steps（原本那次的比較指令那一段多 1 個 step，原因沒有查） |
| 2 | 下載、RUN | D0 = 0，Y0 OFF |
| 3 | X0 ON→OFF | D0 = 32767，Y0 ON；Y10～Y12 OFF |
| 4 | X1 ON→OFF（加一） | **D0 = 0**，Y0 OFF；M1020 ON、M1021 OFF、M1022 ON |
| 5 | X4 ON→OFF；X5 ON→OFF | D0 = 100 時 Y0 OFF；D0 = 101 時 Y0 ON |
| 6 | X3 ON | D20 = 24464，D21 = 1，合起來是 90000 |

步驟 4 用原本的程式和檢查版各跑一次，D0 都是 0。這和手冊 3-75 頁的旗標示意圖一致（32,767 的下一個是 0）；實機沒有確認。

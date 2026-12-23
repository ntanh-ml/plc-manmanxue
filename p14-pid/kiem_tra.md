# EP14 檢查紀錄 Check log

**結論：PID 還沒有驗證。** WPLSoft／ISPSoft 的模擬器不支援 PID 指令（[台達 FAQ](https://www.deltaww.com/en-us/FAQ/332)）。

EN: Not verified. The simulator does not support the PID instruction; MV stayed at 0 on 2026-11-24. The planned tests below still need real hardware.

## 做過的（2026-11-24，WPLSoft 2.53 模擬模式，機種 ES2）

| 操作 | 看到的結果 |
|---|---|
| 編譯測試版 | 0 錯誤，150 steps |
| 下載、RUN | 參數有填進去（D0 = 500、D100 = 10、D101 = 100、D106 = 1000） |
| RUN 約 5 分鐘 | MV（D150）= 0，PV（D1）= 0 |
| 重新 RUN，X1 ON（KI = 50），等 1 分鐘 | D102 = 50，但 MV、PV 還是 0 |

程式由作者輸入並編譯；中間兩項由 AI 助理操作；最後一項由作者本人確認。

## 待測（要用實機，測試前先寫好，看到結果後不改參數）

| 測試 | KP | KI | 模式 | PV 停在哪裡 | PV 最高 |
|---|---|---|---|---|---|
| 1 只開比例 | 100 | 0 | K0 | 尚未執行 | 尚未執行 |
| 2 加積分 | 100 | 50 | K0 | 尚未執行 | 尚未執行 |
| 3a 積分加大 | 100 | 200 | K0 | 尚未執行 | 尚未執行 |
| 3b 只換控制模式 | 100 | 200 | K5 | 尚未執行 | 尚未執行 |

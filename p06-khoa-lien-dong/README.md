# EP06 階梯圖②：互鎖｜Interlock

影片 Video：即將上架 · [English below](#english)

> **狀態：已在 WPLSoft 模擬器上執行**（2026-11-24，[檢查紀錄](kiem_tra.md)）。
> 模擬／教學示意，非現場案例。

![Y1 接通、Y2 被擋住時的 WPLSoft 監控畫面](p06_wplsoft_Y1_ON_Y2_OFF.png)

## 程式做什麼

正轉和反轉不能同時輸出。Y1、Y2 這一組在自己的線上串了對方的 b 接點；Y3、Y4 是同樣的寫法，但**故意拿掉互鎖**，用來對照。

| 裝置 | 有互鎖 | 沒有互鎖（對照） |
|---|---|---|
| 正轉啟動／停止 | X1／X3 | X5／X7 |
| 反轉啟動／停止 | X2／X4 | X6／X10 |
| 正轉輸出 | Y1 | Y3 |
| 反轉輸出 | Y2 | Y4 |

**不要把 Y3、Y4 那兩行用在真的正反轉馬達上。** 就算用 Y1、Y2 的寫法，程式也只知道自己有沒有輸出，不知道接觸器真的放開了沒有；外部的硬體互鎖還是一定要做。這個範例也沒有換向等待時間：按住 X2 再按 X3，Y1 關掉和 Y2 接通在同一次掃描裡（依程式推算，沒有在模擬器上測）。

## 檔案

- [p06_kiem_gia_lap.dvp](p06_kiem_gia_lap.dvp)：WPLSoft 專案，機種 ES2，19 steps
- [p06_kiem_gia_lap.il](p06_kiem_gia_lap.il)：同一份程式的指令表
- [p06_wplsoft_Y1_ON_Y2_OFF.png](p06_wplsoft_Y1_ON_Y2_OFF.png)：Y1 ON、Y2 被擋住時的監控畫面（視窗標題寫 p05，是因為當時還沒另存新檔，程式內容是這一集的）
- [kiem_tra.md](kiem_tra.md)：檢查紀錄

## 怎麼重跑

照[上一層 README](../README.md) 的 WPLSoft 步驟開模擬器，再照檢查紀錄逐步操作。

參考：台達《操作手冊－程式篇》（2017/01/25）1-19 頁，例 6；外部互鎖見三菱《FX5U User's Manual (Hardware)》JY997D55301，147 頁。

## English

Forward/reverse interlock: each output is blocked by the other's normally closed contact (Y1/Y2). Y3/Y4 are the same rungs with the interlock **deliberately removed**, for comparison only; do not use them on a real reversing starter. A program interlock does not replace a hard-wired one, because the PLC cannot tell whether a contactor has really opened. **Status: run in the WPLSoft simulator on 2026-11-24; every step behaved as expected.** Teaching example, not a real site.

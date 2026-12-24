# EP05 階梯圖①：自保持｜Self-holding circuit

影片 Video：即將上架 · [English below](#english)

> **狀態：已在 WPLSoft 模擬器上執行**（2026-11-24，[檢查紀錄](kiem_tra.md)）。
> 模擬／教學示意，非現場案例。

![Y1 接通時的 WPLSoft 監控畫面](p05_wplsoft_Y1_ON.png)

## 程式做什麼

四種「按一下就保持」的寫法放在一起比：

| 輸出 | 啟動 | 停止 | 寫法 | 兩個同時按 |
|---|---|---|---|---|
| Y1 | X1 | X2（常開） | 自保持，停止串在整條線上 | 停止優先 |
| Y2 | X3 | X4（常開） | 停止只串在自保持那一條 | 啟動優先 |
| Y3 | X5 | X6（常開） | `SET`／`RST`，`RST` 寫在後面 | 停止優先 |
| Y4 | X10 | X11（**常閉**） | 停止按鈕接常閉，程式用 a 接點 | 停止優先 |

Y4 這一組的重點是斷線：停止按鈕的線斷了，X11 變成 OFF，馬達會停下來，而不是停不下來。

## 檔案

- [p05_kiem_gia_lap.dvp](p05_kiem_gia_lap.dvp)：WPLSoft 專案，機種 ES2，19 steps
- [p05_kiem_gia_lap.il](p05_kiem_gia_lap.il)：同一份程式的指令表
- [p05_wplsoft_Y1_ON.png](p05_wplsoft_Y1_ON.png)：Y1 ON 時的監控畫面
- [kiem_tra.md](kiem_tra.md)：檢查紀錄

## 怎麼重跑

照[上一層 README](../README.md) 的 WPLSoft 步驟開模擬器，再照檢查紀錄逐步操作。X11 要先設成 ON，代表常閉按鈕沒有被按。

參考：台達《操作手冊－程式篇》（2017/01/25）1-18 頁，例 1～例 3；Y4 這一組是另外加的。

## English

Four ways to latch an output: stop-priority seal-in (Y1), start-priority seal-in (Y2), `SET`/`RST` (Y3), and a seal-in with a normally closed stop button (Y4), which drops out if the stop wire breaks. **Status: run in the WPLSoft simulator on 2026-11-24; every step behaved as expected.** The simulator checks logic only, not wiring. Teaching example, not a real site.

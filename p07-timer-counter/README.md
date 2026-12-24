# EP07 階梯圖③：計時器與計數器｜Timers and counters

影片 Video：即將上架 · [English below](#english)

> **狀態：已在 WPLSoft 模擬器上執行**（2026-11-24，[檢查紀錄](kiem_tra.md)）。
> 模擬／教學示意，非現場案例。

![T0 數到一半的 WPLSoft 監控畫面](p07_wplsoft_T0_dem_do.png)

## 程式做什麼

| 輸入 | 動作 | 輸出 |
|---|---|---|
| X0 | `TMR T0 K50`：一般用計時器，斷開就歸零 | 到 5 秒 Y0 ON |
| X1 | `TMR T250 K50`：積算型計時器，斷開會停住，再接通繼續數 | 累計 5 秒 Y1 ON |
| X2 | `RST T250` | Y1 OFF |
| X3 | `CNT C0 K5`：每次接通加一 | 第 5 次 Y2 ON |
| X4 | `RST C0` | Y2 OFF |

T0 和 T250 都是 100 ms 的計時器，所以 K50 是 5 秒。

## 檔案

- [p07_kiem_gia_lap.dvp](p07_kiem_gia_lap.dvp)：WPLSoft 專案，機種 ES2，30 steps
- [p07_kiem_gia_lap.il](p07_kiem_gia_lap.il)：同一份程式的指令表
- [p07_wplsoft_T0_dem_do.png](p07_wplsoft_T0_dem_do.png)：T0 數到一半的監控畫面
- [kiem_tra.md](kiem_tra.md)：檢查紀錄

## 怎麼重跑

照[上一層 README](../README.md) 的 WPLSoft 步驟開模擬器，再照檢查紀錄逐步操作。模擬器的時間和電腦速度有關，只能看順序，不能拿來量計時器準不準。

參考：台達《操作手冊－程式篇》（2017/01/25）2-29～2-31 頁（計時器、計數器）、3-268 頁（TMR）、3-269 頁（CNT）。

## English

A normal timer that resets when its input drops (T0), a retentive timer that keeps its value and needs `RST` (T250), and a counter (C0). Both timers use a 100 ms base, so K50 means 5 seconds. **Status: run in the WPLSoft simulator on 2026-11-24; every step behaved as expected.** Simulator timing depends on the PC and says nothing about timer accuracy. Teaching example, not a real site.

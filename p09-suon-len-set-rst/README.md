# EP09 上升緣、SET／RST、雙線圈｜Rising edge, SET/RST and the double coil

影片 Video：即將上架 · [English below](#english)

> **狀態：已在 WPLSoft 模擬器上執行**（2026-11-24，[檢查紀錄](kiem_tra.md)）。
> 模擬／教學示意，非現場案例。

![X1 ON、X2 OFF 時的 WPLSoft 監控畫面](p09_wplsoft_buoc3_cuon_doi.png)

## 程式做什麼

| 區塊 | 裝置 | 看什麼 |
|---|---|---|
| 雙線圈（**故意寫錯**） | X1、X2 都輸出 Y3；中間一行用 Y3 的接點輸出 Y4 | 後面那一行說了算；夾在中間的程式卻看到另一個值 |
| 改正 | X1 或 X2 輸出 Y5 | 條件併成一行 |
| 上升緣 | X0 用 `LDP` 產生 M0，切換 Y1 | 按一下 ON，再按一下 OFF |
| SET／RST | X5、X7 讓 Y7 ON，X6 讓 Y7 OFF | 同一個輸出要在好幾個地方控制 |

Y3 的寫法是反例，請不要照抄。

## 檔案

- [p09_kiem_gia_lap.dvp](p09_kiem_gia_lap.dvp)：WPLSoft 專案，機種 ES2，28 steps
- [p09_kiem_gia_lap.il](p09_kiem_gia_lap.il)：同一份程式的指令表
- [p09_wplsoft_buoc3_cuon_doi.png](p09_wplsoft_buoc3_cuon_doi.png)：X1 ON、X2 OFF 時的監控畫面（Y3 OFF、Y4 ON）
- [kiem_tra.md](kiem_tra.md)：檢查紀錄

## 怎麼重跑

照[上一層 README](../README.md) 的 WPLSoft 步驟開模擬器，再照檢查紀錄逐步操作。

參考：台達《操作手冊－程式篇》（2017/01/25）1-18 頁（SET／RST）、1-21 頁（例 11 觸發電路）。

## English

A deliberately wrong double coil (Y3 is written twice, so the last rung wins, while a rung in between still sees the first value), the corrected version (Y5), a push-on/push-off toggle using a rising edge (`LDP`), and one output driven from several places with `SET`/`RST`. WPLSoft compiled the double coil without any warning. **Status: run in the WPLSoft simulator on 2026-11-24; every step behaved as expected.** Teaching example, not a real site.

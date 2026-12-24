# EP10 順序控制｜Sequence control: step number vs. STL

影片 Video：即將上架 · [English below](#english)

> **狀態：已在 WPLSoft 模擬器上執行**（2026-11-24，三個版本都跑過，[檢查紀錄](kiem_tra.md)）。
> 模擬／教學示意，非現場案例。

![版本 B 走到 S40 的 WPLSoft 監控畫面](p10_wplsoft_B_S40.png)

## 程式做什麼

一台推料機依序前進、夾緊、後退，用兩種寫法做同一件事。

| 裝置 | 用途 |
|---|---|
| X0 | 啟動 |
| X1／X2／X3 | 前進極限／夾緊確認／後退極限 |
| Y0／Y1／Y2 | 前進／夾緊／後退 |

| 版本 | 寫法 |
|---|---|
| A | 用 D0 記住現在是第幾步（0 等待、1 前進、2 夾緊、3 後退）。先輸出，再換步；換步那幾行倒過來寫，同一圈才不會連跳好幾步 |
| B | 步進階梯 `STL`：S0 等待、S20 前進、S30 夾緊、S40 後退。離開 S30 時，用 `OUT` 的 Y1 會變成 OFF |
| B2 | 和 B 相同，但夾緊改用 `SET Y1`：進 S40 後 Y1 仍是 ON，回到 S0 才由 `RST` 清除 |

版本 A 有一個例外：後退到底時，X0 如果還按著，同一圈會從等待直接再進到前進。版本 B、B2 也一樣會再啟動，只是晚一、兩圈（從程式順序推出來的，沒有在模擬器上測）。要避免的話，啟動條件改用 X0 的上升緣。

## 檔案

- 版本 A：[.dvp](p10_kiem_gia_lap_A.dvp)、[.il](p10_kiem_gia_lap_A.il)
- 版本 B：[.dvp](p10_kiem_gia_lap_B.dvp)、[.il](p10_kiem_gia_lap_B.il)（24 steps）
- 版本 B2：[.dvp](p10_kiem_gia_lap_B2.dvp)、[.il](p10_kiem_gia_lap_B2.il)（28 steps）
- 監控畫面：[B 在 S40](p10_wplsoft_B_S40.png)、[B 回到 S0](p10_wplsoft_B_ve_S0.png)、[B2 在 S40](p10_wplsoft_B2_S40_Y1_SET.png)
- [kiem_tra.md](kiem_tra.md)：檢查紀錄

## 怎麼重跑

照[上一層 README](../README.md) 的 WPLSoft 步驟開模擬器。三個版本用同樣的 Y0～Y2，要分開下載，一次跑一個。

參考：台達《操作手冊－程式篇》（2017/01/25）第 5 章，5-2～5-5 頁（STL、RET、SFC）。

## English

One advance–clamp–retract sequence written two ways: a step number in D0 (A) and Delta's step ladder `STL` (B). In B the clamp output Y1 is driven by `OUT` and turns off when the step ends; in B2 it uses `SET`, so it stays on until it is reset in S0. **Status: all three versions run in the WPLSoft simulator on 2026-11-24; every step behaved as expected.** Known exception in A: if X0 is still held when the retract limit is reached, the sequence restarts within the same scan. B and B2 restart too, a scan or two later (worked out from the program order, not tested in the simulator). Teaching example, not a real site.

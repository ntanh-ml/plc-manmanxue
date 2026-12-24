# EP11 程式架構｜Structuring a program: CALL, CJ, ANS

影片 Video：即將上架 · [English below](#english)

> **狀態：已在 WPLSoft 模擬器上執行**（2026-11-24，三段合成一份一起跑，[檢查紀錄](kiem_tra.md)）。
> 模擬／教學示意，非現場案例。

## 程式做什麼

三段小程式，各看一個整理程式的工具：

| 段 | 指令 | 裝置 | 看什麼 |
|---|---|---|---|
| A 副程式 | `CALL`、`SRET`、`FEND` | X0 呼叫 P2，P2 輸出 Y0；X1 輸出 Y1 | `SRET` 之後回到 `CALL` 的下一個指令 |
| B 條件跳躍 | `CJ` | X10 切到手動，跳過 X11 → Y10 | **被跳過的輸出會保留跳躍前的狀態** |
| C 警報 | `ANS`、`ANRP` | X3 持續 5 秒 → S999；X4 復歸 | 異常消失後，S999 還是 ON |

B 是要小心的地方：切到手動以後，就算 X11 關掉，Y10 還是 ON。輸出最好放在不會被跳過的共用區塊。

A 段也有同樣的情況：X0 關掉以後，P2 不再執行，Y0 沒有人改寫，會一直是 ON。這是照掃描順序推出來的，模擬器上只測了 X0 ON，沒有測 X0 OFF。

## 檔案

- 分開的三段：[p11_A_CALL.il](p11_A_CALL.il)、[p11_B_CJ.il](p11_B_CJ.il)、[p11_C_ANS.il](p11_C_ANS.il)
- 實際拿去跑的合併版：[p11_kiem_gia_lap.dvp](p11_kiem_gia_lap.dvp)、[p11_kiem_gia_lap.il](p11_kiem_gia_lap.il)。三段的裝置不重複，另外加了 `LD S999`／`OUT Y20`，方便看警報點
- [kiem_tra.md](kiem_tra.md)：檢查紀錄

## 怎麼重跑

照[上一層 README](../README.md) 的 WPLSoft 步驟打開合併版，再照檢查紀錄逐步操作。

參考：台達《操作手冊－程式篇》（2017/01/25）2-50 頁（CALL）、3-41 頁（CJ）、3-110 頁（ANS）、3-111 頁（ANR）。

## English

Three small sets of rungs: a subroutine (`CALL`/`SRET`), a conditional jump (`CJ`) and a timed alarm (`ANS`/`ANRP`). The point to remember is `CJ`: an output inside the skipped block **keeps its last state**, so Y10 stays on even after X11 is released. By the same reasoning Y0 in the subroutine should stay on after X0 turns off; that step was not tested in the simulator. **Status: run in the WPLSoft simulator on 2026-11-24 as one merged program; every step behaved as expected.** Teaching example, not a real site.

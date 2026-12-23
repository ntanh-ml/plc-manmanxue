# EP01 PLC 是什麼：掃描週期｜What a PLC does: the scan cycle

影片 Video：[YouTube](https://youtu.be/oUeOQcxYPl0) · [English below](#english)

> **狀態：已在 ISPSoft 模擬器上執行**（2026-11-17，[檢查紀錄](kiem_tra.md)）。
> 模擬／教學示意，非現場案例。

## 程式做什麼

只有兩行，用來看「程式一直重跑」這件事：

- X0 接通時執行 `INC D0`：每掃描一圈就加一，所以按一下會加好幾百。
- X1 接通時執行 `INCP D1`：只在剛接通的那一圈加一。

| 裝置 | 用途 |
|---|---|
| X0、X1 | 兩個測試用的按鈕 |
| D0 | `INC` 的結果 |
| D1 | `INCP` 的結果 |

## 檔案

- [p01.il](p01.il)：指令表。當時是在 ISPSoft 裡畫成階梯圖，共 9 steps。
- [kiem_tra.md](kiem_tra.md)：檢查紀錄。

## 怎麼重跑

照[上一層 README](../README.md) 的步驟輸入程式、開模擬器，先把 M1304 設成 ON，再切換 X0 和 X1，看 D0 和 D1。D0 加多少，和電腦速度、按多久有關，不會每次一樣。

## English

Two rungs that show the scan cycle. While X0 is on, `INC D0` adds one on every scan, so a single press adds hundreds. `INCP D1` adds one only on the scan where X1 turns on. **Status: run in the ISPSoft simulator on 2026-11-17.** The size of the jump in D0 depends on the PC and on how long X0 is held. Teaching example, not a real site.

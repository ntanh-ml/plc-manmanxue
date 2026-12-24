# EP12 4–20 mA 與工程單位換算｜Scaling a 4–20 mA reading

影片 Video：即將上架 · [English below](#english)

> **狀態：已在 WPLSoft 模擬器上執行**（2026-11-24，[檢查紀錄](kiem_tra.md)）。只檢查換算，沒有接類比模組。
> 模擬／教學示意，非現場案例。

![D0 = 1200 時的 WPLSoft 監控畫面](p12_wplsoft_D0_1200.png)

## 程式做什麼

把類比輸入的原始值換成溫度。假設原始值 400～2000 對應 0～1000 °C：

溫度 ＝（原始值 − 400）× 1000 ÷ 1600

| 暫存器 | 內容 |
|---|---|
| D0 | 原始值（這裡用按鈕放進去，代替類比輸入） |
| D10 | D0 − 400 |
| D21、D20 | D10 × 1000（32 位元） |
| D31、D30 | 溫度；餘數在 D33、D32 |
| D40 | 對照用（先除再乘）：先除以 1600 的商，餘數在 D41 |
| D51、D50 | 對照用（先除再乘）：D40 再乘 1000 的結果 |

順序很重要：整數除法會捨去小數，先除再乘，1200 會算成 0 度，而不是 500 度。

## 檔案

- [p12.il](p12.il)：先乘再除（影片裡的寫法）
- [p12_chia_truoc.il](p12_chia_truoc.il)：先除再乘（**反例**）
- [p12_kiem_gia_lap.dvp](p12_kiem_gia_lap.dvp)、[p12_kiem_gia_lap.il](p12_kiem_gia_lap.il)：實際拿去跑的合併版，67 steps；多了 X0～X3，把 400／1200／2000／1000 放進 D0
- [p12_wplsoft_D0_1200.png](p12_wplsoft_D0_1200.png)：D0 = 1200 的監控畫面
- [kiem_tra.md](kiem_tra.md)：檢查紀錄

## 怎麼重跑

照[上一層 README](../README.md) 的 WPLSoft 步驟打開合併版，按 X0～X3 換不同的 D0，看 D30 和 D50。

參考：台達《操作手冊－程式篇》（2017/01/25）3-76～3-79 頁（SUB、MUL、DIV）。原始值 400～2000 取自三菱《FX5U User's Manual (Hardware)》JY997D55301，附錄 3（250 Ω 接法、預設設定）；台達類比模組的數值範圍不同，要查自己的模組。

## English

Converts a raw analog value to temperature, assuming 400–2000 counts map to 0–1000 °C. Multiply first and divide last with a 32-bit `DDIV`: integer division drops the remainder, so dividing first turns a raw value of 1200 into 0 °C instead of 500 °C. **Status: run in the WPLSoft simulator on 2026-11-24; every value matched.** Only the arithmetic was checked; no analog module was connected, and the raw range depends on your module. Teaching example, not a real site.

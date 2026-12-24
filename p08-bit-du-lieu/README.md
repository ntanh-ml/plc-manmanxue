# EP08 位元與資料｜Bits, words and overflow

影片 Video：即將上架 · [English below](#english)

> **狀態：已在 WPLSoft 模擬器上執行**（2026-11-24，[檢查紀錄](kiem_tra.md)）。
> 模擬／教學示意，非現場案例。

![加一之後的 WPLSoft 監控畫面](p08_wplsoft_buoc4_ladder.png)

## 程式做什麼

看一個 16 位元的 D 放不下時會怎樣。

| 輸入 | 動作 |
|---|---|
| X0 | `MOV K32767 D0`：把最大的正數放進 D0 |
| X1 | `ADDP D0 K1 D0`：再加一 |
| （一直比較） | `LD> D0 K100`：D0 大於 100 時 Y0 ON |
| X3 | `MUL K300 K300 D20`：乘積 90000 要用 D21、D20 兩個一起放 |

在模擬器上，32767 加一以後 **D0 = 0**，進位旗標 M1022 和零旗標 M1020 都 ON。和手冊 3-75 頁的旗標示意圖一致，但沒有在實機上確認。

## 檔案

- [p08.il](p08.il)：影片裡的程式
- [p08_kiem_gia_lap.dvp](p08_kiem_gia_lap.dvp)、[p08_kiem_gia_lap.il](p08_kiem_gia_lap.il)：檢查用的版本，63 steps。前面和 `p08.il` 相同，後面多了幾行，方便在階梯圖上看旗標和 32 位元的值：X4／X5 把 100／101 放進 D0，Y10／Y11／Y12 記住 M1020／M1021／M1022，D30 顯示乘積的高 16 位元（D21 的值），D41、D40 顯示完整的 32 位元乘積
- 監控畫面：[加一之後，原本的程式](p08_wplsoft_buoc4_ladder.png)、[加一之後，看旗標](p08_wplsoft_buoc4_co.png)、[乘法](p08_wplsoft_buoc6_MUL.png)
- [kiem_tra.md](kiem_tra.md)：檢查紀錄

## 怎麼重跑

照[上一層 README](../README.md) 的 WPLSoft 步驟打開 `p08_kiem_gia_lap.dvp`，再照檢查紀錄逐步操作。

參考：台達《操作手冊－程式篇》（2017/01/25），API 12 MOV、API 20 ADD、API 22 MUL、API 225 LD>。

## English

What happens when a 16-bit register runs out of room. Adding 1 to 32767 gave **D0 = 0** in the simulator, with the carry flag M1022 and zero flag M1020 on; this has not been confirmed on hardware. A 300 × 300 product needs the 32-bit pair D21:D20. `p08.il` is the program from the video; the `.dvp` adds rungs that make the flags visible. **Status: run in the WPLSoft simulator on 2026-11-24.** Teaching example, not a real site.

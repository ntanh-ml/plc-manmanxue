# EP18 ST 與功能塊｜Structured Text and function blocks

影片 Video：即將上架 · [English below](#english)

> **狀態：尚未執行。** 還沒有在 CODESYS 上編譯或執行過（[待測項目](kiem_tra.md)）。
> 模擬／教學示意，非現場案例。

## 程式做什麼

以 CODESYS V3 為例，把前幾集的階梯圖改用 ST 寫：

| 段落 | 內容 | 主要變數 |
|---|---|---|
| 自保持（EP05） | `bRun := (bStart OR bRun) AND NOT bStop;` | bStart、bStop、bRun |
| 4–20 mA 換算（EP12） | 一行實數運算 | iRaw → rTemp |
| 延遲接通（EP07） | 標準功能塊 `TON`，5 秒 | bTimerIn → bLamp |
| 三台馬達 | 同一個功能塊 `FB_Motor`，宣告三個實例 | fbM1、fbM2、fbM3 |

這裡的變數都是程式內部的變數，沒有對應到實際的輸入輸出點。

`FB_Motor` 是最簡單的寫法，不能直接拿去控制馬達：`xStart` 一直是 TRUE 的時候，故障一排除馬達就會自己再啟動。實際使用時，啟動要用上升緣，故障後也要先復歸。

## 檔案

- [FB_Motor.st](FB_Motor.st)：馬達功能塊，自保持加上故障就停
- [PLC_PRG.st](PLC_PRG.st)：主程式
- [kiem_tra.md](kiem_tra.md)：待測項目

## 怎麼執行

1. 在 CODESYS V3 建立 Standard project，PLC_PRG 的語言選 Structured Text（ST）。
2. 新增一個 POU，名稱 `FB_Motor`，類型 Function Block，語言 ST，貼上 `FB_Motor.st`。
3. 把 `PLC_PRG.st` 的 `VAR … END_VAR` 貼到宣告區，其餘貼到程式區。
4. Build，用 Online → Simulation 登入並啟動，再照 `kiem_tra.md` 逐項試。

選單名稱可能因版本而不同。

## English

The ladder logic from earlier episodes rewritten in Structured Text for CODESYS V3: a seal-in, a 4–20 mA conversion, an on-delay timer, and one motor function block used for three motors through three instances. **Status: not yet compiled or run.** The expected behaviour in `kiem_tra.md` is reasoning, not a result. `FB_Motor` is kept minimal: if `xStart` stays TRUE, the motor restarts by itself once the fault clears, so real use needs a rising-edge start and a reset step. Teaching example, not a real site.

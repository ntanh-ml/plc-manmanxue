# EP14 PID 指令｜The PID instruction

影片 Video：即將上架 · [English below](#english)

> **狀態：尚未執行。** 程式可以編譯，但 WPLSoft 模擬器不支援 PID 指令：2026-11-24 試過，輸出一直是 0（[檢查紀錄](kiem_tra.md)）。要在實機上才能驗證。
> 模擬／教學示意，非現場案例。

## 程式做什麼

用 `PID D0 D1 D100 D150` 控制一個**寫在程式裡的假對象**：每 100 ms，PV 往 MV 靠近十分之一。它代表會自己穩定下來的加熱器，不是真的設備。

| 暫存器 | 內容 | 設定值 |
|---|---|---|
| D0 | 目標值 SV | 500 |
| D1 | 現在值 PV | 從 0 開始 |
| D150 | 輸出值 MV | |
| D100 | 取樣時間（單位 10 ms） | 10 ＝ 100 ms |
| D101／D102／D103 | KP／KI／KD | 100／0／0 |
| D104 | 控制模式 | K0 |
| D105 | 偏差不作用範圍 | 0 |
| D106／D107 | MV 上限／下限 | 1000／0 |
| D108／D109 | 積分上限／下限 | 0／0（不限制） |

PID 會用到 D100～D119 連續 20 個暫存器，其他程式不要占用。

## 檔案

- [p14.il](p14.il)：基本版（只開比例）
- [p14_kiem_gia_lap.dvp](p14_kiem_gia_lap.dvp)、[p14_kiem_gia_lap.il](p14_kiem_gia_lap.il)：測試版，150 steps；多了 X1（KI = 50）、X2（KI = 200）、X3（模式 K5），D20 記錄 PV 的最高值
- [p14_wplsoft_PID_MV0.png](p14_wplsoft_PID_MV0.png)：模擬器裡 MV 一直是 0 的畫面
- [kiem_tra.md](kiem_tra.md)：檢查紀錄和還沒做的測試

## 怎麼重跑

要有支援 PID 指令的 DVP-ES2 實機。只在桌上測，**不要接加熱器或馬達**：對象是程式裡算出來的，不需要接任何輸出。下載測試版、RUN，再照檢查紀錄的「待測」表逐項做。

參考：台達《操作手冊－程式篇》（2017/01/25）3-246～3-252 頁（API 88 PID）；[台達 FAQ：模擬器不支援的指令](https://www.deltaww.com/en-us/FAQ/332)。

## English

Delta's `PID` instruction driving a made-up first-order process that is calculated inside the same program. **Status: not verified.** The program compiles, but the WPLSoft simulator does not support the PID instruction; when tried on 2026-11-24 the output stayed at 0. It needs a real DVP-ES2, on the bench, with nothing connected to the outputs. Teaching example, not a real site.

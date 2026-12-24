# EP24 實戰：一條分揀線｜A sorting line, start to finish

影片 Video：即將上架 · [English below](#english)

> **狀態：只做過程式邏輯檢查，尚未在模擬器上執行。** 用為這一集另外寫的 Python 小工具檢查 46 個步驟，全部符合預期（2026-12-22，[檢查紀錄](kiem_tra.md)）。2026-12-23 另外測了這 46 步沒有涵蓋的情況，找到幾個還沒修正的問題，寫在[已知的限制](#已知的限制)。程式輸入、編譯和邏輯檢查由 AI 助理操作。
> 模擬／教學示意，非現場案例；尺寸和速度都是示意的數值。

## 程式做什麼

輸送帶上只有入口有感測器，兩支推桿離檢測門 1000 mm 和 1800 mm。程式要記住每個箱子走到哪裡，時間到了才推。

- **分類**：有紅標就剔除（不推，直接走到底）；沒有紅標、高度超過 140 mm 去 B 道；其餘去 A 道。
- **距離換成脈波**：滾筒直徑 100 mm、編碼器每圈 1000 個脈波，所以 A 推桿是 3183 個脈波，B 推桿是 5730 個。
- **每一道一列先入先出**：箱子過檢測門時，把「現在的脈波數 ＋ 距離」用 `SFWRP` 排進那一道的串列；最前面那一筆到了，就 `SET` 推桿，再用 `SFRDP` 讀出來。分成兩列，去 A 道的箱子才不會被前面去 B 道的箱子擋住。
- **跨過 32767**：C243 是 32 位元，`SFWR`／`SFRD` 只有 16 位元，所以只存低 15 位元（`WAND … H7FFF`），再用差值判斷到了沒有。

## I/O 表

| 裝置 | 用途 |
|---|---|
| X0 | 編碼器脈波（高速計數器 C243） |
| X1 | 留空（C243 預設的清除輸入，程式用 M1243 關掉） |
| X2 | 檢測門光電感測器 |
| X3 | 高度感測器，箱子高於 140 mm 時 ON |
| X4 | 紅標感測器 |
| X5／X6 | A／B 推桿伸到底的極限開關 |
| Y0 | 輸送帶運轉（給變頻器） |
| Y1／Y2 | A／B 推桿電磁閥 |
| Y3／Y4／Y5 | 塔燈綠（運轉）／黃（等待）／紅（緊急停止，閃爍） |

人機介面按鈕：M0 啟動、M1 暫停、M2 緊急停止、M3 復歸、M4 清除串列和計數（測試用）。

| 暫存器 | 內容 |
|---|---|
| D0、D1 | 這一圈的 C243（32 位元） |
| D2 | C243 的低 15 位元 |
| D100～D109 | A 道串列：D100 是筆數，D101 起是目標 |
| D110～D119 | B 道串列：D110 是筆數，D111 起是目標 |
| D40／D41 | 現在位置減去 A／B 道最前面那一筆的目標 |

## 檔案

| 檔案 | 說明 |
|---|---|
| [p24_sorter01.il](p24_sorter01.il) | 指令表（IL），94 條，不用裝軟體就能看 |
| [p24_kiem_gia_lap.dvp](p24_kiem_gia_lap.dvp) | 同一份程式的 WPLSoft 專案，機種 ES2，239 steps |
| [kiem_logic_il.py](kiem_logic_il.py) | 檢查工具，只用 Python 標準函式庫；註解和輸出目前是越南文（ĐẠT = 符合，KHÁC = 不符）；註解裡提到的操作說明，內容已寫進 `kiem_tra.md` |
| [kiem_tra.md](kiem_tra.md) | 每一步的操作和結果 |

## 怎麼重跑

邏輯檢查（Python 3）：

```
python kiem_logic_il.py p24_sorter01.il
```

最後一行應該是 `46/46`。要在模擬器上跑，請看[上一層 README](../README.md) 的 WPLSoft 步驟；C243 能不能在模擬器裡直接設定數值，還沒確認。

## 已知的限制

- 程式在箱子前緣碰到檢測門（X2 上升緣）時就決定去向。如果紅標貼在箱子中間，X4 這時可能還沒 ON，要剔除的箱子就會被分到 A 或 B 道；影片裡的 3D 模擬是在箱子中心判斷，所以看不到這個問題。實機要等箱子通過後再判斷，或調整色標感測器的位置。現有的 46 步檢查都先把 X4 打開，沒有測到這種情況。
- C243 真的由 X0 計數、X1 不會清除，這兩件事都還沒驗證。
- **復歸時推桿可能馬上伸出。** 緊急停止以後，輸送帶還會滑行一小段。如果箱子的目標在這段時間到了，按 M3 復歸的時候 Y1／Y2 就會 ON，不會等 M0 啟動。復歸本身不應該讓機器動作，這一點沒改好之前不能用在實機。
- 脈波是從箱子**前緣**開始算的，所以推桿動作時，到推桿中心線的是前緣，箱子中心還差半個箱長。200 mm 的箱子差 100 mm（約 318 個脈波），推桿面寬 300 mm 還推得到；箱子更長就不一定。影片裡的 3D 模擬是從箱子中心算起。
- X3 也要在 X2 上升緣那一圈就已經 ON。只要晚一圈，高箱就會被分到 A 道。
- 緊急停止時正在推的箱子，復歸後不會再推；停止期間才進檢測門的箱子不會排進串列。這兩種箱子都會走到輸送帶尾端。
- 緊急停止再復歸後，串列裡的目標會保留。如果停機時有人把箱子拿走，推桿還是會照原本的目標推一次。
- 斷電再送電後，串列和計數會清除。已經過了檢測門的箱子不會被推，會走到尾端。
- 兩個箱子貼在一起時，X2 只有一次上升緣，第二個箱子不會被記住。
- 推桿如果一直碰不到極限開關，Y1／Y2 會一直 ON，程式沒有逾時警報。反過來，X5／X6 如果一直 ON，目標會照樣讀出，但推桿不會動作，也沒有警報。
- M2 只是程式裡的停止。真正的緊急停止要在 PLC 外面另外做安全電路。

參考：台達《DVP-ES2/EX2/SS2/SA2/SX2/SE&TP 操作手冊－程式篇》（2017/01/25），2-32～2-34 頁（高速計數器）、3-99 頁（SFWR）、3-100 頁（SFRD）。

## English

Boxes enter a conveyor through a single sensor gate. Red-labelled boxes are rejected, boxes taller than 140 mm go to lane B, the rest to lane A. The two pushers are 1000 mm and 1800 mm downstream (3183 and 5730 encoder pulses), so the program stores a target pulse count for every box in one FIFO per lane (`SFWRP`/`SFRDP`) and fires the pusher when the front target is reached. Targets keep only the low 15 bits so the comparison still works after the count passes 32767.

**Status: program logic check only, not yet run in a simulator.** A small Python interpreter written for this episode (`kiem_logic_il.py`, comments and output in Vietnamese) reads the 94 instructions and passes 46 of 46 check steps. The program compiles in WPLSoft (239 steps, 0 errors), but the high-speed counter input has not been verified. An AI assistant entered and compiled the program and ran the logic check. Extra tests on 2026-12-23, outside those 46 steps, found problems that are **not fixed yet**. If a box reaches its target while the belt coasts after an emergency stop, the pusher extends as soon as reset (M3) is pressed, before start (M0); do not use the program on a machine as it is. Targets are measured from the front edge of the box, so the pusher fires with the box centre still half a box length away (100 mm for a 200 mm box). A tall box goes to lane A if X3 turns on even one scan after X2. A box being pushed, or entering the gate, during an emergency stop runs to the end of the belt, and so do boxes already past the gate when power is lost. Two boxes that touch count as one. Queued targets are kept after a reset. There is no alarm if a pusher limit switch never turns on, or stays on. Teaching example with illustrative dimensions, not a real site.

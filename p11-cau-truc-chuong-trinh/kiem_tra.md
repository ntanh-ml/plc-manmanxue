# EP11 檢查紀錄 Check log

日期：2026-11-24；工具：WPLSoft 模擬模式，機種 ES2；操作：作者本人。跑的是合併版 `p11_kiem_gia_lap.dvp`，編譯 0 錯誤（steps 數沒有記錄，也沒有截圖）。

EN: Run by the author in the WPLSoft simulator (ES2) on 2026-11-24, as one merged program. All steps as expected.

| 段 | 步驟 | 操作 | 看到的結果 |
|---|---|---|---|
| A | 1 | X0 ON | Y0 ON（副程式有執行） |
| A | 2 | X1 ON | Y1 ON（回到主程式繼續） |
| B | 1 | X10 OFF，X11 ON | Y10 ON |
| B | 2 | X11 保持 ON，X10 ON（跳躍） | Y10 還是 ON |
| B | 3 | X10 ON 時，X11 OFF | **Y10 還是 ON** |
| B | 4 | X10 OFF | Y10 OFF |
| C | 1 | X3 ON 約 2 秒後 OFF | S999 OFF |
| C | 2 | X3 ON 超過 5 秒，再 OFF | S999 ON，X3 OFF 後仍是 ON |
| C | 3 | X4 ON→OFF | S999 OFF |

分開的三個 `.il` 沒有各自單獨跑過；裡面的指令都包含在合併版裡。X12 → Y11（B 段跳躍後的共用區塊）沒有記錄結果。A 段沒有測 X0 OFF：照掃描順序推，副程式不再執行，Y0 會停在 ON。

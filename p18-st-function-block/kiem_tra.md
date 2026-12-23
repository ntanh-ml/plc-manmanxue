# EP18 待測項目 Test plan

**還沒有執行過，下面只有預期，沒有結果。**

EN: Not run yet. The table lists expected behaviour only.

| 步驟 | 操作 | 預期 | 結果 |
|---|---|---|---|
| 0 | Build | 0 錯誤 | 尚未執行 |
| 1 | bStart 設 TRUE 再設 FALSE | bRun 保持 TRUE | 尚未執行 |
| 1b | bStop 設 TRUE | bRun 變成 FALSE | 尚未執行 |
| 2 | iRaw = 1200（初始值） | rTemp = 500.0 | 尚未執行 |
| 3 | bTimerIn 設 TRUE 不放 | 約 5 秒後 bLamp = TRUE，ET 停在 T#5S | 尚未執行 |
| 3b | 不到 5 秒就設回 FALSE | bLamp 一直是 FALSE，ET 回到 0 | 尚未執行 |
| 4 | bStart2 設 TRUE 再設 FALSE | 只有 bRun2 = TRUE | 尚未執行 |
| 4b | bFault2 設 TRUE | bRun2 變成 FALSE | 尚未執行 |

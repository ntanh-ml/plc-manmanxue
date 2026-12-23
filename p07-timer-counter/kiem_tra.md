# EP07 檢查紀錄 Check log

日期：2026-11-24；工具：WPLSoft 模擬模式；操作：作者本人。步驟 2～4 第一次在 SV2 機種上跑，換成 ES2 後重跑一次，結果相同；步驟 5 以後都在 ES2 上跑。

EN: Run by the author in the WPLSoft simulator (ES2) on 2026-11-24. All steps as expected.

| 步驟 | 操作 | 看到的結果 |
|---|---|---|
| 1 | 編譯、下載、RUN | 0 錯誤，30 steps |
| 2 | X0 ON 不放 | T0 數到 K50，大約 5 秒後 Y0 ON |
| 3 | X0 OFF | T0 = 0，Y0 OFF |
| 4 | X0 ON 約 2 秒就 OFF，做兩次 | 每次 T0 都回到 0，Y0 一直 OFF |
| 5 | X1 ON 約 3 秒後 OFF，再 ON | T250 停在原來的數字，再接著數；第二次接通時 Y1 ON |
| 6 | X1 OFF；再 X2 ON→OFF | X1 OFF 後 Y1 還是 ON、T250 停在 K50；`RST` 後 T250 = 0、Y1 OFF |
| 7 | X3 ON→OFF，5 次 | C0 = 1、2、3、4、5；第 5 次 Y2 ON |
| 8 | X3 再 2 次 | C0 停在 5，Y2 保持 ON |
| 9 | X4 ON→OFF | C0 = 0，Y2 OFF |
| 10 | X3 ON，保持約 2 秒 | C0 = 1，不再增加 |

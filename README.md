# PLC 圖解 🐌 PLC programs, step by step

YouTube 頻道 **[ML 慢慢學](https://www.youtube.com/@ml-step-by-step)**「PLC 圖解」系列的程式：從自保持、互鎖、計時器，一路到把前面全部串起來的分揀線。每一集一個資料夾，裡面有程式、I/O 表和檢查紀錄。

Programs for the **PLC 圖解** series (Traditional Chinese) on the YouTube channel ML 慢慢學. One folder per episode, each with the program, an I/O table and a check log that says exactly what has and has not been tested.

> **模擬／教學示意，非現場案例。** 程式是自己做來學習的例子，沒有用到任何公司或客戶的程式。
> Self-made teaching examples, not taken from any real site or customer.

想先看一個完整的例子，從 [EP24 一條分揀線](p24-day-chuyen-phan-loai/) 開始。Start with [EP24](p24-day-chuyen-phan-loai/) for one complete program.

## 📺 集數與檢查狀態 Episodes and check status

| # | 主題 Topic | 影片 Video | 程式 Program | 檢查狀態 Status |
|---|---|---|---|---|
| EP01 | 掃描週期 Scan cycle | [YouTube](https://youtu.be/oUeOQcxYPl0) | [p01-plc-la-gi](p01-plc-la-gi/) | 已在 ISPSoft 模擬器上執行 |
| EP05 | 自保持 Self-holding circuit | 即將上架 | [p05-tu-giu](p05-tu-giu/) | 已在 WPLSoft 模擬器上執行 |
| EP06 | 互鎖 Interlock | 即將上架 | [p06-khoa-lien-dong](p06-khoa-lien-dong/) | 已在 WPLSoft 模擬器上執行 |
| EP07 | 計時器與計數器 Timers and counters | 即將上架 | [p07-timer-counter](p07-timer-counter/) | 已在 WPLSoft 模擬器上執行 |
| EP08 | 位元與資料 Bits, words and overflow | 即將上架 | [p08-bit-du-lieu](p08-bit-du-lieu/) | 已在 WPLSoft 模擬器上執行 |
| EP09 | 上升緣、SET／RST、雙線圈 Rising edge, SET/RST, double coil | 即將上架 | [p09-suon-len-set-rst](p09-suon-len-set-rst/) | 已在 WPLSoft 模擬器上執行 |
| EP10 | 順序控制 Sequence control | 即將上架 | [p10-dieu-khien-tuan-tu](p10-dieu-khien-tuan-tu/) | 已在 WPLSoft 模擬器上執行 |
| EP11 | 程式架構 Program structure | 即將上架 | [p11-cau-truc-chuong-trinh](p11-cau-truc-chuong-trinh/) | 已在 WPLSoft 模擬器上執行 |
| EP12 | 4–20 mA 換算 Scaling 4–20 mA | 即將上架 | [p12-4-20ma](p12-4-20ma/) | 已在 WPLSoft 模擬器上執行 |
| EP14 | PID 指令 PID instruction | 即將上架 | [p14-pid](p14-pid/) | 尚未執行（模擬器不支援 PID） |
| EP18 | ST 與功能塊 Structured Text, function blocks | 即將上架 | [p18-st-function-block](p18-st-function-block/) | 尚未執行（CODESYS） |
| EP24 | 實戰：一條分揀線 A sorting line | 即將上架 | [p24-day-chuyen-phan-loai](p24-day-chuyen-phan-loai/) | 只做過程式邏輯檢查，尚未在模擬器上執行 |

三種狀態 Three levels：

- **已在模擬器上執行** Run in the vendor's simulator：每一步的操作和結果都寫在該集的 `kiem_tra.md`。只能確認邏輯，不能確認接線、時間和實機行為。
- **只做過程式邏輯檢查** Logic check only：用自寫的 Python 工具逐步核對，不是廠商的模擬器。
- **尚未執行** Not verified：還沒有可以相信的結果。

目前沒有任何一集在實機上驗證過。Nothing here has been verified on a real PLC yet.

其他集數（接線、溫度、變頻器、人機介面、通訊、除錯等）目前沒有放程式。Other episodes have no program here for now.

## 📁 檔案種類 File types

| 檔案 | 說明 |
|---|---|
| `.il` | 指令表（IL），純文字，不用裝軟體就能看 |
| `.dvp` | 台達 WPLSoft 專案，機種 ES2 |
| `.st` | CODESYS 的 ST 程式 |
| `kiem_tra.md` | 檢查紀錄（越南文 kiểm tra ＝ 檢查） |

檔名裡的 `kiem_gia_lap` 是越南文「模擬器檢查」。名稱相同的 `.dvp` 和 `.il` 是同一份程式（EP24 的是 `p24_kiem_gia_lap.dvp` 和 `p24_sorter01.il`）。

## ▶️ 怎麼開啟和執行 How to open and run

**WPLSoft（EP05～EP14、EP24）**

1. 用 WPLSoft 打開 `.dvp`。或是開新檔案、機種選 ES2，在指令模式貼上 `.il` 的內容，再編譯。
2. 打開模擬器，把程式下載到模擬器（PC ⇒ PLC），切到 RUN，打開梯形圖監控。
3. 在接點上按右鍵，強制 ON／OFF 來代替按鈕。不能切換 X 的時候，先把 M1304 設成 ON。
4. STOP 再 RUN 之後，先確認強制過的 X 還是不是 ON：測 EP14 時它回到了 OFF，要重新設定。

**ISPSoft（EP01）**

1. 在 COMMGR 新增一個 Simulator 驅動（DVP，ES2），按 Start；ISPSoft 的「通訊設定」選這個驅動。
2. 建立 ES2 專案，照 `.il` 畫成階梯圖。我用的 ISPSoft 3.25 在 ES2 專案裡不能直接輸入指令表；`.dvp` 能不能直接匯入，我沒有試過。
3. 編譯、下載、RUN、開監控，把 M1304 設成 ON，才能從電腦切換 X。

**CODESYS（EP18）**：步驟寫在[該集的 README](p18-st-function-block/)。

EN: Open the `.dvp` files in Delta WPLSoft (model ES2), or paste the `.il` text in instruction mode and compile. Start the simulator, download, switch to RUN and force the X contacts on and off (set M1304 to ON if they cannot be changed). EP01 was drawn as ladder in ISPSoft; EP18 is for CODESYS V3.

## ⚠️ 安全 Safety

- 這些程式是教學示意，**不要直接下載到正在使用的機器**。
- 接線和安全設計要照廠商手冊與當地法規。實際接線前，一定要停電、上鎖掛牌、驗電，並由受過訓練的合格人員進行。
- 緊急停止和正反轉互鎖不能只靠 PLC 程式，要在外部另外做硬體電路。
- 有幾段是故意寫錯的對照（EP06 的 Y3／Y4、EP09 的 Y3、EP12 的 `p12_chia_truoc.il`），各集 README 有註明。

EN: Do not download these programs to a machine in use. Follow the manufacturer's manuals and local regulations for wiring and safety. Emergency stops and reversing interlocks need hard-wired circuits outside the PLC. A few rungs are wrong on purpose, for comparison; each README says which.

## 📚 參考 References

- 台達《DVP-ES2/EX2/SS2/SA2/SX2/SE&TP 操作手冊－程式篇》，2017/01/25。各集 README 列出頁碼；手冊內容不放在這裡。
- 三菱《MELSEC iQ-F FX5U User's Manual (Hardware)》，JY997D55301。

程式、檢查紀錄和說明都有 AI 協助整理。Programs, check logs and text were prepared with AI assistance.

WPLSoft、ISPSoft、CODESYS 等名稱屬於各自的公司，這個專案和它們沒有關係。Product names belong to their owners; this project is not affiliated with them.

## 授權 License

MIT © 2026 Tuan Anh Nguyen (阮俊英)

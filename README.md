# PLC 圖解 🐌 PLC programs, step by step

YouTube 頻道 **[ML 慢慢學](https://www.youtube.com/@ml-step-by-step)**「PLC 圖解」系列的程式：從自保持、互鎖、計時器，一路到把前面全部串起來的分揀線。每一集一個資料夾，裡面有程式、I/O 表和檢查紀錄。

Programs for the **PLC 圖解** series (Traditional Chinese) on the YouTube channel ML 慢慢學. One folder per episode, each with the program, an I/O table and a check log that says exactly what has and has not been tested.

![WPLSoft 模擬器畫面：EP05 的四種自保持寫法，X1 接通，Y1 也接通](p05-tu-giu/p05_wplsoft_Y1_ON.png)

EP05 在台達 WPLSoft 模擬器上執行的畫面：X1 接通，Y1 跟著接通；左邊並聯的 Y1 接點也已接通，放開 X1 之後就靠它保持。Screenshot from Delta's WPLSoft simulator (EP05): X1 is on and so is Y1; the parallel Y1 contact on the left is what holds it after X1 is released.

## 👉 先看這裡 Start here

12 集裡有 9 集已在台達模擬器上執行（EP01、EP05～EP12），都還沒有在實機上驗證。只有 5 分鐘的話，照這個順序看：

1. [EP05 自保持](p05-tu-giu/)：四種寫法放在一起比，加上停止按鈕斷線的測試。
2. [EP10 順序控制](p10-dieu-khien-tuan-tu/)：同一個流程用暫存器和步進指令各寫一次。
3. [EP24 分揀線](p24-day-chuyen-phan-loai/)：最完整的程式。目前只做過邏輯檢查（46 個步驟全部符合），還沒在模擬器上執行；後來補測找到的問題還沒修正，列在該集 README。

9 of the 12 episodes have been run in Delta's simulators (EP01, EP05–EP12); none has been verified on a real PLC. If you have five minutes: [EP05](p05-tu-giu/) compares four ways to latch an output and tests a broken stop-button wire; [EP10](p10-dieu-khien-tuan-tu/) writes one sequence twice, with a data register and with step instructions; [EP24](p24-day-chuyen-phan-loai/), a sorting line, is the most complete program, but so far it has passed a logic check only (46 of 46 steps), not a simulator run; problems found in later tests are listed in its README and not fixed yet.

**誰做了什麼**：EP01、EP05～EP12 的模擬器操作由作者本人完成。EP24 的程式輸入、編譯和邏輯檢查由 AI 助理操作。程式、檢查步驟和說明大部分由 AI 協助撰寫。

**Who did what:** the author operated the simulator for EP01 and EP05–EP12. For EP24, an AI assistant entered and compiled the program and ran the logic check. Most of the programs, check steps and text were written with AI assistance.

> **模擬／教學示意，非現場案例。** 程式是為教學另外寫的例子，沒有用到任何公司或客戶的程式。
> Written for teaching; not taken from any real site or customer.

資料夾和檔名用越南文（作者的母語），意思就是下表的主題，例如 `khoa-lien-dong` ＝ 互鎖；檔名裡的 `kiem_gia_lap` ＝ 模擬器檢查，`kiem_tra` ＝ 檢查。Folder and file names are in Vietnamese, the author's first language; each folder matches the topic in the table, for example `khoa-lien-dong` = interlock. `kiem_gia_lap` = simulator check, `kiem_tra` = check.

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
- **只做過程式邏輯檢查** Logic check only：用為這一集另外寫的 Python 小工具逐步核對，不是廠商的模擬器。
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

名稱相同的 `.dvp` 和 `.il` 是同一份程式（EP24 的是 `p24_kiem_gia_lap.dvp` 和 `p24_sorter01.il`）。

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

WPLSoft、ISPSoft、CODESYS 等名稱屬於各自的公司，這個專案和它們沒有關係。Product names belong to their owners; this project is not affiliated with them.

## 授權 License

MIT © 2026 Tuan Anh Nguyen (阮俊英)

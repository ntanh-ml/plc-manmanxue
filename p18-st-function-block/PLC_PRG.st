(* PLC 圖解 EP18：CODESYS V3 範例程式（ST）。
   貼到 Standard project 的 PLC_PRG（語言選 ST）；功能塊 FB_Motor 另外建立，內容在 FB_Motor.st。
   尚未在 CODESYS 裡執行過，檢查步驟見 kiem_tra.md。 *)
PROGRAM PLC_PRG
VAR
    (* 一行自保持 *)
    bStart : BOOL;
    bStop  : BOOL;
    bRun   : BOOL;
    (* 原始值換算成 °C（和 EP12 相同） *)
    iRaw   : INT := 1200;
    rTemp  : REAL;
    (* 計時器 TON *)
    tonDelay : TON;
    bTimerIn : BOOL;   (* TON 專用的輸入，要持續為 TRUE；和上面的 bStart 分開 *)
    bLamp  : BOOL;
    (* 同一個功能塊的三個實例 *)
    fbM1, fbM2, fbM3 : FB_Motor;
    bStart1, bStart2, bStart3 : BOOL;
    bStop1, bStop2, bStop3 : BOOL;
    bFault1, bFault2, bFault3 : BOOL;
    bRun1, bRun2, bRun3 : BOOL;
END_VAR

(* 自保持 *)
bRun := (bStart OR bRun) AND NOT bStop;

(* 換算溫度 *)
rTemp := INT_TO_REAL(iRaw - 400) * 1000.0 / 1600.0;

(* 延時點燈 *)
tonDelay(IN := bTimerIn, PT := T#5S);
bLamp := tonDelay.Q;

(* 三台馬達 *)
fbM1(xStart := bStart1, xStop := bStop1, xFault := bFault1, xRun => bRun1);
fbM2(xStart := bStart2, xStop := bStop2, xFault := bFault2, xRun => bRun2);
fbM3(xStart := bStart3, xStop := bStop3, xFault := bFault3, xRun => bRun3);

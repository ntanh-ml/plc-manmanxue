(* PLC 圖解 EP18：馬達功能塊（CODESYS V3，ST）。自保持；有故障就停。 *)
FUNCTION_BLOCK FB_Motor
VAR_INPUT
    xStart : BOOL;
    xStop  : BOOL;
    xFault : BOOL;
END_VAR
VAR_OUTPUT
    xRun   : BOOL;
END_VAR

xRun := (xStart OR xRun) AND NOT xStop AND NOT xFault;

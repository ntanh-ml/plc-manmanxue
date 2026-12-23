"""Kiểm logic p24_sorter01.il bằng trình thông dịch IL tự viết (KHÔNG phải 模擬器 台達).
Chạy: python kiem_logic_il.py <file.il>  -> in bảng kết quả từng bước so với mong đợi trong huong_dan_ISPSoft.md.
Ngữ nghĩa theo sổ tay DVP: LD/AND/OR xếp chồng như IL Delta, LDP cạnh lên, lệnh ...P chạy ở cạnh lên
của điều kiện, SFWR: con trỏ D tăng 1 rồi ghi vào D+con trỏ (đủ n-1 thì không ghi),
SFRD: đọc D+1, dịch các ô sau lên 1, con trỏ giảm 1 (con trỏ 0 thì không làm gì).
C243 được đặt thẳng giá trị (giống cách 'đặt C243 = ...' trong hướng dẫn), DCNT không tự đếm.
"""
import sys

def s16(v):
    v &= 0xFFFF
    return v - 0x10000 if v & 0x8000 else v

def s32(v):
    v &= 0xFFFFFFFF
    return v - 0x100000000 if v & 0x80000000 else v

class PLC:
    def __init__(self, prog):
        self.prog = prog
        self.bit = {}          # X/Y/M
        self.D = [0] * 1000
        self.C243 = 0
        self.edge = {}         # trạng thái trước của từng lệnh cạnh lên
        self.first = True
        self.clock_1s = False  # M1013 giữ cố định trong 1 lần quét kiểm

    def get(self, name):
        if name == 'M1000':
            return True
        if name == 'M1002':
            return self.first
        if name == 'M1013':
            return self.clock_1s
        return self.bit.get(name, False)

    def val(self, tok):
        t = tok.upper()
        if t[0] == 'K':
            return int(t[1:])
        if t[0] == 'H':
            return int(t[1:], 16)
        if t[0] == 'D':
            return s16(self.D[int(t[1:])])
        raise ValueError(tok)

    def dval(self, tok):
        t = tok.upper()
        if t == 'C243':
            return s32(self.C243)
        if t[0] == 'K':
            return int(t[1:])
        if t[0] == 'D':
            n = int(t[1:])
            return s32((self.D[n] & 0xFFFF) | ((self.D[n + 1] & 0xFFFF) << 16))
        raise ValueError(tok)

    def setd(self, tok, v):
        self.D[int(tok[1:])] = s16(v)

    def setdd(self, tok, v):
        n = int(tok[1:])
        v &= 0xFFFFFFFF
        self.D[n] = s16(v & 0xFFFF)
        self.D[n + 1] = s16(v >> 16)

    def scan(self):
        acc = False
        for i, (op, args) in enumerate(self.prog):
            cmpop = None
            for base in ('LD', 'AND', 'OR'):
                for c in ('>=', '<=', '<>', '>', '<', '='):
                    if op == base + c:
                        cmpop = (base, c)
                        break
                if cmpop:
                    break
            if cmpop:
                a, b = self.val(args[0]), self.val(args[1])
                r = {'>': a > b, '<': a < b, '=': a == b, '>=': a >= b,
                     '<=': a <= b, '<>': a != b}[cmpop[1]]
                acc = r if cmpop[0] == 'LD' else (acc and r if cmpop[0] == 'AND' else acc or r)
                continue
            if op == 'LD':
                acc = self.get(args[0])
            elif op == 'LDI':
                acc = not self.get(args[0])
            elif op == 'LDP':
                cur = self.get(args[0])
                acc = cur and not self.edge.get(i, False)
                self.edge[i] = cur
            elif op == 'AND':
                acc = acc and self.get(args[0])
            elif op == 'ANI':
                acc = acc and not self.get(args[0])
            elif op == 'OR':
                acc = acc or self.get(args[0])
            elif op == 'ORI':
                acc = acc or not self.get(args[0])
            elif op == 'OUT':
                self.bit[args[0]] = acc
            elif op == 'SET':
                if acc:
                    self.bit[args[0]] = True
            elif op == 'RST':
                if acc:
                    if args[0] == 'C243':
                        self.C243 = 0
                    else:
                        self.bit[args[0]] = False
            elif op == 'ZRST':
                if acc:
                    a, b = int(args[0][1:]), int(args[1][1:])
                    for n in range(a, b + 1):
                        self.D[n] = 0
            elif op == 'DCNT':
                pass  # C243 đặt từ ngoài
            elif op == 'DMOV':
                if acc:
                    self.setdd(args[1], self.dval(args[0]))
            elif op == 'WAND':
                if acc:
                    self.setd(args[2], self.val(args[0]) & self.val(args[1]))
            elif op == 'DADD':
                if acc:
                    self.setdd(args[2], self.dval(args[0]) + self.dval(args[1]))
            elif op == 'SUB':
                if acc:
                    self.setd(args[2], self.val(args[0]) - self.val(args[1]))
            elif op in ('SFWRP', 'SFRDP'):
                rise = acc and not self.edge.get(i, False)
                self.edge[i] = acc
                if not rise:
                    continue
                n = int(args[2][1:])
                if op == 'SFWRP':
                    p = int(args[1][1:])
                    if self.D[p] < n - 1:
                        self.D[p] += 1
                        self.D[p + self.D[p]] = self.val(args[0])
                else:
                    p = int(args[0][1:])
                    if self.D[p] > 0:
                        self.setd(args[1], self.D[p + 1])
                        for k in range(1, n - 1):
                            self.D[p + k] = self.D[p + k + 1]
                        self.D[p] -= 1
            elif op == 'END':
                break
            else:
                raise ValueError('Lệnh chưa hỗ trợ: ' + op)
        self.first = False

    def run(self, scans=3):
        for _ in range(scans):
            self.scan()

    def pulse(self, name):
        self.bit[name] = True
        self.run()
        self.bit[name] = False
        self.run()


def load(path):
    prog = []
    for line in open(path, encoding='utf-8'):
        line = line.split(';')[0].split('//')[0].strip()
        if not line:
            continue
        parts = line.split()
        prog.append((parts[0].upper(), parts[1:]))
    return prog


ROWS = []

def check(step, plc, expect):
    got = {}
    ok = True
    for k, v in expect.items():
        if k in ('C243',):
            g = s32(plc.C243)
        elif k[0] == 'D':
            g = s16(plc.D[int(k[1:])])
        else:
            g = plc.get(k)
        got[k] = g
        if g != v:
            ok = False
    txt = ', '.join(f"{k}={'ON' if g is True else 'OFF' if g is False else g}" for k, g in got.items())
    ROWS.append((step, 'ĐẠT' if ok else 'KHÁC', txt,
                 '' if ok else 'mong đợi: ' + ', '.join(f"{k}={'ON' if v is True else 'OFF' if v is False else v}" for k, v in expect.items())))


def new_case(plc):
    plc.pulse('M4')
    for x in ('X2', 'X3', 'X4', 'X5', 'X6', 'M1', 'M2', 'M3'):
        plc.bit[x] = False
    plc.pulse('M0')


def setc(plc, v):
    plc.C243 = v
    plc.run()


def main(path):
    plc = PLC(load(path))
    plc.run()
    check('0.1', plc, {'M1243': True, 'D100': 0, 'D110': 0, 'Y0': False, 'Y1': False, 'Y2': False,
                        'Y3': False, 'Y4': True, 'Y5': False})
    plc.pulse('M0')
    check('0.4', plc, {'M20': True, 'Y0': True, 'Y3': True, 'Y4': False, 'Y5': False})

    # Tình huống 1
    new_case(plc)
    setc(plc, 1000); check('1.1', plc, {'D0': 1000, 'D2': 1000, 'D100': 0, 'Y1': False})
    plc.pulse('X2'); check('1.2', plc, {'D22': 4183, 'D100': 1, 'D101': 4183, 'D110': 0, 'D40': -3183, 'Y1': False})
    setc(plc, 4182); check('1.3', plc, {'D2': 4182, 'D40': -1, 'Y1': False, 'D100': 1})
    setc(plc, 4183); check('1.4', plc, {'D40': 0, 'Y1': True, 'D120': 4183, 'D100': 0})
    plc.pulse('X5'); check('1.5', plc, {'Y1': False, 'D100': 0})

    # Tình huống 2
    new_case(plc)
    setc(plc, 1000); check('2.1', plc, {'D100': 0, 'D110': 0, 'Y1': False, 'Y2': False})
    plc.bit['X3'] = True; plc.pulse('X2'); plc.bit['X3'] = False; plc.run()
    check('2.2', plc, {'D26': 6730, 'D110': 1, 'D111': 6730, 'D100': 0, 'D41': -5730, 'Y2': False})
    setc(plc, 4183); check('2.3', plc, {'D100': 0, 'Y1': False, 'D41': -2547, 'Y2': False})
    setc(plc, 6730); check('2.4', plc, {'D41': 0, 'Y2': True, 'D121': 6730, 'D110': 0})
    plc.pulse('X6'); check('2.5', plc, {'Y2': False, 'D110': 0})

    # Tình huống 3a
    new_case(plc)
    setc(plc, 1000); check('3a.1', plc, {'D100': 0, 'D110': 0})
    plc.bit['X3'] = True; plc.pulse('X2'); plc.bit['X3'] = False; plc.run()
    check('3a.2', plc, {'D110': 1, 'D111': 6730, 'D100': 0})
    setc(plc, 2592); check('3a.3', plc, {'Y1': False, 'Y2': False, 'D41': -4138})
    plc.pulse('X2'); check('3a.4', plc, {'D100': 1, 'D101': 5775, 'D110': 1, 'D111': 6730})
    setc(plc, 5775); check('3a.5', plc, {'Y1': True, 'D120': 5775, 'D100': 0, 'Y2': False, 'D110': 1, 'D111': 6730, 'D41': -955})
    plc.pulse('X5'); check('3a.6', plc, {'Y1': False, 'D110': 1, 'D111': 6730})
    setc(plc, 6730); check('3a.7', plc, {'Y2': True, 'D121': 6730, 'D110': 0, 'Y1': False})
    plc.pulse('X6'); check('3a.8', plc, {'Y2': False, 'D100': 0, 'D110': 0})

    # Tình huống 3b
    new_case(plc)
    setc(plc, 10000); check('3b.1', plc, {'D100': 0})
    plc.pulse('X2'); check('3b.2', plc, {'D100': 1, 'D101': 13183})
    setc(plc, 11592); plc.pulse('X2'); check('3b.3', plc, {'D100': 2, 'D101': 13183, 'D102': 14775})
    setc(plc, 13183); check('3b.4', plc, {'Y1': True, 'D120': 13183, 'D100': 1, 'D101': 14775})
    plc.pulse('X5'); check('3b.5', plc, {'Y1': False, 'D100': 1, 'D101': 14775})
    setc(plc, 14775); check('3b.6', plc, {'Y1': True, 'D120': 14775, 'D100': 0})
    plc.pulse('X5'); check('3b.7', plc, {'Y1': False, 'D100': 0})

    # Tình huống 4a
    new_case(plc)
    setc(plc, 31000); check('4a.1', plc, {'D0': 31000, 'D1': 0, 'D2': 31000})
    plc.pulse('X2'); check('4a.2', plc, {'D20': -31353, 'D22': 1415, 'D100': 1, 'D101': 1415, 'D40': 29585, 'Y1': False})
    setc(plc, 32767); check('4a.3 (32767)', plc, {'D2': 32767, 'D40': 31352, 'Y1': False})
    setc(plc, 32768); check('4a.3 (32768)', plc, {'D0': -32768, 'D2': 0, 'D40': -1415, 'Y1': False})
    setc(plc, 34182); check('4a.4 (34182)', plc, {'D40': -1, 'Y1': False})
    setc(plc, 34183); check('4a.4 (34183)', plc, {'D2': 1415, 'D40': 0, 'Y1': True, 'D120': 1415, 'D100': 0})
    plc.pulse('X5')
    # 4b
    setc(plc, 29580); plc.pulse('X2'); check('4b.1', plc, {'D101': 32763, 'D100': 1, 'Y1': False})
    setc(plc, 32770); check('4b.2', plc, {'D2': 2, 'D40': -32761, 'Y1': True, 'D120': 32763, 'D100': 0})
    plc.pulse('X5')
    # 4c
    setc(plc, 65000); plc.pulse('X2')
    check('4c.1', plc, {'D0': -536, 'D1': 0, 'D2': 32232, 'D22': 2647, 'D101': 2647, 'D40': 29585, 'Y1': False})
    setc(plc, 65536); check('4c.2 (65536)', plc, {'D0': 0, 'D1': 1, 'D2': 0, 'D40': -2647, 'Y1': False})
    setc(plc, 68183); check('4c.2 (68183)', plc, {'D2': 2647, 'D40': 0, 'Y1': True, 'D120': 2647, 'D100': 0})
    plc.pulse('X5')

    # Tình huống 5a
    new_case(plc)
    setc(plc, 1000)
    plc.bit['X3'] = True; plc.bit['X4'] = True
    plc.bit['X2'] = True; plc.run(1)
    m11, m12 = plc.get('M11'), plc.get('M12')
    plc.run(); plc.bit['X2'] = False; plc.run()
    plc.bit['X3'] = False; plc.bit['X4'] = False; plc.run()
    ROWS.append(('5a (M11/M12 ở lần quét có cạnh X2)', 'ĐẠT' if not m11 and not m12 else 'KHÁC',
                 f"M11={'ON' if m11 else 'OFF'}, M12={'ON' if m12 else 'OFF'}", ''))
    check('5a', plc, {'D100': 0, 'D110': 0})

    # Tình huống 5b: đưa tay A ra như bước 1.4
    plc.pulse('X2'); setc(plc, 4183)
    check('5b.0 (tay A đang duỗi)', plc, {'Y0': True, 'Y1': True, 'Y3': True})
    plc.bit['M2'] = True
    plc.clock_1s = True; plc.run(); y5a = plc.get('Y5')
    plc.clock_1s = False; plc.run(); y5b = plc.get('Y5')
    check('5b.1', plc, {'M21': True, 'Y0': False, 'Y1': False, 'Y3': False, 'Y4': False})
    ROWS.append(('5b.1 (Y5 theo M1013)', 'ĐẠT' if (y5a and not y5b) else 'KHÁC',
                 f"M1013=ON → Y5={'ON' if y5a else 'OFF'}; M1013=OFF → Y5={'ON' if y5b else 'OFF'}", ''))
    plc.bit['M2'] = False; plc.run(); plc.pulse('M0')
    check('5b.2', plc, {'M21': True, 'Y0': False})
    plc.pulse('M3'); check('5b.3 (sau M3)', plc, {'M21': False, 'Y4': True, 'Y5': False})
    plc.pulse('M0'); check('5b.3 (sau M0)', plc, {'M20': True, 'Y0': True, 'Y3': True})

    n_ok = sum(1 for r in ROWS if r[1] == 'ĐẠT')
    print(f"| Bước | Kết quả | Giá trị đọc được | Ghi chú |\n|---|---|---|---|")
    for r in ROWS:
        print(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} |")
    print(f"\nTổng: {n_ok}/{len(ROWS)} bước đạt; {len(plc.prog)} dòng lệnh.")


if __name__ == '__main__':
    main(sys.argv[1])

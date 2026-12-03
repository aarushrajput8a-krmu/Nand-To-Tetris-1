import sys
import os

# predefined symbols
sym = {
    "R0": 0, "R1": 1, "R2": 2, "R3": 3, "R4": 4, "R5": 5, "R6": 6, "R7": 7,
    "R8": 8, "R9": 9, "R10": 10, "R11": 11, "R12": 12, "R13": 13, "R14": 14, "R15": 15,
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    "SCREEN": 16384, "KBD": 24576
}

comp_dict = {
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "M": "1110000",
    "!D": "0001101", "!A": "0110001", "!M": "1110001",
    "-D": "0001111", "-A": "0110011", "-M": "1110011",
    "D+1": "0011111", "A+1": "0110111", "M+1": "1110111",
    "D-1": "0001110", "A-1": "0110010", "M-1": "1110010",
    "D+A": "0000010", "D+M": "1000010",
    "D-A": "0010011", "D-M": "1010011",
    "A-D": "0000111", "M-D": "1000111",
    "D&A": "0000000", "D&M": "1000000",
    "D|A": "0010101", "D|M": "1010101"
}

dest_dict = {
    "": "000", "M": "001", "D": "010", "MD": "011", "DM": "011",
    "A": "100", "AM": "101", "MA": "101", "AD": "110", "DA": "110",
    "AMD": "111", "ADM": "111"
}

jump_dict = {
    "": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
    "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"
}

if len(sys.argv) < 2:
    print("Give asm file name")
    sys.exit()

fname = sys.argv[1]
f = open(fname, "r")
raw_lines = f.readlines()
f.close()

table = dict(sym)
saved_labels = {}
saved_vars = {}
clean = []
line_num = 0

# first reading: remove comments and spaces, find labels
for l in raw_lines:
    if "//" in l:
        l = l[:l.index("//")]
    l = l.strip()
    if l == "":
        continue
    if l[0] == "(" and l[-1] == ")":
        lbl_name = l[1:-1]
        table[lbl_name] = line_num
        saved_labels[lbl_name] = line_num
    else:
        clean.append(l)
        line_num += 1

# second reading: convert into 16-bit binary
var_ram = 16
ans = []

for line in clean:
    if line[0] == "@":
        x = line[1:]
        if x.isdigit():
            val = int(x)
        else:
            if x not in table:
                table[x] = var_ram
                saved_vars[x] = var_ram
                var_ram += 1
            val = table[x]
        b = bin(val)[2:].zfill(16)
        ans.append(b)
    else:
        dest = ""
        comp = line
        jump = ""
        if "=" in comp:
            parts = comp.split("=")
            dest = parts[0]
            comp = parts[1]
        if ";" in comp:
            parts = comp.split(";")
            comp = parts[0]
            jump = parts[1]
        b = "111" + comp_dict[comp] + dest_dict[dest] + jump_dict[jump]
        ans.append(b)

out_name = fname.replace(".asm", ".hack")
out_f = open(out_name, "w")
for item in ans:
    out_f.write(item + "\n")
out_f.close()

# K = 30 -> 30 % 3 = 0 -> save all labels and variables in symbols.txt
folder = os.path.dirname(os.path.abspath(fname))
sym_out = open(os.path.join(folder, "symbols.txt"), "w")
sym_out.write("Labels:\n")
for k in saved_labels:
    sym_out.write(k + " -> " + str(saved_labels[k]) + "\n")
sym_out.write("\nVariables:\n")
for k in saved_vars:
    sym_out.write(k + " -> " + str(saved_vars[k]) + "\n")
sym_out.close()

print("Done:", out_name)

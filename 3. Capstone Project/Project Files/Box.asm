// Roll No: 2501730330 (K = 30)
// Box starts at row 30 -> 16384 + 32*30 = 16384 + 960 = 17344
// Height = 20 rows, Width = 16 * ((30 % 4) + 1) = 48 pixels (3 words)

(START)
    @KBD
    D=M
    @KEY_DOWN
    D;JNE

(NO_KEY)
    @val
    M=0
    @DRAW
    0;JMP

(KEY_DOWN)
    @val
    M=-1

(DRAW)
    @SCREEN
    D=A
    @960
    D=D+A
    @pos
    M=D

    @20
    D=A
    @n
    M=D

(LOOP_ROW)
    @n
    D=M
    @START
    D;JEQ

    @val
    D=M
    @pos
    A=M
    M=D
    A=A+1
    M=D
    A=A+1
    M=D

    @32
    D=A
    @pos
    M=D+M

    @n
    M=M-1

    @LOOP_ROW
    0;JMP

from enum import IntEnum


class Opcode(IntEnum):
    pass


class BasicOpcode(Opcode):
    """
    Basic opcodes table
    """

    HALT = 0x00
    POP = 0x02
    DUP = 0x03
    ADD = 0x10
    SUB = 0x11
    MUL = 0x12
    DIV = 0x13
    INC = 0x14
    DEC = 0x15
    EQ = 0x20
    LT = 0x21
    SWAP = 0x22
    OVER = 0x23
    ROT = 0x24
    PRINT = 0x40
    GF2P8AFFINEINVQB = 0x51


class ArgOpcode(Opcode):
    """
    Opcodes needs arguments
    """

    PUSH = 0x01
    JMP = 0x30
    JZ = 0x31
    JNZ = 0x32

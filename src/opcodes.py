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
    MOD = 0x16
    NEG = 0x17
    EQ = 0x20
    LT = 0x21
    SWAP = 0x22
    OVER = 0x23
    ROT = 0x24
    GT = 0x25
    LE = 0x26
    GE = 0x27
    NEQ = 0x28
    BRAKEPOINT = 0x29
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

basic_opcodes = {mnemonic.value: mnemonic.name for mnemonic in BasicOpcode}
arg_opcodes = {mnemonic.value: mnemonic.name for mnemonic in ArgOpcode}

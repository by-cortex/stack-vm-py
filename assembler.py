import argparse
import struct
from enum import IntEnum


class BasicOpcode(IntEnum):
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
    EQ = 0x20
    # todo


class ArgOpcode(IntEnum):
    """
    Opcodes needs arguments
    """

    PUSH = 0x01
    # todo


def parse_asm_line_to_bin(raw_line: str) -> bytes | None:
    line = raw_line.split(";")[0].strip()

    if not line:
        return None

    tokens = line.split()
    mnemonic = tokens[0].upper()

    if mnemonic.endswith(":"):
        # label todo
        pass
    elif mnemonic in BasicOpcode.__members__:
        raw_bytes = struct.pack(">B", BasicOpcode[mnemonic])
        return raw_bytes
    elif mnemonic in ArgOpcode.__members__:
        raw_bytes = struct.pack(">Bi", ArgOpcode[mnemonic], int(tokens[1]))
        return raw_bytes
    else:
        raise KeyError  # todo too


def main(args) -> None:
    raw_bytes = []
    with open(args.filename, "r") as f:
        for line in f:
            line_bytes = parse_asm_line_to_bin(line)
            if line_bytes:
                raw_bytes.append(line_bytes)

    print(raw_bytes)
    with open(args.output, "wb") as f:
        for line in raw_bytes:
            f.write(line)

    print("Success compiled!")


parser = argparse.ArgumentParser(description="Compile .asm file to .bin format")
parser.add_argument(dest="filename")
parser.add_argument("-o", dest="output", type=str)
args = parser.parse_args()

if __name__ == "__main__":
    main(args)

import argparse
import struct
from io import TextIOWrapper

from src.opcodes import ArgOpcode, BasicOpcode


def parse_bin_to_bytecode(data: bytes):
    i = 0
    while i < len(data):
        if data[i] in BasicOpcode:
            op = struct.unpack(">B", bytes(data[i:i+1]))[0]
            i += 1
            yield (BasicOpcode(op).name,)
        elif data[i] in ArgOpcode:
            op, arg = struct.unpack(">Bi", bytes(data[i:i+5]))
            i += 5
            yield (ArgOpcode(op).name, arg)


def main(args):
    with open(args.filename, "rb") as f:
        data = f.read()
    for b in parse_bin_to_bytecode(data):
        print(b)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run .bin file with virtual machine")
    parser.add_argument(dest="filename")
    args = parser.parse_args()

    main(args)

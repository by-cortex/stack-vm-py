import argparse
import struct
from io import TextIOWrapper

from src.exception import UnknownInstructionError
from src.opcodes import ArgOpcode, BasicOpcode


def parse_asm_file(f: TextIOWrapper):
    for raw_line in f:
        line = raw_line.split(";")[0].strip()

        if not line:
            continue

        tokens = line.split()
        mnemonic = tokens[0].upper()

        if mnemonic.endswith(":"):
            # label todo
            continue
        elif mnemonic in BasicOpcode.__members__:
            raw_bytes = struct.pack(">B", BasicOpcode[mnemonic])
            yield raw_bytes
        elif mnemonic in ArgOpcode.__members__:
            raw_bytes = struct.pack(">Bi", ArgOpcode[mnemonic], int(tokens[1]))
            yield raw_bytes
        else:
            raise UnknownInstructionError("Unknown instruction in ASM file")


def main(args) -> None:
    raw_bytes = []
    with open(args.filename, "r") as f:
        for line_bytes in parse_asm_file(f):
            raw_bytes.append(line_bytes)

    with open(args.output, "wb") as f:
        for line in raw_bytes:
            f.write(line)

    print(f"Success compiled! Binary file path: {args.output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compile .asm file to .bin format")
    parser.add_argument(dest="filename")
    parser.add_argument("-o", dest="output", type=str)
    args = parser.parse_args()

    main(args)

import argparse
import struct
from io import TextIOWrapper
from typing import Generator, Iterator, Optional

from src.exception import UnknownInstructionError
from src.opcodes import ArgOpcode, BasicOpcode


class Assembler:
    def __init__(self) -> None:
        self._output_bytes: bytearray = bytearray([])

    def assemble(self, filename: str) -> bytearray:
        with open(filename, "r") as f:
            for line_bytes in self._parse_asm_file(f):
                self._output_bytes.extend(line_bytes)
        return self._output_bytes

    def write(self, output_path: str) -> None:
        with open(output_path, "wb") as f:
            f.write(self._output_bytes)
        self._output_bytes = bytearray([])

    def _parse_asm_file(self, file: TextIOWrapper) -> Generator[bytes, None, None]:
        for raw_line in file:
            line = raw_line.split(";")[0].strip()

            if not line:
                continue

            tokens = line.split()
            mnemonic = tokens[0].upper()

            if mnemonic.endswith(":"):
                # label todo
                continue
            elif mnemonic in BasicOpcode.__members__:
                raw_byte = struct.pack(">B", BasicOpcode[mnemonic])
                yield raw_byte
            elif mnemonic in ArgOpcode.__members__:
                raw_bytes = struct.pack(">Bi", ArgOpcode[mnemonic], int(tokens[1]))
                yield raw_bytes
            else:
                raise UnknownInstructionError("Unknown instruction in ASM file")


def main(args) -> None:
    a = Assembler()
    a.assemble(args.filename)
    a.write(args.output)
    print(f"Success compiled! Binary file path: {args.output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compile .asm file to .bin format")
    parser.add_argument(dest="filename")
    parser.add_argument("-o", dest="output", type=str)
    args = parser.parse_args()

    main(args)

import argparse
import struct
from io import TextIOWrapper
from typing import Generator

from src.exception import (DuplicateLabelError, InvalidArgumentError,
                           MissingArgumentError, UnexpectedArgumentError,
                           UnknownInstructionError)
from src.opcodes import ArgOpcode, BasicOpcode


class Assembler:
    def __init__(self) -> None:
        self._label_table: dict = {}

    def assemble(self, filename: str) -> bytes:
        with open(filename, "r", encoding="utf-8") as f:
            tokens = list(self._parse_asm_file(f))

        self._parse_labels(tokens)
        res = list(self._translate_file(tokens))
        return b"".join(res)

    def _parse_asm_file(self, file: TextIOWrapper) -> Generator[list, None, None]:
        line_num = 0
        raw_line_num = 0
        for raw_line in file:
            raw_line_num += 1
            line = raw_line.split(";")[0].strip()

            if not line:
                continue

            tokens = line.split()
            mnemonic = tokens[0].upper()
            argument = tokens[1] if len(tokens) >= 2 else None
            if mnemonic == "PUSH":
                if len(tokens) < 2:
                    raise MissingArgumentError(mnemonic, raw_line_num)
                if len(tokens) > 2:
                    raise UnexpectedArgumentError(mnemonic, raw_line_num)
            yield [raw_line_num, line_num, mnemonic, argument]

            if not mnemonic.endswith(":"):
                line_num += 1

    def _parse_labels(self, data: list[list]) -> None:
        self._label_table = {}
        for raw_line_num, line_num, mnemonic, _ in data:
            if mnemonic.endswith(":"):
                label_name = mnemonic[:-1]
                if label_name not in self._label_table:
                    self._label_table[label_name] = line_num
                else:
                    raise DuplicateLabelError(label_name, raw_line_num)

    def _translate_file(self, data: list[list]) -> Generator[bytes, None, None]:
        for raw_line_num, _, mnemonic, argument in data:
            if mnemonic.endswith(":"):
                continue

            if mnemonic in BasicOpcode.__members__:
                if argument:
                    raise UnexpectedArgumentError(mnemonic, raw_line_num)

                raw_byte = struct.pack(">B", BasicOpcode[mnemonic])
                yield raw_byte
            elif mnemonic in ArgOpcode.__members__:
                if not argument:
                    raise MissingArgumentError(mnemonic, raw_line_num)

                if argument.upper() in self._label_table:
                    argument = self._label_table[argument.upper()]
                try:
                    int(argument)
                except ValueError:
                    raise InvalidArgumentError(argument, raw_line_num) from None

                raw_bytes = struct.pack(">Bi", ArgOpcode[mnemonic], int(argument))
                yield raw_bytes
            else:
                raise UnknownInstructionError(mnemonic, raw_line_num)


def main(args) -> None:
    a = Assembler()
    with open(args.output, "wb") as f:
        f.write(a.assemble(args.filename))
    print(f"Success compiled! Binary file path: {args.output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compile .asm file to .bin format")
    parser.add_argument(dest="filename")
    parser.add_argument("-o", dest="output", type=str)
    args = parser.parse_args()

    main(args)

import argparse
import struct
import sys
from io import TextIOWrapper
from typing import Iterator

from src.exception import DivisionByZeroError
from src.opcodes import ArgOpcode, BasicOpcode


def parse_bin_to_bytecode(data: bytes) -> Iterator:
    i = 0
    while i < len(data):
        if data[i] in BasicOpcode:
            op = struct.unpack(">B", bytes(data[i : i + 1]))[0]
            i += 1
            yield (BasicOpcode(op),)
        elif data[i] in ArgOpcode:
            op, arg = struct.unpack(">Bi", bytes(data[i : i + 5]))
            i += 5
            yield (ArgOpcode(op), arg)


def run_bytecode(bytecode: list[tuple]) -> None:
    stack = []
    cp = 0

    while cp < len(bytecode):
        match bytecode[cp]:
            case (BasicOpcode.HALT,):
                sys.exit(0)
            case (ArgOpcode.PUSH, a):
                stack.append(a)
            case (BasicOpcode.POP,):
                stack.pop()
            case (BasicOpcode.DUP,):
                stack.append(stack[-1])
            case (BasicOpcode.ADD,):
                a = stack.pop()
                b = stack.pop()
                stack.append(a + b)
            case (BasicOpcode.SUB,):
                a = stack.pop()
                b = stack.pop()
                stack.append(b - a)
            case (BasicOpcode.MUL,):
                a = stack.pop()
                b = stack.pop()
                stack.append(a * b)
            case (BasicOpcode.DIV,):
                a = stack.pop()
                b = stack.pop()
                if a == 0:
                    raise DivisionByZeroError("Division by Zero")
                stack.append(b // a)
            case (BasicOpcode.INC,):
                a = stack.pop()
                stack.append(a + 1)
            case (BasicOpcode.DEC,):
                a = stack.pop()
                stack.append(a - 1)
            case (BasicOpcode.EQ,):
                a = stack.pop()
                b = stack.pop()
                if a == b:
                    stack.append(1)
                else:
                    stack.append(0)
            case (BasicOpcode.LT,):
                a = stack.pop()
                b = stack.pop()
                if b < a:
                    stack.append(1)
                else:
                    stack.append(0)
            case (ArgOpcode.JMP, a):
                cp = a - 1
            case (ArgOpcode.JZ, a):
                cond = stack.pop()
                if cond == 0:
                    cp = a - 1
            case (ArgOpcode.JNZ, a):
                cond = stack.pop()
                if cond != 0:
                    cp = a - 1
            case (BasicOpcode.PRINT,):
                a = stack.pop()
                print(a)
        cp += 1


def main(args):
    with open(args.filename, "rb") as f:
        data = f.read()

    bytecode = [b for b in parse_bin_to_bytecode(data)]
    run_bytecode(bytecode)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run .bin file with virtual machine")
    parser.add_argument(dest="filename")
    args = parser.parse_args()

    main(args)

import argparse
import struct
from typing import Optional

from src.exception import (DivisionByZeroError, InvalidOpcodeError,
                           SegmentationFaultError, StackUnderflowError, VMExit)
from src.opcodes import ArgOpcode, BasicOpcode


class Stack:
    def __init__(self) -> None:
        self._data = []

    def __getitem__(self, idx: int) -> int | None:
        return self._data[idx]

    def __len__(self) -> int:
        return len(self._data)

    def push(self, val: int) -> None:
        self._data.append(val)

    def pop(self) -> int:
        try:
            return self._data.pop()
        except IndexError:
            raise StackUnderflowError("Stack underflow") from None

    def pop_two(self) -> tuple:
        if len(self._data) < 2:
            raise StackUnderflowError("Not enough operands for binary operation")
        b = self._data.pop()
        a = self._data.pop()
        return a, b


class VM:
    def __init__(self) -> None:
        self.stack: Stack = Stack()
        self._pc: int = 0
        self._bytecode: list[tuple] = []

    def _set_pc(self, addr: int) -> None:
        if addr >= 0 and addr <= len(self._bytecode):
            self._pc = addr - 1
        else:
            raise SegmentationFaultError("Invalid PC address")

    def parse_to_bytecode(self, data: bytes) -> list[tuple]:
        i = 0
        while i < len(data):
            if data[i] in BasicOpcode:
                op = struct.unpack(">B", bytes(data[i : i + 1]))[0]
                i += 1
                self._bytecode.append((BasicOpcode(op),))
            elif data[i] in ArgOpcode:
                op, arg = struct.unpack(">Bi", bytes(data[i : i + 5]))
                i += 5
                self._bytecode.append((ArgOpcode(op), arg))
        return self._bytecode


    def run_bytecode(self, bytecode: Optional[list[tuple]] = None) -> None:
        if not bytecode:
            bytecode = self._bytecode

        while self._pc < len(bytecode):
            match bytecode[self._pc]:
                case (BasicOpcode.HALT,):
                    raise VMExit(0)
                case (ArgOpcode.PUSH, a):
                    self.stack.push(a)
                case (BasicOpcode.POP,):
                    self.stack.pop()
                case (BasicOpcode.DUP,):
                    a = self.stack.pop()
                    self.stack.push(a)
                    self.stack.push(a)
                case (BasicOpcode.ADD,):
                    a, b = self.stack.pop_two()
                    self.stack.push(a + b)
                case (BasicOpcode.SUB,):
                    a, b = self.stack.pop_two()
                    self.stack.push(a - b)
                case (BasicOpcode.MUL,):
                    a, b = self.stack.pop_two()
                    self.stack.push(a * b)
                case (BasicOpcode.DIV,):
                    a, b = self.stack.pop_two()
                    if b == 0:
                        raise DivisionByZeroError("Division by Zero")
                    self.stack.push(a // b)
                case (BasicOpcode.INC,):
                    a = self.stack.pop()
                    self.stack.push(a + 1)
                case (BasicOpcode.DEC,):
                    a = self.stack.pop()
                    self.stack.push(a - 1)
                case (BasicOpcode.MOD,):
                    a, b = self.stack.pop_two()
                    if b == 0:
                        raise DivisionByZeroError("Division by Zero")
                    self.stack.push(a % b)
                case (BasicOpcode.NEG,):
                    a = self.stack.pop()
                    self.stack.push(-a)
                case (BasicOpcode.EQ,):
                    a, b = self.stack.pop_two()
                    if a == b:
                        self.stack.push(1)
                    else:
                        self.stack.push(0)
                case (BasicOpcode.LT,):
                    a, b = self.stack.pop_two()
                    if a < b:
                        self.stack.push(1)
                    else:
                        self.stack.push(0)
                case (ArgOpcode.JMP, a):
                    self._set_pc(a)
                case (ArgOpcode.JZ, a):
                    cond = self.stack.pop()
                    if cond == 0:
                        self._set_pc(a)
                case (ArgOpcode.JNZ, a):
                    cond = self.stack.pop()
                    if cond != 0:
                        self._set_pc(a)
                case (BasicOpcode.SWAP,):
                    a, b = self.stack.pop_two()
                    self.stack.push(b)
                    self.stack.push(a)
                case (BasicOpcode.OVER,):
                    a, b = self.stack.pop_two()
                    self.stack.push(a)
                    self.stack.push(b)
                    self.stack.push(a)
                case (BasicOpcode.ROT,):
                    a, b = self.stack.pop_two()
                    c = self.stack.pop()
                    self.stack.push(b)
                    self.stack.push(c)
                    self.stack.push(a)
                case (BasicOpcode.GT,):
                    a, b = self.stack.pop_two()
                    self.stack.push(int(a > b))
                case (BasicOpcode.LE,):
                    a, b = self.stack.pop_two()
                    self.stack.push(int(a <= b))
                case (BasicOpcode.GE,):
                    a, b = self.stack.pop_two()
                    self.stack.push(int(a >= b))
                case (BasicOpcode.NEQ,):
                    a, b = self.stack.pop_two()
                    self.stack.push(int(a != b))
                case (BasicOpcode.PRINT,):
                    a = self.stack.pop()
                    print(a)
                case (BasicOpcode.GF2P8AFFINEINVQB,):
                    print(
                        "I hope AVX-512 dies a painful death,",
                        "and that Intel starts fixing real problems."
                    )
                case _ as code:
                    raise InvalidOpcodeError(f"Invalid {code} opcode in bytecode")
            self._pc += 1


def main(args) -> int:
    with open(args.filename, "rb") as f:
        data = f.read()

    vm = VM()
    try:
        vm.parse_to_bytecode(data)
        vm.run_bytecode()
        return 0
    except VMExit as exc:
        return exc.code


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run .bin file with virtual machine")
    parser.add_argument(dest="filename")
    args = parser.parse_args()

    main(args)

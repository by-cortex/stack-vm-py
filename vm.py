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

    def _print_debug(self, bytecode: list[tuple], stack_limit: int) -> None:
        print(f"Line {self._pc}")

        if len(bytecode[self._pc]) == 1:
            print(f"Now opcode {bytecode[self._pc][0].name}")

        elif len(bytecode[self._pc]) == 2:
            print(f"Now opcode {bytecode[self._pc][0].name} and argument {bytecode[self._pc][1]}")

        if self.stack:
            max_len_value = max(len(str(i)) for i in self.stack)

            for i in range(len(self.stack) - 1, len(self.stack) - stack_limit - 1, -1):
                print(f"| {" "*(max_len_value-len(str(self.stack[i])))}{self.stack[i]} |")
            if stack_limit != 0:
                print(" "+"_"+("_"*max_len_value)+"_", end="\n\n\n")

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
            else:
                raise InvalidOpcodeError(f"Invalid opcode 0x{data[i]:02x} at byte offset {i}")
        return self._bytecode


    def run_bytecode(self,
                     bytecode: Optional[list[tuple]] = None,
                     debug: bool = False,
                     stack_limit: Optional[int] = None) -> None:
        if not bytecode:
            bytecode = self._bytecode
        print_debug = False

        while self._pc < len(bytecode):
            if print_debug == True:
                if stack_limit is None or stack_limit > len(self.stack):
                    self._print_debug(bytecode, len(self.stack))
                else:
                    self._print_debug(bytecode, stack_limit)
                print_debug = False
                print('write "next" or "n" to continue')
                next_step = input()
                while next_step != "next" and next_step != "n":
                    print('write "next" or "n" to continue')
                    next_step = input()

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
                case (BasicOpcode.BREAKPOINT,):
                    print_debug = debug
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

def non_negative_int(value: str) -> int:
    number = int(value)
    if number < 0:
        raise argparse.ArgumentTypeError("must be non-negative")
    return number


def main(args) -> int:
    with open(args.filename, "rb") as f:
        data = f.read()

    vm = VM()
    try:
        vm.parse_to_bytecode(data)
        vm.run_bytecode(debug=args.debug, stack_limit=args.stack_limit)
        return 0
    except VMExit as exc:
        return exc.code


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run .bin file with virtual machine")
    parser.add_argument(dest="filename")
    parser.add_argument("--debug", action="store_true")
    parser.add_argument("--stack_limit", type=non_negative_int, default=None)
    args = parser.parse_args()

    main(args)

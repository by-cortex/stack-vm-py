import struct
from inspect import stack

import pytest

from src.exception import (DivisionByZeroError, InvalidOpcodeError,
                           SegmentationFaultError, StackUnderflowError, VMExit)
from src.opcodes import ArgOpcode, BasicOpcode
from vm import VM


@pytest.mark.parametrize(
    "a, b, op, expected",
    [
        (10, 5, BasicOpcode.ADD, 15),
        (-10, 5, BasicOpcode.ADD, -5),
        (10, 5, BasicOpcode.SUB, 5),
        (-10, 5, BasicOpcode.SUB, -15),
        (10, 5, BasicOpcode.MUL, 50),
        (10, -5, BasicOpcode.MUL, -50),
        (10, 5, BasicOpcode.DIV, 2),
        (10, -5, BasicOpcode.DIV, -2),
        (5, 5, BasicOpcode.EQ, 1),
        (5, 1, BasicOpcode.EQ, 0),
        (5, 10, BasicOpcode.EQ, 0),
        (3, 5, BasicOpcode.LT, 1),
        (3, 1, BasicOpcode.LT, 0),
        (3, 3, BasicOpcode.LT, 0),
    ],
)
def test_vm_arithmetic(a: int, b: int, op: BasicOpcode, expected: int):
    """
    Test all arithmetic operation
    """

    code = [
        (ArgOpcode.PUSH, a),
        (ArgOpcode.PUSH, b),
        (op,),
        (BasicOpcode.HALT,),
    ]

    vm = VM()
    vm._bytecode = code
    with pytest.raises(VMExit) as exc:
        vm.run_bytecode()

    assert exc.value.code == 0
    assert len(vm.stack) == 1
    assert vm.stack[-1] == expected


def test_vm_zero_division():
    """
    Test zero division operation
    """

    code = [
        (ArgOpcode.PUSH, 10),
        (ArgOpcode.PUSH, 0),
        (BasicOpcode.DIV,),
        (BasicOpcode.HALT,),
    ]

    vm = VM()
    vm._bytecode = code
    with pytest.raises(DivisionByZeroError) as exc:
        vm.run_bytecode()


def test_pop_empty_stack():
    """
    Test pop empty stack
    """

    code = [(BasicOpcode.POP,)]

    vm = VM()
    vm._bytecode = code
    with pytest.raises(StackUnderflowError):
        vm.run_bytecode()


@pytest.mark.parametrize(
    "a",
    [(-1), (999), (-10)],
)
def test_invalid_pc(a: int):
    """
    Test invalid pc addr
    """

    code = [(ArgOpcode.JMP, a)]

    vm = VM()
    vm._bytecode = code
    with pytest.raises(SegmentationFaultError):
        vm.run_bytecode()


@pytest.mark.parametrize(
    "a, op, expected",
    [
        (10, BasicOpcode.INC, 11),
        (10, BasicOpcode.DEC, 9),
    ],
)
def test_vm_crement(a: int, op: BasicOpcode, expected: int):
    """
    Test INC/DEC operation
    """

    code = [
        (ArgOpcode.PUSH, a),
        (op,),
        (BasicOpcode.HALT,),
    ]

    vm = VM()
    vm._bytecode = code
    with pytest.raises(VMExit) as exc:
        vm.run_bytecode()

    assert exc.value.code == 0
    assert len(vm.stack) == 1
    assert vm.stack[-1] == expected

def test_vm_swap():
    """
    Test swap stack operation
    """

    code = [
        (ArgOpcode.PUSH, 10),
        (ArgOpcode.PUSH, 5),
        (BasicOpcode.SWAP,),
        (BasicOpcode.HALT,),
    ]

    vm = VM()
    vm._bytecode = code
    with pytest.raises(VMExit) as exc:
        vm.run_bytecode()

    assert exc.value.code == 0
    assert len(vm.stack) == 2
    assert vm.stack[-1] == 10
    assert vm.stack[-2] == 5

def test_vm_over():
    """
    Test over operation
    """

    code = [
        (ArgOpcode.PUSH, 10),
        (ArgOpcode.PUSH, 5),
        (BasicOpcode.OVER,),
        (BasicOpcode.HALT,),
    ]

    vm = VM()
    vm._bytecode = code
    with pytest.raises(VMExit) as exc:
        vm.run_bytecode()

    assert exc.value.code == 0
    assert len(vm.stack) == 3
    assert vm.stack[-1] == 10
    assert vm.stack[-2] == 5
    assert vm.stack[-3] == 10

def test_vm_rot():
    """
    Test rot operation
    """

    code = [
        (ArgOpcode.PUSH, 10),
        (ArgOpcode.PUSH, 5),
        (ArgOpcode.PUSH, 3),
        (BasicOpcode.ROT,),
        (BasicOpcode.HALT,),
    ]

    vm = VM()
    vm._bytecode = code
    with pytest.raises(VMExit) as exc:
        vm.run_bytecode()

    assert exc.value.code == 0
    assert len(vm.stack) == 3
    assert vm.stack[-1] == 5
    assert vm.stack[-2] == 10
    assert vm.stack[-3] == 3

def test_vm_invalid_opcode():
    """
    Test invalid opcode
    """

    code = [
        (99999, 10),
        (BasicOpcode.HALT,),
    ]

    vm = VM()
    vm._bytecode = code
    with pytest.raises(InvalidOpcodeError) as exc:
        vm.run_bytecode()

def test_vm_jump():
    """
    Test JMP operation
    """

    code = [
        (ArgOpcode.PUSH, 10),
        (ArgOpcode.JMP, 3),
        (ArgOpcode.PUSH, 67),
        (BasicOpcode.HALT,),
    ]

    vm = VM()
    vm._bytecode = code
    with pytest.raises(VMExit) as exc:
        vm.run_bytecode()

    assert exc.value.code == 0
    assert len(vm.stack) == 1
    assert vm.stack[-1] == 10

@pytest.mark.parametrize("a, expected", [(10, 10), (0, 67), (-5, -5)])
def test_vm_not_zero_jump(a: int, expected: int):
    """
    Test JNZ operation
    """

    code = [
        (ArgOpcode.PUSH, a),
        (BasicOpcode.DUP,),
        (ArgOpcode.JNZ, 5),
        (BasicOpcode.POP,),
        (ArgOpcode.PUSH, 67),
        (BasicOpcode.HALT,),
    ]

    vm = VM()
    vm._bytecode = code
    with pytest.raises(VMExit) as exc:
        vm.run_bytecode()

    assert exc.value.code == 0
    assert len(vm.stack) == 1
    assert vm.stack[-1] == expected

def test_vm_linus_avx512_easter_egg(capsys):
    """
    Test Linux Torvalds reacts to AVX-512
    """

    code = [
        (BasicOpcode.GF2P8AFFINEINVQB,),
        (BasicOpcode.HALT,),
    ]

    vm = VM()
    vm._bytecode = code
    with pytest.raises(VMExit) as exc:
        vm.run_bytecode()

    assert exc.value.code == 0
    assert len(vm.stack) == 0
    captured = capsys.readouterr()
    assert "I hope AVX-512 dies a painful death" in captured.out

import struct

import pytest

from src.exception import VMExit
from src.opcodes import ArgOpcode, BasicOpcode
from vm import VM


@pytest.mark.parametrize(
    "a, b, op, expected",
    [
        (10, 5, BasicOpcode.ADD, 15),
        (10, 5, BasicOpcode.SUB, 5),
        (10, 5, BasicOpcode.MUL, 50),
        (10, 5, BasicOpcode.DIV, 2),
        (5, 5, BasicOpcode.EQ, 1),
        (3, 5, BasicOpcode.LT, 1),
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
    assert len(vm.stack._data) == 1
    assert vm.stack._data[-1] == expected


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
    assert len(vm.stack._data) == 1
    assert vm.stack._data[-1] == expected


def test_vm_jump():
    """
    Test JMP operation
    """

    code = [
        (ArgOpcode.PUSH, 10),
        (ArgOpcode.JMP, 4),
        (ArgOpcode.PUSH, 67),
        (BasicOpcode.HALT,),
    ]

    vm = VM()
    vm._bytecode = code
    with pytest.raises(VMExit) as exc:
        vm.run_bytecode()

    assert exc.value.code == 0
    assert len(vm.stack._data) == 1
    assert vm.stack._data[-1] == 10


@pytest.mark.parametrize("a, expected", [(10, 10), (0, 67), (-5, -5)])
def test_vm_not_zero_jump(a: int, expected: int):
    """
    Test JNZ operation
    """

    code = [
        (ArgOpcode.PUSH, a),
        (BasicOpcode.DUP,),
        (ArgOpcode.JNZ, 6),
        (BasicOpcode.POP,),
        (ArgOpcode.PUSH, 67),
        (BasicOpcode.HALT,),
    ]

    vm = VM()
    vm._bytecode = code
    with pytest.raises(VMExit) as exc:
        vm.run_bytecode()

    assert exc.value.code == 0
    assert len(vm.stack._data) == 1
    assert vm.stack._data[-1] == expected

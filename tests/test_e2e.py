import io
from pathlib import Path

import pytest

from assembler import Assembler
from src.exception import VMExit
from vm import VM


def test_factorial_program():
    """
    Testing fill cicle with factorial asm prog
    """

    raw = """
        PUSH 5
        PUSH 4
        MUL
        PUSH 3
        MUL
        PUSH 2
        MUL
        PUSH 1
        MUL
        HALT
    """

    temp_path = Path("TMP_sample_code.asm")
    with temp_path.open("w", encoding="utf-8") as f:
        f.write(raw)

    asm = Assembler()
    vm = VM()
    byte_code = asm.assemble(str(temp_path))
    vm.parse_to_bytecode(byte_code)
    with pytest.raises(VMExit) as exc:
        vm.run_bytecode()
    temp_path.unlink(missing_ok=True)

    assert exc.value.code == 0
    assert vm.stack._data[-1] == 120

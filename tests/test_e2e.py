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
        push 1      
        push 5     

    loop:
        dup       
        jz done  

        swap    
        over   
        mul   

        swap 
        dec 
        jmp loop

    done:
        pop
        halt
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
    assert vm.stack[-1] == 120

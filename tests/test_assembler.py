import pytest

from assembler import Assembler


def test_assemble_translate_file():
    """
    Test basic assemble translate code
    """

    code = [
        [1, 1, "PUSH", "10"],
        [2, 2, "PUSH", "5"],
        [3, 3, "ADD", None],
        [4, 4, "JMP", "7"],
        [5, 5, "PUSH", "67"],
        [6, 6, "ADD", None],
        [7, 7, "PRINT", None],
        [8, 8, "HALT", None],
    ]
    code_iter = (x for x in code)

    asm = Assembler()
    res = list(asm._translate_file(code_iter))
    assert (
        b"".join(res)
        == b"\x01\x00\x00\x00\n\x01\x00\x00\x00\x05\x100\x00\x00\x00\x07\x01\x00\x00\x00C\x10@\x00"
    )


def test_assemble_labels():
    """
    Test basic assemble code with labels
    """

    code = [
        [1, 1, "PUSH", "10"],
        [2, 2, "PUSH", "5"],
        [3, 3, "ADD", None],
        [4, 4, "JMP", "exit"],
        [5, 5, "PUSH", "67"],
        [6, 6, "ADD", None],
        [7, 7, "exit:", None],
        [8, 8, "PRINT", None],
        [9, 9, "HALT", None],
    ]
    code_iter = (x for x in code)

    asm = Assembler()
    res = asm._parse_labels(code_iter)
    assert asm._label_table == {"exit": 7}

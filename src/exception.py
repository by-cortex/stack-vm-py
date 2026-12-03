from typing import Optional


class VMError(Exception):
    """
    Basic exception for all VM errors
    """

    pass


class VMExit(VMError):
    """
    VM exit with code exception
    """

    def __init__(self, code: int = 0, *args: object) -> None:
        self.code = code
        super().__init__(f"VM exited with code {self.code}", *args)


class StackUnderflowError(VMError):
    """
    An attempt to retrieve a value from an empty stack
    """

    pass


class DivisionByZeroError(VMError):
    """
    Division by zero
    """

    pass


class InvalidOpcodeError(VMError):
    """
    Unknown opcode
    """

    pass


class SegmentationFaultError(VMError):
    """
    PC going beyond the bounds of the bytecode
    """

    pass


# ---


class AssemblerError(Exception):
    """
    Basic exception for all assebler errors
    """

    def __init__(
        self,
        text: Optional[str] = "",
        mnemonic: Optional[str] = "",
        line: Optional[int] = None,
        *args: object,
    ) -> None:
        l = f"Line {line}: " if line else ""
        msg = f"{l}{mnemonic}, {text}"
        super().__init__(msg, *args)


class UnknownInstructionError(AssemblerError):
    """
    Unknown mnemonic in code
    """

    def __init__(
        self, mnemonic: Optional[str] = "", line: Optional[int] = None, *args: object
    ) -> None:
        super().__init__("unknown instruction", mnemonic, line, *args)


class UndefinedLabelError(AssemblerError):
    """
    Jump to a non-existent label
    """

    def __init__(
        self, label: Optional[str] = "", line: Optional[int] = None, *args: object
    ) -> None:
        super().__init__("not exist label", label, line, *args)


class DuplicateLabelError(AssemblerError):
    """
    Duplicate label definition
    """

    def __init__(
        self, label: Optional[str] = "", line: Optional[int] = None, *args: object
    ) -> None:
        super().__init__("dublicate label definition", label, line, *args)


class InvalidArgumentError(AssemblerError):
    """
    Invalid argument for mnemonic
    """

    def __init__(
        self, argument: Optional[str] = "", line: Optional[int] = None, *args: object
    ) -> None:
        super().__init__("invalid argument", argument, line, *args)


class ArgumentOutOfRangeError(AssemblerError):
    """
    Argument is outside the signed 32-bit integer range
    """

    def __init__(
        self, argument: int, line: Optional[int] = None, *args: object
    ) -> None:
        super().__init__(
            "argument must be between -2147483648 and 2147483647",
            str(argument),
            line,
            *args,
        )


class MissingArgumentError(AssemblerError):
    """
    The mnemonic requires an argument, but none has been provided
    """

    def __init__(
        self, mnemonic: Optional[str] = "", line: Optional[int] = None, *args: object
    ) -> None:
        super().__init__("mnemonic requires an argument", mnemonic, line, *args)


class UnexpectedArgumentError(AssemblerError):
    """
    Mnemonica does not accept arguments, but they are passed
    """

    def __init__(
        self, mnemonic: Optional[str] = "", line: Optional[int] = None, *args: object
    ) -> None:
        super().__init__("mnemonic does not accept arguments", mnemonic, line, *args)

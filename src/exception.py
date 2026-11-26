class VMError(Exception):
    """
    Basic exception for all WM errors
    """

    pass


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

    pass


class UnknownInstructionError(AssemblerError):
    """
    Unknown mnemonic in code
    """

    pass


class UndefinedLabelError(AssemblerError):
    """
    Jump to a non-existent label
    """

    pass


class DublicateLabelError(AssemblerError):
    """
    Duplicate label definition
    """

    pass


class MissingArgumentError(AssemblerError):
    """
    The mnemonic requires an argument, but none has been provided
    """

    pass


class UnexpectedArgumentError(AssemblerError):
    """
    Mnemonica does not accept arguments, but they are passed
    """

    pass

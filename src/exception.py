class WMError(Exception):
    """
    Basic exception for all WM errors
    """

    pass


class StackUnderflowError(WMError):
    """
    An attempt to retrieve a value from an empty stack
    """

    pass


class DivisionByZeroError(WMError):
    """
    Division by zero
    """

    pass


class InvalidOpcodeError(WMError):
    """
    Unknown opcode
    """

    pass


class SegmentationFaultError(WMError):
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

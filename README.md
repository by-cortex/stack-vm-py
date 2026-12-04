# stack-vm-py

![Python](https://img.shields.io/badge/python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)
![Tests](https://github.com/by-cortex/stack-vm-py/actions/workflows/tests.yml/badge.svg)
![Dependencies](https://img.shields.io/badge/runtime%20deps-0-lightgrey?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-blue?style=flat-square)

A minimalist stack-based process virtual machine and a two-pass bytecode assembler implemented in Python with zero external runtime dependencies. Built for fun as a systems programming experiment and architectural showcase.

## Overview

The toolchain consists of two decoupled components:

1. **Two-Pass Assembler (`assembler.py`):** Tokenizes assembly source files, resolves forward-referenced labels via a symbol table, validates instruction arity, and emits Big-Endian binary bytecode using `struct`.
2. **Virtual Machine (`vm.py`):** Performs ahead-of-time decoding of the binary stream into an intermediate tuple representation and executes it in a fetch-execute loop using structural pattern matching (`match/case`).

Full binary layout and instruction semantics are documented in [ISA.md](./ISA.md).

## Key Characteristics

- **Binary Format:** Big-Endian (`>B` opcodes, `>i` 32-bit signed immediate operands).
- **Stack Primitives:** Includes Forth-style stack manipulation (`DUP`, `SWAP`, `OVER`, `ROT`) alongside standard arithmetic, comparisons, and conditional jumps.
- **Arithmetic and Comparisons:** `MOD` computes the remainder, `NEG` changes a value's sign, and `GT`, `LE`, `GE`, `NEQ` complement `EQ` and `LT`. Comparisons produce integer flags (`1` or `0`) for conditional jumps.
- **Fault Isolation:** Dedicated exception hierarchies (`AssemblerError`, `VMError`) covering compile-time syntax/label errors and runtime faults (stack underflow, division by zero, invalid opcodes, segmentation faults).
- **Debug Output:** `BRAKEPOINT` instructions show the next instruction and a stack snapshot when `--debug` is enabled. `--stack_limit` controls how many values are shown from the top of the stack.

## Usage

### 1. Assemble source to binary

```bash
mkdir -p build
python3 assembler.py examples/num_is_even.asm -o build/num_is_even.bin
```

### 2. Execute bytecode

```bash
python3 vm.py build/num_is_even.bin
```

### 3. Inspect the stack at breakpoints

Insert `brakepoint` (the instruction's spelling) where you want to inspect the stack:

```asm
    push 10
    push 20
    push 30
    brakepoint
    halt
```

After assembling the source, enable debug output and show the top two values:

```bash
python3 vm.py build/program.bin --debug --stack_limit 2
```

For this example, the output is:

```text
Line 4
Now opcode 0
| 30 |
| 20 |
__
```

`Line` is the zero-based index of the next decoded instruction, not the assembly source line. `Now opcode` shows its numeric opcode and, when present, its immediate argument. The snapshot is printed before that instruction executes; execution then continues automatically.

| Option | Behavior |
| :----- | :------- |
| `--debug` | Enables snapshots after `BRAKEPOINT` instructions. Without this flag, they produce no output. |
| `--stack_limit N` | Shows at most `N` stack values, starting at the top. Accepts non-negative integers; defaults to the whole stack. `0` hides stack values while keeping instruction information. |

Each breakpoint produces one snapshot. Empty stacks are supported. A `BRAKEPOINT` at the end of the instruction stream produces no output because there is no next instruction. Debug output does not remove or change stack values.

## Example

Computing `5!` (`120`) using stack manipulation and conditional branching:

```asm
    push 1          ; accumulator
    push 5          ; counter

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
    pop             ; discard counter
    print           ; outputs 120
    halt
```

## Testing

The project includes 32+ unit and end-to-end tests covering instruction semantics, signed integer edge cases, boundary checks, label resolution, and error handling.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pytest
python -m pytest -v
```

## License

[MIT](./LICENSE)

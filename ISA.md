# Instruction Set Architecture (ISA) Specification

The virtual machine is a **stack-based** architecture. All arithmetic and logical operations are performed using operands located at the top of the evaluation data stack.

---

## 1. Binary Instruction Format

All bytecode instructions and operands are serialized in **Big-Endian (`>`)** byte order:

- **Opcode:** 1 byte (`uint8`, struct format `>B`).
- **Operand (Immediate Value):** 4 bytes signed integer (`int32`, struct format `>i`). Present only for instructions requiring an immediate argument.

| Instruction Type | Length  | `struct` Format | Memory Layout                       |
| :--------------- | :-----: | :-------------: | :---------------------------------- |
| **No-operand**   | 1 byte  |      `>B`       | `[ Opcode (1B) ]`                   |
| **With operand** | 5 bytes |      `>Bi`      | `[ Opcode (1B) ] [ Argument (4B) ]` |

> **Stack Notation:** `(before -- after)`, where the rightmost element represents the top of the stack.

---

## 2. Instruction Reference Table

| Mnemonic             | Opcode (HEX) |  Operand  | Size |        Stack Effect         | Description                                                                  |
| :------------------- | :----------: | :-------: | :--: | :-------------------------: | :--------------------------------------------------------------------------- |
| **HALT**             |    `0x00`    |     —     | 1 B  |          `( -- )`           | Halts execution of the virtual machine.                                      |
| **PUSH**             |    `0x01`    | `<int32>` | 5 B  |       `( -- value )`        | Pushes a 32-bit signed integer onto the stack.                               |
| **POP**              |    `0x02`    |     —     | 1 B  |       `( value -- )`        | Removes the top value from the stack.                                        |
| **DUP**              |    `0x03`    |     —     | 1 B  | `( value -- value, value )` | Duplicates the top value on the stack.                                       |
| **ADD**              |    `0x10`    |     —     | 1 B  |      `( a, b -- a+b )`      | Pops `b`, pops `a`, pushes `a + b`.                                          |
| **SUB**              |    `0x11`    |     —     | 1 B  |      `( a, b -- a-b )`      | Pops `b`, pops `a`, pushes `a - b`.                                          |
| **MUL**              |    `0x12`    |     —     | 1 B  |      `( a, b -- a*b )`      | Pops `b`, pops `a`, pushes `a * b`.                                          |
| **DIV**              |    `0x13`    |     —     | 1 B  |     `( a, b -- a//b )`      | Pops `b`, pops `a`, pushes `a // b` (floor division).                        |
| **INC**              |    `0x14`    |     —     | 1 B  |  `( value -- value + 1 )`   | Pops `value`, pushes `value += 1`                                            |
| **DEC**              |    `0x15`    |     —     | 1 B  |  `( value -- value - 1 )`   | Pops `value`, pushes `value -= 1`                                            |
| **MOD**              |    `0x16`    |     —     | 1 B  |      `( a, b -- a%b )`      | Pops `b`, pops `a`, pushes `a % b` (Python remainder semantics).              |
| **NEG**              |    `0x17`    |     —     | 1 B  |    `( value -- -value )`    | Pops `value`, pushes its arithmetic negation.                               |
| **EQ**               |    `0x20`    |     —     | 1 B  |      `( a, b -- 1/0 )`      | Pops `b`, pops `a`. Pushes 1 if `a == b`, else 0.                            |
| **LT**               |    `0x21`    |     —     | 1 B  |      `( a, b -- 1/0 )`      | Pops `b`, pops `a`. Pushes 1 if `a < b`, else 0.                             |
| **JMP**              |    `0x30`    | `<addr>`  | 5 B  |          `( -- )`           | Unconditional jump: sets `PC = addr`.                                        |
| **JZ**               |    `0x31`    | `<addr>`  | 5 B  |        `( cond -- )`        | Pops `cond`. If `cond == 0`, sets `PC = addr`.                               |
| **JNZ**              |    `0x32`    | `<addr>`  | 5 B  |        `( cond -- )`        | Pops `cond`. If `cond != 0`, sets `PC = addr`.                               |
| **SWAP**             |    `0x22`    |     —     | 1 B  |     `( a, b -- b, a )`      | Pops `b`, pops `a`. Pushes `b`, then pushes `a`.                             |
| **OVER**             |    `0x23`    |     —     | 1 B  |    `( a, b -- a, b, a )`    | Pops `b`, pops `a`. Pushes `a`, `b`, `a`.                                    |
| **ROT**              |    `0x24`    |     —     | 1 B  |  `( a, b, c -- c, a, b )`   | Pops `c`, `b`, `a`. Pushes `b`, `c`, `a`.                                    |
| **GT**               |    `0x25`    |     —     | 1 B  |      `( a, b -- 1/0 )`      | Pops `b`, pops `a`. Pushes 1 if `a > b`, else 0.                              |
| **LE**               |    `0x26`    |     —     | 1 B  |      `( a, b -- 1/0 )`      | Pops `b`, pops `a`. Pushes 1 if `a <= b`, else 0.                             |
| **GE**               |    `0x27`    |     —     | 1 B  |      `( a, b -- 1/0 )`      | Pops `b`, pops `a`. Pushes 1 if `a >= b`, else 0.                             |
| **NEQ**              |    `0x28`    |     —     | 1 B  |      `( a, b -- 1/0 )`      | Pops `b`, pops `a`. Pushes 1 if `a != b`, else 0.                             |
| **BRAKEPOINT**       |    `0x29`    |     —     | 1 B  |          `( -- )`           | With debug enabled, prints a stack snapshot before the next instruction executes. |
| **PRINT**            |    `0x40`    |     —     | 1 B  |       `( value -- )`        | Pops the top element and prints it to `stdout`.                              |
| **GF2P8AFFINEINVQB** |    `0x51`    |     —     | 1 B  |          `( -- )`           | Emulates AVX-512 GFNI instruction by printing Linus Torvalds' opinion on it. |

---

## 3. Operational Semantics & Edge Cases

### 3.1. Operand Evaluation Order and Integer Arithmetic

For non-commutative binary operations, the top of the stack is the **right-hand operand** (`b`), and the second element is the **left-hand operand** (`a`).

```text
Stack before SUB: [ 10, 3 ] (TOS: 3)
Evaluation:       10 - 3 = 7
Stack after SUB:  [ 7 ]
```

This order also applies to `DIV`, `MOD`, and comparisons (`EQ`, `LT`, `GT`, `LE`, `GE`, `NEQ`). Comparisons consume two operands and push an integer `1` or `0`.

`MOD` uses Python's remainder semantics: `a == (a // b) * b + (a % b)` for nonzero `b`. A nonzero remainder has the sign of the divisor: `-10 % 3 == 2`, `10 % -3 == -2`, and `-10 % -3 == -1`. A zero divisor raises `DivisionByZeroError`, as with `DIV`.

`NEG` consumes one value and changes its sign; zero remains zero. Stack arithmetic uses Python integers without int32 wrapping, so negating `-2147483648` produces `2147483648`. Only immediate operands are limited to signed int32 values.

`MOD`, `NEG`, `GT`, `LE`, `GE`, and `NEQ` accept no immediate arguments. Mnemonics are case-insensitive. Binary instructions need at least two stack values; `NEG` needs one. Insufficient operands raise `StackUnderflowError`.

### 3.2. Conditional Branches (`JZ` / `JNZ`)

- Both `JZ` and `JNZ` **pop** the condition flag from the stack during evaluation.
- The `<addr>` operand is a **1-based instruction index** (not a byte offset) within the instruction stream to which the Program Counter (`PC`) is set.

### 3.3. Virtual Machine Faults & Exceptions

The VM core raises dedicated, custom exceptions for the following runtime errors:

1. **`StackUnderflowError`:** Raised when an instruction attempts to pop operands from an empty or insufficiently populated stack.
2. **`DivisionByZeroError`:** Raised when executing `DIV` or `MOD` and the divisor (`b`) is `0`.
3. **`InvalidOpcodeError`:** Raised when the bytecode stream contains an unrecognized instruction.
4. **`SegmentationFaultError`:** Raised when the `PC` attempts to jump to an invalid instruction address.

### 3.4. Debug Snapshots (`BRAKEPOINT`)

`BRAKEPOINT` (spelled exactly this way) takes no immediate operand and leaves the stack unchanged. It is encoded as the single byte `0x29`.

When debug mode is enabled with `--debug`, executing `BRAKEPOINT` schedules one snapshot before the next instruction executes. The snapshot reports that instruction's zero-based decoded index, numeric opcode, immediate argument if present, and stack values from top to bottom. Execution continues automatically after printing.

`--stack_limit N` limits each snapshot to the top `N` values. If omitted, all values are shown; a limit exceeding the current stack size shows all available values. The configured limit remains unchanged as the stack grows or shrinks. A limit of `0` suppresses stack values while retaining instruction information. Empty stacks also retain instruction information.

Without debug mode, `BRAKEPOINT` produces no output. A `BRAKEPOINT` at the end of the stream produces no snapshot, since no next instruction executes.

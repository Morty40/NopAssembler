"""Generators for common instruction sequences."""


def nop(repeat):
    """The given number of nops."""
    return "nop\n" * repeat


def _wordOperands(value, address):
    """The operands of the low and the high byte: of the value, or of the word in memory at the address."""
    if address is None:
        return f"#{lo(value)}", f"#{hi(value)}"
    return address, address + 1


def ldax(value=None, address=None):
    """Load a 16-bit value, or the one in memory at address=: the low byte in A, and the high byte in X."""
    a, x = _wordOperands(value, address)
    return f"""
    lda {a}
    {"tax" if a == x else f"ldx {x}"}
    """


def lday(value=None, address=None):
    """Load a 16-bit value, or the one in memory at address=: the low byte in A, and the high byte in Y."""
    a, y = _wordOperands(value, address)
    return f"""
    lda {a}
    {"tay" if a == y else f"ldy {y}"}
    """


def ldxy(value=None, address=None):
    """Load a 16-bit value, or the one in memory at address=: the low byte in X, and the high byte in Y."""
    x, y = _wordOperands(value, address)
    return f"""
    ldx {x}
    ldy {y}
    """


def stax(address):
    """Store A and X as a 16-bit value at the address, low byte first."""
    return f"""
    sta {address}
    stx {address+1}
    """


def stay(address):
    """Store A and Y as a 16-bit value at the address, low byte first."""
    return f"""
    sta {address}
    sty {address+1}
    """


def stxy(address):
    """Store X and Y as a 16-bit value at the address, low byte first."""
    return f"""
    stx {address}
    sty {address+1}
    """


def incWord(address):
    """Add 1 to the 16-bit value at the address. Z is set if it becomes 0."""
    return f"""
    inc {address}
    bne _done
    inc {address+1}
_done:
    """


# There is no decWord, because no single version suits everyone. Unlike inc, dec doesn't show when the high byte must
# change, so the low byte has to be tested first: that changes a register, or takes more bytes and cycles to avoid it.
# Z would also only be right for the low byte, unless even more code is added.


def shiftLeftWord(address):
    """Shift the 16-bit value at the address left by 1 bit, i.e. multiply it by 2. The top bit goes to C."""
    return f"""
    asl {address}
    rol {address+1}
    """


def shiftRightWord(address):
    """Shift the unsigned 16-bit value at the address right by 1 bit, i.e. divide it by 2. The lowest bit goes to C."""
    return f"""
    lsr {address+1}
    ror {address}
    """

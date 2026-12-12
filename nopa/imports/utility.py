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

"""Generators for branches to any distance."""


def _longBranch(branch, opposite, target):
    """A plain branch if the target is near, or else the opposite branch over a jmp."""
    if -128 <= target - (_ + 2) <= 127:
        return f"{branch} {target}\n"
    return f"""
    {opposite} _notTaken
    jmp {target}
_notTaken:
    """


def longBeq(target):
    """beq to any distance."""
    return _longBranch("beq", "bne", target)


def longBne(target):
    """bne to any distance."""
    return _longBranch("bne", "beq", target)


def longBcc(target):
    """bcc to any distance."""
    return _longBranch("bcc", "bcs", target)


def longBcs(target):
    """bcs to any distance."""
    return _longBranch("bcs", "bcc", target)


def longBmi(target):
    """bmi to any distance."""
    return _longBranch("bmi", "bpl", target)


def longBpl(target):
    """bpl to any distance."""
    return _longBranch("bpl", "bmi", target)


def longBvc(target):
    """bvc to any distance."""
    return _longBranch("bvc", "bvs", target)


def longBvs(target):
    """bvs to any distance."""
    return _longBranch("bvs", "bvc", target)

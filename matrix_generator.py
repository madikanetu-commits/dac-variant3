"""Module 1: access matrix generator for the discretionary (DAC) model.

Variant 3: 5 subjects (users), 4 objects.
Each cell holds a 3-bit number (0..7):
    bit 2 (weight 4) - Read
    bit 1 (weight 2) - Write
    bit 0 (weight 1) - Delegate Rights
"""
import random

USERS = ["Admin", "Nurlan", "Aigerim", "Daniyar", "Madina"]   # Admin = system administrator
OBJECTS = ["File_1", "File_2", "CD-RW", "Flash_drive"]
ADMIN = "Admin"

READ, WRITE, DELEGATE = 4, 2, 1
FULL_ACCESS, FULL_DENIAL = 7, 0
RIGHTS = {"read": READ, "write": WRITE, "grant": DELEGATE}


def has_bit(value, n):
    """True if the n-th bit (n = 1, 2, 3, counted from the LSB) is set.
    Method from the guidelines: integer division by 2^(n-1), then check if odd."""
    return (value // 2 ** (n - 1)) % 2 == 1


def can_read(value):
    return has_bit(value, 3)


def can_write(value):
    return has_bit(value, 2)


def can_delegate(value):
    return has_bit(value, 1)


def describe(value):
    """Turn a cell value into a readable list of rights."""
    if value == FULL_ACCESS:
        return "Full Access"
    if value == FULL_DENIAL:
        return "Full Denial"
    parts = []
    if can_read(value):
        parts.append("Read")
    if can_write(value):
        parts.append("Write")
    if can_delegate(value):
        parts.append("Delegate Rights")
    return ", ".join(parts)


def generate_matrix(seed=None):
    """Create an M x N matrix (M users, N objects).
    The administrator gets Full Access (7) to every object,
    other users get random values 0..7."""
    rng = random.Random(seed)
    matrix = []
    for user in USERS:
        if user == ADMIN:
            row = [FULL_ACCESS] * len(OBJECTS)
        else:
            row = [rng.randint(0, 7) for _ in OBJECTS]
        matrix.append(row)
    return matrix


def print_matrix(matrix, numeric=False):
    """Print the matrix as a table like Table 1 in the guidelines."""
    cells = [[str(v) if numeric else describe(v) for v in row] for row in matrix]
    width0 = max(len("Subject / Object"), max(len(u) for u in USERS))
    widths = [max(len(OBJECTS[j]), max(len(r[j]) for r in cells)) for j in range(len(OBJECTS))]
    header = "Subject / Object".ljust(width0) + " | " + " | ".join(o.ljust(w) for o, w in zip(OBJECTS, widths))
    print(header)
    print("-" * len(header))
    for user, row in zip(USERS, cells):
        print(user.ljust(width0) + " | " + " | ".join(c.ljust(w) for c, w in zip(row, widths)))


if __name__ == "__main__":
    m = generate_matrix()
    print("Access matrix (decimal codes):")
    print_matrix(m, numeric=True)
    print()
    print("Access matrix (rights):")
    print_matrix(m)

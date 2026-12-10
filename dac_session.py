"""Module 2: interactive DAC session.

Commands:  read, write, grant, quit  (plus: matrix, help)
Run:       python dac_session.py            -> new random matrix
           python dac_session.py 42         -> fixed seed (same matrix every run)
"""
import sys
from matrix_generator import (USERS, OBJECTS, ADMIN, RIGHTS, generate_matrix, print_matrix,
                              describe, can_read, can_write, can_delegate)

DENIED = "Operation denied. You do not have permission to perform this action."


def ask_object(prompt):
    """Ask for an object by number (1..N) or by name; return its index or None."""
    answer = input(prompt).strip()
    if answer.isdigit() and 1 <= int(answer) <= len(OBJECTS):
        return int(answer) - 1
    for j, name in enumerate(OBJECTS):
        if answer.lower() == name.lower():
            return j
    print(f"Unknown object. Enter a number from 1 to {len(OBJECTS)}.")
    return None


def show_permissions(matrix, u):
    print("Your permissions:")
    for j, obj in enumerate(OBJECTS):
        print(f"  {j + 1}. {obj}: {describe(matrix[u][j])}")


def do_grant(matrix, u):
    """Delegate a right: the grantor needs the Delegate bit on the object
    and must hold the right being granted. The matrix cell of the receiver is updated."""
    j = ask_object("For which object is the right being granted? ")
    if j is None:
        return
    right = input("Which right is being granted? (read / write / grant) ").strip().lower()
    if right not in RIGHTS:
        print("Unknown right. Use: read, write or grant.")
        return
    target = input("To which user is the right being granted? ").strip()
    if target not in USERS:
        print("Unknown user. Operation cancelled.")
        return
    bit = RIGHTS[right]
    cell = matrix[u][j]
    if not can_delegate(cell) or not (cell & bit):
        print(DENIED)
        return
    t = USERS.index(target)
    before = matrix[t][j]
    matrix[t][j] = before | bit          # set the bit in the receiver's cell
    print("Operation succeeded.")
    print(f"  {target} on {OBJECTS[j]}: {describe(before)} -> {describe(matrix[t][j])}")


def session(matrix, user):
    u = USERS.index(user)
    print("Identification succeeded. Welcome to the system.")
    show_permissions(matrix, u)
    while True:
        cmd = input("\nAwaiting your commands> ").strip().lower()
        if cmd == "read":
            j = ask_object("Which object is the operation performed on? ")
            if j is not None:
                print("Operation succeeded." if can_read(matrix[u][j]) else DENIED)
        elif cmd == "write":
            j = ask_object("Which object is the operation performed on? ")
            if j is not None:
                print("Operation succeeded." if can_write(matrix[u][j]) else DENIED)
        elif cmd == "grant":
            do_grant(matrix, u)
        elif cmd == "matrix":
            print_matrix(matrix)
        elif cmd == "help":
            print("Commands: read, write, grant, matrix, quit")
        elif cmd == "quit":
            print(f"Session for user {user} ended. Goodbye!")
            return
        elif cmd:
            print("Unknown command. Type 'help' for the list of commands.")


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else None
    matrix = generate_matrix(seed)
    print("Generated access matrix:")
    print_matrix(matrix)
    print(f"\nUsers: {', '.join(USERS)} (administrator: {ADMIN})")
    while True:
        try:
            user = input("\nUser: ").strip()
        except EOFError:
            break
        if user.lower() == "exit":
            break
        if user in USERS:
            session(matrix, user)
        else:
            print("Identification failed. Unknown user.")


if __name__ == "__main__":
    main()

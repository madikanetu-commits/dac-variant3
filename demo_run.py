"""Runs a test scenario of dac_session.py with the commands typed automatically.
Usage: python demo_run.py 1|2|3   (always uses seed 7, like the report)."""
import builtins, sys, io, os, subprocess
import dac_session

SCENARIOS = {
    "1": "Ivan|Nurlan|read|1|write|4|write|2|quit|exit",
    "2": "Aigerim|read|1|quit|Nurlan|grant|2|write|Aigerim|grant|1|read|Aigerim|#SHOT:screenshot_test2a.png|matrix|quit|Aigerim|read|1|quit|exit",
    "3": "Admin|read|4|write|4|grant|4|read|Madina|quit|Madina|read|4|quit|exit",
}
test = sys.argv[1] if len(sys.argv) > 1 else "1"
answers = iter(SCENARIOS[test].split("|"))
real_stdout = sys.stdout
if test != "1":                      # tests 2 and 3: hide the start-up matrix to fit the window
    sys.stdout = io.StringIO()

def fake_input(prompt=""):
    sys.stdout = real_stdout
    try:
        a = next(answers)
        while a.startswith("#SHOT:"):          # take a screenshot of this window, then clear it
            sys.stdout.flush()
            subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", "shot.ps1", a[6:]])
            os.system("cls")
            print(prompt.lstrip("\n"), end="")
            a = next(answers)
            print(a); return a
    except StopIteration:
        raise EOFError
    print(prompt + a)
    return a

builtins.input = fake_input
print_title = f"=== DAC model, variant 3 - Test {test} (python dac_session.py 7) ==="
real_stdout.write(print_title + "\n")
sys.argv = ["dac_session.py", "7"]
dac_session.main()

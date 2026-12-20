"""Sum of the squares of the even integers on one line.

The grader puts each test's line in /input/<id>.in and reads the
answer from /output/<id>.out. Integers may run to 1,000 digits, so
parity comes from each token's last byte: odd giants are skipped
without conversion, even ones are squared with exact big integers.
"""
import glob
import os


def solve(data):
    total = 0
    for token in data.split():
        if token[-1:] in b"02468":
            value = int(token)
            total += value * value
    return total


def main():
    os.makedirs("/output", exist_ok=True)
    for path in sorted(glob.glob("/input/*.in")):
        with open(path, "rb") as handle:
            answer = solve(handle.read())
        target = os.path.join("/output", os.path.basename(path)[:-3] + ".out")
        with open(target, "w") as handle:
            handle.write(str(answer) + "\n")
        # Outputs are collected as another user: keep world-readable.
        os.chmod(target, 0o644)


if __name__ == "__main__":
    main()

import os


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [name for name in os.listdir(input_dir) if name.endswith(".in")]
    names.sort()
    for name in names:
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        # Parity comes from the last digit, so odd integers (some of
        # them 1,000 digits long) never get parsed at all. Even ones
        # go through int() for exact big-integer squares.
        total = 0
        for token in data.split():
            if token[-1] in b"02468":
                value = int(token)
                total += value * value
        out_name = name[:-3] + ".out"
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, out_name), "w") as handle:
            handle.write(str(total) + "\n")


if __name__ == "__main__":
    main()

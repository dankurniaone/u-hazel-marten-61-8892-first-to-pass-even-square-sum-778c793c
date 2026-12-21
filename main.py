import os


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for name in os.listdir(input_dir):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        # A token's last byte is an ASCII digit and '0' is 48, so the
        # byte's parity is the digit's parity: odd integers, however
        # long, are skipped without parsing. Even ones go through
        # int() so 1,000-digit values square exactly. split() with no
        # argument also tolerates tabs, CR and a missing final LF.
        total = sum(
            (value := int(token)) * value
            for token in data.split()
            if not token[-1] & 1
        )
        with open(os.path.join(output_dir, name[:-3] + ".out"), "wb") as handle:
            handle.write(b"%d\n" % total)


if __name__ == "__main__":
    main()

import os
import shutil


def main():
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    source = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    shutil.copyfile(source, os.path.join(destination, "entry.png"))


if __name__ == "__main__":
    main()

import argparse


def main(args) -> None:
    print(args.filename, args.output)


parser = argparse.ArgumentParser(description="Compile .asm file to .bin format")
parser.add_argument(dest="filename")
parser.add_argument("-o", dest="output", type=str)
args = parser.parse_args()

if __name__ == "__main__":
    main(args)

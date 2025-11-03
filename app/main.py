import sys


def main():
    run: bool = True
    while run:
        sys.stdout.write("$ ")
        command = input()
        if "exit" in command:
            run = False
            sys.stdout.write(f"{command}")
        else:
            sys.stdout.write(f"{command}: command not found\n")



if __name__ == "__main__":
    main()

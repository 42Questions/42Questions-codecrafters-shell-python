import sys


def main():
    run: bool = True
    while run:
        sys.stdout.write("$ ")
        command = input()
        if "exit" in command:
            run = False
            return 0
        command_list = command.split(" ")
        if command_list[0] == "echo":
            output = " ".join(command_list[1:]) + "\n"
            sys.stdout.write(output)
        else:
            sys.stdout.write(f"{command}: command not found\n")



if __name__ == "__main__":
    main()

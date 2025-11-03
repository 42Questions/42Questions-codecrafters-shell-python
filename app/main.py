import sys

def echo(args: list) -> str:
    sys.stdout.write(" ".join(args[1:]) + "\n")

def built_in(args: list) -> str:
    built_in_commands:set = {"echo", "exit", "type"}
    if args[1] in built_in_commands:
        return sys.stdout.write(f"{args[1]} is a shell builtin\n")
    return sys.stdout.write(f"{args[1]}: not found\n")

COMMANDS = {"echo":echo, "type":built_in}

def main():
    running = True
    while running:
        sys.stdout.write("$ ")
        command = input()
        command_list = command.split(" ")
        if command_list[0] == "exit":
            return 0
        try:
            COMMANDS[command_list[0]](command_list)
        except KeyError:
            sys.stdout.write(f"{command_list[0]}: not found\n")
            pass

if __name__ == "__main__":
    main()

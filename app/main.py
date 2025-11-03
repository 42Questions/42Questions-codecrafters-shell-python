import os
import sys
from abc import ABC, abstractmethod

class ShellCommand(ABC):
    @abstractmethod
    def execute(self, args, **kwargs) -> None:
        pass

class Echo(ShellCommand):
    def execute(self, args: list, **kwargs) -> None:
        sys.stdout.write(" ".join(args[1:]) + "\n")

class BuiltIn(ShellCommand):
    def execute(self, args: list, **kwargs) -> None:
        built_in_commands:set = {"echo", "exit", "type"}
        if args[1] in built_in_commands:
            sys.stdout.write(f"{args[1]} is a shell builtin\n")
        else:
            sys.stdout.write(f"{args[1]}: not found\n")

COMMANDS = {"echo":Echo, "type":BuiltIn}

def main():
    running = True
    paths:list[str] = os.getenv("PATH","").split(os.pathsep)
    while running:
        sys.stdout.write("$ ")
        command = input()
        command_list = command.split(" ")
        if command_list[0] == "exit":
            return 0
        try:
            kwargs = {"paths":paths}
            COMMANDS[command_list[0]].execute(command_list, **kwargs)
        except KeyError:
            sys.stdout.write(f"{command_list[0]}: not found\n")
            pass

if __name__ == "__main__":
    main()

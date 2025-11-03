import os
import sys
from abc import ABC, abstractmethod

class ShellCommand(ABC):
    _args:list
    _kwargs:dict

    def __init__(self, args:list=None, kwargs:dict=None) -> None:
        self._args = args or []
        self._kwargs = kwargs or {}

    @property
    def args(self) -> list:
        return self._args

    @property
    def kwargs(self) -> dict:
        return self._kwargs

    @abstractmethod
    def execute(self) -> None:
        pass


class Echo(ShellCommand):
    def execute(self) -> None:
        sys.stdout.write(" ".join(self.args[1:]) + "\n")

class BuiltIn(ShellCommand):
    def execute(self) -> None:
        built_in_commands:set = {"echo", "exit", "type"}
        if self._args[1] in built_in_commands:
            sys.stdout.write(f"{self.args[1]} is a shell builtin\n")
        else:
            sys.stdout.write(f"{self.args[1]}: not found\n")

COMMANDS = {"echo":Echo, "type":BuiltIn}

def main():
    running = True
    while running:
        sys.stdout.write("$ ")
        command = input()
        args = command.split(" ")
        if args[0] == "exit":
            return 0
        paths:list[str] = os.getenv("PATH","").split(os.pathsep)
        kwargs = {"path":paths}
        try:
            command: ShellCommand =COMMANDS[args[0]](args=args, kwargs=kwargs)
            command.execute()
        except KeyError:
            sys.stdout.write(f"{args[0]}: not found\n")
            pass

if __name__ == "__main__":
    main()

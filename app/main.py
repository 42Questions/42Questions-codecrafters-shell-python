import os
import sys
from abc import ABC, abstractmethod
from enum import Enum
from typing import NamedTuple, Final

class ReturnCode(Enum):
    SUCCESS = 0
    FAILURE = 1

class CommandKwargs(NamedTuple):
    paths: list[str]

class ShellCommand(ABC):
    _args: Final[list]
    _command_kwargs: Final[CommandKwargs]

    def __init__(self, args:list, command_kwargs: CommandKwargs) -> None:
        self._args = args
        self._command_kwargs = command_kwargs

    @property
    def args(self) -> list:
        return self._args
    
    @property
    def command_kwargs(self) -> CommandKwargs:
        return self._command_kwargs

    @abstractmethod
    def execute(self) -> ReturnCode:
        pass


class Echo(ShellCommand):
    def execute(self) -> ReturnCode:
        sys.stdout.write(" ".join(self.args[1:]) + "\n")
        return ReturnCode.SUCCESS

class BuiltIn(ShellCommand):
    def execute(self) -> ReturnCode:
        built_in_commands:set = {"echo", "exit", "type"}
        if self._args[1] in built_in_commands:
            sys.stdout.write(f"{self.args[1]} is a shell builtin\n")
            return ReturnCode.SUCCESS
        else:
            for path in self.command_kwargs.paths:
                full_path = os.path.join(path, self.args[1])
                if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
                    sys.stdout.write(f"{self.args[1]} is {full_path}\n")
                    return ReturnCode.SUCCESS
        sys.stdout.write(f"{self.args[1]}: not found\n")
        return ReturnCode.SUCCESS

COMMANDS = {"echo":Echo, "type":BuiltIn}

def main():
    running = True
    while running:
        sys.stdout.write("$ ")
        command = input()
        args = command.split(" ")
        if args[0] == "exit":
            return 0
        paths: Final[list[str]] = os.getenv("PATH","").split(os.pathsep)
        command_kwargs: Final[CommandKwargs] = CommandKwargs(paths=paths)
        try:
            command: Final[ShellCommand] =COMMANDS[args[0]](args=args, command_kwargs=command_kwargs)
            command.execute()
        except KeyError:
            sys.stdout.write(f"{args[0]}: not found\n")
            pass

if __name__ == "__main__":
    main()

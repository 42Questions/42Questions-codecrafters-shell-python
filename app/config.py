from typing import Final
from .shell_command import ShellCommand, Echo, BuiltIn

COMMANDS: Final[dict[str, ShellCommand]] = {"echo":Echo, "type":BuiltIn}

from enum import Enum
from typing import Final

EXIT_COMMAND: Final[str] = "exit"
BUILT_IN_COMMANDS: Final[set[str]] = {"echo", EXIT_COMMAND, "type"}

class ReturnCode(Enum):
    SUCCESS = 0
    FAILURE = 1
from typing import NamedTuple
import os

class CommandKwargs(NamedTuple):
    paths: list[str]

def check_executable(file_path: str) -> bool:
    return os.path.isfile(file_path) and os.access(file_path, os.X_OK)

def find_executable(command: str, paths: list[str]) -> str | None:
    for path in paths:
        full_path = os.path.join(path, command)
        if check_executable(full_path):
            return full_path
    return None

def split_input(user_input: str) -> list[str]:
    tokens: list[str] = []
    current: str = ""
    singlequote:bool = False
    doublequote: bool = False
    backslash: bool = False
    for char in user_input:
        if backslash:
            current += char
            backslash = False
        elif char == "\\" and not singlequote and not doublequote:
            backslash = True
        elif char == "'" and not doublequote:
            singlequote = not singlequote
        elif char == '"' and not singlequote:
            doublequote = not doublequote
        elif char == " " and not singlequote and not doublequote:
            if current:
                tokens.append(current)
                current = ""
        else:
            current += char
    tokens.append(current)
    return tokens

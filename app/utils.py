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



# def split_input(user_input: str) -> list[str]:
#     escape_indices: list[int] = []
#     single_quote_indices: list[int] = []
#     double_quote_indices: list[int] = []

#     for idx, val in enumerate(user_input):
#         if val == "\\":
#             escape_indices.append(idx)
#         elif val == "'":
#             single_quote_indices.append(idx)
#         elif val == '"':
#             double_quote_indices.append(idx)

#     single_quote_indices = [
#         idx for idx in single_quote_indices 
#         if idx - 1 not in escape_indices
#     ]
#     single_quote_indices = [
#         idx for idx in single_quote_indices 
#         if idx - 1 not in single_quote_indices
#     ]

#     double_quote_indices = [
#         idx for idx in double_quote_indices 
#         if idx - 1 not in escape_indices
#     ]      

#     double_quote_indices = [
#         idx for idx in double_quote_indices 
#         if idx - 1 not in double_quote_indices
#     ]


#     return user_input.strip().split()
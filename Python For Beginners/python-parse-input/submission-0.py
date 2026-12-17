from typing import List

def read_integers() -> List[int]:
    input_line = input()
    input_list = [int(x) for x in input_line.split(",")]
    return input_list

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())

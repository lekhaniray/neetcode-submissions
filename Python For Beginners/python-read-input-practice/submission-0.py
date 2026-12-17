def add_two_numbers() -> int:
    input_num = input()
    sum = 0
    for i in [int(x) for x in  input_num.split(",")]:
        sum = sum + int(i)
    return sum




# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())

def task_80(number: int) -> int:

    first_1 = int(str(number)[0])
    first_2 = int(str(number)[2])
    first_3 = int(str(number)[4])

    second_1 = int(str(number)[1])
    second_2 = int(str(number)[3])

    return int(str(first_1 + first_2 + first_3) + str(second_1 + second_2))


print(task_80(12345))

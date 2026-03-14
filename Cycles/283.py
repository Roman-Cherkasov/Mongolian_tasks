def task_283() -> int:
    number = None
    arr = []
    counter = 0

    while number != 0:
        number = int(input("Ener number - > "))
        if number != 0:
            arr.append(number)

    for i in range(1, len(arr) - 1):
        if arr[i] > arr[i - 1]:
            counter += 1

    return counter


print(task_283())

def task_287() -> int:
    number = None
    arr = []
    counter = 0
    
    while number != 0:
        number = int(input("Ener number - > "))
        if number != 0:
            arr.append(number)
    sign = arr[0]

    for i in range(len(arr)):
        sign = False
        if arr[i] > 0:
            sign 
            counter += 1
    print(counter)
    # return counter


print(task_287())

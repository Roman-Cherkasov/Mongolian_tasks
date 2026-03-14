def task_87(a: int, b: int) -> int:
    return ["NO", "YES"][a % b == 0]

print(task_87(452354, 3))
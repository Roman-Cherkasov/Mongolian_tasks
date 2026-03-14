def task_84(h: int, a: int, b: int) -> int:
    days = 0
    path = 0

    while path < h:
        days += 1
        path += a

        if path >= h:
            return days

        path -= b
        
    return days

print(task_84(10, 3, 2))
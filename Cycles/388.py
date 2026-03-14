
# arr_1 = input()
# arr_2 = input()

def my_variant(arr_1: str, arr_2: str) -> int:
    counter = 0

    for i in range(len(arr_1) - len(arr_2) + 1):
        if arr_1[i:i + len(arr_2)] == arr_2:
            counter += 1
    return counter


def variant_remi_1(a: str, b: str) -> int:
    counter = 0

    for i in range(len(a)):
        arr = a[i:]
        if len(arr) < len(b):
            break

        if arr.startswith(b):
            counter += 1

    return counter


def variant_remi_2(a: str, b: str) -> int:
    counter = 0

    for i in range(len(a)):
        if (i + len(b)) > len(a):
            break

        if a[i:i + len(b)] == b:
            counter += 1

    return counter


a = "ababababa"
b = "aba"

print(my_variant("ababababa","aba" ))
# print(variant_remi_1(a, b))
# print(variant_remi_2(a, b))
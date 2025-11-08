def S(A, value, low, high):
    while True:
        if (high < low):
            return "error"
        mid = (low + high) // 2
        if (A[mid] > value):
            high = mid - 1
        elif (A[mid] < value):
            low = mid + 1
        else:
            return mid

array = [0, 11, 22, 33, 44, 55, 66, 77, 88]
print(S(array, 2, 0, 8))
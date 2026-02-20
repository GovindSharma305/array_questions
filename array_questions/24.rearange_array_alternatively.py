def rearrange_alternatively(arr):
    n = len(arr)
    if n <= 1:
        return arr

    temp = [0] * n
    small, large = 0, n - 1
    for i in range(n):
        if i % 2 == 0:
            temp[i] = arr[large]
            large -= 1
        else:
            temp[i] = arr[small]
            small += 1

    for i in range(n):
        arr[i] = temp[i]

arr = [1, 2, 3, 4, 5, 6]
rearrange_alternatively(arr)
print(arr)  
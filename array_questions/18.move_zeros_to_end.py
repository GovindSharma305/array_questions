def move_zeroes_to_end(arr):
    non_zero_index = 0

    for i in range(len(arr)):
        if arr[i] != 0:
            arr[non_zero_index] = arr[i]
            non_zero_index += 1

    for i in range(non_zero_index, len(arr)):
        arr[i] = 0

arr = [0, 1, 0, 3, 12]
move_zeroes_to_end(arr)
print(arr)  
def maximum_difference(arr):
    if len(arr) < 2:
        return 0

    max_diff = 0
    min_element = arr[0]

    for j in range(1, len(arr)):
        if arr[j] > min_element:
            max_diff = max(max_diff, arr[j] - min_element)
        else:
            min_element = arr[j]

    return max_diff

array = [2, 3, 10, 6, 4, 8, 1]
result = maximum_difference(array)
print("Maximum difference (j > i):", result)
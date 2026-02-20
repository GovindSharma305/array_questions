def reverse_arr(arr):
    start = 0
    end = len(arr)-1

    while start < end:
        arr[start],arr[end] = arr[end],arr[start]
        start += 1
        end -= 1


arr = [1,2,3,4,5]
reverse_arr(arr)
print(f"Reversed_array{arr}")
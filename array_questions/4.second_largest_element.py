def second_largest(arr):
    if len(arr) < 2:
        return None  

    largest = arr[0]
    second_largest = arr[0]

    for i in range(len(arr)):
        if arr[i] > largest:
            second_largest = largest
            largest = arr[i]
        elif arr[i] > second_largest and arr[i] != largest:
            second_largest = arr[i]

    return second_largest

arr = [5, 2, 8, 1, 9, 3, 10]
result = second_largest(arr)
if result is not None:
    print(f"Second largest element: {result}")  
else:
    print("Array does not have enough elements to find the second largest.")
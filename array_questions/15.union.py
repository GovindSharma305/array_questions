def union_of_arrays(arr1, arr2):
    return list(set(arr1) | set(arr2))

array1 = [1, 2, 3, 4, 5]
array2 = [4, 5, 6, 7, 8]
result = union_of_arrays(array1, array2)
print("Union of the two arrays:", result)
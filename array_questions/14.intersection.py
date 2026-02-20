def intersection(arr1, arr2):
    return list(set(arr1) & set(arr2))


array1 = [1, 2, 3, 4, 5]
array2 = [4, 5, 6, 7, 8]
common_elements = intersection(array1, array2)
print("Intersection:", common_elements)
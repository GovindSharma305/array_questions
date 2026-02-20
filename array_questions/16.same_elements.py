def arrays_are_equal(arr1, arr2):
    return sorted(arr1) == sorted(arr2)

array1 = [1, 2, 3, 4]
array2 = [4, 3, 2, 1]

if arrays_are_equal(array1, array2):
    print("The arrays are equal.")
else:
    print("The arrays are not equal.")
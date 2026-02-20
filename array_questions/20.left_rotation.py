
def left_rotate(arr, k):
    n = len(arr)
    k = k % n  
    return arr[k:] + arr[:k]

array = [1, 2, 3, 4, 5]
k = 2
rotated_array = left_rotate(array, k)
print("Rotated Array:", rotated_array)
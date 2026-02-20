def check_sorted_array(arr):
    for i in range(0,len(arr)-1):
        if arr[i]>arr[i+1]:
            return False
    return True

arr = [1, 2, 3, 4, 5]
print("Input array:", arr)
result = check_sorted_array(arr)
if result:
    print("The array is sorted.")   
else:
    print("The array is not sorted.")
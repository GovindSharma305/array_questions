def max_sum_subarray(arr):
    max_current = max_global = arr[0]
    
    for i in range(1, len(arr)):
        max_current = max(arr[i], max_current + arr[i])
        if max_current > max_global:
            max_global = max_current
            
    return max_global


array = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
result = max_sum_subarray(array)
print("Maximum sum of subarray:", result)
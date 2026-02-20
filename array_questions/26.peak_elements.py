def find_peak(arr):
    n = len(arr)
    if n == 0:
        return None
    if n == 1:
        return arr[0]
    
    for i in range(n):
        if (i == 0 or arr[i] > arr[i - 1]) and (i == n - 1 or arr[i] > arr[i + 1]):
            return arr[i]
    
    return None

array = [1, 3, 20, 4, 1, 0]
peak = find_peak(array)
print("Peak Element:", peak)
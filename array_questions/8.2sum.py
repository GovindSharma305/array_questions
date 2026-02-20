def two_sum(arr):
    n = len(arr)
    for i in range(0,n-1):
        for j in range(i+1,n):
            if arr[i] + arr[j] == 0:
                return [i, j]

arr = [2, -3, 3, 4, -2]
result = two_sum(arr)
if result:
    print(f"Indices of the two numbers that sum to zero: {result}")
else:
    print("No two numbers sum to zero.")
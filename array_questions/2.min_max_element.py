def min_max(n):

    min = n[0]
    max = n[0]
    
    for num in n[1:]:
        if num < min:
            min = num
        if num > max:
            max = num
    
    return min, max

n = [5, 2, 8, 1, 9, 3, 10]
min_val, max_val = min_max(n)
print(f"minimum: {min_val}, maximum: {max_val}")
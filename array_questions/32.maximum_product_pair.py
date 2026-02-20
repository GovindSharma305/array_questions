def maximum_product_pair(arr):
    if len(arr) < 2:
        return None 

    max1 = max2 = float('-inf')

    for number in arr:
        if number > max1:
            max2 = max1
            max1 = number
        elif number > max2:
            max2 = number

    return max1 * max2

arr = [1, 5, 3, 9, 2]
result = maximum_product_pair(arr)
print("Maximum product pair:", result)
def find_duplicates(arr):
    duplicates = set()
    seen = set()
    
    for num in arr:
        if num in seen:
            duplicates.add(num)
        else:
            seen.add(num)
    
    return list(duplicates)



array = [1, 2, 3, 4, 5, 1, 2, 6]
print("Duplicates:", find_duplicates(array))
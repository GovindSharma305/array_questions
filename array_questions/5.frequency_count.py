def counter(input_list):
    frequency = {}
    for item in input_list:
        if item in frequency:
            frequency[item] += 1
        else:
            frequency[item] = 1
    return frequency

input_list = [1,1,2,3,4,5,1,2,4,6,7,7,2,9,8,9,9]
result = counter(input_list)
print("Frequency count:", result)
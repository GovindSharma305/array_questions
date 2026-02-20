nums = [1, 1, 1, 2 ,3 ,4, 4, 7, 7, 9 , 9, 9, 10]

n = len(nums)
frequency = {}
for i in range(0, n):
    frequency[nums[i]] = 0

j = 0
for k in frequency:
    nums[j] = k
    j += 1

print("Array after removing duplicates:", nums[:j])
def reverse(nums, start, end):
    while start < end:
        nums[start], nums[end] = nums[end], nums[start]
        start += 1
        end -= 1

def rotate_k_right_positions(nums, k):
    reverse(nums, len(nums)-k, len(nums)-1)
    reverse(nums, 0, len(nums)-k-1)
    reverse(nums, 0, len(nums)-1)

nums = [1, 2, 3, 4, 5, 6, 7]
k = 3
print("Original array:", nums)
rotate_k_right_positions(nums, k)
print(f"Array after rotating {k} positions to the right:", nums)
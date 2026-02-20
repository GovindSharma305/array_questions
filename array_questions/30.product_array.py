def product_array_except_self(nums):
    length = len(nums)
    output = [1] * length

    prefix_product = 1
    for i in range(length):
        output[i] = prefix_product
        prefix_product *= nums[i]

    suffix_product = 1
    for i in range(length - 1, -1, -1):
        output[i] *= suffix_product
        suffix_product *= nums[i]

    return output

input_array = [1, 2, 3, 4]
result = product_array_except_self(input_array)
print(result) 
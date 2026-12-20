nums = list(eval(input()))


for i in range(len(nums) - 1):
    for j in range(len(nums) - i - 1):
        k1 = (nums[j] ** 2) % 100
        k2 = (nums[j+1] ** 2) % 100 
        if (k1>k2):
            nums[j], nums[j+1] = nums[j+1], nums[j]

print(nums)
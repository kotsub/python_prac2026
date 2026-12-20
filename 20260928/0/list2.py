nums = [i for i in range(5, 16)]
lett = [chr(c) for c in range(ord('a'), ord('k')+1)]
nums[3:7] = lett[-5:]
print(nums, '\n', lett)

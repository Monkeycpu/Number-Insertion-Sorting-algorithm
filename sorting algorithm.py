def algorithm(nums):
    for i in range(1, len(nums)):
        j = i
        while j > 0 and nums[j - 1] > nums[j]:
            nums[j - 1], nums[j] = nums[j], nums[j - 1]
            j -= 1


nums = list(map(int, input("Enter your integers separated by commas: ").split(",")))
algorithm(nums)
print(" ".join(map(str, nums)))

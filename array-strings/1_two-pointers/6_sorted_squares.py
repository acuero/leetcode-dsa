
def sorted_squares(nums: list[int]) -> list[int]:
    """
    Given an integer array nums sorted in non-decreasing order, 
    return an array of the squares of each number sorted in 
    non-decreasing order.
    """
    n = len(nums)
    result = [0] * n
    left = 0
    right = n - 1
    for i in range(n - 1, -1, -1):
        if abs(nums[left]) < abs(nums[right]):
            square = nums[right]
            right -= 1
        else:
            square = nums[left]
            left += 1
        result[i] = square * square
    return result
    

print(sorted_squares([-4,-1,0,3,10])) # [16,1,0,9,100] -> [0,1,9,16,100]

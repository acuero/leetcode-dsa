
def pair_numbers(nums: list[int], target: int) -> bool:
    """
    Example 2: Given a sorted array of unique integers and a target integer, 
    return true if there exists a pair of numbers that sum to target, false otherwise. 
    This problem is similar to Two Sum. (In Two Sum, the input is not sorted).

    For example, given nums = [1, 2, 4, 6, 8, 9, 14, 15] and target = 13, 
    return true because 4 + 9 = 13.

    Note: a similar version of this problem can be found on 
    LeetCode: 167. Two Sum II - Input Array Is Sorted
    """
    left = 0
    right = len(nums) - 1
    _sum = 0

    while left < right:
        _sum = nums[left] + nums[right]
        if _sum > target:
            right -= 1
        elif _sum < target:
            left += 1
        else: # are equal!
            return True
    return False

print(pair_numbers([1,2,4,6,8,9,14,15], 13))

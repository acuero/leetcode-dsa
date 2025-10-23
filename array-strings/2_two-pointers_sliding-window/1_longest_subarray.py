
def longest_subarray(nums: list[int], k: int) -> int:
    """
    Example 1: Given an array of positive integers nums and 
    an integer k, find the length of the longest subarray 
    whose sum is less than or equal to k. 
    This is the problem we have been talking about above. 
    We will now formally solve it.
    """
    left = 0
    curr = 0
    ans = 0
    for right in range(len(nums)):
        curr += nums[right]
        while curr > k:
            curr -= nums[left]
            left += 1
        ans = max(ans, right - left + 1)
    
    return ans

print(longest_subarray([3,1,2,7,4,2,1,1,5], 8)) # 4

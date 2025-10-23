
def largest_sum(nums: list[int], k: int) -> int:
    """
    Example 4: Given an integer array nums and an integer k, 
    find the sum of the subarray with the largest sum whose 
    length is k.
    """
    curr = 0
    for i in range(k):
        curr += nums[i]
    
    ans = curr
    for i in range(k, len(nums)):
        # curr += nums[i]
        # curr -= nums[i-k]
        curr += nums[i] - nums[i - k]
        ans = max(ans, curr)
        print("curr:", curr)
    
    return ans

print(largest_sum([3,-1,4,12,-8,5,6], 4))

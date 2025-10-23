
def findMaxAverage(nums: list[int], k: int) -> float:
    """
    You are given an integer array nums consisting of n elements, 
    and an integer k.
    Find a contiguous subarray whose length is equal to k 
    that has the maximum average value and return this value. 
    Any answer with a calculation error less than 10-5 will be 
    accepted.
    """
    curr = 0
    for i in range(k):
        curr += nums[i]
    
    average = curr / k
    ans = average

    # print("curr:", curr)
    # print("ans:", ans)

    for i in range(k, len(nums)):
        #curr += ((nums[i] - nums[i - k]) // k)
        curr += nums[i] - nums[i - k]
        average = curr / k
        #print("_avg:", _avg)
        ans = max(ans, average)
    
    return ans

print(findMaxAverage([1,12,-5,-6,50,3], 4)) # 12.75000
print(findMaxAverage([5], 1)) # 5.00000

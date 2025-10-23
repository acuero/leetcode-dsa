
def combine_2_arrays(arr1: list, arr2: list) -> list:
    """
    Example 3: Given two sorted integer arrays "arr1" and "arr2", 
    return a new array that combines both of them and is 
    also sorted.
    """
    ans = []
    i = j = 0
    n = len(arr1)
    m = len(arr2)

    while i < n and j < m:
        if arr1[i] < arr2[j]:
            ans.append(arr1[i])
            i += 1
        else:
            ans.append(arr2[j])
            j += 1
    
    # the rest of array
    while i < n:
        ans.append(arr1[i])
        i += 1
    
    while j < m:
        ans.append(arr2[j])
        j += 1
    
    return ans


print(combine_2_arrays([1,4,7,20], [3,5,6]))
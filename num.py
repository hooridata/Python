from typing import List

def buildArray(nums: List[int]) -> List[int]:
    ans = []  # ✅ Start with an empty list
    for i in range(len(nums)):
        ans.append(nums[nums[i]])  # Get value at index nums[i], then append it
    return ans

print(buildArray([0, 2, 1, 5, 3, 4]))  # ➡️ [0, 1, 2, 4, 5, 3]

from typing import List


class Solution:

  def twoSum(self, nums: List[int], target: int) -> List[int]:
    # Dictionary to store value -> index mappings
    seen = {}

    for i, num in enumerate(nums):
      complement = target - num

      # If the needed complement is already in the dictionary, return both indices
      if complement in seen:
        return [seen[complement], i]

      # Otherwise, store the current number and its index
      seen[num] = i

    return []

class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        result = {}
        for i, item in enumerate(nums):
            miss = target - item
            if miss in result:
                j = result[miss]
                if i != j:
                    return [i, j]
            result[item] = i

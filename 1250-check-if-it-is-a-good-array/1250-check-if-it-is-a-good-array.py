import math
class Solution:
    def isGoodArray(self, nums: list[int]) -> bool:
        c=nums[0]
        for i in nums[1:]:
            c=math.gcd(c,i)
        return c==1

        # 0 4 3
        # 0 1 0

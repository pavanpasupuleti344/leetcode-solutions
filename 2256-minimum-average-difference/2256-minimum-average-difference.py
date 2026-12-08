# import math
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        # sumi=sum(nums)
        pos=-1
        mini=sys.maxsize
        f,l=0,sum(nums)
        for i in range(len(nums)):
            f+=nums[i]
            l-=nums[i]
            # print(f,l)
            first=f//(i+1)
            sec=0
            if i!=len(nums)-1:
                sec=l//(len(nums)-i-1)
            diff=abs(first-sec)
            if diff<mini:
                mini=diff
                pos=i
            # print(f'first-->{nums[:i+1]},last--->{nums[i+1:]},{mini},{pos}')
        return pos
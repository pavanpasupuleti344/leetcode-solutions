class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res=[]
        def gen(current,index):
            if index==len(nums):
                return res.append(current.copy())
            current.append(nums[index])
            gen(current,index+1)#pick
            current.pop()
            gen(current,index+1)#not-pick
        gen([],0)
        return res
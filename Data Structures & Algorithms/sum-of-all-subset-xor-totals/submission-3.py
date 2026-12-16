class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        # def backtrack(i,total):
        #     if i==len(nums):
        #         return total
        #     return backtrack(i+1,total^nums[i])+backtrack(i+1,total)
        
        # return backtrack(0,0)

        self.res=0
        def backtrack(i,subset):
            xorr=0
            for num in subset:
                xorr^=num
            self.res+=xorr

            for j in range(i,len(nums)):
                subset.append(nums[j])
                backtrack(j+1,subset)
                subset.pop()

        backtrack(0,[])
        return self.res

        
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        self.ans=[]
        def dfs(i,subset):
            if i==len(nums):
                if subset not in self.ans:
                    self.ans.append(subset[:])
                # subset=[]
            
            for j in range(i,len(nums)):
                # if nums[j] not in subset:
                subset.append(nums[j])
                dfs(j+1,subset)
                subset.pop()
                dfs(j+1,subset)


        dfs(0,[])
        return self.ans
        
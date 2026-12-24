class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        d={i:0 for i in range(1,n+1)}

        for a,b in trust:
            d[a]-=1
            d[b]+=1
        
        for key, score in d.items():
            if score == n - 1:
                return key
        return -1
        
        
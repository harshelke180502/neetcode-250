class TrieNode:
    def __init__(self):
        self.children={}
        self.is_end=False

class Trie:
    def __init__(self):
        self.root=TrieNode()

    def addword(self,word):
        curr=self.root
        for char in word:
            if char not in curr.children:
                curr.children[char]=TrieNode()
            curr=curr.children[char]
        curr.is_end=True

class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        trie=Trie()
        for w in dictionary:
            trie.addword(w)
        dp={len(s):0}

        def dfs(i):
            if i in dp:
                return dp[i]
            res=1+dfs(i+1)
            curr=trie.root
            for j in range(i, len(s)):
                if s[j] not in curr.children:
                    break
                curr=curr.children[s[j]]
                if curr.is_end:
                    res=min(res,dfs(j+1))
            dp[i]=res
            return res

        return dfs(0)

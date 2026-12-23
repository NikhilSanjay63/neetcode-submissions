class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        wordSet = set(wordDict)
        maxlen = max(len(word) for word in wordDict)

        dp = [False] * (len(s) + 1)
        dp[0] = True

        for i in range(1,len(s) + 1):
            for j in range(1, min(i,maxlen) + 1):
                if dp[i-j] and s[i-j:i] in wordSet:
                    dp[i] = True
                    break
        
        return dp[-1]
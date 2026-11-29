class Solution:
    def longestCommonSubsequence(self, t1: str, t2: str) -> int:
        #Input: text1 = "cat", text2 = "crabt" 
        #Output: 3
        meme={}
        def solve(i: int, j: int) ->int:
            if(i,j) in meme:
                return meme[i,j]
            if i==len(t1) or j==len(t2):
                return 0
            if(t1[i]==t2[j]):
                meme[i,j]=1+solve(i+1,j+1)
            else:
                skipt1=solve(i+1,j)
                skipt2=solve(i,j+1)
                meme[(i,j)]=max(skipt1,skipt2)
            return meme[(i,j)]
        return solve(0,0)
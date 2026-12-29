class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        ans=[0]*1001
        for p,f,t in trips:
            ans[f]+=p
            ans[t]-=p
        for i in range(1001):
            ans[i]=ans[i-1]+ans[i]
            if ans[i]>capacity:
                return False
        return True
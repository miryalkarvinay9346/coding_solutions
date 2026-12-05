class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        c=1+numChildren
        a=numAdults
        t=0
        while True:
            ct=min(c,8+max(0,4-a))
            at=min(a,4+max(0,8-c))
            if ct>=c:
                return t*5
            c=c-ct
            a=a-at
            t+=1
        return (t+(c+11)//12-1)*5
            
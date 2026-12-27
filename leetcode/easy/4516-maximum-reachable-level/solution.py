class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        m=x
        while t>0 and m<100:
            if m<70 and t-fastRate>=0:
                m+=1
                t=t-fastRate
            elif m>=70 and t-slowRate>=0:
                t=t-slowRate
                m+=1
            else:
                break
        return m
            
                
                
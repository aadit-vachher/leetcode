class Solution:
    def canMeasureWater(self, x: int, y: int, target: int) -> bool:
        a=gcd(x,y)
        # print(a)
        if target<=x+y and target%a==0:
            return True
        return False
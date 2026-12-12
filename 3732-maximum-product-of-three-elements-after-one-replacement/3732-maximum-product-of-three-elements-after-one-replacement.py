class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        a=nums[0]
        b=nums[1]
        x=nums[-1]
        y=nums[-2]
        z=nums[-3]
        nukku1=10**5
        nukku2=-10**5
        l1=[]
        l1.append(a*b*x)
        l1.append(x*y*z)
        l1.append(a*b*nukku1)
        l1.append(x*y*nukku1)
        l1.append(a*b*nukku2)
        l1.append(x*y*nukku2)
        l1.append(max(a,b,x)*min(a,b,x)*nukku1)
        l1.append(max(a,b,x)*min(a,b,x)*nukku2)
        return max(l1)
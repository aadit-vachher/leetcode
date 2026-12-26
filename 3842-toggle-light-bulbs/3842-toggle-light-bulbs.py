class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        s1=set()
        for i in bulbs:
            if i in s1:
                s1.remove(i)
            else:
                s1.add(i)
        return sorted(s1)
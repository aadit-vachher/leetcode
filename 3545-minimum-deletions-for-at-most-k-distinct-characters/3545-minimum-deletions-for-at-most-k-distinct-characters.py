class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = Counter(s)
        d1 = len(freq)
    
        if d1 <= k:
            return 0
    

        freq = sorted(freq.values())
        
        del1 = 0
        rem = d1 - k
    

        for i in range(rem):
            del1 += freq[i]
    
        return del1
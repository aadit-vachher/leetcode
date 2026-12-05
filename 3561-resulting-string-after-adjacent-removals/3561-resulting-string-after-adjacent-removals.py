class Solution:
    def resultingString(self, s: str) -> str:
        def func(a, b):
            return abs(ord(a) - ord(b)) == 1 or (a == 'a' and b == 'z') or (a == 'z' and b == 'a')
        
        stack = []
        for ch in s:
            if stack and func(stack[-1], ch):
                stack.pop()
            else:
                stack.append(ch)
        return ''.join(stack)
        
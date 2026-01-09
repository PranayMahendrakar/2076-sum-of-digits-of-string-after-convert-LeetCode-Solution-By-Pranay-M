class Solution:
    def getLucky(self, s: str, k: int) -> int:
        # Convert to numbers, then sum digits k times
        # Time: O(n + k*d), Space: O(d) where d is max digits
        
        # Convert string to number string
        num_str = ''.join(str(ord(c) - ord('a') + 1) for c in s)
        
        # Sum digits k times
        result = sum(int(d) for d in num_str)
        for _ in range(k - 1):
            result = sum(int(d) for d in str(result))
        
        return result
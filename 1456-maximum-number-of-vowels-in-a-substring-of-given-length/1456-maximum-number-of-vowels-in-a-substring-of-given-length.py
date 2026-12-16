class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = set('aeiou')
        mc = 0
        cc = 0
        for i in range(len(s)):
            if s[i] in vowels:
                cc += 1
            if i >= k and s[i - k] in vowels:
                cc -= 1
            mc = max(mc, cc)
        return mc
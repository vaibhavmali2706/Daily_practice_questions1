class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        f = s = float('inf')
        for i in prices:
            if i <= f:
                s = f
                f = i
            elif i <= s:
                s = i
        return money - f - s if money >= f + s else money
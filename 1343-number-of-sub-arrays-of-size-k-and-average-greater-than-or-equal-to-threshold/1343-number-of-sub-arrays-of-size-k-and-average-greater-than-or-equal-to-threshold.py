class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        if k <= 0 or len(arr) < k:
            return 0
        c = 0
        ws = sum(arr[:k])
        if ws // k >= threshold:
            c += 1
        for i in range(k, len(arr)):
            ws += arr[i] - arr[i - k]
            if ws // k >= threshold:
                c += 1
        return c

class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        alt = 0
        ans=0
        for i in gain:
            alt += i
            ans = max(ans,alt)
        return ans
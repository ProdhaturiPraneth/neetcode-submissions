class Solution:
    def hammingWeight(self, n: int) -> int:
        one=1
        cnt=0
        for i in range(32):
            cnt+=bool(n & one)
            one=one<<1
        return cnt
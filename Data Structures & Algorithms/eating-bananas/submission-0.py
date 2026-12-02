class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        M=max(piles)
        n=len(piles)
        valid=M
        left=1
        right=M
        while  left<=right:
            mid=right-(right-left)//2
            hours=0
            for i in range(n):
                hours+=(piles[i] + mid - 1) // mid
            if hours<=h:
                    valid=mid
                    right=mid-1
            else:
                    left=mid+1
        return valid
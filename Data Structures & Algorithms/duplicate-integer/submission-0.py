class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashnums=set()
        for n in nums:
            if n in hashnums:
                return True
            hashnums.add(n)    
        return False

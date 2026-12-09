class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        _len = len(nums)
        prefix = [1] * _len
        suffix = [1] * _len
        for index in range(1, _len):
            prefix[index] = prefix[index - 1] * nums[index - 1]
    
        for index in range(_len - 2, -1, -1):
            suffix[index] = suffix[index + 1] * nums[index + 1]
        
        r = []
        for index in range(_len):
            r.append(prefix[index] * suffix[index])
        return r
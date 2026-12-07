class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        _map = dict()

        for n in nums:
            _map[n] = _map.get(n, 0) + 1
        
        buckets = [[] for _ in range(len(nums) + 1)]

        for num, freq in _map.items():
            buckets[freq].append(num)
        
        result = []

        for number in range(len(buckets) - 1, 0, -1):
            for i in buckets[number]:
                result.append(i)
                if len(result) == k:
                    return result


        return result
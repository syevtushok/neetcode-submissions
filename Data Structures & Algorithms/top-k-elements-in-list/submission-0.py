class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        

        _map = dict()

        for n in nums:
            _map[n] = _map.get(n, 0) + 1
        
        return sorted(_map, key=_map.get, reverse=True)[:k]

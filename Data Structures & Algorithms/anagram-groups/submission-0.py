class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = {}

        for w in strs:
            s = sorted(w)
            map.setdefault(str(s),[]).append(w)
        
        return list(map.values())

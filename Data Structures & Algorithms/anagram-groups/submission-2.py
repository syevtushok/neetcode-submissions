class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = {}
        c = [0] * 26
        for w in strs:
            for s in w:
                c[ord(s) - ord('a')] = c[ord(s) - ord('a')] + 1
            map.setdefault(str(c),[]).append(w)
            c = [0] * 26
        
        return list(map.values())

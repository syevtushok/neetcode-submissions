class Solution:

    def encode(self, strs: List[str]) -> str:
        r = ''
        for s in strs:
            r = r + str(len(s)) + '#' + s
        return r

    def decode(self, s: str) -> List[str]:
        print(s)
        r = []
        # 5#hello5#world
        i = 0
        print('i = ', i , ' len ' , len(s))
        while i < len(s):
            next_word_length = int(s[i : s.find('#', i)])
            symbols_in_length = len(str(next_word_length))
            w = s[s.find('#',i)+1:s.find('#',i)-1 + next_word_length + 2]
            r.append(w)
            i += next_word_length  + symbols_in_length + 1
        return r

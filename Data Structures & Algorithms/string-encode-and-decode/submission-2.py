class Solution:

    def encode(self, strs: List[str]) -> str:
        out = ""
        for s in strs:
            out += str(len(s)) + '#' + s
        return out

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        
        out, i = [], 0
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            str_len = int(s[i:j])
            next_str = s[j + 1: j + str_len + 1]
            out.append(next_str)
            i = j + 1 + str_len
        return out

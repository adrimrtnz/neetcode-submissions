class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        out = defaultdict(list)

        for _s in strs:
            count = [0] * 26
            for c in _s:
                count[ord(c) - ord('a')] += 1
            out[tuple(count)].append(_s)
        return list(out.values())
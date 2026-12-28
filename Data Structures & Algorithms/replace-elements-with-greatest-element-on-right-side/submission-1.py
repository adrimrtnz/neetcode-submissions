class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        _max = 0
        n= len(arr)
        out = [0] * n
        out[-1] = -1
        for i in range(n - 1, 0, -1):
            if arr[i] > _max:
                _max = arr[i]
            out[i-1] = _max
        return out
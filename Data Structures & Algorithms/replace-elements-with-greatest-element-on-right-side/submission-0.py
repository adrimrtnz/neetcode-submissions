class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        helper = dict()
        _max = 0
        n= len(arr)
        for i in range(n - 1, 0, -1):
            if arr[i] > _max:
                _max = arr[i]
            helper[i-1] = _max

        out = [0] * n
        out[-1] = -1
        for i in range(n - 1):
            out[i] = helper[i]
        return out
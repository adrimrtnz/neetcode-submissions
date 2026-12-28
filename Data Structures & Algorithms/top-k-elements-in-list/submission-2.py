import heapq
from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        _counts = defaultdict(int)
        for n in nums:
            _counts[n] = _counts.get(n, 0) + 1
        
        heap = []
        for n, c in _counts.items():
            heapq.heappush(heap, (c, n))
            if len(heap) > k:
                heapq.heappop(heap)

        return [h[1] for h in heap]
        
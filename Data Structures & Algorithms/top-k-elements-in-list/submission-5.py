class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Count Freq {} k -> hard
        # Heap (count, val) max heap , pop k times from it

        freq = {}
        for n in nums:
            if n not in freq:
                freq[n] = 0
            freq[n] += 1
        
        maxheap = [(-v, k) for k, v in freq.items()]
        heapq.heapify(maxheap)

        result = []
        for i in range(k):
            key, value = heapq.heappop(maxheap)
            result.append(value)
        return result 
        

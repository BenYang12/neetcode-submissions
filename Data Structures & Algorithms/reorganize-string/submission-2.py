class Solution:
    def reorganizeString(self, s: str) -> str:
        count = Counter(s) # a -> freq(a)
        maxHeap = [[-cnt, char] for char, cnt in count.items()]
        heapq.heapify(maxHeap) # O(n)

        # s = "ccccd"
        # {c: 2} prev = c
        # c -> d -> c


        res = ""
        prev = None # same shape as things in the heap -> [-cnt, char]
        while maxHeap or prev:
            if not maxHeap and prev:
                return ""

            cnt, char = heapq.heappop(maxHeap)
            res += char
            cnt += 1
            

            if prev:
                heapq.heappush(maxHeap, prev)
                prev = None

            if cnt < 0:
                prev = [cnt, char]

        return res





        
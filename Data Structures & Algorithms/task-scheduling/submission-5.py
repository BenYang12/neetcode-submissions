class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # array tasks, integer n -> minimum cycles to complete all tasks


        # always want to run the task that still has most remaining occurrences
        # b/c they're hardest to fit into the schedule
        # keep max-heap of tasks by their remaining count

       

        # initialize time t = 0
        # at each time unit, take the most frequent available task and run it (
        # after running it -> add task into a cooldown queue with ([remaining count], time + n)
        # when a task's cooldown finishes -> push it back into the heap -> so it can be scheduled
        # if the heap is empty, but the q is not -> increment time (can't do anything)

        # TC: O(m) where m = number of tasks
        # SC: O(1) since we have at most 26 different characters

        count = {} # task -> freq(task)
        for task in tasks:
            count[task] = 1 + count.get(task, 0)
        # {A:3, B:2...}


        # build a max-heap where each entry is the "remaining count" of a task 
        maxHeap = [-cnt  for cnt in count.values()]
        heapq.heapify(maxHeap)
        q = deque() # store pairs -> [remaining count, next_available_time]

        time = 0

        while maxHeap or q:
            time += 1

            if maxHeap:
                cnt = 1 + heapq.heappop(maxHeap)
                if cnt < 0:
                    q.append([cnt, time + n])
            
            while q and q[0][1] == time:
                heapq.heappush(maxHeap, q.popleft()[0])
        
        return time



        
            






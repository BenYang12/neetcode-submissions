class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        # use wildcard patterns to group words one char apart
        # for each word, create patterns by replacing each char w/ *
        # Words sharing same pattern are neighbors

        # let n = number of words
        # let m = length of the word
        # TC: O(n * m^2)
        # SC: O(n * m^2)


        if endWord not in wordList:
            return 0

        
        # {pattern: [words]}
        nei = defaultdict(list) 
        wordList.append(beginWord)
        for word in wordList:
            for j in range(len(word)):
                pattern = word[:j] + "*" + word[j + 1: ]
                nei[pattern].append(word)

    
        # RUN Shortest path BFS
        # walks word -> pattern -> neighbors
        visit = set()
        visit.add(beginWord)
        q = deque()
        q.append(beginWord)
        res = 1
        while q:
            for i in range(len(q)):
                word = q.popleft() 
                if word == endWord:
                    return res
                
                # go through all the patterns in word
                for j in range(len(word)):
                    pattern = word[:j] + "*" + word[j + 1:]
                    for neiWord in nei[pattern]:
                        if neiWord not in visit:
                            visit.add(neiWord)
                            q.append(neiWord)
            res += 1
        return 0
        




        
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # create a "key" (freq of each char) for each string
        # create a hashmap, where I map key: list of strs
        hashMap = defaultdict(list) # key (freq of each char): []

        for s in strs:
            key = [0] * 26
            for c in s:
                key[ord(c) - ord("a")] += 1
            hashMap[tuple(key)].append(s)
        
        return list(hashMap.values())

        
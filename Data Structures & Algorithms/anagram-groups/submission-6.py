class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #key: word sorted alphabetically 
        #val: actual word

        hashMap = {}

        for s in strs:
            sortedWord = "".join(sorted(s))

            if sortedWord in hashMap: 
                hashMap[sortedWord].append(s)
            else: 
                hashMap[sortedWord] = [s]

        return list(hashMap.values())

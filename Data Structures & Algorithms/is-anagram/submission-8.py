class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #hashmap -> letter:frequency
        sMap = {} 

        for letter in s:
            sMap[letter] = sMap.get(letter, 0) + 1 
        
        for letter in t: 
            if letter not in sMap: 
                return False 
            
            sMap[letter] -= 1 
            if sMap[letter] == 0: 
                del sMap[letter]
        
        return len(sMap) == 0

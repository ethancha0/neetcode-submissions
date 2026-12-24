class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #hashmap -> letter:frequency
        sMap = {} 

        for letter in s:
            if letter in sMap:
                sMap[letter] += 1 
            else: 
                sMap[letter] = 1 
        
        for letter in t: 
            if letter not in sMap: 
                return False 
            
            sMap[letter] -= 1 
            if sMap[letter] == 0: 
                del sMap[letter]
        
        return len(sMap) == 0

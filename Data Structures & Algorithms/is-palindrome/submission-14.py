class Solution:
    def isPalindrome(self, s: str) -> bool:
        #skip if: space, non-alphanumeric (!, ?, etc.)
        #convert lowercase

        front = 0 
        end = len(s)-1

        while front < end: 
            if not s[front].isalnum() or s[front] == ' ':
                front += 1
                continue
            if not s[end].isalnum() or s[end] == ' ': 
                end -= 1 
                continue
            
            if not s[front].lower() == s[end].lower(): 
                return False
            
            front += 1 
            end -= 1 
        

        return True
        
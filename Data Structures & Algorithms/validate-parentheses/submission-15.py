class Solution:
    def isValid(self, s: str) -> bool:
        validPairs = {
            ')':'(',
            '}':'{',
            ']':'['
        }
        
        stack = []

        #if opening, always append, if closing, check top
        for elem in s: 
            #opening
            if elem not in validPairs:
                stack.append(elem)
            else: 
                if len(stack) > 0 and validPairs[elem] == stack[-1]:
                    stack.pop()
                else: 
                    return False

        return len(stack) == 0
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {
            "(" : ")",
            "[" : "]",
            "{" : "}"
        }

        for c in s:
            if c in pairs:
                stack.append(c)

            else:
                if not stack:
                    return False
                
                top = stack.pop()

                if pairs[top] != c:
                    return False
                    
        return not stack

    
class Solution:

    def encode(self, strs: List[str]) -> str:
        result = []
        
        for s in strs:
            result.append(str(len(s)) + "#")
            result.append(s)
        
        return "".join(result)

    def decode(self, encoded: str) -> List[str]:
        result = []
        i = 0

        while i < len(encoded):
            j = i

            while encoded[j] != "#":
                j += 1

            length = int(encoded[i:j])

            start = j + 1
            end = start + length

            result.append(encoded[start: end])
            i = end
            
        return result

class Solution:

    def encode(self, strs: List[str]) -> str:
        # objective is to encode in "size#string" chars

        if not strs: 
            return ""

        encoded = []
        for s in strs:
            encoded.append(str(len(s)))
            encoded.append("#")
            encoded.append(s)

        return "".join(encoded)


    def decode(self, s: str) -> List[str]:
        if not s:
            return []

        decoded = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            length = int(s[i:j])
            i = j+1
            j = i + length
            decoded.append(s[i:j])
            i=j
        return decoded
        
# time complexity: O(m + n)
# space complexity: O(m + n)
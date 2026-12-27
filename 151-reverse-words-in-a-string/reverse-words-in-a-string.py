class Solution:
    def reverseWords(self, s: str) -> str:
        chars = s.split()
        i=0
        j=len(chars)-1
        while i < j:
            chars[i], chars[j] = chars[j], chars[i]
            i += 1
            j -= 1
        return " ".join(chars)
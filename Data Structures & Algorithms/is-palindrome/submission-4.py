class Solution:
    def isPalindrome(self, s: str) -> bool:
        Nstr=""
        for c in s :
            if c.isalnum():
                Nstr += c.lower()
        return Nstr==Nstr[::-1]

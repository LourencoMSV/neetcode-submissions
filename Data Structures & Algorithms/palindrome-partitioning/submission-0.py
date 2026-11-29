class Solution:

    def isPalindrome(self, s: str, l:int, r:int) -> bool:
        """
        Check if s[i:j+1] is palindrome
        """
        while l<r:
            if s[l]!=s[r]:
                return False
            l+=1
            r-=1
        return True

    def partition(self, s: str) -> List[List[str]]:
        res = []

        part = []

        def backtracking(i):
            if i == len(s):
                res.append(list(part))
                return
            
            for j in range(i,len(s)):
                if self.isPalindrome(s, i, j):
                    part.append(s[i:j+1])
                    backtracking(j+1)
                    part.pop()

        backtracking(0)
        return res


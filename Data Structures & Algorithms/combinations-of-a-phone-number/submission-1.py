class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []

        values = {"2":"abc","3":"def","4":"ghi","5":"jkl","6":"mno","7":"pqrs","8":"tuv","9":"wxyz"}

        def dfs(substring,i):
            if i==len(digits):
                if substring:
                    res.append("".join(substring))
                return

            for k in range(len(values[digits[i]])):
                substring.append(values[digits[i]][k])
                dfs(substring,i+1)
                substring.pop()



        dfs([],0)
        return res


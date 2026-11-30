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
                print(len(values[digits[i]]))
                print(k)
                substring.append(values[digits[i]][k])
                dfs(substring,i+1)
                substring.pop()



        dfs([],0)
        return res


        # values = {"2":["a","b","c"],
        #           "3":["d","e","f"],
        #           "4":["g","h","i"],
        #           "5":["j","k","l"],
        #           "6":["m","n","o"],
        #           "7":["p","q","r","s"],
        #           "8":["t","u","v"],
        #           "9":["w","x","y","z"]}

    #         root
    #     d     e      f
    #  g h i   g h i  g h i
class Solution:
    def isValid(self, s: str) -> bool:

        count = []
        parentheses = {')' : '(', '}' : '{', ']' : '['}

        for pair in s:
            if pair == '(' or pair == '[' or pair == '{':
                count.append(pair)
            elif count == [] or count[-1] != parentheses[pair]:
                return False
            else:
                count.pop(-1)

        if count != []:
            return False
        else:
            return True
        
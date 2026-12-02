import operator 
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ops = {
            "+": operator.add,
            "-": operator.sub,
            "*": operator.mul,
            "/": lambda a, b: int(a/b)
        }
        s = []
        for t in tokens:
            if t in ops:
                b = s.pop()
                a = s.pop()
                s.append(ops[t](a, b))
            else:
                s.append(int(t))
        return s[0]
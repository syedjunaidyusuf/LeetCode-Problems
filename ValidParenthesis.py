class Solution:
    def isValid(self, s: str) -> bool:
        bracketStack = []
        if (s.count("{") != s.count("}") 
            or s.count("[") != s.count("]")
            or s.count("(") != s.count(")")):
            return False

        for bracket in s:

            if bracket == "{" or bracket == "[" or bracket == "(":
                bracketStack.append(bracket)
            else:
                if len(bracketStack) == 0:
                    return False
            if bracket == ")":
                top = bracketStack.pop()
                if top != "(":
                    return False
            elif bracket == "]":
                top = bracketStack.pop()
                if top != "[":
                    return False
            elif bracket == "}":
                top = bracketStack.pop()
                if top != "{":
                    return False
        return True
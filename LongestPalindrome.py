class Solution:
    def longestPalindrome(self, s: str) -> str:
        longest = ""
        for lengthCheck in range(1, len(s)+1):
            for startIndexChecking in range(0, (len(s) - lengthCheck + 1)):
                testString = s[startIndexChecking:(startIndexChecking+lengthCheck)]
                reverse = testString[::-1]
                if testString == reverse:
                    if len(testString) > len(longest):
                        longest =  testString
        return longest
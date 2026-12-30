class Solution:
    def isStrictlyPalindromic(self, n: int) -> bool:
       
        for i in range (2,n-1):
            temp = n
            result =  []

            while temp > 0:
                result.append( temp % i)
                temp = temp // i

            if result != result[::-1]:
                return False

        return True


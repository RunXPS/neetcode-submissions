class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        return str(int(num1) * int(num2))

        # 48=0 ==> 57=9
        num1_int = 0
        num2_int = 0
        
        # Transform num1: O(m)
        for digit in num1:
            num1_int = (num1_int * 10) + (ord(digit) - 48)

        # Transform num2: O(n)
        for digit in num2:
            num2_int = (num2_int * 10) + (ord(digit) - 48)
        
        output_int = num1_int * num2_int

        # output = ""

        # while output_int > 0:
        #     chr
        return str(output_int)
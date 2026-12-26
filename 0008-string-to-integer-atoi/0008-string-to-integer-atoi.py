class Solution:
    def myAtoi(self, s: str) -> int:

        i = 0
        n = len(s)

        # Step 1: Skip spaces
        while i < n and s[i] == ' ':
            i += 1

        # Step 2: Check sign
        sign = 1

        if i < n and s[i] == '-':
            sign = -1
            i += 1

        elif i < n and s[i] == '+':
            i += 1

        # Step 3: Convert digits
        num = 0

        while i < n and s[i].isdigit():

            digit = int(s[i])

            num = num * 10 + digit

            i += 1

        # Step 4: Apply sign
        num = num * sign

        # Step 5: Handle overflow
        num = max(-2**31, min(num, 2**31 - 1))

        return num
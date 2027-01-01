# 412. Fizz Buzz | Easy | 2027-01-01
# Time complexity: O(n)
# Space complexity: O(n)
# Approach: Build the output by checking each number for divisibility by three and five.

class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        answer = []
        for i in range(1, n + 1):
            if i % 3 == 0 and i % 5 == 0:
                answer.append("FizzBuzz")
            elif i % 3 == 0:
                answer.append("Fizz")
            elif i % 5 == 0:
                answer.append("Buzz")
            else:
                answer.append(str(i))
        return answer

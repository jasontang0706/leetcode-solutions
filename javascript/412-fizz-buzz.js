// 412. Fizz Buzz | Easy | 2027-01-01
// Time complexity: O(n)
// Space complexity: O(n)
// Approach: Build the output sequence by testing divisibility by three and five.

/**
 * @param {number} n
 * @return {string[]}
 */
var fizzBuzz = function(n) {
    let answer = [];
    for (let i = 1; i <= n; i++) {
        if (i % 5 === 0 && i % 3 === 0) {
            answer.push("FizzBuzz");
        } else if (i % 3 === 0) {
            answer.push("Fizz");
        } else if (i % 5 === 0) {
            answer.push("Buzz");
        } else {
            answer.push(String(i));
        }
    }
    return answer;
};

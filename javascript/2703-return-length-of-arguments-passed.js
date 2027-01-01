// . Return Length of Arguments Passed | Easy | 2025-12-01
// Time complexity: O(n)
// Space complexity: O(1) excluding arguments
// Approach: Count the arguments by incrementing a variable once per argument.

/**
 * @return {number}
 */
var argumentsLength = function(...args) {
    var r = 0;
    for (let i = 0; i < args.length; i++) {
        r += 1;
    }
    return r;
};

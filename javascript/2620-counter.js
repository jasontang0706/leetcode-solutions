// 2620. Counter | Easy | 2025-11-05
// Time complexity: O(1)
// Space complexity: O(1)
// Approach: Return a closure that yields the current value and increments it.

/**
 * @param {number} n
 * @return {Function} counter
 */
var createCounter = function(n) {
    return function() {
        return n++;
    };
};

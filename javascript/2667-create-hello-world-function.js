// 2667. Create Hello World Function | Easy | 2025-11-05
// Time complexity: O(1)
// Space complexity: O(1)
// Approach: Return a function that always returns the greeting.

/**
 * @return {Function}
 */
var createHelloWorld = function() {
    return function(...args) {
        return 'Hello World';
    };
};

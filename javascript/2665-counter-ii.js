// 2665. Counter II | Easy | 2025-11-13
// Time complexity: O(1)
// Space complexity: O(1)
// Approach: Keep a mutable counter in a closure and expose increment, decrement, and reset methods.

/**
 * @param {integer} init
 * @return { increment: Function, decrement: Function, reset: Function }
 */
var createCounter = function(init) {
    let current = init;
    const startingPoint = init;
    return {
        increment: function increment() {
            current += 1;
            return current;
        },
        decrement: function decrement() {
            current -= 1;
            return current;
        },
        reset: function reset() {
            current = startingPoint;
            return current;
        }
    };
};

// 2704. To Be Or Not To Be | Easy | 2025-11-05
// Time complexity: O(1)
// Space complexity: O(1)
// Approach: Return assertion methods that compare values with strict equality and throw on failure.

/**
 * @param {string} val
 * @return {Object}
 */
var expect = function(val) {
    return {
        toBe: function(val2) {
            if (val === val2) {
                return true;
            } else {
                throw "Not Equal";
            }
        },
        notToBe: function(val2) {
            if (val === val2) {
                throw "Equal";
            } else {
                return true;
            }
        }
    };
};

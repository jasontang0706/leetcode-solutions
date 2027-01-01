// . Is Object Empty | Easy | 2025-10-12
// Time complexity: O(n)
// Space complexity: O(n)
// Approach: Check an array’s length or count an object’s enumerable own keys.

/**
 * @param {Object|Array} obj
 * @return {boolean}
 */
var isEmpty = function(obj) {
    if (Array.isArray(obj)) {
        return obj.length === 0;
    } else {
        return Object.keys(obj).length === 0;
    }
};

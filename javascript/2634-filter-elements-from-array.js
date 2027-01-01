// . Filter Elements from Array | Easy | 2025-11-30
// Time complexity: O(n) plus predicate cost
// Space complexity: O(n)
// Approach: Append each element for which the supplied predicate returns a truthy value.

/**
 * @param {number[]} arr
 * @param {Function} fn
 * @return {number[]}
 */
var filter = function(arr, fn) {
    var returnArray = [];
    for (let i = 0; i < arr.length; i++) {
        if (fn(arr[i], i)) {
            returnArray.push(arr[i]);
        }
    }
    return returnArray;
};

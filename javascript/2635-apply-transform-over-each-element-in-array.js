// . Apply Transform Over Each Element in Array | Easy | 2025-11-29
// Time complexity: O(n) plus callback cost
// Space complexity: O(n)
// Approach: Apply the supplied function to each element and collect the results.

/**
 * @param {number[]} arr
 * @param {Function} fn
 * @return {number[]}
 */
var map = function(arr, fn) {
    const returnArray = [];
    for (let i = 0; i < arr.length; i++) {
        returnArray.push(fn(arr[i], i));
    }
    return returnArray;
};

// . Generate Fibonacci Sequence | Easy | 2025-11-25
// Time complexity: O(1) per yield (unit-cost arithmetic)
// Space complexity: O(1) (unit-cost arithmetic)
// Approach: Yield zero and one, then repeatedly yield the sum of the previous two values.

/**
 * @return {Generator<number>}
 */
var fibGenerator = function*() {
    var value1 = 0;
    var value2 = 1;
    yield value1;
    yield value2;
    while (true) {
        var returnValue = value1 + value2;
        value1 = value2;
        value2 = returnValue;
        yield returnValue;
    }
};

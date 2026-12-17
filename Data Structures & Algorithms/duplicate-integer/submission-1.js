class Solution {
    /**
     * @param {number[]} nums
     * @return {boolean}
     */
    hasDuplicate(nums) {
        let keeper = new Set();
        for (const num of nums) {
            if (keeper.has(num)) {
                return true;
            } else {
                keeper.add(num);
            }
        }
        return false;
    }
}

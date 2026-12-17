class Solution {
    /**
     * @param {number[]} nums
     * @return {boolean}
     */
    hasDuplicate(nums) {
        let keeper = {};
        for (let i=0; i< nums.length; i++) {
            const num = nums[i];
            if (keeper[num] === 1) {
                return true;
            } else {
                keeper[num] = 1;
            }
        }
        return false;
    }
}

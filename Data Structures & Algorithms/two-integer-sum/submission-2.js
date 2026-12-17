class Solution {
    /**
     * @param {number[]} nums
     * @param {number} target
     * @return {number[]}
     */
    twoSum(nums, target) {
        let hash = {};
        for (let i = 0; i < nums.length; i++) {
            const diff = target - nums[i];
            if (hash[diff] && i !== hash[diff]) {
                return [hash[diff], i]
            } else {
                for (let j = i+1; j< nums.length; j++) {
                    if (nums[j] === diff && j !== i) {
                        return [i, j]
                    } else {
                        hash[nums[j]] = j;
                    }
                }
            }
            hash[nums[i]] = i;
        }
    }
}
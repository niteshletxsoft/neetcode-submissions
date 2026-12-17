class Solution {
    /**
     * @param {string} s
     * @param {string} t
     * @return {boolean}
     */
    isAnagram(s, t) {
        if (s.length !== t.length) {
            return false;
        }
        const hash1 = {};
        for (const l of s) {
            if (hash1[l]) {
                hash1[l] +=1
            } else {
                hash1[l] = 1;
            }
        }
        for (const l of t) {
            if (hash1[l]) {
                hash1[l] -=1;
            } else {
                return false;
            }
        }
        return true;

    }
}

/**
 * @param {number[]} nums
 * @return {number}
 */
var removeDuplicates = function(nums) {
    let fast=0;
    let slow=0;
    let count =0; // come back to this

    while(fast < nums.length) {
        if(fast!= 0 && nums[fast] === nums[fast-1]) {
            count++;
        } else {
            count =1; // reset
        }

        if(count > 2) {
            // reached the limit of the occurence to 2
            // dont move slow
            // skip this element
        }  else {
            nums[slow] = nums[fast]
            slow++;
        }
        // increment fast irrespective since it is for navigatig through elements
        fast++
    }
    return slow;
};
class Solution:
    def sortArrayByParity(self, nums):
        n=len(nums)
        l=0
        r=0
        while r<n:
            if nums[r]%2==1:
                r+=1
            else:
                nums[l],nums[r]=nums[r],nums[l]
                r+=1
                l+=1
        return nums
a=Solution()
print(a.sortArrayByParity([3, 1, 2, 4]))
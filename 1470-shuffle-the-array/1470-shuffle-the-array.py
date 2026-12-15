class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        i=0
        k=n
        ans=[]
        while i<n:
            ans.append(nums[i])
            ans.append(nums[k])
            i+=1
            k+=1
        return ans

class Solution(object):
    def reverse(self, arr, s, l):
        while s < l:
            arr[s], arr[l] = arr[l], arr[s]
            s += 1
            l -= 1

    def rotate(self, nums, k):
        n = len(nums)

        if n == 0:
            return nums

        k = k % n

        self.reverse(nums, 0, n - 1)
        self.reverse(nums, 0, k - 1)
        self.reverse(nums, k, n - 1)

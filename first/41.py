"""
Docstring for 面试遇到的.01.baidu-hard
题目：41. 缺失的第一个正数
给你一个未排序的整数数组 nums ，请你找出其中没有出现的最小的正整数。

请你实现时间复杂度为 O(n) 并且只使用常数级别额外空间的解决方案。
 

示例 1：

输入：nums = [1,2,0]
输出：3
解释：范围 [1,2] 中的数字都在数组中。
示例 2：

输入：nums = [3,4,-1,1]
输出：2
解释：1 在数组中，但 2 没有。
示例 3：

输入：nums = [7,8,9,11,12]
输出：1
解释：最小的正数 1 没有出现。
"""

# 原地哈希，让数字 i 出现在下标 i-1 处

# 步骤1. 遍历数组，如果数字在i 在 1 到 n 之间，就把它放到下标 i-1 处
# 步骤2. 交换完成后，再次遍历数组。第一个满足 nums[i] != i + 1 的位置 i，就是缺失的第一个正数，返回 i + 1

# 如果 所有位置都满足 nums[i] == i + 1，则缺失的第一个正数是 n + 1

def firstMissingPositive(nums):
    n = len(nums)
    
    for i in range(n):
        while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
            # 交换 nums[i] 和 nums[nums[i] - 1]
            correct_index = nums[i] - 1
            nums[i], nums[correct_index] = nums[correct_index], nums[i]
    
    for i in range(n):
        if nums[i] != i + 1:
            return i + 1
    
    return n + 1



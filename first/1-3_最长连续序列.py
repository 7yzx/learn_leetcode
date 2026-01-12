"""
Docstring for first.1-3_最长连续序列
给定一个未排序的整数数组 nums ，找出数字连续的最长序列（不要求序列元素在原数组中连续）的长度。

请你设计并实现时间复杂度为 O(n) 的算法解决此问题。

 

示例 1：

输入：nums = [100,4,200,1,3,2]
输出：4
解释：最长数字连续序列是 [1, 2, 3, 4]。它的长度为 4。
示例 2：

输入：nums = [0,3,7,2,5,8,4,6,0,1]
输出：9
示例 3：

输入：nums = [1,0,1,2]
输出：3
"""
# 核心思路：找序列的“起点”
# 在这道题中，最直观的暴力法是遍历每个数 x，然后看 x+1, x+2... 在不在。但这样会导致大量重复计算。
# 高效的策略是： 我们只从一个连续序列的最小数字（起点）开始向后计数。

# 如何判断数字 num 是不是起点？

# 只要看 num - 1 是否在数组中。如果 num - 1 不在，说明 num 就是一个潜在序列的开头。
from typing import List
def LongestConsecutive(nums: List[int]) -> int:
    # 1. 数组转set 实现 O(1) 查找
    num_set = set(nums)
    max_length = 0
    
    # 2. 遍历集合中每一个数字
    for num in num_set:
        # 3. 如果nums 是一个序列的起点，才开始
        # 如果num-1 在集合中，说明 num 不是起点，跳过
        if num - 1 not in num_set:
            current_num = num
            current_length = 1
            # 4. 只要下一个数在集合中，就继续
            while current_num + 1 in num_set:
                current_num += 1
                current_length += 1
            
            # 5. 更新最大长度
            max_length = max(max_length, current_length)
            
    return max_length

print(LongestConsecutive([100,4,200,1,3,2]))  # 输出: 4
print(LongestConsecutive([0,3,7,2,5,8,4,6,0,1]))  # 输出: 9
print(LongestConsecutive([1,0,1,2]))  # 输出: 3


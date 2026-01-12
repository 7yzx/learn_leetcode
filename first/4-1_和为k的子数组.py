"""
给你一个整数数组 nums 和一个整数 k ，请你统计并返回 该数组中和为 k 的子数组的个数 。

子数组是数组中元素的连续非空序列。

 

示例 1：

输入：nums = [1,1,1], k = 2
输出：2
示例 2：

输入：nums = [1,2,3], k = 3
输出：2

"""

# 虽然题目看起来可以用“滑动窗口”，但要注意：滑动窗口通常只能处理数组全为正数的情况。如果数组中包含负数，窗口的和就不再具有单调性（右移窗口和不一定增加），因此最通用的 $O(n)$ 解法是利用前缀和。

# 1. P[i]为数组 第0个到i 个元素的和  sum(j, i) =P[i] - P[j-1]

# 2. sum(j, i) = k  => P[i] - P[j-1] = k  => P[j-1] = P[i] - k

# 3. 哈希表优化：
# 当我们遍历到位置 i 时，我们已经知道了当前的前缀和 P[i]。我们只需要知道：在 i 之前，有多少个位置的前缀和等于 P[i] - k？
# 我们可以用一个哈希表来记录每个前缀和出现的次数。

import collections
from typing import List

def SubArraySum(nums: List[int], k: int) -> int:
    count = 0
    curr_sum = 0
    # prefix_sums 记录前缀和及其出现的次数
    prefix_sums = {0: 1}
    
    for num in nums:
        curr_sum += num
        
        target = curr_sum - k
        if target in prefix_sums:
            count += prefix_sums[target]
        
        prefix_sums[curr_sum] = prefix_sums.get(curr_sum, 0) + 1
    
    return count

print(SubArraySum([1,1,1], 2))  # 输出: 2

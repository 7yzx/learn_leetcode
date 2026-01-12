"""
给定 n 个非负整数表示每个宽度为 1 的柱子的高度图，计算按此排列的柱子，下雨之后能接多少雨水。

 

示例 1：



输入：height = [0,1,0,2,1,0,1,3,2,1,2,1]
输出：6
解释：上面是由数组 [0,1,0,2,1,0,1,3,2,1,2,1] 表示的高度图，在这种情况下，可以接 6 个单位的雨水（蓝色部分表示雨水）。 
示例 2：

输入：height = [4,2,0,3,2,5]
输出：9
 
"""
# 核心思路：木桶效应与左右边界
# 每一个位置 i 能接多少水，取决于它 左边最高的柱子 和 右边最高的柱子。
# 公式：该位置的水量 = min(左边最高, 右边最高) - 当前高度。

from typing import List
def trap(height: List[int]) -> int:
    if not height: return 0
    
    n = len(height)
    left, right = 0, n - 1
    left_max, right_max = 0, 0
    res = 0
    
    while left < right:
        left_max = max(left_max, height[left])
        right_max = max(right_max, height[right])
        
        if left_max < right_max:
            # left is smaller 
            res += left_max - height[left]
            left += 1
        else:
            res += right_max - height[right]
            right -= 1
    
    return res

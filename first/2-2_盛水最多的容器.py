"""
给定一个长度为 n 的整数数组 height 。有 n 条垂线，第 i 条线的两个端点是 (i, 0) 和 (i, height[i]) 。

找出其中的两条线，使得它们与 x 轴共同构成的容器可以容纳最多的水。

返回容器可以储存的最大水量。

说明：你不能倾斜容器。

 

示例 1：



输入：[1,8,6,2,5,4,8,3,7]
输出：49 
解释：图中垂直线代表输入数组 [1,8,6,2,5,4,8,3,7]。在此情况下，容器能够容纳水（表示为蓝色部分）的最大值为 49。
示例 2：

输入：height = [1,1]
输出：1
"""
# 双指针法
# 双指针向中间收缩， 
# 水的容量由
# 1. 两条线中较短的那条决定
# 2. 两条线之间的距离决定

from typing import List
def MaxArea(height: List[int]) -> int:
    # 1. 初始化双指针和最大面积
    left, right = 0, len(height) - 1
    max_area = 0
    
    # 2. 双指针向中间收缩
    while left < right:
        # 3. width 是两指针之间的距离
        width = right - left
        # 4. height 是两指针中较短的那条线的高度
        current_height = min(height[left], height[right])
        max_area = max(max_area, width * current_height)
        
        # 5. 谁短移动谁
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1 
    
    return max_area

print(MaxArea([1,8,6,2,5,4,8,3,7]))


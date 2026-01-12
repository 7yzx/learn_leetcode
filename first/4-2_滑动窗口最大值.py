"""
Docstring for first.4-2_滑动窗口最大值
给你一个整数数组 nums，有一个大小为 k 的滑动窗口从数组的最左侧移动到数组的最右侧。你只可以看到在滑动窗口内的 k 个数字。滑动窗口每次只向右移动一位。

返回 滑动窗口中的最大值 。

 

示例 1：

输入：nums = [1,3,-1,-3,5,3,6,7], k = 3
输出：[3,3,5,5,6,7]
解释：
滑动窗口的位置                最大值
---------------               -----
[1  3  -1] -3  5  3  6  7       3
 1 [3  -1  -3] 5  3  6  7       3
 1  3 [-1  -3  5] 3  6  7       5
 1  3  -1 [-3  5  3] 6  7       5
 1  3  -1  -3 [5  3  6] 7       6
 1  3  -1  -3  5 [3  6  7]      7
示例 2：

输入：nums = [1], k = 1
输出：[1]

"""
from collections import deque

def MaxSlidingWindow(nums, k):
    q = deque()
    res = []
    
    for i, x in enumerate(nums):
        # 1. 如果当前的x大于等于队尾的元素对应的值，那么队尾永远不可能是最大值，弹出队尾
        while q and nums[q[-1]] <= x:
            q.pop()
        # 2. 将当前元素的索引入队
        q.append(i)

        # 3. 
        # [i-k+1, i] 当前窗口
        if q[0] == i-k:
            q.popleft()
        if i >= k-1:
            res.append(nums[q[0]])
    return res





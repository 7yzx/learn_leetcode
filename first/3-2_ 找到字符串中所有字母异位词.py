"""
给定两个字符串 s 和 p，找到 s 中所有 p 的 异位词 的子串，返回这些子串的起始索引。不考虑答案输出的顺序。


示例 1:

输入: s = "cbaebabacd", p = "abc"
输出: [0,6]
解释:
起始索引等于 0 的子串是 "cba", 它是 "abc" 的异位词。
起始索引等于 6 的子串是 "bac", 它是 "abc" 的异位词。
 示例 2:

输入: s = "abab", p = "ab"
输出: [0,1,2]
解释:
起始索引等于 0 的子串是 "ab", 它是 "ab" 的异位词。
起始索引等于 1 的子串是 "ba", 它是 "ab" 的异位词。
起始索引等于 2 的子串是 "ab", 它是 "ab" 的异位词。
 

"""
"""
实际上就是在 s 中找一个长度固定为 len(p) 的窗口，使得窗口内字符出现的频率与 p 完全一致。
1. 初始化计数器：使用两个长度为 26 的数组（或字典）分别记录字符串 p 的字符频次和当前窗口 s[left:right+1] 的字符频次。

2. 维护窗口：窗口的宽度始终保持为 len(p)。

3. 滑动过程：
    - 当窗口向右移动一位时，加入一个新字符，移出一个旧字符。
    - 每次移动后，对比两个计数器是否相等。如果相等，说明当前窗口是一个异位词，记录下左边界的索引。
"""
from typing import List
def findAnagrams(s: str, p: str) -> List[int]:
    s_len, p_len = len(s), len(p)
    if s_len < p_len:
        return []
    
    res = []
    # 使用长度为 26 的数组记录字符出现频次 (对应 a-z)
    p_count = [0]* 26
    s_count = [0]* 26
    
    # 1. 先统计 p 的字符频次和 s 中第一个窗口的字符频次
    for i in range(p_len):
        p_count[ord(p[i]) - ord('a')] += 1
        s_count[ord(s[i]) - ord('a')] += 1
    
    # 2. 如果第一个匹配
    if s_count == p_count:
        res.append(0)

    # 3. 滑动窗口
    for i in range(p_len, s_len):
        s_count[ord(s[i]) - ord('a')] += 1  # 新字符入窗口
        # 出一个：窗口最左边的旧字符移除scount
        # i - p_len 是窗口最左边字符的索引
        s_count[ord(s[i - p_len]) - ord('a')] -= 1
        
        if s_count == p_count:
            res.append(i - p_len + 1)
    
    return res

s = "cbaebabacd"
p = "abc"
print(findAnagrams(s, p))  # 输出: [0, 6]


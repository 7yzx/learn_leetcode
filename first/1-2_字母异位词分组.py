"""
给你一个字符串数组，请你将 字母异位词 组合在一起。可以按任意顺序返回结果列表。

 

示例 1:

输入: strs = ["eat", "tea", "tan", "ate", "nat", "bat"]

输出: [["bat"],["nat","tan"],["ate","eat","tea"]]

解释：

在 strs 中没有字符串可以通过重新排列来形成 "bat"。
字符串 "nat" 和 "tan" 是字母异位词，因为它们可以重新排列以形成彼此。
字符串 "ate" ，"eat" 和 "tea" 是字母异位词，因为它们可以重新排列以形成彼此。
示例 2:

输入: strs = [""]

输出: [[""]]

示例 3:

输入: strs = ["a"]

输出: [["a"]]
"""
import collections

def groupAnagrams(strs):
    # key: 排序后的字符串
    # value: 原字符串列表
    ans = collections.defaultdict(list)
    
    for s in strs:
        # 1. 将字符串 s 进行排序。sorted("eat") 会得到 ['a', 'e', 't']
        # 2. 因为字典的 Key 必须是不可变对象，而列表是可变的，
        #    所以我们要用 "".join() 把它拼回字符串，或者转成元组 tuple
        key = "".join(sorted(s))
        # 3. 将原字符串 s 添加到对应的列表中
        ans[key].append(s)
    
    return list(ans.values())

print(groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))        

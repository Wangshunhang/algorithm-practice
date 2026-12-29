"""
题号:3
题目:无重复字符的最长子串
难度:Medium
考点:滑动窗口
链接:https://leetcode.cn/problems/longest-substring-without-repeating-characters/

返回不含重复字符的最长子串的长度。

Constraints: 0 <= len(s) <= 5*10^4,可为任意 ASCII。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def length_of_longest_substring(s: str) -> int:
    hashmap = {}
    # left：窗口左边界,每轮 right 向右走，窗口始终表示以 right 结尾的候选子串
    left = 0
    ans = 0
    for right in range(len(s)) :
        ch = s[right]
        hashmap[ch] = hashmap.get(ch,0) + 1
        # 当前字符出现两次，就必须删到只剩一次
        while hashmap[ch] > 1 :
            out = s[left] 
            hashmap[out] -= 1 
            left += 1
        ans = max(ans,right - left + 1 ) #保留最大窗口宽度
    return ans
        
def length_of_longest_substring(s: str) -> int:
    last = {}  #这里记录的是{字符：下标}键值对
    left = 0
    ans = 0

    for right in range(len(s)):
        ch = s[right]

        # 出现过，而且旧位置还在当前窗口内
        if ch in last and last[ch] >= left:
            left = last[ch] + 1

        last[ch] = right
        ans = max(ans, right - left + 1)

    return ans

# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert length_of_longest_substring('abcabcbb') == 3
    assert length_of_longest_substring('bbbbb') == 1
    assert length_of_longest_substring('pwwkew') == 3
    assert length_of_longest_substring('') == 0          # 空串
    assert length_of_longest_substring(' ') == 1
    assert length_of_longest_substring('dvdf') == 3
    # assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")

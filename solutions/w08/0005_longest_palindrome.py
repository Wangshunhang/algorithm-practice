"""
题号:5
题目:最长回文子串
难度:Medium
考点:DP / 中心扩展
链接:https://leetcode.cn/problems/longest-palindromic-substring/

返回最长回文子串。

Constraints: 1 <= len(s) <= 1000。

两种解法:区间 DP(dp[i][j]) 或中心扩展(O(n^2) 但常数小)。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def longest_palindrome(s: str) -> str:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert longest_palindrome('babad') in ('bab', 'aba')
    assert longest_palindrome('cbbd') == 'bb'
    assert longest_palindrome('a') == 'a'
    assert longest_palindrome('ab') in ('a', 'b')
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")

"""
题号:1143
题目:最长公共子序列
难度:Medium
考点:二维 DP
链接:https://leetcode.cn/problems/longest-common-subsequence/

返回两个字符串的最长公共子序列长度。

Constraints: 1 <= len <= 1000。

二维 DP:相等则 dp[i][j] = dp[i-1][j-1]+1,否则取 max(上, 左)。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def longest_common_subsequence(text1: str, text2: str) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert longest_common_subsequence('abcde', 'ace') == 3
    assert longest_common_subsequence('abc', 'abc') == 3
    assert longest_common_subsequence('abc', 'def') == 0
    assert longest_common_subsequence('a', 'a') == 1
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")

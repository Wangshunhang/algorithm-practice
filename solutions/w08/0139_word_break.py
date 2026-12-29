"""
题号:139
题目:单词拆分
难度:Medium
考点:字符串 DP
链接:https://leetcode.cn/problems/word-break/

判断 s 能否由 word_dict 中单词拼接而成(可重复用)。

Constraints: 1 <= len(s) <= 300。

dp[i] 表示 s[:i] 能否拆分;枚举所有切分点 j。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def word_break(s: str, word_dict: list[str]) -> bool:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert word_break('leetcode', ['leet','code']) is True
    assert word_break('applepenapple', ['apple','pen']) is True
    assert word_break('catsandog', ['cats','dog','sand','and','cat']) is False
    assert word_break('a', ['a']) is True
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")

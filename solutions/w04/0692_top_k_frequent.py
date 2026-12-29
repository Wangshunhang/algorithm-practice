"""
题号:692
题目:前 K 个高频单词
难度:Medium
考点:堆 + 排序
链接:https://leetcode.cn/problems/top-k-frequent-words/

返回频率前 k 高的单词;频率相同按字典序。

Constraints: 1 <= len(words) <= 500, 1 <= k <= 不同单词数,小写字母。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def top_k_frequent(words: list[str], k: int) -> list[str]:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert top_k_frequent(['i','love','leetcode','i','love','coding'], 2) == ['i','love']
    assert top_k_frequent(['the','day','is','sunny','the','the','the','sunny','is','is'], 4) == ['the','is','sunny','day']
    assert top_k_frequent(['a'], 1) == ['a']
    assert top_k_frequent(['a','b','c'], 2) == ['a','b']   # 频率相同按字典序
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")

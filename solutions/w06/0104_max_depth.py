"""
题号:104
题目:二叉树的最大深度
难度:Easy
考点:DFS
链接:https://leetcode.cn/problems/maximum-depth-of-binary-tree/

返回二叉树最大深度。

Constraints: 0 <= 节点数 <= 10^4。

Py3.15 无内置 TreeNode,本地测试时自己用类模拟,或者只在 LeetCode 上提交。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def max_depth(root):
    """root: TreeNode | None,见下方 ListNode/TreeNode 说明"""
    pass  # TODO: 实现


# ---------- 边界用例 ----------
if __name__ == "__main__":
    # assert max_depth(None) == 0          # 空树
    # LeetCode 上提交时使用其定义的 TreeNode，本地可自己造 SimpleNode 类测试
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")

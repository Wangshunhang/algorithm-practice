"""
题号:102
题目:二叉树的层序遍历
难度:Medium
考点:BFS 模板
链接:https://leetcode.cn/problems/binary-tree-level-order-traversal/

返回按层分组的节点值。

Constraints: 0 <= 节点数 <= 2000。

BFS 模板:collections.deque,popleft,记录当前层长度。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def level_order(root) -> list[list[int]]:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    # assert level_order(None) == []        # 空树
    # 完整测试见 LeetCode
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")

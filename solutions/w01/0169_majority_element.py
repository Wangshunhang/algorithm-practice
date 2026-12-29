"""
题号:169
题目:多数元素
难度:Easy
考点:哈希 / 摩尔投票
链接:https://leetcode.cn/problems/majority-element/

返回出现次数超过 len(nums)/2 的元素(题目保证存在)。

Constraints: 1 <= len(nums) <= 5*10^4, 元素可正可负。

进阶:O(n) 时间 O(1) 空间(摩尔投票)。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def majority_element(nums: list[int]) -> int:
    if not nums :
        return None
    # # 1:哈希表
    # hashmap = dict()
    # for n in nums:
    #         hashmap[n] = hashmap.get(n,0) + 1
    # for k,v in hashmap.items():
    #     if v > len(nums)/2 :
    #         return k
    # 2: 摩尔投票
    candidate = 0
    counts = 0
    for n in nums:
        if counts == 0 :
            candidate = n
        if candidate == n :
            counts += 1
        else :
            counts -= 1
    return candidate
            

# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert majority_element([3, 2, 3]) == 3
    assert majority_element([2, 2, 1, 1, 1, 2, 2]) == 2
    assert majority_element([1]) == 1            # 单元素
    assert majority_element([-1, -1, 2]) == -1   # 负数
    # assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")

# moore 投票
# 核心前提
# 这道题保证一定有一个元素数量严格大于数组长度的一半（半数以上），摩尔投票就是利用这个特殊条件做到 O (n) 时间、O (1) 额外空间。
# 两个变量：
# candidate：当前候选的多数元素
# count：候选的 “票数”
# 投票规则：
# 当 count == 0：没有人持票，把当前遍历到的数字选为新候选人，票数置 1
# 如果当前数字 和候选人相等：票数 count += 1（同阵营，加票）
# 如果不等：票数 count -= 1（两个不同元素互相抵消，一票抵一票）
# 原理通俗版
# 把每个数字当成选手。不一样的两个选手碰到一起，直接两两抵消、一起退场。
# 因为目标元素数量超过一半：就算一直被抵消，最后一定还有剩，留下来的就是它。
# 举例子：[2,2,1,1,2]
# n=2，count=0 → candidate=2，count=1
# n=2，相等 → count=2
# n=1，不等 → count=1
# n=1，不等 → count=0
# n=2，count=0 → candidate=2，count=1
# 最后返回 candidate = 2 ✔
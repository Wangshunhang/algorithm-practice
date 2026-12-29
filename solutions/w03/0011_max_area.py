"""
题号:11
题目:盛最多水的容器
难度:Medium
考点:对撞双指针
链接:https://leetcode.cn/problems/container-with-most-water/

给定高度数组,选两条线,返回能装的最大水量。

Constraints: 2 <= len(height) <= 10^5, 0 <= height[i] <= 10^4。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def max_area(height: list[int]) -> int:
    left = 0
    right = len(height)-1
    sq = 0
    while left != right : #用while left < right : 更清晰
        #每一步先计算面积,每一次循环记录最大面积值sq
        sq = max(sq,min(height[left],height[right]) * (right-left))        
        #左右指针选择矮的那个移动一位，这样矮的移动一位可能遇到更长的，这样长度变小的情况下，高度变大，面积会更大。而如果选择长的移动，首先高度就是min()不变，然后长度缩小。面积不可能变大
        #换句话说就是从最外侧开始计算水量。若左边更矮，当前组合受左线限制，右指针再怎么向内移动也无法超过当前水量，因此移动左指针寻找更高的线；右边更矮则移动右指针。每次都保留当前最大值，直到两指针相遇
        if height[left] < height[right] :#移动矮的那个
            left += 1
        else: #相等的话随便移动一个都行，这里为了简单选择移动右指针
            right -=1        
    return sq
# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert max_area([1, 1]) == 1
    assert max_area([4, 3, 2, 1, 4]) == 16
    assert max_area([1, 2]) == 1
    # assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")

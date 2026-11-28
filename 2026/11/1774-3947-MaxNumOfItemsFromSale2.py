"""
Leetcode
2026-11-29
3947. Maximum Number of Items From Sale II
Medium
Topics
premium lock iconCompanies
Hint

You are given a 2D integer array items, where items[i] = [factori, pricei] represents the ith item. You are also given an integer budget.

There are unlimited copies of each item available for purchase. You may buy any number of copies of any items such that the total cost of the purchased copies is at most budget.

After buying items, you may receive free copies according to the following rules:

    Each purchased copy of item i can give you at most one free copy of another item j.
    The free item must satisfy i != j and factori divides factorj.
    For each ordered pair (i, j), you can receive a free copy of item j from purchases of item i at most once, regardless of how many copies of item i you buy.
    The same item j can be received multiple times for free if it is received from purchases of different item types.

Return the maximum total number of item copies you can obtain, including both purchased copies and free copies, while spending at most budget on purchased items.

 

Example 1:

Input: items = [[1,6],[2,4],[3,5]], budget = 19

Output: 5

Explanation:

    You can buy 2 copies of item 0 and 1 copy of item 1 for a total cost of 2 * 6 + 4 = 16, which is not greater than budget = 19.
    One purchased copy of item 0 gives 1 free copy of item 1, because factor0 = 1 divides factor1 = 2.
    The other purchased copy of item 0 gives 1 free copy of item 2, because factor0 = 1 divides factor2 = 3.
    You leave with 3 purchased copies and 2 free copies, for a total of 5 item copies.

Example 2:

Input: items = [[2,8],[1,10],[6,6],[4,12],[5,20],[5,17]], budget = 35

Output: 7

Explanation:

    You can buy 2 copies of item 0, 1 copy of item 1, and 1 copy of item 2 for a total cost of 2 * 8 + 10 + 6 = 32, which is not greater than budget = 35.
    One purchased copy of item 0 gives 1 free copy of item 2, because factor0 = 2 divides factor2 = 6.
    The other purchased copy of item 0 gives 1 free copy of item 3, because factor0 = 2 divides factor3 = 4.
    The purchased copy of item 1 gives 1 free copy of item 2, because factor1 = 1 divides factor2 = 6.
    Buying item 2 gives no free copy, because factor2 = 6 does not divide the factor of any other item.
    You leave with 4 purchased copies and 3 free copies, for a total of 7 item copies.

 

Constraints:

    1 <= items.length <= 10^5
    items[i] = [factori, pricei]
    1 <= factori <= items.length
    1 <= pricei <= 109
    1 <= budget <= 109


Hint 1
For each item i, compute gain[i] = number of other items j such that factor[i] divides factor[j]. This can be done by counting factors and iterating over multiples.
Hint 2
If you buy c copies of item i, it contributes c + min(c, gain[i]) total copies, because only the first gain[i] purchased copies can be matched to distinct free items.
Hint 3
View purchases as marginal units: for item i, the first gain[i] copies have value 2 each, and all later copies have value 1 each.
Hint 4
Since extra value-1 copies should always be bought from the cheapest item, the main task is to choose the cheapest useful value-2 marginal units. Sort item types by price and process their gain[i] boosted copies in batches rather than expanding them one by one.
"""


class Solution1:
    """
    leetcode solution: Harmonic Series + Greedy
    Runtime 315ms Beats 45.71%
    Memory 58.02MB Beats 81.43%
    """

    def maximumSaleItems(self, items: list[list[int]], budget: int) -> int:
        items.sort(key=lambda x: x[1])
        mx = max(factor for factor, _ in items)
        freq = [0] * (mx + 1)
        for factor, _ in items:
            freq[factor] += 1
        for i in range(1, mx + 1):
            if freq[i] > 0:
                for j in range(i * 2, mx + 1, i):
                    freq[i] += freq[j]

        mn = items[0][1]
        ans = 0
        for factor, price in items:
            if price > mn * 2:
                break
            cnt = freq[factor] - 1
            take = min(cnt, budget // price)
            ans += take * 2
            budget -= take * price
        ans += budget // mn
        return ans

def longest_common_subsequence(s1: str, s2: str) -> int:
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]


def coin_change(coins: list[int], amount: int) -> int:
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0

    for coin in coins:
        for x in range(coin, amount + 1):
            dp[x] = min(dp[x], dp[x - coin] + 1)

    return dp[amount] if dp[amount] != float("inf") else -1


def max_subarray(nums: list[int]) -> int:
    max_sum = current = nums[0]
    for num in nums[1:]:
        current = max(num, current + num)
        max_sum = max(max_sum, current)
    return max_sum


if __name__ == "__main__":
    print(f"LCS('abcde', 'ace') = {longest_common_subsequence('abcde', 'ace')}")
    print(f"Coin change [1,5,10] for 27 = {coin_change([1, 5, 10], 27)}")
    print(f"Max subarray [-2,1,-3,4,-1,2,1,-5,4] = {max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4])}")

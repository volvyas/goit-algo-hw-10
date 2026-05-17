import timeit
from typing import Final

from collections import defaultdict

NUM_TESTS: Final = 1000

def find_coins_greedy(needed_sum: int, coins: list) -> dict[int, int]:
    coins.sort(reverse=True)
    coin_index = 0
    result_dict = defaultdict(int)
    while needed_sum > 0:
        if needed_sum >= coins[coin_index]:
            coin = coins[coin_index]
            result_dict[coin] += 1
            needed_sum -= coin
        else:
            coin_index += 1

    return result_dict


def find_min_coins(needed_sum: int, coins: list) -> dict[int, int]:

    dp = [float('inf')] * (needed_sum + 1)
    dp[0] = 0

    last_coin = [-1] * (needed_sum + 1)

    for i in range(1, needed_sum + 1):
        for coin in coins:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                last_coin[i] = coin

    result_dict = defaultdict(int)
    current = needed_sum

    while current > 0:
        coin = last_coin[current]
        result_dict[coin] += 1
        current -= coin

    return result_dict


def main():
    available_coins = [50, 25, 10, 5, 2, 1]
    needed_sum = 12356
    print(f"Number of coins to return(greedy): {sum(find_coins_greedy(needed_sum, available_coins).values())}")
    print(f"Number of coins to return(dynamic): {sum(find_min_coins(needed_sum, available_coins).values())}")
    print(timeit.timeit(f"find_coins_greedy({needed_sum}, {available_coins})", number=NUM_TESTS, globals=globals()))
    print(timeit.timeit(f"find_min_coins({needed_sum}, {available_coins})", number=NUM_TESTS, globals=globals()))


if __name__ == '__main__':
    main()

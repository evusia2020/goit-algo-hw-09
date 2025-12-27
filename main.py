import time

coins = [50, 25, 10, 5, 2, 1]


# --Жадібний алгоритм--

def find_coins_greedy(amount):
    remaining = amount
    result = {}
    for coin in coins:
        if remaining >= coin:
            count = remaining // coin
            result[coin] = count
            remaining -= coin * count
    return result


# --Динамічне програмування--

def find_min_coins(amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0  

    coin_used = [-1] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in coins:
            if i >= coin and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                coin_used[i] = coin

   
    result = {}
    current = amount
    while current > 0:
        coin = coin_used[current]
        if coin in result:
            result[coin] += 1
        else:
            result[coin] = 1
        current -= coin

    return result


if __name__ == "__main__":
    amount = 113

    #Жадібний алгоритм
    start = time.time()
    greedy_result = find_coins_greedy(amount)
    end = time.time()
    print(f"Жадібний алгоритм ({end-start:.6f} секунд): {greedy_result}")

    #Динамічне програмування
    start = time.time()
    dp_result = find_min_coins(amount)
    end = time.time()
    print(f"Динамічне програмування ({end-start:.6f} секунд): {dp_result}")

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)

        cheapest = min(price for factor, price in items)
        max_factor = max(factor for factor, price in items)

        freq = [0] * (max_factor + 1)

        for factor, price in items:
            freq[factor] += 1
        for i in range(1, max_factor + 1):
            for j in range(i * 2, max_factor + 1, i):
                freq[i] += freq[j]
        cost_count = defaultdict(int)

        for factor, price in items:
            free_count = freq[factor] - 1

            if free_count > 0 and price < 2 * cheapest:
                cost_count[price] += free_count

        total = 0
        for price in sorted(cost_count):
            count = cost_count[price]

            buy = min(count, budget // price)

            total += buy * 2
            budget -= buy * price
        total += budget // cheapest

        return total

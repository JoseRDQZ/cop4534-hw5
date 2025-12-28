#!/usr/bin/env python3

"""

inventoryOptimizer.py

-------------

Implements an optimization system for warehouse inventory using Dynamic Programming.

Solves the Unbounded Knapsack Problem to maximize profit from items with costs, revenues, and weights,

considering a warehouse capacity constraint and an optional budget limit.

Algorithm:

- Calculate profit for each item as (revenue - cost).

- Use memoized Dynamic Programming to find the maximum profit by selecting items multiple times.

- Handle constraints: warehouse capacity and optional procurement budget.

Author: Jose Rodriguez

Date: 07/25/2025

"""

from typing import List, Dict

def inventory_optimizer(items: List[Dict[str, int]], capacity: int, budget: int = None) -> int:
    """
    Optimize warehouse inventory to maximize profit using Unbounded Knapsack DP.

    Args:
        items: List of dictionaries with 'cost', 'revenue', and 'weight' for each item.
        capacity: Maximum warehouse weight capacity.
        budget: Optional maximum procurement budget (None if unlimited).

    Returns:
        Maximum achievable profit.

    Time Complexity: O(n * W * C) where n is number of items, W is capacity, C is budget.
    Space Complexity: O(n * W * C) for the memoization dictionary.
    """
    n = len(items)
    if not items or capacity <= 0:
        return 0
    
    # Extract profits, weights, and costs from items list
    profits = [item['revenue'] - item['cost'] for item in items]
    weights = [item['weight'] for item in items]
    costs = [item['cost'] for item in items]
    
    # DP table: dp[i][w][c] stores max profit with i items, weight w, and cost c
    dp: Dict[Tuple[int, int, int], int] = {}
    
    def knapsack(i: int, w: int, c: int) -> int:
        """
        Recursive DP function to compute maximum profit.

        Args:
            i: Current item index.
            w: Remaining weight capacity.
            c: Remaining budget.

        Returns:
            Maximum profit achievable with given constraints.
        """
        if i == 0 or w == 0 or (budget is not None and c == 0):
            return 0
        
        state = (i, w, c)
        if state in dp:
            return dp[state]
        
        # Option 1: Do not take the current item
        not_take = knapsack(i - 1, w, c)
        
        # Option 2: Take the current item if constraints allow
        take = float('-inf')
        if weights[i - 1] <= w and (budget is None or costs[i - 1] <= c):
            new_c = c - costs[i - 1] if budget is not None else c
            take = profits[i - 1] + knapsack(i, w - weights[i - 1], new_c)
        
        dp[state] = max(take, not_take)
        return dp[state]
    
    # Initialize with full capacity and budget (if provided)
    initial_cost = budget if budget is not None else sum(costs)
    return knapsack(n, capacity, initial_cost)

# Example usage (replace with actual data)
if __name__ == "__main__":
    """
    Driver function to test the inventory optimizer with sample data.

    Prints the maximum profit for a given set of items, capacity, and budget.
    """
    items = [
        {'cost': 10, 'revenue': 15, 'weight': 2},
        {'cost': 20, 'revenue': 30, 'weight': 5},
        {'cost': 15, 'revenue': 25, 'weight': 3}
    ]
    capacity = 10
    budget = 30
    result = inventory_optimizer(items, capacity, budget)
    print(f"Maximum profit: {result}")
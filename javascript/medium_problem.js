function analyzeBudget(prices, items, budget) {
  let affordableItems = [];
  let totalBudgetNeeded = 0;
  let outOfBudgetCount = 0;

  for (let i = 0; i < prices.length; i++) {
    if (prices[i] <= budget) {
      affordableItems.push(`"${items[i]}"`);
      totalBudgetNeeded += prices[i];
    } else {
      outOfBudgetCount++;
    }
  }

  console.log(`Affordable items: ${affordableItems.join(", ")}`);
  console.log(`Total budget needed: ${totalBudgetNeeded}`);
  console.log(`Items out of budget: ${outOfBudgetCount}`);
}

analyzeBudget(
  [50, 30, 15, 40, 25],
  ["Shoes", "Hat", "Socks", "Jacket", "Gloves"],
  25,
);

// Balanced card grid: the cards are spread evenly over the rows (8 = 4 + 4, not 5 + 3),
// and an incomplete last row is centred. For each screen width with room for at most m columns,
// the column count is ceil(n / rows), where rows = ceil(n / m). CSS picks the value for the width (.grid.bal).
export function balanced(n: number): string {
  return [5, 4, 3, 2].map((m) => `--c${m}:${Math.max(1, Math.ceil(n / Math.ceil(n / m)))}`).join(';');
}

// Plain grid of up to `max` columns (fewer on narrow screens): full rows, an incomplete last row stays on the left (.grid.bal.left).
export function upTo(max: number): string {
  return [5, 4, 3, 2].map((m) => `--c${m}:${Math.min(m, max)}`).join(';');
}

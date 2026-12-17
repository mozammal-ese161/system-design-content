# Episode 8 — Strategy Pattern

## Summary
Put each way of doing something in its own class behind one interface, and let the caller choose. A growing `if / else` on a "mode" becomes a set of small classes; a new rule is a new class, not an edit to old code.

## The problem
A checkout calculates the delivery fee. First flat (30), then by distance (10 per km), then free above 500. One method with more and more branches:
- every new rule edits old code and can break old rules;
- one rule cannot be tested alone;
- two developers edit the same method;
- `Checkout` knows every fee rule.

Diagram: [before-after-if-else.excalidraw](diagrams/before-after-if-else.excalidraw)

## The pattern
| Part | In our example |
|---|---|
| Strategy interface | `abstract interface class FeeStrategy { double feeFor(OrderSummary order); }` |
| Concrete strategies | `FlatFee`, `DistanceFee`, `FreeAboveAmount` |
| Context | `Checkout` (holds a `FeeStrategy`, calls `feeFor`) |

Diagram: [strategy-structure.excalidraw](diagrams/strategy-structure.excalidraw)

```dart
abstract interface class FeeStrategy {
  double feeFor(OrderSummary order);
}

class DistanceFee implements FeeStrategy {
  DistanceFee({required this.perKm});
  final double perKm;

  @override
  double feeFor(OrderSummary order) => order.distanceKm * perKm;
}

class Checkout {
  Checkout(this.strategy);
  FeeStrategy strategy;

  double total(OrderSummary order) => order.subtotal + strategy.feeFor(order);
}
```

Strategies can wrap other strategies: `FreeAboveAmount(threshold: 500, otherwise: DistanceFee(perKm: 10))`.

## Demo output (order: 400 taka, 3.5 km; big order: 600 taka)
| Strategy | Total |
|---|---|
| `FlatFee(30)` | 430 |
| `DistanceFee(perKm: 10)` | 435 |
| `FreeAboveAmount(500, DistanceFee(10))` on 400 | 435 |
| `FreeAboveAmount(500, DistanceFee(10))` on 600 | 600 |

## The Dart way
A function can be a strategy: `typedef FeeFunction = double Function(OrderSummary);` and `Checkout.fromFunction(...)`.
- **Function:** tiny, stateless (sort comparator, simple formula).
- **Class:** has its own fields (price per km), several methods, or needs a name in a diagram.

Flutter examples: `List.sort` comparator, `ListView.builder`'s item builder, a cubit receiving a repository interface.

## When to use / not to use
- Use: long `if` or `switch` on a type; new variants expected; variants tested alone or swapped at runtime.
- Skip: two simple branches that will never grow.
- Trade-off: more classes and files; someone must choose the strategy (often a factory, episode 9).

## Common mistakes
1. State of the order stored inside a strategy (strategies only calculate).
2. Strategies secretly coupled to each other.
3. A wide strategy interface that most strategies only half use (interface segregation).
4. A boolean flag that picks the strategy inside the strategy (the `if` just moved).

## Link to SOLID
Open/closed (add classes, do not edit), single responsibility (one rule per class), dependency inversion (`Checkout` depends on an interface). Details in episodes 5–6.

## Exercise
Add a `RushHourSurcharge` strategy (+20 between 18:00 and 21:00). Write the test first. You should not need to edit `Checkout`.

## Next episode
Factory pattern.

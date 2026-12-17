# Code for Episode 8

Source: `dart_samples/lib/ep08_strategy/` — one class per file.

| Role | File |
|---|---|
| Strategy interface (+ function typedef) | `fee_strategy.dart` |
| Concrete strategies | `flat_fee.dart`, `distance_fee.dart`, `free_above_amount.dart` |
| Context | `checkout.dart` |
| Input data | `order_summary.dart` |

Run from `dart_samples/`:

```
fvm dart test test/ep08_strategy_test.dart
fvm dart run bin/ep08_strategy.dart
```

Expected demo output (the numbers quoted in the script):

```
Flat fee 30:        430.0
Distance 10/km:     435.0
Free above 500 (400): 435.0
Free above 500 (600): 600.0
```

Exercise: add a `RushHourSurcharge` strategy without editing `Checkout`.

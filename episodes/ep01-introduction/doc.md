# Episode 1 — Introduction to System Design

## Summary

System design is the practice of deciding how the parts of a program are organised and how they talk to each other. Good design does not mean complex design. It means that the next change is cheap.

## Key ideas

### 1. Measure design by the cost of change
Pick a new feature and count how many existing files you must edit. In a well designed system the number is small. Two apps can look identical on day one and be very different on day ninety, when requirements change.

### 2. HLD vs LLD
| | HLD (high level design) | LLD (low level design) |
|---|---|---|
| Looks at | the whole system | the inside of one application |
| Questions | servers, databases, caches, scaling | classes, responsibilities, patterns |
| Flutter example | how does the order service survive Friday night traffic? | how do we add a payment method without touching the checkout screen? |

This series covers **LLD**.

### 3. Why Flutter developers need it
- **State management:** a cubit that notifies widgets uses the observer idea.
- **Repositories:** they hide where data comes from (abstraction, dependency inversion).
- **Testing:** classes that create their own dependencies cannot be tested in isolation.
- **Teamwork and interviews:** clear boundaries let many people work together; design questions test exactly this thinking.

### 4. The change that hurts
Version 1 puts an `if / else` for every payment type inside one method. Each new type edits old code and risks the old types.
Version 2 defines a small `abstract interface class PaymentMethod` with a `pay` method and one class per payment type. A new type is a new class; old code is untouched.

```dart
abstract interface class PaymentMethod {
  Future<void> pay(double amount);
}

class CheckoutCubit {
  CheckoutCubit(this._method);
  final PaymentMethod _method;

  Future<void> pay(double amount) => _method.pay(amount);
}
```

This idea has a name (strategy pattern, episode 8) and a rule behind it (open/closed principle, episodes 5–6).

### 5. Three myths
- Design means big diagrams before coding. (No: small diagrams, only to think.)
- More classes means better design. (No: the right classes. A function is sometimes enough.)
- Patterns are only for big companies or interviews. (No: you already use some.)

## Series roadmap

| Stage | Topic | Episodes |
|---|---|---|
| 1 | OOP pillars | 2–3 |
| 2 | UML | 4 |
| 3 | SOLID | 5–6 |
| 4 | Design patterns and case studies | 7–15 |

## What to remember
- Design = making the next change cheap.
- HLD is about servers and scale; LLD is about code structure. We study LLD.
- Depend on a small interface, not on many details.
- Every design has trade-offs; there is rarely one perfect answer.

## Next episode
OOP pillars (encapsulation, abstraction) with real-world examples in Dart.

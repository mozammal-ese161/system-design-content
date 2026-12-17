# Episode 4 — UML: Class and Sequence Diagrams

## Summary
UML gives a team a shared visual language. Two diagrams cover almost everything: the **class diagram** (structure, a photograph) and the **sequence diagram** (behaviour over time, a video). A diagram is a thinking tool: keep it small and leave out details that do not help.

## Class box
Three parts: name, fields, methods.

| Sign | Meaning | Dart |
|---|---|---|
| `+` | public | normal name |
| `-` | private | name starting with `_` |

- Write types after a colon: `status: OrderStatus`, `total: double`.
- Label abstractions with `<<interface>>`, `<<enum>>`, `<<mixin>>`, `<<sealed>>`.

## The six relationships

| Relationship | Meaning | Dart signal |
|---|---|---|
| Association | A knows B | a field of type B |
| Aggregation | A has B, B can live alone | list of independent objects (use association if unsure) |
| Composition | A owns B, B dies with A | A creates and keeps its own B objects |
| Inheritance | B is a kind of A | `extends` (arrow points to the parent) |
| Implementation | B fulfils interface A | `implements` (dashed, arrow to the interface) |
| Dependency | A uses B briefly | B is a method parameter |

Memory trick: how long does the relationship last? One call (dependency), while the field exists (association), the whole life of the owner (composition).

Diagram: [relationships-cheatsheet.excalidraw](diagrams/relationships-cheatsheet.excalidraw)
(Open the `.excalidraw` files at excalidraw.com or in the Excalidraw VS Code extension.)

## Worked example 1: class diagram
File: `diagrams/class-diagram-order.excalidraw`. Order is placed by a Customer (association), owns OrderItems (composition, 1..*), and depends on a PaymentGateway interface that CardGateway implements. Code: `dart_samples/lib/ep04_uml/`.

## Sequence diagram
- **Participants** at the top, each with a dashed **lifeline** going down.
- **Messages** are horizontal arrows: solid = call, dashed = return. Time flows downward.
- **alt** block: alternatives (if / else).

## Worked example 2: checkout flow
File: `diagrams/sequence-diagram-checkout.excalidraw`.

1. `CartPage → CartCubit`: `placeOrder()`
2. `CartCubit → OrderRepository`: `createOrder(cart)`
3. `OrderRepository → PaymentGateway`: `charge(total)`
4. Gateway returns `accepted`; repository returns the paid `Order`
5. Cubit emits `success`; page shows confirmation
6. alt: gateway declines, cubit emits `failure`

The widget never talks to the gateway; the gateway knows nothing about Flutter.

## Common mistakes
1. Inheritance arrow in the wrong direction (it points to the parent).
2. Using inheritance where a field is enough (is it really "is a"?).
3. One giant diagram for the whole project: split by feature.
4. Letting the diagram go out of date.

## Tips
Five to ten boxes per diagram. Draw before coding. In interviews: class diagram first, then one sequence diagram for the main flow.

## Next episode
SOLID principles, part 1.

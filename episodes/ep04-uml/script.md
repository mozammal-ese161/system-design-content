# Episode 4 — UML: Class and Sequence Diagrams (script)

Target length: 18–22 minutes. Narrate in Bangla; keep technical terms in English. Diagrams are in `diagrams/`; the code is in `dart_samples/lib/ep04_uml/`.

## 1. Why we draw (0:00–2:30)

[ON SCREEN: title slide "UML for Flutter developers"]

Welcome back. In the last episodes we talked about classes, inheritance and polymorphism. Today we learn how to draw them.

Why draw at all? Because talking about code is hard. If I say "the order has items, and it uses a payment gateway, and the gateway has a card version", you must keep all of that in your head.

Now look at a picture with five boxes and a few arrows. You understand it in ten seconds. A diagram is a shared language. You use it in a team discussion, in a pull request description, and in an interview, when you design a system on a whiteboard.

UML means Unified Modeling Language. It has many kinds of diagrams. Do not worry. You need only two of them for almost everything: the class diagram, and the sequence diagram.

A class diagram shows the structure. Which classes exist, and how they are related. Think of it as a photograph.

A sequence diagram shows the behaviour. Who calls whom, and in which order. Think of it as a short video.

[ON SCREEN: two icons, "photograph" and "video"]

One more rule before we start. A diagram is a tool for thinking. It does not need to be perfect or complete. If a detail does not help the conversation, leave it out.

## 2. Anatomy of a class box (2:30–6:00)

[ON SCREEN: one class box with three parts highlighted]

Let us start with the class diagram. Every class is a rectangle with three parts.

The top part is the name. The middle part is the fields, also called attributes. The bottom part is the methods, also called operations.

Let me use the Order class from our food app. The name is Order. The fields are the customer, the list of items, and the status. The methods are total and pay.

In UML, we write the visibility with a small sign. A plus means public. A minus means private.

Here is a Dart detail. Dart has no private keyword. In Dart, a name that starts with an underscore is private to the library. So in the diagram, an underscore field in Dart becomes a minus in UML. And everything else becomes a plus.

Next, the types. We write the name, then a colon, then the type. So status colon OrderStatus. For methods, we write the name with brackets, and then the return type after a colon. So pay with a gateway parameter.

What about abstract classes and interfaces? We write the word interface between double angle brackets above the name. Or the word abstract. In Dart, an abstract interface class like PaymentGateway gets the interface label. Abstract class names are also written in italics, but on a whiteboard, the label is enough.

Last, an enum. We draw it as a box with the label enum, and we list the values. For OrderStatus: pending and paid.

[ON SCREEN: Order box with fields status, total and method pay]

One more Dart note. Dart also has mixins and sealed classes. UML has no special symbol for them, so we add a label in angle brackets. For a mixin, write the word mixin above the name, and draw the dashed implementation arrow from the class that uses it. For a sealed class, write the word sealed, and draw inheritance arrows from each child. That is enough for any whiteboard.

A good habit: do not list every getter and every helper. Show only what is important for the idea you want to explain.

## 3. Relationships: the six arrows (6:00–11:30)

[ON SCREEN: diagram "relationships-cheatsheet"]

Boxes alone are not enough. The real value of a class diagram is in the lines between boxes. There are six relationships you need to know. Let me go one by one, with a tiny Dart example for each.

One: association. This is the simplest. One class knows about another. In code, it is usually a field. Our Order has a customer field. We draw a plain line or arrow from Order to Customer. If you can say "A has a B in a field", it is an association.

Two: aggregation. It means "has a", where the part can live alone. Think of a team and its players. If the team is deleted, the players still exist. We draw it with an empty diamond on the side of the whole. Honestly, many teams do not use it, because it is hard to tell it apart from association. If you are unsure, use association.

Three: composition. This is a stronger "has a". The part cannot live without the whole. An order and its order items. If the order is gone, its items have no meaning. We draw a filled diamond on the side of the whole. In Dart, the order creates its own list of items and keeps it unmodifiable. That is composition in code.

Four: inheritance. "Is a". A class extends another class. Dart code: class Burger extends MenuItem. We draw a solid line with a hollow triangle pointing to the parent. Remember the direction. The arrow points to the parent, not to the child.

Five: implementation. A class fulfils an interface. Dart code: class CardGateway implements PaymentGateway. We draw a dashed line with a hollow triangle, pointing to the interface.

Six: dependency. The weakest one. A class uses another class briefly, for example as a method parameter. Our Order does not store the gateway. It only receives a gateway inside the pay method, and uses it. We draw a dashed arrow with an open head.

[ON SCREEN: the six arrows side by side with Dart code]

How do you remember them? Ask this question: how long does the relationship last? Dependency: for one method call. Association: as long as the field exists. Composition: for the whole life of the owner. And inheritance and implementation are about type, not about time.

Also notice the numbers that we sometimes write near the line. We call it multiplicity. One to many is written as 1 to star. An order has one customer, and one or more items.

## 4. Worked example: the order class diagram (11:30–14:30)

[ON SCREEN: diagram "class-diagram-order"]

Now let us put everything together. Here is the diagram for our order system.

In the middle is Order. On the left is Customer. The line between them is an association. An order is placed by a customer.

On the right is OrderItem. An order owns its items, so this is composition, with a one to many multiplicity.

Below Order is PaymentGateway, an interface. Order depends on it, because pay receives a gateway. It is a dashed arrow.

And below that is CardGateway, which implements the interface.

[ON SCREEN: split view, diagram on the left, Dart code on the right]

Now open the code. In the package, in the ep04 UML folder, you will find the same classes. Look at Order. It has a customer field and an items field. The constructor makes the list unmodifiable. The total getter adds up unit price times quantity. The pay method receives a PaymentGateway.

Do you see how the code is a direct translation of the picture? That is the goal. A good diagram and the code should tell the same story. If you cannot map them one to one, either the diagram or the code needs to change.

And there are tests, too. One test says that an order cannot be paid twice. Another says that a declined payment keeps the order pending. We drew the structure first, and the tests describe the behaviour.

Here is a small exercise that you can do with any diagram. Read it aloud, like a sentence. Look at our picture: "An Order is placed by one Customer. An Order owns one or more OrderItems. An Order uses a PaymentGateway when it is paid. CardGateway is one kind of PaymentGateway." If you can read a diagram as simple sentences like this, it is a good diagram. If you struggle to say it, the diagram is too crowded, or the design is unclear. This reading trick also works in a code review: ask the author to read their diagram aloud.

Also think about who your diagram is for. A diagram for your teammates can be rough, drawn in two minutes, with only the names. A diagram for a document that new people will read later needs a title, a short sentence under it, and the same names that the code uses. Using the same names matters a lot. If the box says Order but the class in the code is called PurchaseOrder, readers lose time, and they stop trusting the picture.

## 5. Anatomy of a sequence diagram (14:30–17:30)

[ON SCREEN: empty sequence diagram with labels]

Now the second kind: the sequence diagram. It answers the question: who calls whom, and in what order?

At the top, we draw one box for each participant. A participant can be a class, an object, a widget, or even an external system.

From each box, a dashed vertical line goes down. We call it the lifeline. Time flows from top to bottom.

Between the lifelines, we draw horizontal arrows. These are messages. A solid arrow with a filled head is a call. A dashed arrow going back is a return. We write the method name above the arrow.

One more element: the alt block. It shows alternatives, like an if and else. For example, if the payment is accepted, do this. Else, do that. We draw a box around the part that is conditional, and write alt in the corner.

[ON SCREEN: alt block example]

The order of arrows from top to bottom is the order in time. This is why sequence diagrams are great for explaining flows. You can follow a request with your finger.

## 6. Worked example: the checkout flow in Flutter (17:30–20:30)

[ON SCREEN: diagram "sequence-diagram-checkout"]

Let us draw a real Flutter flow. The user taps the Place order button.

There are four participants: CartPage, CartCubit, OrderRepository and PaymentGateway.

One. The page calls placeOrder on the cubit. This is the only thing the widget knows.

Two. The cubit calls createOrder on the repository, and passes the cart.

Three. The repository calls charge on the gateway, with the total.

Four. The gateway returns accepted.

Five. The repository returns the paid order to the cubit.

Six. The cubit emits a success state. The page listens to the state and shows a confirmation.

Notice how clean it is. The widget never talks to the gateway. The gateway does not know about Flutter at all. Each participant has one job. When you draw the diagram and a participant talks to too many others, that is a design smell. The diagram helps you see it before you write the code.

And the alternative branch: if the gateway declines, the cubit emits a failure state instead. We would draw this with an alt block.

[ON SCREEN: highlight the alt branch]

## 7. Tips and recap (20:30–22:00)

[ON SCREEN: summary slide]

Some practical tips. Keep diagrams small, with five to ten boxes. Use a tool that is fast: Excalidraw, a whiteboard, even paper. Draw the diagram before the code for a new feature, and update it only when it helps. And in interviews, start with the class diagram, then show one sequence diagram for the main flow.

Let me also warn you about four common mistakes. First, drawing the inheritance arrow in the wrong direction. It always points to the parent. Second, using inheritance when you only need a field. Ask the question: is it really an "is a" relationship? A burger is a menu item, yes. But an order is not a customer. Third, drawing every class of the project in one giant diagram. Split it by feature. Fourth, never updating the diagram. An old diagram that lies is worse than no diagram. If it is out of date, fix it or delete it.

Let us recap. UML gives us a shared language. A class box has a name, fields and methods. The six relationships are association, aggregation, composition, inheritance, implementation and dependency. A sequence diagram shows calls over time, with lifelines, messages and alt blocks.

In the next episode, we learn the first principles of SOLID, and we will use these diagrams to show the good and the bad versions of a design.

Thank you for watching. See you in the next episode.

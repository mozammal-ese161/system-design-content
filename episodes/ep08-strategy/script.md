# Episode 8 — Strategy Pattern (script)

Target length: 18–22 minutes. Narrate in Bangla; keep technical terms in English. Code: `dart_samples/lib/ep08_strategy/`. Run the demo with `fvm dart run bin/ep08_strategy.dart` inside `dart_samples`.

## 1. The problem: a growing if/else (0:00–3:30)

[ON SCREEN: title slide "Strategy pattern"]

Welcome back. Today we learn our first design pattern, and it is one of the most useful: the Strategy pattern.

Let us start with a problem. We are building the checkout of a food delivery app. One task: calculate the delivery fee.

At first, the rule is simple. Every order has a flat fee of 30 taka. One line of code.

Then the business says: for far away places, charge by distance. Ten taka per kilometre. So we add an if. If the mode is flat, return 30. Else if the mode is distance, return the distance times ten.

Then marketing says: if the order is above 500 taka, delivery is free. Another else if. And inside it, for small orders, we still need the distance rule. So we copy it.

[ON SCREEN: code, a method with three branches]

After a few weeks, we have a long method with many branches. Look at the problems. To add a new rule, we edit the old method. Every edit can break the old rules. To test one rule, we must go through the whole method. Two developers who add two different rules will fight in the same place. And the checkout class now knows every fee rule in the company.

This is exactly the pain we described in Episode 1. Today we fix it.

[ON SCREEN: diagram "before-after-if-else", left side]

## 2. The idea (3:30–6:30)

[ON SCREEN: diagram "before-after-if-else", right side]

Here is the idea of the Strategy pattern, in one sentence. Take each way of doing something, put it in its own class, and make all of them look the same from outside. Then let the caller choose which one to use.

In our case, "a way of calculating the fee" is the something. Flat fee is one way. Distance fee is another. Free above an amount is a third.

The pattern has three parts.

First, the strategy interface. It defines the common shape. For us, it is FeeStrategy, with one method: feeFor, which takes an order summary and returns the fee.

Second, the concrete strategies. These are classes that implement the interface. FlatFee. DistanceFee. FreeAboveAmount.

Third, the context. This is the class that uses a strategy. For us, it is Checkout. The context holds a FeeStrategy, and when it needs a fee, it just calls feeFor. It does not know, and it does not care, which strategy is inside.

[ON SCREEN: diagram "strategy-structure"]

Look at the diagram. The context has an arrow to the interface. Each concrete strategy has a dashed arrow to the same interface. Remember the UML from Episode 4: dashed with a hollow head means implements.

A real world picture can help. Think of a navigation app. You choose the destination, and then you choose how to travel: by car, by bicycle, or on foot. The map, the start and the destination are the same. Only the route calculation changes. The app does not have one huge function with ifs for each vehicle. Each way of travelling is a strategy, and the app just asks the chosen one for a route. Our delivery fee works the same way. The order is the same. Only the fee calculation changes, and we choose it from outside.

Now think about what happened to the new feature. A new rule means a new class. We do not edit Checkout. We do not edit the old strategies. That is the open and closed principle, which you will meet in the SOLID episodes: open for extension, closed for modification.

## 3. Walking through the Dart code (6:30–12:30)

[ON SCREEN: file fee_strategy.dart]

Let us read the code. Open the folder ep08 strategy.

First, the interface. In Dart, we write abstract interface class FeeStrategy, with one method, feeFor. This keyword combination means: this class can be implemented, but not extended. It is exactly what we want for a pure interface.

[ON SCREEN: file order_summary.dart]

Next, OrderSummary. It is a small class with two fields: the subtotal and the distance in kilometres. Notice that the constructor rejects negative numbers. A strategy should not have to check for impossible input.

[ON SCREEN: file flat_fee.dart and distance_fee.dart]

Now the concrete strategies. FlatFee takes an amount in the constructor, and feeFor returns that amount, whatever the order is. DistanceFee takes a price per kilometre, and feeFor multiplies it by the distance. Each class is about ten lines. Each class has one reason to change.

[ON SCREEN: file free_above_amount.dart]

FreeAboveAmount is more interesting. It takes a threshold and another strategy, called otherwise. If the subtotal is at least the threshold, the fee is zero. If not, it asks the other strategy. So strategies can be combined. Small pieces make bigger rules.

[ON SCREEN: file checkout.dart]

And now the context, Checkout. It has a field called strategy. The method total returns the subtotal plus whatever the strategy says for the fee. That is the whole method. No if, no else.

Because the strategy is a public field, we can swap it at runtime. For example, when the user changes from delivery to a different delivery mode in the app.

[ON SCREEN: terminal, running the demo]

Let us run the demo. We have an order of 400 taka and 3.5 kilometres. With the flat fee, the total is 430. With the distance fee, 3.5 times 10 is 35, so the total is 435. Now we use FreeAboveAmount with a threshold of 500, wrapping the distance fee. For this order, 400 is below the threshold, so we pay the distance fee, and the total is 435 again. And for the bigger order of 600 taka, the delivery is free, and the total is exactly 600.

Same Checkout class. Same method. Different behaviour, only because we changed the strategy object.

[ON SCREEN: test file, test names listed]

The tests tell the same story. One test per rule, and one test that swaps the strategy on the same checkout. Each rule can be tested alone, without the checkout and without any screen.

## 4. The Dart way: functions as strategies (12:30–15:30)

[ON SCREEN: typedef FeeFunction = double Function(OrderSummary)]

Here is something nice about Dart. In Dart, functions are objects. So when your strategy has only one method, you do not always need a class.

We can write a type alias: FeeFunction is a function that takes an OrderSummary and returns a double. Then a strategy is just a function. For example: give me an order, and I return 5. In the code, you can see a second constructor, Checkout dot fromFunction. It wraps a function in a small private class, so the rest of the code does not change.

When should you use which? Use a function when the strategy is tiny and has no state, like a sort comparator or a simple formula. Use a class when the strategy has its own fields, like the per-kilometre price, when it needs several methods, or when you want a clear name in a UML diagram.

[ON SCREEN: Flutter examples]

By the way, you have already used the strategy idea in Flutter. The sort method of a list takes a comparison function: that is a strategy. A ListView builder takes a function that builds each item: also a strategy. And a cubit that receives a repository interface lets you pick the real one or a fake one in tests: again the same idea.

Let me show how this looks in a Flutter app. Imagine a cubit called CheckoutCubit. It receives a FeeStrategy in its constructor. When the user taps the delivery option, the screen sends an event to the cubit, and the cubit sets the matching strategy and emits a new state with the new total. The widget only shows the number. It has no fee rules inside. And in a test, you can pass a tiny fake strategy that returns a fixed number, and check the cubit without any real rules. This is the strategy pattern, and the dependency injection that you already know, working together.

## 5. When to use it, and when not to (15:30–19:00)

[ON SCREEN: slide "When to use Strategy"]

Now the important part: judgement. A pattern is not a goal. Use Strategy when you see these signs.

One: a long if or switch on a "type" or "mode" value, and the branches do the same kind of job in different ways.

Two: you expect new variants. A new payment method, a new discount, a new sort order.

Three: you want to test each variant alone, or swap them at runtime.

And do not use it when there are only two simple branches that will never grow. An if statement with two cases is perfectly fine. Making three classes for it adds files, names and jumps, without any benefit. That is the trade-off. You pay with more classes, and you gain flexibility. If you do not need the flexibility, do not pay.

A second trade-off: the caller must choose the strategy. Somebody has to decide which strategy to create. That decision moves somewhere else, often into a factory, and we will learn the Factory pattern in the next episodes. So in real apps, Strategy and Factory often work together.

[ON SCREEN: two columns, "gain" and "pay"]

Let me connect this to SOLID. Strategy supports the open and closed principle, because we add new classes instead of editing old ones. It supports the single responsibility principle, because each strategy has one job. And it supports dependency inversion, because Checkout depends on an interface, not on concrete fee classes. We will study each one properly in Episodes 5 and 6.

Before we finish, let me list four common mistakes. First, putting state that belongs to the order inside a strategy. A strategy should only calculate. It should not remember the last order. Second, strategies that are secretly coupled. If one strategy needs to know which other strategy is active, the design is wrong. Third, a strategy interface with many methods. If your interface has six methods, and each strategy uses only two, split it. That is the interface segregation principle. Fourth, using a Boolean flag together with the pattern, like isFreeDelivery, to pick the strategy inside the strategy. If you see that, you moved the if statement, you did not remove it. Keep the choice in one place, outside the strategies.

Finally, a word about naming. Name a strategy after what it does, not after where it is used. FlatFee is a good name. CheckoutFee is not, because it says nothing about the rule. A good name lets a teammate read the line where the strategy is created, and understand the business rule without opening the class. In a code review, a clear name is often the first sign that the pattern was applied well.

One more design question to keep in mind: who creates the strategy? In our demo, we create it by hand in the main function. In a real app, it might come from the user settings, from a remote config, or from the restaurant that the user selected. That is why the next episode, about factories, fits so well.

## 6. Recap and practice (19:00–21:00)

[ON SCREEN: summary slide]

Let us recap. The problem: a growing if and else that must change for every new rule. The solution: put each rule in its own class behind one interface, and let the context hold the strategy. The parts are the strategy interface, the concrete strategies, and the context. In Dart, a plain function can also be a strategy. And use it when you expect variants, not for two simple branches.

Now a small exercise for you. Add a new rule: a rush hour surcharge, which adds 20 taka between 6 and 9 in the evening. Write the new class, write one test first, and check that you did not need to change Checkout. If you did not touch the old code, you did it right.

A small hint for the exercise. The surcharge depends on the time of day, but our OrderSummary has no time field. You have two honest options. Add a placedAt field to OrderSummary, or give your strategy a clock function that it can call. The second option is easier to test, because in a test you pass a fake clock that returns any time you like. Think about which one you prefer, and why. Both are good answers, and this thinking is exactly what design is.

In the next episode, we continue with the Factory pattern, which helps us create the right strategy.

Thank you for watching. See you in the next episode.

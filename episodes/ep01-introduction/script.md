# Episode 1 — Introduction to System Design (script)

Target length: 18–22 minutes (about 14 minutes of speech plus pauses on diagrams and code). Narrate in Bangla; keep technical terms in English.

## 1. Hook and welcome (0:00–1:30)

[ON SCREEN: title slide "System Design in Dart"]

Hello, and welcome to this series.

Let me start with a question. You are building a Flutter app. The first version takes one week. It works. Everyone is happy.

Then the new requests start. Add a second payment method. Add discount codes. Add push notifications. Add an admin role.

Two months later, one small change breaks three screens. Nobody wants to touch the code anymore. Does this sound familiar?

This is not a Flutter problem. It is not a Dart problem. It is a design problem.

In this series, we will learn how to design software so that it stays easy to change. We will do it step by step, with simple Dart code. And we will practice on real apps, like a food delivery app and a notification engine.

[ON SCREEN: a messy dependency graph turning into a clean one]

## 2. What is "system design"? (1:30–5:00)

[ON SCREEN: slide "What is system design?"]

Let us define the term. System design means deciding how the parts of a software system are organised, and how they talk to each other.

Think about building a house. Before you pour concrete, you draw a plan. Where are the rooms? Where do the pipes go? Which wall can I remove later, and which wall holds the roof?

Software is the same. Before and while you write code, you make decisions. What are the main classes? Who creates whom? Who knows about whom? What happens when a new requirement arrives?

Good design does not mean complex design. Good design means that the next change is cheap.

Here is a simple way to measure it. Pick any new feature. Ask: how many existing files do I need to edit? In a well designed system, the answer is small. In a badly designed system, the answer is "almost everything".

Let me make this concrete with one more picture. Imagine two apps with the same features on day one. App A has code that is tangled: every screen talks to the API directly, and every screen formats prices in its own way. App B has a small layer for data and one place for formatting.

On day one, you cannot tell them apart. On day ninety, the business changes the currency format. In App B, you change one file. In App A, you search through forty screens and hope you did not miss one. Same feature, very different cost. This difference is what design buys you, and it grows with time.

Notice something important. You are already doing design today. Every time you decide where to put a function, you are designing. The only difference is whether you do it on purpose or by accident.

[ON SCREEN: two columns, "by accident" and "on purpose"]

## 3. Two levels: HLD and LLD (5:00–9:30)

[ON SCREEN: diagram "lld-vs-hld"]

System design has two levels. You will hear two short names. HLD and LLD.

HLD means high level design. It looks at the whole system from far away. Which servers do we need? Which database? How do we handle a million users? Do we use a cache? A message queue? This is the world of scaling and infrastructure.

LLD means low level design. It looks inside one application. Which classes do we create? What are their responsibilities? How do they connect? Which design pattern fits here? This is the world of code structure.

Let me give you a Flutter example for each.

HLD question: our food app now has ten million users. How do we make sure the order service does not go down on Friday night?

LLD question: inside the Flutter app, how do we organise the code for placing an order, so that we can add a new payment method next month without touching the checkout screen?

Both are important. But they need different skills, and they are best learned one after the other.

This series is about LLD. Why? Because as a Flutter developer, LLD is what you use every single day. Every cubit, every repository, every widget that you write is an LLD decision. And LLD questions are very common in interviews. For example: "design a parking lot", "design a notification system".

If this series goes well, we can talk about HLD later.

[ON SCREEN: slide "This series = LLD"]

## 4. Why Flutter developers need this (9:30–12:30)

[ON SCREEN: slide "Where design shows up in Flutter"]

You might think: Flutter already gives me widgets and state management. Why do I need more?

Let us look at where design already hides inside the tools you use.

First, state management. A cubit that talks to a repository is the Observer pattern and the separation of concerns working together. A widget listens, and the cubit notifies.

Second, repositories. A repository hides where data comes from. Today it is an API. Tomorrow it is a local database. The screen does not care. That is abstraction, and it is also the dependency inversion principle. We will study both.

Third, testing. If a class creates its own dependencies inside, you cannot replace them in a test. Good design makes testing easy. Bad design makes testing painful.

Fourth, teamwork. When the design is clear, five developers can work on the same app and not step on each other.

Fifth, interviews and career growth. When a company asks you to design a parking lot or a notification system, they are not testing whether you know a framework. They are testing whether you can think in terms of responsibilities, boundaries and change. These are exactly the skills this series trains, and they carry over to any language you use later.

So the goal is not to learn theory for its own sake. The goal is to write Flutter code that you are not afraid to change.

[ON SCREEN: arrows from "Cubit", "Repository", "Widget" to the ideas they use]

## 5. A tiny example: the change that hurts (12:30–15:00)

[ON SCREEN: code, class CheckoutCubit with an if/else on payment type]

Let me show you a small, honest example. No big theory yet.

Imagine a checkout cubit. It has a method called pay. Inside, there is an if statement. If the payment type is card, call the card API. Else if it is cash, mark the order as cash on delivery. That is all. It works, and it is short.

Now the business says: add a mobile wallet. So you add another else if. Then they say: add buy now pay later. Another else if. Then each type needs its own validation, its own error message, its own fee.

After a few months, this one method has fifty lines. Every new payment type means editing this same method. And every edit can break the old types. To test the wallet, you must run through the whole method. This is the pain we talked about.

[ON SCREEN: code, abstract interface class PaymentMethod with one method, and three small classes]

Now look at another way. We define one small abstract interface called PaymentMethod, with a method called pay. Then we write one class for each payment type. Card. Cash. Wallet. The cubit does not know any details. It only holds a PaymentMethod and calls pay.

What happens when the business asks for buy now pay later? You add one new class. You do not touch the cubit. You do not touch the old classes. And you can test the new class on its own.

Notice that we did not use any magic. We used a simple idea: depend on a small interface, not on many details. In episode 8 you will see that this exact idea has a name, the strategy pattern. And in the SOLID episodes you will see the rule behind it, the open and closed principle.

The point of this example is not the code. The point is the feeling. In the first version, a new feature meant editing old code. In the second version, a new feature meant adding new code. Remember this feeling. Design is the skill of getting from the first version to the second.

[ON SCREEN: two columns, "edit old code" versus "add new code"]

## 6. Three myths about design (15:00–16:30)

[ON SCREEN: slide "Three myths"]

Before the roadmap, let me clear three myths, because they stop many developers from learning design.

Myth one: design means drawing big diagrams before coding. No. We do draw diagrams, but small ones, and only to think. A diagram is a tool, not a ceremony.

Myth two: more classes means better design. No. The goal is not many classes. The goal is the right classes. If a simple function solves the problem, use the function. Dart even lets you pass functions as values, and we will use that.

Myth three: design patterns are only for big companies or for interviews. No. You already use them. When your widget listens to a cubit, you use the observer idea. We simply learn the names, so that you use them on purpose.

## 7. The roadmap of the series (16:30–19:30)

[ON SCREEN: roadmap diagram "what-is-design", left to right]

Now let me show you the path we will follow. It has four stages.

Stage one: object oriented programming. We revisit the four pillars: encapsulation, abstraction, inheritance and polymorphism. We use real world examples, and we write them in Dart. Dart has some nice features here, like abstract interface classes, mixins and sealed classes.

Stage two: UML diagrams. Before we write code, we need a way to draw our ideas. We will learn class diagrams and sequence diagrams. They are simple, and you will use them for the rest of the series.

Stage three: the SOLID principles. Five rules that tell you when your classes are in good shape. Single responsibility, open and closed, Liskov substitution, interface segregation, and dependency inversion. We will take two episodes for these.

Stage four: design patterns, and case studies. We will learn the most useful patterns: strategy, factory, singleton, observer, decorator and command. After a few patterns, we put them to work in a bigger project. A document editor. A food delivery app. A notification engine. These case study episodes are longer, because we design them from an empty page.

Here is the key idea. The patterns are not magic. Every pattern is just a name for a solution that many developers found again and again. When you know the names, you can talk about design quickly, and you can recognise good solutions faster.

[ON SCREEN: roadmap with the 15 episodes grouped in four stages]

Before you start, a quick word about what you need. You should know basic Dart: classes, constructors, null safety, and a little async code. You should have built at least a small Flutter app, so that words like widget and cubit are not new. You do not need any design background. We build that from zero. For tools, you need the Dart SDK and any editor. For diagrams, we use Excalidraw, which is free and runs in the browser, and every episode comes with its diagram files, so you can open them and change them yourself.

If some word in this list is unfamiliar, do not worry. We explain every new term when it first appears.

## 8. How to follow this series (19:30–21:00)

[ON SCREEN: slide "How to follow along"]

A few tips.

Watch an episode once. Then open the code and run it. Then change the example, break it, and fix it. Design is a skill, and skills come from practice.

The code for every episode is in one Dart package. You need only the Dart SDK. We keep the examples small, so that the idea is easy to see.

Do not try to memorise the patterns. Try to understand the problem each one solves. If you understand the problem, you will remember the pattern.

And one more thing. Design has trade-offs. There is rarely one perfect answer. When we compare two options, we will always say what we gain and what we pay.

## 9. Wrap up and next episode (21:00–22:00)

[ON SCREEN: summary slide]

Let us recap.

System design is about organising code so that change stays cheap. HLD looks at servers and scaling. LLD looks inside one application, and that is our focus. Flutter developers use LLD all the time, even if they do not call it that. And our path goes from OOP, to UML, to SOLID, to patterns, to case studies.

In the next episode, we begin with the foundation: the pillars of object oriented programming, with real world examples in Dart.

Thank you for watching. See you in the next episode.

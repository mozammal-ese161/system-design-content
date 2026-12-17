import 'order_summary.dart';

/// The strategy interface: one way to calculate a delivery fee.
abstract interface class FeeStrategy {
  double feeFor(OrderSummary order);
}

/// Lightweight Dart form of the same idea: a function type.
typedef FeeFunction = double Function(OrderSummary order);

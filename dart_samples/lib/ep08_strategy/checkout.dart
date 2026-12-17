import 'fee_strategy.dart';
import 'order_summary.dart';

/// The context: it uses a [FeeStrategy] but does not know which one.
class Checkout {
  Checkout(this.strategy);

  /// Wraps a plain function as a strategy.
  Checkout.fromFunction(FeeFunction function)
      : strategy = _FunctionFee(function);

  FeeStrategy strategy;

  double total(OrderSummary order) =>
      order.subtotal + strategy.feeFor(order);
}

class _FunctionFee implements FeeStrategy {
  _FunctionFee(this._function);

  final FeeFunction _function;

  @override
  double feeFor(OrderSummary order) => _function(order);
}

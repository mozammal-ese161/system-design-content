import 'fee_strategy.dart';
import 'order_summary.dart';

/// The same fee for every order.
class FlatFee implements FeeStrategy {
  FlatFee(this.amount);

  final double amount;

  @override
  double feeFor(OrderSummary order) => amount;
}

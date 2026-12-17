import 'fee_strategy.dart';
import 'order_summary.dart';

/// Free delivery from [threshold] upwards, otherwise use [otherwise].
/// Strategies can wrap other strategies.
class FreeAboveAmount implements FeeStrategy {
  FreeAboveAmount({required this.threshold, required this.otherwise});

  final double threshold;
  final FeeStrategy otherwise;

  @override
  double feeFor(OrderSummary order) =>
      order.subtotal >= threshold ? 0 : otherwise.feeFor(order);
}

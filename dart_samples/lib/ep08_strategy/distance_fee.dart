import 'fee_strategy.dart';
import 'order_summary.dart';

/// Charges [perKm] for every kilometre.
class DistanceFee implements FeeStrategy {
  DistanceFee({required this.perKm});

  final double perKm;

  @override
  double feeFor(OrderSummary order) => order.distanceKm * perKm;
}

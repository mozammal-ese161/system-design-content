/// The numbers a fee strategy needs from an order.
class OrderSummary {
  OrderSummary({required this.subtotal, required this.distanceKm}) {
    if (subtotal < 0) throw ArgumentError.value(subtotal, 'subtotal');
    if (distanceKm < 0) throw ArgumentError.value(distanceKm, 'distanceKm');
  }

  final double subtotal;
  final double distanceKm;
}

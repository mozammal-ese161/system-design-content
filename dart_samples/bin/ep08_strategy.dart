import 'package:dart_samples/ep08_strategy/ep08_strategy.dart';

void main() {
  final order = OrderSummary(subtotal: 400, distanceKm: 3.5);
  final bigOrder = OrderSummary(subtotal: 600, distanceKm: 3.5);

  final checkout = Checkout(FlatFee(30));
  print('Flat fee 30:        ${checkout.total(order)}');

  checkout.strategy = DistanceFee(perKm: 10);
  print('Distance 10/km:     ${checkout.total(order)}');

  checkout.strategy = FreeAboveAmount(
    threshold: 500,
    otherwise: DistanceFee(perKm: 10),
  );
  print('Free above 500 (400): ${checkout.total(order)}');
  print('Free above 500 (600): ${checkout.total(bigOrder)}');
}

import 'package:dart_samples/ep08_strategy/ep08_strategy.dart';
import 'package:test/test.dart';

void main() {
  final near = OrderSummary(subtotal: 400, distanceKm: 3.5);
  final bigOrder = OrderSummary(subtotal: 600, distanceKm: 3.5);

  test('flat fee ignores distance', () {
    final fee = FlatFee(30);
    expect(fee.feeFor(near), 30);
    expect(fee.feeFor(OrderSummary(subtotal: 400, distanceKm: 20)), 30);
  });

  test('distance fee is per km', () {
    expect(DistanceFee(perKm: 10).feeFor(near), 35);
  });

  test('free above threshold waives the fee', () {
    final fee = FreeAboveAmount(threshold: 500, otherwise: FlatFee(30));
    expect(fee.feeFor(bigOrder), 0);
  });

  test('exactly at the threshold is free', () {
    final fee = FreeAboveAmount(threshold: 500, otherwise: FlatFee(30));
    expect(fee.feeFor(OrderSummary(subtotal: 500, distanceKm: 1)), 0);
  });

  test('below threshold delegates to otherwise', () {
    final fee = FreeAboveAmount(
      threshold: 500,
      otherwise: DistanceFee(perKm: 10),
    );
    expect(fee.feeFor(near), 35);
  });

  test('checkout total adds fee to subtotal', () {
    expect(Checkout(FlatFee(30)).total(near), 430);
  });

  test('strategy can be swapped at runtime', () {
    final checkout = Checkout(FlatFee(30));
    expect(checkout.total(near), 430);
    checkout.strategy = DistanceFee(perKm: 10);
    expect(checkout.total(near), 435);
  });

  test('a plain function works as a strategy', () {
    final checkout = Checkout.fromFunction((order) => 5);
    expect(checkout.total(near), 405);
  });

  test('negative distance is rejected', () {
    expect(
      () => OrderSummary(subtotal: 100, distanceKm: -1),
      throwsArgumentError,
    );
  });
}

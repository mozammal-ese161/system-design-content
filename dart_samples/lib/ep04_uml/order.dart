import 'customer.dart';
import 'order_item.dart';
import 'payment_gateway.dart';

enum OrderStatus { pending, paid }

/// An order placed by one [Customer] (association) that owns its
/// [OrderItem]s (composition) and uses a [PaymentGateway] (dependency).
class Order {
  Order({required this.customer, required List<OrderItem> items})
      : items = List.unmodifiable(items) {
    if (items.isEmpty) {
      throw ArgumentError.value(items, 'items', 'must not be empty');
    }
  }

  final Customer customer;
  final List<OrderItem> items;
  OrderStatus status = OrderStatus.pending;

  double get total => items.fold(0, (sum, item) => sum + item.subtotal);

  /// Charges [gateway] for [total]. Throws [StateError] if the order is
  /// already paid or the gateway declines.
  void pay(PaymentGateway gateway) {
    if (status == OrderStatus.paid) {
      throw StateError('Order is already paid');
    }
    if (!gateway.charge(total)) {
      throw StateError('Payment declined');
    }
    status = OrderStatus.paid;
  }
}

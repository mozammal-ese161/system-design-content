/// One line of an order. `Order` is composed of `OrderItem`s (composition).
class OrderItem {
  const OrderItem({
    required this.name,
    required this.unitPrice,
    required this.quantity,
  });

  final String name;
  final double unitPrice;
  final int quantity;

  double get subtotal => unitPrice * quantity;
}

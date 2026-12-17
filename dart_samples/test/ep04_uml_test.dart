import 'package:dart_samples/ep04_uml/ep04_uml.dart';
import 'package:test/test.dart';

class _AlwaysApproves implements PaymentGateway {
  double? charged;

  @override
  bool charge(double amount) {
    charged = amount;
    return true;
  }
}

class _AlwaysDeclines implements PaymentGateway {
  @override
  bool charge(double amount) => false;
}

void main() {
  final customer = Customer(id: 'c1', name: 'Rafi');

  Order newOrder() => Order(
        customer: customer,
        items: [
          OrderItem(name: 'Burger', unitPrice: 250, quantity: 2),
          OrderItem(name: 'Cola', unitPrice: 40, quantity: 3),
        ],
      );

  test('order total sums unit price times quantity', () {
    expect(newOrder().total, 620);
  });

  test('paying charges the total and marks the order paid', () {
    final gateway = _AlwaysApproves();
    final order = newOrder()..pay(gateway);
    expect(gateway.charged, 620);
    expect(order.status, OrderStatus.paid);
  });

  test('order refuses to be paid twice', () {
    final order = newOrder()..pay(_AlwaysApproves());
    expect(() => order.pay(_AlwaysApproves()), throwsStateError);
  });

  test('declined payment keeps the order pending', () {
    final order = newOrder();
    expect(() => order.pay(_AlwaysDeclines()), throwsStateError);
    expect(order.status, OrderStatus.pending);
  });

  test('order without items is rejected', () {
    expect(() => Order(customer: customer, items: []), throwsArgumentError);
  });
}

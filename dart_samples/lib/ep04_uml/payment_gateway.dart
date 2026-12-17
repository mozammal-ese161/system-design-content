/// Something that can take money. `Order` depends on this interface
/// (dependency arrow), and concrete gateways implement it (dashed arrow
/// with a hollow head in UML).
abstract interface class PaymentGateway {
  /// Returns true when the payment was accepted.
  bool charge(double amount);
}

/// A simple gateway used in the examples. Accepts any positive amount.
class CardGateway implements PaymentGateway {
  @override
  bool charge(double amount) => amount > 0;
}

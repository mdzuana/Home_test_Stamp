class FizzBuzzPrinter:
    def __init__(self, rules=((3, "Foo"), (5, "Bar"))):
        self.rules = rules

    def generate(self, max_n=100, reverse=True):
        angka = list(range(1, max_n + 1))
        if reverse:
            angka.reverse()
        return ", ".join(self._label(n) for n in angka if not self._is_prime(n))

    def _label(self, n):
        kata = "".join(w for d, w in self.rules if n % d == 0)
        return kata or str(n)

    @staticmethod
    def _is_prime(n):
        if n < 2:
            return False
        return all(n % i for i in range(2, int(n ** 0.5) + 1))


print(FizzBuzzPrinter().generate())
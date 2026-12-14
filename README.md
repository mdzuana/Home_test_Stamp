# FooBar Printer

This Python script prints numbers from 1 to 100, from 100 back down to 1.
Numbers that are prime are skipped. Composite numbers and `1` are replaced
with text according to the divisibility rules:

- Divisible by 3: `Foo`
- Divisible by 5: `Bar`
- Divisible by both 3 and 5: `FooBar`
- Not divisible by 3 or 5: the original number

## Algorithm

The script performs these steps:

1. Create numbers from `1` through `max_n`.
2. Reverse the list when `reverse=True`.
3. Check every number for primality.
4. Skip the number when it is prime.
5. Check its divisibility rules and join matching words.
6. Return all remaining values as one comma-separated string.

The prime check tests divisors from `2` through the square root of the
number. Numbers less than `2` are not considered prime.

## Run

Requirements: Python 3.

Open a terminal in this folder and run:

```text
python FooBar.py
```

The default call is:

```python
print(FooBarPrinter().generate())
```

This means `max_n=100` and `reverse=True`.

## Custom Use

You can change the range or order by calling `generate()` directly:

```python
printer = FooBarPrinter()

print(printer.generate(max_n=20, reverse=False))
```

The current rules can also be changed:

```python
printer = FooBarPrinter(rules=((2, "Even"), (3, "Three")))
print(printer.generate(max_n=20, reverse=False))
```

## Example Output

![FooBar Printer output](<Screenshot 2026-12-12 152559.png>)

# NVIDIA Week 1 results

Python 3.14.6. Commas separate inputs. Blank means pressing Enter. EOF means input ended. Output skips the prompts.

| File | Input | Expected | Actual | Result |
|---|---|---|---|---|
| odd_even.py | 0 | Even | Even | Pass |
| odd_even.py | -7 | Odd | Odd | Pass |
| odd_even.py | 12 | Even | Even | Pass |
| odd_even.py | abc | Enter a valid integer | Enter a valid integer | Pass |
| odd_even.py | blank | Enter a valid integer | Enter a valid integer | Pass |
| odd_even.py | 2.5 | Enter a valid integer | Enter a valid integer | Pass |
| odd_even.py | EOF | Enter a valid integer | Enter a valid integer | Pass |
| largest.py | 3,8,5 | 8 | 8 | Pass |
| largest.py | -3,-8,-5 | -3 | -3 | Pass |
| largest.py | 4,4,1 | 4 | 4 | Pass |
| largest.py | 0,1,2 | 2 | 2 | Pass |
| largest.py | abc | Enter a valid integer | Enter a valid integer | Pass |
| largest.py | blank | Enter a valid integer | Enter a valid integer | Pass |
| largest.py | 2.5 | Enter a valid integer | Enter a valid integer | Pass |
| largest.py | EOF | Enter a valid integer | Enter a valid integer | Pass |
| largest.py | 1,abc | Enter a valid integer | Enter a valid integer | Pass |
| largest.py | 1,2,EOF | Enter a valid integer | Enter a valid integer | Pass |
| factorial.py | 5 | 120 | 120 | Pass |
| factorial.py | 0 | 1 | 1 | Pass |
| factorial.py | -1 | Factorial requires a nonnegative integer | Factorial requires a nonnegative integer | Pass |
| factorial.py | abc | Enter a valid integer | Enter a valid integer | Pass |
| factorial.py | blank | Enter a valid integer | Enter a valid integer | Pass |
| factorial.py | 2.5 | Enter a valid integer | Enter a valid integer | Pass |
| factorial.py | EOF | Enter a valid integer | Enter a valid integer | Pass |
| factorial.py | 1559 | Maximum supported input is 1558 | Maximum supported input is 1558 | Pass |
| factorial.py | 2000 | Maximum supported input is 1558 | Maximum supported input is 1558 | Pass |
| natural_sum.py | 10 | 55 | 55 | Pass |
| natural_sum.py | 0 | 0 | 0 | Pass |
| natural_sum.py | -2 | Enter a nonnegative integer | Enter a nonnegative integer | Pass |
| natural_sum.py | abc | Enter a valid integer | Enter a valid integer | Pass |
| natural_sum.py | blank | Enter a valid integer | Enter a valid integer | Pass |
| natural_sum.py | 2.5 | Enter a valid integer | Enter a valid integer | Pass |
| natural_sum.py | EOF | Enter a valid integer | Enter a valid integer | Pass |
| prime.py | 1 | Not prime | Not prime | Pass |
| prime.py | 2 | Prime | Prime | Pass |
| prime.py | 49 | Not prime | Not prime | Pass |
| prime.py | 29 | Prime | Prime | Pass |
| prime.py | -5 | Not prime | Not prime | Pass |
| prime.py | abc | Enter a valid integer | Enter a valid integer | Pass |
| prime.py | blank | Enter a valid integer | Enter a valid integer | Pass |
| prime.py | 2.5 | Enter a valid integer | Enter a valid integer | Pass |
| prime.py | EOF | Enter a valid integer | Enter a valid integer | Pass |

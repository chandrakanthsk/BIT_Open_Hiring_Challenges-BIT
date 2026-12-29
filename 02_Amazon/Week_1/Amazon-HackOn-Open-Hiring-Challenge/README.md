# HackOn With Amazon (39) - Week 1

Practice using conditions and loops with whole numbers. Open PowerShell in this folder. Run `python reverse.py` or use another file below. Type one integer at each prompt and press Enter. Use small numbers.

| File | Idea | Input | Output | Time |
|---|---|---|---|---|
| [reverse.py](reverse.py) | Move the last digit to the result each time. | 123 | 321 | O(d) |
| [palindrome.py](palindrome.py) | Compare the number with its reverse. | 121 | Palindrome | O(d) |
| [digit_sum.py](digit_sum.py) | Add the digits without the sign. | 305 | 8 | O(d) |
| [fibonacci.py](fibonacci.py) | Add the last two terms to get the next. | 7 | 0<br>1<br>1<br>2<br>3<br>5<br>8 | O(n) |
| [table.py](table.py) | Multiply by 1 through 10. | 3 | 3 x 1 = 3 through 3 x 10 = 30 | O(1) |

Time counts basic steps. n is the input and d is the number of digits. O(1) means a fixed number of steps.

Fibonacci accepts 1 to 20578 terms. The upper limit keeps the output within the default Python digit limit per number. For invalid input, read the message and run the file again.

[See all test results](baseline_results.md)

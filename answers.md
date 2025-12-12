# CMPS 6100 Lab 04
## Answers

**Name:**____Morgan_Lyon_______


Place all written answers from `lab-04.md` here.

## Recurrences (1 pt ea.)

1. $T(n) = 3T(n/2) + n$

Theta(n^(log_2 3))

2. $T(n) = 2T(n/3) + 1$

Theta(n^(log_3 2))

3. $T(n) = 4T(n/16) + n^{1/4}$

Theta(n^(1/2))

4. $T(n) = T(n-1) + n$

Theta(n^2)

5. $T(n) = 3T(n/3) + n$

Theta(n * log_2 n)

6. $T(n) = 2T(n/2) + n^2$

Theta(n^2)

7. $T(n) = 4T(n/2) + n^2$

Theta(n^2 * log n)

8. $T(n) = 8T(n/2) + n^2$

Theta(n^3)

## Coding Problems Analysis

### Unimodal Max (2 pts)

12. Prove that your **Unimodal Max** algorithm runs in $O(\lg n)$ work by deriving the recurrence for your algorithm and solving it.

T(n) = T(ceil(n/2)) + c
T(1) = Theta(1)
T(n) = T(n/2) + c = T(n/4) + 2c => T(n/2^k) + k*c 
<= c*ceil(log2 n) = O(log n)
T(n) = Theta(log n)

## Sorting Analysis

14.  Use `print_results` to print a table of selection sort and merge sort's runtimes for each of the sizes: 

        `[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]`

|    n |   Selection Sort |   Merge Sort |
|------|------------------|--------------|
|  100 |            0.138 |        0.068 |
|  200 |            0.499 |        0.133 |
|  300 |            1.246 |        0.213 |
|  400 |            2.261 |        0.287 |
|  500 |            3.891 |        0.459 |
|  600 |            5.144 |        0.452 |
|  700 |            7.365 |        0.587 |
|  800 |            9.226 |        0.613 |
|  900 |           12.107 |        0.744 |
| 1000 |           15.489 |        0.770 |


15. Add plots for the runtimes of Selection Sort and Merge Sort for each of the following lists of sizes:

    1. `[10, 20, 30, 40, 50, 60, 70, 80, 90, 100]`

    2. `[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]`

    3. `[1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000]`

![Selection vs Merge (10–100)](sort_10_100.png "Selection vs Merge (10–100)")

![Selection vs Merge (100–1000)](sort_100_1000.png "Selection vs Merge (100–1000)")

![Selection vs Merge (1000–10000)](sort_1000_10000.png "Selection vs Merge (1000–10000)")

16. Do your results match your expectations? That is, are the trends that you see between the Selection Sort and Merge Sort's runtimes what you expected? Why or why not?

Yes, since selection sort is O(n^2) it grows quadratically and take much longer as the size grows compared to merge sort. Since merge sort grows ~O(nlogn), increasing the list size makes only a slight change in run time. 

17. How long does it take your computer to sort lists of sizes `[1000, 10000, 100000]` using Selection Sort and Merge Sort? Based on this, how long would you expect Selection Sort to take to sort a list of size 1,000,000? Express this in minutes, hours, or days, which ever is the appropriate scale. How long does it take Merge Sort to sort a list of 1,000,000?
n=1000: selection=15.09 ms, merge=0.80 ms
n=10000: selection=1473.17 ms, merge=9.61 ms
n=100000: selection=151030.72 ms, merge=111.86 ms

based on this data, I would guess that selection sort for 1,000,000 would take around 15 million milliseconds which would be a little bit over 4 hours

for merge sort for 1,000,000 I would guess around 1,200 ms or 1.2 seconds. 

# Sortcraft

[![CI](https://github.com/NebulaStack-prog/Sortcraft/actions/workflows/ci.yml/badge.svg)](https://github.com/NebulaStack-prog/Sortcraft/actions/workflows/ci.yml)

> Sorting Algorithms • Complexity Analysis • Python

**NS-I002 | Olymp | Phase III**

Sortcraft is an educational collection of sorting algorithms developed within the NESTIMS ecosystem. It connects algorithmic theory, asymptotic analysis and practical Python implementations for exam preparation and competitive programming.

## 0. Fundamentals

Sorting rearranges elements into a specified order. All implementations here sort in ascending order, mutate the supplied list and return the same list. They accept empty lists and duplicates.

### Asymptotic notation

- **O(f(n))** – asymptotic upper bound.
- **Ω(f(n))** – asymptotic lower bound.
- **Θ(f(n))** – tight asymptotic bound, both upper and lower.
- **Best / average / worst case** – minimum, expected and maximum running time under the stated input assumptions.
- **Auxiliary space** – additional memory, excluding the input list but including buffers and recursion stacks.
- **Stable sort** – preserves the original relative order of equal keys.
- **In-place sort** – uses O(1) auxiliary storage in the strict sense. Quicksort is often called in-place because it partitions without an auxiliary array, although its recursion stack uses O(log n).

Unless stated otherwise, n is the number of elements, comparisons and fixed-size arithmetic are assumed to take constant time, and average-case comparison bounds refer to uniformly random permutations of distinct keys.

### Complexity overview

Unmarked time expressions denote Θ bounds. The space column gives worst-case O bounds. Empty and singleton inputs are handled separately; asymptotic bounds concern large n.

| Algorithm | Best | Average / Expected | Worst | Auxiliary space | Stable | In-place |
|---|---|---|---|---|:---:|:---:|
| Bubble Sort | n | n² | n² | O(1) | Yes | Yes |
| Selection Sort | n² | n² | n² | O(1) | No | Yes |
| Insertion Sort | n | n² | n² | O(1) | Yes | Yes |
| Cocktail Shaker Sort | n | n² | n² | O(1) | Yes | Yes |
| Gnome Sort | n | n² | n² | O(1) | Yes | Yes |
| Comb Sort | n log n | O(n²)* | O(n²)* | O(1) | No | Yes |
| Shell Sort | n log n | O(n²)* | n² | O(1) | No | Yes |
| Merge Sort | n log n | n log n | n log n | O(n) | Yes | No |
| Quick Sort | n† | n log n† | n² | O(log n) | No | Yes‡ |
| Heap Sort | n† | n log n | n log n | O(1) | No | Yes |
| Counting Sort | n + k | n + k | n + k | O(n + k) | Yes | No |
| Radix Sort | d(n + b) | d(n + b) | d(n + b) | O(n + b) | Yes | No |
| Bucket Sort | n | n§ | n² | O(n) | Yes | No |
| Python Built-in Sort (TimSort family) | n | n log n | n log n | O(n) | Yes | No |

*\* Conservative upper bounds, not asserted tight average-case results; Shell sort uses the halving gap sequence.*

*† Quicksort: best case with duplicates is Θ(n), expected Θ(n log n) for distinct keys over random pivots. Heap sort: the shown implementation is linear on all-equal data.*

*‡ Quicksort partitions in-place but uses O(log n) stack space.*

*§ Expected linear time for independent uniform values in [0, 1).*

**Parameters:** k is the range of integer keys (maximum − minimum + 1); b is the radix (10 in the implementation); d is the number of digit passes (at least one). These parameters matter for non-comparison sorts.

### Why some sorting algorithms are faster

Any comparison-based sorting algorithm requires Ω(n log n) comparisons in the worst case on distinct arbitrary keys: there are n! possible permutations, and a binary comparison decision tree needs at least log₂(n!) levels.

Counting, radix and bucket sort can avoid this lower bound because they exploit assumptions about keys instead of relying exclusively on comparisons. They are not universally linear-time sorting algorithms.

## 1. Bubble Sort

Repeatedly compares neighboring elements and swaps them if they are out of order. An early-exit flag avoids unnecessary passes.

### Implementation

```python
def bubble_sort(a):
    for end in range(len(a) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                swapped = True
        if not swapped:
            break
    return a
```

### Examples

```python
data = [5, -2, 4, 1, 4]
print(bubble_sort(data))  # [-2, 1, 4, 4, 5]
```

### How It Works

1. Scan the unsorted prefix from left to right.
2. Swap adjacent inverted elements.
3. The largest remaining element reaches the end of the prefix.
4. Stop when a pass performs no swaps.

### Complexity

- **Best case:** Θ(n).
- **Average / expected case:** Θ(n²).
- **Worst case:** Θ(n²).
- **Auxiliary space:** O(1).
- **Stable:** Yes.
- **In-place:** Yes.

**Note:** After each pass, the suffix is sorted and in its final position. A sorted input requires only one pass.

## 2. Selection Sort

Finds the smallest remaining element and places it at the next position in the sorted prefix.

### Implementation

```python
def selection_sort(a):
    for i in range(len(a) - 1):
        m = i
        for j in range(i + 1, len(a)):
            if a[j] < a[m]:
                m = j
        if m != i:
            a[i], a[m] = a[m], a[i]
    return a
```

### Examples

```python
data = [5, -2, 4, 1, 4]
print(selection_sort(data))  # [-2, 1, 4, 4, 5]
```

### How It Works

1. Select the first unsorted position.
2. Search the remaining suffix for its minimum.
3. Swap the minimum into the selected position.
4. Repeat until the array is sorted.

### Complexity

- **Best case:** Θ(n²).
- **Average / expected case:** Θ(n²).
- **Worst case:** Θ(n²).
- **Auxiliary space:** O(1).
- **Stable:** No.
- **In-place:** Yes.

**Note:** Always performs n(n−1)/2 comparisons, even on sorted input. Useful when minimizing the number of swaps matters.

## 3. Insertion Sort

Builds a sorted prefix by inserting each new element into its correct position.

### Implementation

```python
def insertion_sort(a):
    for i in range(1, len(a)):
        x = a[i]
        j = i - 1
        while j >= 0 and a[j] > x:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = x
    return a
```

### Examples

```python
data = [5, -2, 4, 1, 4]
print(insertion_sort(data))  # [-2, 1, 4, 4, 5]
```

### How It Works

1. Save the next element.
2. Shift larger elements of the sorted prefix one position to the right.
3. Insert the saved element into the resulting gap.
4. Extend the sorted prefix by one.

### Complexity

- **Best case:** Θ(n).
- **Average / expected case:** Θ(n²).
- **Worst case:** Θ(n²).
- **Auxiliary space:** O(1).
- **Stable:** Yes.
- **In-place:** Yes.

**Note:** Time is Θ(n + I), where I is the number of inversions. Especially effective for small or nearly sorted arrays.

## 4. Cocktail Shaker Sort

A bidirectional variant of bubble sort that alternates forward and backward passes.

### Implementation

```python
def cocktail_sort(a):
    left, right = 0, len(a) - 1
    while left < right:
        swapped = False
        for i in range(left, right):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                swapped = True
        if not swapped:
            break
        right -= 1
        swapped = False
        for i in range(right, left, -1):
            if a[i - 1] > a[i]:
                a[i - 1], a[i] = a[i], a[i - 1]
                swapped = True
        if not swapped:
            break
        left += 1
    return a
```

### Examples

```python
data = [5, -2, 4, 1, 4]
print(cocktail_sort(data))  # [-2, 1, 4, 4, 5]
```

### How It Works

1. Move the largest remaining element to the right.
2. Shrink the right boundary.
3. Move the smallest remaining element to the left.
4. Shrink the left boundary; stop if a pass makes no swaps.

### Complexity

- **Best case:** Θ(n).
- **Average / expected case:** Θ(n²).
- **Worst case:** Θ(n²).
- **Auxiliary space:** O(1).
- **Stable:** Yes.
- **In-place:** Yes.

**Note:** Can move small elements near the right end faster than ordinary bubble sort, but remains quadratic on average and in the worst case.

## 5. Gnome Sort

Sorts by walking through the array and stepping backward whenever neighboring elements must be exchanged.

### Implementation

```python
def gnome_sort(a):
    i = 1
    while i < len(a):
        if i == 0 or a[i - 1] <= a[i]:
            i += 1
        else:
            a[i - 1], a[i] = a[i], a[i - 1]
            i -= 1
    return a
```

### Examples

```python
data = [5, -2, 4, 1, 4]
print(gnome_sort(data))  # [-2, 1, 4, 4, 5]
```

### How It Works

1. Start at index 1.
2. Move forward when the current pair is ordered.
3. Otherwise swap the pair and move backward.
4. Continue until the index reaches the end.

### Complexity

- **Best case:** Θ(n).
- **Average / expected case:** Θ(n²).
- **Worst case:** Θ(n²).
- **Auxiliary space:** O(1).
- **Stable:** Yes.
- **In-place:** Yes.

**Note:** Each swap removes exactly one inversion. Its running time is Θ(n + I).

## 6. Comb Sort

Improves bubble sort by comparing elements separated by a shrinking gap instead of only adjacent elements.

### Implementation

```python
def comb_sort(a):
    gap = len(a)
    swapped = True
    while gap > 1 or swapped:
        gap = max(1, gap * 10 // 13)
        swapped = False
        for i in range(len(a) - gap):
            if a[i] > a[i + gap]:
                a[i], a[i + gap] = a[i + gap], a[i]
                swapped = True
    return a
```

### Examples

```python
data = [5, -2, 4, 1, 4]
print(comb_sort(data))  # [-2, 1, 4, 4, 5]
```

### How It Works

1. Start with a gap equal to the array length.
2. Shrink the gap by approximately 1.3.
3. Compare and swap pairs separated by that gap.
4. Continue with gap 1 until a pass makes no swaps.

### Complexity

- **Best case:** Θ(n log n).
- **Average / expected case:** O(n²).
- **Worst case:** O(n²).
- **Auxiliary space:** O(1).
- **Stable:** No.
- **In-place:** Yes.

**Note:** The geometric gap sequence requires Θ(log n) passes before reaching 1. Quadratic time is a safe upper bound; no tight average-case formula is asserted for this implementation.

## 7. Shell Sort

Generalizes insertion sort by first sorting elements separated by a gap, then gradually reducing the gap to one.

### Implementation

```python
def shell_sort(a):
    gap = len(a) // 2
    while gap:
        for i in range(gap, len(a)):
            x = a[i]
            j = i
            while j >= gap and a[j - gap] > x:
                a[j] = a[j - gap]
                j -= gap
            a[j] = x
        gap //= 2
    return a
```

### Examples

```python
data = [5, -2, 4, 1, 4]
print(shell_sort(data))  # [-2, 1, 4, 4, 5]
```

### How It Works

1. Start with gap n // 2.
2. Perform insertion sort on every gap-separated subsequence.
3. Halve the gap.
4. Finish with ordinary insertion sort at gap 1.

### Complexity

- **Best case:** Θ(n log n).
- **Average / expected case:** O(n²).
- **Worst case:** Θ(n²).
- **Auxiliary space:** O(1).
- **Stable:** No.
- **In-place:** Yes.

**Note:** Complexity depends on the gap sequence. These bounds apply to the original halving sequence, not every Shell sort variant. The average-case entry is a conservative upper bound.

## 8. Merge Sort

A divide-and-conquer algorithm that sorts two halves independently and merges them into one ordered sequence.

### Implementation

```python
def merge_sort(a):
    buf = [None] * len(a)

    def sort(lo, hi):
        if hi - lo <= 1:
            return
        mid = (lo + hi) // 2
        sort(lo, mid)
        sort(mid, hi)
        i, j = lo, mid
        for k in range(lo, hi):
            if i < mid and (j >= hi or a[i] <= a[j]):
                buf[k] = a[i]
                i += 1
            else:
                buf[k] = a[j]
                j += 1
        for k in range(lo, hi):
            a[k] = buf[k]

    sort(0, len(a))
    return a
```

### Examples

```python
data = [5, -2, 4, 1, 4]
print(merge_sort(data))  # [-2, 1, 4, 4, 5]
```

### How It Works

1. Allocate a temporary buffer.
2. Recursively divide the array into halves.
3. Merge the two sorted halves, choosing the left element on ties.
4. Copy the merged range back into the array.

### Complexity

- **Best case:** Θ(n log n).
- **Average / expected case:** Θ(n log n).
- **Worst case:** Θ(n log n).
- **Auxiliary space:** O(n).
- **Stable:** Yes.
- **In-place:** No.

**Note:** The recurrence T(n) = 2T(n/2) + Θ(n) gives Θ(n log n). This implementation uses Θ(n) auxiliary memory and Θ(log n) recursion depth.

## 9. Quick Sort

Randomized three-way quicksort partitions elements around a pivot into smaller, equal and larger groups.

### Implementation

```python
import random

def quick_sort(a, seed=None):
    rng = random.Random(seed)

    def sort(lo, hi):
        while lo < hi:
            pivot = a[rng.randrange(lo, hi + 1)]
            lt, i, gt = lo, lo, hi
            while i <= gt:
                if a[i] < pivot:
                    a[lt], a[i] = a[i], a[lt]
                    lt += 1
                    i += 1
                elif a[i] > pivot:
                    a[i], a[gt] = a[gt], a[i]
                    gt -= 1
                else:
                    i += 1
            if lt - lo < hi - gt:
                sort(lo, lt - 1)
                lo = gt + 1
            else:
                sort(gt + 1, hi)
                hi = lt - 1

    sort(0, len(a) - 1)
    return a
```

### Examples

```python
data = [5, -2, 4, 1, 4]
print(quick_sort(data, seed=42))  # [-2, 1, 4, 4, 5]
```

### How It Works

1. Choose a random pivot.
2. Partition the current interval into three groups.
3. Recursively sort the smaller outer group.
4. Continue iteratively with the larger group; equal elements need no further processing.

### Complexity

- **Best case:** Θ(n).
- **Average / expected case:** Θ(n log n).
- **Worst case:** Θ(n²).
- **Auxiliary space:** O(log n).
- **Stable:** No.
- **In-place:** Yes (partitioning only; stack uses O(log n)).

**Note:** Expected Θ(n log n) for distinct keys over random pivots; worst Θ(n²) for repeatedly unbalanced partitions. All-equal input takes Θ(n); best case for distinct keys is Θ(n log n). Recursing on the smaller side bounds the stack by O(log n), even in the worst case.

## 10. Heap Sort

Uses a binary max-heap to extract the largest element repeatedly.

### Implementation

```python
def heap_sort(a):
    def sift(root, end):
        while 2 * root + 1 < end:
            child = 2 * root + 1
            if child + 1 < end and a[child] < a[child + 1]:
                child += 1
            if a[root] >= a[child]:
                break
            a[root], a[child] = a[child], a[root]
            root = child

    n = len(a)
    for i in range(n // 2 - 1, -1, -1):
        sift(i, n)
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        sift(0, end)
    return a
```

### Examples

```python
data = [5, -2, 4, 1, 4]
print(heap_sort(data))  # [-2, 1, 4, 4, 5]
```

### How It Works

1. Build a max-heap from the input in Θ(n) time.
2. Swap the root (maximum) with the final element of the heap.
3. Reduce the heap size by one.
4. Restore the heap property by sifting the new root downward.

### Complexity

- **Best case:** Θ(n).
- **Average / expected case:** Θ(n log n).
- **Worst case:** Θ(n log n).
- **Auxiliary space:** O(1).
- **Stable:** No.
- **In-place:** Yes.

**Note:** Extraction costs O(log n) per element. Worst-case time is Θ(n log n). For this early-exit sift, all-equal input takes Θ(n); average time for distinct random keys is Θ(n log n).

## 11. Counting Sort

Sorts integer keys by counting their frequencies instead of comparing pairs.

### Implementation

```python
def counting_sort(a):
    if not a:
        return a
    low, high = min(a), max(a)
    count = [0] * (high - low + 1)
    for x in a:
        count[x - low] += 1
    total = 0
    for i, c in enumerate(count):
        count[i] = total
        total += c
    out = [None] * len(a)
    for x in a:
        i = x - low
        out[count[i]] = x
        count[i] += 1
    a[:] = out
    return a
```

### Examples

```python
data = [5, -2, 4, 1, 4]
print(counting_sort(data))  # [-2, 1, 4, 4, 5]
```

### How It Works

1. Find the minimum and maximum keys.
2. Count occurrences using an offset from the minimum.
3. Convert counts into starting positions with prefix sums.
4. Place elements in the output in original order.

### Complexity

- **Best case:** Θ(n + k).
- **Average / expected case:** Θ(n + k).
- **Worst case:** Θ(n + k).
- **Auxiliary space:** O(n + k).
- **Stable:** Yes.
- **In-place:** No.

**Note:** k = max(a) − min(a) + 1 is the key range. Handles negative integers and duplicates. Avoid when k is very large relative to n: the count array requires Θ(k) memory.

## 12. Radix Sort

Least-significant-digit radix sort processes integer keys digit by digit using stable counting passes.

### Implementation

```python
def radix_sort(a):
    if not a:
        return a
    low = min(a)
    largest = max(a) - low
    exp = 1
    while True:
        count = [0] * 10
        for x in a:
            count[((x - low) // exp) % 10] += 1
        total = 0
        for i, c in enumerate(count):
            count[i] = total
            total += c
        out = [None] * len(a)
        for x in a:
            digit = ((x - low) // exp) % 10
            out[count[digit]] = x
            count[digit] += 1
        a[:] = out
        if largest // exp < 10:
            break
        exp *= 10
    return a
```

### Examples

```python
data = [5, -2, 4, 1, 4]
print(radix_sort(data))  # [-2, 1, 4, 4, 5]
```

### How It Works

1. Shift integer keys by the minimum to support negative values.
2. Sort stably by the least significant digit.
3. Repeat for progressively more significant digits.
4. After processing every digit, the full keys are sorted.

### Complexity

- **Best case:** Θ(d(n + b)).
- **Average / expected case:** Θ(d(n + b)).
- **Worst case:** Θ(d(n + b)).
- **Auxiliary space:** O(n + b).
- **Stable:** Yes.
- **In-place:** No.

**Note:** b = radix (10 here), d = max(1, number of base-b digits of max(a) − min(a)). Linear in n when b and d are bounded. Arbitrary-size Python integers have additional arithmetic costs.

## 13. Bucket Sort

Distributes values among buckets, sorts each bucket and concatenates them in order.

### Implementation

```python
# Uses insertion_sort from section 3.
def bucket_sort(a):
    n = len(a)
    if n == 0:
        return a
    if any(not (0 <= x < 1) for x in a):
        raise ValueError("Bucket sort requires 0 <= x < 1")
    buckets = [[] for _ in range(n)]
    for x in a:
        buckets[min(n - 1, int(x * n))].append(x)
    i = 0
    for bucket in buckets:
        insertion_sort(bucket)
        for x in bucket:
            a[i] = x
            i += 1
    return a
```

### Examples

```python
data = [0.42, 0.1, 0.75, 0.1, 0.0]
print(bucket_sort(data))  # [0.0, 0.1, 0.1, 0.42, 0.75]
```

### How It Works

1. Create n buckets for n input values.
2. Place each value x in bucket floor(n*x).
3. Sort each bucket using stable insertion sort.
4. Concatenate the sorted buckets.

### Complexity

- **Best case:** Θ(n).
- **Average / expected case:** Θ(n).
- **Worst case:** Θ(n²).
- **Auxiliary space:** O(n).
- **Stable:** Yes.
- **In-place:** No.

**Note:** This implementation requires finite numeric values in [0, 1). Expected Θ(n) time assumes independent uniformly distributed values, since expected bucket occupancy stays small. If all values fall into one bucket in reverse order, time is Θ(n²).

## 14. Python Built-in Sort (TimSort family)

Python's stable adaptive built-in sorting operation exploits already ordered runs and merges them efficiently.

### Implementation

```python
def python_sort(a):
    a.sort()
    return a
```

### Examples

```python
data = [5, -2, 4, 1, 4]
print(python_sort(data))  # [-2, 1, 4, 4, 5]
```

### How It Works

1. Detect existing ascending or descending runs.
2. Extend short runs using insertion-based sorting.
3. Merge runs according to the implementation's merge policy.
4. Preserve the relative order of equal keys.

### Complexity

- **Best case:** Θ(n).
- **Average / expected case:** Θ(n log n).
- **Worst case:** Θ(n log n).
- **Auxiliary space:** O(n).
- **Stable:** Yes.
- **In-place:** No.

**Note:** The wrapper delegates to list.sort(); it is not a from-scratch TimSort implementation. Bounds describe CPython's adaptive stable sort: best Θ(n), worst Θ(n log n), average Θ(n log n) on random distinct input, O(n) worst-case auxiliary space. Merge policy can vary by Python version.

## 15. Choosing an Algorithm

| Situation | Recommended approach |
|---|---|
| General Python programming | list.sort() or sorted() |
| Small or nearly sorted input | Insertion sort |
| Stable comparison sort with guaranteed n log n time | Merge sort |
| Low-memory comparison sort with guaranteed n log n worst case | Heap sort |
| Efficient partitioning and many equal keys | Three-way quicksort |
| Integer keys with a small range | Counting sort |
| Bounded-length integer keys | Radix sort |
| Approximately uniform values in [0, 1) | Bucket sort |

Python's built-in `list.sort()` mutates the original list; `sorted()` creates a new list. Both support `key=` and `reverse=`. Prefer built-ins for normal exam and contest tasks unless implementing a specific sorting algorithm is required.

## Running the Implementations

All functions are available in [sorts.py](sorts.py). No third-party dependencies are required.

```python
from sorts import merge_sort, quick_sort

data = [9, 3, 5, 1, 3]
print(merge_sort(data.copy()))
print(quick_sort(data.copy(), seed=42))
# [1, 3, 3, 5, 9]
```

Run the automated tests:

```bash
python -m unittest discover -s tests -v
```

## Explore NESTIMS

- [Olymp](https://github.com/NebulaStack-prog/NebulaStack-Olymp)
- [For Exam – NS-I001](https://github.com/NebulaStack-prog/For-Exam)
- [HELLO-USER](https://github.com/NebulaStack-prog/HELLO-USER)

> Built through logic. Strengthened through practice.

© NESTIMS

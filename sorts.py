"""Sortcraft — NS-I002. Educational ascending sorting algorithms.

All functions mutate and return the input list. Counting and radix sort
require integer keys; bucket sort requires values in [0, 1).
"""
import random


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


def selection_sort(a):
    for i in range(len(a) - 1):
        m = i
        for j in range(i + 1, len(a)):
            if a[j] < a[m]:
                m = j
        if m != i:
            a[i], a[m] = a[m], a[i]
    return a


def insertion_sort(a):
    for i in range(1, len(a)):
        x = a[i]
        j = i - 1
        while j >= 0 and a[j] > x:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = x
    return a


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


def gnome_sort(a):
    i = 1
    while i < len(a):
        if i == 0 or a[i - 1] <= a[i]:
            i += 1
        else:
            a[i - 1], a[i] = a[i], a[i - 1]
            i -= 1
    return a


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


def python_sort(a):
    a.sort()
    return a

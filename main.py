"""
CMPS 6100  Lab 4
Author: Morgan Lyon
"""

## Add any imports here
import tabulate
import matplotlib.pyplot as plt
import time
import math


def unimodal_max(lst):
    lo, hi = 0, len(lst) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if lst[mid] < lst[mid + 1]:
            lo = mid + 1       
        else:
            hi = mid            
    return lst[lo]  

def test_unimodal_max():
    lst = [4, 5, 7, 6, 3, 2, 1, 0]
    assert(unimodal_max(lst) == 7)
    lst = [1, 2, 3, 4, 5, 6, 7, 8]
    assert(unimodal_max(lst) == 8)
    lst = [9, 8, 7, 6, 5, 4, 3, 2]
    assert(unimodal_max(lst) == 9)

###########    ###########
###  Sorting Analysis  ###
###########    ###########


def selection_sort(L):
    """ done. """
    lst = list(L)
    # For every position in the list
    for position in range(len(lst)):

        # find the minimum element from that position to the end
        minimum_element_index = position 
        for index in range(position,len(lst)):
            element = lst[index]
            # if the current element is smaller than the smallest found so far
            if element < lst[minimum_element_index]:
                # update the minimum element index
                minimum_element_index = index

        # and swap it into position
        lst[position], lst[minimum_element_index] = lst[minimum_element_index], lst[position]
    return lst

def merge_sort(lst):
    """ done. """
    if len(lst) == 1 or len(lst) == 0:
        return lst
    
    mid = len(lst) // 2
    left = merge_sort(lst[:mid])
    right = merge_sort(lst[mid:])

    return merge(left, right)

def merge(left, right):
    """
    Merge two sorted lists, left and right, into one sorted list.
    This function is implemented iteratively to avoid recursion depth
    issues.

    done.
    """
    merged_list = []
    l = 0
    r = 0
    # Repeatedly move the smallest of left and right to the new list
    while l < len(left) and r < len(right):
        if left[l] <= right[r]:
            merged_list.append(left[l])
            l += 1
        else:
            merged_list.append(right[r])
            r += 1
    # There will only be elements left in one of the original two lists.

    # Append the remains of left (l..end) on to the new list.
    merged_list.extend(left[l:])
    # Append the remains of right (r..end) on to the new list.
    merged_list.extend(right[r:])
    return merged_list

def is_sorted(lst):
    for i in range(len(lst) - 1):
        if lst[i] > lst[i + 1]:
            return False
    return True

def test_is_sorted():
    """ done. """
    assert is_sorted([])
    assert is_sorted([1])
    assert is_sorted([1,2])
    assert not is_sorted([2,1])

    assert is_sorted([1,2,3,4,5])
    assert not is_sorted([1,2,3,5,4])
    assert not is_sorted([5,4,3,2,1])
    assert not is_sorted([2,3,1,5,4])

def test_selection_sort():
    """ done. """
    assert is_sorted(selection_sort([]))# == []
    assert is_sorted(selection_sort([101]))# == [101]
    assert is_sorted(selection_sort([1,2,3,4,5]))# == [1,2,3,4,5]
    assert is_sorted(selection_sort([5,4,3,2,1]))# == [1,2,3,4,5]
    assert is_sorted(selection_sort([2,3,1,5,4]))# == [1,2,3,4,5]

def test_merge_sort():
    """ done. """
    assert is_sorted(merge_sort([]))# == []
    assert is_sorted(merge_sort([101]))# == [101]
    assert is_sorted(merge_sort([101, 99]))# == [99, 101]
    assert is_sorted(merge_sort([101, 99, 97]))# == [97, 99, 101]
    assert is_sorted(merge_sort([1,2,3,4,5]))# == [1,2,3,4,5]
    assert is_sorted(merge_sort([5,4,3,2,1]))# == [1,2,3,4,5]
    assert is_sorted(merge_sort([2,3,1,5,4]))# == [1,2,3,4,5]

def get_sorting_time(sort_fn, lst):
    data = list(lst)
    start = time.time()
    sort_fn(data)
    end = time.time()
    return (end - start) * 1000.0

def benchmark_sorting_algs(sizes=[ 1000,  2000,  3000,  4000,  5000,  6000,  7000,  8000,  9000, 10000, 
                                  11000, 12000, 13000, 14000, 15000, 16000, 17000, 18000, 19000, 20000]):
    results = []
    for n in sizes:
        lst = list(range(n, 0, -1))  
        sel_time = get_sorting_time(selection_sort, lst)
        merge_time = get_sorting_time(merge_sort, lst)
        results.append((n, sel_time, merge_time))
    return results

def print_results(results):
    """ done """
    print(tabulate.tabulate(results,
        headers=['n', 'Selection Sort', 'Merge Sort'],
        floatfmt=".3f",
        tablefmt="github"
    ))
sizes = [100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]
results = benchmark_sorting_algs(sizes)
print_results(results)

def plot_benchmarks(sizes, title, filename=None):
    results = benchmark_sorting_algs(sizes)
    n = [row[0] for row in results]
    sel = [row[1] for row in results]
    mer = [row[2] for row in results]

    plt.figure()
    plt.plot(n, sel, marker='o', linewidth=2, label='Selection Sort')
    plt.plot(n, mer, marker='o', linewidth=2, label='Merge Sort')
    plt.title(title)
    plt.xlabel('n (list size)')
    plt.ylabel('time (ms)')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    if filename:
        plt.savefig(filename, dpi=150)
        plt.close()
    else:
        plt.show()

    sizes1 = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
    sizes2 = [100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]
    sizes3 = [1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000]

    plot_benchmarks(sizes1, "Runtime vs n (10–100)", filename="sort_10_100.png")
    plot_benchmarks(sizes2, "Runtime vs n (100–1000)", filename="sort_100_1000.png")
    plot_benchmarks(sizes3, "Runtime vs n (1000–10000)", filename="sort_1000_10000.png")

for n in (1000, 10000, 100000):
    lst = list(range(n, 0, -1))
    t_sel = get_sorting_time(selection_sort, lst)
    t_mer = get_sorting_time(merge_sort, lst)
    print(f"n={n}: selection={t_sel:.2f} ms, merge={t_mer:.2f} ms")
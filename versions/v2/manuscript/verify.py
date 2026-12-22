"""Enumerate the transfers and certify Perron-ratio bounds for n = 4, 5."""

from fractions import Fraction
from math import comb


def proper_vectors(order):
    def size(face):
        return bin(face).count("1")
    faces = sorted(range(1 << order), key=size)
    optional = [face for face in faces if size(face) >= 2]
    present = {face for face in faces if size(face) <= 1}
    counts = [1, order] + [0] * (order - 1)
    vectors = set()

    def visit(index):
        if index == len(optional):
            vectors.add(tuple(counts))
            return
        face = optional[index]
        visit(index + 1)
        if all(face ^ (1 << bit) in present for bit in range(order) if face & (1 << bit)):
            degree = size(face)
            counts[degree] += 1
            present.add(face)
            visit(index + 1)
            present.remove(face)
            counts[degree] -= 1

    visit(0)
    return vectors


def lattice_vectors(capacities):
    def visit(prefix):
        degree = len(prefix)
        if degree == len(capacities):
            yield prefix
            return
        bound = prefix[-1] * capacities[degree] // capacities[degree - 1]
        for value in range(bound + 1):
            yield from visit(prefix + (value,))

    return set(visit((1, capacities[1])))


def transfer(vectors, capacities, gap):
    order = len(capacities) - 1
    matrix = [[0] * order for _ in range(order)]
    for vector in vectors:
        top = max(index for index, count in enumerate(vector) if count)
        deficiency = next((index for index, (count, cap) in enumerate(zip(vector, capacities))
                           if count < cap), order + 1)
        for row in range(1, order + 1):
            if row < deficiency + gap:
                matrix[row - 1][top - 1] += 1
    return matrix


def apply(matrix, vector):
    return [sum(entry * coordinate for entry, coordinate in zip(row, vector)) for row in matrix]


def perron_bounds(matrix):
    vector = [1] * len(matrix)
    for _ in range(40):
        vector = apply(matrix, vector)
    assert min(vector) > 0
    ratios = [Fraction(next_value, value) for next_value, value in zip(apply(matrix, vector), vector)]
    return min(ratios), max(ratios)


def decimals_outward(low, high, places=6):
    scale = 10 ** places
    lower = low.numerator * scale // low.denominator
    upper = -((-high.numerator * scale) // high.denominator)
    return tuple(f'{value // scale}.{value % scale:0{places}d}' for value in (lower, upper))


def multiply(a, b):
    return [[sum(x*y for x, y in zip(row, column)) for column in zip(*b)] for row in a]


def blocks(proper, lattice, capacities):
    n = len(capacities) - 1
    pairs = [(transfer(proper, capacities, d), transfer(lattice, capacities, d))
             for d in range(1, n)]
    identity = [[int(i == j) for j in range(n)] for i in range(n)]
    unit_a = unit_b = identity
    for _ in range(n):
        unit_a = multiply(unit_a, pairs[0][0])
        unit_b = multiply(unit_b, pairs[0][1])
        assert unit_a[-1][0] == unit_b[-1][0]

    bound = len(lattice)**(n + 1)
    def visit(a, b, remaining):
        if remaining:
            return sum(visit(multiply(a, x), multiply(b, y), remaining-1) for x, y in pairs)
        for row_a, row_b in zip(a, b):
            for x, y in zip(row_a, row_b):
                assert 0 < x < y <= bound and x*bound <= y*(bound-1)
        return 1

    total = visit(identity, identity, n+1)
    assert total == (n-1)**(n+1)
    print(f'  Strict comparison for all {total} gap classes of length {n+1}.')
    print(f'  Equal unit-gap entries ({n},1) through length {n}.')




def main():
    for order, expected_counts in ((4, (16, 20)), (5, (70, 162))):
        capacities = tuple(comb(order, degree) for degree in range(order + 1))
        proper = proper_vectors(order)
        lattice = lattice_vectors(capacities)
        assert (len(proper), len(lattice)) == expected_counts
        assert proper < lattice and (1, order, 2, 1) + (0,) * (order - 3) in lattice - proper
        print(f'n = {order}: |S_n| = {len(proper)}, |L_n| = {len(lattice)}')
        blocks(proper, lattice, capacities)
        for gap in range(1, order):
            first = transfer(proper, capacities, gap)
            second = transfer(lattice, capacities, gap)
            assert all(left <= right for row1, row2 in zip(first, second)
                       for left, right in zip(row1, row2))
            assert first[0][2] < second[0][2]
            low_first, high_first = perron_bounds(first)
            low_second, high_second = perron_bounds(second)
            low, high = low_first / high_second, high_first / low_second
            assert 0 < low <= high < 1
            lower, upper = decimals_outward(low, high)
            suffix = ' (all larger gaps)' if gap == order - 1 else ''
            print(f'  delta = {gap}{suffix}: entry (1,3) {first[0][2]} < {second[0][2]}; '
                  f'Perron ratio in [{lower}, {upper}]')


if __name__ == '__main__':
    main()

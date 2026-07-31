def matrix_chain_order(dims):
    """
    Matrix Chain Multiplication using Dynamic Programming

    dims: List of matrix dimensions
    Matrix Ai has dimensions dims[i-1] x dims[i]

    Time Complexity: O(n^3)
    Space Complexity: O(n^2)
    """

    n = len(dims) - 1

    # DP table for minimum multiplication cost
    m = [[0] * (n + 1) for _ in range(n + 1)]

    # Table to store optimal split points
    s = [[0] * (n + 1) for _ in range(n + 1)]

    # l = chain length
    for l in range(2, n + 1):
        for i in range(1, n - l + 2):
            j = i + l - 1
            m[i][j] = float("inf")

            for k in range(i, j):
                cost = (
                    m[i][k]
                    + m[k + 1][j]
                    + dims[i - 1] * dims[k] * dims[j]
                )

                if cost < m[i][j]:
                    m[i][j] = cost
                    s[i][j] = k

    return m, s


def print_optimal_parens(s, i, j):
    """Print the optimal parenthesization."""

    if i == j:
        return f"A{i}"

    k = s[i][j]

    left = print_optimal_parens(s, i, k)
    right = print_optimal_parens(s, k + 1, j)

    return f"({left} × {right})"


def print_dp_table(m, n):
    """Print the DP cost table."""

    print("\nDP Cost Table (m[i][j])\n")

    print("{:<6}".format(""), end="")
    for j in range(1, n + 1):
        print("{:>10}".format(f"A{j}"), end="")
    print()

    for i in range(1, n + 1):
        print("{:<6}".format(f"A{i}"), end="")

        for j in range(1, n + 1):
            if j < i:
                print("{:>10}".format("---"), end="")
            else:
                print("{:>10}".format(m[i][j]), end="")
        print()


# -------------------------------
# Example
# -------------------------------

# A1 = 10×30
# A2 = 30×5
# A3 = 5×60
# A4 = 60×10

dims = [10, 30, 5, 60, 10]

n = len(dims) - 1

print("Matrix Dimensions:\n")

for i in range(n):
    print(f"A{i+1}: {dims[i]} × {dims[i+1]}")

m, s = matrix_chain_order(dims)

print("\nMinimum Scalar Multiplications:", m[1][n])

print("Optimal Parenthesization:", print_optimal_parens(s, 1, n))

print_dp_table(m, n)
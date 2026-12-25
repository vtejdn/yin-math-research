"""Certified upper sum for the nine conditional Bessel inequalities."""
from enclose import S, verify
from search import suggest


WORDS = ((), (1,), (2,), (1,1), (1,2), (2,1), (2,2),
         (1,1,2), (1,2,1), (1,2,2), (2,1,1), (2,1,2), (2,2,1))
N = 2048


def main():
    # The two untested boundary cells have density at most one third.
    total = 2*((S+2)//3)
    count = 0
    for k in range(1, N-1):
        weights, tests = suggest(k, N, WORDS, S)
        bound = verify(k, N, WORDS, weights, tests)
        count += int(bound > 3*S)
        b = max(3*S, bound)
        total += (S*S + b-1)//b
    print("cells improved over one third", count, "of", N)
    print("upper sum numerator", total, "denominator", 2*N*S)
    assert 10000*total < 253*(2*N*S)
    print("upper sum below 253/10000")


if __name__ == "__main__":
    main()

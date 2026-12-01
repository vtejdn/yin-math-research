---
author: Yin
---

# Three-translation graph-phase certificate in the congruence double

## Question and scope

This group supplies the exact finite input for [C170 v2](../../../claims/Yin_C_A0170_v2.md#argument) and the original-group investigation in [S12](../../../strategies/Yin_S_A0012.md#current-allocation).
The original regular translations \(a_1,s_1,t_1\) remain as labels of every matrix entry.
A numerical quotient matrix alone is not used as a certificate of the original regular rank.

## Files

- [search.py](search.py) enumerates the quotient from its indicated generators and runs an exact integral assignment search with a time and attempt limit.
- [inputs/trial1.json](inputs/trial1.json) retains the successful 2205-byte native certificate: matrix/coset indexing rules, original integer group matrices, phase parameters, weights, matching and dual potentials.
- [verify.py](verify.py) checks this tracked input without importing the search or an optimization solver.
  It separately enumerates all binary three-square matrices, selects the invertible ones, reconstructs the representation, checks every dual inequality and matching equality, and topologically orders the tight graph.

All arithmetic relevant to the successful certificate is integral, binary-field, or exact exponent arithmetic for a primitive 514th root of unity.
The numerical group enumeration and the original integer group labels remain distinct.

## Reproduction

Use Python 3 with its standard library and assertions enabled, from the repository root.
To verify the retained certificate without running or reading any search output:

    python -B mathematics/computations/programs/Yin_J_A0012/verify.py

The default input is the tracked inputs/trial1.json in this program directory.
The replaceable detailed report is written to mathematics/computations/outputs/Yin_J_A0012/verification.json.
The verifier also accepts explicit --input and --output paths.

To reproduce the bounded search:

    python -B mathematics/computations/programs/Yin_J_A0012/search.py --seconds 120 --attempts 64

Its default replaceable output is mathematics/computations/outputs/Yin_J_A0012/first_search.json.
The program creates its output directory when needed.
The deterministic trials and seed base 281000 are in the native program.
Trial zero is the constant assignment; trial one is \(m_j=j\) for the 42 lexicographically indexed cosets.
Later seeded trials were not executed in this search.
The verifier needs neither that ignored output nor a rerun of the search.

## Results and limits

The bounded search completed two assignments and stopped at trial one with a unique maximum matching.
Its weight is 1244.
All 504 supported positions satisfy the retained integral dual inequalities; the 168 matched entries are tight.
There are 305 tight leading entries.
The directed tight graph is acyclic, and its topological row order with the matching column order makes the initial matrix upper triangular with nonzero scalar multiples of the original group translations on its diagonal.

The separate native verifier was run successfully on the retained tracked input.
It verified the quotient size, character-twisted coset construction, \(B(a)=\lambda_D(\bar a)\), \(B(b)=0\), nonvanishing leading coefficients, primal-dual equality, and the complete triangular ordering.
This is development-side verification with a separate reconstruction path, not an independent mathematical review.

The search also has a diagnostic for simple-cycle tight components using original integer group products.
That branch was not needed for the successful unique-matching certificate and is not part of this retained mathematical conclusion.
The rank implication requires the polynomial endpoint and actual-amalgam deformation arguments in C170 v2 and their stated fixed source interfaces.
The direct nonzero coefficient scaling and edge-Laurent extension in that argument require no additional search.
No full-rank theorem for arbitrary matrices over the vertex or double, new group class, or original-task counterexample is claimed.

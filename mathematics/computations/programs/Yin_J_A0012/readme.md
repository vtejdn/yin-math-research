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

## Fixed-order arbitrary-lift class

The separate [classify_upper.py](classify_upper.py) investigation fixes the original trial-one matching, potentials, phases and the valid row order retained in [inputs/upper_order.json](inputs/upper_order.json).
It leaves search.py, verify.py and inputs/trial1.json unchanged.
The new program imports only the existing exact binary matrix arithmetic and invertibility helpers from verify.py.

From the repository root, run:

    python -B mathematics/computations/programs/Yin_J_A0012/classify_upper.py --seconds 120

The command needs the two tracked input files and writes the replaceable report mathematics/computations/outputs/Yin_J_A0012/upper_label_class.json.
It first checks the complete original initial matrix and that all 168 matched labels are \(s\).
It then enumerates exactly the 168 quotient matrices, without a matching solver, additional weights, or a new prime.
The recorded run completed all 168 labels within the stated bound.

The predicate discards identically zero scalar Laurent positions, requires every remaining gauged degree to be nonpositive, and requires each tight position to be strictly above the matched diagonal in the fixed order.
Exactly \(I,\bar b,\bar a,\bar t\) satisfy it.
The first two have zero corner; \(\bar a\) and \(\bar t\) contribute 55 and 82 tight positions, respectively.
The matched label \(\bar s\) fails the strict-upper predicate at all 168 diagonal positions.
Every excluded label has a concrete violating position in the generated report.

The arbitrary-original-lift argument is retained in [C170 v3](../../../claims/Yin_C_A0170_v3.md#argument).
It keeps each original group translation and preserves the \(\beta s_1\) diagonal for every nonzero \(\beta\), allowing arbitrary finite complex additions supported on the four permitted residue fibers.
The computation classifies only this fixed sufficient predicate, not all supports that could have full regular rank.
The new native enumeration is development-side evidence; its mathematical use is not independently reviewed here.

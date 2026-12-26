---
author: Yin
---

# Independent review of the accepting projection for a word following the last marker

## Finding

At 2026-12-26T05:53 UTC I completed the independent mathematical review for Yin of the [initial inputs of C1913 v1](../../claims/Yin_C_A1913_v1.md#decision-initial) dated 2026-12-26T05:51 UTC in the working tree.
I had no role in developing the argument.
I first checked the complete statement and argument against the relevant Task contract and the mathematical inputs, without prior verdicts on C1913, drafts, development discussion or author defenses.
I then checked the selected decisions and review coverage of the two dependencies.

**The claim holds as stated.**
One full marker suffices for the accepting projection to belong to \(D_W\), including for fixed grouped sites and arbitrary positive letter weights.
The argument leaves open membership in the smaller division closure of the observations and the shift and does not decide the deletion question in [A0003](../../tasks/Yin_T_A0003_v3.md#contract).

### Ambient algebra and simultaneous encodings

The normal trace-preserving inclusions preserve polar decompositions, spectral projections and actual affiliated inverses.
On disjoint sites the bounded polar factors and spectral projections commute, so the affiliated products commute there too.
Grouping \(h\) sites retains the tensor trace on disjoint blocks and gives the same shift convention with \(U=S^h\).
The matrix step uses [Gram elimination](../../claims/Yin_C_A0379_v1.md#actual-matrix-self-similarity-and-descent) in the ambient closure.
For a matrix \(A\) over \(D_W\) invertible in the affiliated matrix algebra, the first column has zero kernel, so the first diagonal entry of \(A^*A\) is a scalar affiliated unit.
The Schur complement is invertible by block elimination and induction gives \((A^*A)^{-1}A^*\) over \(D_W\).
This argument uses closure under adjoints and scalar unit inverses.
No inverse closure of the algebraic product on a grouped site is required.

Writing \(1=\sum_i a_i f c_i\) gives \(b=\sum_i (b a_i f)(f c_i b)\).
I checked the sufficiency construction in C1897 with precisely these factors in \(D\).
For \(r\) summands, each of the \(r^k\) possible first index tuples can be assigned a disjoint set of \(1+\sum_{j=1}^r(j-1)\) positions after the first \(k\).
For every index vector in the expansion of \(b^{\otimes N}\), some \(j\) occurs at least \(j\) times on its assigned set.
Choosing one such subset of size \(j\) identifies the tuple by its location and the label by its size.
The decoder for this vector kills every other output pattern, including those with a different prefix, and contributes precisely this vector's summand once.
The construction needs only finite sums, supported products and commutation across sites.
It gives (2) without requiring fullness of \(b\) or requiring \(X_sY_s\) to be a projection.

The tracks for the two flags, a work symbol and a clock digit use a fixed alphabet before \(k,N\) are chosen.
At most three prefixes are forbidden for each \(E,F\), even if some coincide.
The remaining choices make \(C\) disjoint from \(B,E,F\) and \(\tau(C)\le 1-\tau(B)<1\).
Here \(0<\tau(B)=\tau(b)^N<1\) by faithfulness and the existence of a nonmarker letter.

### Computation and termination on all initial configurations

If the last marker in \(E\) leaves a suffix of length \(a\), then \(0\le a<N\) and \(l=a+nN\).
The finite control can represent the suffix, the offsets within a block, the endmarkers and the parameter from \(F\).
Moving the input head by one letter therefore changes its block flag by at most one position.
The work head also moves by at most one position.
Once their symbols are collected, separate passes in the required directions can erase and transfer each flag, checking the ends.
For fixed \(N\), the required work space is eventually less than \(n\) cells and the polynomial number of simulated steps is eventually less than \(2^n-1\).
The finitely many endpoint choices permit a common positive threshold.
Below it there are only finitely many cylinders, including the empty word.

For arbitrary starting data a directed pass reaches its end or stops in \(O(n)\) steps.
The fixed order of passes permits at most one incomplete iteration before a loop boundary or termination, with initialization and cleanup each available at most once.
At every full iteration the clock advances or the control stops, even if an initial partial pass left arbitrary clock digits or invalid flags.
This yields the claimed \(O(n(2^n+2))\) path bound, independently of correctness on malformed data.

### The transition matrix on the whole space

Moving shifts to the left puts the local factors at their actual visited sites because \(S_0^{-i}a_0 S_0^i=a_i\) in block coordinates.
Each local writing operator in (4) has both supports under \(C\), so intervening neighbor tests on the same block preserve it or kill it.
For successive visits to one block the decisive contraction is
\[
 (X_v B_e Y_u)(X_t B_d Y_s)
   =\mathbf1_{u=t}\mathbf1_{e=d}\,X_v B_d Y_s .
\]
Thus any nonzero term on a maximal interval determines consistent initial symbols and read-only labels there, with unvisited positions arbitrary.
This implication holds even on the part of a symbol projection outside the image of its encoding.
The boundary tests forbid exit, so the path bound kills every term of a sufficiently high power on each interval cylinder in every control state.
The two one-sided probabilities of arbitrarily long code runs vanish by the product trace.
These cylinders and the noncode sector therefore exhaust the identity.

For \(T^m H=0\) the identity \((I-T)\sum_{j=0}^{m-1}T^j H=H\) forces the range support of \(I-T\) to dominate \(H\).
The join of these \(H\) is one, and equality of initial and final support traces gives a two-sided affiliated inverse in the finite matrix algebra.
The preceding matrix argument puts its entries in \(D_W\).
On a specified encoded input, \(X_t B_d Y_s X_s B_d=X_t B_d\), and every wrong symbol or label gives zero.
Determinism leaves exactly the actual computation, with a successful computation visiting the accepting state just once after restoration of the blank symbols and return to the left end.
Thus the indicated inverse entry restores the encoded column on acceptance and kills it on rejection.

### Both scans and the accepting projection

Each scan consumes an unvisited block at every step.
Its initial run of length at least \(m\) has probability \(\tau(B)^m\) or \(\tau(P_{\rm blank})^m\), respectively.
Both vanish in the limit since \(P_{\rm blank}\le C\), proving the same local inverse criterion on the whole space for each scan.
On a cylinder meeting the threshold in (3), the first shift and \(n\) left moves reach block \(-n-1\).
Earlier terms fail the \(E\) test on \(B\), and a further move vanishes at the nonmarker run's boundary.
A different actual endpoint also fails the test.
The next shift reaches \(-n\), now the left end of a maximal code interval.
On acceptance the rightward scan contracts \(Y_0X_0=B\) on every intervening word.
Earlier terms fail the \(F\) test on the blank code and later terms vanish at \(F\).
The net displacement is \(-1-n+1+n=0\), giving exactly the original cylinder with coefficient one.
These checks do not require \(E\) and \(F\) to be distinct.

The exceptional infinite input run has trace zero.
Equality on all remaining refined cylinders is equality in the affiliated ring since the kernel projection of the difference dominates their join.
Only finitely many endpoint expressions and short cases are added.
Finite lists and translates use the same closure under ring operations and conjugation by the shift.

### Sources and limits

The selected [C379 review](Yin_R_A0312_v2.md#local-block-recovery) covers the ambient and matrix facts, and the [C1897 review](Yin_R_A1861_v1.md#finding) covers the simultaneous decoding used above.
I checked the extension to grouped sites directly.
I used the [finite affiliated algebra conventions](../literature/MSY23/Yin_U004.md#ambient-algebra-domains-and-foundational-inputs) and [support criterion](../literature/MSY23/Yin_U004.md#lemmas-51-55-finite-trace-invertibility-and-stable-finiteness) at their recorded scope.
I also checked [Grabowski, arXiv v3, Section 4a, p. 18](../../literature/pdf/Gra11--arxiv-v3.pdf#page=18) for its comparison with partition-dependent transitions and initial, rejecting and accepting sets.
That comparison supplies no inverse or simulation theorem used here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1913 v1 statement](../../claims/Yin_C_A1913_v1.md#statement) | All alphabet and grouping choices, the single full marker, the word and parameter, deterministic space and time bounds, finite lists and translates in the ambient closure. |
| [Finding](#finding) | [C1913 v1 argument](../../claims/Yin_C_A1913_v1.md#argument) | Complete argument (1)–(5), including the encoding order, every starting configuration, local vanishing, all three affiliated inverses, endpoint tests, short inputs and equality on exhausting cylinders. |
| [Finding](#finding) | [C379 v3](../../claims/Yin_C_A0379_v3.md#decision-reviewed-local-blocks) | Affiliated embeddings, products on disjoint sites, shift orientation, independent observations and actual matrix inverse closure in the finite tracial setting. |
| [Finding](#finding) | [C1897 v1](../../claims/Yin_C_A1897_v1.md#decision-reviewed-full-symbols) | Sufficiency in part 1 from one full projection, simultaneous supported encodings with left inverses and applicability of the construction to the grouped algebraic product. |

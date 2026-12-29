---
author: Yin
---

# Independent review of moment stability and uniform precision for the two translations

## Finding

At 2026-12-29T05:48 UTC I found the full [statement](../../claims/Yin_C_A2260_v1.md#statement) of C2260 v1 established by its [argument](../../claims/Yin_C_A2260_v1.md#argument) at Git blob `e2d56dbfbc982119c469b9f15855f1b5146980cf`.
I reviewed it for Yin in an isolated agent context and took no part in proof development or repair.
I formed my first findings from the fixed proposal, A0009 v4 contract and necessary mathematical inputs before consulting prior findings, without proposer discussion or defenses.
I then checked the earlier independent findings bound below at the interfaces used here.
The C2254 v2, C2257 v1 and C2258 v1 files match the blobs in [R2225's Claim finding](Yin_R_A2225_v1.md#claim-finding), including `2294c2ee276aa41f5f32148eadb44514a12bafab` for C2258.
I relied on the earlier coverage of the underlying free projection law and sparse test constructions without re-auditing external proofs.

### The compression map

For \(Q\ne0\) faithfulness gives positive support trace and freeness gives \(\tau(EQE)/c=\tau Q>0\).
Thus the eliminated trace zero in C1694 is strictly below the support trace, and both moment functions minus one admit local analytic inverses.
The normalized corner identity at \(-t\) for \(0<t<\min(1,\tau(\operatorname{supp}Q)/c)\) gives the analytic identity near zero.
With \(F(w)=1+cy\) the inverse relation gives \(w/z=c(1+y)/(1+cy)\), exactly (1).
For \(Q=0\) the series is constant one, and \(c=1\) gives the identity map.
For a finite discrete law with rational weights and rational \(c>0\), a common denominator \(M\) supplies matrix size \(M\) and projection rank \(cM\) in C1693 (1).
The corner is a positive contraction, and continuity of each finite recursion in the input moments and \(c>0\) transfers the decreasing nonnegative coefficient bounds to every law.

In the scalar resolvent corner the coefficient of degree \(i\ge2\) in \(\eta\) is \(b^*D^{i-2}b\ge0\), and the linear coefficient is the mean.
Monotone convergence on the real radius gives total mass at most one even with an atom at one.
In (8) the term from differentiating \(w\) yields the factor \((1-z\phi'(w))^{-1}\), which cancels against the differential under \(z=w/\phi(w)\).
The simple zero leaves the residue \([w^k]\dot F(w)\phi(w)^k\).
Each coefficient uses finitely many differentiable operations, so integrating in \(s\) gives (2) without a uniform contour assumption.
The interpolated laws are probabilities, giving nonnegative weights throughout.

Only terms with at least one constant factor enter the first \(k\) coefficients of \(\phi_s^k\).
Their sum is bounded by \(\sum_{q=1}^k\binom{k}{q}c^q(1-c)^{k-q}=1-(1-c)^k\), also bounding the corresponding lower-degree sums.
This proves the order assertion and (3) after division by \(c\).
Moving mass \(s\) from one to zero changes each positive input moment by \(-s\).
At \(s=0\) the coefficients of \((c+(1-c)z)^k\) below degree \(k\) sum to \(1-(1-c)^k\), so the one-sided derivative attains the claimed Lipschitz constant in absolute value.

### The two coefficient series

The row and column term bounds give \(\|B\|\le3\), so all three scaled copies are contractions.
In the summed trace of each power of \(I-X^*X\), unitary invariance gives a contribution of \(m-3n\) from padding and three copies of the summed moment of \(I-B^*B/9\).
Division by \(m\) gives (4), including \(f_0=1\).
The mixed Gram matrix is free from constant projections by C2254 v2, and \(j=3n-2\ge1\), \(N=j+1\le m/4\).
For block size \(i\) the resolvent trace \(\beta_E\) equals \((1-z)F_{i/m}\).
At size \(N\) the diagonal trace series equals the normalized block series and the marked coefficient of \(R_0\) vanishes.
Thus C2254 v2 (14) gives the first series of (5) with the minus sign in \(a_l\).
At size \(j\) multiplication of C2257 (8) by \(z\) gives the second series.
Both steps apply to each named translation.
The constant terms in the denominators are nonzero and the substitutions use only moments through degree \(L+1\) for step \(L\).

For \(c=N/m\), the nonnegative coefficients of \(d,\widetilde d\) telescope to sums at most one.
In the difference of the first series, \(d-\widetilde d=-(1-z)(P-\widetilde P)\) gives the displayed factorization.
Each reciprocal \(1/(1-cd)\) or \(1/(1-c\widetilde d)\) has absolute coefficient sum at most \(1/(1-c)\), while that of \(1-\widetilde d\) is at most two.
The resulting bound on the parenthesis is at most \(4/3+32/9=44/9<5\).
Convolution through degree \(L+1\) uses only the corresponding bound \(\delta/c\) from (3), giving (6) after division by \(m\).

### Uniformity in the readings

For the \(j\) block the degree \(h\) truncation of \(d\) has mass \(1-p_h\).
In (9) all coefficients are nonnegative.
At \(h=L+1\) the full powers of that truncation majorize the retained sum and give (10) for \(p_h>0\).
If \(q_0h\le L+1\), every term of the first \(q_0\) powers of the shorter truncation is retained and each power has mass at least \((1-p_h)^{q_0}\), proving (11) also when \(p_h=0\).
This calculation uses a single law throughout each sum.

The compressed Gram matrix has summed rank \(\min(j,r)\) by C2257, so the exact \(p_h\) decrease to \((1-r/j)_+\).
The error up to \(L+1\) is at most \(1/(5000j)\) by (3).
For \(r\le j-1\) this leaves \(\widetilde p_{L+1}\ge1/(2j)\) and (10) gives \(\widetilde S_L\le2j/(m-j)\le2/3\), including zero input.
For \(r>j\) choose \(h\) from the exact law with \(p_h<1/(10m)\).
As \(m<24n\le24j\), every permitted reading with \(L+1\ge h\) has \(\widetilde p_h<(1/10+24/5000)/m<1/(8m)\).
For every \(L+1\ge2mh\), (11) and Bernoulli's inequality yield \(\widetilde S_L\ge2(1-2m/(8m))=3/2\).
The same \(h\) works independently of all choices of readings.

Since \(r=3(n-\nu(B))\), integral rank of \(B\) leaves only the deficient case above or \(r=N+1\).
In the latter case the strict spectral gap in C2257 gives \(a_l\to0\).
The error \(1/(1000mN)\) is less than half the threshold in (7) because \(36m<1000n\).
Thus a sufficiently late index works for every allowed reading.
Conversely C781 tests 1 and 2 give the C2258 witness with \(4/9<\nu(B)<5/9\) even under both restrictions, placing \(r\) strictly between \(j+1/3\) and \(N-1/3\).
The complex questions use the same summed trace convention, including both versions of A0004.
A zero column would force nullity at least one, so the squared integral coefficients contribute at least one per column and \(\mu=\mathrm t(B^*B)/(3m)\ge n/(3m)\).
C2257 (5) therefore gives \(a_l>n/(9m^2N)\) for every \(l\).
All replacements miss the drop while the antecedent holds uniformly for all sufficiently large \(L\).
This single test defeats even the existential choice of readings, and the exact law always supplies an admissible choice.

### Sampling and scope under A0009 v4

With \(D=40000m\) a skipped run after degree \(i\) costs at most \(\lfloor i/D\rfloor/(i+1)\le1/D\) in moment variation.
After the first \(2D\) degrees each unshortened step multiplies the index by at least \(1+1/(2D)\), giving the stated query count.
The measurement error leaves a filled list within \(2/D\).
Grid rounding costs at most \(k/(Dk)=1/D\), so the strict \(4/D\) acceptance radius contains rational probability weights by density.
Enumeration terminates with total error below \(6/D<1/(5000m)\).
For the two trivial-group diagonal inputs one changed diagonal entry gives an absolute moment difference of \(3(1-(8/9)^k)/m\).
The midpoint law lies within \(3/(2m)\) of both lists in every degree, yet the two ranks of \(T\) are \(3n\) and \(3n-3\), giving opposite sum behaviors.
This establishes the order obstruction for distinguishing those behaviors from moment data alone on the larger list.

For [A0009 v4](../../tasks/Yin_T_A0009_v4.md#contract) the refinement is a time-independent precision guarantee and a sparse set of original Gram moment queries for each finite reading of (7).
The equivalence uses the thresholds of (7) over the whole selected family.
It gives no bound on witness time, no algorithm for the group word problem and no complexity lower bound for either complex assertion.
This finding makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2260 v1 statement](../../claims/Yin_C_A2260_v1.md#statement) | All laws and ratios, sharp error, both series, both quantifiers of (7), sampling and the larger-list lower bound. |
| [Finding](#finding) | [C2260 v1 argument](../../claims/Yin_C_A2260_v1.md#argument) | Whole argument including the inverse substitution, derivative, convolution, truncations, uniform witnesses and rational approximation. |
| [Finding](#finding) | [A0009 v4](../../tasks/Yin_T_A0009_v4.md#contract) | Quantitative improvement to verification of the two complex criteria only. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Complex rectangular matrices over all discrete torsion-free groups and summed kernel trace. |
| [Finding](#finding) | [A0004 v1](../../tasks/Yin_T_A0004_v1.md#contract) | Finitely presented complex question in C781. |
| [Finding](#finding) | [A0004 v2](../../tasks/Yin_T_A0004_v2.md#contract) | Same complex question in C2258. |
| [Finding](#finding) | [C1694](../../claims/Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | Equations (1) and (3) at eliminated trace zero, normalized corner and analytic branch. |
| [Finding](#finding) | [C1693](../../claims/Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Equation (1) for diagonal laws of arbitrary common denominator and constant projections. |
| [Finding](#finding) | [C2254 v2](../../claims/Yin_C_A2254_v2.md#decision-reviewed-two-translations) | Dyadic free columns, either word, normalized block trace and signed series (14). |
| [Finding](#finding) | [C2257](../../claims/Yin_C_A2257_v1.md#decision-reviewed-three-ranges) | Ranks of the two blocks, lower estimate (5), strict gap and series (8). |
| [Finding](#finding) | [C2258](../../claims/Yin_C_A2258_v1.md#statement) | Both rows, permitted restrictions, three copies, padding, parameters and coefficient conventions. |
| [Finding](#finding) | [C2258 interval](../../claims/Yin_C_A2258_v1.md#a-simultaneous-obstruction) | Single witness from (7) under failure, including the two rank margins. |
| [Finding](#finding) | [C781](../../claims/Yin_C_A0781_v1.md#sparse-tests-of-the-rank-lattice) | Tests 1 and 2 for the open interval (4/9,5/9) on the restricted markings and pencils. |
| [Finding](#finding) | [R1654](Yin_R_A1654_v1.md#finding) | Prior coverage of the inverse convention and compression identity. |
| [Finding](#finding) | [R1653](Yin_R_A1653_v1.md#finding) | Prior coverage of normalized freeness in every size. |
| [Finding](#finding) | [R2221](Yin_R_A2221_v1.md#finding) | Prior coverage of C2254 v2 block normalization and corrected signs. |
| [Finding](#finding) | [R2224](Yin_R_A2224_v1.md#finding) | Prior coverage of the free projection law, compression ranks, decay and coefficient series. |
| [Finding](#finding) | [R2225 Claim](Yin_R_A2225_v1.md#claim-finding) | Prior coverage of the C2258 test families and obstruction at the inspected blob. |
| [Finding](#finding) | [R732](Yin_R_A0732_v1.md#finding) | Prior coverage of the sparse interval criteria for the two torsion-free classes. |

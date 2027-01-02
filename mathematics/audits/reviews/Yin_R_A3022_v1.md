---
author: Yin
---

# Exact finite logarithms on torsion-free groups

## Finding

On 2027-01-02T05:33 UTC an isolated agent for Yin independently checked the entire statement and argument of C3028 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the A0006 v2 contract and the applicable rules without prior verdicts or development discussion.
The argument establishes the stated ranges, simultaneous choices and size estimates with the summed matrix trace.
I found no gap in the new reasoning or in the use of the specified inputs.

### Effective logarithms and the negative blocks

For a bounded inverse the omitted-zero convention agrees with the full logarithm.
The norm of \(I-Z^*Z/D\) is at most \(q=1-l/D<1\), so bounding the trace of each power by \(d q^j\) gives the claimed remainder \(d q^{N+1}/(2(1-q))\).
The word tests recover the rational identity coefficients.
The two bounds can be constants in a program for one matrix, whereas the family used to choose the blocks needs effective bounds for its members.

At \(r=1\) the error in C1222 (10) divided by \(np\) is \(O(p^{-10^{-9}}\log p)=o(1)\).
Since \(\ell\asymp p\), this gives \(b_p\asymp np\), and (11) gives \(d_p/b_p=O(p^{-\delta})\) for any fixed \(0<\delta<10^{-9}\).
The polynomial bound on \(n\) permits a single integer \(H\) and a single sufficiently large starting exponent.
The effective construction supplies the diagonal pivots, labels and clearing integer of C1108, including the repetitions.
In C1222 (7) the real part of \(2-\zeta_1-\zeta_2\) is at least \(2-\sqrt3\) by the tree estimate there.
The inverse of the last Schur complement thus has norm at most \(Q_0/(2-\sqrt3)\) since the integer diagonal has no zero and the clearing integer is positive.
Together with the reciprocal diagonal pivots and coefficient bounds for the off-diagonal blocks this bounds both triangular factors and the diagonal inverse in block elimination.
Back substitution through the finite gate equations then allows a rational lower singular bound \(a_0\) for \(A_1\).

For C560 (4) the perturbation from \(A_1\) before taking the Gram matrix costs at most \(\lambda L\).
Thus the positive matrix is bounded below by \(a_0^2/4\) for \(\lambda\le a_0/(2L)\), including the kernel summand, and by \(a_0^2/(36L^4)\) elsewhere by (5).
Squaring the smaller bound gives a valid \(l\) for \(T_1^*T_1\).
The upper bound is effective as well.
The fixed decidable group and label enumeration of C1222 therefore allow uniform computation of \(\mathcal P(T_1)=\mathcal P(B_p)\) without recognizing invertibility or estimating a gap from word tests.

### Exact addition and size

The open alternatives cover both threshold points.
In the negative branch the rounded rational plus two lies between \(T+3/4\) and \(T+9/4\).
The fixed ratio of admissible powers and the fixed least power give \(p\asymp(T+2)^{1/(2H)}\), hence \(b_p=O(1+\sqrt T)\).
The interval \((T/b_p,T/b_p+2)\) contains a positive integer \(n\), giving \(0<R<2b_p\) and \(n d_p=O(1+T^{1-\delta/(2H)})\).
In the other branch use the least admissible \(p\) and \(n=0\) for the identity below.
In both cases \(R>-1\), so the lower endpoint \((R+n_0b_*-hB_0)/B_0\) for \(j\) is positive and the interval has length \(h(B_0-A_0)/B_0>2\).
The identity
\[
       -n b_p-n_0b_*+jB_0+h\lambda_e=t_e
\]
uses additivity with no matrix-size divisor.
The choice of \(p\) uses only rational rounding.
Parallel strict tests suffice for the branch and the integers \(n,j\), including exact divisibility and zero targets.
The cost \(O(1+j)\) is linear in \(1+t_+\) in the first branch and \(O(1+\sqrt T)\) in the second.

### Simultaneous realizations

C3027 supplies a computable interval with the upper endpoint at the empty deletion set and independent prescriptions at all other indices.
The original shift projects to a generator of \(\mathbb Z\), so both cyclic edge maps are injective.
The projection supplies the candidate exponent and the base equality test and parity decide the two membership and rewriting problems.
The HNN normal form and tree argument therefore preserve the subgroup and torsion-freeness, with decidable word problem when available.
Each halving of the address costs at most three extra letters.
The fixed product with \(K\) has a finite marking, so C561 applies even for arbitrary sequences.
The trace at the identity and the inverse bound survive each inclusion by the identical copies on right cosets.

In the recursive version, dovetailing the deletion enumerations leaves each valid program independent of all invalid ones.
Arbitrary deletions at invalid indices still give torsion-free groups by the same coordinate law.
Adding the HNN relation and the finitely many cross commutators with the decidable factor preserves recursive presentability.
The whole product embeds once into \(V_*\), so the words for its generators have fixed lengths independent of the program index.
This yields occurrence of every computable real there without a converse for \(V_*\).

### Sparse and positive realizations

The abelianization of either ambient group is finitely generated and has no nontrivial finite quotient, hence is trivial.
Balanced representatives for the fixed generating list can therefore be chosen once and can be found by word tests in the decidable case.
The separate leaves and fresh letter sources in C781 keep the letter positions in distinct rows and columns, and the binary trees give at most three terms per row and column.
The commuting Schur complement is the augmentation, of determinant \(\pm1\), and inverse steps use positive letter pivots, giving nonnegative monomial exponents.
For regular convolution the triangular pivots are signed unitaries and each shear is conjugate to its inverse by a sign change.
C513 gives zero logarithm for these factors and multiplicativity throughout the boundedly invertible elimination.
This verifies the stronger logarithm assertion beyond kernel preservation.

The number of auxiliary coordinates grows linearly in the input size, repeated terms and total word length.
Only the fixed \(h\) varying scalars need the address, giving the additive \(O(\log(e+2))\) and the stated exponent \(\min(1/2,\delta/(2H))\).
The row estimate for the squared norm costs three, followed by at most three occurrences per column, so \(\|Z\|\le3\) and a positive target requires size at least \(t/\log3\).
For the alternative construction the augmentation inverse is integral with logarithm zero, and taking the Gram matrix doubles the half-target without changing size.
Identity augmentation then gives the identity under every finite-dimensional linear representation of the ambient group.
Exponentiation and logarithm on the positive range preserve computability in the indicated directions.

### Sources and limits

The cited fixed arguments supply the required inputs at the scopes below.
I found no missing substantive source for the new steps.
This check takes the upstream results as given and does not re-audit their full proofs or original literature.
The varying sizes and individual gaps settle neither divergence for one matrix nor a uniform lower bound at bounded complexity in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3028 statement](../../claims/Yin_C_A3028_v1.md#statement) | All range, quantifier, matrix and size assertions. |
| [Finding](#finding) | [C3028 argument](../../claims/Yin_C_A3028_v1.md#argument) | Whole proof, including effectivity, embeddings and determinant preservation. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and limits of this partial result. |
| [Finding](#finding) | [C3027](../../claims/Yin_C_A3027_v1.md#argument) | Shift projection, interval endpoints, independent choices and recursive enumeration. |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#argument) | Equations (7)–(11) at one copy, effective labeling, decidable group and sparse realization. |
| [Finding](#finding) | [C1108](../../claims/Yin_C_A1108_v1.md#argument) | Parameters, diagonal pivots in (13), effective construction and polynomial repetitions. |
| [Finding](#finding) | [C560](../../claims/Yin_C_A0560_v1.md#the-reducing-summands) | Bounds in (4)–(5) at parameter two. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | HNN normal form, finite-order elements and reduction with subgroup tests. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#statement) | Finite marking, two generators, torsion, linear representations and word algorithm. |
| [Finding](#finding) | [C561 universal group](../../claims/Yin_C_A0561_v1.md#the-two-universal-groups) | Fixed finitely presented ambient group for recursively presentable torsion-free inputs. |
| [Finding](#finding) | [C781](../../claims/Yin_C_A0781_v1.md#a-sparse-pencil-with-the-same-kernel-dimension) | Balanced substitution, separate variables, sparsity and triangular pivots. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Summed logarithm, bounded multiplicativity and unit shears. |

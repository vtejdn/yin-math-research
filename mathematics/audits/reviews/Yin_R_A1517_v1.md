---
author: Yin
---
# Kernel increments and pole order for truncated ordered equations

## Finding

At 2026-12-24T03:04 UTC I found the full statement and argument of [C1558 v1](../../claims/Yin_C_A1558_v1.md#decision-initial) correct.
I reviewed the submission as an independent agent in an isolated context, without participating in its development or receiving proposer discussion, defenses or prior findings on it.
I used the initial versions of the submitted argument and its C1557 input, the mathematical prerequisites at their invoked scopes and the cited scaling comparison.
I checked the parts of C1557 needed here directly, without assuming its open initial assessment settled them.
This finding covers neither the other applications of C1557 nor completion of any Task.

### Coefficients and scaling

The specified quotient gives independent integer heights and separates \(u^i v^j\) for distinct pairs.
It also rules out commuting nonzero powers since shifting \(X_0^k\) by \(j\ne0\) moves it to a different summand.
Each nonzero one-variable denominator is an affiliated unit with finite logarithm by the cyclic subgroup case of C513.
Clearing denominators on their respective sides therefore preserves rank and proves uniqueness of the symbol by separation of the cleared monomials.

For the cleared constant matrix, C1550 and C1556 give integer rank through size three and finite full logarithm on each invertible square.
If the smaller coefficient rank equals the actual deficient rank, its row or column relations give the required entire zero rows or columns.
The only other deficient case has size three and both coefficient ranks three, where C1556 gives rank two and a two by two zero block.
The separate changes act in the indicated order, so the zero block holds on evaluation and the same changes preserve the coefficient class at every degree.
For a full rectangular block here, elimination of a largest invertible square leaves zero, since a nonzero Schur entry would increase rank strictly on a square one size larger and hence give a full square by integrality.
The square inverses belong to \(\mathscr R\) by the full logarithm, undoing the denominators and Gram elimination.
These checks supply the invoked conclusions of C1557.

In (2) the commuting determinant is multiplied by \(t^{n-q-p}=t^{-d}\) after the constant changes.
The new determinant remains a nonzero polynomial, so the positive deficiencies sum to at most \(h\) and iteration ends with invertible constant term.
Reversing the step for the inverse puts the column scaling on the left and the row scaling on the right, introducing at most one negative power.
The terminal two-sided power series inverse exists by the formal geometric series, including when the initial deficiency is zero.

### Truncation and the exact pole

The two rank bounds in the proof force full rank of \(B_0,C_0\) because \((n-q)+(n-p)=n-d\).
The rows at the first top output see only \(y_0\), and the columns for \(x_{m-1}\) meet only the last bottom output.
After normalizing the two full blocks, the row clearings thus change only the \(y_0\) columns and the column clearings only the last bottom rows.
This also clears \(D_0\) when \(m=1\), leaving \(n-d\) pivots and \(d\) zero rows and columns even if one pivot block is empty.
With \(y=t z\) on the remaining variables, the shortened outputs are \(Ax+Bz\) and \(Cx+tDz\) modulo \(t^{m-1}\).
Thus (3) holds over \(\mathscr R\), down to the empty truncation.
For \(P(0)=0\) it reduces to splitting off \(0_n\) and replacing \(P\) by \(P/t\).

On the kernel module, multiplication by \(t\) identifies the shorter kernel with the kernel of constant coefficient extraction.
The restricted extraction map is a matrix on a projection summand, so its polar part identifies the complement of its kernel there with its image, giving dimension \(d_m\) with the summed trace.
Truncation nests the images in \(U^n\).
For \(s>0\) a polynomial lift \(w\) of a solution with \(w(0)\ne0\) satisfies \(Pw=t^s b\) for a polynomial column \(b\) over \(U\).
If the inverse had pole order less than \(s\), then \(w=t^s P^{-1}b\) would have zero constant coefficient in \(U[[t]]^n\).
This proves sharpness without evaluating a formal series analytically.

### Projections and logarithms

If \(LTR=F\) with \(F\) diagonal and idempotent and \(L,R\) invertible, then \(J=RFL\) satisfies \(TJT=T\) and \(JTJ=J\).
The images of \(TJ\) and \(I-JT\) are the image and kernel of \(T\), respectively.
For either idempotent \(E\) with orthogonal range projection \(e\), \(eE=E\) and \(Ee=e\) give \(e(E+E^*-I)=E\).
The square identity in C1558 bounds the inverse by one, and C1538 gives its rationality.
Thus both projections lie in \(\mathscr R\).
Multiplication of \((I-q)Jp\) by \(T\) on the left and right gives \(p\) and \(I-q\), respectively, and the formula already has the required supports.
Polar decomposition identifies the positive singular values of this inverse with the reciprocals on the corresponding supports, with equal trace measures under inversion.
The two positive logarithms therefore control both parts of the asserted integral, including the empty positive spectrum.

### Source check

I verified the attribution against Hamada and Hirai, arXiv:2012.13651v1, [Section 4, pp. 20–21](../../literature/pdf/HH21--arxiv-v1.pdf#page=20).
Val-Det steps 1–2 divide the first rows and multiply the columns outside the zero rectangle by the uniformizer.
This matches the positions in (2).
The proof uses no result about optimality or noncommutative rank over the residue field.
I found no missing source for the steps used here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1558 statement](../../claims/Yin_C_A1558_v1.md#statement) | All hypotheses and conclusions for every truncation, including the formal inverse and its exact pole order. |
| [Finding](#finding) | [C1558 argument](../../claims/Yin_C_A1558_v1.md#argument) | Whole proof, including (1)–(3), both endpoint eliminations, projections and logarithmic integrability. |
| [Finding](#finding) | [C1557 initial](../../claims/Yin_C_A1557_v1.md#decision-initial) | Intrinsic symbol, exact zero rectangle and full submatrix inverses for the ordered rational coefficients used in C1558. |
| [Finding](#finding) | [C1556](../../claims/Yin_C_A1556_v1.md#decision-reviewed-ordered-three) | Specified quotient, three by three rank criterion and finite logarithm. |
| [Finding](#finding) | [C1550](../../claims/Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) | Coefficient bounds, ranks through size two and finite logarithm. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic matrix ring, cyclic subgroup units and full logarithm criterion. |
| [Finding](#finding) | [C1548](../../claims/Yin_C_A1548_v1.md#decision-reviewed-ordered-blocks) | Affiliated module dimensions and support traces. |
| [Finding](#finding) | [C1538](../../claims/Yin_C_A1538_v1.md#decision-reviewed-rank-two-tests) | Rational matrix inversion and the orthogonal projection formula for an idempotent. |
| [Finding](#finding) | [C131 v2](../../claims/Yin_C_A0131_v2.md#decision-division-closure-criterion) | Scalar Gram elimination underlying the rational inverse calculation. |
| [Finding](#finding) | [Val-Det](../../literature/pdf/HH21--arxiv-v1.pdf#page=21) | Attribution for the row and column scaling only. |

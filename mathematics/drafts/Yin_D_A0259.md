---
author: Yin
---

# Comparing two sequences of Gram matrices after a noncommuting interchange

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), D258 gives a barrier to purely formal word rearrangements.
Here the finite supports and the order on convolution operators supply an additional constraint.
The nearest inputs are the parameter and path estimates of C2341, the quotient argument of C2475 and C2265 and the grid in C2295.
A search on height, specialization, Gram powers and zero spectral radius indicates the gap between a lower bound at an algebraic specialization and one at arbitrary complex coefficients.

## Exponential distortion in one direction

Consider arbitrary groups and fixed ordinary group matrices \(X,Y,Z\) over complex coefficients with
\[
                        XY=\lambda ZX,\qquad 0<|\lambda|<1 .
\]
Require \(X^n Y^n\ne0\) for all \(n\), as for injective matrices.
Write \(T_n=Y^nY^{n*}\), \(S_n=Z^n Z^{n*}\).
If \(S_n\le C_n T_n\), then
\[
                   X T_n X^*\le|\lambda|^{2n}\|X\|^2 C_n T_n,\qquad
       \|X^mY^n\|\le (|\lambda|^n\|X\|\sqrt{C_n})^m\|Y\|^n .
\]
For algebraic data the lower coefficient estimate in C2341 for \(X^mY^n\), which is nonzero for every \(m,n\) by using \(X^rY^r\) with \(r\ge\max(m,n)\), gives
\(C_n\ge c|\lambda|^{-2n}\) by letting \(m\to\infty\) for fixed \(n\).
The same inequality holds whenever \(Y\) is injective and for some \(\epsilon,r>0\) the trace mass of \(|X^m|\) above \(r^m\) exceeds \(\epsilon\) along an unbounded sequence.
In fact the image under \(Y^n\) of its input subspace above some \(a_n>0\) has closed dimension greater than the ambient trace minus \(\epsilon\).
The range is closed there, so intersect with the high subspace of \(X^m\) to obtain the lower bound \(a_n r^m\).

## Exact equalities even for arbitrary complex coefficients

Suppose \(S_n=T_n\) for arbitrarily large \(n\).
The upper bound for \(m=n\) has size at most \(|\lambda|^{n^2}\|X\|^n\|Y\|^n\).
It persists after every nearby specialization respecting all polynomial equalities of the real and imaginary parts of the data, even if the specialized matrices cease to be injective.
On a small fixed real box around the given independent parameters take the real branches of the power basis as in C2341.
Represent multiplication by a nonzero coefficient of \(X^nY^n\) over the rational function field in the independent variables, adjoining \(i\) last.
The determinant after clearing a fixed common polynomial denominator \(O(n)\) times is a nonzero integer polynomial of degree \(O(n)\).
All entries are bounded exponentially on the box by the path count.
One eigenvalue there is the cleared coefficient on the chosen real branch, by evaluation of the power basis.
This would bound the determinant by \(e^{O(n)}q^{n^2}\) with a fixed \(q<1\).
A nonzero integer polynomial of degree \(O(n)\) cannot have this small a supremum there, since a rational grid of common denominator \(O(n)\) in the box tests nonvanishing, giving at least \(e^{-O(n\log n)}\).
This also works for \(S_n=T_n\) times a positive factor of subexponential growth stable throughout those specializations.

## Uniform finite horizon

At a fixed order and support bound, test the formal identities, nonvanishing of \(X^j Y^j\) and equality \(S_j=T_j\) for \(1\le j\le N\).
Each test is a finite list of real polynomial equations or strict inequalities on finitely many variables once finitely many word tests on the labels are given.
One may enumerate multiplication tables of word balls with the marked identity and inverses, retaining only consistency with shorter tests, so that a branch defines an actual group, with no torsion restriction.
If all \(N\) were feasible, select a sequence of witnesses and stabilize every label test and every rational polynomial equality on the fixed coefficient slots by diagonal selection.
The ideal of eventually zero polynomials is prime.
In its fraction field choose a transcendence basis from the slots and simple algebraic equations successively for the rest as in C2341.
The equations and nonvanishing denominators and derivatives hold simultaneously at sufficiently late real witnesses.
Use one such witness and perturb the independent parameters slightly to algebraically independent real numbers, choosing the simple real roots nearby.
This gives an embedding of the entire fraction field, still with \(0<|\lambda|<1\).
It preserves every stabilized equality and nonzero test, contradicting the preceding result on the limiting group.
Thus a computable horizon exists with no coefficient restriction.

## Returning to the original automorphisms

Use the semidirect product with \(\Gamma=\langle a,b\rangle\) implementing \(\varphi,\psi\).
The same moves as D258 rewrite \(P Q=\lambda\varphi(Q)\psi(P)\) with
\[
  X=a^{-1}b P b^{-1},\qquad Y=b Q,\qquad
  c=a^{-1}ba b^{-1},\qquad Z=cY .
\]
Thus for \(|\lambda|<1\) the commutator cannot centralize \(Y^nY^{n*}\) for all the first boundedly many \(n\), since induction would give \(S_n=T_n\).
For \(|\lambda|>1\) instead use \(X^* Z^*=\bar\lambda^{-1}Y^*X^*\) and the input Gram powers.
For \(Z=cY\) one has \(Z^{*n}Z^n=Y^{*n}Y^n\) if \(c\) commutes with the input Gram matrices at the previous steps.
For commuting automorphisms \(c=1\) so the argument excludes both moduli.
A separate word-height test with the grid and all algebraic embeddings or valuations should force a root of unity there.

## Algebraic certificates of order

The specialization argument permits a much stronger conclusion than inequality of two Gram matrices.
For an unbounded set of \(n\), suppose
\[
           Y^nY^{n*}-t^{2n} Z^n Z^{n*}=D_nD_n^*,\qquad t>|\lambda| ,
\]
where the rectangular integral or complex group matrices \(D_n\) have arbitrary sizes of the second dimension and arbitrary supports.
If their coefficients together belong to one finitely generated field over \(\mathbb Q\), adjoin its generators and their real and imaginary parts to the data.
Each fixed certificate, however long, then survives all algebraically independent choices in the same small box on preserving conjugation.
Its denominators are nonzero there by independence, and no bound for \(D_n\) is used.
The bound for \(X^n Y^n\) holds throughout that dense set with a uniform ratio \(q<1\), hence everywhere on the chosen branch for the cleared coefficient.
This contradicts the integer polynomial estimate.
Even the group labels of the certificates need not lie in the original group if one uses any actual overgroups, since the finite coefficient equalities suffice.
For the computable horizon fix the number of field generators and a computable bound as a function of \(n\) on the support sizes, widths and encoding lengths of the individual rational functions in the certificates.
In the real feasibility tests record nonvanishing denominators as polynomial conditions.
The diagonal limiting argument then retains every certificate.
In particular exact equalities require none of these additional parameters, by \(t=1\) and \(D_n=0\).
If all \(D_n\) are integral over the original group, their widths and supports can instead be bounded by the coefficient at the identity of the diagonal, once the operator coefficients and \(t\) are bounded.
For fixed \(t\) the trace of the difference bounds the number of terms after discarding all-zero columns.

## Bounded rank errors and an effective integral case

For the uniform equality test let \(b\ge1\) bound the number of terms over all entries of any one of the three matrices.
Then \(XY-\lambda ZX\) and \(T_j-S_j\) through \(N\) have at most \(2b^{2N}\) terms.
Each nonzero such matrix has trace rank at least \(1/(2b^{2N})\) by comparing the summed trace of the Gram matrix to the squared coefficient norm.
If \(\nu X+\nu Y<k/N\), rank subadditivity on kernels assures all the tested products are nonzero.
Thus there is a uniform computable positive rank discrepancy, covering nullities and the two types of errors.
For certificates over \(\mathbb Z\) or \(\mathbb Z[i]\) take a complexity bound \(B\ge1\) on the coefficient norm of \(Y\).
The trace of each input Gram then gives at most \(k B^{2n}\) nonzero terms and coefficient squares of a certificate in total.
Hence a horizon for unbounded certificate formats is computable with this extra input.
This uses real quantifier elimination at the accepted scope in the notes to Cos00 used for C1744, with arbitrary strict inequalities allowed.

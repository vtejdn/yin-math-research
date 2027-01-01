---
author: Yin
---

# Exact periodic sequences for the horizontal block and sparse tests at all torsion orders

For A0006 v2 along S49 let \(Y A=d I\) as in C2809.
Choose representatives \(x_i\) of the right commensurator cosets meeting \(Y\) from its support.
Set \(L=\langle z,\operatorname{supp}Y_i\rangle\le C\) using all the blocks.
The finiteness of \(A d^{-1}Y_i\) separates also by left cosets of \(L\), because the clearing takes place in \(L\).
Put \(X=[Y_i]\) and take \(B\) by stacking the coefficients of \(A\) in \(x_i^{-1}L\) with the indicated representatives.
Then
\[
                        X B=d I,\qquad P=B d^{-1} X\in M_N(\mathbb QL).
\]
The first equality is the component at \(L\) in \(Y A\).
The second gives a finite idempotent.
For every left block \(A_b\) of \(A\) over \(L\), \(A_b d^{-1}X\) is finite and \(A_b=(A_b d^{-1} X) B\).

Suppose \(Z\lhd L\) and \(L/Z\) has an abelian subgroup of bounded index.
Pass by restriction of scalars to the preimage \(L_0\) in the orientation kernel with abelian quotient \(\Lambda=L_0/Z\).
Use the right free basis given by left cosets of \(L_0\).
The matrix of left multiplication by \(d\) is \(d\) times a diagonal monomial matrix of units.
After absorbing this matrix in \(B\) the displayed formulas hold over \(\mathbb QL_0\) with \(z\) central.
Then \(X B=d I,\ B X=d P,\ X P=X,\ P B=B\).
Modulo \(d\) the two maps between the full module at the smaller end and the image of \(P\) at the larger end are an exact two-periodic sequence.
Indeed \(X v=d w\) and \(P v=v\) imply \(v=B w\), and \(B w=d v\) implies \(w=X v\).
The central element \(d\) is regular.
The same proof for rows applies by reversing products.

Since \(\Lambda\) is finitely generated abelian, work over an algebraically closed characteristic zero field and at a fixed character of its finite torsion subgroup.
Each further evaluation of a free Laurent variable at a nonzero scalar preserves exactness.
On each term multiplication by that variable minus the scalar is injective, including on the idempotent summand.
An element whose differential vanishes modulo this factor therefore has differential the factor times a cycle.
Subtract the factor times a preimage, obtaining a cycle before reduction.
Thus the ranks of \(X\) and \(B\) after evaluation sum to the same constant at every point.
Both reach their maximum together over the rational function field, so the rank of \(X\) on this component is constant.
Use the exterior minor relations of size rank plus one to generate all its row relations there.
One can check generation after localization at any maximal ideal by the unit minor, using the same exactness argument over an algebraic closure of the residue field.

## Torsion and lifting

Use rows with a left free basis of representatives of right cosets \(L_0 u_i\) for the actual tests.
Their coordinates have the same bounds, and right multiplication by \(d\) has the same diagonal description.
Each row \(R\) of \(A_b d^{-1}X\) satisfies \(R P=R\), hence in these coordinates \(R B X=d R\) with the adjusted \(B\).
Thus the reduction of \(R B\) is a relation on \(X\).
Testing enough of these relations by left division will detect \(R E\) for \(E\) the vertical concatenation of the \(x_i I\).
This suffices since the original \(A d^{-1}Y\) is the identity.

The finite subgroup of \(\Lambda\) is cyclic.
Indeed its preimage has powers in \(Z\), and their commutators are central since \(\Lambda\) is abelian.
Raising one entry of such a commutator to a power in \(Z\) forces it to be trivial by torsion-freeness.
The preimage is then torsion-free abelian and virtually cyclic, so choose a generator \(t\) with \(t^m=z\).
It centralizes \(L_0\) by the same commutator argument.
In \(\mathbb Q[\Lambda]\) write \(t\) also for its residue of order \(m\).

Take a component evaluating \(t\) at \(\chi\) of order \(e\mid m\).
Every exterior row relation there comes from a rational row \(S\) of bounded support (depending on the original coefficient bound and on the index).
Each entry of \(S X\) is a sum of at most \(K\) terms with \(K\) bounded in the same parameters.
For the small primes put
\[
                          f(t)=\prod_{\ell\mid e,\ \ell\le K}
                                                    (1-t^{e/\ell})
\]
with primes only.
Then \(f(\chi)\ne0\) and \(f(t) S X=0\) modulo \(1-t^e\).
Indeed the coefficient at each free monomial vanishes at primitive roots of order \(e\) by conjugacy.
One can allow the primary coordinates of each prime \(\ell>K\) to be arbitrary in succession.
With other coordinates fixed, the reduced polynomial vanishing at all primitive \(\ell^a\)-th roots is either zero or contains at least \(\ell\) nonzero terms by the explicit cyclotomic polynomial.
This proves vanishing wherever the remaining small prime coordinates are primitive, which is exactly what is needed.

Hence \(f S\) lifts to a bounded support test for the divisor \(1-t^e\).
The row \((1+t^e+\cdots+t^{m-e}) f S\) gives the same divided row for \(1-z\) and spans the desired cofactor at \(\chi\) up to a nonzero scalar.
Using all components gives generation over \(\mathbb C[\Lambda]\), hence over \(\mathbb Q[\Lambda]\) by rational linear equations.
Since \(d\) is central in \(L_0\), left multiplication by coefficients before division in these coordinates does not alter the kernel comparison.
This includes unbounded orders \(m\).

## Passing to a normal power

It suffices that \(L\) have a subgroup of index at most \(f\) whose commutators belong to \(Z\).
Take the normal core \(N\) of index at most \(f!\).
If \([N,N]\ne1\) use this normal subgroup as \(Z_q\).
If \(N\) is abelian, \(Z\cap N\) has only finitely many conjugates in \(L\) since \(N\) centralizes it.
Each is commensurable with \(Z\), so use their intersection as \(Z_q\).
In both cases \(N/Z_q\) is abelian.
Intersect \(N\) with the kernel of the orientation on \(Z_q\).
This gives a subgroup of index at most \(2f!\) in \(L\) with \(Z_q\) central and abelian quotient.
Replace \(B\) by \(B(1+z+\cdots+z^{q-1})\) before restriction of scalars.
Then \(X B=(1-z^q)I\) with the new \(B\) and \(B(1-z^q)^{-1}X\) is the same finite \(P\).
The size of \(q\) and all the growth of \(B\) are immaterial since only the sparsity of \(X\) enters C2812.

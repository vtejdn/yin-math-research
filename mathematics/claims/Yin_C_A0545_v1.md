---
author: Yin
---

# From commuting projections to Fourier coefficients of central ranks

A delegated researcher for Yin developed this deduction on 14 December 2026 UTC for [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [S13](../strategies/Yin_S_A0013.md#route).
The main agent suggested identifying the two cyclic generators up to a central generator in an amalgam of two direct products.
The [two-row identity of C7](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) then gives the difference of two translates of a conditional trace.
The scalar reduction below preserves torsion-freeness.

## Statement

For a discrete group \(G\) use the group von Neumann algebra \(M_G\) in the left regular representation, its group trace \(\tau_G\), the affiliated algebra \(U_G=L^0(M_G)\) and the [division, regular and rank closures](Yin_C_A0417_v1.md#comparing-two-projection-lattices) \(D_G,R_G,E_G\) of \(\mathbb CG\).
Thus \(E_G\) is the closure of \(R_G\) for the distance given by the trace of the range projection of a difference.
Use \(\operatorname{tr}_G\) for \(\tau_G\) summed on diagonals and \(T_G\) for the trace-preserving expectation onto \(Z(M_G)\) with the same sum convention.
For \(A\le G\) write \(\mathbb E_A\) for the trace-preserving subgroup expectation acting entrywise and \(s\) for the support of a positive operator.
All matrix sizes are finite.
A group element acting on several coordinates denotes its diagonal amplification.

Let \(h\) have infinite order in \(G\), and let \(P\) be a projection of size \(n\ge1\) over \(E_G\) commuting with \(h\).
Write
\[
  J=(G_1\times\langle z\rangle)*_B(G_2\times\langle z\rangle),
  \qquad B=\langle b,z\rangle\simeq\mathbb Z^2 ,
\]
where \(G_i\) are copies of \(G\), \(z\) is identified in both factors and \(b\) maps to \(h_1\) and \(h_2 z^{-1}\), respectively.
Then \(z\) has infinite order and is central in \(J\).
The group \(J\) is torsion-free if \(G\) is.
There is a diagonal projection \(Q\) of size \(n\) over \(E_J\) satisfying simultaneously
\[
        \tau_J(z^{-j}T_J(Q))=\operatorname{tr}_J(z^{-j}Q)
              \le -\frac{|\operatorname{tr}_G(h^{-j}P)|^2}{n}
                   \qquad(0\ne j\in\mathbb Z).                    \tag{1}
\]
In particular each coefficient on the left is real.
If \(P\) is over \(R_G\), the same \(Q\) is over \(R_J\).

The following assertions are equivalent, **each quantified over all torsion-free discrete groups** \(G\).

1. Every matrix projection \(P\) over \(E_G\) has \(T_G(P)=\operatorname{tr}_G(P)1\).
2. For every \(h\ne1\) in \(G\) and every matrix projection \(P\) over \(E_G\) commuting with \(h\), one has \(\operatorname{tr}_G(h^{-1}P)=0\).
   Equivalently the spectral measure of \(h\) on this projection is its trace times Haar probability measure.
3. For every abelian \(A\le G\), projection \(e\in M_A\) and projection \(P\) of size \(n\) over \(E_G\), one has
   \[
             \operatorname{tr}_G(P\wedge eI_n)
                         \le\tau_A(e)\operatorname{tr}_G(P).       \tag{2}
   \]
   No commutation of \(P\) with \(A\) is imposed.
4. For every abelian \(A\le G\), the intersection \(E_G\cap U_A\) is a field.
   It suffices to exclude nontrivial projections in the intersection for infinite cyclic \(A\).
5. For every abelian \(A\le G\) and every matrix projection \(P\) over \(E_G\),
   \[
                     \operatorname{tr}_A s(\mathbb E_A(P))
                                  \in\mathbb Z .                    \tag{3}
   \]

If any assertion fails, [C541](Yin_C_A0541_v1.md#statement) yields a finitely generated torsion-free group \(W\) carrying a bounded selfadjoint \(a\in R_W\) and a two-generator torsion-free group \(H\) such that
\[
                 \pi_{\ker a}\in(D_{W*H}\cap U_W)\setminus D_W.
\]
Thus a positive solution of A0003 would imply all five assertions.
We do not exhibit a failure on a torsion-free group or prove any one of these universal assertions.

## Argument

### Scalar projections with the same summed Fourier coefficients

We use [regular operations, rank limits and subgroup inclusions from C417](Yin_C_A0417_v1.md#operations-and-limits).
Write \(\operatorname{lp}\) and \(\operatorname{rp}\) for the left and right supports.
Starting at \(P_0=P\), use the \(i\)-th coordinate row \(e_i^*\) to set
\[
         X_i=e_i^*P_{i-1},\qquad p_i=\operatorname{lp}(X_i),
         \qquad P_i=P_{i-1}-\operatorname{rp}(X_i)
                         \quad(1\le i\le n).
\]
Here \(\operatorname{rp}(X_i)\le P_{i-1}\), and \(P_i\) projects onto the part of the preceding range with zero \(i\)-th coordinate.
Thus the first \(i\) coordinates vanish there and \(P_n=0\).
All projections stay over \(E_G\), and over \(R_G\) for input over \(R_G\).
By induction \(X_i\) intertwines the input and output actions of \(h\).
Its polar partial isometry does too by uniqueness of the polar decomposition, so both supports commute with the respective actions.
Cyclicity of the trace with this partial isometry gives
\[
       \operatorname{tr}_G(h^{-j}P)
                =\sum_{i=1}^n\tau_G(h^{-j}p_i)
                         \qquad(j\in\mathbb Z).                    \tag{4}
\]
Membership of the partial isometry itself in either closure is unnecessary.

### Conditional trace of the meet

We first record the scalar computation for two groups amalgamated over any common abelian subgroup \(B\).
Suppose scalar projections \(p,q\) in the respective vertex von Neumann algebras commute with \(M_B\).
Then
\[
               \mathbb E_B(p\wedge q)
                    =(\mathbb E_B(p)+\mathbb E_B(q)-1)_+.          \tag{5}
\]
Here and below the positive part is taken as a function in the abelian algebra.
The vertex algebras are free over \(M_B\) by [amalgam normal form](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop).
This also gives the subgroup inclusions and preserves torsion-freeness, since a finite-order element is conjugate into a vertex group by cyclic reduction.

Fix a projection \(e\in M_B\).
Use the two vertex rows \(1-ep,1-eq\) in [C7, (4) and its maximization](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel).
The common kernel projection is \(e(p\wedge q)\).
For a trial projection \(u\in M_B\), the first row restricted to \(u\) is a projection of trace \(\tau_B(u(1-e\mathbb E_B(p)))\), and likewise for the second.
Thus the dimension is the maximum over \(u\) of
\[
               \tau_B\big(u(e(\mathbb E_B(p)+\mathbb E_B(q))-1)\big).
\]
Taking the positive locus gives the trace of the product of \(e\) with the right side of (5).
Testing every \(e\) proves (5).
By complements the conditional trace of the join is the sum of the two conditional traces clipped above at one.
This is the conditional version of the [scalar calculation of C452](Yin_C_A0452_v1.md#the-conditional-trace-on-a-cyclic-subgroup).

### Translates of the conditional trace

Identify \(M_{\langle h\rangle}\) with \(L^\infty(\mathbb T)\) by \(h(w)=w\), and write \(dw\) for Haar probability measure.
Set \(f_i=\mathbb E_{\langle h\rangle}(p_i)\), with values in \([0,1]\).
In \(J\) use the same convention for \(B\) with coordinates \((w,\lambda)\) corresponding to \(b,z\).
In particular \(h_1=b\) and \(h_2=bz\).
The embeddings of \(B\) are injective by the infinite order of \(h\).
The common \(z\) commutes with both factors and hence with \(J\).

The two copies \(p_{i,1},p_{i,2}\) commute with \(B\).
Their expectations onto \(M_B\) are respectively \(f_i(w)\) and \(f_i(w\lambda)\), since expectation retains exactly the Fourier terms in the embedded cyclic subgroup of each \(G_i\).
Take \(q_i=p_{i,1}\wedge(1-p_{i,2})\) and \(Q=\operatorname{diag}(q_i)\).
The closure assertions follow by finite meets and complements.
By (5) and integration over \(w\),
\[
 \begin{split}
  \mathbb E_{\langle z\rangle}(q_i)(\lambda)
     &=\int_{\mathbb T}(f_i(w)-f_i(w\lambda))_+\,dw\\
     &=\tfrac12\int_{\mathbb T}|f_i(w)-f_i(w\lambda)|\,dw .
 \end{split}                                                       \tag{6}
\]
The two translates have the same integral.
Write \(d_{i,t}=1_{\{f_i>t\}}\) and use
\[
       (f_i(w)-f_i(w\lambda))_+
               =\int_0^1 d_{i,t}(w)(1-d_{i,t}(w\lambda))\,dt .
\]
With \(\widehat f(j)=\int w^{-j} f(w)\,dw\), Fubini and \(u=w\lambda\) now give, for \(j\ne0\),
\[
   \tau_J(z^{-j}q_i)
       =-\int_0^1|\widehat d_{i,t}(j)|^2\,dt
       \le-|\widehat f_i(j)|^2 .
\]
Indeed the constant term in \(\lambda\) drops out and the two factors in the product give conjugate coefficients.
The inequality follows by Cauchy–Schwarz and \(f_i=\int_0^1d_{i,t}\,dt\).
Sum this estimate and apply Cauchy–Schwarz to (4).
Since \(z\) is central, this proves (1).

### Measurable cuts

We now assume torsion-freeness.
Assertion 1 implies 2 by (1), applied on the enlarged group.
Conversely a coefficient of a central bounded operator is constant on a conjugacy class and hence zero on any infinite class by square summability.
Let \(h\ne1\) have a finite class of size \(l\) and put \(K=C_G(h)\).
Use the [finite-index trace transfer of C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes).
In the \(l\)-by-\(l\) coset representation over \(K\), a projection \(P\) over \(E_G\) gives a projection \(\widetilde P\) over \(E_K\).
Indeed the representation takes group elements to monomial matrices over \(K\), preserves relative inverses by the four defining equations and multiplies ranks by \(l\) by evaluating the trace on supports.
It therefore extends to the indicated rank limits.
The diagonal block corresponding to \(uK\) pairs with \(h^{-1}\) as the original diagonal pairs with \((uhu^{-1})^{-1}\).
Summing once over the conjugacy class gives
\[
           \operatorname{tr}_K(h^{-1}\widetilde P)
                      = l\,\tau_G(h^{-1}T_G(P)).
\]
Indeed the class average is the central expectation of \(h^{-1}\), by the orthogonal projection onto class functions.
Now \(h\) is central in \(K\), so 2 applied there gives 1.

Under 2, fix \(A,e,n\) as in 3.
By [C417, maximization on a complete projection lattice](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) there is a largest maximizing projection \(V\) over \(E_G\) for the left side minus the right side of (2).
For \(\tau_A(e)=0,1\) the inequality is immediate, so we may use the interior parameter.
Conjugation by each member of \(A\) preserves the objective because \(A\) is abelian, and preserves the trial set.
Thus \(V\) commutes with every member of \(A\).
By 2 the sum of the diagonal entries of \(\mathbb E_A(V)\) is the constant \(\operatorname{tr}_G(V)\), since all its nonidentity Fourier coefficients vanish.
The meet with \(eI_n\) is now the product, and the maximum is zero.
This proves 3.
Applying 3 to \(P=e\) for a projection in \(E_G\cap U_A\) gives \(\tau_A(e)\le\tau_A(e)^2\).
Every nonzero member of this commutative intersection therefore has full support, and its relative inverse there is an inverse.
This proves 4.
Also 5 implies the same projection test directly.

### Spectral projections from disjoint copies

We prove that the cyclic test in 4 implies 2.
In fact let \(p\in E_G\) be a scalar projection commuting with \(h\) of infinite order, \(A=\langle h\rangle\), \(f=\mathbb E_A(p)\).
Take the countable amalgam \(\Omega=*_{A,i\ge1}G_i\).
This is torsion-free for torsion-free \(G\), since every element lies in a finite subamalgam.
We claim that
\[
                  1_{\{f>t\}}\in E_\Omega\cap M_A
                           \qquad(0\le t\le1).                     \tag{7}
\]
To see this first realize the clipped functions
\[
       g_{k,r}=\max(0,\min(1,2^k f-r)),\qquad 0\le r<2^k,\quad r\in\mathbb Z,
\]
as expectations of projections commuting with \(A\), using finitely many copies.
Start with \(g_{0,0}=f\).
Take two realizations on disjoint lists of indices, which are free over \(M_A\) by normal form.
Their join realizes \(g_{k+1,2r}\) and their meet realizes \(g_{k+1,2r+1}\) by (5) and its complement formula.
All operations preserve commutation with \(A\).

For dyadic \(t=r/2^k<1\), take the increasing joins of successive disjoint copies of a realization of \(g_{k,r}\).
The expectation after \(m\) copies is \(\min(1,m g_{k,r})\) by the same calculation.
The increasing limit belongs to \(E_\Omega\) by rank closure.
Its expectation is \(1_{\{f>t\}}\), and a projection whose expectation is a projection equals that expectation by faithfulness, or by equality of the two squared \(L^2\) norms.
This gives (7) for dyadic \(t\), and monotone limits give the rest.
The proof also works over \(\mathbb Q\) in place of \(\mathbb C\) when the starting projection is in the corresponding rank closure.
It only uses finite joins and meets expressed by relative inverses, subgroup inclusions and rank limits.

If 2 fails, (4) gives one \(p_i\) with nonconstant \(f_i\).
For a dyadic threshold strictly between its essential bounds, (7) contradicts the cyclic projection test in 4.

### The expected support over an abelian subgroup

To deduce 5 from 4, take again \(\Omega=*_{A,i\ge1}G_i\), now over an arbitrary abelian subgroup.
For a matrix projection \(P\) over \(E_G\), let \(P_i\) be its copies in \(\Omega\) and \(V=\bigvee_i P_i\).
This join lies over \(E_\Omega\).
It is invariant under every permutation of the copies.
Every element outside \(A\) has infinite orbit under these permutations, since its reduced form uses a nonempty finite set of copy indices and can be moved to disjoint sets.
Thus the square-summable Fourier coefficients of \(V\) vanish off \(A\), and \(V\) lies over \(M_A\).

In fact \(V=s(\mathbb E_A(P))\).
For any projection \(U\) of the same size over \(M_A\), one has \(P_i\le U\) exactly when \((I-U)\mathbb E_A(P)(I-U)=0\), by faithfulness.
So the support on the right is the smallest such upper bound.
It follows that \(V\) has entries in the single field \(E_\Omega\cap U_A\) by 4.
Over this field the idempotent is similar to a diagonal matrix of zeros and ones by choosing bases of its image and kernel.
The sum of its diagonal entries is therefore an integer in \(U_A\), giving (3).
This proves all equivalences.

The field in 4 would contain \(\operatorname{Frac}(\mathbb CA)\), since it already contains the actual group ring.
For \(r>1\) and \(a\in A\), an equation \(x^r=a\) in the field would force \(a\in A^r\).
Indeed in additive notation enlarge \(A\) inside \(\mathbb Q\otimes_{\mathbb Z}A\) by adjoining \(a/r\), calling the enlarged group \(A'\) and the new element \(v\) in multiplicative notation.
The inclusion in the rationalization is injective since an element becoming zero in this localization is killed by a positive integer.
In \(G*_A A'\), still torsion-free, both \(x\) and \(v\) belong to the field for \(A'\).
There \(x/v\) is a scalar root of unity by factorization over \(\mathbb C\), so \(v\in U_A\).
As \(v\) is a group unitary, its Fourier support forces \(v\in A\).
This does not prove equality with the fraction field, which [C454](Yin_C_A0454_v1.md#statement) establishes for sofic ambient groups without assuming any universal assertion.

Finally failure of 1 is exactly the hypothesis of [C541](Yin_C_A0541_v1.md#statement), giving the stated conclusion on deletion and descent.
The construction of (1) itself does not use this last implication.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-amalgam)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T02:23 |
| status | open |
| reason | The quantitative transfer, the spectral cuts in amalgams and the five universal equivalences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Inequality (1) with simultaneous real Fourier coefficients, the five assertions and the conditional obstruction to complete deletion. |
| argument | [Argument](#argument) | Whole proof including (4)–(7), the rational version of (7), the expected support calculation and the root test in the field. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Actual subgroup inclusions, matrix relative inverses, supports and completeness under joins and meets, with the same operation proofs over the rationals. |
| dependency | [C417 maximization](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Largest optimizer at the parameter equal to the trace of the abelian cut. |
| dependency | [Normal form](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | The DW13 vertex inclusions and reduced words for the finite subamalgams. |
| dependency | [C7](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Formula (4) there and its maximization for the two scalar rows after cutting by an edge projection. |
| dependency | [C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Finite-index trace transfer to the centralizer, without a soficity hypothesis. |
| dependency | [C541](Yin_C_A0541_v1.md#statement) | From failure of assertion 1 to an actual missing projection on a finitely generated torsion-free group. |
| support | [C452](Yin_C_A0452_v1.md#the-conditional-trace-on-a-cyclic-subgroup) | The scalar meet calculation for two copies over one cyclic group. |
| support | [C454](Yin_C_A0454_v1.md#statement) | Existing fraction field conclusion for abelian subgroups of sofic groups. |

### Decision reviewed-cyclic-amalgam

| Field | Value |
| --- | --- |
| date | 2026-12-14T02:44 |
| status | proved |
| reason | The scalar supports preserve the summed coefficient. Free intersection after a central translation gives the squared coefficient with the indicated sign. Disjoint copies then realize the spectral cuts. Maximization, the support identity and adjoining a root give the other implications. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Inequality (1) with simultaneous real Fourier coefficients, the five assertions and the conditional obstruction to complete deletion. |
| argument | [Argument](#argument) | Whole proof including (4)–(7), the rational version of (7), the expected support calculation and the root test in the field. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Actual subgroup inclusions, matrix relative inverses, supports and completeness under joins and meets, with the same operation proofs over the rationals. |
| dependency | [C417 maximization](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Largest optimizer at the parameter equal to the trace of the abelian cut. |
| dependency | [Normal form](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | The DW13 vertex inclusions and reduced words for the finite subamalgams. |
| dependency | [C7](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Formula (4) there and its maximization for the two scalar rows after cutting by an edge projection. |
| dependency | [C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Finite-index trace transfer to the centralizer, without a soficity hypothesis. |
| dependency | [C541](Yin_C_A0541_v1.md#statement) | From failure of assertion 1 to an actual missing projection on a finitely generated torsion-free group. |
| support | [C452](Yin_C_A0452_v1.md#the-conditional-trace-on-a-cyclic-subgroup) | The scalar meet calculation for two copies over one cyclic group. |
| support | [C454](Yin_C_A0454_v1.md#statement) | Existing fraction field conclusion for abelian subgroups of sofic groups. |
| review | [Independent finding R488](../audits/reviews/Yin_R_A0488_v1.md#finding) | All statements, including the torsion-free universal quantifiers, projection cuts, expected supports, field and root conclusions. |

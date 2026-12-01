---
author: Yin
---

# Limits of the adjoint determinant test in the ambient division algebra

## Statement

In the degree-three cyclic division algebra \(D\) over \(\mathbb F_2(s)\) of [C_A0108](Yin_C_A0108_v1.md#statement), the cubic, common-norm and adjoint-determinant conditions of [C_A0110 v1](Yin_C_A0110_v1.md#statement) do not imply the coupled scalar condition \(\lambda=0\) of [v2](Yin_C_A0110_v2.md#one-scalar-comparison-of-the-two-cubic-pencils) for arbitrary norm-one pairs.
The explicit constant pair in the argument satisfies all the former conditions with \(\lambda=1\); its elements have order seven and do not lie in the torsion-free type-kernel image.
In the specified Laurent completion \(\widehat D\), there are norm-one principal units \(U,V\) satisfying all those former conditions, with \(\lambda=z^4+O(z^5)\ne0\), and the subgroup they generate is torsion-free.
The proof constructs their coefficients uniquely at every formal order.
It establishes neither rationality of the second pair in \(D\) nor its realization by Gardam group words.
For a degree-three division algebra in characteristic two, the adjoint determinant has the already established factorization \(x^2y^2(x+y)^2Q(x,y)\); the common-centralizer degeneracy can make \(Q\) identically zero without dual compatibility.
The implication restricted to the actual image of the Gardam type kernel remains open.

## Argument

### The quadratic factor of the adjoint determinant

Let \(D\) be a central division algebra of degree three over a field \(K\) of characteristic two, and let \(D_0=\ker\operatorname{Trd}\), of dimension eight.
Take norm-one \(U,V\in D^\times\) and define
\[
 P(x,y)=\det_{D_0}\bigl(x(\operatorname{Ad}U-I)+y(\operatorname{Ad}V-I)\bigr).
\]
For every \(W\in D^\times\), the space of trace-zero elements commuting with \(W\) has dimension at least two.
If \(W\) is central this is immediate.
Otherwise \(K[W]\) has degree three over \(K\), by the degree-divisibility argument used in [C_A0110 v1](../claims/Yin_C_A0110_v1.md#the-adjoint-representation).
The trace map on this subfield has rank one since \(\operatorname{Trd}(1)=3=1\), so its kernel is two-dimensional.

At \((1,0)\) and \((0,1)\), this gives kernel dimension at least two for the pencil.
At \((1,1)\), multiplication by \(\operatorname{Ad}(U)^{-1}\) reduces its kernel to that of \(I+\operatorname{Ad}(U^{-1}V)\), again of dimension at least two.
At each of these projective points, choose a constant input basis whose first two vectors lie in the corresponding kernel.
Each of the first two columns of the transformed pencil is divisible by the linear form vanishing at that point.
The three linear forms are pairwise coprime.
Consequently
\[
             P(x,y)=x^2y^2(x+y)^2Q(x,y),                 \tag{1}
\]
where \(Q\) is a homogeneous quadratic over \(K\), possibly zero.
This factorization is already contained in the proof of C_A0110 v1; it is not an additional constraint.

If \(U,V\) commute, their common centralizer contains a three-dimensional commutative subfield unless both are central.
Its trace-zero subspace then gives a common two-dimensional kernel for the whole pencil, so \(P=Q=0\).
This persistent kernel need not make the natural and dual cubic polynomials agree.

### An exact counterexample inside the original division algebra

Use the algebra of [C_A0108](../claims/Yin_C_A0108_v1.md#statement):
\[
 E=\mathbb F_2(\theta),\quad \theta^3+\theta+1=0,\qquad
 D=\operatorname{Frac}(E[X;\sigma]),\quad\sigma(c)=c^2,
 \quad K=\mathbb F_2(s),\ s=X^3.
\]
On \(E\subset D\), reduced norm is the field norm to \(\mathbb F_2\), hence is one on every nonzero element.
Set
\[
              U=\theta+1=\theta^3,\qquad
              V=\theta^2+1=\theta^6.
\]
These are commuting, distinct norm-one elements, neither equal to one.
Moreover
\[
 Z=(U-1)^{-1}(V-1)=\theta,\qquad
 F(U)=F(V)=F(U^{-1}V)=1.
\]
Thus the original cubic condition holds with \(p_Z(t)=t^3+t+1\), the common norms agree, and \(P=0\) by the common trace-zero subspace of \(E\).
However
\[
 Z^\vee=(U^{-1}-1)^{-1}(V^{-1}-1)
       =(U/V)\theta=\theta^5,
\]
whose minimal polynomial is \(t^3+t^2+1\).
Both cubics are members of the old two-element list, but they are different.
Writing the two norm pencils as in C_A0110 v2 gives
\[
 f(x,y)=x^3+xy^2+y^3,\qquad
 f^\vee(x,y)=x^3+x^2y+y^3,
\]
so
\[
              f+f^\vee=xy(x+y),\qquad\lambda=1.        \tag{2}
\]
In particular no universal formula making \(\lambda=0\) a consequence of \(Q=0\) and the old cubic condition can hold for norm-one pairs in this \(D\).

This is not a pair of images of nonidentity elements of the torsion-free type kernel: both \(U\) and \(V\) have order seven.
It is a counterexample to the proposed algebraic implication, not a group-ring zero product or a counterexample to A0002.

### A principal-unit counterexample in the same Laurent completion

The torsion in (2) is not the only obstruction to such an abstract implication.
Let
\[
 \widehat D=E((T;\sigma^{-1})),\qquad z=T^3,\qquad
 \widehat K=\mathbb F_2((z)).
\]
This is the degree-three division algebra used as the completion in the [separating-quotient construction](../claims/Yin_C_A0108_v1.md#explicit-separating-quotients).
Its commutative subfield \(E((z))\) has reduced norm
\(N(w)=w\,w^{(2)}w^{(4)}\), where the parenthesized exponents apply Frobenius only to coefficients and fix \(z\).

There are unique series \(a(z),c(z)\in z^2\mathbb F_2[[z]]\) such that, for
\[
        A=z\theta+a(z)+c(z)\theta^2,
\]
one has
\[
                      N(1+A)=N(1+\theta A)=1.           \tag{3}
\]
Here is a coefficientwise construction, not a convergence assumption.
The linear term of \(N(1+B)-1\) is \(\operatorname{Tr}_{E/\mathbb F_2}(B)\).
The trace identities are
\[
 \operatorname{Tr}(1)=1,\quad
 \operatorname{Tr}(\theta)=\operatorname{Tr}(\theta^2)=0,
 \quad\operatorname{Tr}(\theta^3)=1.
\]
Consequently the two linear terms in the unknowns \(a,c\) are exactly \(a,c\), respectively.
The coefficient of \(z\) vanishes in both norm equations for the initial term \(z\theta\).
At every order \(n\ge2\), all nonlinear contributions to the coefficient of \(z^n\) depend only on previously chosen coefficients: every factor of \(A\) has positive order.
The two new coefficients \(a_n,c_n\) therefore cancel those two known contributions uniquely.
Induction produces (3) as identities of formal series.

Put \(U=1+A\) and \(V=1+\theta A\).
They are distinct norm-one principal units, and \(Z=(U-1)^{-1}(V-1)=\theta\), so the first cubic and the common-norm conditions hold exactly.
They commute and fix the two-dimensional trace-zero subspace of \(E((z))\) under conjugation, whence their adjoint determinant is identically zero.

Set \(q=N(A)\), so \(q=z^3+O(z^4)\), and
\[
 Z^\vee=\theta\frac{1+A}{1+\theta A},\qquad
 \alpha=\operatorname{Tr}_{E((z))/\widehat K}(Z^\vee).
\]
Expansion of the quotient at its unit denominator gives
\[
 Z^\vee=\theta+\theta(1+\theta)A+O(z^2),
 \qquad \alpha=z+O(z^2),
\]
since the trace of \(\theta(1+\theta)\theta=\theta^2+\theta^3\) is one.
In particular \(\alpha\ne0\).
Equation (3) gives \(N(Z^\vee)=1\), and
\[
                   1+Z^\vee=(1+\theta)/V
\]
gives \(N(1+Z^\vee)=1\).
Its reduced characteristic polynomial is consequently
\[
               t^3+\alpha t^2+(\alpha+1)t+1.
\]
The two cubic pencils therefore satisfy
\[
                   f+f^\vee=q\alpha xy(x+y),
       \qquad \lambda=q\alpha=z^4+O(z^5)\ne0.          \tag{4}
\]

Every nonidentity principal unit in \(E[[z]]\) has infinite order.
For an odd positive integer \(m\), the leading term of \((1+B)^m-1\) is the same nonzero leading term as that of \(B\).
Raising to a power of two then gives \((1+C)^{2^k}-1=C^{2^k}\ne0\).
Factoring any positive integer into its odd and two-power parts proves the assertion.
Thus the abstract subgroup generated by these \(U,V\) is torsion-free, although no realization by words in the original Gardam group is asserted.

### Scope and consequence for the actual group question

The constant example is inside the original rational division algebra but fails the type kernel's torsion-free group-image requirement.
The second example satisfies norm one, positive Laurent valuation and torsion-freeness of its generated subgroup, but is constructed in the completion; rationality in the original \(D\) and realization in \(\rho(H)\) are not established.
It follows that the general adjoint-factor argument, even supplemented by these principal-unit and torsion observations, cannot establish the desired implication.
Any proof for actual \(\rho(H)\) must use further information about that image or its rational arithmetic, or show that the relevant pairs cannot have the common-centralizer degeneracy exhibited here.
No actual pair of Gardam words passing all old tests and violating \(\lambda=0\) has been produced.
Accordingly the new scalar test is not implied by the old tests on the ambient norm-one pairs, while its additional exclusion power on the original group remains an open question.

The next discriminating step is to use the integral rational form of actual \(\rho(H)\) to analyze the common-centralizer case, before treating the singular adjoint pencil with no common kernel.
These are different cases: the examples above settle neither the latter pencil problem nor the original group-word realization problem.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:02 |
| status | open |
| reason | This fixed candidate and its precise limitations await separate whole-argument inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The exact claims and their stated scope boundaries. |
| argument | [Argument](#argument) | The complete candidate derivations and examples. |

### Decision reviewed-ambient-countermodels

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:12 |
| status | proved |
| reason | Independent review verifies both ambient countermodels and their exact rational, completion and group-image limitations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The entire precise statement and its explicit limits. |
| argument | [Argument](#argument) | All derivations and examples in this fixed version. |
| review | [Independent whole-argument finding](../audits/reviews/Yin_R_A0252_v1.md#whole-finding) | Exact statement, entire argument and necessary dependency interfaces. |

## Current assessment

[Selected decision](#decision-reviewed-ambient-countermodels)

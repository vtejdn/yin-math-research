---
author: Yin
---

# Bounded Krein representations from a single involution of order two

The indefinite algebraic pairing of [C2351](Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) works even on a stateless involutive ring.
On 29 December 2026 UTC I asked along [S116](../strategies/Yin_S_A0116.md#route) when it is possible to represent the algebra by bounded operators for an indefinite inner product, as suggested by [A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones).
One additional symmetry gives a test by ordinary positive paths.
We can also read the two indices of the form and detect the part lost by all representations with one index finite.

## Statement

### Adjoining the symmetry

Use the real or complex unital involutive algebra \(A\) of sections in C2351.
Here the involution conjugates complex scalars.
In the bare ring case first take \(A=\mathbb R\otimes_{\mathbb Z}\mathcal R\) and for faithfulness on the ring test the original map into the representation, allowing a kernel on scalar extension.
A bounded Krein representation means a unital algebra representation \(\pi\) on a nonzero Hilbert space over the same field by bounded operators, and a selfadjoint unitary \(J\) such that
\[
           \pi(a^*)=J\pi(a)^\dagger J .
 \tag{1}
\]
Here \(\dagger\) on operators denotes the Hilbert space adjoint.
The indefinite form is \([v,w]=\langle v,Jw\rangle\) with inner product linear in the second variable.
Definite cases are allowed.
The positive and negative indices are the Hilbert space dimensions of the two eigenspaces of \(J\).
No topology on \(A\) is assumed.

Adjoin a symbol \(s\) with \(s^2=1\) and no commutation requirement.
On the resulting unital algebra \(B\) put the involution
\[
                         s^\dagger=s,\qquad
                         a^\dagger=s a^*s\quad(a\in A).
 \tag{2}
\]
Fix a finite-valued function \(r:A\to[0,\infty)\) and ask for \(\|\pi(a)\|\le r(a)\) at each \(a\).
In \(B\) form the cone \(C\) of sums of \(z^\dagger d z\) with arbitrary \(z\in B\) and
\[
          d=1,\quad r(a)^2 1-a^\dagger a,\quad
                       \text{or}\quad r(a)^2 1-a a^\dagger
                                      \qquad(a\in A).
\]

### Tests and consequences

1. A representation satisfying the bounds exists exactly when \(-1\notin C\).
   The representations with their chosen symmetries are exactly the unital Hilbert space \(\dagger\)-representations of \(B\) nonnegative on \(C\).
   If they exist, the largest operator norm they give \(b\in B\) is
   \[
        p(b)=\inf\{t\ge0:t^2 1-b^\dagger b\in C\}.
    \tag{3}
   \]
   One direct sum attains all the maxima.
   Thus there is a faithful representation of \(A\) with the bounds if and only if the existence test holds and \(p(a)>0\) on \(A\setminus\{0\}\).
   For the bare ring replace \(a\) here by the image of each nonzero ring element.
2. With the bounds fixed, the quotient of \(B\) by \(\{p=0\}\) and its completion in \(p\) give the universal unital real or complex \(C^*\)-algebra for these representations whenever the existence test holds.
   An involution-preserving unital algebra map \(h:A_1\to A_2\) with \(r_2(h(a))\le r_1(a)\) induces a unital \(*\)-homomorphism of these completions, sending \(s_1\) to \(s_2\), when the second exists.
   Imposing \(s=1\) specializes the test to ordinary bounded positive-metric representations with the given bounds.
3. For symmetric bounds \(r(a)=r(a^*)\), existence and existence of a faithful representation are each equivalent to the corresponding assertion about a unital representation by bounded operators on a Hilbert space **without** an adjoint condition but with the same bounds.
   Without specified bounds take the union over symmetric \(r\).
4. All tests on \(B\) can be made with the normalized Hermitian paths from C2351 nonnegative on \(C\).
   For the cyclic representation at the corresponding functional \(\omega\), its positive or negative index is at most \(k\in\mathbb N_0\) exactly when
   \[
       \det\left[\omega\left(b_i^\dagger\frac{1\pm s}{2} b_j\right)\right]_{i,j=0}^k
              =0\qquad (b_0,\ldots,b_k\in B)
    \tag{4}
   \]
   with the respective sign.
   In particular there is a representation with both indices bounded above by specified finite bounds, or with a bound on just one of them, exactly when there is such a path passing the corresponding tests.
5. The algebra with \(u^*u=-1\) has a faithful bounded Krein representation despite statelessness.
   Every representation with either index finite has equal finite indices, and all such representations together see exactly a Laurent polynomial quotient.
   Conversely even a state does not guarantee a bounded Krein representation.

## Argument

### A change of involution on an extension

The algebra \(B\) can be constructed with words using \(A\) and \(s\), imposing the unital linear and multiplicative relations of \(A\) and \(s^2=1\).
The map setting \(s=1\) retracts it onto \(A\), so the given algebra embeds.
The rule (2) is conjugate-linear and reverses the relations because \(s^2=1\), and applying it twice fixes each generator.
Hence it is an involution.
Sending \(s\) to \(J\) extends (1) uniquely to a Hilbert space \(\dagger\)-representation.
Restriction with \(J\) the image of \(s\) is the inverse.
In particular the extra symbol carries the symmetry while the original algebra need admit no symmetry implementing its involution internally.
Compare [Kawamura](../audits/literature/Kaw06/readme.md#yin), Theorem 1 and (2.5), for the setting of a \(C^*\)-algebra with a given involutive automorphism.

The two inequalities in \(C\) for each \(a\) are necessary and sufficient for the bounds in a Hilbert space representation.
The cone is closed under addition, nonnegative real scaling and all congruences \(c\mapsto z^\dagger c z\).
Every \(b\in B\) has a finite bound \(M_b\) with \(M_b^2 1-b^\dagger b\in C\).
This holds for the original generators and their adjoints by construction and for \(s\) with bound one.
If \(b,c\) have bounds then \(bc\) has bound \(M_b M_c\), by the identity
\[
  M_b^2 M_c^2 1-(bc)^\dagger bc
     =M_b^2(M_c^2 1-c^\dagger c)+c^\dagger(M_b^2 1-b^\dagger b)c .
\]
For \(b+c\) use the sum of twice each bound inequality and \((b-c)^\dagger(b-c)\).
Scaling is immediate, so the assertion follows for all words and finite sums.

### The envelope of bounded representations

This is now the algebraically bounded situation of [Ozawa, Sections 3 and 6 and Theorem 1](../audits/literature/Oza13/readme.md#yin).
Here is the argument using C2351.
The preceding bounds imply that \(1\) dominates every selfadjoint element in the cone order by adding the squares \((b\pm1)^\dagger(b\pm1)\) for \(b=b^\dagger\).
If \(-1\notin C\) the real Hahn–Banach argument for [the two bound tests](Yin_C_A2351_v1.md#two-orders-of-testing-a-bound) applies verbatim.
At each selfadjoint \(v\) the finite number \(\inf\{t\in\mathbb R:t1-v\in C\}\) is the largest value on \(v\) of the normalized Hermitian linear functionals nonnegative on \(C\).
These functionals are exactly the indicated paths.
Inclusion of \(-1\) precludes every such functional and every nonzero representation with the bounds.

For each such \(\omega\) use the positive form \(\omega(b^\dagger c)\).
Left multiplication descends and is bounded on the quotient because \(z^\dagger(M_b^2 1-b^\dagger b)z\) lies in \(C\).
On completion it gives a unital adjoint-preserving representation with cyclic vector the class of \(1\).
Every \(c\in C\) acts positively since \(\omega(z^\dagger c z)\ge0\).
For \(v=b^\dagger b\), the maximum just obtained is the square of (3).
It is witnessed by the corresponding cyclic vector, and no operator norm can exceed \(p(b)\) by the defining inequalities.
The direct sum over all these paths therefore has norm \(p\) on each element and is bounded there.
This proves the kernel and faithfulness criteria.
Its closed image after completing the quotient is the required \(C^*\)-algebra, since every tested representation is contractive for \(p\) and thus factors uniquely.
Conversely all unital Hilbert space representations preserving its ordinary adjoint obey the inequalities.

The map induced by \(h\) and \(s_1\mapsto s_2\) takes the first cone into the second.
Indeed the excess in a bound is a nonnegative scalar times the identity, and (2) is preserved.
The second existence test therefore implies the first.
Formula (3) gives functorial contractivity, and the maps compose on generators.
With \(s=1\) the involution of \(A\) is the original one in the Hilbert space adjoint rule.
For bare rings additive representations on real Hilbert spaces extend uniquely by scalar extension, and their kernels on the original ring are computed by restriction.

For symmetric bounds, given an ordinary algebra representation \(P\) satisfying them, on a doubled space set
\[
        \pi(a)=P(a)\oplus P(a^*)^\dagger,\qquad
                   J(v,w)=(w,v).
\]
Products are preserved since both the adjoint and the involution reverse order.
Both conjugations cancel on complex scalars.
This gives (1) with the same bounds, and faithfulness of \(P\) suffices for faithfulness of the doubled action.
For the reverse simply forget \(J\).
Any representation by bounded operators admits some finite symmetric bounds by taking the larger of the two norms at \(a,a^*\).

### The signature in cyclic representations

The two orthogonal projections are the images of \((1\pm s)/2\).
Projecting the dense cyclic subspace gives a dense subspace of each eigenspace.
The determinants in (4) are Gram determinants of \(k+1\) vectors from that subspace.
They all vanish exactly when the subspace has dimension at most \(k\), equivalent to the same finite bound on its completion.
Any representation satisfying the desired upper bounds gives, by restriction to the closed cyclic subspace of \(B\) at any unit vector, a representation satisfying the same bounds.
The subspace reduces the image of \(s\) and the representation, so both indices can only decrease.
The vector state is the required path.
Conversely the cyclic construction gives a representation from the path.

### Two different obstructions

Take the complex involutive algebra \(A=\mathbb C\langle u,u^*\rangle/(1+u^*u)\) of C2351.
It has no state since \(-1\) is a square.
With \(v=-u^*\) the underlying algebra is the Toeplitz–Jacobson algebra \(vu=1\).
Compare [Iovanov and Sistko, pp. 1–2](../audits/literature/IS16/readme.md#yin) for the shifts, basis and Laurent quotient.
On the standard basis of \(\ell^2(\mathbb N_0)\), take
\[
           S e_j=e_{j+1},\qquad J e_j=(-1)^j e_j,
                    \qquad \pi(u)=S,\quad\pi(v)=S^\dagger .
\]
Then \(JS^\dagger J=-S^\dagger\), giving (1).
The words \(u^i v^j\) span by cancellation.
Their images are linearly independent since applying a finite relation to \(e_0\) first kills all coefficients with \(j=0\), and then applying it successively to \(e_m\) kills all coefficients with \(j=m\).
Thus the representation is faithful.

In any Krein representation the form satisfies \([\pi(u)w,\pi(u)w]=-[w,w]\).
The positive space maps injectively to a negative definite subspace, which projects injectively onto the negative space.
Interchanging signs gives the other inequality in the finite-index case, so if either index is finite then both are finite and equal.
A left inverse in finite dimension is two-sided, hence every such representation kills \(1-uv\).
Imposing \(uv=1\) gives the Laurent algebra in \(u\) with \(u^*=-u^{-1}\).
For each \(|\lambda|=1\), take \(u\) to \(\operatorname{diag}(\lambda,-\lambda)\) and \(J\) to the exchange matrix.
These representations satisfy (1) and together separate Laurent polynomials by the ordinary polynomial root bound.
This proves the assertion about the common quotient without any fixed bound assignment.

For the converse example use the algebra of C2351 on finite sequences with \(H e_j=j e_j\), \(U e_j=e_{j+1}\) for \(j\in\mathbb Z\), containing \(U^{-1}\).
It has the vector state at \(e_0\).
The identity \(H U^m-U^m H=m U^m\) survives in every algebra representation.
If the operators were bounded, invertibility of the image of \(U\) would allow division by \(\|\pi(U)^m\|\), giving \(m\le2\|\pi(H)\|\) for all positive integers \(m\).
This is impossible even without the adjoint requirement.

## Current assessment

[Selected decision](#decision-reviewed-bounded-krein)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:51 |
| status | open |
| reason | The order tests for bounded Krein representations and the finite-index comparison await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounded representations, the universal norm, faithfulness, signatures and examples. |
| argument | [Argument](#argument) | Adjoining a symmetry, using order bounds, doubling and testing Gram matrices. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Recovery of the algebra of sections from the oriented compact space. |
| dependency | [C2351](Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) | Involutive and scalar actions, Hermitian paths, the real order bound argument and the two example algebras. |
| support | [Oza13](../audits/literature/Oza13/readme.md#yin) | Sections 3 and 6 and Theorem 1 on algebraic bounds and the universal completion. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Real Hahn–Banach and elementary Hilbert space arguments. |
| support | [Kaw06](../audits/literature/Kaw06/readme.md#yin) | Comparison with Theorem 1 and (2.5) under an involutive action. |
| support | [IS16](../audits/literature/IS16/readme.md#yin) | Algebraic context for the shifts and quotient on pp. 1–2. |

### Decision reviewed-bounded-krein

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:56 |
| status | proved |
| reason | I accept the representation, completion and index tests. The proof includes asymmetric bounds in the cone and uses symmetry only in the comparison by doubling. The Laurent quotient describes the joint kernel of all finite-index representations when no common bounds are imposed. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounded representations, the universal norm, faithfulness, signatures and examples. |
| argument | [Argument](#argument) | Adjoining a symmetry, using order bounds, doubling and testing Gram matrices. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Recovery of the algebra of sections from the oriented compact space. |
| dependency | [C2351](Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) | Involutive and scalar actions, Hermitian paths, the real order bound argument and the two example algebras. |
| support | [Oza13](../audits/literature/Oza13/readme.md#yin) | Sections 3 and 6 and Theorem 1 on algebraic bounds and the universal completion. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Real Hahn–Banach and elementary Hilbert space arguments. |
| support | [Kaw06](../audits/literature/Kaw06/readme.md#yin) | Comparison with Theorem 1 and (2.5) under an involutive action. |
| support | [IS16](../audits/literature/IS16/readme.md#yin) | Algebraic context for the shifts and quotient on pp. 1–2. |
| review | [R2358](../audits/reviews/Yin_R_A2358_v1.md#finding) | Independent verification of all five statements including bare scalar extension, cyclic tests over both fields and the finite-index boundary. |

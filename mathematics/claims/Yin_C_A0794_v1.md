---
author: Yin
---

# Replacing a finite normal subgroup by a cyclic central subgroup of the same order

A finite normal subgroup need not act by scalars.
To compare [the rank lattice in A0005](../tasks/Yin_T_A0005_v1.md#contract) with its central case we decompose the regular representation into orbits of irreducible representations of the subgroup.
This is the finite normal subgroup method of Clifford theory.
The question here is how many roots of unity are needed for the resulting projective factors.
The determinant of an intertwiner alone need not be trivial on the finite normal subgroup.
We correct its power using a one-dimensional space of intertwiners and keep the original bound on finite subgroup orders.

## Statement

Let \(K\triangleleft G\) have finite order \(k\), \(Q=G/K\), and assume the least common multiple \(L=\ell(G)\) of finite subgroup orders is finite.
Use complex group algebras with the left regular representation, and \(\nu\) for kernel dimension with the group trace summed on matrix diagonals.
Then \(L=k\ell(Q)\).
Choose one irreducible unitary representation \(\pi\) of \(K\) per \(G\)-orbit of equivalence classes under conjugation.
Write
\[
  G_\pi=\operatorname{Stab}_G[\pi],\qquad Q_\pi=G_\pi/K,\qquad
  h_\pi=[G:G_\pi],\qquad d_\pi=\dim\pi .
\]
Put \(\lambda_\pi=\det\pi\) and let \(t_\pi\) be the least positive integer \(t\) with
\(\pi\otimes\lambda_\pi^t\simeq\pi\).

1. We have \(d_\pi t_\pi\mid k\).
   There are normalized multipliers \(\omega_\pi\) on \(Q_\pi\) taking values in the \(d_\pi t_\pi\)-th roots of unity and an isomorphism of complex \(*\)-algebras
   \[
            \mathbb CG\ \simeq\
            \bigoplus_{\pi}M_{h_\pi d_\pi}
                           (\mathbb C_{\omega_\pi} Q_\pi).
                                                                    \tag{1}
   \]
   The twisted group basis consists of unitaries \(u_q\) with \(u_q u_r=\omega_\pi(q,r)u_{qr}\).
   Use its coefficient at the identity as normalized trace, and left multiplication in the associated trace Hilbert space as the twisted regular representation.
   For every finite rectangular matrix \(X\) with block images \(X_\pi\), flattening the matrix sizes,
   \[
             k\nu_G(X)=\sum_\pi d_\pi\,\nu_{\omega_\pi}(X_\pi).
                                                                    \tag{2}
   \]
   In particular the rank lattice on \(G\) is equivalent to
   \[
          d_\pi\ell(Q)\,\nu_{\omega_\pi}(T)\in\mathbb Z
                    \quad\text{for every }\pi
                    \text{ and every finite twisted matrix }T.      \tag{3}
   \]

2. If \(G\) violates its rank lattice, some \(Q_\pi\) has a central extension by \(C_k\) violating its own lattice, with least common multiple \(k\ell(Q_\pi)\mid L\).
   Alternatively one can use a cyclic central subgroup of order \(L/\ell(Q_\pi)\) to get **exactly** \(L\).
   Both statements preserve finite generation and finite presentability when present.
   When \(K\) is the largest finite normal subgroup, \(Q_\pi\) has no nontrivial finite normal subgroup.

3. Fix \(k\ge1\).
   On **all** groups with a normal subgroup of order \(k\) and torsion-free quotient, the complex rank lattice is equivalent to each of the following tests on groups with a **central cyclic** subgroup of order \(k\) and torsion-free quotient.
   * Every integral matrix has nullity in \(k^{-1}\mathbb Z\).
   * On each finitely generated group the positive nullities of positive integral matrices are bounded away from zero, with a bound allowed to depend on the group.

   The equivalences also hold when all groups are required to be finitely presented.
   For amenable groups the equivalence with the first test still holds.
   These are class assertions.
   On one particular \(G\), formula (3) retains the weight \(d_\pi\), which need not be one.

## Argument

The image of a finite subgroup of \(G\) has order dividing \(\ell(Q)\) and the kernel has order dividing \(k\).
Conversely the preimage of each finite subgroup of \(Q\) is finite of order \(k\) times its order.
This proves \(L=k\ell(Q)\), including finiteness of \(\ell(Q)\).

### Normalizing the projective factors

Fix \(\pi\) and abbreviate \(d=d_\pi\), \(\lambda=\lambda_\pi\), \(t=t_\pi\).
Put \(s=|\lambda(K)|\), \(D=\ker\lambda\).
The exponents of the characters fixing \(\pi\) under tensor product form a subgroup of \(\mathbb Z\) containing \(s\), so \(t\mid s\).
Put \(b=s/t\).

On the commutant of \(\pi(D)\), conjugation by \(\pi(K)\) factors through the cyclic group \(K/D\) of order \(s\).
It therefore decomposes into eigenspaces with characters \(\lambda^i\).
The equation for a vector \(S\) in such an eigenspace is
\[
                   \pi(n)S\pi(n)^{-1}=\lambda(n)^i S,\quad n\in K .
\]
This is the equation for an intertwiner between \(\pi\otimes\lambda^i\) and \(\pi\).
By [Schur's lemma](../literature/pdf/Web16--author.pdf#page=21), the eigenspace is one-dimensional if \(t\mid i\) and zero otherwise.
A nonzero intertwiner at \(i=t\) may be taken unitary since its positive squared modulus is a scalar.
Fix such an \(S\).
The commutant is spanned by \(I,S,\ldots,S^{b-1}\), and \(S^b\) is scalar.

The eigenvalues of \(S\) occur in an orbit under all \(b\)-th roots of unity by the displayed conjugation formula, with equal multiplicities.
There are at most \(b\) possible eigenvalues since \(S^b\) is scalar, so there is one orbit and each multiplicity is \(d/b\).
On each eigenspace the action of \(D\) is irreducible.
Indeed any commuting endomorphism extended by zero on the other eigenspaces belongs to the commutant just computed and is scalar on the chosen eigenspace.
A proper invariant subspace would give a nonscalar commuting orthogonal projection.
By [the degree divisibility theorem for finite groups](../literature/pdf/Web16--author.pdf#page=47), \(d/b\mid |D|=k/s\).
Thus
\[
                           dt=(d/b)s\mid k .                        \tag{4}
\]

Let \(\mathcal T\) consist of unitaries \(T\) on the representation space implementing conjugation on \(\pi(K)\) by some \(g\in G_\pi\), so
\[
            T\pi(n)T^{-1}=\pi(gng^{-1})\quad(n\in K).
\]
This group contains all scalar unitaries and all \(\pi(n)\).
The character \(\lambda\) is invariant under \(G_\pi\) by taking determinants.
Hence \(TST^{-1}=\eta(T)S\) by the one-dimensional eigenspace calculation.
The scalar \(\eta(T)\) has modulus one and is multiplicative on \(\mathcal T\).
In particular \(\eta(\pi(n))=\lambda(n)^t\).
Consequently
\[
         \Phi(T)=\det(T)^t/\eta(T),\qquad
         \Phi(\pi(n))=1,\qquad \Phi(z I)=z^{dt}\quad(|z|=1).         \tag{5}
\]
Choose a section \(g_q\) of \(G_\pi\to Q_\pi\) with \(g_1=1\).
Choose a unitary \(T_q\) implementing \(g_q\) and multiply it by a unit scalar so that \(\Phi(T_q)=1\), taking \(T_1=I\).
Put \(n(q,r)=g_qg_rg_{qr}^{-1}\in K\).
The two implementations of conjugation by \(g_qg_r\) differ by a scalar, giving
\[
              T_qT_r=c(q,r)\pi(n(q,r))T_{qr}.
\]
Applying (5) yields \(c(q,r)^{dt}=1\).

### Matrix blocks and the regular trace

By the [matrix decomposition of the finite group algebra](../literature/pdf/Web16--author.pdf#page=49) the primitive central projections \(p_\pi\) of \(\mathbb CK\) correspond to the irreducibles.
The corner \(p_\pi\mathbb CK\) is \(M_d(\mathbb C)\) by \(\pi\), with its usual involution since the representation is unitary.
The coefficient of the identity in \(p_\pi\) is \(d^2/k\) by the formula in Webb, Theorem 3.6.2.
Thus on the matrix corner the group trace is \((d/k)\operatorname{Tr}_d\), by traciality on matrix units.

Write \(p=p_\pi\).
As \(gpg^{-1}\) runs through the orbit, distinct projections are orthogonal.
Consequently \(p\mathbb CGp=p\mathbb CG_\pi\).
Inside this corner regard \(T_q\) as a matrix in \(p\mathbb CK\) and put
\[
                    u_q=T_q^{-1}p g_q .
\]
It is unitary with unit \(p\) and commutes with \(p\mathbb CK\), since \(g_q\) acts there by conjugation by \(T_q\).
Hence
\[
 \begin{aligned}
        u_q u_r
        &=T_r^{-1}T_q^{-1}\pi(n(q,r))p g_{qr}\\
        &=c(q,r)^{-1}u_{qr}.
 \end{aligned}
\]
Set \(\omega_\pi(q,r)=c(q,r)^{-1}\).
It is a normalized multiplier by associativity and the unit conventions.
The subspaces \((p\mathbb CK)u_q\) are in distinct cosets of \(K\) and span \(p\mathbb CGp\).
Only the term at \(q=1\) contributes to the group trace.
This proves the twisted matrix decomposition and the trace assertion on this corner.

For representatives \(g_i\) of the cosets of \(G_\pi\) in \(G\), put \(v_i=g_i p\).
Then \(v_i^*v_j=\delta_{ij}p\) and \(\sum_i v_i v_i^*\) is the central projection in \(\mathbb CG\) of this orbit.
On that orbit the mutually inverse maps are
\[
            x\longmapsto (v_i^*xv_j)_{ij},\qquad
            (x_{ij})\longmapsto\sum_{i,j}v_i x_{ij}v_j^* .
\]
This gives (1).
Traciality shows that the trace on the orbit uses the sum on the new diagonal, with the same factor \(d/k\).
Thus for a matrix \(X\) the identity of traces holds on every polynomial in \(X^*X\) and its block images.
For a common \(B>0\) above all their norms, powers of \(I-X^*X/B\) and the corresponding block powers converge strongly to the respective kernel projections by the [spectral theorem](../literature/pdf/Kat95.pdf#page=383).
The trace identity passes to the limit and proves (2).
This argument uses the same representation as the coefficient trace on each twisted basis.

For (3), one direction follows by summation.
Conversely, place an arbitrary twisted matrix in the chosen orbit after padding with zeros to multiples of \(h_\pi d_\pi\) in each dimension.
Use the zero matrix in every other orbit and lift by (1).
The added nullities are integers, so \(L\nu_G(X)\in\mathbb Z\) implies (3).

### Cyclic central extensions

If the lattice fails, take the orbit and \(T\) violating (3).
Use \(a=k\) or \(a=L/\ell(Q_\pi)\).
Both numbers are multiples of \(d_\pi t_\pi\) since \(\ell(Q_\pi)\mid\ell(Q)\).
Identify \(C_a\) with the \(a\)-th roots of unity and define the group
\[
       E=C_a\times Q_\pi,\qquad
       (z,q)(w,r)=(zw\omega_\pi(q,r),qr)
\]
on the indicated set.
The central subgroup is \(C_a\) and \(\ell(E)=a\ell(Q_\pi)\).
The summand for the inclusion character of \(C_a\) is the twisted regular representation just used.
This follows from the [central Fourier computation of C780](Yin_C_A0780_v1.md#passing-to-a-finite-central-character), which uses no torsion condition on the quotient for this identification.
Lift \(T\) by the section and use its Gram matrix on this summand and identity elsewhere.
The resulting complex matrix has nullity \(\nu_{\omega_\pi}(T)/a\).
Since \(\ell(Q_\pi)\mid d_\pi\ell(Q)\), multiplying this nullity by \(\ell(E)\) cannot give an integer.
This proves both choices in part 2.

Finite generation and finite presentability pass from \(G\) to \(Q\) by killing a finite subgroup, and to \(Q_\pi\) by finite index.
For the latter, the [coset rewriting proof of C586](Yin_C_A0586_v1.md#the-subgroup-and-its-presentation) works with the right coset set in place of a finite quotient.
Each defining relator acts trivially on that set, so its rewriting is a loop from every starting coset.
The representative and cancellation relations give the inverse rewriting on loops just as in (7) there.
For \(E\) take lifts of generators together with the central cyclic generator.
In a finite presentation impose centrality, its order and the lifted relators equated to their actual central values.
This presents \(E\), since the resulting group surjects onto it, has the same quotient after killing the central generator, and has central kernel over that quotient of order at most \(a\).

Finite normal subgroups of \(G\) have a largest member because any two generate their finite product and their orders are bounded.
When \(K\) is that member, \(Q\) has no nontrivial finite normal subgroup by taking preimages.
Any element in a finite normal subgroup of \(Q_\pi\) has finite order and finite conjugacy class even in \(Q\), by finite index.
The subgroup generated by this class is finite by the [finite conjugacy calculation of C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection), which at this step only uses finite generation by torsion elements with finite conjugacy classes.
It is normal in \(Q\), so the element is trivial.

### Consequences for torsion-free quotients

For torsion-free \(Q\), each \(Q_\pi\) is torsion-free and \(L=k\).
The two choices of \(a\) agree.
Thus the complex lattice for the central cyclic class implies it for every normal kernel of order \(k\).
The converse holds by inclusion.
In the amenable case \(Q\), \(Q_\pi\) and \(E\) remain amenable by [quotients and extensions](../literature/pdf/BHV08--draft-2007.pdf#page=457) and [closed subgroups](../literature/pdf/BHV08--draft-2007.pdf#page=463) of discrete groups.
Apply [the fixed central subgroup tests of C793](Yin_C_A0793_v1.md#decision-reviewed-central-integral) with \(C=C_k\).
This proves part 3.
In particular the reduction needs neither a change in the order of the normal subgroup nor a change in the torsion-free quotient beyond passage to finite index **before** the integral tests of C793.

### Sources and scope

The [finite group version of Clifford's theorem in Webb](../literature/pdf/Web16--author.pdf#page=86) explains the orbit and stabilizer decomposition.
Only \(K\) is assumed finite here.
The calculation above proves the required algebra and trace formulas directly for any ambient discrete group.
For the representation facts we use the [author's February 2016 text](../audits/literature/Web16/readme.md#yin), Theorems 2.1.1, 3.5.4 and 3.6.2, printed pp. 14, 40 and 42–43.
The normalization (4)–(5) is included to account for the order of the cyclic extension.
The argument does not prove integrality of ranks on arbitrary twisted torsion-free quotients.

## Current assessment

[Selected decision](#decision-reviewed-normal-kernel)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T14:32 |
| status | open |
| reason | The normalization, trace weights and passage to the prescribed cyclic kernel await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The order bound, block decomposition and trace formula, the two transfers and the restricted class tests. |
| argument | [Argument](#argument) | Least common multiples of finite subgroup orders. |
| argument | [Normalization](#normalizing-the-projective-factors) | Restriction to the kernel of the determinant and the correction by a character on the implementing unitaries. |
| argument | [Blocks](#matrix-blocks-and-the-regular-trace) | Twisted factors, orbit matrices, the trace and the precise converse in (3). |
| argument | [Extensions](#cyclic-central-extensions) | Exact denominators, finite presentation and the quotient by the largest finite normal subgroup. |
| argument | [Classes](#consequences-for-torsion-free-quotients) | The three equivalences with their class conditions. |
| dependency | [Webb, Schur](../literature/pdf/Web16--author.pdf#page=21) | Theorem 2.1.1 for the intertwining spaces over the complex numbers. |
| dependency | [Webb, degrees](../literature/pdf/Web16--author.pdf#page=47) | Theorem 3.5.4 on the degrees of simple complex representations of a finite group. |
| dependency | [Webb, blocks](../literature/pdf/Web16--author.pdf#page=49) | Theorem 3.6.2 and proof on the following page for primitive central idempotents and the corresponding matrix summands. |
| dependency | [C780](Yin_C_A0780_v1.md#passing-to-a-finite-central-character) | The character cut, the trace and kernels lifted from one twisted group algebra. |
| dependency | [C586](Yin_C_A0586_v1.md#the-subgroup-and-its-presentation) | Coset rewriting for finite presentability, applied here also to nonnormal subgroups. |
| dependency | [C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | The normal closure of a torsion element with finite conjugacy class is finite. |
| dependency | [BHV08](../literature/pdf/BHV08--draft-2007.pdf#page=457) | Proposition G.2.2(i)–(ii) and [closed subgroups](../literature/pdf/BHV08--draft-2007.pdf#page=463) for discrete amenable groups. |
| dependency | [C793](Yin_C_A0793_v1.md#decision-reviewed-central-integral) | Integral and small-nullity tests for a prescribed finite cyclic central subgroup, with the indicated restrictions. |
| support | [Webb, Clifford](../literature/pdf/Web16--author.pdf#page=86) | Section 5.3 for comparison with the finite group theorem. |

### Decision reviewed-normal-kernel

| Field | Value |
| --- | --- |
| date | 2026-12-16T14:39 |
| status | proved |
| reason | The determinant correction bounds the order of each multiplier by a divisor of the normal subgroup order. The orbit trace has weight equal to the representation degree divided by that order, and the cyclic replacement preserves a lattice failure. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The order bound, block decomposition and trace formula, the two transfers and the restricted class tests. |
| argument | [Argument](#argument) | Least common multiples of finite subgroup orders. |
| argument | [Normalization](#normalizing-the-projective-factors) | Restriction to the kernel of the determinant and the correction by a character on the implementing unitaries. |
| argument | [Blocks](#matrix-blocks-and-the-regular-trace) | Twisted factors, orbit matrices, the trace and the precise converse in (3). |
| argument | [Extensions](#cyclic-central-extensions) | Exact denominators, finite presentation and the quotient by the largest finite normal subgroup. |
| argument | [Classes](#consequences-for-torsion-free-quotients) | The three equivalences with their class conditions. |
| dependency | [Webb, Schur](../literature/pdf/Web16--author.pdf#page=21) | Theorem 2.1.1 for the intertwining spaces over the complex numbers. |
| dependency | [Webb, degrees](../literature/pdf/Web16--author.pdf#page=47) | Theorem 3.5.4 on the degrees of simple complex representations of a finite group. |
| dependency | [Webb, blocks](../literature/pdf/Web16--author.pdf#page=49) | Theorem 3.6.2 and proof on the following page for primitive central idempotents and the corresponding matrix summands. |
| dependency | [C780](Yin_C_A0780_v1.md#passing-to-a-finite-central-character) | The character cut, the trace and kernels lifted from one twisted group algebra. |
| dependency | [C586](Yin_C_A0586_v1.md#the-subgroup-and-its-presentation) | Coset rewriting for finite presentability, applied here also to nonnormal subgroups. |
| dependency | [C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | The normal closure of a torsion element with finite conjugacy class is finite. |
| dependency | [BHV08](../literature/pdf/BHV08--draft-2007.pdf#page=457) | Proposition G.2.2(i)–(ii) and [closed subgroups](../literature/pdf/BHV08--draft-2007.pdf#page=463) for discrete amenable groups. |
| dependency | [C793](Yin_C_A0793_v1.md#decision-reviewed-central-integral) | Integral and small-nullity tests for a prescribed finite cyclic central subgroup, with the indicated restrictions. |
| support | [Webb, Clifford](../literature/pdf/Web16--author.pdf#page=86) | Section 5.3 for comparison with the finite group theorem. |
| dependency | [Kato](../literature/pdf/Kat95.pdf#page=383) | VI §5.3, p. 360, with the functional calculus on pp. 356–357 for the bounded Gram operators. |
| support | [Robinson](../literature/pdf/Rob96.pdf#page=181) | Section 6.1, 6.1.8 and Exercise 6 on finite index, and [Dicman's lemma](../literature/pdf/Rob96.pdf#page=459), 14.5.7, for the finite normal closure. |
| review | [R746](../audits/reviews/Yin_R_A0746_v1.md#finding) | All three parts including the two cyclic orders, the class equivalences and the restrictions on presentation and amenability. |

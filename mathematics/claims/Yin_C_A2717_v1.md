---
author: Yin
---

# An interior divergence with a uniform power bound at zero for every subgroup

For A0006 v2 on S49, [C2711](Yin_C_A2711_v1.md#the-torsion-free-questions) allows a test by the expectation of an integral kernel projection onto any subgroup.
[C2571 (3)](Yin_C_A2571_v1.md#statement) finds logarithmic divergence after shifting such a mean by one half.
Can a different subgroup give divergence at zero for the same projection?

On 31 December 2026 UTC a delegated strategy researcher for Yin proposed the enlarged unitary below and reduced the case of subgroups containing the central generator to individual entries.
The responsible main researcher obtained the power bound and a choice of ordering and repetitions in the original construction that works for all subgroups.

## Statement

Let \(G,u,H_r\) be as in [C2571 (1)](Yin_C_A2571_v1.md#statement), including any positive odd integer \(r\).
Here \(G\) is a fixed two-generator finitely presented torsion-free group and \(u\) has infinite order.
Put \(\Gamma=G\times\langle v\rangle\) with \(v\) infinite cyclic.
Use regular left convolution, regular trace summed on matrix diagonals as \(\mathrm t\), and entrywise trace preserving expectation \(E_H\) onto the group von Neumann algebra of \(H\le\Gamma\).
Set
\[
 b_T(s)=\mathrm t\mathbf1_{(0,s]}(|T|),\qquad
 L_-(T)=\int_0^1 b_T(s)\,\frac{ds}{s},\qquad
 P(X)=\tfrac12\begin{pmatrix}I&X\\ X^*&I\end{pmatrix}.
\]
Thus zeros are omitted.
For unitary \(X\) this is the projection onto \(x=Xy\) on the two coordinate blocks.

In the [Walsh construction of C2571](Yin_C_A2571_v1.md#a-positive-expectation-of-a-unitary) one may choose the repetitions, padding and ordering so that the resulting unitary \(V\) of order \(d\) has all of the following properties.
The projection \(P(V)\) is the kernel projection of an integral group-ring matrix on those same \(2d\) inputs and
\[
 \begin{split}
   I/4\le E_G P(V)\le3I/4,\qquad&
   E_G P(V)-I/2\ \text{is injective},\qquad L_-(E_G P(V)-I/2)=\infty,\\
             b_{E_H P(V)}(s)&\le C d\, s^\gamma
                      \qquad(0<s\le1,\ H\le\Gamma).                    \tag{1}
 \end{split}
\]
The constants \(C<\infty,\ \gamma>0\) are independent of \(r,d,H\).
In particular the unshifted negative logarithms are uniformly bounded per input.

For any choice in C2571 with signed identity padding in opposite pairs and arbitrary ordering, the same power estimate holds for \(P(V)\) at every \(H\) containing \(v\).
Also for every such choice put
\[
             U=\begin{pmatrix}
                    \beta V&\alpha v I\\
                   -\alpha v^{-1} I&\beta V^*
               \end{pmatrix},\qquad
                  \alpha=4/5,\quad\beta=3/5 .                           \tag{2}
\]
Then \(U\) is unitary, \(P(U)\) again comes from integral kernel equations on its exact inputs and satisfies all of (1) with \(V,d\) replaced by \(U,2d\).
If \(v\notin H\), in fact \(E_H P(U)\ge I/5\).
Under the same condition \(v\notin H\), for a matrix \(J\) over \(\mathbb ZH\) with \(4d\) columns this gives
\[
        JJ^*/5\ \le\ E_H(JP(U)J^*)\ \le\ JJ^*.                         \tag{3}
\]
The conclusion for all subgroups concerns the full projection.
It leaves open the use of other integral systems or of general integral matrices before expectation.

## Argument

### Conditional variances of the individual entries

Let \(D=\langle u,v\rangle\cong\mathbb Z^2\).
Every nonzero monomial entry before Walsh conjugation is, up to sign, \(h F h'\) for \(h,h'\in G\), with \(F=1\) or
\[
    F=\frac{(4-g)v^N-(4+g)}{(4-g)-(4+g)v^N},\qquad g=u+u^{-1},           \tag{4}
\]
where \(N\) is the number of blocks.
These are unitaries by [C2571 (9)](Yin_C_A2571_v1.md#a-positive-expectation-of-a-unitary) and the circle law.
A logarithmic estimate for a variance on \(D\) could use [C1597](Yin_C_A1597_v1.md#statement), applying expectation and positive elimination.
For a power estimate we instead use the bounded number of terms in (4).

If \(H\cap h D h'\) is empty, the expectation of the entry vanishes.
Otherwise choose \(q\in D\) with \(h q h'\in H\).
For \(K=D\cap h^{-1}Hh\), exactly the elements of \(Kq\) work in place of \(q\), by dividing the two group elements on the right.
Thus
\[
            E_H(h F h')=h Z q h',\qquad Z=E_K(Fq^{-1}).
\]
In particular the defect \(I-E_H(h F h')^*E_H(h F h')\) has the distribution of \(1-|Z|^2\) by unitary conjugation and [subgroup inclusion](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates).

Write \(f=F q^{-1}=A/B\) on \(\widehat D\), with integral Laurent polynomials of bounded absolute coefficient sum and \(B\ne0\) almost everywhere.
Use Haar probability and the annihilator \(\Lambda\) of \(K\).
The expectation onto \(K\) averages over translations by \(\Lambda\), as is seen on characters.
If \(f=Z\) almost everywhere then the defect vanishes.
Otherwise for some \(\zeta\in\Lambda\) the polynomial in \(x\)
\[
                     A(x)B(\zeta x)-A(\zeta x)B(x)                       \tag{5}
\]
has a coefficient of modulus at least one.
Indeed if all these polynomials vanished identically, translation and averaging would give \(f=Z\).
Some coefficient is therefore a nonzero function of \(\zeta\) on \(\Lambda\).
It is a finite sum of characters with integer coefficients, so after collecting equal characters its squared integral is at least one.

Fix this \(\zeta\).
On any \(\Lambda\)-invariant measurable set \(Y\) we have
\[
       \int_Y |f(x)-f(\zeta x)|^2\,dx
            \le4\int_Y |f-Z|^2\,dx=4\int_Y(1-|Z|^2)\,dx .
\]
This follows by subtracting the invariant mean, using invariance of \(Y\) and then orthogonality of conditional expectation.
Take \(Y=\{0<1-|Z|^2\le s\}\), using invariant representatives.
On at least half of \(Y\) the modulus in (5) is at most \(\|B\|_\infty^2\sqrt{8s}\).
The number of its terms is uniformly bounded.
Apply [C2708 (1)](Yin_C_A2708_v1.md#statement) with the single constant function, dividing by the largest coefficient.
It follows, allowing an enlarged constant for large \(s\), that the positive defect mass up to \(s\) is \(O(s^\gamma)\) for fixed \(\gamma>0\).
The bound is uniform even in the coset representative and \(N\).

### From defects to the two projections

For a square contraction \(X\) of order \(k\) the law of \(P(X)\) consists of the two branches \((1\pm t)/2\) of the singular law of \(X\).
Indeed polar decomposition identifies the positive singular part with copies of the symmetric two by two matrix having diagonal \(1/2\) and off-diagonal \(t/2\), using functional calculus.
The two remaining kernels have the same trace and each gives the value \(1/2\).
Consequently for \(0<s<1/2\),
\[
                         b_{P(X)}(s)\le b_{I-X^*X}(4s),                 \tag{6}
\]
since \(1-t^2\le2(1-t)\) and the zero branch for \(t=1\) is omitted.

For \(v\in H\) put \(B_H=E_H V\).
The Walsh matrix and the diagonal powers of \(v\) are over the subgroup algebra.
By bimodularity we may undo these changes before taking expectation and then restore them.
Before the changes the blocks are monomial matrices, meaning one nonzero entry per row and per column.
Entrywise expectation preserves the indicated positions with possible zeros.
Thus the defect of \(B_H\) is unitarily conjugate to a diagonal matrix of the individual defects just treated.
This proves the power estimate by (6) and \(E_H P(V)=P(B_H)\), using the full trace bound for \(s\ge1/4\).

For (2), centrality of \(v\) and \(\alpha^2+\beta^2=1\) give unitarity.
When \(v\in H\), direct multiplication gives
\[
           I-(E_H U)^*E_H U
                  =\beta^2\operatorname{diag}(I-B_H^* B_H,I-B_H B_H^*).
\]
The two diagonal defects have the same law by polar decomposition, so (6) gives the result.
If \(v\notin H\), the two off-diagonal entries of \(E_H U\) vanish, hence its norm is at most \(\beta\).
The lower bound for \(E_H P(U)\) follows and also (3) by bimodularity.

### Pairing the original Walsh summands

Write \(k\) for the order of \(H_r\).
As in [C2571](Yin_C_A2571_v1.md#a-positive-expectation-of-a-unitary), take the finite list of signed monomial unitaries whose means sum to \(q_0 H_r^2\) for a positive integer \(q_0\).
Here the means average the \(v\) circle.
Repeat each one twice and choose a power of two \(N\ge16\) large enough for the following placement and for \(2q_0\|H_r^2\|/N<1/2\).
For each original summand use a separate pair \(16j,16j+1\) among slots \(0,\ldots,N-1\).
In every other adjacent pair \(2i,2i+1\) place \(I,-I\).
Replace \(v\) by \(v^N\) in all summands, which preserves the means.
Use the real Walsh matrix with entries \(N^{-1/2}(-1)^{i\cdot l}\) on binary indices, with the dot product modulo two.
Conjugate by it and then by \(\operatorname{diag}(v^i I_k)\) to obtain \(V\) of order \(d=Nk\).

Write \(V_0\) for the pure padding operation with \(I,-I\) in every pair, and let \(P\) denote the common conjugate of the coordinate projection onto the repeated pairs.
Both \(V_0,V\) commute with \(P\), and \(V=VP+V_0(I-P)\).
The Walsh change sends the padding signs \((-1)^l\) to flipping the low bit, by orthogonality of the binary characters.
Thus \(V_0\) exchanges each adjacent pair with entries \(v,v^{-1}\), tensored with \(I_k\).

Let \(m\) be the order of \(v\) modulo \(\langle v\rangle\cap H\), with \(m=\infty\) allowed.
For \(m>1\), \(E_H V_0=0\).
The projection \(P\) preserves parity of the row index because every used pair includes both low bits, and their Walsh contributions cancel between different parities.
For even \(m\) this gives \(E_H(V_0P)=0\), since the entries of \(V_0P\) between opposite parities are scalar multiples of odd powers of \(v\).
The same vanishing holds for \(m=\infty\).

Bound \(P\) from above by the conjugated projection \(P_*\) using **all** slots congruent to zero or one modulo sixteen.
Its \(ij\) entry in block notation is \(v^{i-j}I_k/8\) if \(i,j\) have the same parity and belong to the same aligned block of sixteen, and zero otherwise.
In fact summing over the high bits forces equality of the high bits, and summing over the free lowest bit forces equality of parity.
Expectation keeps only differences divisible by \(m\), or only zero at infinity.
In each eight-element parity class we may undo the diagonal powers in the ambient algebra to compute the norm.
The resulting matrix on each residue class is the all-ones matrix divided by eight.
Hence
\[
 \|E_H P\|\le\|E_H P_*\|
      \le\frac18\left\lceil\frac{8}{m/\gcd(2,m)}\right\rceil
\]
for finite \(m\), with bound \(1/8\) at infinity.

Each of \(Y=VP,V_0P\) satisfies \(Y^*Y=YY^*=P\).
The block matrix with both diagonal entries \(P\) and upper right entry \(Y\), lower left \(Y^*\), is positive by factorization as the column \((Y,P)^{\mathsf T}\) times its adjoint.
Entrywise expectation preserves positivity, so \(\|E_H Y\|\le\|E_H P\|\) by Cauchy–Schwarz for the positive form.
For odd \(m\ge3\) the two contributions together give \(\|E_H V\|\le2(3/8)\).
For even \(m\ge4\) and at infinity just one contribution remains, giving at most \(1/2\).
In all these cases \(P(E_H V)\ge I/8\).

For \(m=2\) only \(VP\) remains.
Before conjugation this operator has identical entries within each adjacent pair of diagonal blocks, with zero blocks allowed.
Thus in each parity subspace the effect of the Walsh matrix reduces to the Walsh conjugation on the high bits, since the low bit factor acts on an identity.
The final diagonal entries in that subspace are \(v^{2i+\epsilon}\) for fixed \(\epsilon=0\) or \(1\), where the common power \(v^\epsilon\) cancels by centrality.
Only powers of \(v^2\in H\) remain.
Consequently in each parity we can again pass the changes through expectation.
The individual defects give the required power estimate by (6), with identity defects for zero blocks.
The case \(m=1\) was already proved.

### The integral equations and the shift

For any of the original Walsh lists, [C2571](Yin_C_A2571_v1.md#integral-equations-for-the-projection) gives integral equations on the original coordinates for \(x=Vy\).
The ordering argument changes neither the form of the individual entries nor the common normalizing factor canceled in those equations.
The mean \(E_G V\) is a direct sum of copies of a positive multiple of \(H_r^2\) of norm below \(1/2\).
Indeed the off-diagonal blocks average to zero by the unequal residues of the outer exponents modulo \(N\), and every squared Walsh weight is \(1/N\).
For the paired choice the multiple is \(2q_0/N\).
This gives the first line of (1) since \(H_r\) is injective with infinite negative logarithm.
For \(U\), \(E_G U\) consists of two copies of \(\beta E_G V\), giving the same conclusions.

Finally use the integral equations for a pair \(X=VY\) twice, substituting
\[
            (X,Y)=(5x_1-4v y_2,3y_1),\qquad
            (X,Y)=(3y_2,5x_2+4v^{-1}y_1).
\]
Since \(V^{-1}=V^*\), these equations are equivalent to \(x=Uy\).
No auxiliary coordinates or change of the Hilbert metric occurs.
This realizes \(P(U)\) as the asserted kernel projection.

## Current assessment

[Selected decision](#decision-reviewed-walsh-subgroups)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T09:44 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A uniform power bound at zero for every subgroup of the product despite interior divergence of the full projection. Both the original paired Walsh realization and an enlarged unitary are included. |
| argument | [Argument](#argument) | Entry variances on a two-dimensional torus, defect comparison, residue and parity calculations, and exact integral graph equations. |
| dependency | [C158 v3](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Subgroup inclusion and spectral laws. |
| dependency | [C2571](Yin_C_A2571_v1.md#decision-reviewed-single-modulus) | The injective divergent matrix and the Walsh realization by monomial blocks, including the graph equations on the original inputs. |
| dependency | [C2708](Yin_C_A2708_v1.md#decision-reviewed-uniform-characters) | Uniform power bound with constant weight, applied to the nonzero translated numerator. |
| support | [C2711](Yin_C_A2711_v1.md#decision-reviewed-amalgam-support) | Motivation for the unshifted expectation test. |
| support | [C1597](Yin_C_A1597_v1.md#decision-reviewed-positive-expectations) | Comparison with a logarithmic estimate for abelian variances. |

### Decision reviewed-walsh-subgroups

| Field | Value |
| --- | --- |
| date | 2026-12-31T09:48 |
| status | proved |
| reason | The variance estimate is uniform over the coset choices. Repeated pairs handle order two, and the remaining nontrivial orders admit a uniform gap. The condition excluding the central generator has been repeated in (3) for clarity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A uniform power bound at zero for every subgroup of the product despite interior divergence of the full projection. Both the original paired Walsh realization and an enlarged unitary are included. |
| argument | [Argument](#argument) | Entry variances on a two-dimensional torus, defect comparison, residue and parity calculations, and exact integral graph equations. |
| dependency | [C158 v3](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Subgroup inclusion and spectral laws. |
| dependency | [C2571](Yin_C_A2571_v1.md#decision-reviewed-single-modulus) | The injective divergent matrix and the Walsh realization by monomial blocks, including the graph equations on the original inputs. |
| dependency | [C2708](Yin_C_A2708_v1.md#decision-reviewed-uniform-characters) | Uniform power bound with constant weight, applied to the nonzero translated numerator. |
| support | [C2711](Yin_C_A2711_v1.md#decision-reviewed-amalgam-support) | Motivation for the unshifted expectation test. |
| support | [C1597](Yin_C_A1597_v1.md#decision-reviewed-positive-expectations) | Comparison with a logarithmic estimate for abelian variances. |
| review | [R2701](../audits/reviews/Yin_R_A2701_v1.md#finding) | Independent check of both graph projections, every subgroup, the power estimate, the conditional comparison and the retained shifted divergence. |

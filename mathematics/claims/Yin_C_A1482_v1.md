---
author: Yin
---
# A fixed sequence of sections testing torsion-free logarithms and ranks

A single increasing Følner sequence on the integer line suffices for two tests on the same integral matrices over a fixed finitely presented torsion-free group.
The rank test uses the exact zero modes of the sections.
The logarithmic test uses only positive singular values below a constant times the reciprocal of the length of a path.
Their total mass is bounded independently of that length, even though the number of sites grows quadratically.
The original operators all have a gap above zero.

I derived the comparison on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It couples the [single conjugacy orbit of C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) to a path with two endpoint equations.
The resulting comparison separates the positive spectral tail that matters from the size of the section.
It does not bound that tail.

## Statement

### Universal site sets

Take the group \(U\) and elements \(b,s\) of C413.
Write \(z\) for the generator of the direct factor in \(G=U\times\mathbb Z\).
Use left convolution, regular traces summed on matrix diagonals and
\[
 b_T(t)=\mathrm t\,1_{(0,t]}(|T|),\qquad
 J(T,h)=\int_{(0,h]}\log(h/x)\,d\mu_{|T|}(x)
           =\int_0^h b_T(t)\,\frac{dt}{t}\qquad(h>0).
\]
In particular \(L_-(T)=J(T,1)\) omits zero.

For every \(n\ge1\) set
\[
\begin{split}
 S&=\{-8,-5,-2,1,13\},\\
 R_n&=\{12i:0\le i<n\}\cup\{3,12n+6\},\\
 C_n&=\{12i+1:0\le i\le n\},\qquad V_n=(R_n+S)\setminus C_n,\\
 F_n&=R_n\cup V_n,\qquad I_n=[-100n^2,100n^2]\cap\mathbb Z,\\
 P_n&=I_n\cup(100n^2+40+F_n).
\end{split}                                                       \tag{1}
\]
These are increasing exhaustive Følner sets \(P_n\), independent of every matrix parameter below.

For a positive integer \(k\) and any \(A_0,A_1,A_2\in M_k(\mathbb Z)\), put
\[
              M_n=D+s^{-n} b s^n A_2,\qquad D=A_0+b A_1 .
\]
There are an explicit integral \(4k\)-by-\(2k\) matrix \(X\) over \(G\) with \(X^*X\ge I\) and a constant \(H\ge 1\) depending only on the triple and its size.
Let \(Y_n\) be the whole row section of \(X\) over \(U\) at \(P_n\), as in [C1474 (1)](Yin_C_A1474_v1.md#a-whole-row-section).
Then
\[
 \begin{split}
 r_{Y_n}&=2k\big(|I_n|+21+|F_n|+n+1+|V_n|\big)-\nu(M_n),\\
 b_{M_n}(t/H)&\le b_{Y_n}(t/n)\le b_{M_n}(Ht)
                                    \qquad(0<t\le1/H),              \tag{2}\\
 L_-(M_n)-2k\log H&\le J(Y_n,1/(Hn))\le L_-(M_n).
 \end{split}
\]
Here \(r\) is regular rank and \(\nu\) is kernel dimension on the input.
All three comparisons include singular \(M_n\).
In particular \(b_{Y_n}(1/(Hn))\le k\).

### Consequences

* The fixed-template uniform assertion of A0006 for all torsion-free groups is equivalent to
  \[
                 \sup_{n>0\ {\rm odd}} J(Y_n,1/(Hn))<\infty        \tag{3}
  \]
  for every triple.
* A0004 is equivalent to integrality of \(r_{Y_n}\) for all triples and odd \(n>0\).
  If A0004 fails then one fixed triple gives ranks with fractional parts dense in \([0,1]\).

In particular, for the uniform assertion, even an arbitrarily large finite bound in (3) for each triple would suffice.
The integral in (3) is **not divided by the number of sites**.

## Argument

### Difference equations on a path

The comparison here works in any group with marked elements \(b,s\).
Take variables \(u_i,v_i\), each with \(k\) coordinates, at \(0\le i\le n\).
Form the square matrix \(W_n\) of the equations with outputs
\[
 \begin{array}{ll}
               u_{i+1}-s u_i,\quad v_{i+1}-s v_i
                                               &(0\le i<n),\\
               v_0-D u_0,\quad v_n+b A_2 u_n .&
 \end{array}                                                       \tag{4}
\]
Multiplication by \(s^{-i}\) on each input pair and by \(s^{-(i+1)}\) on the corresponding difference outputs removes \(s\) from the differences in the transformed coordinates.
Also multiply the last output by \(s^{-n}\).
The end conditions now read \(v_0-Du_0,\ v_n+E u_n\), with \(E=s^{-n}bs^n A_2\), so \(D+E=M_n\).
Use the same variable names in these unitary coordinates.

The kernel consists of constant paths with \(v_0=D u_0\) and \(u_0\in\ker M_n\).
Its dimension is \(\nu(M_n)\).
On the input spectral subspace \([0,t]\) of \(|M_n|\), extend \(u\) by
\[
                    u_i=u,\qquad v_i=D u-(i/n)M_n u .
\]
The end residuals vanish, the norm of the outputs is at most \(t\|u\|/\sqrt n\) and the input norm is at least \(\sqrt{n+1}\|u\|\).
This map has closed image of the original dimension.
By [the dimension comparison of C448 (4)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold), subtracting the equal nullities gives \(b_{M_n}(t)\le b_{W_n}(t/n)\).

For the reverse comparison let \(e\) be the norm of all outputs on a path \(\xi\).
Telescoping and Cauchy–Schwarz bound both \(\|u_i-u_0\|\) and \(\|v_i-v_0\|\) by \(\sqrt n\,e\).
The end equations give
\[
              \|M_n u_0\|\le (3+\|E\|)\sqrt n\,e,\qquad
              \|\xi\|\le C\big(\sqrt n\|u_0\|+n e\big)
\]
for a fixed \(C\), since \(\|v_0\|\le\|D\|\|u_0\|+e\).
When \(u_0\) is orthogonal to the input spectral space of \(|M_n|\) on \([0,t]\) with \(0<t\le1\), this bounds \(\|\xi\|\) by \(C_1 n e/t\) for a fixed \(C_1\ge1\).
Thus the map taking \(u_0\) and projecting it onto that spectral space is injective on the input spectral space of \(|W_n|\) on \([0,t/(2C_1 n)]\).
Polar decomposition gives the dimension inequality, and subtracting the same nullities gives
\[
                            b_{W_n}(t/(2C_1 n))\le b_{M_n}(t).      \tag{5}
\]
The constants can be taken from the coefficient norms alone.

### The fixed matrix

With \(2k\)-square blocks set
\[
 \begin{split}
        L&=\begin{pmatrix}-D&I_k\\0&0\end{pmatrix},\qquad
        R=\begin{pmatrix}bA_2&I_k\\0&0\end{pmatrix},\\
        B&=c z^{-8}I_{2k}+ z^{-5}R+z^{-2}L
                    -z s I_{2k}+z^{13} I_{2k},\qquad
        X=\binom{I_{2k}}B .
 \end{split}
\]
Choose an integer \(c\) greater than \(6\) plus the sum of absolute values of all entries of the three integer matrices.
Then \(c>1+\|R\|+\|L\|+2\) by the triangle inequality, so both \(B\) and its adjoint are bounded below by one.
Every whole row section of \(B\) thus has row Gram matrix at least the identity.

As in [C1478](Yin_C_A1478_v1.md#two-adjacent-levels), rows at \(x\) of the second block of \(X\) see the sites \(x+S\), with coefficients indexed by those displacements.
In particular \(C_n\subset R_n+S\).
All sites of \(R_n\) are zero modulo three, those of \(C_n,V_n\) are one, and those of \(V_n+S\) are two.
The block from columns \(C_n\) to rows \(R_n\) realizes \(W_n\) after deleting zero rows.
Indeed at \(12i\) the two displacements \(1,13\) give the old and new variables of step \(i\).
At \(3\) only \(-2\) reaches \(C_n\), giving the left end equation, and at \(12n+6\) only \(-5\) does, giving the right end equation.
These are the only possibilities modulo twelve, with \(-8\) missing the selected columns in every case.

On \(F_n\) the identity rows at \(R_n\) give a separate identity.
At the sites of residue one the identity rows at \(V_n\) and the second rows at \(R_n\) give
\[
              \begin{pmatrix}
                    I&0\\ B_{R_n,V_n}&B_{R_n,C_n}
              \end{pmatrix}.
\]
The remaining second rows give a separate whole row section of \(B\) on \(V_n\).
A row shear with norm and inverse norm at most \(1+\|B\|\) removes the lower left block.
After this operation all positive singular values besides those of \(W_n\) are at least one.
The rank from \(F_n\) is \(2k(|F_n|+|V_n|)+2k(n+1)-\nu(M_n)\).

For the interval \(I_n\) use the same shear with all its identity rows.
What remains besides the identity is the block of \(B\) reaching exterior columns.
There are eight sites to the left and thirteen to the right.
The first eight row sites contain a triangular square block on the left exterior with diagonal \(cI_{2k}\), and the last thirteen contain one on the right with diagonal \(I_{2k}\).
There are no other exterior entries since the interval is longer than twenty-one sites.
These fixed blocks have bounded inverses by finite triangular substitution, with bounds depending only on the chosen coefficients.
Thus the section has rank \(2k(|I_n|+21)\) and its positive singular values are uniformly bounded below by some \(a>0\).

One has \(F_n\subset[-8,12n+19]\), so the gap of at least thirty-two sites in the starting positions of the two parts of \(P_n\) keeps their output row calculations on disjoint column sets.
The second part lies in \(I_{n+1}\) and contains \(O(n+1)\) sites.
This verifies nesting, exhaustion, the Følner condition and the rank in (2).

### Counting and integrating

Multiplication by either shear changes singular values by factors between \((1+\|B\|)^{-1}\) and \(1+\|B\|\) by [C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality).
Take \(H\) strictly greater than \(\max(1/a,2C_1(1+\|B\|),1)\).
For \(0<t\le1/H\) the interval contributes no positive singular value at or below \(t/n\).
The shear on the other part and (5) give
\[
       b_{Y_n}(t/n)\le b_{W_n}((1+\|B\|)t/n)
                         \le b_{M_n}(2C_1(1+\|B\|)t).
\]
Conversely \(b_{M_n}(t/H)\le b_{W_n}(t/(Hn))\le b_{Y_n}(t/n)\) by the interpolation and the same shear bound.
Integrating with \(dt/t\) from zero to \(1/H\) bounds the middle integral between \(J(M_n,1/H^2)\) and \(J(M_n,1)\).
Their difference when finite is at most \(2k\log H\), since the input dimension is \(k\).
This gives (2) also for infinite integrals.

### The two tests

Uniform lower bounds on the signed logarithm at any fixed integral template are equivalent to uniform bounds on its \(L_-\), since its norm is bounded by the coefficient sum.
Thus (2) gives the forward direction of (3).
For the reverse direction we specify the scope of the orbit being tested.

By [C561 (2)](Yin_C_A0561_v1.md#statement) it suffices to treat the values of any fixed integral word matrix on arbitrary marked tuples in the fixed finitely presented torsion-free \(V_*\).
The marked subgroups on \(r\) such elements are recursively presentable, since relations can be enumerated as consequences in the ambient finite presentation.
By [the two free lists of C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words), with the two marked elements there replaced by \(r\) elements, each such subgroup embeds in a recursively presented torsion-free two-generator group with the marked elements given by fixed words depending only on \(r\).
Indeed the lists consist of \(a^{-j}xa^j\) and \(h_j x^{-j}a x^j\) for \(0\le j\le r\), with \(h_0=1\).
The proof by projection to the two free generators and HNN normal form is unchanged, and formula (6) there gives the required words.
By the orbit assertion of C413 the two generators in turn are the same two fixed words in \(b,s^{-n} b s^n\) for some odd \(n>0\), up to a marked isomorphism.
All these inclusions preserve the regular distributions by coset decomposition.

After the fixed substitutions, linearize the word matrix in the two group letters with one variable for each successive letter application.
For a positive letter \(g\) use \(v-gu=0\) and for an inverse use \(g v-u=0\).
The block on new variables is triangular with unitary diagonal, with it and its inverse bounded uniformly since its size is fixed.
Keep the final integer linear combinations as output rows.
The resulting square matrix is a fixed triple evaluated at \(b,s^{-n} b s^n\).
Block elimination leaves the original word matrix and the triangular pivot up to bounded invertible row and column factors with uniformly bounded inverses, by the same finite substitutions.
The singular value comparison used for the shears bounds the change in \(L_-\) by a constant depending only on the fixed template, also when the original matrix has kernel.
Condition (3) and (2) applied to this triple give the required uniform bound.

Finally if A0004 holds, \(U\) has integral complex matrix ranks, so the first formula in (2) gives integral section ranks.
If A0004 fails, \(U\) contains a finitely presented torsion-free counterexample by C413, so its [actual nullity assertion](Yin_C_A0413_v1.md#two-ways-in-which-the-test-could-fail) gives a single triple with actual nullities dense in the unit interval along odd indices.
The first formula in (2) subtracts these from integers, proving the last conclusion.

## Current assessment

[Selected decision](#decision-reviewed-path-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T21:18 |
| status | open |
| reason | The quantitative comparison and the two global equivalences await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two tests on a fixed sequence of whole row sections over a finitely presented torsion-free group, using exact ranks and a bounded positive mass at reciprocal path length. |
| argument | [Argument](#argument) | Two transported coordinates, interpolation and telescoping, residue classes realizing the path, a fixed gapped matrix and passage from all templates to the conjugacy orbit. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | The universal finitely presented group, two free lists, marked orbit and dense actual nullities under a rank failure on that group. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Equality of fixed-template infima with those on the fixed finitely presented group in (2). |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | The dimension estimate (4) at a singular value threshold. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Singular tails under left and right multiplication. |
| dependency | [C1474](Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | Whole row sections in a direct product. |
| support | [C1478](Yin_C_A1478_v1.md#decision-reviewed-prescribed-section-limits) | Use of identity rows to isolate prescribed columns. |

### Decision reviewed-path-tests

| Field | Value |
| --- | --- |
| date | 2026-12-23T21:22 |
| status | proved |
| reason | I accept the proof. Telescoping and interpolation retain the exact nullity and compare both positive tails with a constant independent of the path length. The two orbit uses have the required scopes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two tests on a fixed sequence of whole row sections over a finitely presented torsion-free group, using exact ranks and a bounded positive mass at reciprocal path length. |
| argument | [Argument](#argument) | Two transported coordinates, interpolation and telescoping, residue classes realizing the path, a fixed gapped matrix and passage from all templates to the conjugacy orbit. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | The universal finitely presented group, two free lists, marked orbit and dense actual nullities under a rank failure on that group. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Equality of fixed-template infima with those on the fixed finitely presented group in (2). |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | The dimension estimate (4) at a singular value threshold. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Singular tails under left and right multiplication. |
| dependency | [C1474](Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | Whole row sections in a direct product. |
| support | [C1478](Yin_C_A1478_v1.md#decision-reviewed-prescribed-section-limits) | Use of identity rows to isolate prescribed columns. |
| review | [R1439](../audits/reviews/Yin_R_A1439_v1.md#finding) | Independent inspection of both tests, site sets, interval bounds and the singular value comparison with zero omitted. |

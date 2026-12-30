---
author: Yin
---

# A logarithmic trace norm bound for finite sums on torsion-free groups

On 30 December 2026 UTC for Yin on [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) I asked a strategy agent to look for reductions after [C2541](Yin_C_A2541_v1.md#statement).
That investigation combined an inverse theorem for the number of products with a two-sided test on an ordered group, giving qualitative finiteness of the support.
I checked the argument, chose the blocks by squared mass and made the extraction quantitative using [Gupta, Corollary 1.2 (1)](../audits/literature/Gup26/Yin_U001.md#gup26-u001).
This gives a logarithmic lower bound with an absolute constant.

## Statement

Let \(G\) be any torsion-free discrete group.
Use left convolution, the regular group trace \(\tau\) and its sum \(\mathrm t\) on matrix diagonals.
For a finite nonempty set \(S\subset G\), take
\[
             f=\sum_{g\in S} c_g g,\qquad c_g\in\mathbb C,\qquad
             |c_g|\ge1,\qquad M=\tau|f|.
\]
Then
\[
                   \log |S|\le C M,\qquad
      C=2(2^{33}r)^r,\quad r=23\,120\,000 .                         \tag{1}
\]
The details below give a smaller function of \(M\).
The size of the constant in (1) comes from an explicit covering estimate.
For a rectangular integral matrix \(Y\) with finitely many rows and columns, of any sizes, we obtain
\[
       0<\mathrm t|Y|\le M\quad\Longrightarrow\quad
                      \|Y\|_{\ell^1}\le M^5\exp(C M).                \tag{2}
\]
Here \(\ell^1\) sums all absolute coefficients.
No orderability hypothesis is imposed on \(G\).

The logarithmic order in (1) is sharp up to absolute constants.
For \(G=\mathbb Z\) and coefficients one on \(0,\ldots,N-1\), the absolute value of the Fourier sum at \(0<|t|\le\pi\) is at most \(\min(N,\pi/|t|)\) by the geometric series and the chord bound.
Integration with \(dt/(2\pi)\) gives \(M\le1+\log N\).

## Argument

Trace duality against the group unitaries gives \(|c_g|\le M\), so \(M\ge1\).
We first prove the estimate that will apply on one coset, and then count how much is lost in finding that coset.

### Testing on a group with a two-sided order

Let \(H\) admit a total order invariant under left and right multiplication.
Write \(F\in\mathbb C H\) for any nonzero finite sum with coefficients of modulus at least one on the support and \(\tau_H |F|\le M\).
We will show
\[
                        |\operatorname{supp}F|
                                  \le M^2\,1025^{8M+1}.             \tag{3}
\]
Use the method of [McGehee, Pigno and Smith as presented in Bloom and Green, Lemma 2.2 and Proposition 3.1](../audits/literature/BG26/readme.md#yin), with contractions on both sides of the test to account for noncommuting letters.
We prove the estimate directly.

List the support of \(F\) in increasing order, writing \(c_g\) for its coefficients here.
Start with a block consisting of the first element.
If the sum of squared moduli preceding the next block is \(W\), take the shortest following block of squared mass at least \(1024 W\).
Stop if there is not enough mass left.
For a full block of squared mass \(A\) and absolute sum \(D\) put \(B=D^{-1}\sum_{g\ \mathrm{in\ block}} c_g g\).
Then
\[
             \|B\|\le1,\qquad \|B\|_2=\sqrt A/D,\qquad
                   \tau_H(F^*B)=A/D\ge1,
\]
where \(\|\cdot\|_2\) is the group trace Hilbert space norm.
There are contractions \(U,V\), norm limits of group-ring elements supported on the elements at most the identity, with
\[
          I-UU^*\ge |B^*|/4,\qquad I-V^*V\ge |B|/4,\qquad
          \|U-I\|_2,\ \|V-I\|_2\le2\|B\|_2 .                        \tag{4}
\]
To see this choose a real polynomial in \(BB^*\) giving a finite selfadjoint \(P\) between \(|B^*|\) and \(|B^*|+\|B\|_2I\), by uniform polynomial approximation to the square root on \([0,1]\) and a constant shift.
In particular \(0\le P\le2I\) and \(\|P\|_2\le2\|B\|_2\).
Let \(J\) retain the strictly negative part of the support of \(P\) and half its identity coefficient.
Then \(J+J^*=P\), \(\|J\|_2\le \|P\|_2\).
Set \(U=(I+J)^{-1}\).
This is a contraction by accretivity, and the geometric inverse after multiplying \(I+J\) by a sufficiently small positive scalar uses only the nonpositive semigroup.
In fact \(\|I-\lambda(I+J)\|^2\le1-2\lambda+\lambda^2\|I+J\|^2<1\) for such \(\lambda\).
The difference \(U-I=-UJ\) has the claimed norm bound.
Moreover
\[
   (I+J)(I-UU^*)(I+J)^*=P+JJ^*,\qquad
   (I+J)P(I+J)^*\le2P+4JJ^*.
\]
The second inequality follows by bounding the squared norm of the sum of two vectors by twice the sum of their squared norms, and using \(P\le2I\).
It gives \(P+JJ^*\ge (I+J)P(I+J)^*/4\), hence the first lower bound of (4) by conjugation.
Repeat with \(B^* B\), keeping the same support orientation and using the adjoint order in both displayed products, to obtain \(V\).

Starting at \(T=0\), replace the preceding contraction \(T\) on each block by
\[
                          T'=UTV+B/4.
\]
It remains a contraction.
For unit vectors \(u,v\) the first term pairs in absolute value at most \(\|U^*u\|\|Vv\|\).
Polar decomposition and (4) bound the pairing of the second by
\(\sqrt{1-\|U^*u\|^2}\sqrt{1-\|Vv\|^2}\), and the sum is at most one.
The error \(UTV-T\) has \(2\)-norm at most \(4\|B\|_2\).
Its support is bounded above by the preceding block endpoint, since left and right multiplication by elements at most the identity can only decrease the index.
This persists under the norm limits by continuity of each coefficient.

The starting test zero has empty support.
At every step, in addition to the stated upper bound for the error support, the entire new test is supported through the end of the new block.
For the first block there is no error.
At any full block the error paired with \(F\) has absolute value at most
\[
                      4\sqrt W\,\|B\|_2
                        =4\sqrt{WA}/D\le A/(8D)
\]
by Cauchy–Schwarz on the preceding support.
Thus the real part of the pairing increases by at least \(A/(8D)\ge1/8\).
It cannot exceed \(M\) by trace duality, so there are at most \(8M\) full blocks.
On each such step the new cumulative mass is at most \(1025 W+M^2\), since a last term has squared modulus at most \(M^2\).
The final incomplete block increases the cumulative mass by a factor at most \(1025\).
Iterating from zero gives (3), since each site contributes at least one.

### A large subset with few differences

Put \(N=|S|\), \(k=\lceil2M^6\rceil\) and \(L=2^{18}k^{10}\).
For \(g\in G\) write \(r_g=\#\{(a,b)\in S^2:a^{-1}b=g\}\).
Hölder for the scalar spectral measure and the coefficient bound give
\[
       N^3\le(\tau|f|^2)^3\le M^2\tau|f|^4\le M^6\sum_g r_g^2,
\]
using the squared norm of \(f^* f\) for the fourth moment.
We include a counting version of the [Balog–Szemerédi–Gowers step in Tao, Theorem 5.2](../audits/literature/Tao08c/readme.md#yin) to have explicit losses for the next step.

Use two copies of \(S\), joining \(a\) to \(b\) when \(r_{a^{-1}b}\ge N/k\).
There are at most \(kN\) labels \(a^{-1}b\) on these edges since \(\sum r_g=N^2\).
The smaller counts contribute at most \(N^3/k\) to the sum of squares, leaving at least \(N^3/k\).
As \(r_g\le N\), the graph has at least \(N^2/k\) edges.

Call an ordered pair on the left bad if it has fewer than \(N/(100k^2)\) common neighbors.
Let \(T\) be the neighborhood of a uniformly random vertex on the right, and \(b(T)\) the number of bad ordered pairs in \(T\).
Then
\[
       \mathbb E |T|^2\ge N^2/k^2,\qquad
       \mathbb E b(T)\le N^2/(100k^2)
\]
by the mean degree and the probability that a given bad pair occurs.
Choose \(T\) with \(|T|^2-50 b(T)\ge N^2/(2k^2)\).
Keep \(D\subset T\) consisting of sites with at most \(|T|/5\) bad partners in \(T\).
Then \(|D|\ge9|T|/10\ge N/(2k)\).

Any \(a,e\in D\) have at least \(3|T|/5\) possible intermediate \(c\in T\) for which both pairs \(a,c\) and \(c,e\) are good.
Thus there are at least
\[
             \frac{3|T|}{5}\left(\frac{N}{100k^2}\right)^2
                  \ge\frac{N^3}{10^5 k^5}
\]
walks \(a,b,c,d,e\) of length four in the graph.
Their four successive differences have product \(a^{-1}e\), and at most \(kN\) possibilities at each position, using inverses in positions two and four.
For each element of \(D^{-1}D\) fix one choice of \(a,e\).
All the resulting label quadruples are distinct, since their product determines that choice and the starting point and the labels determine the walk.
Consequently
\[
            |D^{-1}D|\le10^5 k^9 N\le L |D| .                       \tag{5}
\]

### From differences to an ordered subgroup

Write \(n=|D|\), \(I(g)=|D\cap gD|\).
We have
\[
           \sum_g I(g)=n^2,\qquad \sum_g I(g)^2\ge n^3/L .
\]
Indeed \(ab^{-1}=cd^{-1}\) is equivalent to \(a^{-1}c=b^{-1}d\) for \(a,b,c,d\in D\).
Thus the second sum is the sum of squares of the multiplicities in (5), and the bound follows by Cauchy–Schwarz.
Let \(P=\{g:I(g)\ge n/(2L)\}\), a symmetric set containing the identity.
On \(P\) we retain at least \(n^3/(2L)\) in the second sum.
In particular \(|P|\ge n/(2L)\), and \(\sum_{g\in P}I(g)\ge n^2/(2L)\).
Averaging over the right factor gives a \(b\in D\) with
\[
                            |D\cap P b|\ge n/(2L).                  \tag{6}
\]

For each element of \(P^m\) choose a representation \(g_1\cdots g_m\), \(m\ge1\).
Independently choose \(x_i,g_i x_i\in D\).
There are at least \((n/(2L))^m\) distinct decompositions for that element with entries
\[
            g_1 x_1,\quad x_{i-1}^{-1}g_i x_i\ (2\le i\le m),
                     \quad x_m^{-1}.
\]
Their product recovers the element, hence the chosen representation, and the successive entries recover the \(x_i\).
The outside entries each have at most \(n\) possibilities and each internal entry has at most \(Ln\) by (5).
Therefore \(|P^m|\le2^m L^{2m-1}n\).

Put \(A=P^2\).
A maximal disjoint family of translates \(xP\) with \(x\in P^4\) has at most \(|P^5|/|P|\le64 L^{10}\) members.
Every other such translate meets one of these, so \(A^2\) is contained in the union of \(xA\) over the selected centers.
Adjoin their inverses and the identity to the centers.
The resulting set \(X\) satisfies
\[
        e\in X=X^{-1}\subset A^3,\quad |X|\le K=129L^{10},\qquad
                     A^2\subset X A.                              \tag{7}
\]
Here \(A\) is finite symmetric and contains the identity.
The passage to an approximate group is included to fix the conventions and constants, as in the product set approach of [Tao](../audits/literature/Tao08c/readme.md#yin).

Use [Gupta, Corollary 1.2 (1), arXiv v2](../audits/literature/Gup26/Yin_U001.md#gup26-u001) on this global group.
With \(u=\max(2^{32},\lceil\log_2 K\rceil)\), the set \(A\) meets at most \(2^{u^r}\) left cosets of a subgroup that is nilpotent modulo a finite normal subgroup.
That finite subgroup is trivial here.
Apply this to \(P\subset A\) in (6).
Some left coset of a nilpotent subgroup \(H\) meets \(S\) in at least \(N/(4kL\,2^{u^r})\) elements, since \(xH_0 b=xb(b^{-1}H_0 b)\) is a left coset of a conjugate subgroup.

The group \(H\) admits a bi-invariant total order.
For attribution see [Gardam, Proposition 1.172 and Corollary 1.176, pp. 43–44](../audits/literature/Gar23/readme.md#yin).
Indeed if \(x^n\) is central for \(n>0\), repeated commutation with \(x\) on any element \(y\) terminates by nilpotence.
If the last nonidentity commutator is \(z=[x,w]\), it commutes with \(x\), hence \(1=[x^n,w]=z^n\), a contradiction.
Thus \(x\) is central and the quotient by the center is torsion-free.
Induct on nilpotency class using the quotient order, ordering the central ties by a translation invariant order of the torsion-free abelian center, available by embedding it in its rational vector space.

For the resulting coset \(yH\), restrict \(y^{-1}f\) to \(H\), retaining just its coefficients there, and call this sum \(F\).
Then \(\tau_H|F|\le M\).
Indeed testing it against a contraction in the subgroup von Neumann algebra gives the same pairing as testing \(y^{-1}f\) against that contraction in the whole algebra, by the Fourier coefficients.
The trace and norm on the subgroup agree by right cosets.
Testing against the polar part proves the bound.
Use (3) on \(F\).
The two estimates imply
\[
                   N\le4kL\,2^{u^r} M^2\,1025^{8M+1}.               \tag{8}
\]
For explicit simplification, \(k\le3M^6\) gives \(u\le 2^{33}(1+\log M)\).
The maximum of \((1+t)^r e^{-t}\) over \(t\ge0\) is at \(r-1\) and at most \(r^r\).
Thus \(u^r\le (2^{33}r)^r M\).
The logarithm of the remaining factors in (8) apart from \(2^{u^r}\) is at most \(300M\) by substitution of \(k,L\), using \(\log M\le M\).
This gives (1).

### Matrix entries and the source of the quantitative bound

For rectangular integral \(Y\) with \(\mathrm t|Y|\le M\), each entry has trace norm at most \(M\) by testing a single matrix position against a contraction.
Also the number \(a\) of nonzero rows is at most \(M^2\).
Choose one signed group term in each such row in a position of nonzero collected coefficient with matching sign.
The test matrix of these terms has operator norm at most \(\sqrt a\), since every active row reads one coordinate with a unitary.
It pairs with \(Y\) to at least \(a\), so \(a\le M\sqrt a\).
Apply the same argument to the adjoint for columns.
Trace duality here follows by inserting the polar decomposition of \(Y\) and using the norm bound on the test against the positive trace functional from \(|Y|\).
The scalar bound and \(|c_g|\le M\) give (2), since there are at most \(M^4\) nonzero matrix positions.

Torsion-freeness is necessary for the support conclusion.
For \(G\) cyclic of order \(j\ge2\), the positive invertible scalar \(1+\sum_{g\in G}g\) has trace norm and identity coefficient two, with support size \(j\).
The sum is \(j\) times the projection onto constant vectors.

The finiteness of the support at bounded \(M\) also follows without the quantitative subgroup theorem.
Use the [coset extraction in C2510](Yin_C_A2510_v1.md#factoring-newly-occurring-elements), namely [Tao, Theorem 5.2](../audits/literature/Tao08c/readme.md#yin) applied to \(S^{-1},S\) with at least \(N^3/M^6\) ordered collisions, followed by [Breuillard, Green and Tao, Corollary 1.7](../audits/literature/BGT12/readme.md#yin).
The first subset has at least \(c_M N\) elements for some \(c_M>0\) and lies in boundedly many right cosets of a subgroup nilpotent modulo a finite normal subgroup.
Invert these cosets, use torsion-freeness and repeat (3).
This version supplies no logarithmic rate here.

On 30 December 2026 UTC I checked the repository's product set, support, ordered group and capacity records, with the public project discovery of [the earlier comparison](Yin_C_A2516_v1.md#scope-of-the-comparison).
The external search covered the Littlewood problem in nonabelian groups, bi-invariant orders, bounded Fourier algebra norms and quantitative covering by nilpotent cosets.
The method in (4) uses the test idea as presented in BG26, with a two-sided inverse in place of its scalar update.
The only external structure input for (8) is the stated v2 covering conclusion.
I make no priority claim.

## Current assessment

[Selected decision](#decision-reviewed-logarithmic-support)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T13:28 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The logarithmic lower bound (1) for complex coefficients, its order, the integral matrix bound (2) and the qualitative alternative. |
| argument | [Argument](#argument) | Ordered tests with squared mass, explicit extraction of a nilpotent coset, trace duality and the matrix and torsion comparisons through (8). |
| dependency | [Gup26 U001](../audits/literature/Gup26/Yin_U001.md#gup26-u001) | The global covering in Corollary 1.2 (1) of arXiv v2 for the approximate group satisfying (7), in the quantitative assertion. |
| dependency | [Tao08c](../audits/literature/Tao08c/readme.md#yin) | Theorem 5.2 for the qualitative alternative and comparison for the explicit energy extraction. |
| dependency | [BGT12](../audits/literature/BGT12/readme.md#yin) | Corollary 1.7 for the qualitative alternative only. |
| support | [BG26](../audits/literature/BG26/readme.md#yin) | Attribution to the McGehee, Pigno and Smith method in Lemma 2.2 and Proposition 3.1, with the two-sided test proved here. |
| support | [Gar23](../audits/literature/Gar23/readme.md#yin) | Attribution for the two-sided order in Proposition 1.172 and the quotient in Corollary 1.176, with the argument given here. |
| support | [C2510](Yin_C_A2510_v1.md#decision-reviewed-linear-growth) | Earlier product set argument for the qualitative comparison. |

### Decision reviewed-logarithmic-support

| Field | Value |
| --- | --- |
| date | 2026-12-30T13:33 |
| status | proved |
| reason | I accept the proof of the logarithmic lower bound and both support conclusions. The quantitative coset count uses the stated result of Gupta v2 with the source scope in Gup26 U001. The independent review checked the exact primary statement and its use. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The logarithmic lower bound (1) for complex coefficients, its order, the integral matrix bound (2) and the qualitative alternative. |
| argument | [Argument](#argument) | Ordered tests with squared mass, explicit extraction of a nilpotent coset, trace duality and the matrix and torsion comparisons through (8). |
| dependency | [Gup26 U001](../audits/literature/Gup26/Yin_U001.md#gup26-u001) | The global covering in Corollary 1.2 (1) of arXiv v2 for the approximate group satisfying (7), in the quantitative assertion. |
| dependency | [Tao08c](../audits/literature/Tao08c/readme.md#yin) | Theorem 5.2 for the qualitative alternative and comparison for the explicit energy extraction. |
| dependency | [BGT12](../audits/literature/BGT12/readme.md#yin) | Corollary 1.7 for the qualitative alternative only. |
| support | [BG26](../audits/literature/BG26/readme.md#yin) | Attribution to the McGehee, Pigno and Smith method in Lemma 2.2 and Proposition 3.1, with the two-sided test proved here. |
| support | [Gar23](../audits/literature/Gar23/readme.md#yin) | Attribution for the two-sided order in Proposition 1.172 and the quotient in Corollary 1.176, with the argument given here. |
| support | [C2510](Yin_C_A2510_v1.md#decision-reviewed-linear-growth) | Earlier product set argument for the qualitative comparison. |
| review | [R2528](../audits/reviews/Yin_R_A2528_v1.md#finding) | Independent review through (8), including the explicit constants, the rectangular estimate, the qualitative alternative, and the primary source application. |

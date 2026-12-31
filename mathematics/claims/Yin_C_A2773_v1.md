---
author: Yin
---

# Fourth moments of orbit sums and an effective logarithmic bound

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), two automorphisms can propagate small spectral spaces to exponentially many finite polynomials.
Their first two moments alone can leave a tail of order \(1/t\) at singular threshold \(e^{-t}\).
The fourth moment gives a summable improvement when the label images have bounded multiplicities and avoid concentration in cosets of nilpotent subgroups.
The estimate uses the quantitative product set argument of [C2549](Yin_C_A2549_v1.md#a-large-subset-with-few-differences).

## Statement

### Orbit data and the bound

Use left convolution on a torsion-free discrete group \(G\) and its regular probability trace summed over the matrix diagonals, denoted \(\mathrm t\).
Let \(P\in M_k(\mathbb C G)\), \(k\ge1\), be a positive contraction, with numerical identity coefficient \(P_e\ge\delta I_k\) for \(0<\delta\le1\).
Assume two group automorphisms \(a,b\), acting entrywise, satisfy
\[
                        (aP)^2\le C P,\qquad
                        (bP)^2\le C P,\qquad C\ge1 .                  \tag{1}
\]
Put \(S=\operatorname{supp}P\setminus\{e\}\), \(s=|S|\), and suppose \(s>0\).
For \(s=0\) the matrix has gap at least \(\delta\) already.
Use all \(N=2^n\) formal words \(w\) of length \(n\ge0\) in these two letters with repetitions counted, acting by composition.
Write
\[
 \begin{split}
      B_n &=\max_{g\in S,\ x\in G}\#\{w:w(g)=x\},\\
      \theta_n &=\sup_{g\in S,\ x\in G,\ L}
                  N^{-1}\#\{w:w(g)\in x L\},
 \end{split}
\]
where \(L\) ranges over finitely generated nilpotent subgroups, including the trivial subgroup.
In particular \(1/N\le\theta_n\le1\).

Use \(T=\log(2C/\delta)\), \(K_0=k(2s/\delta)^4\), \(r=23\,120\,000\), and
\[
       p(t)=\mathrm t\mathbf1_{[0,e^{-t}]}(P),\qquad
       h_n=6K_0 B_n^4\,
                2^{-2^{-33}(\log_2(1/\theta_n))^{1/r}} .
\]
Then
\[
        \boxed{\quad 2^n p(T2^n)\le h_n,\qquad
                 -\mathrm t\log P\le kT+T\sum_{n\ge0} h_n .\quad}     \tag{2}
\]
Here zero is included.
In particular, bounds
\[
          B_n\le B,\qquad \theta_n\le D\,2^{-\sigma n}
                         \quad(B,D\ge1,\ \sigma>0)                    \tag{3}
\]
give injectivity and an explicit finite bound.
The exponent \(1/r\) is very small.
The resulting constants are intended for summability.

### A group action giving the estimates

Assume every finitely generated nilpotent subgroup of \(G\) is cyclic.
Consider the action of the **abstract** free group on two generators by the given pair of automorphisms.
If the stabilizer in this free group of each nonidentity group element is cyclic, allowing the trivial subgroup, then
\[
                      B_n\le2,\qquad \theta_n\le 3\,2^{-n/4}.        \tag{4}
\]
No ordering of \(G\) is assumed.

### Application to integral squares and scaled Grams

For any \(A\in M_k(\mathbb ZG)\) and integer \(c\ge\max(1,\|A\|_{\ell^1})\) bounding the total absolute coefficient sum, take \(P=AA^*/c^2\).
Require the numerical lower bound and (1).
Under (3), this input has
\[
                \mathcal P_G(A)\ge k\log c-\tfrac12(kT+T\sum_n h_n)
\]
when \(s>0\), with the direct gap bound when \(s=0\).
The estimate is uniform with only \(k,c,C,B,D,\sigma\) fixed, by the choices of \(\delta\) and \(s\) below.
The symbol \(\mathcal P\) uses the summed logarithm of the strictly positive singular values.

In particular for **any complex** finite injective square \(A\) and \(X=AA^*\), the identity
\[
                 X=\lambda\,\alpha(A)\beta(A)^*,\qquad |\lambda|>1   \tag{5}
\]
is impossible under the hypotheses giving (4), with \(a=\alpha^{-1}\), \(b=\beta^{-1}\).
More generally (5) with bounded \(B_n\) requires \(\liminf_n\theta_n>0\).
In these assertions use \(S\) from \(X\).
The upper bound in (2) also applies without any exact identity (5).

## Argument

### Making the fourth moment large

By (1) and operator monotonicity of the positive square root,
\[
                     wP\le C^{1-2^{-n}}P^{2^{-n}}
\]
for every word of length \(n\).
Indeed start with the first applied letter and apply the remaining letters to its bound, then use induction on their number.
Set
\[
          Q=\mathbf1_{[0,e^{-TN}]}(P),\qquad
          Z=N^{-1}\sum_w wP-P_e,\qquad \eta=N\,\mathrm t Q .
\]
The bound and \(C e^{-T}=\delta/2\) give \(Q Z Q\le-(\delta/2)Q\).
Thus \(\mathrm t |Z|^4\ge(\delta/2)^4\eta/N\), by spectral comparison on that subspace for the selfadjoint \(Z\).

For each \(g\in S\) put \(S_g=\{w(g)\}\), here a set without multiplicities, and
\[
            E(U)=\#\{(x,y,z,t)\in U^4:x^{-1}y=z^{-1}t\}.
\]
The summand \(Z_g=P_g N^{-1}\sum_w w(g)\) of \(Z\) has fourth trace moment at most
\[
                         k B_n^4 E(S_g)/N^4 .
\]
Indeed \(P_g\) has norm at most one by compression, and the term count follows by taking the squared trace norm of order two of the scalar group polynomial multiplied on the left by its adjoint.
Each quadruple is weighted by at most \(B_n^4\).
The fourth trace norm of \(Z\) is at most the sum of those of its \(s\) summands.
For example expand \(Z^*Z\) and use the triangle inequality in trace square norm and
\(\|Z_g^* Z_h\|_2^2\le\|Z_g Z_g^*\|_2\|Z_h Z_h^*\|_2\) by tracial Cauchy–Schwarz.
Hence for some \(g\in S\)
\[
                     E(S_g)\ge\frac{\eta N^3}{K_0 B_n^4}.           \tag{6}
\]
This part works in arbitrary groups.

### Extracting a nilpotent coset

Assume \(\eta>0\), put \(V=K_0 B_n^4/\eta\) and \(d=\lceil 2V\rceil\).
The count is at most \(|S_g|^3\) since three terms determine the fourth.
Thus \(V\ge1\), \(|S_g|\ge N/V^{1/3}\), and \(E(S_g)\ge2|S_g|^3/d\).

Apply the counting argument of C2549 from the graph preceding its (5) through the coset conclusion after (7), with \(S_g\) as the set and \(d\) in place of its integer \(k\).
The only input used from the earlier moment argument there is this last lower bound for the count.
Explicitly, with \(m=|S_g|\), the pairs whose difference has multiplicity below \(m/d\) cost at most \(m^3/d\) in the count.
The remaining graph has at least \(m^2/d\) edges.
The four-step paths in the proof of (5) there give a subset of size at least \(m/(2d)\) with difference set at most \(L=2^{18}d^{10}\) times its size.
By [the passage from differences to an approximate group](Yin_C_A2549_v1.md#from-differences-to-an-ordered-subgroup) this gives a translate capturing at least \(m/(4dL)\) points, using a finite symmetric approximate group with parameter \(K=129L^{10}\).
For this precise convention [Gupta, Corollary 1.2 (1), arXiv v2](../audits/literature/Gup26/Yin_U001.md#approximate-groups-and-the-bound) gives a cover by at most \(2^{u^r}\) cosets of a finitely generated nilpotent subgroup, with
\[
                        u=\max(2^{32},\lceil\log_2 K\rceil).
\]
The finite normal subgroup in that result is trivial by torsion-freeness.
The right translation in C2549 (6) changes the subgroup by conjugation, allowed here.
Each captured label accounts for at least one word.
Consequently
\[
     \theta_n\ge \frac{m}{4dL\,2^{u^r} N}
                   \ge \frac1{4d^2 L\,2^{u^r}} .
\]
Since \(u\le 2^{32}(1+\log_2 d)\) and \(2+2\log_2 d+\log_2 L\le 2^{32}(1+\log_2 d)\), it follows that
\[
         (\log_2(1/\theta_n))^{1/r}
                      \le 2^{33}(1+\log_2 d)
                      \le 2^{33}\log_2(6V).
\]
The last bound uses \(d\le3V\).
This gives the first inequality of (2).
For the second, integrate \(p(t)\) first up to \(T\), then over \([T2^n,T2^{n+1}]\) by monotonicity.
The integral is \(-\mathrm t\log P\) by nonnegative integration, including infinite loss on a kernel.

Under (3), take \(n_0=\lceil2\log_2(D)/\sigma\rceil+1\) and \(b_0=(\log 2)\,2^{-33}(\sigma/2)^{1/r}\).
Then explicitly
\[
               \sum_n h_n\le 6K_0 B^4(n_0+r! b_0^{-r}).
\]
Indeed for \(n\ge n_0\) the decay factor is at most \(\exp(-b_0 n^{1/r})\), whose integral on the positive half-line is \(r! b_0^{-r}\) by substitution and integration by parts.

### Cyclic stabilizers

Use the free group \(F\) acting by \(a,b\).
The positive words of any given length meet each left coset of a cyclic subgroup of \(F\) in at most two words.
To see this, for distinct such words \(u,v\) the word \(u^{-1}v\) has, up to cyclic reduction, one nonempty negative run and one nonempty positive run.
Cancel a common prefix first, then a common suffix, leaving the two strings of equal positive length.
This cyclically reduced word is not a proper power, since repeating a cyclic word with both signs repeats its sign changes.
Among three distinct exponents along a cyclic subgroup two differ by at least two, proving the bound.
This immediately gives \(B_n\le2\).

For every infinite-order \(h\in G\) the stabilizer in \(F\) of the commensurability class of \(\langle h\rangle\) is cyclic as well.
Here the condition for \(v\in F\) is that \(v(h)^p=h^q\) for some nonzero integers \(p,q\).
The rational ratio \(q/p\) is unique by infinite order and defines a homomorphism to \(\mathbb Q^\times\) by taking common powers.
Any finite subset of its kernel fixes a common nontrivial power of \(h\), so is contained in a cyclic subgroup by hypothesis.
Hence the kernel is abelian.
If trivial the stabilizer itself is abelian.
Otherwise it preserves the axis in the free group's Cayley tree of a nonidentity member of the kernel.
Indeed all commuting nonidentity members have the same axis and the kernel is normal in this stabilizer.
For completeness, cyclic reduction gives the invariant line of a nonidentity element by repeating its reduced cyclic word.
The displacement off the line exceeds its translation length by twice the distance to the line, so the line is uniquely determined.
A commuting element preserves it and acts by translation, since the free action on the tree fixes no vertex and inverts no edge.
Any subgroup preserving that line therefore injects into the integer translation group of the line.
This proves cyclicity in the nontrivial kernel case and also for an abelian stabilizer.

It follows that for any \(g\ne e\) and any cyclic subgroup of \(G\), at most two positive words of a fixed length send \(g\) into that subgroup.
If one such word \(v\) exists, every other such word \(w\) satisfies \(v^{-1}w\) in the stabilizer of the commensurability class of \(\langle g\rangle\), since the two images are nonidentity elements of one cyclic group.

Now split a word as \(u v\) with \(i=\lfloor n/2\rfloor\) letters in \(u\) and \(n-i\) in \(v\).
Choose \(u,v\) independently uniformly, and let \(v'\) be an independent copy of \(v\).
For \(xL\) as in the definition of \(\theta_n\), Cauchy–Schwarz on the conditional probability given \(u\) shows
\[
 \begin{split}
 \Pr[u v(g)\in x L]^2
   &\le \Pr[u v(g),u v'(g)\in xL]\\
   &\le \Pr[v(g)=v'(g)]+\frac2{2^i}
    \le 2^{1-(n-i)}+2^{1-i}.
 \end{split}
\]
Indeed for fixed distinct suffix images their quotient in the order \(v(g)^{-1}v'(g)\) must be sent into \(L\) by \(u\).
Use the cyclic subgroup bound and the point bound for the two terms.
Taking square roots gives (4).

### Determinants

For the integral input the numerical matrix \([AA^*]_e\) is positive definite by hypothesis and has positive integer determinant.
Its norm is at most \(c^2\), so \(P_e\ge c^{-2k}I\).
Also \(s\le c^2\) by counting the products of coefficients.
The derived injectivity of \(P\) gives injectivity of the square \(A\) by equality of the support traces, and
\(\mathcal P_G(A)=k\log c+\tfrac12\mathrm t\log P\).
For \(s=0\) one has \(-\mathrm t\log P\le k\log(1/\delta)\).

For (5) normalize \(P=X/\max(1,\|X\|)\).
It has positive definite \(P_e\) by injectivity.
By [C2771](Yin_C_A2771_v1.md#the-gram-equation), (1) holds with \(C=q^2\), \(q=|\lambda|\), and
\(\liminf_{t\to\infty}t p(t)\ge k\log q>0\).
Thus \(s=0\) is impossible.
With \(B_n\) bounded, even one subsequence with \(\theta_n\to0\) contradicts (2).
This proves all the stated exclusions.

## Current assessment

[Selected decision](#decision-reviewed-orbit-moments)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T16:38 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two-automorphism estimate (2), its effective summable form (3), the action bound (4) and the applications to integral squares and (5). |
| argument | [Argument](#argument) | Common spectral space, fourth trace moment, extraction of a nilpotent coset, prefixed differences in a free action and the singular thresholds. |
| dependency | [C2549](Yin_C_A2549_v1.md#decision-reviewed-logarithmic-support) | The counting argument from the graph preceding (5) through (7), with the replacement count (6) here. |
| dependency | [Gup26 U001](../audits/literature/Gup26/Yin_U001.md#gup26-u001) | The global cover in Corollary 1.2 (1) of arXiv v2 for the same approximate group convention, with a finitely generated nilpotent subgroup in the torsion-free case. |
| dependency | [C2771](Yin_C_A2771_v1.md#decision-reviewed-all-continuations) | The two inverse letter bounds and the summed lower logarithmic tail required by (5). |

### Decision reviewed-orbit-moments

| Field | Value |
| --- | --- |
| date | 2026-12-31T16:43 |
| status | proved |
| reason | The fourth moment comparison and the quantitative nilpotent coset extraction give the stated summable loss when the two action estimates hold. The existence of such a pair is a hypothesis for this restricted bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two-automorphism estimate (2), its effective summable form (3), the action bound (4) and the applications to integral squares and (5). |
| argument | [Argument](#argument) | Common spectral space, fourth trace moment, extraction of a nilpotent coset, prefixed differences in a free action and the singular thresholds. |
| dependency | [C2549](Yin_C_A2549_v1.md#decision-reviewed-logarithmic-support) | The counting argument from the graph preceding (5) through (7), with the replacement count (6) here. |
| dependency | [Gup26 U001](../audits/literature/Gup26/Yin_U001.md#gup26-u001) | The global cover in Corollary 1.2 (1) of arXiv v2 for the same approximate group convention, with a finitely generated nilpotent subgroup in the torsion-free case. |
| dependency | [C2771](Yin_C_A2771_v1.md#decision-reviewed-all-continuations) | The two inverse letter bounds and the summed lower logarithmic tail required by (5). |
| review | [R2759](../audits/reviews/Yin_R_A2759_v1.md#finding) | Full independent verification with the indicated project inputs and an independent check of the definition, statement and applicability of Gupta v2, Corollary 1.2(1). |

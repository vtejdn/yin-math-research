---
author: Yin
---

# Transporting the prescribed right modules at a scalar divisibility test

On 30 December 2026 UTC for Yin on [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route), a parallel investigation obtained the projected transport below and a divisibility obstruction to remaining in the given module.
I checked the construction, used a comparison of positive words on the two coset graphs to recover all lower stages and counted the exceptional binomial indices.

## Statement

### Setup

Use the displayed circuits of [C2006](Yin_C_A2006_v1.md#statement) for the indicator of the first unit interval, with the finitely presented choice \(\Gamma=V_* * F(u,v)\) of the coefficient group.
Use left convolution of discrete groups and regular traces summed on matrix diagonals.
In a torsion-free \(G\supseteq\Gamma\), let \(Y=\sum_{s\in S}Y_s s\in\mathbb ZG\) be injective with nonzero coefficients of total absolute sum at most a fixed \(K\).
Let \(w_i\Gamma\), \(1\le i\le N\), be distinct left cosets.
In the notation of C2006, take \(P\asymp\sqrt L,\ \log Q\asymp P,\ m=\lfloor\theta\lceil L/(2\log Q)\rceil\rfloor\) with \(0<\theta<3/4\) fixed.
Use its \(N\)-by-\(D\) array \(V\) and its free subgroup \(\Lambda=\langle\zeta_1,\zeta_2\rangle\), setting
\[
           h=2-\zeta_1-\zeta_2,\qquad
           X=\sum_i w_i V_{i,\bullet},\qquad
           R=\mathbb QG,\quad R_0=\mathbb Q\Gamma,\quad A=\mathbb Q\Lambda .
\]
Assume only the exact condition \(YX\in(Rh^m)^D\).
Take any simultaneous splitting in [C2006 (14)](Yin_C_A2006_v1.md#the-same-translations-at-all-the-original-inputs), using the formal colors \(s\) oriented from inputs to outputs.
That is, keep inputs whose row is nonzero modulo \(R_0 h^m\) in some entry, and at each output \(y\Gamma\) partition the edges into parts with the separate sums of \(Y_s y^{-1} s w_j V_{j,\bullet}\) in \((R_0 h^m)^D\).
Each part is a vertex.
There is no bound required on the number of extra output vertices.
When specified, use the graphical \(Gr(3)\) condition of [C2518](Yin_C_A2518_v1.md#the-cost-of-passing-to-essential-pieces) with respect to automorphisms preserving these oriented labels.
All asymptotic statements concern sufficiently large \(L\) with the indicated fixed parameters.
Right modules will be used throughout.
The letter \(u\) below used for an integer cutoff is separate from the free generator in \(\Gamma\).

Write
\[
 F_k=X_k h^{-m},\qquad E_k=YF_k,\qquad
 M=\sum_{k=1}^D [E_k]R_0\ \subseteq\ R/YR .
\]
The \(F_k\) are square summable, the \(E_k\) belong to \(R\), and the proof of C2006 (3) uses only divisibility and injectivity.
For \(YU\in R,\ U\in\ell^2(G)\), injectivity gives the test
\[
 [YU]\in M\quad\Longleftrightarrow\quad
 U-\sum_l F_l f_l\in R\quad\text{for some } f_l\in R_0.              \tag{1}
\]
In particular equality modulo finite rational sums must hold on each input coset separately.

For column \(k\) let \(i(k,t)\) be its original \(a-1\) coordinate at \(x_t\), \(0\le t<m\), and put \(i_k=i(k,0)\).
By [the construction of the columns](Yin_C_A2006_v1.md#the-finite-input-columns), on that row the only entry of \(V\) is
\[
                  \lambda_k^t h^t(a-1),\qquad
         \lambda_k=C'_k/Q,\qquad C'_k=(D_0 C)_{kk}
\]
with the diagonal repeated on the long summands.
All these rows survive in the split graph since \(a\) commutes with \(\Lambda\) and belongs to a different left coset of \(\Lambda\) from the identity.
Indeed divisibility by \(h^m\) would force a nonzero constant to be right divisible by \(h\) after canceling \(h^t\) in one of the cosets.

Let \(\sigma\) be a label-preserving automorphism of the split graph with \(\sigma i_k=i\).
Use its restriction on the component \(C_k\) of \(i_k\), allowing a different target component.
Set
\[
  g=w_{i_k}^{-1}w_i,\qquad B=\Lambda\cap g\Gamma g^{-1},\qquad
  \phi(b)=g^{-1}b g\quad(b\in B).
\]
Then \(B\) has finite index in \(\Lambda\).
In fact [C2006 after (15)](Yin_C_A2006_v1.md#the-same-translations-at-all-the-original-inputs) gives a finite-index subgroup of \(\Lambda\) whose conjugate by \(w_{i_k}\) consists of actual closed path products at \(i_k\).
The same products fix \(w_i\Gamma\) by following the paths under \(\sigma\).

Write \(\pi_C\) for restriction of group coefficients to a set \(C\).
For \(f\in A\) form
\[
 U_{\sigma,k}(f)=
       \sum_{j\in C_k\ {\rm input}}
          \pi_{w_{\sigma j}\Gamma}\big(w_j V_{j,k}h^{-m} f g\big),
 \qquad
 \Psi_{\sigma,k}([f])=[Y U_{\sigma,k}(f)].                            \tag{2}
\]
This maps \(A/h^m A\) **injectively** to \(R/YR\) as right \(\mathbb QB\)-modules, with \(b\) acting on the target by right multiplication by \(\phi(b)\).
The map uses the original row representatives and the original scalar \(Y\).
For each fixed \(f\) its output before taking classes lies on the recombined outputs of the target component.
The induced map on \((A/h^m A)\otimes_{\mathbb QB,\phi}R_0\) stays injective, even in the direct sum over all \(k\) for any one \(\sigma\).

Set \(\delta=10^{-9}\) and \(u=\lfloor P^\delta\rfloor\).
For the displayed arithmetic circuits and \(Gr(3)\), all but \(o(D)\) distinguished inputs \(i_k\) have at least a fraction \(cP^{-1+3\delta}\) of their orbit, hence at least \(cD P^{-1+2\delta}\) different target inputs \(i\), for which **every** such \(\sigma\) satisfies
\[
       \Psi_{\sigma,k}^{-1}(M)\ \subseteq\ h^u A/h^m A.              \tag{3}
\]
In particular even the class of \(1\) goes outside the prescribed image, since augmentation excludes membership in \(hA\).
For each such target the image of (2) in \((R/YR)/M\) has a quotient isomorphic over \(\mathbb QB\) to \(A/h^u A\).
One automorphism gives at least \(cD P^{-1+3\delta}\) such transports simultaneously.
The subgroups \(B\) and their embeddings can vary.
The direct sum assertion is in \(R/YR\) for a single automorphism and does not give a direct sum modulo \(M\) or across different automorphisms.

### Overlap at designated coordinates

Suppose \(i=i_l\) is distinguished and \(\Psi_{\sigma,k}([f])\in M\) for \(f\notin h^m A\).
Take \(0\le r<m\) largest with \(f\in h^r A\), and set \(d=m-r\).

* The two subgroups \(B_1=\Lambda\cap g\Lambda g^{-1},\ B_2=g^{-1}B_1g\) have finite index in \(\Lambda\).
  The map \(\phi\) on \(B_1\) is induced by a rooted isomorphism of their directed coset graphs with the two positive generators.
  The isomorphism may permute the two outgoing labels at each vertex.
  In particular it preserves lengths of reduced loops and positivity of based positive loops in both directions.
  We obtain the coefficient identity (8b) and the stage test (10) for every \(0\le t<d\).
* If \(d\ge m/2\), then
  \[
        |C'_k|\ \text{divides}\ |C'_l|,\qquad
        0\le\log|C'_l|-\log|C'_k|\le C\log L .                       \tag{7}
  \]
  Except for \(o(D)\) source columns \(k\), every target \(i_l\) giving such an overlap satisfies \(C'_k=C'_l\).

Also the literal right multipliers preserving \(M\) form a group containing \(\Gamma\) with index at most two as in (12).
For \(Gr(3)\) the spectral estimate (13) gives the contribution of several transports when their early rows can be separated.
It does not in general turn the direct sum assertion into additional trace dimension.

## Argument

### The projection in (2)

For each output part let \(y'\) be the representative of the output coset at its image under \(\sigma\).
On an edge of color \(s\) from \(j\) in this part,
\[
 s\,\pi_{w_{\sigma j}\Gamma}=\pi_{y'\Gamma}\,s
\]
on coefficient vectors, since \(s w_{\sigma j}\Gamma=y'\Gamma\).
Hence the new output part is the projection onto \(y'\Gamma\) of
\[
       \left(\sum_{(s,j)\ {\rm in\ the\ part}}Y_s s w_j V_{j,k}\right)
                         h^{-m} f g .
\]
This has finite rational support by [C2006 (14)](Yin_C_A2006_v1.md#the-same-translations-at-all-the-original-inputs).
Every input still has all its colors, so recombining gives \(Y U_{\sigma,k}(f)\in R\).
The projections commute with right multiplication by \(\phi(B)\), and \(f\in h^m A\) gives a finite rational input.
This proves well-definedness and the stated linearity.
For \(f=1\) the trace Hilbert norm of the split output, with matrix coordinates summed, is at most \(\exp(-\theta L/2+o(L))\) by the estimate before C2006 (15) and \(\|h^{-m}\|\le\exp(O(P))\).
Recombination costs at most \(\sqrt K\) since any occupied output coset has at most \(K\) terms.
The input norm is at least \(2^{-m}\) by its coefficient at \(w_i\).

### Coefficients on the free group

On positive words \(x\) of length \(n\), including the empty word,
\[
          h^{-d}(x)=2^{-d-n}\binom{n+d-1}{d-1},\qquad d\ge1,          \tag{4}
\]
and it is zero elsewhere.
Indeed the series from [C2006](Yin_C_A2006_v1.md#closed-paths-in-the-actual-translation-graph) with these binomial weights converges in the trace Hilbert norm since level \(n\) has \(2^n\) sites.
Multiplication by \(h\) gives the preceding power by the binomial identity, with the identity vector at the last step.
Use the homomorphism \(\chi:\Lambda\to\mathbb Z\) sending both generators to one.

If \(f\notin h^m A\), write \(f=h^r f_0\), \(f_0\notin h A\), \(0\le r<m\), and \(d=m-r\).
For every finite-index \(B_1\le\Lambda\) there is a long \(z\in B_1\) starting with a positive letter such that on all \(v z\) with \(v\) positive the function \(h^{-d}f_0\) is \(2^{-|v|}\) times a polynomial in \(|v|\) of degree exactly \(d-1\).
To see this, \(h^{-1}f_0\) has infinite support, since its coefficients are rational and otherwise \(f_0\in h A\).
Choose a nonzero site longer than every word in \(f_0\).
It must start positively.
Prefixing any positive word preserves which terms in the convolution contribute, and multiplies the coefficient of \(h^{-1}f_0\) by the corresponding inverse power of two.
One can prefix it into \(B_1\) because positive words act transitively on the finite coset space \(\Lambda/B_1\), the inverse of each generator acting by a positive power there.
At this \(z\), the leading coefficient in (4) after convolution is nonzero by exactly the same nonvanishing sum as for \(h^{-1}f_0\).

We also need a two-sided consequence.
Choose \(b=\zeta_1^q\in B_1\), \(q>0\).
If \(v_0\in A\) and
\[
      (v_0 h^{-d} f_0)(x b^n z)=0
         \quad\text{eventually for each }x,z\in B_1,               \tag{5}
\]
then \(v_0\in A h^d\).
Otherwise write \(v_0=v_1 h^j\) with \(j<d\), \(v_1\notin A h\).
By the same argument on the other side, choose \(x\in B_1\) ending positively, longer than the words of \(v_1\), with \((v_1h^{-1})(x)\ne0\).
Use the preceding \(z\).
For each pair \(p,t\) from the supports of \(v_1,f_0\), the two words \(p^{-1}x,\ zt^{-1}\) end and start positively, respectively.
They have no cancellation against \(b^n\).
Hence \(p^{-1}x b^n zt^{-1}\) is positive exactly when both end words are positive.
By (4) the coefficient of \(2^{-qn} n^{d-j-1}\) in the convolution is a nonzero constant times \((v_1 h^{-1})(x)(h^{-1} f_0)(z)\).
This contradicts (5).

On the target row \(i\), at the sites \(w_i\phi(s)\) for \(s\in B\), the coefficient of \(U_{\sigma,k}(f)\) in (2) is
\[
                          -(h^{-d} f_0)(s).                        \tag{6}
\]
Indeed only the source row \(i_k\) contributes there, and the term with \(a\) is on \(a\Lambda\).
Taking \(s=b^n z\) as above in \(B\) proves infinite support.
Injectivity of \(Y\) proves the asserted injection in (2).

### Induction to the original coefficient ring

Put \(B'=\phi(B)\).
Use representatives \(t\) of the right cosets \(B't\) in \(\Gamma\), so an element of the induced domain has unique coordinates \([f_t]\in A/h^m A\) with finitely many nonzero entries.
The induced map takes it to \(\big[\sum_t Y U_{\sigma,k}(f_t)t\big]\).
On the row \(i\), after removing \(w_i\), the term from \(-1\) in \(a-1\) lies on \(B't\) and has infinite support for each nonzero \([f_t]\) by (6).
If \(g^{-1}a\Lambda g\) misses \(\Gamma\), the \(a\)-terms on this row vanish.
Otherwise take \(y=g^{-1}a z_0 g\in\Gamma\), \(z_0\in\Lambda\).
The \(a\)-term at \(t\) lies on \(y B't\), since \(g^{-1}a\Lambda g\cap\Gamma=y B'\).
The element \(y\) normalizes \(B'\) because it normalizes both \(\Gamma\) and \(g^{-1}\Lambda g\).
No nonzero power of \(y\) belongs to \(B'\) since \(a\) commutes with \(\Lambda\) and no nonzero power of \(a\) lies in \(\Lambda\).
Thus left multiplication by \(y\) permutes the cosets \(B't\) in infinite orbits.
In a nonempty finite list of nonzero coordinates one coset has no predecessor on the list.
There the negative term has infinite support and no other term can cancel it.
This proves injectivity by (1) with zero right coefficients.

For a fixed \(\sigma\) the row \(\sigma i_k\) receives zero from all source columns other than \(k\), for any of the right multipliers, by the original distinguished rows and the projections in (2).
This proves injectivity on the direct sum of the induced domains.

### Which target rows can keep a class in \(M\)

Suppose \(\Psi_{\sigma,k}([f])\in M\), with \(r,d,f_0\) as above.
If the target row \(i\) in \(V\) uses only stages \(p\ge u\), then \(r\ge u\).
Indeed along \(s=b^n z\) in (6) the input \(U_{\sigma,k}(f)\) on this row has coefficients \(2^{-qn}\) times a polynomial of degree \(m-r-1\) with nonzero leading term.
In \(\sum_l F_l f_l\) the terms are evaluations of \(h^{p-m}\) at elements
\[
                        c^{-1}\phi(b)^n \phi(z)t^{-1}
\]
with \(c,t\in\Gamma\) fixed for each term.
Nonnegative exponents give zero eventually.
For a negative exponent, membership of the argument in \(\Lambda\) occurs on an arithmetic progression, at most once or never, by intersecting the cyclic subgroup with a conjugate of \(\Lambda\).
On a common subprogression each surviving argument is of the form \(x y^j z'\) in \(\Lambda\) with \(y\ne e\).
After cyclic reduction of \(y\), fixed words at the ends remove only bounded lengths.
Consequently positivity is eventually constant and in the positive case the length is affine in \(j\) by \(\chi\).
The contribution is an exponential times a polynomial of degree at most \(m-u-1\).
Distinct positive exponential bases times polynomials are independent on a tail, by dividing by the largest base to the power \(j\) and successively removing its polynomial.
This gives \(r\ge u\).

On such a late row the same conclusion applies to **every** coordinate \([f_t]\) in the induced domain, even in a sum for a fixed \(\sigma\).
Suppose the minimum order \(r\) of the nonzero coordinates of the \(k\)-th summand is below \(u\).
Take a coset of minimum order with no predecessor of minimum order, using the permutation above when an \(a\)-term is present.
Use sites \(w_i\phi(b^n z)t\) for this coset and choose \(z\) for \(f_t\) as in (6).
If the predecessor \(B't'\) contributes there, its argument in the free group is
\[
                  a^{-1} b^n z\,g t(t')^{-1}g^{-1}.
\]
Since \(a\) commutes with \(b\), this is \(b^n\) times a fixed member of \(\Lambda\).
The predecessor has larger order, so its contribution after removing \(2^{-qn}\) has strictly smaller polynomial degree.
All the other source columns vanish on the row.
The same comparison contradicts (1).
Thus the kernel modulo \(M\) on the direct sum of all the late-target summands is contained in the direct sum of their induced \(h^u A/h^m A\) submodules.

### Directed coset graphs at the two inputs

Use the notation of (2) and let \(i=i_l\).
Suppose \(\Psi_{\sigma,k}([f])\in M\) with \(f=h^r f_0\notin h^m A\), \(f_0\notin hA,\ d=m-r\).
Write the coefficients in (1) as \(f_j\in R_0\).
We first prove the assertion about the two rooted graphs, allowing \(d=1\).
The right cosets used in the graphs are \(B_j x\), with two directed edges from each coset by right multiplication by \(\zeta_1,\zeta_2\), and root \(B_j\).
Backward steps read the inverse letters.
Throughout this proof a positive word may be empty.

At the target row \(i_l\), (1) says, outside finitely many \(s\in B\),
\[
        \big((a-1)h^{-m} f_l\big)(\phi(s))=-(h^{-d}f_0)(s).           \tag{8}
\]
The left side uses only finitely many right cosets of \(\Lambda\) in \(\Gamma\), since \(a\) commutes with \(\Lambda\).
For \(z\in B\) as in the positive-prefix calculation, every sufficiently long positive \(v\in B\) gives a nonzero value at \(s=vz\).
Thus these \(v\) lie in finitely many right cosets of
\[
           B_1=\Lambda\cap g\Lambda g^{-1}=\phi^{-1}(\Lambda)
\]
where the preimage is in \(B\).
Indeed take the preimages of the occupied right cosets and remove \(z\) on the right.
Every positive word can be extended on the right into \(B\) by a positive suffix from a fixed finite list, using the finite space \(B\backslash\Lambda\).
Hence all positive words together meet just finitely many right cosets of \(B_1\).
These cosets are preserved by both generator permutations and hence their inverses, proving finite index in \(\Lambda\).

Put \(B_2=\phi(B_1)=\Lambda\cap g^{-1}\Lambda g\) and \(t_l=\pi_\Lambda((a-1)f_l)\).
On \(B_1\) use \(h^{-m}t_l\) on the left of (8).
For \(z\in B_1\) now chosen as in (6), the right side at \(s=v z\) is nonzero for every sufficiently long positive \(v\in B_1\).
By (4), \(\phi(v)\) is a positive word followed by one of a fixed finite set of suffixes, allowing reduction at the join.
Enlarge the list for short words.
Also
\[
                           \chi(\phi(b))=|b|
                \quad (b\in B_1\text{ positive}).                     \tag{8a}
\]
For a nonempty \(b\) take \(v=b^n\).
In the left side of (8) each term evaluates (4) at \(\phi(b)^n\) followed by a fixed word.
Cyclic reduction of \(\phi(b)\ne e\) shows that the resulting reduced word is eventually always positive or always fails positivity.
Indeed the fixed prefix and suffix after cyclic reduction can affect only boundedly many end letters.
Whenever positive its length is \(n\chi(\phi(b))\) plus a constant.
Thus the eventual nonzero left side has the form \(2^{-n\chi(\phi(b))}\) times a nonzero polynomial in \(n\), while the right side has base \(2^{-|b|}\).
Comparison proves (8a).

To see finite index of \(B_2\), note that at arbitrarily large lengths \(n\) there are at least \(c2^n\) positive words in \(B_1\), for some \(c>0\) depending on the subgroup.
This follows by adjoining one of finitely many bounded positive closing suffixes to all words of any given length and selecting the most frequent added length.
Their images have an all-positive prefix of length \(n-O(1)\), with a bounded suffix, by (8a) and the finite suffix list.
Only boundedly many images can have a given such prefix.
The subgroup \(B_2\) is finitely generated since \(B_1\) is, by taking a path to each vertex of its finite graph and closing the single edges with these paths and their inverses.
In the graph of \(B_2\), prefixes of every reduced word in \(B_2\) visit just a fixed finite set of vertices in total.
Use the union of the paths of a finite generating list and their inverses, since reduction only cancels backtracking.
For infinite index the exit argument of [C2006](Yin_C_A2006_v1.md#closed-paths-in-the-actual-translation-graph) makes the proportion of positive words of length \(n-O(1)\) staying there tend to zero.
From each vertex there would be a positive exit of bounded length, so every block of that length has conditional escape probability bounded below.
This contradicts the preceding count.

The same bounded suffix conclusion holds for \(\phi^{-1}\) on positive words of \(B_2\).
Indeed take a long point of \(B_2\) at which \(h^{-m}t_l\) is nonzero, available by (8), longer than every word of \(t_l\).
It starts positively.
Prefixing by a positive word in \(B_2\) gives a coefficient equal to an inverse power of two times a polynomial of the prefix length, nonzero at length zero.
It is nonzero for all sufficiently large lengths.
Apply (8) in the reverse direction, now with the support of \(f_0\).

In fact \(\phi\) and its inverse take positive subgroup words to positive words **without** any suffix correction.
For either prescribed first letter take arbitrarily long positive \(v\in B_2\) starting with that letter, for instance the appropriate powers.
Write \(\phi^{-1}(v)=p c'\) with \(p\) positive and \(c'\) in the finite suffix list.
Append to \(p\) a bounded positive word \(q\) closing it into \(B_1\).
Then \(\phi(p q)=v\phi((c')^{-1}q)\) differs from \(v\) by only a bounded right factor.
This supplies arbitrarily long images of positive words starting with either chosen letter.
If the image of another positive subgroup word contained a negative letter, append one of these words with no cancellation at the join of the images.
That negative letter would occur arbitrarily far from the right end, contradicting the bounded suffix property.
Interchange \(B_1,B_2\) to prove the converse.
Equation (8a) now gives a length-preserving bijection of the closed positive words at the roots.

For a vertex of the graph of \(B_1\) let \(p\) run over positive paths from the root to it, and \(q\) over positive paths returning from it.
Fix one such \(p_0\) and take the longest common prefix \(w_0\) of all \(\phi(p_0 q)\).
Write \(\phi(p_0 q)=w_0 z(q)\), so the words \(z(q)\) have empty common prefix.
The reduced form \(w(p)\) of \(\phi(p p_0^{-1})w_0\) is positive.
Otherwise take a \(z(q)\) having no cancellation against its last letter, possible by the common prefix property, contradicting positivity.
Thus
\[
                            \phi(p q)=w(p) z(q)
\]
as positive words.

Both finite graphs have the same number \(N_*\) of vertices.
Indeed on either graph the uniform positive walk has a doubly stochastic transition matrix and is irreducible since each generator is a finite permutation with inverse a positive power.
Its Cesàro averages converge to the uniform matrix.
Any cluster matrix has columns fixed by the transition matrix, hence constant by the maximum principle, and has column sums one.
Closed positive word counts divided by \(2^n\) have the same Cesàro average at both roots by the bijection, proving the equality of vertex counts.
For a fixed prefix \(p\), the Cesàro average of the counts of closed positive words starting with \(p\), divided by \(2^n\) at length \(n\), is \(2^{-|p|}/N_*\).
For a suffix \(q\) it is \(2^{-|q|}/N_*\), since the starting vertex for that suffix to end at the root is unique.
Their images start with \(w(p)\) or end with \(z(q)\), respectively.
Hence \(|w(p)|\le|p|\) and \(|z(q)|\le|q|\).
Both are equalities by taking the total length.

All positive paths from the root in either graph have a positive return path, and every proposed positive suffix has some positive prefix closing it.
Consequently the inverse construction gives inverse bijections of positive prefixes and suffixes by cutting at these lengths.
Two prefixes end at the same vertex exactly when they have the same set of closing suffixes.
Thus \(p\mapsto w(p)\) determines a bijection of the vertices preserving the root.
For an edge of label \(a'\) at the end of \(p\), choose any return \(q\) after this edge.
Then \(w(pa')z(q)=w(p)z(a'q)\).
So \(w(pa')\) extends \(w(p)\) by one letter depending only on the edge, with the same assertion for the inverse.
We obtain a based directed graph isomorphism.
Its operation on all root loops is \(\phi\), since positive loops generate the subgroup.
For the latter assertion, use the single-edge generators above with positive paths to the vertices.
If \(p'\) is the chosen path to the endpoint then \(pa'(p')^{-1}=(pa'q)(p'q)^{-1}\).

Read any reduced word from the root using also backward steps.
Sending the path across the isomorphism and reading its labels gives a permutation \(\psi\) of \(\Lambda\), since the inverse graph map reverses this construction.
It satisfies \(\psi(bx)=\phi(b)\psi(x)\) for \(b\in B_1\), by adjoining the based loop and canceling backtracking.
Define the permutation \(\Theta(x)=\psi(x^{-1})^{-1}\), also writing \(\Theta\) for the corresponding unitary on the coefficient space.
It satisfies \(\Theta(xb)=\Theta(x)\phi(b)\), fixes \(e\) and commutes with left multiplication by \(h\), because the two backward edges at every vertex are permuted as a pair.
In particular \(\Theta|_{B_1}=\phi\).
From (8), \(h^{-m}(t_l+\Theta f)\) has finite support on \(B_2\).
The positive-prefix test proving (6) on a finite-index subgroup therefore gives
\[
                              t_l+\Theta f\in h^m A .                 \tag{8b}
\]

### Testing every lower stage

Fix \(0\le t<d\), take \(b=\zeta_1^q\in B_1\) for \(q>0\), and use \(s_n=x b^n z'\) for fixed \(x,z'\in B_1\).
By (8b) and commutation of \(\Theta\) with \(h\) we have, eventually for each such pair,
\[
        \big(h^t(a-1)h^{-m} f_l\big)(\phi(s_n))
                         =-(h^{t-d} f_0)(s_n).                       \tag{9}
\]
Indeed the projection onto \(\Lambda\) commutes with the left \(\Lambda\)-operators.
Multiplying (8b) on the left by \(h^{t-m}\) gives a finite remainder, and the sites on this sequence are distinct.

On the row \(i(l,t)\) of \(\sum_j F_j f_j\), (9) is multiplied by \(\lambda_l^t\) after removing the row representative.
It is nonzero eventually when \(x=e,\ z'=z\) with \(z\) chosen from the test for (6) in \(B_1\).
Thus the row must be in the target component, and for \(j=\sigma^{-1}i(l,t)\) we have
\[
                    c=w_j^{-1}w_{i(l,t)}g^{-1}\in\Gamma .
\]
Indeed the original site before right multiplication by \(g\) is \(w_j c s_n\), which must be in \(w_j\Gamma\) for a nonzero coefficient.
For \(v=\pi_\Lambda(c^{-1}V_{j,k})\), the equality on this row for all \(x,z'\) now reads
\[
              \big((v+\lambda_l^t h^t)h^{-d} f_0\big)(s_n)=0
                         \quad\text{eventually}.
\]
By (5) this forces
\[
                         v+\lambda_l^t h^t\in A h^d.                 \tag{10}
\]
For the size and divisibility comparison (7) take \(d\ge m/2\) and \(t=d-1\).

### Reading the integer factor from (10)

Discard stages above \(t\) in (10).
By [C2008 (3)](Yin_C_A2008_v1.md#restoring-the-input-at-an-interior-stage) and the bounded number of stages in [C2006 (7)](Yin_C_A2006_v1.md#the-finite-input-columns), the remaining part of \(v\) is
\[
       \sum_{p=0}^t v_p h^p,\qquad
       v_p=\frac{(C'_k)^p Z_p}{d_L Q^{p+1}},\quad Z_p\in\mathbb Z\Lambda,
       \qquad \|Z_p\|_{\ell^1}\le e^{O(P)} .
\]
Only boundedly many \(Z_p\) are nonzero and their supports have polynomial size.
Left translation and restriction to the one coset preserve these bounds since \(h\) is on the right.
Define \(T_0=0,\ T_{p+1}h=T_p+v_p\) for \(p<t\), possible over \(A\) by (10).
As in [C2008 (4)](Yin_C_A2008_v1.md#restoring-the-input-at-an-interior-stage), each \(T_p\) has polynomial support size by the nondecrease of support under right multiplication by \(h\).
A gap of \(C_1\log L\) zero contributions forces both end values of \(T\) to vanish, since a nonzero multiple of \(h^j\) has at least \(2^{j-1}\) sites.
There is consequently \(a_0\in[t-O(\log L),t]\) with \(T_{a_0}=0\).

Multiply \(T_t+v_t\) by \(d_L Q^{t+1}\) and denote the result by \(Z\).
Unwinding from \(a_0\) gives
\[
         Z h^{t-a_0}=\sum_{p=a_0}^t
                  Q^{t-p}(C'_k)^p Z_p h^{p-a_0}.
\]
The integral division in [C2006 (8)](Yin_C_A2006_v1.md#exact-division-in-the-free-group) implies \(Z\in(C'_k)^{a_0}\mathbb Z\Lambda\).
The bound on \(h^{-1}\), polynomial support and \(\log Q\asymp P\) give
\(\|Z\|_{\ell^1}\le |C'_k|^t e^{O(P\log L)}\).
Taking augmentation in \(T_t+v_t+\lambda_l^t\in A h\) gives
\[
                         \varepsilon Z=-d_L Q (C'_l)^t.
\]
This proves the upper logarithmic bound in (7) since \(t\asymp P\).

For the divisibility use the [parameters](Yin_C_A1108_v1.md#parameters-and-the-split-weights) and [diagonal](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) of C1108 in [C1222 (7)](Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost).
Writing \(s=\lfloor P^{1-\delta}\rfloor,\ N_0=2(42(s-1)+1)\), we have
\[
                |C'_k|=D_0\binom{N_0-1}{b_k},\quad 0\le b_k<s,
\]
and every \(b_k\) occurs \(D/s\) times.
For each prime \(p\), \(\nu_p(C'_k)=O(\log P)\) uniformly, since \(D_0\) is polynomial and in the factorial formula each power of \(p\) up to \(N_0\) contributes at most one to the binomial valuation by counting multiples.
Also \(\nu_p(d_L Q)=o(P)\) since \(Q\) is squarefree and \(\log d_L=o(P)\).
If \(\nu_p(C'_k)>\nu_p(C'_l)\), divisibility of \(\varepsilon Z\) by \((C'_k)^{a_0}\) forces
\[
                   t\le(t-a_0)\nu_p(C'_k)+\nu_p(d_L Q)=o(P),
\]
a contradiction.
This proves (7).
Successive absolute binomial entries in the indicated range grow by a factor at least two for large \(P\).
For fixed \(k\), at most \(O((D/s)\log L)\) distinguished targets can therefore have the overlap tested in (7).

In fact one can take \(|C'_k|=|C'_l|\) in (7) for **all** such targets of all but \(o(D)\) source columns.
Indeed \(0\le b_l-b_k\le C\log L\) by this growth.
For \(j=b_l-b_k>0\), divisibility of the binomials means that
\[
             \frac{\prod_{i=1}^{j}(N_0-b_k-i)}
                  {\prod_{i=1}^{j}(b_k+i)}
\]
is an integer.
Reducing the numerator modulo \(b_k+1\) shows that \(b_k+1\) divides \(\prod_{i=1}^{J}(N_0+1-i)\) for \(J=\lceil C\log L\rceil\).
This integer has \(O((\log P)^2)\) distinct prime factors by taking logarithms.
The number of integers through \(s\) with only these prime factors is at most
\[
         s^{2/3}\prod_p (1-p^{-2/3})^{-1}\le P^{2/3+o(1)},
\]
where the product uses just these primes.
Indeed sum the inverse two-thirds powers and multiply by \(s^{2/3}\).
The logarithm of the product is \(O((\log P)^{2/3})\) because the \(i\)-th prime in the list is at least \(i+1\).
As \(s=\lfloor P^{1-\delta}\rfloor\) and each index has the same multiplicity, the exception count is \(o(D)\).

### Counting targets for the actual circuits

The distinction between two exponents in [C1108](Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences) matters here.
We use the gates of the displayed construction.
Its bound \(O(nP^{1-\delta})\) in the statement alone would be insufficient.
The [outer and middle estimates (15)–(17)](Yin_C_A1108_v1.md#circuit-conventions-and-the-scalar-middle-matrix), the [diagonal calculation](Yin_C_A1108_v1.md#computing-the-diagonal-lines) and the [off-diagonal estimate (22)](Yin_C_A1108_v1.md#organizing-all-off-diagonal-terms) together give \(O(nP^{1-10\delta})\) gates.
Indeed (16) saves \(10^{-5}-10^{-6}-21\delta\) in the exponent before polylogarithmic factors, and even the extra factor \(O(P^{10^{-6}})\) in the diagonal use of (15) leaves more than \(10\delta\).
The other terms of (17), the diagonal digit products and (22) already have the saving \(10^{-8}=10\delta\).
The repeated copies give \(n=JT n_0\) in C1108, and scaling the final sums costs \(O(\log P)\) per output at width \(O(nP^{0.1})\).
The diagonal integers of up to \(O(P^{1-\delta})\) bits enter the Schur complement through the congruences, without a multiplication gate for their full binary expansion.

Let \(I\) be the kept inputs with any contribution at a stage below \(u\).
Using the counting in [C2023 (2)](Yin_C_A2023_v1.md#concentration-at-the-first-stages) with this gate bound gives
\[
        |I|\le C u D P^{1-10\delta}\log P\,(1+l_g)
                       \le C D P^{1-4\delta}.                       \tag{11}
\]
Specifically each of the \(u\) stages on the \(j\) long blocks contributes the gates and incident wires of the two copies and a linear number of connecting variables.
The copy trees cost at most the number of uses times a constant.
Only adjacent connecting rows also use a stage.
Passing to the Gram matrix and the triangle block combines boundedly many rows with bounded fan-out.
The balanced words add a factor \(O(\log P)\), the bounded degree operations a fixed factor and the last edge replacements \(O(1+l_g)\), with \(l_g\le L^{10^{-10}/4}\) by [C1484](Yin_C_A1484_v1.md#effect-on-the-whole-list).
This argument concerns the specified gates, with no arbitrary padding by other circuits.

By [C2518 (2)](Yin_C_A2518_v1.md#consequences-for-one-set-of-translations) only \(O(D/u)\) distinguished inputs have orbit size at most \(\lfloor D/u\rfloor\).
In a larger orbit with at least half the targets outside \(I\), those targets give (3) by (6) and the degree calculation.
There are at most \(2u|I|/D=O(P^{1-3\delta})\) other large orbits.
Their total size is at most \(2|I|\), so discarding those with distinguished fraction below \(P^{-1+3\delta}\) loses at most \(O(DP^{-\delta})\) distinguished inputs.
In each remaining orbit the compatible targets for a given \(k\) in (7) number at most \(O(D P^{-1+\delta}\log L)\), a fraction \(O(P^{-1+2\delta}\log L)=o(P^{-1+3\delta})\) of that orbit.
At all other distinguished targets membership requires \(d<m/2\), hence \(r>m/2\ge u\).
This proves (3) with the stated fraction and count.
The simultaneous assertion follows by taking a uniform automorphism, since the image of each input is uniform on its orbit.

### A separate restriction on literal right multiplication

Even without \(Gr(3)\) the set \(J=\{g\in G:M g\subseteq M\}\) is a group with
\[
                               [J:\Gamma]\le 2.                     \tag{12}
\]
In fact it is a monoid containing \(\Gamma\).
For any \(g\in J\), use (1) with \(U=F_k g\) at one fixed distinguished input.
All sites \(w_{i_k}\zeta_1^n g\) have a nonzero coefficient there by (4).
Thus for all large \(n\) the coset \(w_{i_k}\zeta_1^n g\Gamma\) is among the original finitely many input cosets.
Repetition and invertibility of the coset permutation imply that \(w_{i_k}g\Gamma\) is among them as well.
Consequently \(J\) occupies finitely many left cosets of \(\Gamma\), so some positive power of each member lies in \(\Gamma\), giving its inverse in \(J\).
For the index use [the index argument in C1621](Yin_C_A1621_v1.md#the-index-bound), with its [Stallings and Grushko inputs](../audits/literature/Sta71/Yin_U001.md#ends).
Here \(J\) is finitely generated since it contains the finitely generated \(\Gamma\) with finite index.
It is torsion-free and \(\Gamma=V_*\ast F(u,v)\) has infinitely many ends by its free product decomposition and at most four generators by [C561](Yin_C_A0561_v1.md#the-two-universal-groups).
It is not free since it contains the nontrivial group \(V_*\) with no finite quotients, whereas every nonidentity element of a free group can be detected by a homomorphism to a finite group.
For the latter fact take a path with distinct vertices spelling the reduced word, and complete the resulting partial permutations of its vertices for each generator.
Nonbacktracking ensures consistency and the word takes the starting vertex to the different final vertex.
The index is at most the minimum generator count of \(\Gamma\) minus two.
Thus invariance of the entire prescribed image under right multiplications cannot supply a large orbit.
An automorphism of the equations only gives the projected operation (2).

### When the new columns contribute to the regular trace

Assume \(Gr(3)\) in this section.
Here is a quantitative test for actual independent columns inside one target component \(C\).
Let \(d_C\) be the number of vertices of any one input orbit in \(C\), equal for the different orbits meeting \(C\) by following paths as in [C2518](Yin_C_A2518_v1.md#the-cost-of-passing-to-essential-pieces).
For an input orbit \(O\) meeting \(C\), let \(a_O\) count its distinguished inputs and \(b_O=|I\cap O|\) in the full graph.
Let \(A_C\) be the split matrix over \(\Gamma\).
For any polynomially bounded positive integer \(v\) one has
\[
 \begin{split}
   v d_C\sum_{O\ {\rm meeting}\ C}
      \frac{a_O}{|O|}\left(1-\frac{b_O}{|O|}\right)^{v-1}-o(1)
   &\ \le\ \mathrm t_\Gamma\mathbf1_{[0,e^{-\theta L/4}]}(|A_C|)
       \ \le\ C_K d_C .                                             \tag{13}
 \end{split}
\]
For \(v=1\) take the power to be one.
For the upper bound apply [C2518 (1)](Yin_C_A2518_v1.md#an-estimate-for-a-finite-set-of-inputs) on \(C\) with \(h=d_C,\ R=N\) in that estimate if \(C\) has more than \(d_C\) inputs.
Every nonempty word with more than \(d_C\) readings in \(C\) is essential in the original graph, so the multiplicity there is one by \(Gr(3)\).
Use the argument in C2518 excluding a closed walk made of at most two such pieces, including when one of the paths is empty.
The term for the spectral threshold in that estimate tends to zero since \(N\) grows polynomially in \(L\).
With only \(d_C\) inputs the upper bound is automatic.

For the lower bound choose \(v\) independent uniform automorphisms of the full graph.
Each produces one set of columns coming to \(C\) from all distinguished inputs of its inverse image component.
For each such column use the projection in (2) with \(V_{j,k}\) in place of \(V_{j,k}h^{-m} f\).
This time the split output is small by C2006 before (15), and the column is a finite rational vector over \(\Gamma\) in the representatives of \(C\).
At the target of its distinguished input the entry is \(-1\) or \(g^{-1}a g-1\), according as \(g^{-1}a g\) lies outside or inside \(\Gamma\).
All other columns from the same automorphism vanish on that row.
Keep this column only when its target is absent from the images of \(I\) under every other sampled automorphism.
The expected number kept is the expression on the left of (13) before the error, by uniformity on each orbit and independence.

For any outcome the kept rows are distinct.
The matrix on them is diagonal as described up to operator norm \(O(N e^{-P})\), since every entry across different samples is bounded by the coefficient tail in [C2023](Yin_C_A2023_v1.md#concentration-at-the-first-stages) and \(u\) exceeds the fixed cutoff there.
Every conjugate of \(a\) retained in \(\Gamma\) has infinite order.
The diagonal restriction through absolute values at least \(e^{-P/2}\) loses \(O(N e^{-P/2})\) in trace by the circle law.
On the remaining subspace the full input is bounded below by \(e^{-P/2}/2\) for large \(L\).
Its split output has trace Hilbert norm at most \(\exp(-\theta L/2+o(L))\) by summing the column bounds.
Removing the spectral space of that output above \(e^{-\theta L/3}\) costs \(o(1)\) more in trace by the squared norm estimate.
The input image of the resulting space thus has the same dimension and \(A_C\) has norm at most \(e^{-\theta L/4}\) on it.
Projection onto the indicated low space is injective there, giving the lower bound after taking the expectation.

For example, if in one component the number of distinguished inputs is at least \(cD\) and its internal orbit size \(d_C\) satisfies \(d_C/|I|\rightarrow\infty\), one can take \(v=\lfloor d_C/|I|\rfloor\) and sample only automorphisms of that component.
The same calculation uses the counts inside \(C\) and gives at least a constant times \(v D\) in trace there.
This can exceed \(D\) by a growing factor and still fit the upper bound in (13).

### Remaining obstruction

Equation (3) excludes keeping all these new images inside the right module supplied by C2006, even allowing arbitrary right coefficients in (1).
The scalar cokernel may contain further images.
No upper bound on their multiplicity follows here from its single generator over \(R\).
In fact every induced domain above becomes zero after tensoring on the right over \(R_0\) with \(\mathcal N(\Gamma)\).
To see this first tensor \(A/h^m A\) over \(\mathbb QB\) with \(\mathcal N(B)\).
Since \([\Lambda:B]\) is finite, \(A\otimes_{\mathbb QB}\mathcal N(B)\) identifies with \(\mathcal N(\Lambda)\) by multiplication.
Indeed the finitely many left coset coefficients of a bounded operator \(T\) are the compressions to \(\ell^2(B)\) of \(x^{-1}T\) for the respective representatives \(x\), and the disjoint Fourier supports give uniqueness.
The quotient disappears by right exactness because left multiplication by \(h^m\) is invertible there.
The subgroup embedding \(\phi\) extends to the group von Neumann algebras by right coset decomposition, so tensor associativity gives the assertion.
Consequently even the actual algebraic direct sum does not by itself furnish extra trace dimension.
For (13) the available count depends on the fractions \(b_O/|O|\).
If a distinguished orbit is filled with early inputs, increasing \(v\) gives no additional columns from it by this test, even when (7) obstructs almost every transfer between its distinguished inputs.
I have no proof of disjointness across automorphisms or a quantitative lower singular bound on the joint array in that case.
Thus the calculation has not forced a contradiction to divisibility or constructed a solution.
Both torsion-free questions of A0006 remain open.

The local inputs above suffice for these calculations.
A search on deck transformations, coset matrices, graphical small cancellation and free subgroup torsion modules gave results on lifting graph automorphisms and on subgroup intersections at search-result level, with no input on this particular coefficient comparison.

## Current assessment

[Selected decision](#decision-reviewed-projected-rows)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T11:28 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Projected and induced injections, both overlap obstructions and counts, the literal index bound (12) and the two-sided spectral estimate (13). |
| argument | [Argument](#argument) | The finite sums, positive-word tests, coset graph isomorphism, stage coefficients, gate costs, sampling and tensor calculation. |
| dependency | [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | The precise transfer setup, stage decomposition, injection (3), splitting (14), small norm, finite indices and integer division (8). |
| dependency | [C2008](Yin_C_A2008_v1.md#decision-reviewed-short-intervals) | The single-stage form (3) and the short division argument for (4). |
| dependency | [C2023](Yin_C_A2023_v1.md#decision-reviewed-synchronized-cosets) | First-stage count and exponential tail in the proof of (1)–(2). |
| dependency | [C2518](Yin_C_A2518_v1.md#decision-reviewed-common-transport) | Path bound (1), the graphical convention and orbit estimate (2). |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | The diagonal (7), retained variables and normalization of the circuit. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Parameters (2), binomial diagonal and actual gate estimates (15)–(17), diagonal lines and (22). |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | The side size of the final links in the proof of (1). |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | The two-generator universal group without nontrivial finite quotients. |
| dependency | [C1621](Yin_C_A1621_v1.md#decision-reviewed-full-restrictions) | The finite-index argument using a tree and generator ranks. |
| dependency | [Sta71 U001](../audits/literature/Sta71/Yin_U001.md#sta71-u001) | The theorems on ends, torsion-free splitting and Grushko used in C1621. |

### Decision reviewed-projected-rows

| Field | Value |
| --- | --- |
| date | 2026-12-30T11:34 |
| status | proved |
| reason | I accept the projected and induced maps and the two overlap tests. The counting conclusion is uniform over the indicated automorphisms, with no assertion of independence modulo the original image or between different automorphisms. The trace bound still depends on the distribution of early rows. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Projected and induced injections, both overlap obstructions and counts, the literal index bound (12) and the two-sided spectral estimate (13). |
| argument | [Argument](#argument) | The finite sums, positive-word tests, coset graph isomorphism, stage coefficients, gate costs, sampling and tensor calculation. |
| dependency | [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | The precise transfer setup, stage decomposition, injection (3), splitting (14), small norm, finite indices and integer division (8). |
| dependency | [C2008](Yin_C_A2008_v1.md#decision-reviewed-short-intervals) | The single-stage form (3) and the short division argument for (4). |
| dependency | [C2023](Yin_C_A2023_v1.md#decision-reviewed-synchronized-cosets) | First-stage count and exponential tail in the proof of (1)–(2). |
| dependency | [C2518](Yin_C_A2518_v1.md#decision-reviewed-common-transport) | Path bound (1), the graphical convention and orbit estimate (2). |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | The diagonal (7), retained variables and normalization of the circuit. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Parameters (2), binomial diagonal and actual gate estimates (15)–(17), diagonal lines and (22). |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | The side size of the final links in the proof of (1). |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | The two-generator universal group without nontrivial finite quotients. |
| dependency | [C1621](Yin_C_A1621_v1.md#decision-reviewed-full-restrictions) | The finite-index argument using a tree and generator ranks. |
| dependency | [Sta71 U001](../audits/literature/Sta71/Yin_U001.md#sta71-u001) | The theorems on ends, torsion-free splitting and Grushko used in C1621. |
| review | [R2516](../audits/reviews/Yin_R_A2516_v1.md#finding) | Independent check of all the assertions, including the two coset graphs, integer division, gate estimates, counts and spectral restrictions. |

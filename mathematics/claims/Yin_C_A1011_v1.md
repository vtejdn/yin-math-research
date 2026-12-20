---
author: Yin
---

# Alternating words for a diffuse abelian algebra and its full commutant

For an abelian subalgebra, any unitary in it is fixed by expectation onto its relative commutant.
To make an alternating word small in that expectation there must be at least one centered coefficient.
Under this restriction a test with just one occurrence of the unitary suffices for arbitrary words with all nonzero powers.
The commutant may be nonabelian.

## Statement

### Disjoint corners

Let \(M\) have a faithful normal tracial state, \(A\subseteq M\) a unital diffuse abelian von Neumann algebra, and
\[
                        D=A'\cap M,\qquad A\subseteq Z(D).
\]
Use the trace-preserving expectation \(E_D\).
For subalgebras with possibly different units \(e,f\), the notation \(V\prec_M W\) means a corner embedding as in [Pop14, §1.5](../audits/literature/Pop14/Yin_U001.md#local-inputs-for-relative-independence) with the intertwiner in \(eMf\).
If either unit is zero the embedding is impossible.

The following are equivalent.

1. For every projection \(e\in A\),
   \[
                         eA\nprec_M (I-e)D.                         \tag{1}
   \]
2. For every finite \(F\subseteq M\ominus D=\ker E_D\) and \(\varepsilon>0\), some \(u\in\mathcal U(A)\) satisfies
   \[
                   \|E_D(x u y)\|_1<\varepsilon\qquad(x,y\in F).
   \]
3. For each such \(F,\varepsilon\), each finite \(Y\subset M\), nonzero projection \(f\in A\) and integer \(n\ge1\), there is a unitary \(u\) of \(Af\) such that
   \[
      \begin{split}
         |\tau(y u^k)|&<\varepsilon
                    &&(y\in Y,\ 1\le |k|\le n),\\
         \|E_D(x_0 u^{k_1} x_1\cdots u^{k_l}x_l)\|_1&<\varepsilon
                    &&(1\le l\le n,\ 1\le |k_j|\le n).
      \end{split}                                                     \tag{2}
   \]
   The interior coefficients are in \(F\) and the endpoints are in \(F\cup\{I\}\).
   For \(l=1\) exclude the case \(x_0=x_1=I\) from the second line.
   Negative powers are powers of the adjoint, and norms and traces use the original state.

When \(A\) is maximal abelian, (1) is equivalent to singularity, meaning \(\mathcal N_M(A)=\mathcal U(A)\) for the unitary normalizer.
For a tracial ultraproduct over a free ultrafilter on the positive integers of diffuse singular maximal abelian inclusions, (2) holds there with both tested quantities equal to **zero** simultaneously for countable \(F,Y\) and all the indicated words and powers on each prescribed nonzero \(f\) in the product abelian algebra.
Thus the alternating tests of [Pop14b, Theorem 4.1(a)](../audits/literature/Pop14b/Yin_U001.md#pop14b-u001) hold for this class, including scalar independence of the prescribed countable set for \(f=I\).
The excluded word in (2) has expectation of trace norm exactly \(\tau(f)\).

## Argument

### Passing to subalgebras with different units

We first detail the use of [Pop14, Theorem 1.5](../audits/literature/Pop14/Yin_U001.md#local-inputs-for-relative-independence).
Let \(V\subseteq eMe,\ W\subseteq fMf\) have units \(e,f\), where \(V\) has no nonzero minimal projection.
If \(V\nprec_M W\), then for every nonzero projection \(q\in V\) we can make
\[
                  \|E_W(f x u y f)\|_2                             \tag{3}
\]
arbitrarily small on any finite set of pairs \(x,y\in M\) by one \(u\in\mathcal U(qVq)\).
Here \(E_W\) acts inside \(fMf\).
Only the case \(f\ne0\) needs proof.

In \(M\ \bar\otimes\ L^\infty[0,1]\) with Lebesgue measure use the unital algebras
\[
        (V\otimes I)\oplus((I-e)\otimes L^\infty[0,1]),
                \qquad (W\oplus\mathbb C(I-f))\otimes I ,
\]
omitting zero summands.
There is no corner embedding from the first to the second.
Indeed in a proposed embedding first restrict to a nonzero source summand of the corner and use the image of its unit on the target side.
The partial isometry is cut on the left by this source projection, preserving faithfulness on the range.
A corner of the second source summand has unitaries \(h_m\) converging weakly to zero there, given by restricting the exponentials \(\exp(2\pi\mathrm i m t)\) to its supporting set.
For its proposed intertwiner \(w\), the expectation of \(w^*h_m w\) onto \(M\otimes I\) tends to zero in \(L^2\).
Indeed approximate one factor \(w\) by a finite tensor sum in \(L^2\), keeping the other fixed, then approximate the other with the first approximation fixed.
The errors are uniform in \(m\) by the norm bound on \(h_m\), and the integrals of the resulting scalar products tend to zero by step function approximation.
But \(w^*h_m w=w^*w\psi(h_m)\) with \(\psi(h_m)\) unitary in the fixed target corner.
The expected product has \(L^2\) norm equal to that of the expectation of \(w^*w\), which is positive.

For the first source summand take a nonzero bounded slice of its intertwiner in the second tensor coordinate.
Such a slice exists by pairing against simple tensors in the trace Hilbert space.
The slice intertwines the same source with the same homomorphism in \(M\).
Take a nonzero target component, then the polar part and the faithful central cut as in [C1004](Yin_C_A1004_v1.md#corners-and-the-simultaneous-single-occurrence).
An embedding into the scalar component would give a minimal projection in \(V\).
The other component contradicts \(V\nprec_M W\).
This proves nonembedding in the unital enlargement.
Apply the indicated theorem at \(q\otimes I\), using \(fx,yf\) with constant tensor coordinate.
The \(W\) component of the expectation is precisely that in (3).
This proves (3) for arbitrary units, including nonorthogonal ones.

### Removing the diagonal

For a finite partition \(\mathcal P\) by projections of \(A\) put \(T_{\mathcal P}(x)=\sum_{p\in\mathcal P}p x p\).
Under refinement these operators converge on each \(x\in M\) to \(E_D(x)\) in \(L^2\).
In fact on the trace Hilbert space they are decreasing orthogonal projections.
For nested projections the squared distance between their two values on \(x\) is the decrease in squared norm, giving convergence of this net.
The limit is bounded by \(\|x\|\) using a weak-star cluster point and the trace pairing.
It commutes with every projection of \(A\), and its pairing with every \(d\in D\) equals that of \(x\).
These facts identify the limit.

Assume (1) and fix a nonzero projection \(q\in A\).
For any finite set of centered \(X\in M\ominus D\), some unitary \(w\) of \(qA\) makes **all**
\[
                         \|E_D(X w X^*)\|_2                         \tag{4}
\]
arbitrarily small.
First replace \(X\) by \(X'=X-T_{\mathcal P}(X)\) using a common partition refining \(\{q,I-q\}\).
The errors in (4) are arbitrarily small uniformly in \(w\), by the preceding limit and \(\|X'\|\le2\|X\|\).
For each \(p\in\mathcal P\) under \(q\) we have \(X'p=(I-p)X'p\).
Apply (3) with \(V=pA,\ W=(I-p)D\), choosing \(w_p\in\mathcal U(pA)\) to make all expectations of \(X'w_p(X')^*\) small.
The expectation in this corner agrees with \(E_D\) on that input by bimodularity.
If \(I-p=0\) the input vanishes.
The sum \(w=\sum_{p\le q}w_p\) works by finiteness.

Conversely, if (1) fails, write \(w\) for the nonzero intertwiner, \(h\le e\) for its source unit and \(d\le I-e\) for its target unit.
Then \(E_D(w)=0\) by the disjoint central cuts in \(D\).
For any \(u\in\mathcal U(A)\),
\[
             E_D(w^* u w)= E_D(w^*w)\psi(hu),
                      \qquad \|E_D(w^* u w)\|_1=\tau(w^*w)>0,
\]
because \(\psi(hu)\) is a unitary of \(dDd\).
Thus 2 implies 1 by using \(w,w^*\).

### One occurrence with several powers

We strengthen (4) simultaneously to all powers \(1\le |k|\le n\), including the scalar tests of (2) with arbitrarily small errors.
For one centered \(X\) put \(T(b)=E_D(X b X^*)\) on \(qA\).
For a partition \(\mathcal P\) of \(q\) in \(A\), let
\[
                       F_X(\mathcal P)=\sum_{p\in\mathcal P}
                                                    \|T(p)\|_2^2 .
\]
This decreases under refinement since \(T\) is positive and the trace pairing of positives is nonnegative.
Write \(m\) for its infimum.
For any unitary \(w\) of \(qA\),
\[
             \sum_{p\in\mathcal P}\|T(pw)\|_2^2\ge 2m-F_X(\mathcal P).
                                                                    \tag{5}
\]
Indeed first take \(w\) constant on the pieces of a refinement \(\mathcal R\).
The diagonal contributions on expanding are \(F_X(\mathcal R)\).
The off-diagonal terms are bounded in absolute sum by \(F_X(\mathcal P)-F_X(\mathcal R)\).
Approximation by finite spectral sums proves (5).
For a fixed \(\mathcal P\) apply (4) to the centered list \(X p\) to make the left side arbitrarily small.
Letting \(F_X(\mathcal P)\) decrease to \(m\) gives \(m=0\).

For centered \(X,Z\), polarization and common refinement now give arbitrarily small
\[
                  \sum_{p\in\mathcal P}\|E_D(X p Z^*)\|_2^2
\]
simultaneously for finitely many pairs.
Indeed express each cross term by the four diagonal terms for \(X+\mathrm i^j Z\).
The same small bounds up to that fixed polarization factor hold on further refinements.
By diffuseness the maximum trace of a piece can also be taken arbitrarily small.
For example choose a maximal disjoint family of subprojections below the given size inside each piece.
A nonzero remainder admits arbitrarily small nonzero subprojections by successive splitting.
Group the countably many pieces into finitely many sets of total trace at most twice the given size, using a single final group for a sufficiently small tail.
It follows that \(\sum_p|\tau(yp)|^2\le\|y\|^2\tau(q)\max_p\tau(p)\) can be made small as well.

Take independent uniform circle variables \(\zeta_p\) and put \(w=\sum_p\zeta_p p\).
For every nonzero integer \(k\), the mean square of \(\|E_D(X w^k Z^*)\|_2\) is the displayed sum, by orthogonality of the powers at distinct indices.
The analogous assertion holds for \(|\tau(y w^k)|\).
Summing the mean squares for a finite list gives one choice making every term small, also in trace norm.
If just one of the two outside factors is centered, subtract the mean of the other over \(D\).
The removed term has zero expectation since \(w^k\in D\).
Thus the single occurrence assertion holds whenever at least one of the factors is centered.

### Extending a partial isometry

We adapt the extension method in [Pop14b, §4](../audits/literature/Pop14b/Yin_U001.md#pop14b-u001).
We need only estimates on words whose **two** endpoints are in \(F\) and on scalar powers against \(Y\).
For \(l\ge2\) the endpoints equal to the identity can be stripped from the conditional estimate since each \(u^{k_j}\in D\) is a contraction.
After stripping, a word with no powers left has a single centered coefficient, with zero expectation.
For \(l=1\) the same reasoning works if at least one coefficient is present.

Scale to contractions, decreasing the tolerance if necessary.
Fix \(0<\delta<\tau(f)\) with \(n\delta<\varepsilon/2\).
Use the finite collection of all the two-ended words up to length \(n\) and all their permitted powers.
Let \(N\ge1\) bound the total number of nonempty subsets of positions summed over this entire list.
Choose
\[
         K> 2^n(2N/\delta+1),\qquad \eta_l=K^l\eta_0
                          \quad(0\le l\le n),\qquad 0<\eta_n<\varepsilon/2.
\]
Use partial isometries \(v\in fA\) with support \(e\), imposing the bounds \(\eta_l\tau(e)\) on the trace norms for length \(l\) and \(\eta_0\tau(e)\) on the scalar tests.
Order by extension on the support.
Zero qualifies and the chain limit argument of [C1004](Yin_C_A1004_v1.md#gaining-a-fixed-fraction) applies since all powers here are finite products of contractions.
Take a maximal \(v\).

If \(p=f-e\) has trace at least \(\delta\), we will add a partial isometry \(w\) unitary on a nonzero \(q\le p\) in \(A\).
Every power of \(v+w\) under consideration splits as the corresponding power of \(v\) plus that of \(w\).
For each word of length \(l\), fix a nonempty set of positions to be filled by the new powers.
We select \(q\) before choosing \(w\).

- If there are two or more new positions, denote the product between the first two by \(Z\).
  It has two endpoints in \(F\) and at most \(l-2\) old powers, or is one centered coefficient.
  The cost in trace norm of this term after expectation is at most \(\|qZq\|_1\).
  For a sufficiently fine common partition \(\mathcal P\) of \(p\) by projections of \(A\),
  \[
                 \sum_{q\in\mathcal P}\|qZq\|_1
                 \le \|pE_D(Z)\|_1+\eta_0\le2\eta_{l-1}.            \tag{6}
  \]
  Indeed the sum is the trace norm of its block diagonal compression.
  Apply the diagonal convergence above to \(pZp\), and use the old bound.
- If there is one new position the term is \(L w^k R\), with \(L\) the left product and \(R\) the right one.
  Each is a shorter two-ended word or a centered coefficient.
  The part with \(L\) replaced by \(E_D(L)\) costs at most \(\|E_D(L)q\|_1\).
  These costs sum to at most \(\eta_{l-1}\), since \(A\subseteq Z(D)\).
  The remaining term has centered left factor \(L-E_D(L)\) and will be estimated by the single occurrence assertion.

Divide these costs for each word and subset by its own \(\eta_{l-1}\), using the stated bounds for each \(q\) before summing in (6).
Their total over the partition and all choices is at most \(2N\).
As \(\tau(p)\ge\delta\), there is a nonzero \(q\) at which their sum is at most \((2N/\delta)\tau(q)\).
For this \(q\) choose \(w\in\mathcal U(qA)\) making all the remaining single occurrence terms smaller than \(\eta_0\tau(q)\) and satisfying the scalar tests with that same tolerance.
Consequently the increase on each word is at most
\[
               2^n(2N/\delta+1)\eta_{l-1}\tau(q)<\eta_l\tau(q).
\]
The scalar tests are additive before taking absolute values.
This contradicts maximality.
Thus \(\tau(f-e)<\delta\), and adding \(f-e\) to \(v\) changes the trace norms by at most \(n\delta\) by telescoping in the powers.
The scalar change is at most \(\delta\).
This gives (2) and proves \(1\Rightarrow3\).
Taking \(f=I\) and using the first power gives \(3\Rightarrow2\).

### Maximal abelian inclusions

Assume now \(D=A\).
If a normalizing unitary is outside \(A\), it moves some projection \(e\in A\).
With \(v\) that unitary, \(q=e(I-v^*e v)\) is a nonzero projection since \(e,v^*ev\) have the same trace and are distinct.
Conjugation sends \(qA\) to \(v q v^* A\) under \(I-e\), giving the forbidden embedding via \(q v^*\).

For the converse let \(w,h,d,\psi\) be as after (4).
We will cut to an actual partial normalizer between disjoint projections of \(A\).
Since \(w w^*\) commutes with \(h A\) and lies under \(h\), it lies in \(A\).
Faithfulness on the range even gives \(w w^*=h\).
Put
\[
           B=\psi(hA)'\cap dMd,\qquad r=w^*w\in B,\qquad dA\subseteq B .
\]
Then \(rBr\) is abelian, since \(w(rBr)w^*\subseteq(h A)'\cap hMh=hA\).

We claim that \(dA\) contains a nonzero projection \(b\) under the central support of \(r\) in \(B\) such that \(b B b\) is abelian.
Here are details since \(r\) need not itself be in \(A\).
The center of \(B\) lies in \(d A\) by maximal abelianness.
On a nonzero central projection \(z\) in \(B\) we have \(E_{Z(B)}(r)z\ge\alpha z\) for some \(\alpha>0\).
For a projection in \(d A\) with central support \(z'\le z\), [AP18, Proposition 5.5.2](../audits/literature/AP18/readme.md#corners-and-projections-in-finite-algebras) gives that \(rz'\) is subequivalent to that projection in \(B\).
Its trace is thus at least \(\alpha\tau(z')\), where the lower bound applies to \(rz'\) and to the containing copy.

Start with \(z\) and seek orthogonal projections of \(dA\) with one common nonzero central support under \(z\).
There are at most \(1/\alpha\) of them by the trace estimate.
Take a family of largest possible size with common support \(z'\).
If some member \(b\) can be split inside \(dA\) into two projections with overlapping central supports in \(B\), cut the entire family to their nonzero central overlap and retain both pieces.
This contradicts maximal size.
Therefore every subprojection of \(b\) in \(A\) is a central cut of \(b\) in \(B\).
By spectral approximation \(bA=Z(B)b\).
Since \(bA\) is maximal abelian in \(bBb\), we have \(bBb=bA\), as claimed.

The abelian projections \(rz'\) and \(b\) are equivalent in \(B\) by the same comparison in both directions and equality of traces.
Choose \(t\in B\) with \(t^*t=b,\ tt^*=rz'\).
Then \(v=w t\) has initial projection \(b\) and final projection \(h'\le h\) in \(A\), since \(w(rBr)w^*\subseteq h A\).
For \(x\in hA\), \(v^* x v=\psi(x)b\) belongs to \(b A\).
The image of \(h'A\) is maximal abelian in \(b M b\), so this is equality of the two corner algebras.
As \(h'b=0\), the unitary \(v+v^*+I-h'-b\) normalizes \(A\) and moves \(b\).
This disproves singularity and proves the converse.

### Countably many tests in an ultraproduct

More generally take any sequence of the diffuse abelian inclusions satisfying (1).
The commutant of the product abelian algebra in the tracial ultraproduct is the product of the relative commutants, and the expectation acts coordinatewise by the [averaging and quotient argument of C1006](Yin_C_A1006_v1.md#diagonal-selection-and-the-two-classes).
That argument for a product algebra uses only the finite traces, as in [AP18](../audits/literature/AP18/readme.md#tracial-ultraproducts).
Represent \(f\) by projections of the abelian algebras, by taking a positive contraction representative and the cut at \(1/2\).
Indeed the scalar distance to the closer endpoint on \([0,1]\) is at most \(2t(1-t)\), and the projection equation holds in the quotient.
Represent the countably many centered elements by bounded lists, subtracting their coordinate expectations.
Use (2) for the first \(m\) elements of each list with \(n=m\) and tolerance \(1/m\) in coordinate \(m\), taking zero if its support is zero.
The resulting class is unitary on \(f\) and satisfies each test exactly.
The expectation errors also converge in trace Hilbert norm along the ultrafilter for each fixed word by boundedness.

For diffuse singular maximal abelian inclusions the preceding equivalence applies.
With \(f=I\) include the identity among the scalar tests.
Then \(u\) is Haar and \(W^*(u)\) is diffuse.
The span of the nonzero powers is dense in its centered trace Hilbert space, by the circle Fourier basis.
For each fixed word one can pass from these powers to arbitrary centered bounded elements of \(W^*(u)\) successively in the separate entries, since multiplication by the remaining fixed bounded factors and expectation are continuous in that Hilbert norm.
The same argument on a scalar test gives \(\tau(y b)=\tau(y)\tau(b)\) for \(b\in W^*(u)\).
The displayed tests of Theorem 4.1(a) have a centered coefficient at the end and are all included.
A power alone always has expectation equal to itself, proving the claimed exception.

## Current assessment

[Selected decision](#decision-reviewed-abelian-words)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T19:10 |
| status | open |
| reason | The one-letter condition, arbitrary powers and the extension to full support with a nonabelian commutant require review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of the disjoint corner condition, one occurrence and all alternating tests. Singularity for maximal abelian inclusions and exact tests in the indicated products. |
| argument | [Argument](#argument) | Rectangular use of the nonembedding theorem, diagonal approximation, independent phases, summing over a partition, conversion to a normalizer and passage to the quotient. |
| dependency | [Pop14](../audits/literature/Pop14/Yin_U001.md#local-inputs-for-relative-independence) | Unital Theorem 1.5 and corner intertwiner convention. |
| dependency | [C1004](Yin_C_A1004_v1.md#corners-and-the-simultaneous-single-occurrence) | Faithful cut of an intertwiner, and later the partial isometry chain argument. |
| dependency | [AP18](../audits/literature/AP18/readme.md#corners-and-projections-in-finite-algebras) | Abelian projections and central supports. |
| dependency | [C1006](Yin_C_A1006_v1.md#diagonal-selection-and-the-two-classes) | Relative commutants and expectations of product inclusions. |
| dependency | [Pop14b](../audits/literature/Pop14b/Yin_U001.md#pop14b-u001) | Comparison with the stated alternating tests in arXiv v3 and the single power exception. No invocation of its Lemmas 4.5 or 4.7. |

### Decision reviewed-abelian-words

| Field | Value |
| --- | --- |
| date | 2026-12-20T19:17 |
| status | proved |
| reason | Independent phases give all the single powers, and summing over a partition controls the common cost of extending to a unitary. Disjoint corner embeddings give precisely the obstruction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of the disjoint corner condition, one occurrence and all alternating tests. Singularity for maximal abelian inclusions and exact tests in the indicated products. |
| argument | [Argument](#argument) | Rectangular use of the nonembedding theorem, diagonal approximation, independent phases, summing over a partition, conversion to a normalizer and passage to the quotient. |
| dependency | [Pop14](../audits/literature/Pop14/Yin_U001.md#local-inputs-for-relative-independence) | Unital Theorem 1.5 and corner intertwiner convention. |
| dependency | [C1004](Yin_C_A1004_v1.md#corners-and-the-simultaneous-single-occurrence) | Faithful cut of an intertwiner, and later the partial isometry chain argument. |
| dependency | [AP18](../audits/literature/AP18/readme.md#corners-and-projections-in-finite-algebras) | Abelian projections and central supports. |
| dependency | [C1006](Yin_C_A1006_v1.md#diagonal-selection-and-the-two-classes) | Relative commutants and expectations of product inclusions. |
| dependency | [Pop14b](../audits/literature/Pop14b/Yin_U001.md#pop14b-u001) | Comparison with the stated alternating tests in arXiv v3 and the single power exception. No invocation of its Lemmas 4.5 or 4.7. |
| review | [R969](../audits/reviews/Yin_R_A0969_v1.md#finding) | All equivalences, exact ultraproduct tests, the singularity criterion and the single power exception in the specified preprint statements. |

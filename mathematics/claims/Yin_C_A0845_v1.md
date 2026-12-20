---
author: Yin
---

# Exact rank limits and oscillating logarithms along a single endomorphism

For [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) the residue and constant term in A4 are both obtained at zero.
We test the suggestion in [S53](../strategies/Yin_S_A0053.md#route) that uniform integrability of the radial correction is necessary for convergence of the residue.
We use increasing group presentations and canonical traces throughout.

## Statement

For bounded rectangular matrices \(L_i\) with common input width, summed tracial singular measures \(\mu_i\), uniformly bounded norms and weakly convergent singular measures with limit that of \(L\), put
\[
 h_i(u)=\int_{(0,\infty)}\frac{u^2}{s^2+u^2}\,d\mu_i(s),
 \qquad
 P(L_i)=\int_{(0,\infty)}\log s\,d\mu_i(s).
\]
Indices below range over a sequence.
The following two tests have different conclusions.

1. Convergence of ranks to \(r(L)\) is equivalent to \(\lim_{c\downarrow0}\limsup_i h_i(c)=0\).
2. If the ranks converge and \(P(L)>-\infty\), convergence of \(P(L_i)\) to \(P(L)\) is equivalent to
   \[
      \lim_{c\downarrow0}\limsup_i \int_0^c h_i(u)\,\frac{du}{u}=0 .
   \]
   If the limit logarithm is \(-\infty\), the logarithms tend to \(-\infty\).

There is a finitely presented solvable group \(\Gamma\), a surjective endomorphism \(\theta\) with strictly increasing kernels of its powers, and one square complex group-ring matrix \(L\) of size five with the following properties.
Write \(\Gamma_i=\Gamma/\ker\theta^i\), \(i\ge0\), and \(\Gamma_\infty=\Gamma/\bigcup_i\ker\theta^i\).
Mark all groups by the same finite generating list from \(\Gamma\), and use the canonical traces.
Then all of the following hold.

* For **every** fixed finite matrix of complex words the ranks at \(\Gamma_i\) converge to its rank at \(\Gamma_\infty\), uniformly over all coefficients at fixed word length and size bounds.
* The images \(L_i,L_\infty\) are all injective and all have **finite** logarithms.
  Nevertheless
  \[
       \liminf_i P(L_i)=-\infty,\qquad
       \limsup_i P(L_i)=P(L_\infty)>-\infty .                        \tag{1}
  \]
* Each finite stage is isomorphic to \(\Gamma\), so the same example is obtained on a fixed finitely presented group by evaluating the single template on the markings \(\theta^i\).
  The template can be taken affine over one fixed enlarged marking, adjoining just the finitely many group words in its entries.

The groups have unbounded finite subgroup orders, and the template uses one transcendental phase.
The conclusion does not establish such a failure for torsion-free groups or for integral templates.

## Argument

### Mass and logarithmic tails

The uncorrected integral of \(c^2/(s^2+c^2)\), now including zero, converges at fixed \(c>0\).
Its zero-mass contribution is precisely the nullity.
As \(c\downarrow0\) the limiting integral tends to the limit nullity.
Subtracting the atoms gives necessity and sufficiency of the first test, using \(\limsup_i\mu_i(\{0\})\le\mu(\{0\})\) by continuous majorants.
For the second use
\[
 \int_0^c h_i(u)\,\frac{du}{u}
   =\tfrac12\int_{s>0}\log(1+c^2/s^2)\,d\mu_i(s)
   =F_c(L_i)-\nu(L_i)\log c-P(L_i)
\]
by positive integration, with \(F_c\) as in [C832](Yin_C_A0832_v1.md#statement).
At fixed \(c\) the first two terms converge under rank convergence.
Taking \(c\downarrow0\) gives the equivalence and the upper bound by the limiting omitted logarithm.
In fact the upper bound also holds without rank convergence using \(c<1\) and upper semicontinuity of the zero mass.
The same reasoning allows discarding finitely many initial terms in the criteria.

### The two finitely presented factors

Let \(D=\mathbb Z[1/2]\), and use the upper triangular four by four group \(A\) over \(D\) with diagonal \((1,2^j,2^k,1)\), \(j,k\in\mathbb Z\).
This is the positive diagonal version of Abels' group, compare [Witzel, p. 3447](../literature/pdf/Wit13--journal.pdf#page=1).
Write \(e_{ij}(x)=I+x E_{ij}\), \(Z(x)=e_{14}(x)\), and let \(Z(D)\) denote this central subgroup.
Set
\[
  A_i=A/Z(2^{-i}\mathbb Z),\qquad A_\infty=A/Z(D),\qquad
  a=e_{12}(1)e_{24}(1),\qquad v=\operatorname{diag}(1,2,1,1).
\]
Then \([a,v^d a v^{-d}]=Z(2^d-2^{-d})\) with \([x,y]=xyx^{-1}y^{-1}\).
This follows by multiplying the two \(12,24\) coordinate pairs \((1,1),(2^{-d},2^d)\).
For \(d\ge0\) the commutator has order \(2^{(d-i)_+}\) at stage \(i\), and is trivial at infinity.
Negative \(d\) has the same order as \(-d\).

Here are details of finite presentation to specify the group used.
Use two commuting diagonal generators and the five unipotent entries at \(12,23,34,13,24\) with parameter one, denoting the corresponding families by \(X,Y,Z',P,Q\).
Their weights on the diagonal exponents are
\[
           (-1,0),\quad (1,-1),\quad (0,1),\quad(0,-1),\quad(1,0).
\]
For each weight fix a lattice basis consisting of an element of weight one and a generator of its kernel.
Impose doubling of the unipotent generator under conjugation by the first and commutation with the second.
This defines an additive family at every dyadic parameter in the presented group, by taking conjugates of integer powers by negative powers of the doubling element.
The doubling relation makes this independent of the denominator, and conjugation by a diagonal of weight \(j\) multiplies the parameter by \(2^j\).

Impose the ordinary matrix commutator relations at parameter one for every nonopposite pair of distinct weights.
They give
\[
           [X(x),Y(y)]=P(xy),\qquad [Y(y),Z'(z)]=Q(yz)
\]
and commutation of all other nonopposite pairs.
Indeed the indicated right sides commute with both corresponding entries by the imposed commuting relations, first at integer powers.
Any two nonopposite weights can simultaneously be made arbitrarily positive by an integral diagonal exponent vector.
Conjugate the desired identity to integral parameters and back, using addition of weights for the output entry.

For the remaining pairs compare two reorderings of \(X(x)Y(y)Z'(z)\).
Putting \(X=X(x),Y=Y(y),Z'=Z'(z),P=P(xy),Q=Q(yz)\) temporarily, these are
\(P Q Z' Y X\) and \((XQX^{-1})Z' P Y X\).
Thus
\[
                 [X(x),Q(yz)]=[P(xy),Z'(z)] .
\]
By using \(z=1\) and \(y=1\) the commutators depend only on \(xyz\).
They commute with \(X,Q\) by the expression on the right, with \(P,Z'\) by that on the left, and with \(Y\) since conjugating \(X\) by \(Y\) changes it by \(P\), which commutes with \(X,Q\).
They commute with the diagonals by their opposite weights, and add by centrality.
The resulting sixth family maps to \(Z(D)\).
Thus the finite list of relations collects any word into a diagonal, the three first-superdiagonal entries, the two second-superdiagonal entries and the central entry, in fixed order.
The coordinates are unique in matrices by reading the diagonal and then each successive superdiagonal after removing the preceding factors.
This proves the claimed presentation.
It also exhibits solvability by the filtration of the unitriangular subgroup.
Each finite stage adds just one central relator.

Use a separate group
\[
  B=\langle b,s,t\mid b^2=1,\ [b,tbt^{-1}]=1,\ [s,t]=1,\,
                                       sbs^{-1}=b(tbt^{-1})\rangle .
\]
This is the torsion variant of Baumslag's metabelian presentation in [Kassabov and Riley, p. 1](../literature/pdf/KR12b--arxiv-v2.pdf#page=1), with the two acting generators inverted.
The shifted involutions \(b_j=t^jbt^{-j}\) commute by induction.
Conjugating the commutation at distance \(j\ge1\) by \(s\) gives commutation of \(b_0 b_1\) and \(b_j b_{j+1}\), which implies commutation at distance \(j+1\) by the previous distances.
They are independent in the model on the additive group of \(\mathbb F_2[X^{\pm1},(1+X)^{-1}]\) with \(t,s\) acting by multiplication by \(X,1+X\) and \(b\) the translation by one.
The normal closure of \(b\) is the ascending union of the conjugates of the abelian subgroup of shifts by \(s^{-j}\), \(j\ge0\).
The quotient is abelian, so \(B\) is solvable.

Finally use \(\Gamma=A_0\times B\).
Conjugation on \(A\) by \(\operatorname{diag}(2,1,1,1)\) scales its first row above the diagonal by two and induces a surjection on \(A_0\).
Use this endomorphism and the identity on \(B\) for \(\theta\).
The preimage of \(Z(\mathbb Z)\) in \(A\) under the \(i\)-th power of the automorphism is \(Z(2^{-i}\mathbb Z)\).
Thus the finite stages and the limit are \(A_i\times B\) and \(A_\infty\times B\), as claimed.

### All ranks converge

For the uniformity note that the limiting group has Følner sets.
Here is the elementary argument in the form needed.
Finitely generated abelian groups admit arbitrarily invariant finite boxes for any given finite set of translations, and one can work in the subgroup generated by that set.
For an extension with this finite-set property on the kernel and quotient, first choose a finite almost invariant set in the quotient and a representative of every point in it.
For a prescribed translation and each point that stays inside, its effect on the chosen representatives differs by a right factor in the kernel.
Take a common almost invariant finite set in the kernel for these finitely many left translations and place a copy to the right of every representative.
The proportion lost is at most the sum of the two error proportions.
Induction on derived length gives the assertion.

Take a finite set \(D_0\) of word labels containing the identity and a nonempty finite Følner test set \(F_0\) in the limit.
Let \(B_0\) be a matrix with those labels.
Its restriction to inputs on \(F_0\) retaining all output sites \(D_0 F_0\) has ordinary complex rank \(R\).
At every sufficiently late stage it has the same finite matrix, since the finite multiplication data among chosen representatives stabilize.
The stage at which this holds is independent of every complex coefficient.
For any of these groups, writing \(r\) for the corresponding full tracial rank, we have
\[
                        |F_0|r\le R\le |D_0 F_0|r .
\]
Indeed the kernel in the finite section lies inside the full kernel and its image lies inside the full closed image.
The corresponding global projections have the same diagonal trace at every site by right translation.
Compress them on the indicated domain and range sets and compare to the finite kernel and image projections.
These bounds put all the ranks in the same interval of width at most the input width times \((|D_0 F_0|/|F_0|-1)\).
This proves uniform convergence.
The argument only uses amenability of the limit and stabilization on finite sets.

### A five by five matrix

Use \(u=(v,t)\) and regard \(a,b\) as elements in their respective factors.
Set
\[
    p=(1+b)/2,\qquad S=up,\qquad E=I-SS^*,\qquad F=I-S^*S .
\]
For a phase \(z\) of infinite order use the single template
\[
 L=\begin{pmatrix}
 I-S&0&0&0&-E\\
 -F a^{-1} F&I-S^*&0&0&0\\
 0&-E a^{-1} E&I-S&0&0\\
 0&0&-F a F&I-z S^*&0\\
 0&0&0&a E&I
 \end{pmatrix}.                                                       \tag{2}
\]
All entries are polynomials in the finitely many marked group letters and inverses.
Adding the words occurring in them to the marking makes (2) affine.
The powers of \(\theta\) send the enlarged marking to a generating list by surjectivity.

We compute the trace in the subgroup generated by \(u,a,b\).
This suffices since the regular action splits over right cosets with the identity vector in the original subgroup.
That subgroup is the extension by the shift \(u\) of the direct product of the subgroup generated by the translates of \(a\) and the independent involution group generated by the \(b_j\).
Indeed the factors commute and meet trivially, and the \(t\)-height in \(B\) separates the stable letter powers.
Use the decomposition into sites \(u^j\) times the kernel Hilbert space.
The element \(a\) acts at site \(j\) by \(v^{-j}a v^j\) and \(p\) acts by \((1+b_{-j})/2\).
Fourier transform of the involution group identifies these latter projections with independent Bernoulli variables of parameter \(1/2\), as is also seen by taking the trace of products of distinct lamp projections and complements.
Conditional on these variables \(S\) sends site \(j\) to \(j+1\) if the edge is open and to zero otherwise.
Almost surely each connected interval is finite, since the probability of an infinite run from any fixed site is zero.
All terms of (2) respect this interval decomposition.
The remaining coefficient trace on each site is the regular trace of the subgroup of translates of \(a\).

For every bounded continuous function of \(|L|\), the group trace is the sum over lengths \(d+1,\ d\ge0\), of the full block trace on that interval times \(2^{-d-2}\).
Indeed for each of the \(d+1\) possible positions of the identity site in this interval, prescribing the \(d\) open and two closed edges has probability \(2^{-d-2}\).
Translating the interval to start at zero conjugates the first factor coefficients by a common power of \(v\), preserving the coefficient trace.
Summing the diagonal entries gives the block trace.
One can first apply this to polynomials of \(L^*L\), then use the common norm bound.
The identity of measures extends to the kernel and separately to the two signs of the logarithm.
In particular \(\sum_{d\ge0}(d+1)2^{-d-2}=1\).

In one block \(E,F\) pick the initial and final sites respectively and \(S\) is the nilpotent forward shift.
All four leading diagonal pivots in (2) are unitriangular on this interval.
For \(\lambda=1,z\), write
\[
       B_\lambda(c)=E(I-\lambda S^*)^{-1}F c F(I-S)^{-1}E .
\]
It acts between the initial sites by \(\lambda^d v^{-d}c v^d\), extended by zero off the initial site.
Solving the first four equations of (2) gives the last Schur block
\[
       I+a B_z(a)a^{-1}B_1(a^{-1}).
\]
It is the identity off the first site, and \(I+z^d c_d\) there with \(c_d=[a,v^{-d}a v^d]\).
For \(d=0\) this gives \(2I\).
For \(d>0\) it is invertible on this block since the order of \(c_d\) is finite and \(z\) has infinite order.
The whole interval matrix is therefore invertible.
Its trace logarithm of absolute value equals that of the last block.
To verify this without any global inverse bound, eliminate on the fixed finite interval by unitriangular operations.
For an invertible bounded matrix \(C(t)\) the derivative of \(\mathrm t\log|C(t)|\) is \(\Re\mathrm t(C(t)^{-1}C'(t))\) by [C832](Yin_C_A0832_v1.md#relative-logarithms).
A unitriangular multiplication joined to identity by scaling the strictly triangular part contributes zero by cyclicity and the zero diagonal of its logarithmic derivative.
The four pivots have zero logarithm for the same reason.
This reasoning never subtracts infinite logarithms.

The spectral measure of \(c_d\) is uniform on the roots of unity of order dividing \(2^{(d-i)_+}\), by the traces of its powers.
Taking the product over this finite set gives
\[
 \begin{split}
 P(L_i)&=\sum_{d\ge0}2^{-d-2} h_{i,d},\\
 h_{i,d}&=
  \begin{cases}
       \log|1+z^d|,& d\le i,\\
       2^{-(d-i)}\log|1-z^{d 2^{d-i}}|,&d>i .
  \end{cases}                                                       \tag{3}
 \end{split}
\]
At infinity use the first line of the cases for every \(d\).
The positive logarithmic parts of the whole block matrices are bounded in the weighted sum by the common norm bound and total mass five, so (3) is valid as an extended integral.
The kernel trace vanishes by block invertibility at all stages.

### An odd-denominator phase

Set \(q_1=3\) and take \(q_{j+1}\) to be the smallest power of three with \(\log q_{j+1}\ge3^{q_j}\).
In particular \(\log q_{j+1}\le 3^{q_j}+2\).
Put
\[
             \alpha=\sum_{j\ge1}q_j^{-1},\qquad z=\exp(2\pi i\alpha).
\]
The partial sum through \(j\) is \(p_j/q_j\) in lowest terms, since \(p_j\) is one modulo three.
The remaining tail is positive and less than \(2/q_{j+1}\).
This excludes a fixed rational denominator for \(\alpha\), since a distinct fraction of denominator \(q_j\) would be at distance at least \(1/(D q_j)\) from a rational of denominator \(D\).
In fact \(z\) is transcendental.
For an algebraic phase of infinite order, take a fixed positive integer \(c\) making \(c z\) integral in its number field.
The norm of \(c^n-(cz)^n\) is a nonzero integer, and the other conjugates have magnitude at most exponential in \(n\), forcing \(|1-z^n|\ge \exp(-O(n))\).
But \(|1-z^{q_j}|\le4\pi q_j/q_{j+1}\).

For \(q_j\le d<q_{j+1}\) and \(0\le i<d\), the integer \(d\,2^{d-i}\) is not divisible by \(q_{j+1}\) because this denominator is odd.
It is at most \(q_{j+1}2^{q_{j+1}}\).
Thus its product with \(\alpha\) stays at distance at least \(1/(2q_{j+1})\) from the integers, by comparison with \(p_{j+1}/q_{j+1}\) and the bound \(2q_{j+1}2^{q_{j+1}}/q_{j+2}\) on the error.
Consequently
\[
       -\log|1-z^{d 2^{d-i}}|\ \le\ O(1)+\log q_{j+1}\ \le\ O(1)+3^d .
\]
In (3) this is summable for every fixed \(i\), with weights \(2^{i-2d-2}\).
This proves finiteness at each finite stage.

At infinity, for \(q_j\le d\le q_{j+1}/(8q_j)\) the distance of \(d\alpha\) from a half-integer is at least \(1/(4q_j)\).
Indeed the odd denominator initially gives \(1/(2q_j)\) and the tail costs at most \(1/(4q_j)\).
For the rest of the block \(d<q_{j+1}\), use the next partial sum to obtain distance at least \(1/(4q_{j+1})\).
The two total negative logarithmic costs are bounded by a constant times
\[
     2^{-q_j}(1+\log q_j)
       + 2^{-q_{j+1}/(8q_j)}(1+\log q_{j+1}).
\]
Their sum over \(j\) converges, giving the finite limit-group logarithm.

At \(i=q_j-1\) the term \(d=q_j\) of (3) uses
\[
                   |1-z^{2q_j}|\le8\pi q_j/q_{j+1}.
\]
Its weighted logarithm tends to \(-\infty\), with loss at least a constant times \((3/2)^{q_j}\) for large \(j\).
All positive terms together are bounded.
At \(i=q_j\) the first \(q_j+1\) terms already match the limit.
For \(q_j<d<2q_j\), \(d2^{d-i}\) is not divisible by \(q_j\), and approximation at \(q_j\) gives a logarithmic loss \(O(1+\log q_j)\) since \(2(2q_j)2^{q_j}/q_{j+1}<1/(2q_j)\).
For \(2q_j\le d<q_{j+1}\) use the bound \(O(1+\log q_{j+1})\) above, at total weight \(O(2^{q_j}4^{-2q_j})\).
For \(d\ge q_{j+1}\) the total loss is \(O(2^{q_j}(3/4)^{q_{j+1}})\).
All three costs tend to zero.
The positive tail tends to zero as well, proving convergence along \(i=q_j\).
The general upper bound on the limit superior applies by moment convergence on the marked words, giving (1).

This proves strict separation of the two tests even with a fixed complex affine matrix on increasing finite presentations.
The infinite presentation at the limit is essential for a strictly increasing sequence of marked kernels, since finitely many defining relations at the limit would already hold together at a finite stage.

## Current assessment

[Selected decision](#decision-reviewed-logarithm-limits)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T02:29 |
| status | open |
| reason | The distinction between the two limit tests, group presentations, block calculation and two subsequences require independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact mass and logarithmic tests and the example on one finitely presented solvable group with increasing kernels. |
| argument | [Argument](#argument) | Commutator order calculation, presentation proof, Følner bounds, interval disintegration, Schur elimination and the odd-denominator phase. |
| dependency | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Trace derivative at invertible matrices in a finite tracial algebra, used separately on each interval. |
| support | [Wit13](../audits/literature/Wit13/readme.md#unaudited-discovery-overview) | The Abels matrix family, here with positive diagonal at two. Its finite presentation is verified directly. |
| support | [KR12b](../audits/literature/KR12b/readme.md#unaudited-discovery-overview) | The order-two analogue of the metabelian presentation on p. 1 with inverted acting generators. |

### Decision reviewed-logarithm-limits

| Field | Value |
| --- | --- |
| date | 2026-12-20T02:45 |
| status | proved |
| reason | The radial tests separate mass convergence from convergence of the logarithm. The fixed endomorphism realizes this difference even with finite logarithms at every stage and at the limit. The group has unbounded torsion. This example does not address the torsion-free conjecture. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact mass and logarithmic tests and the example on one finitely presented solvable group with increasing kernels. |
| argument | [Argument](#argument) | Commutator order calculation, presentation proof, Følner bounds, interval disintegration, Schur elimination and the odd-denominator phase. |
| dependency | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Trace derivative at invertible matrices in a finite tracial algebra, used separately on each interval. |
| support | [Wit13](../audits/literature/Wit13/readme.md#unaudited-discovery-overview) | The Abels matrix family, here with positive diagonal at two. Its finite presentation is verified directly. |
| support | [KR12b](../audits/literature/KR12b/readme.md#unaudited-discovery-overview) | The order-two analogue of the metabelian presentation on p. 1 with inverted acting generators. |
| review | [R800](../audits/reviews/Yin_R_A0800_v1.md#finding) | Independent review of both equivalences, both source comparisons, the fixed presentation and marking, and the same phase on the two subsequences. |

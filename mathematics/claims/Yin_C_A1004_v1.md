---
author: Yin
---

# Exact centering for a prescribed corner in incremental patching

A coefficient centered over a relative commutant need not stay centered on a smaller corner.
We determine exactly when a unitary of that corner makes all the prescribed alternating words small.
The two outside coefficients can be arbitrary, and one may require small expectations onto several other subalgebras at once.

## Statement

### Prescribed support

Let \(M\) have a faithful normal tracial state \(\tau\), and let \(Q\subseteq M\) be a unital von Neumann subalgebra.
Put \(D=Q'\cap M\).
Let \(\mathcal P\) be a finite list of unital von Neumann subalgebras of \(M\), including \(D\).
Assume
\[
                        Q\nprec_M P\qquad (P\in\mathcal P)            \tag{1}
\]
in [Popa's corner embedding convention](../audits/literature/Pop14/Yin_U001.md#local-inputs-for-relative-independence).
Write \(E_P\) for the trace-preserving expectation.
Use the original trace for every displayed \(L^1\) norm unless specified otherwise.

Fix a nonzero projection \(f\in Q\) and a set \(X\subset M\).
The following are equivalent.

1. \(E_D(fxf)=0\) for every \(x\in X\).
2. For every finite \(F\subset X\), finite \(A\subset M\), integer \(n\ge1\) and \(\varepsilon>0\), there is a **unitary of \(fQf\)**, written \(v\) with \(v^*v=vv^*=f\), such that
   \[
        \left\|E_P(a v_1 x_1 v_2\cdots x_{l-1} v_l b)\right\|_1
                                      <\varepsilon                 \tag{2}
   \]
   for every \(P\in\mathcal P\), \(1\le l\le n\), \(v_i\in\{v,v^*\}\), \(x_i\in F\) and \(a,b\in A\).
   The word at \(l=1\) is \(av_1b\).
   One partial isometry in \(M\) with exactly the two prescribed supports serves all the tests.

The obstruction on an arbitrary corner in [Pop14, Lemmas 3.2 and 4.5](../audits/literature/Pop14/Yin_U001.md#an-arbitrary-corner) concerns the difference between \(E_D(x)=0\) and condition 1.
In fact the test \(v^*xv\) alone implies necessity, since for \(y\in D\)
\[
                     \tau(yv^*xv)=\tau(yfxf).
\]
Thus (2) with \(P=D,\ a=b=I,\ l=2\) and arbitrarily small errors proves condition 1.
For the converse we adapt the incremental construction in [Pop14, §3](../literature/pdf/Pop14--arxiv.pdf#page=46).
We supply the construction, including its initial support and the passage to full support.

## Argument

### Corners and the simultaneous single occurrence

For any projection \(p\in Q\) we use
\[
    (pQp)'\cap pMp=Dp,\qquad
    \|E_{Dp}^{pMp}(z)\|_1=\|E_D(z)\|_1\quad (z\in pMp),              \tag{3}
\]
with \(p\ne0\) in the second assertion.
Here the expectation in the corner preserves its normalized trace and both norms use the unnormalized restriction of \(\tau\).
To check the first identity choose partial isometries \(w_i\in Q\) with initial projections at most \(p\) and orthogonal range projections summing to the central support of \(p\) in \(Q\).
Include \(p\) itself.
Use a maximal family, as in [AP18, Exercises 2.4–2.5](../audits/literature/AP18/readme.md#corners-and-projections-in-finite-algebras).
A nonzero remainder there would have a nonzero product with some \(a p,\ a\in Q\), by the [join description of central support](Yin_C_A0991_v1.md#central-projections-and-comparison-inside-the-closure).
Polar decomposition gives the missing member.
For \(z\) commuting with \(pQp\) the bounded diagonal sum \(\sum_i w_i z w_i^*\) commutes with \(Q\), by testing its blocks against \(w_i^*a w_j\in pQp\).
It compresses to \(z\) for \(z\in pMp\).
Moreover its norm is at most \(\|z\|\).
This proves the first assertion and lifts every contraction of \(Dp\) to one of \(D\).
The trace pairing with the unit balls, using polar decomposition for the \(L^1\) norm, proves the second assertion.

No nonzero projection \(p\) of \(Q\) is abelian.
Otherwise \(pQp\subseteq Dp\) by (3), so every unitary \(w\) in this corner satisfies \(\|E_D(w)\|_1=\tau(p)\), contradicting [Pop14, Theorem 1.5](../audits/literature/Pop14/Yin_U001.md#pop14-u001) for \(P=D\).
Every nonzero projection of \(Q\) splits into two equivalent halves.
Indeed a nonabelian corner has a noncentral projection and consequently a nonzero off-diagonal block across that projection.
Its polar part gives equivalent orthogonal subprojections.
Take a maximal orthogonal family of such pairs and sum the two sides.
Any nonzero remainder would permit another pair.
This is the [halving argument of AP18](../audits/literature/AP18/readme.md#corners-and-projections-in-finite-algebras) with nonabelian corners in place of the factor assumption.
Halve one piece again and transport its halves to the other equivalent pieces, obtaining dyadic partitions of the identity into equivalent projections.
Each member has central support \(I\) also in \(M\), since the pieces are equivalent and sum to \(I\).
An abelian projection in \(M\) would be subequivalent to each such member by [AP18, Proposition 5.5.2](../audits/literature/AP18/readme.md#corners-and-projections-in-finite-algebras).
Its trace would therefore be zero.
Thus \(Q,M\) and all their nonzero common corners have type \(\mathrm{II}_1\), as required for local quantization.

For each nonzero projection \(q\in Q\), finite list \(Z\subset M\) and \(\eta>0\) there is one \(w\in\mathcal U(qQq)\) satisfying
\[
         \|E_P(a w b)\|_1,\ \|E_P(a w^* b)\|_1<\eta
                        \quad(a,b\in Z,\ P\in\mathcal P).           \tag{4}
\]
Here is the simultaneous step in detail.
Take \(m=|\mathcal P|\), use the repeated diagonal copy of \(Q\) in \(M_m(M)\) and the target \(\bigoplus_{j=1}^m P_j\) on the diagonal.
There is no corner embedding of the first into the second.
Otherwise one nonzero entry \(v\) of an intertwining matrix gives
\[
                xv=v\psi_j(x)\quad(x\in eQe)
\]
for a nonzero projection \(e\in Q\) and the corresponding component \(\psi_j\) of the homomorphism, with \(v=e v\psi_j(e)\).
Its polar part \(u\) still intertwines, since \(v^*v\) commutes with \(\psi_j(eQe)\).
Take \(z\) the central support of \(uu^*\) under \(eQe\), meaning the least central projection of \(eQe\) majorizing \(uu^*\).
More explicitly, the kernel of \(x\mapsto xuu^*\) on \(eQe\) is the summand cut by \(e-z\).
Indeed the map is a normal representation since \(uu^*\) commutes with \(eQe\).
The supremum of the projections it kills is killed by normality, is central by unitary invariance, and contains both supports of every element killed by the map by spectral truncation.
On \(zQz\), the map \(\psi_j\) is injective by intertwining, the target corner has unit \(\psi_j(z)\), and \(z u=u=u\psi_j(z)\).
These are the conditions for the forbidden embedding into \(P_j\).
This contradiction allows [Theorem 1.5](../audits/literature/Pop14/Yin_U001.md#pop14-u001) in the matrix algebra at the repeated \(q\).
The expectation onto the target takes the diagonal block expectations.
Use repeated copies of the finite list and its adjoints.
Small \(L^2\) norms with the normalized matrix trace make every one of the finitely many block \(L^1\) norms small.
Taking adjoints gives (4).

### Gaining a fixed fraction

We prove a partial assertion for any \(f,F,A,n\) with condition 1.
For any prescribed tolerance we can achieve (2) with common support \(e\le f\) satisfying \(\tau(e)>\tau(f)/4\).
Scale the finite sets to contractions, which only changes the required tolerance by a finite factor.
Include \(I\) and all \(f x,x f\) for \(x\in F\) among the endpoints.
Take \(K=16\cdot 2^n\) and \(\varepsilon_l=K^l\gamma\) for \(0\le l\le n\), choosing \(\gamma>0\) so small that \(\varepsilon_n\) is below the tolerance.

Among the partial isometries \(v\in fQf\) with \(e=v^*v=vv^*\) impose the bounds \(\varepsilon_l\tau(e)\) in (2), allowing equality.
Order them by extension on their supports, so increments have both supports orthogonal to the preceding support.
Zero qualifies.
An increasing chain has a limit of the same kind given by the compatible maps on the increasing supports.
Indeed the squared \(L^2\) norm of each difference equals the trace of the support increment.
One may take a sequence of supports with traces tending to the supremum along the chain, giving the same upper bound by faithfulness.
Products pass to the limit by uniform norm bounds and telescoping, so all the requirements persist.
Take a maximal \(v\).

If \(\tau(e)\le\tau(f)/4\), put \(p=f-e\), so \(\tau(e)/\tau(p)\le1/3\).
We seek to add a unitary \(w\) on a small subprojection \(q\le p\) of \(Q\).
In a word of length \(l\) expand every \(v_i\) into the old term and the corresponding \(w\) or \(w^*\).
For terms with at least two new occurrences, let \(Z\) be the intervening product between the first two, so it starts and ends with an interior coefficient and has \(j\) old occurrences, \(0\le j\le l-2\).
Use [Pop14, Theorem 1.4, part 2](../audits/literature/Pop14/Yin_U001.md#pop14-u001) on \(pQp\subseteq pMp\) for all these finitely many \(pZp\), adding zero to the list.
This gives one nonzero projection \(q\in pQp\) of scalar center-valued trace there and
\[
           \|qZq-E_{Dp}^{pMp}(pZp)q\|_1<\gamma\,\tau(q).
\]
The two sides have been rescaled back from the corner.
For \(d\in Dp\),
\[
                         \|d q\|_1=\frac{\tau(q)}{\tau(p)}\|d\|_1.
\]
Indeed \(q\) commutes with \(d\), and the expectation of \(|d|\) onto \(pQp\) is central there.
Pairing with the scalar center-valued trace of \(q\) proves the equality.

By (3), the norm of the expectation of \(pZp\) in the corner is \(\|E_D(pZp)\|_1\).
Test against contractions in \(D\) and use \(p=f-vv^*\) to obtain
\[
                 \|E_D(pZp)\|_1
                 \le \|E_D(fZf)\|_1+\|E_D(v^*Zv)\|_1
                 \le(\varepsilon_j+\varepsilon_{j+2})\tau(e).       \tag{5}
\]
When \(j=0\) the first term is zero by condition 1.
Otherwise its endpoints were included in the enlarged list.
The second term is always an allowed word with identity endpoints.
The factor \(f\) in the first term of (5) is essential.

All other factors are contractions.
Consequently any term with at least two new occurrences costs at most
\[
           \|qZq\|_1
              \le \left(\gamma+
                       \frac{\varepsilon_j+\varepsilon_{j+2}}3\right)\tau(q)
\]
in \(L^1\) after any of the expectations.
At most one term has \(j+2=l\), namely replacement at exactly the first and last positions.
For \(l\ge2\) its cost is at most \(\varepsilon_l\tau(q)/2\) by the choice of \(K\).
All other multiple replacements cost at most \(2\varepsilon_{l-1}\tau(q)\) each.
After \(q\) has been chosen, apply (4) in that corner to the finitely many outside products for **single** new occurrences.
These terms each cost at most \(\gamma\tau(q)\).
This includes \(l=1\) and does not require either endpoint to be centered.

Since \(2^l\cdot 2\varepsilon_{l-1}\le\varepsilon_l/8\), the total cost of all new terms is at most \(\varepsilon_l\tau(q)\).
The old term has cost at most \(\varepsilon_l\tau(e)\).
Thus \(v+w\) qualifies and strictly extends \(v\), a contradiction.
This proves the partial assertion.

### Filling the support

Fix the original finite sets of contractions with the enlarged endpoint list as above.
Suppose \(v\) has common support \(e\le f\) and all the tests of lengths at most \(n\), including those at the enlarged endpoints, have error at most \(\alpha\).
Begin with \(v=0,\alpha=0\).
If \(p=f-e\ne0\), consider every possible intervening product \(Z\) between two consecutive new occurrences in the expansion just used.
The same reasoning as in (5) gives
\[
               \|E_{Dp}^{pMp}(p Z p)\|_1\le 2\alpha .
\]
This holds regardless of how large \(e\) has become.
Replace each such compressed product by
\[
                    Z'=pZp-E_{Dp}^{pMp}(pZp).
\]
Then \(\|Z'\|\le2\) and \(E_D(Z')=0\) by (3).

Apply the partial assertion with initial projection \(p\), the finite **internal** list of these \(Z'\), and all possible outside products before the first and after the last new occurrence as endpoints.
Use tolerance \(\eta>0\) and the original length bound \(n\).
The conclusion uses the original global expectations and global \(L^1\) norms.
Its new partial isometry \(w\) covers more than one quarter of \(p\) in trace.
In each new term, the occurrences of \(w,w^*\) allow the intervening products to be compressed to \(p\).
After replacement the term costs at most \(\eta\).
Reversing the replacements by telescoping costs at most \(n2^{n+1}\alpha\), since there are at most \(n-1\) differences of \(L^1\) norm at most \(2\alpha\) and all other factors have norm at most two at the replaced slots and at most one elsewhere.
Thus \(v+w\) has all the old tests, including their prescribed endpoints, within
\[
                        \alpha+2^n(\eta+n2^{n+1}\alpha).             \tag{6}
\]

Choose a finite number \(J\) of steps with \(n(3/4)^J<\varepsilon/2\).
For this fixed \(J\), choose \(\eta>0\) so small that iteration of (6) from zero keeps the bound below \(\varepsilon/2\) through those steps.
Stop earlier if the support is already full.
Otherwise add the identity of the remaining corner to the last partial isometry.
For each product this changes the expectation in \(L^1\) by at most \(n\) times the remaining trace, by telescoping in contractions.
That trace is at most \((3/4)^J\tau(f)\).
The resulting unitary of \(fQf\) satisfies (2).
No assertion of an exact infinite list in the original algebra is needed.

## Current assessment

[Selected decision](#decision-reviewed-prescribed-support)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T18:27 |
| status | open |
| reason | Check the precise obstruction to full support on a prescribed corner and replace the affected incremental step without using the arbitrary-corner lemmas. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full corner if and only if the compressions of the internal coefficients are centered, with arbitrary finite outside lists and several target algebras. |
| argument | [Argument](#argument) | The support obstruction, the corner commutant and trace identities, simultaneous nonembedding, the partial construction and the finite iteration with compressed centering. |
| dependency | [Pop14, §§1.4–1.5](../audits/literature/Pop14/Yin_U001.md#pop14-u001) | Local quantization with scalar central trace in type II corners and the nonembedding criterion at every projection, including the diagonal amplification. |
| dependency | [AP18](../audits/literature/AP18/readme.md#corners-and-projections-in-finite-algebras) | Proposition 5.5.2 on an abelian projection dominated by a central support. Exercises 2.4–2.5 and Lemma 4.1.1 identify the constructions verified here. |
| dependency | [C991](Yin_C_A0991_v1.md#central-projections-and-comparison-inside-the-closure) | Central support as the join of all translated ranges, applied to the full affiliated ring of the subalgebra. |
| dependency | [C839](Yin_C_A0839_v1.md#gluing-the-tracial-data) | Trace-preserving expectations characterized by trace pairing. |
| support | [Pop14, §3 and Lemma 4.5](../audits/literature/Pop14/Yin_U001.md#an-arbitrary-corner) | Source of the incremental method, precise failure and counterexamples to the old corner assertions. Neither affected lemma is used as an input. |

### Decision reviewed-prescribed-support

| Field | Value |
| --- | --- |
| date | 2026-12-20T18:33 |
| status | proved |
| reason | The two-letter test is necessary. Keeping the original support in the compression estimate and centering every new interior coefficient in its own corner give full support, with simultaneous finite targets and arbitrary endpoints. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full corner if and only if the compressions of the internal coefficients are centered, with arbitrary finite outside lists and several target algebras. |
| argument | [Argument](#argument) | The support obstruction, the corner commutant and trace identities, simultaneous nonembedding, the partial construction and the finite iteration with compressed centering. |
| dependency | [Pop14, §§1.4–1.5](../audits/literature/Pop14/Yin_U001.md#pop14-u001) | Local quantization with scalar central trace in type II corners and the nonembedding criterion at every projection, including the diagonal amplification. |
| dependency | [AP18](../audits/literature/AP18/readme.md#corners-and-projections-in-finite-algebras) | Proposition 5.5.2 on an abelian projection dominated by a central support. Exercises 2.4–2.5 and Lemma 4.1.1 identify the constructions verified here. |
| dependency | [C991](Yin_C_A0991_v1.md#central-projections-and-comparison-inside-the-closure) | Central support as the join of all translated ranges, applied to the full affiliated ring of the subalgebra. |
| dependency | [C839](Yin_C_A0839_v1.md#gluing-the-tracial-data) | Trace-preserving expectations characterized by trace pairing. |
| support | [Pop14, §3 and Lemma 4.5](../audits/literature/Pop14/Yin_U001.md#an-arbitrary-corner) | Source of the incremental method, precise failure and counterexamples to the old corner assertions. Neither affected lemma is used as an input. |
| review | [R962](../audits/reviews/Yin_R_A0962_v1.md#finding) | Full equivalence and construction, and the two source counterexamples checked separately in the second arXiv v3 text. The reviewer did not check the journal version. |

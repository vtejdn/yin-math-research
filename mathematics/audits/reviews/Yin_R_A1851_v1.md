---
author: Yin
---

# Review of critical return growth and uniform singular estimates on the wreath product

## Finding

At 2026-12-25T06:31 UTC I independently checked the full [C1888 v1 proposal](../../claims/Yin_C_A1888_v1.md#decision-initial) of 2026-12-25T06:29 UTC for Yin.
I had no role in developing the proof.
In an isolated agent context I read the proposal through its initial decision, then its mathematical inputs at their uses, without proposer dialogue, defenses or prior findings on the submission.
The proof establishes (1), (2) and the injectivity and logarithm assertion for every integer \(m\ge2\).
The only correction I identified concerns attribution of the maximal inequality below.

### Radius and trace

Any torsion element maps to zero under the height homomorphism and hence belongs to the torsion-free lamp group.
The steps \(t,ta\) and their inverses generate \(a,t\) and their inverses, so the one-type lift is strongly connected with the left multiplication convention of C1886.
The group trace is the summed trace for this one type.
For each fixed height in the box exactly one lamp coordinate can overflow under \(a\), with conditional probability \(1/(2n+1)\).
The same fraction of heights leaves under \(t\).
The squared displacement of the normalized indicator under either generator equals twice this fraction.
Taking words of fixed length therefore gives approximate eigenvectors at both coefficient sums, which also bound the norms.
The number of letters can depend on \(m\) here.

For length \(2l\) the only words contributing to the trace have \(l\) backward steps and scalar coefficient \(4^{-l}m^{-2l}\) in both operators.
Odd traces vanish.
Every spectral interval \((1-\varepsilon,1]\) for \(|A|\) with \(0<\varepsilon<1\) has positive trace by faithfulness and \(\|A\|=1\).
This gives the lower bound \(1-\varepsilon\) for the limit inferior of the even roots, proving the claimed return growth.

### Logarithms of powers and the radial limit

In the lamp Fourier representation the group unit vector becomes the constant function at height zero.
The lamp \(t^{-l}at^l\) acts at site \(j\) by the coordinate indexed by \(-j-l\), so all the partial sum cutoffs are projections in the group von Neumann algebra.
The logarithms of the edge moduli are finite almost surely.
The two terms defining \(\log B_j\) by subtraction have identical laws and absolute exponential moments of every order below one, giving centering and the stated uniform bound for the difference by Cauchy–Schwarz.

A positive displacement leaves exactly \(2b\) factors after reserving one crossing per intervening edge, and for nonpositive displacement \(n\le2b\).
The factor \(m^{-2b}\) covers those unreserved factors in both cases.
Each word maps distinct starting sites to distinct ending sites at a fixed displacement.
Consequently the restriction on starting sites gives the stated operator norm bound after summing the \(2^n\) terms.
On the event of first crossing at step \(k\), the future increment is independent of the first \(k\) variables and centered.
Thus the final second moment dominates \(s^2\) times the sum of the disjoint crossing probabilities.
The strict upper tail comparison in C1867 gives
\[
 \tau 1_{(e^s,\infty)}(|K^n|)\le \min(1,Cn/s^2).
\]
Integration split at \(\sqrt n\) gives the uniform bound in (1).

Multiplication by \(z^n\) cannot increase this positive logarithm, and the powers of \(zA\) are contractions.
Thus C1865 (2) applies to both bounded operators, including for \(|z|=1\), without assuming finiteness of the boundary logarithm.
For each returning height path of positive length, choose a paired crossing from the path alone.
All normalized moduli are at most one, and orthogonality of the \(m\) characters gives the mean \(\mathbb E(B_j^2/m^2)=1/m\) for the product from this pair.
The resulting absolute majorant for the radial series sums to \((\log 2)/m\), since substitution \(u=\sqrt{1-x}\) in the indicated integral gives \(\int_0^1(1+u)^{-1}\,du\).
The traces agree termwise, hence also the finite full logarithms.
Faithfulness excludes a kernel at \(z=1\), and scalar multiplication adds \(\log(2m^2)\).

### Closed disk singular estimate

The diagonal recursion preserves the modulus bound since \(1-1/(4c_n)=c_{n+1}\).
The two inverse norms in the difference estimate are bounded by \(1/c_n\) and \(2\), giving the multiplier \((n+1)/(n+2)\).
This yields \(\|L_{n+p}-L_n\|\le1/(2n+2)\) for all \(p\ge0\), including at the boundary of the disk.
The fixed point makes the quadratic term of (3) equal to \(I-L\).
The first two factors together are bounded below by \((1-1/m)/2\ge1/4\).

The inverse diagonal in \(Y\) acts at the arrival site.
Replacing its modulus by the bound from the fixed point leaves independent ratios \(B_i/(2-b_i^2)\) only at the \(n-1\) interior sites.
No independence of the entries of \(L\) is needed.
For the logarithm \(V\) of each ratio, \(\mathbb EV\le-(\log2)/2\) and \(\mathbb E e^{c|V|}\) is uniformly bounded for fixed \(0<c<1/2\).
Thus \(\mathbb E[V^2 e^{\delta|V|}]\) is uniformly bounded for \(0<\delta\le c/2\), so the negative linear term dominates the quadratic remainder for one absolute \(\delta>0\).
The first numerator has bounded \(\delta\)-moment and the last denominator costs at most one after inversion.
This proves the exponential estimate also for \(n=1\) after enlarging its constant.

For fixed \(0<\alpha<\eta/\delta\) the discarded trace is bounded by \(Cs^{-\delta}\sum_{n\ge1}e^{-(\eta-\delta\alpha)n}\).
The initial support of \((I-Q)(I-Y)\) has trace at most \(\tau(I-Q)\) by its final support.
Intersecting its kernel with the range of \(Q\) gives exactly the two required conditions with the claimed joint loss.
They control the telescoping remainder and the norm of the sum respectively by applying the power bounds to \(\xi\) and \((I-Y)\xi\).
The lower bound for \(I-zK\) on this intersection is \((1-e^{-\alpha})/(4s)=2h\) at the proposed \(s\).
Consequently the intersection with the closed lower spectral subspace up to \(h>0\) is trivial, even at an atom.
When \(s<1\) the trace bound by one suffices since then \(h>(1-e^{-\alpha})/8\).
All constants are independent of \(m,z\), including \(m=2\) and \(z=0\).

### Sources and limits

I checked the invoked arguments of C1867 and C1865 and consulted [R1830](Yin_R_A1830_v1.md#finding) and [R1828](Yin_R_A1828_v1.md#finding) for those prerequisites at their recorded scopes.
C1887 (1) serves only to compare hypotheses.
The first crossing estimate is the one-sided consequence of Kolmogorov's maximal inequality for independent centered variables with finite variances.
I checked the identification against [She14, Scott Sheffield, MIT 18.175, Spring 2014, Lecture 11, slide 6](https://ocw.mit.edu/courses/18-175-theory-of-probability-spring-2014/754f10a33d3e883d60c5db6de4fa24fc_MIT18_175S14_Lecture11.pdf#page=6), whose absolute maximum dominates the positive maximum used here.
The proposal should credit this inequality at the first crossing argument.
Its local proof is complete, so this citation supplies attribution only.
This finding covers C1888 and its interfaces, without a fresh audit of the original sources behind the prerequisites or a Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1888_v1.md#statement) | All group and walk assertions, (1), (2), and the scaled injectivity and logarithm conclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1888_v1.md#argument) | Whole proof including the Fourier representation, uniform power estimates, boundary logarithm, factorization and codimension bounds. |
| [Finding](#finding) | [C1867](../../claims/Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Strict upper spectral tail after restricting the domain to a projection of controlled trace loss. |
| [Finding](#finding) | [C1865](../../claims/Yin_C_A1865_v1.md#decision-reviewed-integrated-tail) | Radial trace series and full boundary logarithm under sublinear positive logarithmic growth. |
| [Finding](#finding) | [C1887](../../claims/Yin_C_A1887_v1.md#statement) | Comparison with both hypotheses in (1) at one type and equal walks. |
| [Finding](#finding) | [C1886](../../claims/Yin_C_A1886_v1.md#statement) | Left multiplication convention for the lifted edges and summed trace. |

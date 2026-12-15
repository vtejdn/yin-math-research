---
author: Yin
---

# Independent review of singular limits, conjugate traces and simultaneous congruences

## Finding

At 2026-12-15T14:45 UTC I found the full [statement](../../claims/Yin_C_A0641_v1.md#statement) of C641 v1 established by its [argument](../../claims/Yin_C_A0641_v1.md#argument).
I checked the [initial decision](../../claims/Yin_C_A0641_v1.md#decision-initial) of 2026-12-15T14:32 UTC at Git blob 1c3ba028c6dd2433ca15b07e96e7bc6c1c3225a2.
I worked for Yin in a separate agent context and took no part in developing or repairing the proof.
I received the fixed candidates and review scope without development dialogue, author defenses or prior findings on either candidate.
I formed my first findings on C641 from this candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the necessary mathematical and source inputs before reading C642 or consulting the project reviews of unchanged dependencies.
The source checks below include an additional attribution for (a).

### Singular values and averages

The input Gram matrix contributes all \(kN_j\) eigenvalues at weight \(1/N_j\), so its square roots have total mass \(k\), including when there are fewer output than input coordinates.
I checked [C636](../../claims/Yin_C_A0636_v1.md#argument), in particular (1), (5), (8)–(10), against these conventions and the corresponding scope of [R586](Yin_R_A0586_v1.md#finding).
In (8) the correction to the full regularized integral is \(-a_j\log\varepsilon\), with nonnegative multiplier of \(a_j\) for \(0<\varepsilon\le1\).
The tent bound on \(\limsup a_j\) therefore suffices to subtract the limiting atom.
Subtracting the regularized integrand on \((0,M]\) from its common upper bound permits monotone convergence even at \(P(\mu)=-\infty\).
Conversely the lower logarithmic bound forces at most \((C+k\log M)/\log(1/\delta)\) mass in \((0,\delta]\), making the tent approximation uniform at zero.
Weak convergence alone would allow \(\delta_{1/j}\to\delta_0\) with no convergence of the zero atoms.
In the probabilistic application the norm cutoff and any finite list of moment tests can have combined failure probability strictly below the fixed success probability along the given infinite set.
Diagonal selection then gives weak convergence by approximating \(f(\sqrt u)\) by polynomials on the common squared interval, enlarged to include \(\|X\|^2\).
The full regularized limit retains \(a\log\varepsilon\) when the limiting operator has kernel.

Upper semicontinuity of \(P\) and continuity of the zero atom under a common lower bound already follow from Balci and Skandalis, arXiv:1501.05753v1, [Proposition 1.1 and §1.3](../../literature/pdf/BS15.pdf#page=3), [Proposition 2.6(1)](../../literature/pdf/BS15.pdf#page=5) and [Proposition 4.1](../../literature/pdf/BS15.pdf#page=9).
I checked these passages with the coordinate function on \(C([0,M])\) and integration against each measure as a finite positive trace.
Their modified logarithm has value zero at zero and equals the ordinary logarithm for positive arguments.
The candidate cites this paper for soficity and proves the measure statements directly.
These additional locators supply the attribution for the measure statements without adding a premise.

For (b), every embedding of a CM field takes the generator \(\sqrt{-\alpha}\) over its totally real subfield to a purely imaginary element by total positivity of \(\alpha\), hence preserves adjoints.
For cyclotomic fields I used the positive quantity \(4-(\zeta+\zeta^{-1})^2=4\sin^2(2\pi/n)\) for \(\zeta=e^{2\pi i/n}\), \(n>2\), directly from C636.
Rank is invariant by minors.
The lowest nonzero Gram characteristic coefficient up to sign thus has positive conjugates and integral norm at least one, including the empty product.
Clearing the denominator adds \(2r_jL(B)\log q\) to each log Gram product.
Dividing the log norm by \(2N_j[K_j:\mathbb Q]\) proves (b) without bounding the degree.
Subtracting the complement's upper bound and dividing by the selected proportion gives the two coefficients \(c^{-1}\) and \(c^{-1}-1\).
The averaged word hypothesis gives weak convergence by the Gram moments, and the common kernel dimension then gives \(r_j/N_j\to r\) by (a).
This includes rank zero and \(B=0\).
The given embedding and its conjugate have weight at least \(1/d_+\), counting them once in the totally real case.

For a single relator the selected second moment tending to zero forces weak limit \(\delta_0\).
The same complement estimate gives a uniform logarithmic lower bound for that relator alone, so the common normalized rank tends to zero.
Conversely each conjugate second moment is at most four times the normalized rank, proving the equivalence in (c).
Bounded degree makes the given embedding sufficient.
Each nonzero entry multiplied by \(q\) has mean squared conjugate modulus at least one by its norm, and each row and column has total \(q^2\).
At \(q=1\) the unique nonzero entry in each row has all conjugate moduli one.
I verified the attribution of the finite-polynomial argument to Kronecker in [Boyd, p. 129](../../literature/pdf/Boy78--kronecker.pdf#page=1).
The degree need only be bounded for the powers of that one entry.

### Soficity and traces of powers

In the underlying permutation of coordinate lines a cycle of length \(d\ge2\) costs at least \(d-1\ge d/2\) in the rank of the difference from the identity.
Nontrivial singleton phases cost one each.
Under (c) relators thus fix asymptotically all phased basis vectors, while the real part of the trace bounds the limiting upper fixed fraction by \(1/2\) for other words.
Choosing a Cartesian power before the model index on each finite word test gives the permutation traces of [BS15](../literature/BS15/Yin_U001.md#bs15-u001).
I checked Proposition 3.4 and Remark 3.6 on pp. 7–8, extending the marking of a finite-rank free group by dummy generators when needed.
I accept [ES05, Theorem 5](../literature/ES05/Yin_U001.md#es05-u001) at its stated scope.
Using \(B^*B\) in §6 gives \(4\mathcal P_G(B)\) for its square, with zero omitted and the matrix trace summed.
The repeated column condition on p. 17 recorded in that source unit is immaterial here, since BS15, Propositions 2.2–2.3 and 2.6 and Theorem 3.5, also give the bound directly by permutation traces.

I checked [C467](../../claims/Yin_C_A0467_v1.md#argument) with [R408](Yin_R_A0408_v1.md#finding) for the nonsofic group and character blocks.
The rank-three elementary group has the finitely generated unital ring required by EJZ10, Theorem 1.1.
The central cycle, order-two product and doubling relation on the infinite Kazhdan quotient meet BJ26, Theorem B (1.1).
I checked both theorem statements in the cited editions.
Evaluating the characters on fixed lifts of generators gives integral cyclotomic tuples and the pulled-back regular trace by (4) of C467.
Choosing \(\iota(1/2)\) as the lift of the involution gives a relator on squaring, yet every block except \(k=0\) has nonidentity square.
The blocks with odd \(k\) give the logarithmic divergence for \(I+\rho_n(\iota(1/2))\).
The roots have odd order, so squaring them by a cyclotomic automorphism also makes the trace of the lift tend to one.
Thus the finite-order conclusion following (d) retains hypothesis (c).
With (c), all but \(o(N_j)\) eigenvalues are \(s\)-th roots of unity, Fourier inversion gives each root multiplicity \(N_j/s+o(N_j)\), and field embeddings permute these multiplicities.

For infinite order the tensor eigenvalue moments are precisely the nonnegative squared trace moduli.
Every nonzero power has limiting trace zero in the original embedding, so the original tensor laws tend to Haar probability and their atoms at one vanish in the limit.
Rank invariance transfers these atom sizes to the averages, and (b) with clearing integer \(q^{2|w|}\) and (a) exclude any new atom at one in a subsequential limit \(\nu\).
For fixed \(m\) the finitely many relators comparing shortest representatives with powers give rank errors at most \(2N_j\,o(N_j)\) in the tensors, uniformly over embeddings.
With norm bound \(2^m\) the normalized Gram moments have vanishing errors.
The centered powers therefore give the limiting singular law of \(|1-z|^m\) under \(\nu\) at denominator cost \(2l_m\log q\).
The endpoint exponent \(\lceil m/2\rceil\) gives the lower bound for \(2l_m/m\), and subadditivity controls all sufficiently large exponents from above.
Thus the logarithmic integral is at least \(-\ell(g)\log q\).
The radial series has nonnegative integrated coefficients and the correction \(-\tfrac12\log r\) tends to zero, proving (d) on the subsequence realizing the upper limit.
In (e) the quotient permutation factor kills the traces outside \(H\) without changing \(q\).
Inside \(H\) the identity, finite order and infinite order cases follow respectively from (c), Fourier inversion and (d) with Cauchy–Schwarz.

In the diagonal example \(2z\) solves the displayed monic equation and every \(16-c^2\) is totally positive.
The square roots of the ratios keep the intermediate field totally real and one imaginary quadratic extension suffices for all entries.
The real-part approximation and the sign choices give uniform approximation even near the real endpoints.
Uniform restriction to the real cyclotomic subfield gives mean zero and second moment \(1/2\) for \(\operatorname{Re}\zeta\) by summing odd powers.
Hence the conjugate mean is \((1+1/2)/2-1=-1/4\) for the real part of the second trace moment, consistently with (d) at positive stable length.

### Congruences and projections

Grouping words with equal image makes the evaluation error in each fixed factorization a sum of finitely many rank \(o(N_j)\) errors by (c).
For \(t_p\) copies, each minor of order \(t_pr_j\) has at least \((t_pr_j-h_{p,j})_+\) columns from the divisible term in every surviving expansion.
The [calculation in C606](../../claims/Yin_C_A0606_v1.md#why-the-strict-tests-are-exact-on-locally-finite-p-groups) applies directly to the Gram principal minors.
Alternation removes repeated intermediate indices, leaving the sum of squared moduli of all minors of that order, equal to \(c_j^{t_p}\).
The guaranteed divisibility exponent doubles, localization costs nothing because \(p\nmid q\), and the field norm multiplies the exponent by \([K_j:\mathbb Q]\).
All primes constrain the same nonzero norm.
The lower limit of \(r_j/N_j\) is at least \(r>0\), so \(\limsup h_{p,j}/(t_pr_j)\le b_p/(t_pr)\), sufficient for (f).

On the invariant kernel of the idempotence error the evaluated projection has trace equal to rank.
Bounded norm and codimension \(o(N_j)\) control the trace and rank lost on restriction.
Reduction at a maximal ideal over \(p\) cannot increase either complementary rank, and the two reduced operators still sum to the identity.
Each rank therefore decreases by at most \(o(N_j)\), even for varying denominators prime to \(p\).
The reduced factorization up to the same order of rank error gives the claimed comparison.
I checked the scalar restriction and the specific incidence gap of [C464](../../claims/Yin_C_A0464_v1.md#argument) using [R406](Yin_R_A0406_v1.md#finding) and [Ope26a](../literature/Ope26a/Yin_U001.md#ope26a-u001).
The prime-field projection blocks repeat by the extension degree, and \(t/m\le(\ell+1)^2/2-1<\ell^2\) gives the strict gap already before the character construction.

For a finite set of entries, row and column sparsity bounds leave finitely many possible values for entries of every fixed word difference.
Its vanishing normalized squared norm on a relator forces only \(o(N_j)\) nonzero entries.
Restriction of scalars multiplies every rank by \(d\), and one polynomial denominator clears the block images of the generating entries and their conjugates.
The determinant expansion is bounded in coefficient norm by the product of the row sums, hence by \(C_B^{dr_j}\).
Repeating the same nonzero minor for every prime permits using any one of its nonzero coefficients.
Reduction of primitive factors modulo \(p\) proves additivity of the content valuation, so denominators with \(p\nmid D_0\) cost nothing.
This proves (h), including an empty transcendence basis.
The perturbation observation uses unitarity on both sides to telescope each fixed word.

The checked attributions suffice with the BS15 locators above.
I used the cited external theorems at the indicated interfaces without a new full audit of their proofs.
The bounds and exclusions concern the specified models and leave the general determinant questions of A0006 v2 open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0641_v1.md#statement) | All hypotheses and conclusions of (a)–(f) and (h), the projection comparison, both examples and the scope of the model assumptions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0641_v1.md#argument) | Whole proof including the singular and probabilistic limits, embeddings, rank tests, soficity, centered powers, quotient and diagonal examples, simultaneous minor estimates and finite entry sets. |
| [Finding](#finding) | [C636](../../claims/Yin_C_A0636_v1.md#decision-reviewed-microstate-anticoncentration-and-cm-bounds) | Model normalization, moment convergence, (8)–(10) and the kernel hypothesis removed here. |
| [Finding](#finding) | [C467](../../claims/Yin_C_A0467_v1.md#decision-reviewed-explicit-extension) | Nonsofic example, selected characters, phased action and Cartesian powers. |
| [Finding](#finding) | [C464](../../claims/Yin_C_A0464_v1.md#decision-reviewed-modular-comparison) | Scalar restriction and the strict projection gap for the incidence group. |
| [Finding](#finding) | [C606](../../claims/Yin_C_A0606_v1.md#why-the-strict-tests-are-exact-on-locally-finite-p-groups) | Column expansion and Gram principal minors only. |
| [Finding](#finding) | [BS15](../literature/BS15/Yin_U001.md#bs15-u001) | Permutation criterion and determinant theorem for the finitely generated groups and quotient. |
| [Finding](#finding) | [BS15 continuity](../../literature/pdf/BS15.pdf#page=9) | ArXiv v1, pp. 3–5 and 9, Propositions 1.1, 2.6(1) and 4.1 as attribution for (a). |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#es05-u001) | Theorem 5 in arXiv v2 with the kernel removed. |
| [Finding](#finding) | [Boyd](../../literature/pdf/Boy78--kronecker.pdf#page=1) | Published p. 129, attribution of the powers argument. |

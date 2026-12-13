---
author: Yin
---

# Independent review of graded Betti limits and generic rank

## Graded rank tests

At 2026-12-13T03:42 UTC I completed the independent mathematical review for Yin of the working revision [C430 v1, decision of 03:39 UTC](../../claims/Yin_C_A0430_v1.md#decision-graded-rank-tests).
I was a separate reviewing agent with no role in developing or repairing the proof.
I received the fixed candidate, the scope of review and the human objective.
I reconstructed the conclusions from the statement, argument and necessary inputs without drafts, development discussions, defenses or prior verdicts on C430.
After forming my initial findings I checked [the independent review of C426 v1](Yin_R_A0368_v1.md#twisted-polynomials) and its bindings for the unchanged inputs described below.

I find the whole statement proved at its stated scope.
The first construction works for every fixed \(r\ge5\) and \(m\ge1\).
The second works for every fixed \(r\ge7\) and sufficiently large fixed \(m\).
Both permit any sequence of fields, with the sizes chosen in the construction.
The extra tests exclude these particular examples from the specified twisted models.
Whether all such tests force integral generic rank in higher dimensions remains open here.
The ordinary matrices supply neither a group nor an operator in the required regular representation and resolve none of the [Atiyah](../../tasks/Yin_T_A0001_v1.md#contract), [zero-divisor](../../tasks/Yin_T_A0002_v1.md#contract) or [kernel projection](../../tasks/Yin_T_A0003_v1.md#contract) questions.

### Symmetric blocks and the first construction

For a pure resolution of a finite length module generated in degree zero, the first differential \(M\) has full row rank \(u\) over the fraction field.
Its transpose has zero polynomial kernel by the inclusion of the free domain into its localization.
Permuting the two source summands separates the symmetric presentation into \(M\) and \(M^{\mathsf t}\), also in characteristic two.
The presentation of the transpose cokernel is minimal since \(m>0\).
The rank, size and deficiency of the block are therefore \(2u\), \(u(1+b_1)\) and \(u(b_1-1)\), and only \(M\) contributes in columns \(j\ge2\).
The scalar fillers have rank one and no higher columns.

In the five-variable lists, fixing column \(j\) and target degree \(a+j-2\) determines the last contributing step \((a,j)\).
All steps later in that row shift the degree up, and all later rows have larger minimum degree there.
The numerator \(\lfloor c\rfloor+1-c\) lies in \((0,1]\), including when \(c\) is already integral.
The four large degrees lie in \([a,a+4]\), so the three large numerator factors in \(b_q\) yield at least \(a^3/4^3\) and the remaining factor is at least \(1/(a+3)\).
Together with \(1<b_1\le16\) this gives a total size fraction at most \(8704/9999<1\).
Clearing the denominators of \(x_{a,q}/u_{i,a,q}\) at each finite stage realizes the rational weights exactly over the given field, with \(N_i\ge i\).
There is no divisibility assumption on \(u_{i,a,q}\) across fields.
The deficiency tends to a strictly positive sum bounded above by the same size bound.
Columns zero and one are filled exactly, and at every fixed internal degree the Hilbert function uses only finitely many stabilized entries.
Subtracting it from the target dimension gives the required integral normalized multiplication ranks, including zero below the shift.

Substitution by the \(m\)-th powers is injective on monomials even when the characteristic divides \(m\).
The residue exponents in the first five variables and all exponents in the added variables give the stated free basis.
This preserves exactness, minimality after multiplying the shifts by \(m\), and the ranks detected by minors.
For \(p=m(a_0-1)\) the generators from the first group of lists form a basis of the degree \(p\) kernel.
Their multiples exhaust that group's kernels at \(p+t\).
The normalized finite length contribution before substitution depends only on the list by the Hilbert series.
After substitution its finitely many shifts contribute eventually zero when \(r=5\), and a polynomial of degree at most \(r-6\) otherwise.
Thus the \((r-1)\)-st forward difference of the eventual normalized span dimensions is exactly the first group's deficiency, strictly between zero and one.
The four weights in that group are fixed at every truncation, so this detects failure at a fixed \(t\), without varying \(t\) with \(i\).

### The twisted model and the iteration

I checked [the rank quotient](../../claims/Yin_C_A0426_v1.md#the-rank-quotient) and [the one-block formulas](../../claims/Yin_C_A0426_v1.md#adjoining-one-polynomial-block) before the use of the ordinary rank lemma.
For each fixed new dimension, conjugation acts on a fixed number of blocks at each fixed degree and preserves rank errors of order \(o(N_i)\).
The group and older diagonal generators have the stated images over \(T\).
An image over \(T\) invertible in the larger ring has zero right kernel over \(T\), so inversion stays over \(T\).
The output substitution cancels the diagonal inverse substitution, leaving (9) with the coefficients on the right.
These facts require the specified coefficient model and matrix rank convergence over \(T\).
They require no generic rank theorem for the new variables.

For a right kernel basis \(B\) of \(F_p\), the lifted row on constants gives precisely the coefficient column blocks of \(B\) after the degree \(p\) change of basis.
The same change cancels in the composition with \(X_i\).
Hence \(F_pB=0\) gives rank \(o(N_i)\) on \(L_i\), and both \(L_i\) and \(K_i(p)\) have dimension \(\ell N_i+o(N_i)\).
Their intersection has codimension \(o(N_i)\) in both, also when \(\ell=0\).
Multiplying a complement by the \(h_t\) monomials costs at most \(h_t\) times its dimension.
The multiples of \(L_i\) form the degree \(t\) image of the lifted row because the finite model variables commute.
This proves (1) for every fixed pair, including \(p=0\) or \(t=0\).

When \(\dim K_i(1)=N_i\), the lift has one column over \(T\).
Preimages of an intersection basis are independent, leaving \(o(N_i)\) constant input directions to change to obtain an exact basis matrix.
On degree \(p\) the rank cost is at most \(h_p\) times the constant cost.
Restricting the difference to either kernel bounds the codimension of their intersection, and the same multiplication estimate transfers (1).
Changing the exact basis by an invertible constant matrix preserves every span dimension.

### Seven variables

The descending order in \(q\) settles each entry in columns three through seven, including the first entry after the initial contribution of \(3/4\) to column two.
For \(a\ge2m\) and \(m\ge5\), each of the five ratios in the products for \(b_1,b_2\) is at most three.
The four other large shifts differ from \(d_q\) by at most five, and the two small shifts supply at least \((m/(2a))^2\) together.
Thus the added weights sum to \(O(m^{-3})\) and their effects on size and column two are \(O(m^{-2})\), uniformly over all truncations.
On the initial list the five consecutive large shifts give
\[
 \frac{1+b_1}{b_2}
 =\frac{1}{b_2}+\frac{m^2-1}{m(m+4)}
 =1-\frac{127}{32m}+O(m^{-2}).
\]
The short list costs \(1+2/m\) per unit of column two and supplies exactly the missing \(1-s>0\).
The resulting size fraction is \(1-317/(128m)+O(m^{-2})\), uniformly below one for sufficiently large fixed \(m\).
The short weight converges and affects no higher entry.
The positive initial deficiency and the uniform size bound therefore give the strict rank inequalities even though the short weight varies.

All second differentials supply minimal generators in input degree one, exactly \(N_i\) in total by the column two equality.
The degree zero kernel vanishes and for \(p\ge1\) every degree \(p+t-1\) monomial factors in degrees \(p-1,t\).
This proves (1) from the multiplication ranks and persists under polynomial extension.
For the second differential itself the short list gives zero kernel, and the first possible input degree on a long list is \(a-m-1\).
At \(p=m-1\) only \(a=2m\) contributes.
Exactness over the fraction field gives rank \(u(b_1-1)\) for that differential, so its kernel has rank \(u(b_2-b_1+1)\).
Each shifted free summand has eventual sixth difference one in seven variables.
The fixed first group therefore gives the stated sixth difference, positive by \(b_2>b_1\) on the initial list and nonnegativity on the rest.
It is strictly below the total normalized column two entry one since \(b_1>1\).
This contradicts the iterated test for a fixed pair of degrees.

### The sufficient degree bound

For the rectangular hypotheses of C426, independent columns and rows squeeze the degree \(n\) rank between \(\alpha_i h_{n-m}\) and \(\alpha_i h_n\) after normalization.
Every cluster point of \(\alpha_i\) consequently equals the limit of \(A-H(n)/h_n\).
This covers \(r=1\), zero input or output multiplicity, and bounded sizes.
Positivity restricts the lists to the free list and those beginning with \(0,m\).
I checked the finite-depth prefix construction of the limiting measure of mass \(A\).
Escaping shifts contribute factors tending uniformly to one at a fixed degree, so the integral of \(F_d(n)\) is \(\Delta^{r-1}H(n)\).
For \(j\ge1\) the event \(d_j=b<\infty\) is a finite union of prefix sets on which \(b_j(d)\ge b^{1-j}\).
Thus a zero normalized limit at a fixed entry excludes its event almost surely.
Countable union suffices for (2) and for the exclusions outside \(E_j\).

On an interval \([d_j,d_{j+1})\) a term with \(d_i>D\) requires \(k<i\le j<s\).
Its first \(k\) factors cost \(O_{D,k}((1+d_i)^{-k})\), the next endpoint costs at most \(1+d_i/g\), and \(s-k-2\) factors remain.
Hence \(r\le2k+2\) makes the residual exponent nonpositive, including equality.
Summing \(1+M/g\) over at most \(\min(g,M+1)\) integers gives \(O(M+1)\).
The bounded terms and lists ending before any such interval satisfy the same estimate, using the zero complete alternating sum.
Bounded convergence of the absolute averages on nonfree lists now forces the free mass \(w\) to be integral by the integer differences.
Summing back gives \(H(n)/h_n\rightarrow w\), using the already existing limit for \(r=1\).
Thus \(\alpha=A-w\).
Splitting off constant dependencies among the presentation columns leaves a minimal presentation and contributes no new generators in positive input degree.
The normalized difference of the two dimensions in the proof consequently counts \(\beta_{2,p+m}/N_i\) for \(p\ge1\) and has an integer limit under (1).
If these limits vanished eventually, \(k=2\) would apply in both five and six variables.

### Gaps in five variables

For each nonfree list, realizing it in \(s\) variables and extending to five gives \(0\le H_d(n)/h_n\le1\) since the module is generated in degree zero.
This includes \(s=1\), also obtained from the quotient by \(z_1^m\).
The complete alternating sum gives pointwise limit zero, so bounded convergence identifies \(w=A-\alpha\) without the sufficient degree bound.

The coefficient of \((z-d_l)^{-1}\) in \(Q_d\) has sign \((-1)^{s-l}\) and magnitude \(b_l\), including \(l=0\).
Symmetric integration of each simple fraction gives the signed half-plane contribution, and cancellation of the total residue doubles the sum to the left of \(n+1/2\).
This gives the stated sign and factor \(1/(2\pi)\), with absolute convergence for the full rational function.
For \(n\ge2m\), the two fixed poles give \(O_m((N+|y|)^{-2})\).
On \(|y|\ge N\), the other ratios are bounded and \(\delta(n)\le N\), giving the summable integrated bound \(O_m(N^{-2})\).
On \(|y|\le N\), if \(j\le s\) the support condition gives \(\delta(n)\le\min(N,L_j)\), absorbing the \(j\)-th ratio at cost \(O(N)\).
If \(j>s\) then \(s\le4\), leaving at most three ratios in this case too.
Padding the remaining factors with ones to obtain three factors and bounding their product by the average of their cubes gives the displayed \(N^{-3}\) and \(L_l^{-3}\) terms.
The latter have integrals \((1+|n-d_l|)^{-2}\) with a uniform sum over \(n\).
This proves (4) independently of the list.

The fixed positive distance of nonintegral \(w\) from the integers then gives (3) by integrating finite subsums and letting the upper endpoint increase.
A finite \(E_j\) would give a harmonic tail.
On each gap of length \(g\) the sum of \(1+\operatorname{dist}(n,E_j)\) is comparable to \(g^2\), including \(g=1\).
The lower bound gives square summability with denominator \(e_{l+1}\), hence \(e_l/e_{l+1}\rightarrow1\).
The upper bound gives the converse with denominator \(e_l\).
The logarithmic increments are bounded by the relative gaps, whose arbitrarily small tail square norm gives \(\log e_l=o(\sqrt l)\) by Cauchy–Schwarz.

### Source verification

I find the source support adequate for the mathematical uses above.
I checked [Boij and Söderberg, arXiv v1, pp. 1–3](../../literature/pdf/BS12--arxiv-v1.pdf#page=2) and [Theorem 2, p. 10](../../literature/pdf/BS12--arxiv-v1.pdf#page=10), including Definition 1, the Hilbert series and the positive decomposition for finitely generated graded modules of arbitrary codimension over standard graded polynomial rings over fields.
I used [the earlier independent inspection](Yin_R_A0368_v1.md#sources-and-limits-of-inspection) for its unchanged proof interface.
I checked Eisenbud and Schreyer's [journal conventions and Herzog–Kühl formula, pp. 859–860](https://www.ams.org/journals/jams/2009-22-03/S0894-0347-08-00620-6/S0894-0347-08-00620-6.pdf#page=2) and [Theorem 5.1, pp. 875–876](https://www.ams.org/journals/jams/2009-22-03/S0894-0347-08-00620-6/S0894-0347-08-00620-6.pdf#page=17) against [arXiv v3, pp. 1–3](../../literature/pdf/ES09--arxiv-v3.pdf#page=3) and [pp. 24–27](../../literature/pdf/ES09--arxiv-v3.pdf#page=24).
The preprint formula itself is on p. 3, following the conventions on p. 2.
Theorem 5.1 supplies a nonzero finite length realization for every strictly increasing integer list of the required length over any field, including finite fields.
Dividing the formula by its degree zero entry gives the stated products because \(d_0=0\).
I accept these external results at this scope without a full independent audit of their proofs or an assertion about minimal integral representatives of pure rays.
The review makes no priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Graded rank tests](#graded-rank-tests) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Graded rank tests](#graded-rank-tests) | [Statement](../../claims/Yin_C_A0430_v1.md#statement) | Both families over arbitrary sequences of fields, the two twisted tests, the degree threshold and the necessary distribution of degrees in dimension five. |
| [Graded rank tests](#graded-rank-tests) | [Argument](../../claims/Yin_C_A0430_v1.md#argument) | Whole argument including multiplicities, substitutions, kernels, iteration, limits, (1)–(4) and all ranges of parameters. |
| [Graded rank tests](#graded-rank-tests) | [Rank models and compactness](../../claims/Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) | The ordinary hypotheses, (1)–(2), prefix measures and summation, and the coefficient quotient and (7)–(9) before any use of the rank lemma in the new variables. |
| [Graded rank tests](#graded-rank-tests) | [Positive pure decomposition](../../literature/pdf/BS12--arxiv-v1.pdf#page=10) | Section 2 and Theorem 2, normalization, Hilbert series, positivity and applicability over arbitrary fields. |
| [Graded rank tests](#graded-rank-tests) | [Pure resolutions](../../literature/pdf/ES09--arxiv-v3.pdf#page=24) | Theorem 5.1 and the Herzog–Kühl formula for finite length realizations, preprint pp. 2–3 and 24, journal pp. 859–860 and 875. |

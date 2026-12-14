---
author: Yin
---

# Independent review of the exact growth condition for sparse p-adic Fourier uniqueness

## Finding

At 2026-12-14T12:43 UTC I independently reviewed for Yin the entire [C606 v1 candidate](../../claims/Yin_C_A0606_v1.md#decision-initial) of 2026-12-14T12:38 UTC.
Its unfiltered Git blob was `c1902bb2321d8f68dca3086dded8d0c59fe595fe`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the project arguments and the cited sources before consulting the supporting project reviews and R508 as a format example.
I then checked the additional attribution to Lyons below.

**The argument proves the four equivalent conditions, the two growth examples, the normalization and scaling assertions, and the equivalence (3) for every locally finite \(p\)-group.**
The equivalence of \(P^*\) with the absence of a strict test imposes no growth restriction beyond finite support at each precision.
The example has identity coefficient one and all character fibre sums zero.
Its exclusion from the ring of rational expressions leaves the determinant questions in A0006 open.

### The inverse at the earlier roots

In the cyclotomic rings of C592 and C595, \(D=1-\zeta_{p^m}\) has valuation \(1/d_m\) and its \(d_m\)-th power generates \(pO_m\).
The monic relations give the indicated integral power bases, including \(p=2,m=1\).
The coset counts in C597 give (4) because a ratio of order \(p^j\) between two distinct roots of level \(m\) contributes \(1/d_j-1/d_m=\sum_{i=j}^{m-1}p^{-i}\).
The sum of the floor errors is at most \(1/(p-1)\).
A chosen zero gives infinite valuation, and all lower roots give units.

For \(q=p^r<d_m\) one has \(r<m\).
Multiplication of the proposed geometric sum by \(T-\xi\) gives \(T^q-\xi^q\), and \(\xi^q\) has nontrivial \(p\)-power order.
The cyclotomic difference at one gives \(1/(1-\xi^q)\) in the stated localization, and the same argument applies to \(1/(1-\xi)\).
Reduction by the monic \(T^q-1\) therefore gives an inverse there.

In the variable \(V\), every intermediate coefficient of the rescaled relation has valuation at least \(1-(q-j)/d_m>0\).
The constant term is zero and the reduction is \(V^q\).
The transformed factors have constant term one and integral linear coefficient \(D/(1-\xi)\).
Thus multiplication by their product is invertible in the reduced quotient, with unit determinant in the integral free quotient.
Evaluation of its inverse at zero gives one.
Over \(K_m\) the variable change identifies both quotients and preserves the degree bound, so the two inverse representatives agree after substitution.
The largest possible loss in the ordinary coefficients is \((q-1)/d_m\).
At every lower root the substituted \(V\) has positive valuation, including \(V=0\) at the identity.
This proves the unit assertion even at lower roots outside \(\Gamma_r\).
For \(q=1\) the inverse representative is one.

### The convergent case and integer coefficients

Convergence of the series forces \(N(k)\) to tend to infinity and makes \(1/m'_k\) summable on a tail.
The two tail choices are compatible since \((q_m-1)/d_m=O_p(p^{-m/2})\).
Every density lies in \([0,1/2]\).
An index with \(m'_k<s\) contributes \(3/m'_k\) to each difference \(\lambda_s-\lambda_j\) for \(1\le j\le m'_k\) and zero for the remaining \(j<s\).
This gives precisely three per index in (6), both when the levels repeat and when they jump.
All the correcting factors through level \(s\) together cost at most \(E\), and every later factor pair is a unit at that root.
When the count in (6) is positive the lower bound is greater than one even for \(p=2\).
When the count is zero the pairs through \(s\) are identically one.

For \(m\ge 2s\), \(p^s\) divides \(q_m\), so the entire pair evaluates to one on \(S_s\).
This proves stabilization with coefficients and evaluations in the indicated localization at level \(2s\).
The count in (6) tends to infinity with \(s\), uniformly controlling the values at every stage \(n\ge s\).
Together with stabilization on a finite set this gives uniform convergence of the zero extensions.
The cyclic sum uses all exponents in one residue class modulo \(p^n\), regardless of the polynomial degree.
Summing their coefficients preserves the lower valuation bound \(-n/2-E\), so the cyclic sum has valuation at least \(n/2-E\).
Each weighted sum is continuous in the supremum norm on families tending to zero, proving (7).

Monic reduction puts each coordinate of the stabilized value in \(\mathbb Z[1/p]\), and the integral basis puts it in \(\mathbb Z_p\).
Applying the same basis to \(b_\zeta/p^k\) when integral proves divisibility of the entire row.
For \(k\ge2k_0\) and \(s>m'_k\), (6) is at least \(3(k-k_0+1)-1/(p-1)-E\ge k\).
Thus every surviving row has first coordinate in \(\Gamma_{m'_k}\) and second labels in \(\Gamma_{2m'_k}\), also after translation by \(\omega\) once \(m'_k\ge1\).
The count is at most \(p^{3m'_k}\le N(k)\), and monotonicity gives finite counts at earlier precisions.
At the identity row the difference has coefficients one at \(1\) and minus one at \(\omega\).
Scaling by \(p^j\) kills all reductions through \(j\) and never increases any later count, retaining a nonzero family.

Compatible restrictions to the cyclic levels give exactly the character pairs \(h,l\in\mathbb Z_p\).
The difference contributes \(1-\omega^l=0\) for \(p\mid l\).
For a unit \(l\) the isometry \(\sigma_l\) fixes all integer coordinates and carries the sum with exponent \(h/l\) in (7) to the required sum before taking the difference.
For each fixed character, the pushforward of its fibre sums under each \(p^i\)-power map still has finite counts and coefficients in \(\mathbb Z_p\).
Its first moment vanishes by composition.
On a finite level containing its support modulo \(p^k\), division by the monic cyclotomic polynomial gives zero remainder modulo \(p^k\) by the power basis.
The quotient degree is less than \(p^{m-1}\) at level \(m\ge1\), giving constancy on \(\Gamma_1\)-cosets.
All precisions give exact constancy before cancellation of \(p^i\) in the induction from \(\Gamma_i\) to \(\Gamma_{i+1}\).
The only constant family with finite counts on \(\Gamma\) is zero, proving (2).

### The equivalent conditions and the growth rates

For abelian \(H\), the powers for \(r=0\) force integrality of each character value of the scaled generator, since arbitrary powers of a scalar of negative valuation are unbounded.
Every omitted coefficient has valuation at least \(k\), so the full Fourier value has valuation at least \(k\) for all \(k\).
Conversely each character on \(F^{r+1}\) restricted along a diagonal extends from \(F\) to \(H\).
Fourier vanishing then gives integral character values on all the generators and hence on the entire algebra.
Characters separate labels by extension from cyclic subgroups.
Summing against the inverse character value at a label gives that coefficient times the order of the finite dual, as in C592.
This bounds all products at once for each \(F,r,k\).

Eventual domination gives divergence for the actual counts under (1).
C597 (2) applies to the \(K\)-valued family on every abelian \(p\)-group and C601 (2) to the \(\mathbb Z_p\)-valued family on every locally finite \(p\)-group.
These algebraic assertions require no determinant assumption.
Fibre vanishing implies Fourier vanishing by regrouping and hence \(P^*\) in the abelian case, so either uniqueness conclusion excludes the normalized example.
The construction supplies that example whenever (1) fails.
For the two displayed rates the summands are comparable on the dyadic block \(2^i\le k<2^{i+1}\) to \(2^{-i}i^{-\alpha}\) with \(\alpha=1+\varepsilon\) and \(1\), respectively.
For a rational expression, lifting the modular inverse and using \(AF=I-pZ\) in the completion gives \(BF(AF)^{-1}C\).
Each contributing word has length at most \(k+1\) modulo \(p^k\), so C597 (7) forces divergence.
This contradicts Fourier vanishing for the constructed nonzero family.

### From unbounded products to a strict test

With \(N=H\) and \(t=1\), failure of \(P^*\) supplies exactly the finite subgroup, precision and collection of diagonal copies used after the first step of C603.
The distinct finite labels separate these copies even if the original first reduction vanishes.
Changing the lifts adds integral terms.
A uniform bound on the consecutive powers of the bimodule in C603 would bound all mixed products after taking the \(\mathbb Z_p\)-span, contrary to the chosen failure.
The finite \(p\)-group argument of C595 therefore gives the rational idempotent and consecutive lattices.
In descending block order \(p^k\gamma\) contributes below the current block or with coefficients divisible by \(p\) on returning to the first block, including a single block.
The other cosets give labels outside \(N_0\).
Thus the substituted restriction is lower triangular with diagonal one, while the unreduced row retains the exact right side \(\gamma\widehat w s^{-1}f\) of C603 (8).

Here every outside label in \(H^l\times J_0\) has a nonidentity component in the finite cyclic group \(J_0\) of order prime to \(p\).
Raising the label to the order of its \(H^l\) component gives a nontrivial element of order prime to \(p\) in its normal closure.
Its cyclic subgroup realizes the third alternative of C602, so no increasing orders or infinite-order elements are needed.
The composed embeddings copy the original input to nonempty sets of coordinates.
The initial average absorbs the extra copies of the row labels, and the enlarged average satisfies \(E'k'E_{\rm init}=E'k'\) for the left multipliers.
The final row satisfies \(zE'=z\) and \(zV^*=z\), retaining the right sides and killing the added constant part without commuting variables past group labels.
The disjoint coordinates give a nonzero rational row even for the empty list of outside labels.
In this specialization \(h_{n'}=1\), so an integral block lower triangular lift with identity diagonal has full rank and logarithm zero by restriction to a finite subgroup.
The row has positive rank, allowing a rational \(\epsilon>0\) after counting the finitely many terms.
This yields C603 (4)–(6) without any use of the other counts or a unit coefficient.

### Excluding every strict test under the simultaneous bounds

Local finiteness puts all labels of the proposed data together in \(E=F^r\times J\) for one finite \(F\) containing both lift supports.
Right cosets preserve the regular ranks and logarithm.
At precision \(k+1\), C601 (4) applies for every required word simultaneously since \(P^*\) supplies all numbers of coordinates.
Its twisted trace uses one factor of \(|F|\) per output and one for the mandatory coordinate, independently of the number of slots in a product.
Projection off the mandatory coordinate sums coefficients, and convolution in \(J\) uses only sums and products in the same bounded algebra.
Thus one full lattice is preserved by all elements of (10) and by their adjoints.

The substitution kills every generator on the right of the formal identity.
Its difference from the integral lift of \(\Delta_i b_k\) is \(-p\) times (10), and the adjoint difference has the corresponding property on that same lattice.
The integral group algebra preserves the lattice, as do the coefficients with denominators prime to \(p\).
Consequently (9) yields the two required congruences for \(A,B\) and \(A^*,B^*\) in lattice coordinates.
Taking an ordinary transpose in the lattice basis would have no such justification.

In the finite regular representation rational minors identify the ranks over both fields.
The image of \(W(y)\) lies in the kernel of \(P\), so \(j\le dt-f\) even if \(U,V\) are singular.
In an \(h\)-minor, terms with more than \(j\) columns from \(B\) vanish and every remaining difference column contributes a factor of \(p\).
The same reasoning applies separately to \(A^*\) since \(B^*\) has rank \(j\).
The Cauchy–Binet expansion therefore gives valuation at least \(2(h-j)_+\) for the sum of principal \(h\)-minors of \(A^*A\).
This is a signed characteristic coefficient, independent of the chosen basis.
In the group basis it is a positive integer equal to the product of the nonzero squared singular values, with empty product one when \(h=0\).
Its logarithm is \(2t\mathcal P_L(A)\), since the trace divides by \(t=|E|\) and sums over the matrix diagonal.
Thus \((h+f-dt)/t\le(h-j)_+/t\le\mathcal P_L(A)/\log p\), contradicting strictness for every permitted test.
This proves (3), including the zero family.

### Sources and limits

I checked Hungerford IV.3.9 and its proof in the retained printing, pp. 195–196, against the source unit.
I accept extension into \(\Gamma\) since \(p\)-th roots exist there and powers prime to \(p\) act bijectively.
I inspected Fresnel and de Mathan in the 1978 journal edition, pp. 229–236.
Lemma 1(a) gives the finite coefficient test with a degree restriction, Lemmas 2–3 give the coset counts and valuation estimates, and Lemma 5 and the proof of Theorem 1 use substitution by powers.
C606 sums the entire exponent class and proves its own correction and integer descent.
It uses no nilpotence conclusion.

For the Cauchy–Binet attribution I checked Lyons, arXiv v4, p. 7 following (2.1) and p. 11, (4.1).
Taking two lists of real vectors and expanding their exterior products in the ordered subset basis gives the sum of products of minors for the two matrices.
The identity is polynomial with integer coefficients, and the alternating expansion in C606 works directly over \(\mathbb Q_p\).
The singular product in C347 v6 is a comparison in the original orthonormal basis.
No sofic approximation or external determinant estimate enters the argument.

I compared the inspected project inputs with the supporting reviews below.
Restoring the original selectors and omitting later assessments in memory reproduced the reviewed candidate hashes for C597, C600, C601 and C603.
I found no unresolved mathematical dependency or source identification issue at the uses checked.
I did not re-audit all external proofs underlying these earlier results, assess novelty or review completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0606_v1.md#decision-initial) | The open decision of 2026-12-14T12:38 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0606_v1.md#statement) | All four conditions, both rates, normalization, scaling, the unrestricted equivalence (3) and exclusion from the rational ring. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0606_v1.md#argument) | Whole proof including (4)–(10), arbitrary convergent envelopes, Fourier and fibre sums, and both directions for strict tests. |
| [Finding](#finding) | [C597](../../claims/Yin_C_A0597_v1.md#decision-reviewed-sparse-fourier) | Algebraic uniqueness (2), cyclotomic bases, automorphisms, zeros (4), cyclic recovery and support (7) as in [R545](Yin_R_A0545_v1.md#finding). |
| [Finding](#finding) | [C601](../../claims/Yin_C_A0601_v1.md#word-maps-in-the-simultaneous-bounds) | Word maps (4) with inverted labels and the common lattice without a growth assumption as in [R549](Yin_R_A0549_v1.md#finding). |
| [Finding](#finding) | [C601 uniqueness](../../claims/Yin_C_A0601_v1.md#statement) | The algebraic implication (2) for the actual divergent counts. |
| [Finding](#finding) | [C603 tests](../../claims/Yin_C_A0603_v1.md#finite-tests-for-a-completed-element) | Data, formal identity (4), reduction (5) and strict inequality (6) with only finite counts. |
| [Finding](#finding) | [C603 existence](../../claims/Yin_C_A0603_v1.md#existence-of-a-strict-test-before-any-determinant-assumption) | From unbounded products through (8) and the final row in [R552](Yin_R_A0552_v1.md#finding), with \(N=H\) and \(t=1\) checked here. |
| [Finding](#finding) | [C600](../../claims/Yin_C_A0600_v1.md#the-simultaneous-bounds) | Full quantifiers in \(P^*\), mixed products and lift independence as in [R548](Yin_R_A0548_v1.md#finding). |
| [Finding](#finding) | [C592 sums](../../claims/Yin_C_A0592_v1.md#from-character-values-to-coefficient-sums) | Orthogonality with the finite dual order and monic division for powers of a character. |
| [Finding](#finding) | [C595](../../claims/Yin_C_A0595_v1.md#a-row-from-consecutive-powers) | Finite-group idempotent, unbounded powers and the basis order used for C603 (8). |
| [Finding](#finding) | [C602](../../claims/Yin_C_A0602_v1.md#keeping-the-annihilator-fixed) | The third alternative, fixed averages and identity diagonal blocks for the specialization of C603. |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) | Modular lift and geometric expansion in the completion alone. |
| [Finding](#finding) | [Hun74](../literature/Hun74/Yin_U003.md#proof-audit) | IV.3.9, pp. 195–196, extension of characters into the divisible group of roots. |
| [Finding](#finding) | [FM78](../../literature/pdf/FM78.pdf#page=6) | Theorem 1 and Lemmas 1–3 and 5, pp. 229–236, for the method, distributed zeros and coefficient estimates. |
| [Finding](#finding) | [C347 v6](../../claims/Yin_C_A0347_v6.md#the-singular-product-on-an-open-time-chain) | Comparison with its finite singular product calculation, including rank zero. |
| [Finding](#finding) | [Lyo03](../../literature/pdf/Lyo03--arxiv-v4.pdf#page=11) | arXiv v4, (4.1) in the finite real case and the name after (2.1) on p. 7, for the Cauchy–Binet identity expanded locally. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Regular sum trace, omission of zero and scope of the completed-element example. |

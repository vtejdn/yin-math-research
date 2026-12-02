---
author: Yin
---
# Independent review of single-coset kernel descent and cutoff obstructions

## Review context

Review performed at 2026-12-02T09:57 UTC for Yin by a separately assigned proof-review agent.
The fixed object is [C381 v1](../../claims/Yin_C_A0381_v1.md), with candidate decision dated 2026-12-02T09:46, inspected in the working copy based on commit d6317f3717d9d93f373ab7741526a8f5e2deeb4b.
Coverage is the complete statement, argument, input interfaces and scope calculations, including every positive consequence, countercheck and unresolved boundary.
The reviewer did not participate in proof development and read no development draft, strategy discussion or proof-generation dialogue.
After the first complete mathematical pass, an agent inventory displayed the author's frozen-file announcement listing only the fixed sections and unresolved scope.
It supplied no additional proof reasoning, author explanation or prior review finding and was not used as mathematical evidence.

A separately assigned read-only source checker inspected the precise Lin93 and Lin00 inputs and the finite-tracial affiliated foundation, without development context or any contribution to the consumer proof.
Its actual source scope is identified below.
The reviewing agent checked the complete local proof and matched those source interfaces, the accepted C373 subgroup inclusion and the cited comparison statements.
No repair of C381 or other mathematical material was supplied.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Statement](../../claims/Yin_C_A0381_v1.md#statement) | All three assertions, actual affiliated setting, the free-factor kernel hypothesis and finite-column cutoff scope. |
| [Whole finding](#whole-finding) | [Argument](../../claims/Yin_C_A0381_v1.md#argument) | Complete finite-word expectation proof, exact annihilation argument, single-coset normalization and two-coset norm obstruction. |
| [Whole finding](#whole-finding) | [Inputs and conventions](../../claims/Yin_C_A0381_v1.md#inputs-and-operator-conventions) | Actual free-group division closure, subgroup embeddings, closed affiliated operations, bounded cutoffs and canonical expectation. |
| [Whole finding](#whole-finding) | [Scope calculations](../../claims/Yin_C_A0381_v1.md#scope-and-limits) | All original equations, finite-coset counterexample, resolvent residual, matrix equation, cyclic remainder, trace-limit countercheck and retained gaps. |
| [Whole finding](#whole-finding) | [Free-group theorem](../literature/Lin93/Yin_U001.md#lin93-u001) | Actual D of F(a,b) inside its regular affiliated ring, through Theorem 1.3 and the direct Lemma 3.7 specialization; no theorem for the arbitrary K. |
| [Whole finding](#whole-finding) | [Affiliated and cutoff source](../literature/Lin00/Yin_U001.md#lin00-u001) | Only finite-tracial closed affiliated operations and the explicitly reconstructed common bounded left/right cutoffs. |
| [Whole finding](#whole-finding) | [Common denominators](../literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) | Correct noncommutative left and right order, polar-decomposition bounds and actual-unit denominators. |
| [Whole finding](#whole-finding) | [Accepted subgroup input](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Canonical subgroup affiliated inclusion and preservation/reflection of actual inverses only; no general tensor descent adopted. |
| [Whole finding](#whole-finding) | [Specific injection comparison](../../claims/Yin_C_A0373_v3.md#the-particular-injection-that-replaces-flatness-over-the-group-ring) | Exact finite-coset domain and balancing over D_H, used only to delimit applicability to the intermediate affiliated vector. |
| [Whole finding](#whole-finding) | [Free-product recovery comparison](../../claims/Yin_C_A0142_v1.md#statement) | Its required regularity of both vertex division closures, absent for the present arbitrary K. |
| [Whole finding](#whole-finding) | [Free ambient comparison](../../claims/Yin_C_A0169_v1.md#statement) | Its free ambient group hypothesis, not supplied by the present assumptions. |
| [Whole finding](#whole-finding) | [Rational-slice obstruction](../../ledger/Yin_L_A0080_v1.md#a-positive-rational-density-on-the-two-torus) | The broader normal positive slice counterexample only, not a counterexample to the canonical subgroup expectation in this Claim. |
| [Whole finding](#whole-finding) | [Original contract](../../tasks/Yin_T_A0003_v3.md#contract) | Preservation of the universal rationality question and its actual affiliated division closure; no completion finding. |

## Whole finding

The three assertions and all additional calculations in C381 are supported at their stated scopes.
No gap was found in the bounded expectation lemma, actual affiliated-unit normalization, two-coset cutoff obstruction or the subsequent counterchecks.
The proof establishes the single-left-\(K\)-coset case and the stated bounded algebraic special cases.
It does not establish the arbitrary-two-coset or arbitrary-\(B\) kernel-projection conclusion.

### Actual source and operator interfaces

The source checker visually inspected Lin93 Theorem 1.3, printed p. 562 / PDF p. 3, and Lemma 3.7, printed p. 567 / PDF p. 8, including the latter's argument.
They supply the actual \(D_H\subset U_H\) division ring for \(H=F(a,b)\).
The theorem's free normal subgroup can be the whole free group, and Lemma 3.7 gives the direct rank-two case.
This is not merely an abstract division-ring embedding, and it imports no assertion about \(D_K\).
The full Lin93 proof and all of its external foundations were not newly re-audited.

The Lin00 source unit's square-root common-cutoff construction was checked through its affiliated row and column polar decompositions.
The original preprint's common-fraction statement on p. 2 and bounded regularization on p. 6 were inspected by the source checker.
The explicit square-root formulas are the source unit's reconstruction, not a claim of literal transcription.
The general closed-affiliated-algebra foundation was checked against AP18 Theorem 7.2.8, printed pp. 105--106 / PDF pp. 111--112, through the source chain retained in Lin00 U004 and Miy26 U004.
It applies to finite tracial von Neumann algebras without a factor hypothesis.
Its full foundational proof, and the original Berberian and Dieudonne proofs, are retained accepted inputs rather than new audits.

For a finite affiliated row \(T=(f_1,\ldots,f_m)\), polar decomposition makes \((1+TT^*)^{-1/2}T\) a bounded contraction.
The strictly positive spectral function gives a bounded cutoff with zero kernel and dense range, and its reciprocal square root is its actual affiliated inverse.
Thus each \(qf_j\) is bounded for the common left cutoff.
The column version gives bounded \(f_jq\) for the common right cutoff with \(\sum f_j^*f_j\).
The orders are not interchanged, and no division or regularity property of \(D_K\) is required.

The accepted C373 inclusion is the canonical subgroup embedding in the regular representations.
Its copies on cosets preserve spectral supports and actual affiliated inverses, and the proof uses \(U_K,U_H\) as actual subrings of \(U_G\).
No equality \(D_G\cap U_H=D_H\), flatness over a group ring or larger finite-coset tensor injection is imported.
The relevant accepted interface and its existing R275 scope were checked.

Because \(K\) is torsion-free and \(t\ne1\), translation by \(t\) is a bilateral shift on each cyclic coset.
The circle spectral measure has no atom at one, so \(1-t\) and its adjoint have zero kernel.
The inverse \(r\) is the actual affiliated inverse and is a normal operator in the cyclic subalgebra.
All sums, products and inverse multiplications below are in the closed affiliated ring; equality with a bounded expression identifies a bounded representative and is not an implicit equality of unrestricted operator compositions.

### Bounded words and exact annihilation

Reduced free-product words give zero trace to alternating centered group-ring factors.
Bounded weak approximation, separate normality of multiplication against the trace and centering extend the same finite moment identity to \(N_K,N_H\).
This establishes freeness of the actual subalgebras, with the canonical trace.

For a finite word in \(N_K\) and \(\mathbb CH\), centering and merging adjacent same-factor terms reduce it to finitely many reduced centered words and an \(H\)-term.
All \(H\)-coefficients remain finite group-ring expressions.
A reduced word containing a centered \(K\)-factor is orthogonal to \(N_H\): pairing with a bounded \(H\)-element and merging the possible adjacent \(H\)-factor leaves alternating centered terms still containing a \(K\)-factor.
Their traces vanish.
Density in \(L^2(N_H)\) therefore gives the stated conditional expectation onto precisely the finite \(H\)-term.
This proves \(E_H(\mathcal B)\subset\mathbb CH\), not a claim about arbitrary rational closures.

The algebra \(\mathcal B\) is star closed, so \(a=E_H(y^*y)\) belongs to \(\mathbb CH\).
If \(ye=0\) with \(e\in N_H\), then \(y^*ye=0\), and right bimodularity gives \(ae=0\).
For \(a\ne0\), its inverse lies in the actual \(D_H\subset U_H\), making \(e=0\).
Thus a nonzero \(e\) forces \(a=0\).
Trace preservation and faithfulness then give \(y=0\).
Every expectation in this argument is applied to bounded elements.

Since \(D_H\) is a division ring, its only idempotents are zero and the unit.
The given kernel projection \(p\) consequently belongs to \(D_H\) exactly when it is zero or one.
The extra hypothesis \(p\in N_H\) is used essentially and is not inferred from the expression for \(x\).

### Single-coset normalization

For \(B=gB_0\), the actual product \(z=B_0r\) belongs to \(U_K\).
The left regularizer \(q=(1+zz^*)^{-1/2}\) belongs to \(N_K\), is an affiliated unit, and has bounded \(qz\) of norm at most one.
Thus \(qg^{-1}\) is an actual unit of \(U_G\), with inverse \(gq^{-1}\).
The formula
\[
 qg^{-1}x=qg^{-1}A-(qz)C
\]
uses only associative affiliated multiplication and has both terms in \(\mathcal B\).
Every group word appearing in \(g^{-1}A\) or \(C\) is a finite alternating product of \(K\)- and \(H\)-letters.
No rationality of the cutoff is needed.

The actual kernel projection gives \(xp=0\) and hence \(yp=0\).
If \(p\ne0\), the bounded coefficient lemma gives \(y=0\); multiplying by the actual inverse of \(qg^{-1}\) gives \(x=0\).
The kernel projection of zero is the identity.
This proves assertion 2, including \(B_0=0\), without assuming \(D_K\) regular or forcing finite coset support on an auxiliary affiliated element.

### The two-coset norm obstruction

The normal truncations \(r_n=re_n\), \(e_n=1_{[0,n]}(|r|)\), are bounded \(K\)-operators.
Their squared \(L^2\)-norms increase to the divergent circle integral of \(|1-z|^{-2}\).
For fixed \(q\in N_K\), expanding \(\|q(1+h)r_n\|_2^2\) gives the two asserted squared norms and two cross terms.
Cyclic trace rearrangement places all \(K\)-factors of each cross term together next to \(h\) or \(h^{-1}\).
Those group elements have trace zero and are in the free factor \(H\), so both cross terms vanish.

The subgroups \(K\) and \(h^{-1}Kh\) are freely independent by the reduced free-product normal form for \(h\ne1\).
The same bounded approximation extends this to their von Neumann algebras.
Consequently
\[
 \tau(h^{-1}q^*qh\,r_nr_n^*)=\tau(q^*q)\tau(r_nr_n^*),
\]
which verifies the second term in (7).
If \(q\ne0\), faithfulness makes its scalar coefficient strictly positive.

Boundedness of the affiliated product \(q(1+h)r\) would make its right truncations \(q(1+h)r_n\) uniformly bounded, hence uniformly \(L^2\)-bounded under the tracial state.
The positive divergent term contradicts this.
This proves the assertion for every fixed \(q\), not just for positive or injective cutoffs.
Applying it to each entry proves the fixed finite-column assertion without allowing cancellation between different rows.
No statement about cutoffs varying with \(n\), larger-ring left multipliers or general rational matrix operations follows.

The illustrative \(x=-(1+h)r\) is an actual unit.
Indeed nontrivial \(h\) in the free group has Haar cyclic spectrum and no atom at \(-1\), so \(1+h\) is an affiliated unit; \(r\) is already a unit.
Its kernel is zero.
This verifies the claimed failure of the normalization method without turning it into a counterexample to the desired kernel dichotomy.

### Original equations and finite-coset obstruction

For the full input, \(v=rCp\) gives \(dv=Cp\), while \(xp=0\) gives \(Bv=Ap\), all in \(U_G\).
The example \(A=C=1\), \(B=d\) satisfies \(x=0\), \(p=1\in N_H\), and \(v=r\), so it is an actual input meeting the hypotheses.

For each fixed nonzero bounded \(q\in N_H\), traciality and freeness give both identities in (11).
For the right-hand one, \(\tau(qq^*)=\tau(q^*q)\) is used.
The positive coefficient and divergent \(\|r_n\|_2^2\) exclude boundedness of \(qr\).
They also exclude boundedness of \(rq\), since normality of \(r\) gives \(r_nq=e_n(rq)\).

A finite expression \(r=\sum f_jg_j\) with \(f_j\in U_H\) has one common left cutoff in \(N_H\), independent of \(n\), making every \(qf_j\) bounded.
It would make \(qr\) a finite sum of bounded operators, contradicting the preceding result.
The common right cutoff with \(\sum f_j^*f_j\) gives the same contradiction for \(r=\sum g_jf_j\).
The proof covers arbitrary finite lists and needs no distinct-coset assumption.
It assigns no Fourier coefficients to the nonintegrable \(r\).

The specific C373 injection has the expressly stated algebraic finite-coset domain and balancing over \(D_H\).
This valid example places the intermediate \(v\) outside that domain.
It therefore blocks an automatic invocation of that particular map, without refuting the map or the conclusion about \(p\).

### Bounded resolvents and the unresolved matrix equation

For \(0<\rho<1\), the Neumann series makes \(r_\rho\) bounded in \(N_K\).
The algebraic identity
\[
 r_\rho(1-t)=1-(1-\rho)r_\rho t
\]
gives both formulas in (12), with \(B\) on the stated left side.
The circle multiplier \((1-\rho)z/(1-\rho z)\) has modulus at most one and tends to zero except at \(z=1\), a spectral null point.
It therefore converges strongly to zero.

Multiplying a fixed affiliated \(v\) on the right preserves convergence to zero in measure here: first choose a right projection of trace arbitrarily close to one on which \(v\) is bounded, and then use the bounded strong convergence on that part.
The finite trace converts the latter to convergence in measure, and the small complement accounts for the rest.
The additional bounded multiplier \(B\) causes no problem.
This is an approximate residual identity, not exact annihilation at any \(\rho<1\).
It supplies no uniform-integrability premise for passing Gram expectations to the limit.
The scalar sequence \(\varepsilon I\to0\) indeed has zero kernel at every positive \(\varepsilon\) and full kernel at the limit, so even norm convergence does not give the needed kernel-preservation conclusion.

For the two-coset matrix in (13), the common left regularizer gives bounded \(q,u_1,u_2\in N_K\).
The first row is exactly \(Ap-g_1v_1-g_2v_2=xp=0\).
The other two rows are \(qz_iCp-qv_i=0\).
Thus the equation is legitimate in affiliated column modules, and all matrix coefficients are in \(\mathcal B\).
Its bounded Gram matrix has expectation in \(M_3(\mathbb CH)\).
The unknown \(v_i\) are not known to belong to \(U_H\), much less to bounded \(N_H\).
Bimodularity therefore does not convert this column equation into the proposed kernel equation for the expected Gram matrix.
The proof correctly leaves that elimination unresolved.

### Cyclic remainders and two different coefficient limits

Every finite support of \(B\) meets finitely many left \(T\)-cosets \(uT\), and every finite support of \(C\) meets finitely many right cosets \(Tv\).
The orders of the coefficients in the two decompositions are correct.
For each Laurent polynomial, subtracting its value at one makes it divisible by \(1-Z\) in \(\mathbb C[Z,Z^{-1}]\).
Since \(t\) has infinite order, these are actual identities in its cyclic group algebra.

From \(B=Qd+B_0\) and \(C=dR+C_0\), direct multiplication in \(U_G\) gives
\[
 BrC=BR+Qd\,rC_0+B_0rC_0
      =BR+QC_0+B_0rC_0,
\]
where \(rd=dr=1\); equivalently expand \(BrC_0=(Qd+B_0)rC_0\).
Thus the displayed \(A'=A-BR-QC_0\) and finite sum in (14) have the correct signs and order.
If either residual coefficient vanishes, \(x\in\mathbb CG\subset\mathcal B\), and the bounded coefficient lemma proves the stated dichotomy under the given \(p\in N_H\) hypothesis.

The geometric series for \(r_\rho\) converges in operator norm and has trace one, since every nontrivial power of \(t\) has trace zero.
The normal truncations \(r_n\) also converge in measure to \(r\).
Away from the null point \(\theta=0\),
\[
 \frac1{1-e^{i\theta}}=\frac12+\frac{i}{2}\cot(\theta/2).
\]
Its absolute value and each cutoff are even in \(\theta\), while the imaginary part is odd.
Hence \(\tau(r_n)=\tau(e_n)/2\to1/2\), as claimed.
The singularity of \(|r|\) is of order \(1/|\theta|\), so \(r\notin L^1\).
The two limiting traces therefore exhibit failure of coefficient continuity under measure convergence, without assigning either value as a trace of \(r\).
They rule out that inference alone and do not rule out a separately proved faithful coefficient realization.

### Comparison boundaries and outcome

C142 assumes regular division closures for both vertex groups; the present data supply that for \(H\), not for the arbitrary \(K\).
C169 assumes a free ambient group; that is likewise not given.
The L80 counterexample concerns a more general normal positive slice with rational density.
It rules out an unrestricted automatic rationality principle for such slices, but is not used as a counterexample to the particular canonical subgroup expectation \(E_H\).
The proof of (2) is instead the direct bounded finite-word calculation checked above.

The actual statements have no extra \(D_K\)-regularity, intermediate finite-coset support or unproved coefficient-extraction premise.
All three positive assertions and all scope calculations are supported.
The arbitrary-\(B\), arbitrary-two-coset and larger affiliated-module descent questions remain unresolved, as stated.

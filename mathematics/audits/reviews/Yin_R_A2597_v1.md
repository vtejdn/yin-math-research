---
author: Yin
---
# The kernel of the skew part in weighted completions and torsion in the integral cokernel

## Finding

At 2026-12-30T21:56 UTC an isolated agent who took no part in developing the proof independently checked the entire statement and argument of C2616 v1.
The initial inputs were the fixed mathematics identified below, the original Task contract and the applicable rules.
The reviewer received no development discussion, author defense or prior findings.
The argument establishes all three assertions and the conditional application to infinite strings.

### Hypotheses at the selected index

For C2531 (3) only the trivial image is needed.
After augmentation the product of the nonzero singular values of an integral matrix is at least one, since its square is the sum of squares of the maximal nonvanishing minors, with empty product one.
In C2531 (8) the complement of the square's kernel reduces both factors, so ordinary determinants on that complement suffice.
The equal laws there follow from C2529 (1).
Summation gives \(\sum_{i=1}^h(k-m_i)\le 4k\log L/\log(1/c)\), where \(m_i\) is the nullity of the augmented \(A_i\).
These ranks decrease weakly, so a nonzero augmented \(A_j\) would force \(j\le M\).

Write \(d=-v_p(c)\ge1\).
In the original group \(P_i=A_i^*A_i=c^{-1}X_{i-1}\) has valuation at least \(d\) for \(1\le i\le j\).
For \(p=2\), \(Q_i=(I+T_i)(I+T_i)^*\) satisfies \(Q_i^2\equiv A_iP_iA_i^*\equiv0\bmod 2\).
Using \(X_i^2=P_iQ_i=Q_iP_i\) successively gives valuations at least \(1,4,10\) for \(X_i^2,X_i^4,X_i^8\) starting at \(i=1,2,3\), respectively.
Thus \(v_2(P_j^8)\ge18\) and division by \(4^8\) leaves at least two.
At odd primes \(8d\) suffices before division.
Neither argument uses trace vanishing or characters.
The resulting bound on \(a^8\), integrality of \(cP_j\) and the augmentation identity all pass from the support subgroup to its images by collecting coefficients.
Positivity of \(X\) is separately required in an image, so no extension of its quotient map to other levels is needed.

### Convergence and the two summands

The weighted supremum norms are submultiplicative by the ultrametric inequality, including for matrix products, and finite sums are dense by the decay condition.
I checked (3) in the displayed order of factors.
In particular \(4(b-U)=T^*T+TT^*-2T^2=N^*N\), and \(nb=an\) gives \((b-U)b^m=n^*a^m n\).
If \(R=\rho(b)>1\), commutation and \(x^2=ab\) give \(\rho(x)<R\) and then \(\rho(U)<R\).
The expanded recurrence bounds \(\|b^m\|_0\) by a constant times \(\lambda^m\) for some \(\lambda<R\), since the norm of the sum is at most the largest term.
This contradicts the definition of \(R\).
Consequently \(\rho(x)<1\) and \(\rho(2x+a)<1\).

Strict bounds below one for fixed finite powers of \(a\) and \(2x+a\) persist at a common positive weight by continuity.
For \(U=I-(2x+a)\), the integral binomial coefficients for all integer exponents bound the tails uniformly by the decaying powers of \(2x+a\).
At exponents \(p^r\) each fixed positive-degree coefficient tends to zero, also for \(p=2\).
The increments of \(D^m\) decay exponentially even with \(U^{-1-m}\), so the powers are Cauchy and their even subsequence yields \(E^2=E\).
Commutation, adjunction and \(nD^m\to0\) give \(E^*=E\) and \(NE=EN=0\).
On the complementary corner \(D^m(I-E)\to0\), so \((D-I)U=-n^2\) is invertible there, hence so is \(N\).
The same inverse identities hold in every weaker weight including zero.
This covers \(T=I\) as well, when \(E=I\) and the complement vanishes.

### Trace and projectives

Since \(b^{p^r}\to E\), augmentation gives \(I\) and odd primes preserve coefficient integrality.
For C2529 (1) the skew part's polar unitary exchanges \(T\) with \(-T^*\) on its support, where the real odd traces therefore vanish.
On the remaining contraction the integer odd traces converge and hence stabilize.
Pushing the resulting weighted interior measure through squaring gives zero polynomial moments, so the two interior branches agree by polynomial density away from zero.
Only the endpoint imbalance contributes to the difference of laws.
The moment of \((s^2/4)^m\) against \(\mu_+-\mu_-\) is exactly \(\mathrm t T\) for \(m\ge1\), with the summed trace.
These rational identities pass to the \(p\)-adic limit since \(a^m\to0\).
Equality \(\mathrm t T=k\) forces all of \(\mu_-\) to lie at zero and hence \(T=I\).
Cyclicity extends by continuity to rectangular products and identifies the traces of idempotents with isomorphic right module images.
Thus \([E]-[I_k]\) lies in the kernel of augmentation.
For \(T\ne I\) its trace \(\mathrm t T-k\) has infinite order in the additive group of \(\mathbb Q_p\).

### Injectivity and compatible residues

With \(X\) injective, a finite kernel vector over either field gives a nonzero integral one by finite rational rank.
On the reducing kernel of \(N\), the contraction \(T\) is selfadjoint with no endpoint mass, so its powers tend strongly to zero there.
Integrality forces eventual vanishing on that vector and hence \(Tv=0\).
Then \(cP_jv=cv\), impossible since the integral operator's powers would produce nonzero integral vectors tending to zero.
Tensoring left multiplication by \(N\) on free right modules with the left completion loses injectivity because \(NE=0\) and \(\varepsilon E=I\).

A normalized column \(w\) has nonzero finite reduction modulo \(p\).
Every label surviving modulo \(p^s\) satisfies \(\eta |g|<s+\log_p\|w\|_\eta\).
Multiplication by \(N\) adds at most one to the radius.
Compatibility of residues gives \(p[y_{s+1}]=[y_s]\), with \(p^s y_s=Nv_s\).
If \(y_1=Nz\) for a finite integral column \(z\), injectivity gives \(v_1=pz\), contradicting the nonzero reduction.
The successive orders are therefore exactly \(p^s\).
The group must be infinite since otherwise completion adds no columns.
For disjoint right translates of the first reduction the same cancellation forces every coefficient of a relation to vanish modulo \(p\).
This proves independence of the full Prüfer groups since every nonzero subgroup of their external direct sum contains an element of order \(p\).

For an infinite string with zero traces, the two eigenspaces at \(1,-1\) have equal trace dimension by C2529 (1) and split \(\ker X_i=\ker A_{i+1}\).
The nullities would double indefinitely unless all vanished.
Right cosets preserve injectivity on passage to the support subgroup.
This verifies the final application without asserting existence or resolving the determinant bounds in A0006.

The cited internal inputs suffice at the scopes below.
I found no missing substantive source in these uses and made no assessment of unrelated conclusions in the dependencies or of priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2616 statement](../../claims/Yin_C_A2616_v1.md#statement) | All hypotheses, images, primes, weights, three conclusions and infinite strings. |
| [Finding](#finding) | [C2616 argument](../../claims/Yin_C_A2616_v1.md#argument) | Whole proof including both corners, trace, projectives, flatness, compatible torsion and support bounds. |
| [Finding](#finding) | [C2531 statement](../../claims/Yin_C_A2531_v1.md#statement) | Integral strings, bound on the index and augmentation in (3). |
| [Finding](#finding) | [C2531 argument](../../claims/Yin_C_A2531_v1.md#argument) | Trivial image, divisibilities preceding (4), finite support argument and injectivity for infinite strings. |
| [Finding](#finding) | [C2529 statement](../../claims/Yin_C_A2529_v1.md#statement) | Integral single square and summed singular measures in (1). |
| [Finding](#finding) | [C2529 argument](../../claims/Yin_C_A2529_v1.md#argument) | Odd traces, endpoint atoms, equality on the complement and kernel splitting. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope with the original lower bounds only. |

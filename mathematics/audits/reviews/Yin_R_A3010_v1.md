---
author: Yin
---

# Recovery from odd powers below the critical length

## Finding

At 2027-01-02T03:52 UTC an isolated agent for Yin independently checked the entire statement and argument of C3016 v1.
The reviewer had no part in developing the proof and received the fixed claim, the A0006 v2 contract and the specified mathematical inputs from C3015, C3013 and C2964.
No prior findings, assessments, development discussion or author defenses were consulted.
The proof establishes all the stated conclusions with those inputs.

### Recovery and the logarithmic tests

The permitted \(m\) is at least \((2b+3h)^4\), so \(\mu>1\) for \(h=k+1\ge2\) and \(0\le D\le\sqrt m I\).
In C3015 (2) put \(N=p,\ q=p+1\) for \(p\ge1\).
The coefficient multiplying \(U_p\) is the constant term of \(A^pK\), equal to one, and the coefficient of \(\mathrm t D^{2p-1}\) in \(U_p\) is \((-1)^{p-1}\).
All earlier terms have integral coefficients, so both inversions require only integer operations.
The first \(l\) values with positive indices determine the numerator for every \(N\le l\) and every \(q\ge2\), with the denominator fixed by \(h,m,N,q\).
This includes \(N=l=0\), when the observation is \(h\).
Positivity in C3015 and \(b_0=h\) remove the sign and zero ambiguities of prime valuations.

The moment of order \(r\ge0\) of the pushed-forward weighted measure on \([0,m]\) is precisely \(\mathrm t D^{2r+1}\).
For instance, on rescaling to \([0,1]\), a continuous test function \(g\) is uniformly approximated by the polynomials \(\mathbb E g(H_n/n)\) for \(H_n\) binomial with parameters \(n,x\), by uniform continuity and variance at most \(1/(4n)\) for \(H_n/n\).
Thus the moments determine the finite measure.
Inverting the square map and dividing by \(x\) on \([\delta,\sqrt m]\) recovers the positive part as \(\delta\downarrow0\).
Subtracting its mass from the summed trace \(h\) recovers the atom at zero.
The one-column comparison of C3013 applies with the same markers and bounds.
Equivalently, the reconstructed \(U_j\) give every term of C3015 (4), including the choices above the critical length.
This transfers individual finiteness and uniform lower bounds with the original group or template restrictions, without asserting an exact uncorrected logarithm or deciding A0006.

### The fixed matrix

Taking the identity coefficient in \(J\) in the first factor sums the \(h\) diagonal traces.
A term of index \(p\) from the geometric series and degree \(r\) in \(xw\) has monomial \(x^{p+r}w^{r-p}\).
Independence of the new central factor forces \(r=p\) at the identity, including the constant \(h\) when \(p=0\).
The first realization has \(h\) blocks of size \(h\).
The next two geometric numerators in the nonconstant parts are \((h-1)xw\) and \(mxw\), as required.
For the last block, adding \(x(w^{-1}-ax)\) to its denominator gives \(1-cxw\), verifying the two-dimensional realization.
Writing \(T_i=(I-xE_i)^{-1}\), the off-diagonal contribution in a product is \(x^2R_1T_1C_1R_2T_2C_2\), in the required order.
The two extra coordinates raise the size to \(h^2+6\) and shift degree \(2p\) to power \(2p+1\), including the direct entry \(d=h\) at power one.

The summed absolute coefficient norm is submultiplicative and invariant under the group-ring adjoint.
Starting with \(\|X_B\|_{\ell^1}\le2b+3h\) and unit cost per group element bounds every displayed block independently of the exponents.
Restrict any finite-dimensional representation to \(V\).
The relators evaluate to identities, so C2964 (2) forces both generator images to be identities in each field characteristic.
Consequently \(1-v\) and \(1-v^{-1}\) both vanish, which removes every \(B\)-dependent term even for representations that do not preserve adjoints.

### Uniform precision

Put \(s=\mu-\epsilon\) and \(\Delta=\beta-\alpha-s(a-\alpha-\beta+\alpha\beta/a)\).
At \(a=1\) the margin \(\Delta\) is \(\epsilon(1-\alpha)(1-\beta)>0\).
Choose rational \(a>1\) with \(\Delta>0\), and an integer \(P>a/\Delta\).
For \(p\ge P\) the first coefficient ratio is \(p(\beta-\alpha)>a\).
For \(1\le j<N\le sp\) the recurrence in C3015, using the preceding ratio bound, leaves at least \(p\Delta-a>0\) after subtraction of \((j+1)a\) in the ratio calculation.
Here \(a-\alpha-\beta+\alpha\beta/a=(a-\alpha)(a-\beta)/a>0\).
Convolution with the nonnegative law of \(Y\) preserves the ratio through degree \(N\).
Shifting each summand of \(\Pr(S\le N-j)\) by \(j\) gives the conditional bound \(a^{-j}\) for \(0\le j\le N\), with zero tail beyond \(N\).
For \(p<P\) one can use \(C_1=a^{\lceil sP\rceil}\) in front of this bound since \(N\le sP\).

Expanding C3015 (5) gives the stated finite sum, also at spectral value zero.
The two inputs have identical probability weights and each normalized coefficient lies in \([0,h/\sqrt m]\).
The difference is therefore at most \(h C_1 a^{-l}/(\sqrt m(a-1))\), also for \(l=0\).
The choices are computable for rational \(\epsilon\), uniformly in the groups, markers, lengths and inputs.

### Source scope

The cited project statements and the coefficient argument supply the required hypotheses and formulas.
I found no missing substantive source for the new deductions.
This review takes the specified upstream results as given and checks their applications here, without re-auditing their full proofs or their external sources.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3016 statement](../../claims/Yin_C_A3016_v1.md#statement) | All hypotheses, recovery, realization, representations and precision quantifiers. |
| [Finding](#finding) | [C3016 argument](../../claims/Yin_C_A3016_v1.md#argument) | Entire proof and all new deductions. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Individual and uniform lower-bound questions and the limits of the reduction. |
| [Finding](#finding) | [C3015 integers](../../claims/Yin_C_A3015_v1.md#a-single-positive-integer) | Positivity, normalization and generating series (2). |
| [Finding](#finding) | [C3015 scales](../../claims/Yin_C_A3015_v1.md#the-scale-at-every-length) | Critical length and application of the logarithmic tests (4). |
| [Finding](#finding) | [C3015 conditional law](../../claims/Yin_C_A3015_v1.md#an-exact-conditional-expectation) | Numerical probability weights and expansion of (5). |
| [Finding](#finding) | [C3015 coefficient ratios](../../claims/Yin_C_A3015_v1.md#estimating-the-unused-length) | Recurrence, induction and convolution in the enlarged range. |
| [Finding](#finding) | [C3013 preparation](../../claims/Yin_C_A3013_v1.md#a-single-central-variable) | Prepared matrix, coefficient bound, admissible parameters and one-column transfer. |
| [Finding](#finding) | [C2964 presentation](../../claims/Yin_C_A2964_v1.md#a-single-presentation) | Rank inequality (2) on exact representations in every characteristic. |

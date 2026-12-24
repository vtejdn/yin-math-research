---
author: Yin
---

# Singular values of a free sum and its matrix on one factor

## Finding

At 2026-12-24T16:17 UTC an isolated agent working for Yin independently checked the full statement and proof of [C1704 v1](../../claims/Yin_C_A1704_v1.md#decision-initial) and the parts of [C1703 v1](../../claims/Yin_C_A1703_v1.md#decision-initial) they use.
The reviewer had no part in developing the proofs and read the proposal followed by its prerequisite, both through their initial decisions, without proposer discussion, defenses or prior findings.
The argument establishes all the stated conclusions.

**Lifting and compression.**
In the decomposition of C1703, left multiplication by \(G\) preserves the nonempty words ending in \(H\) and left multiplication by \(H\) acts on the representatives including the identity.
Thus the lower block acts only on the multiplicity space, and the full preimage of the subgroup space is \(\ker[c\ \ d]\otimes\ell^2(G)\).
Injectivity of \(T\) makes the corresponding matrix on any finite orthonormal family injective.
Its range projection has trace the number of columns by polar decomposition, hence at most \(n\).
Taking a basis therefore gives \(P=VV^*\) onto the full preimage, \(TPT^*=JMM^*J^*\) and the actual domain \(\operatorname{ran}M\) with closure of trace \(r\).

For \(D=TT^*+uI\), the compression of \(D^{-1}\) is bounded below by \((\|T\|^2+u)^{-1}I\).
The vector \(D^{-1}JS_u f\) has prescribed projection \(Jf\) and is orthogonal in the \(D\)-form to every allowed variation.
At zero the distance formula uses \(\overline{T^*((\operatorname{ran}J)^\perp)}^\perp=\operatorname{ran}P\), so no closed range assumption enters.
Testing fixed competitors gives decreasing form convergence to \(S\), and the penalty is at least \(u\|f\|^2\).
The differences \(S_u-S\) are positive and uniformly bounded for \(0<u\le1\), so their squares tend to zero in quadratic forms.
This proves strong convergence.
Inverting the lower bound and evaluating on identity vectors gives the resolvent trace inequality.

**The inverse-square endpoint.**
The polar isometry of a square injective group operator is unitary by finiteness of the trace.
Consequently the integral of \(x^{-1}\) against the spectral measure of \(TT^*\) at an identity vector is the squared norm of its inverse image under \(T\), infinite precisely when the vector lies outside \(\operatorname{ran}T\).
If \(r<n\), right translation invariance and failure of density force at least one such missing vector, while \(S\) has kernel of trace \(n-r\).
If \(r=n\), the domain identity and isometry in C1703 give equality coordinate by coordinate, including infinite values.
The example \(1-h\) in C1703 illustrates \(r=0\) since the two constant tails of a solution along each orbit meeting \(G\) must vanish.

**Counting.**
The scalar resolvent majorant is at least one through \(x=s\).
When \(r=n\), the law of \(S^{1/2}\) equals that of \(|M|\), and above \(\sqrt s\) the majorant is at most \(2s\).
For the lower bound, finite approximations of the multiplicity basis with sum of squared errors below \(1/16\) give the required restricted norm error by Cauchy–Schwarz.
On the small spectral space of \(M\), the projected lift retains at least \(\sqrt3/2-1/4>1/2\) of each norm after approximation.
The included \(p\) acts on the identity columns by \(J_rp\), so squaring and summing gives the lower trace estimate on the \(r\) input coordinates.
Rectangular traciality gives the upper estimate through \(QV_0pV_0^*Q\le\|V_0\|^2Q\).
One bounded \(V_0\) works at every scale and the empty input case is vacuous.

**Integration.**
For \(0<d<2\), the common factor \(\int_0^\infty v^{-d/2}(1+v)^{-1}\,dv\) is finite and positive.
Integrating the lower count gives \(2^{-d}\mathrm t|M|^{-d}\le C\mathrm t|T|^{-d}\), also at \(d=2\).
The logarithmic comparison has the stated direction because the upper endpoints cancel in the limit and the lower endpoints enter with minus signs.
Bounded spectra allow a common upper bound before monotone convergence at zero.
In the layer integral for \(a>0\), the square root changes the weight by \(2^a\) after rescaling, and the reverse shift by \(\log 2\) preserves comparability of the weights beyond \(2\log 2\).
The weight is integrable near zero even for \(a<1\).
Taking \(a=1\) and using bounded positive logarithmic parts gives the determinant assertion.

**Sources and scope.**
The proof uses the checked C1703 interfaces and ordinary Hilbert space, trace and integration facts.
I found no missing substantive source for these deductions.
The comparison with C1275 is outside the proof and was not independently checked.
This finding covers no broader Task conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1704_v1.md#statement) | All ranks in (1) and (2), extended inverse-square equality and the dense-domain conclusions in (3) and following it. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1704_v1.md#argument) | Full compression, counting and integration proof, including both endpoints of the rank range and the exponent two. |
| [Finding](#finding) | [C1703 initial decision](../../claims/Yin_C_A1703_v1.md#decision-initial) | Exact domain, isometric lift, range dimension, inverse columns and restricted finite approximations used in C1704. |
| [Finding](#finding) | [C1703 statement](../../claims/Yin_C_A1703_v1.md#statement) | Hypotheses, identities (1), approximation (2) and the meaning of the zero-column case. |
| [Finding](#finding) | [C1703 argument](../../claims/Yin_C_A1703_v1.md#argument) | Multiplicity decomposition, preimage, dimension, basis approximation, column test and zero-domain example. |

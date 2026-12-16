---
author: Yin
---

# Cyclic central replacements for finite normal subgroups

## Finding

At 2026-12-16T14:36 UTC I independently verified the full statement and proof of [C794 v1](../../claims/Yin_C_A0794_v1.md#decision-initial), Git blob `02b9ceb892f13f4b131c7f884fdb2c8599a4b83e`.
I was a separate agent with no role in developing the proof.
I formed and reported my initial findings from the statement, argument, relevant contract and necessary mathematical inputs before consulting assessments or prior reviews.
All three parts hold.
The result transfers a possible failure of the lattice and leaves [A0005](../../tasks/Yin_T_A0005_v1.md#contract) open.

### Order of the multiplier

Each finite subgroup downstairs lifts to one of \(k\) times its order.
Each finite subgroup upstairs has order dividing \(k\) times the order of its image, giving \(L=k\ell(Q)\).
The determinant character \(\lambda\) generates a cyclic group of order \(s\).
The stabilizing exponents form \(t\mathbb Z\), with \(t\mid s\).
On \(\operatorname{End}_D(\pi)\) the \(\lambda^i\)-eigenspace is precisely \(\operatorname{Hom}_K(\pi\otimes\lambda^i,\pi)\).
The \(b=s/t\) powers of a unitary \(S\) at exponent \(t\), starting with the identity, occupy distinct nonzero eigenspaces and exhaust this commutant.
The scalar identity for \(S^b\) allows at most \(b\) distinct eigenvalues of \(S\).
Conjugation by \(\pi(K)\) permutes the eigenvalues of \(S\) by all \(b\)-th roots of unity, so there are exactly \(b\), each with multiplicity \(d/b\).
Any \(D\)-equivariant projection on one eigenspace extends by zero to a polynomial in \(S\), hence is trivial there.
The degree of that irreducible \(D\)-representation therefore divides \(k/s\), giving \(dt\mid k\).

Each implementing unitary preserves the line of \(S\) because it preserves the determinant character.
Its action on that line defines \(\eta\) independently of the choice of implementing group element.
The character \(\det^t/\eta\) kills \(\pi(K)\) and takes the value \(z^{dt}\) on \(zI\).
Every implementer can thus be rescaled into its kernel while keeping \(T_1=I\).
The discrepancy in \(T_qT_r=c(q,r)\pi(n(q,r))T_{qr}\) is scalar by irreducibility, so the same character makes \(c(q,r)^{dt}=1\).
This works also for \(b=1\), including the trivial subgroup.

### Trace and lattice

Orthogonality of the distinct conjugates of \(p_\pi\) eliminates the terms outside \(G_\pi\) in the corner.
Since \(u_q\) commutes with the matrix algebra there, the matrix factor in its product with \(u_r\) is
\[
 T_r^{-1}T_q^{-1}\pi(n(q,r))=c(q,r)^{-1}T_{qr}^{-1}.
\]
Thus the inverse scalar gives the multiplier, and the independent coset spaces give the full tensor product.
The coefficient of the identity in \(p_\pi\) is \(d^2/k\), so each minimal matrix projection has trace \(d/k\).
The \(v_i\) identify the orbit with \(h_\pi\) rows and columns over the corner.
Cyclicity kills the off-diagonal terms and preserves each diagonal trace.
In particular the contributions to the trace of the unit sum to \(\sum_\pi h_\pi d_\pi^2/k=1\).

All Gram operators are positive and bounded since each entry of the original matrix is a finite linear combination of unitaries.
For \(B\) larger than all their norms, \((1-x/B)^j\) is bounded by one on their spectra and tends to the indicator of zero.
Integration against each vector spectral measure gives strong convergence to the kernel projection.
The traces in question are finite sums of vector functionals, so the polynomial trace identity yields (2), without a countability assumption.
Padding an arbitrary rectangular block adds only the extra columns to its nullity.
Zero blocks elsewhere have integral nullity, proving the reverse test in (3) with the exact weight \(d_\pi\).

### The extension and the class tests

Fix \(\pi,T\) violating (3).
Both proposed orders \(a\) are multiples of \(k\), since \(\ell(Q_\pi)\mid\ell(Q)\).
In the inclusion character of \(C_a\), multiplying section elements acts with the chosen \(\omega_\pi\), by the basis in C780.
This calculation uses only centrality and the finite character sum.
The cut Gram matrix with identity on the complement has kernel dimension \(\nu_{\omega_\pi}(T)/a\).
Multiplication by \(a\ell(Q_\pi)\) gives a noninteger, since multiplying an integer by \(d_\pi\ell(Q)/\ell(Q_\pi)\) would give an integer in (3) for this \(T\).
The first choice of \(a\) gives a divisor of \(L\) and the second gives \(L\).

Killing \(K\) costs at most \(k\) relators.
In C586 (7) the path of a relator closes at every right coset even for a nonnormal subgroup.
The representative paths and inverse cancellations still recover each generator after expanding and rewriting it from the base coset.
There are finitely many cosets, so finite generation and finite presentation pass as claimed.
Lifting the relators and adjoining the central generator of order dividing \(a\) gives a surjection onto \(E\) inducing an isomorphism modulo that generator.
Its restriction to the cyclic kernel already maps onto \(C_a\), so the surjection is injective.

A finite normal subgroup of maximum order contains every other one by the product argument.
After quotienting it out, an element of a finite normal subgroup of \(Q_\pi\) has finite order and only finitely many conjugates in \(Q\) by finite index.
For the group generated by that class the center has finite index \(j\) by intersection of centralizers.
As in C412, the determinant on the free module over the center's group ring has finite image, since the generators have finite order and the image is abelian.
It sends each central \(z\) to \(z^j\), making the finitely generated center torsion and hence finite.
The class thus generates a finite normal subgroup of \(Q\), necessarily trivial.

For torsion-free \(Q\), every \(Q_\pi\) is torsion-free and both orders equal \(k\).
The transfer and the inclusion of the central cyclic class give the equivalence of the two complex lattice assertions.
I checked the class implications in C793 and then compared the independent coverage in [R745](Yin_R_A0745_v1.md#finding).
For \(C=C_k\), including \(k=1\), C793 supplies both integral tests, using a single finitely generated group for a sequence of positive nullities tending to zero in case of failure.
That group can be taken finitely presented when required.
For amenable groups, passage to the quotient, the subgroup and the extension preserves amenability, and only the first integral test is invoked.
The assertions concern the indicated classes and do not remove the dimension weight on an individual group.

### Sources and scope

I checked the original statements and their applicability at the locators below.
I accept the representation, spectral and amenability inputs without a fresh full audit of their proofs.
Webb's text of 23 February 2016 applies to simple complex representations of the finite groups \(K,D\).
Its Clifford theorem supplies finite-group context only.
Kato's spectral theorem applies to the bounded self-adjoint operators on each Hilbert space here.
The results of the BHV draft of 23 February 2007 apply because our discrete groups are locally compact and all their subgroups are closed.
The Robinson references identify the known subgroup and finite conjugacy results proved here via C586 and C412.
I found no unresolved source dependency.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0794_v1.md#statement) | All three parts, including both orders, finiteness conditions and class quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0794_v1.md#argument) | Finite subgroup orders in both directions. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_A0794_v1.md#normalizing-the-projective-factors) | Commutant, degree divisibility and implementer character in (4)–(5). |
| [Finding](#finding) | [Blocks](../../claims/Yin_C_A0794_v1.md#matrix-blocks-and-the-regular-trace) | Involution, product, trace, spectral limit and both directions of (3). |
| [Finding](#finding) | [Extensions](../../claims/Yin_C_A0794_v1.md#cyclic-central-extensions) | Both cyclic groups, nullity, finite generation, presentations and maximal finite normal kernel. |
| [Finding](#finding) | [Classes](../../claims/Yin_C_A0794_v1.md#consequences-for-torsion-free-quotients) | Complex equivalence and scope of the two integral tests. |
| [Finding](#finding) | [Webb, Schur](../../literature/pdf/Web16--author.pdf#page=21) | Theorem 2.1.1, p. 14, for the simple modules and scalar commutant. |
| [Finding](#finding) | [Webb, degrees](../../literature/pdf/Web16--author.pdf#page=47) | Theorem 3.5.4, p. 40, on the simple complex representations of the determinant kernel. |
| [Finding](#finding) | [Webb, blocks](../../literature/pdf/Web16--author.pdf#page=49) | Theorem 3.6.2 and the matrix identification on pp. 42–43. |
| [Finding](#finding) | [Webb, Clifford](../../literature/pdf/Web16--author.pdf#page=86) | Theorem 5.3.2, p. 79, for comparison only. |
| [Finding](#finding) | [Kato](../../literature/pdf/Kat95.pdf#page=383) | 1995 reprint, VI §5.3, p. 360, and functional calculus on pp. 356–357 for the Gram operators. |
| [Finding](#finding) | [C780](../../claims/Yin_C_A0780_v1.md#passing-to-a-finite-central-character) | Basis, multiplier and normalized trace with any quotient. |
| [Finding](#finding) | [C586](../../claims/Yin_C_A0586_v1.md#the-subgroup-and-its-presentation) | Rewriting (7) on the finite coset set. |
| [Finding](#finding) | [Robinson, subgroups](../../literature/pdf/Rob96.pdf#page=181) | Second edition, 6.1.8, p. 164, and §6.1, Exercise 6, p. 166, on finite-index subgroups. |
| [Finding](#finding) | [C412](../../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | Finite-index center and determinant for the normal closure of a torsion element. |
| [Finding](#finding) | [Robinson, Dicman's lemma](../../literature/pdf/Rob96.pdf#page=459) | Second edition, 14.5.7, p. 442, applied to the finite conjugacy class. |
| [Finding](#finding) | [BHV08, exact sequences](../../literature/pdf/BHV08--draft-2007.pdf#page=457) | Proposition G.2.2(i)–(ii), p. 451, for discrete quotients and extensions. |
| [Finding](#finding) | [BHV08, subgroups](../../literature/pdf/BHV08--draft-2007.pdf#page=463) | Corollary G.3.4, p. 457, for the stabilizer quotient. |
| [Finding](#finding) | [C793](../../claims/Yin_C_A0793_v1.md#decision-reviewed-central-integral) | The two class tests for prescribed cyclic central kernel, with the finite presentation and amenability restrictions. |

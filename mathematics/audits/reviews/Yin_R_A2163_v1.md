---
author: Yin
---

# Independent review of dilation bounds from cyclic poles

## Finding

At 2026-12-28T13:17 UTC I checked the entire statement and argument in [C2198 v1, initial decision](../../claims/Yin_C_A2198_v1.md#decision-initial) for Yin.
I worked in a separate context, took no part in developing the proof and received the fixed proposal and its declared inputs without discussion of the proof or earlier findings.
The argument establishes the stated necessary conditions for all the indicated powers, polynomial products and primes.

### Jumps and the integral orbit

The transfer assertion of C2186 applies after one common scaling at any prime, since the finite rational relation uses only cyclic subgroups and singletons.
On an infinite intersection the substitutions insert zeros off the corresponding progression and exchange the two annuli exactly for a negative exponent.
The orientation therefore cancels the opposite terms even for transfer fractions with other poles.
Singletons give zero.
Passing to a common power turns the original cyclotomic denominators into powers of \(1-h_i\) up to Laurent numerators.
The binomial polynomial for a pole of order \(r\) has nonzero leading coefficient in degree \(r-1\), including order one.

For C1988 take \(X=d\) and use \(P\) or \(P^{-1}\) according as \(s/t\) is above or below one.
The group trace is a faithful normal tracial state, and factorization together with invertibility of \(d\) handles every nonzero polynomial.
If \(P u(d)\) had zero jumps for some nonzero \(u\in\mathbb Q[z]\), it and \(d\) would belong to \(\mathbb QG\) and be invertible in the affiliated algebra, contradicting the interchange estimate of C2171 v2.
After integral scaling, one nonzero product of the two \(n\)-th powers has coefficient norm at least \(\max(s,t)^{n^2}\) and at most exponential growth in \(n\).
Thus the minimum has positive maximum order.

After clearing the jump coefficients, \(s^n\) and \(t^n\) both clear every value in the same orbit by the two sides of the dilation identity.
Coprimality and finite differences give integral leading vectors.
For each maximal direction a rational dependence would strictly lower its order while increasing none, contradicting minimality.
Each finite set of vectors has the same rank over the rationals and the complex numbers.
The minor estimate of C2187 applies to these finite supports because the change to monic polynomials of successive degrees has determinant one.
Under a strict exponential deficit, the logarithm of the determinant bound has a negative quadratic term that dominates \(\log((N+1)!)\).

### Transport and spectral bounds

On each refined progression the old exponent is \((a/b)k+O(1)\) in the new exponent \(k\).
With \(q=r-1\), the sign of the jump and the affine change of exponent give \(\epsilon^{q+1}\delta^q\) on leading coefficients.
For the squared norm each residue modulo \(e\) contributes \(2\log(T)/e+O(1)\) to the harmonic sum.
Lower degrees vanish in the normalized limit.
On the common cutoff the absolute weights in (9) differ after scaling by \(O(|k|^{-q-3/2})\), giving a square summable error on multiplication by the old values.
The unmatched outer intervals have bounded harmonic sum and only finitely many inner positions matter.
The factors \(\operatorname{sign}(k)^q\) then give precisely the additional \(\epsilon^q\) for the matrix in (4).
Right translation has slope one on every occupied coset.

The intermediate right convolutions keep the original directions and cannot raise a lower degree.
Consequently (8) and (10) can be composed in the specified order, also on the indicated subsets for the single input \(z\).
For each fixed iterate the cutoff limit comes first.
The finitely many initial factors \(z^j\) then cost a constant independent of the iterate, so (7) and the bounded-operator spectral radius formula imply both product bounds.
For (6) the proof iterates the comparison for \(z^m\) and takes linear combinations to obtain \(F(L(d^m)/t^m)\).
It requires no multiplicativity of compression.
Using (7) for \(F(z^m)\) and rescaling monic polynomials yields the claimed Chebyshev bound, and the right action gives the corresponding bound with \(s^m\).
An acyclic finite transition graph would make the nonnegative matrix nilpotent.

### One direction and reduction

For \(P=(1-g)^{-1}B\) the sign character twists the regular action unitarily on each right coset of \(K\), and \(M(d^m)\) is the scalar \(\|c_m\|_1\).
Labels with a common output direction form a left coset \(uK\).
Off \(K\) a lone translate cannot cancel the nonzero jump.
When all surviving ratios have modulus one, a common power is normalized up to inversion.
If no outside labels occurred, \(2-g^k-g^{-k}\) would commute with \(d^m\), clear the pole and give the same forbidden interchange with ratio \(s^m/t^m\).
This proves the extra two units of coefficient norm, including the stated bound of \(66\).

For every allowed \(N\), lifting the jump vectors from \(H\backslash G\) to \(N\backslash G\) repeats each coordinate \(k\) times and preserves the maximum in (7).
The stabilizer in \(V\) of each \(Ny\) is \(N\), and the sign is trivial there.
The comparison therefore uses copies of the regular action of \(V/N\), with the same bound after untwisting.
If \(K\) were virtually cyclic, the finite index of \(H\) would force equal absolute exponents by conjugacy of the powers and give a finite quotient with Chebyshev constant zero.

For (3) the primitive jump has a component nonzero modulo \(p\) on a regular \(K/H\)-orbit.
The domain hypothesis allows cancellation modulo \(p\) there at each successive division by \(p\), since the same component stays primitive at \(p\).
The multiplier for \(K\) has product divisible by the full \(p\)-part of \(t\) by coprimality, and the outside multipliers have zero product.
The signs are constant on the cosets used to project these multipliers.
This gives divisibility on \(xH\), the correct side for right division by \(1-g\).
In the expansion of \(A d A^{-1}B\), grouping \(d\) on \(xH\) permits this cancellation inside each conjugated cyclic field before summing.
All the terms are integral at \(p\), so uniqueness in C2186 identifies the result with the zero reduction of \((t/s)Bd\).
Left multiplication by \(1-g\) has trivial kernel on finite support, and primitivity of \(d,B\) ensures both nonzero factors.

### Scope of the evidence

The four project references supply the stated interfaces, including the previous global bound in C2187.
I treated the spectral radius formula for bounded operators as standard background.
I checked the cited uses without a separate external source audit or a fresh review of the proofs underlying those inputs.
This finding covers neither existence of a pair satisfying the hypotheses nor completion of the surrounding Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2198_v1.md#statement) | All hypotheses and conclusions (1)–(6), including the subset, coset, quotient and prime assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2198_v1.md#argument) | Whole proof, from jump invariance and minimization through the two norm comparisons and the modular zero product. |
| [Finding](#finding) | [C2186](../../claims/Yin_C_A2186_v1.md#decision-reviewed-prime-reduction) | Rational transfers on cyclic cosets and uniqueness after reduction of a polynomial value. |
| [Finding](#finding) | [C1988](../../claims/Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) | Invertibility of the linear factors for either direction of dilation. |
| [Finding](#finding) | [C2171 v2](../../claims/Yin_C_A2171_v2.md#decision-reviewed-automorphism-cofactor) | Scalar integral interchange estimate in part 5. |
| [Finding](#finding) | [C2187](../../claims/Yin_C_A2187_v1.md#decision-reviewed-spectral-rectangles) | Integer minor estimate (8) and comparison with the earlier one-sided bound. |

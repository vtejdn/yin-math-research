---
author: Yin
---

# Independent review of the simultaneous trace congruences and rank comparison in C2208

## Finding

On 2026-12-28T14:56 UTC I reviewed the [initial proposal](../../claims/Yin_C_A2208_v1.md#decision-initial) for Yin as an isolated agent who had no part in developing the proof.
I read the fixed statement and argument and the needed input statements without prior findings, development discussion or author defenses.
I find the whole argument valid at the declared input interfaces.

The first marking in [C2179](../../claims/Yin_C_A2179_v1.md#statement) supplies the finite generating set and the positive injective Gram matrix at the chosen prime.
Adjoining finitely many free abelian directions preserves the order restriction on torsion.
The common multiplier is bounded above and bounded away from zero, so the first block retains its divergent negative logarithmic integral under either trace normalization.
Its law is absolutely continuous since the spectral value of the input is almost surely positive and at least one independent factor has a density.
The scalar block has positive trace weight.
Its conditional intervals start at zero and reach arbitrarily close to \(R\) with positive probability, giving equivalence to Lebesgue measure on the entire interval, including the range needed for the first block.

Multiplying on the right by \(u_h^*\) before the normal subgroup expectation removes the matrix permutation in the chosen coefficient.
Ultraweak closure therefore puts each coefficient in the abelian functional calculus, while finite group support gives finitely many such coefficients and preserves integrality.
The all-scalar diagonal entry of each is a finite Fourier sum invariant under every separate \(y_i\) inversion.
For almost every choice of the other phases this gives a polynomial in the scalar values on a full-dimensional box.
Any two such boxes have interior overlap, and independence gives a countable choice exhausting the open cube up to null sets.
Consequently one polynomial works for the whole joint law, with uniqueness also giving faithfulness.

For a maximal total degree monomial the required \(y_i\) exponents use the entire degree, and the prescribed extreme \(w_i\) and \(v_{ij1}\) exponents each have coefficient one.
Successive subtraction recovers integral coefficients even when some exponents vanish.
With \(r\) active variables the same argument leaves an identity on the inactive factors and gives \((2s)^r\) distinct group coefficients on a proportion \(((d-k)/d)^r\) of the matrix diagonal.
Since the coefficient is a nonzero integer, the normalized squared norm is at least \((2s(d-k)/d)^r>K\) by the choice of \(s\) and \(K>1\).
Different \(h\) have disjoint group support, and norm one in the integral group part forces a single signed term.
In particular the small elements cannot generate \(X_1\).

A repeated based walk has as many distinct rotations as its primitive length \(m\).
For \(m\mid qn\) with \(m\nmid n\), this factor alone supplies \(q^{1+v_q(n)}\).
For \(m\mid n\) the binomial lifting of \(c^q\equiv c\bmod q\) supplies the remaining power after multiplication by \(m\).
Only at \(q=p\) can the return indicator change, and then \(v_p(m)=v_p(n)\).
The free relabeling of nonempty returning words without constant terms gives \(p\mid f_n\), and the abelian trace gives \(p^{1+v_p(n)}\mid f_{pn}-f_n\).
Thus both terms in the difference of \(f_n^{b+1}c_n\) have valuation at least \(b+1+v_p(n)\), sufficient even after division by \(p^b\).
At other primes division is by a unit.

For walks over the crossed product, a nonidentity \(H\)-component stays nonidentity under positive powers.
When it is the identity, the product moments satisfy the same congruences in the repetition number, including zero variable exponents through \(b_0=1\).
Traciality makes the rotation count applicable with the normalized inner and summed outer traces.
Pairing divisors differing by a prime at its top exponent gives integral Euler exponents, and formal logarithm and inversion give both signs in (4).

On the finite coset basis a diagonal contribution survives the kernel group trace only for \(h=1\).
The permutation-invariant product law then cancels the coset multiplicity against the divisor \([H:H_0]\).
The Gram matrices have a common finite norm bound over each compact parameter box, so the bounded powers used for their kernel projections justify averaging rectangular ranks.
The coefficient matrices over \(\mathbb C H_0\) are polynomial in commuting scalars as required by [C1025](../../claims/Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group).
The rational sublevels below the supremum cover every rank drop and each is null on the real slice.
Hence both absolutely continuous laws give the same average even though their supports differ.
Projection onto \(H\) leaves a torsion-free kernel in the comparison group.
For trivial \(H\) ordinary generic rank suffices.
For infinite cyclic \(H\) the finite height restrictions are finite Laurent matrices over \(\mathbb Z^l\) with complex coefficients, so their kernel dimensions are integers by the minor test almost everywhere on the torus.
The integer differences converge to the full nullity by [C136](../../claims/Yin_C_A0136_v1.md#statement), which applies to this countable semidirect product with finite height support.

The cited project statements supply the required inputs, and [C2207](../../claims/Yin_C_A2207_v1.md#statement) serves only as motivation.
I checked the congruence-to-Euler-product implication directly by the given divisor calculation.
External attribution, including for that familiar implication, and the proofs of the input Claims were outside this review.
The rank comparison retains ambient torsion in the original group.
It gives no transfer of the divergent logarithm to the torsion-free comparison group and no Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2208 statement](../../claims/Yin_C_A2208_v1.md#statement) | All quantifiers, (1)–(5), integral and complex intersections, norm bound, unitaries and integer rank cases. |
| [Finding](#finding) | [C2208 argument](../../claims/Yin_C_A2208_v1.md#argument) | Whole proof from the block construction through the cyclic quotient case, including trace normalizations. |
| [Finding](#finding) | [C2208 initial decision](../../claims/Yin_C_A2208_v1.md#decision-initial) | Fixed proposal and selection of inputs. |
| [Finding](#finding) | [C2179](../../claims/Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | First marking, torsion, positivity, injectivity and divergent logarithm. |
| [Finding](#finding) | [C1025](../../claims/Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Polynomial rank sublevels over the permutation kernel. |
| [Finding](#finding) | [C136](../../claims/Yin_C_A0136_v1.md#decision-interval-increments) | Convergence of interval increments for the cyclic quotient. |
| [Finding](#finding) | [C2207](../../claims/Yin_C_A2207_v1.md#decision-reviewed-positive-powers) | Motivating power trace tests only. |

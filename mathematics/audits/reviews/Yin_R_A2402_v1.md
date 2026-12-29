---
author: Yin
---

# Independent review of joint laws on intervals and circles

## Finding

At 2026-12-29T19:53 UTC I found the full [C2426 v1 proposal](../../claims/Yin_C_A2426_v1.md#decision-initial) valid as an isolated reviewer for Yin.
I had no role in developing the argument and received the fixed proposal and its necessary inputs without development discussion or prior findings on the proposal.
This review covers all three parts and the applications of the stated inputs.
It accepts the cited results at the interfaces checked below and does not audit their full proofs or assess Task completion.

**Power traces.**
With trace \(\mathrm t/k\), [C1511 (1)](../../claims/Yin_C_A1511_v1.md#statement) applies to bounded commuting inputs and the specified bounded integral inverses.
The [first moment calculation](../../claims/Yin_C_A0927_v1.md#matrices-and-bounded-traces) uses just the Brown law and boundedness of the substitution here.
Multiplication by \(k\) and the two terms in each \(C_j\), including at the endpoints, give (5).
For the single circle without an inverse, reflection of the whole direction suffices since the reflected moments are real integers.
The companion matrices commute on separate auxiliary factors and their partial traces multiply, so one fixed integral matrix works for every positive multiple of a direction.
Only finitely many nonidentity labels can contribute exceptional primes through constant walks.
The [cyclic count](../../claims/Yin_C_A2208_v1.md#prime-powers-for-the-two-blocks) thus gives (6) direction by direction.
Without torsion it permits removal of a factor \(p\) from \(a\) whenever \(p^{v_p(a)}>2D\), exactly the reduction to \(\gcd(a,M)\).

**Circle measures.**
For each fixed \(j\) and \(\epsilon>0\), the square mean bound gives density zero to the shifts \(a\) with \(|\widehat\beta(j+a)|\ge\epsilon\).
The bounded gaps of the atomic returns therefore suffice to prove integrality separately for both parts.
An atomic return of error less than one is an exact period.
In the weak closure for the atomless part, separate weak continuity gives integer inner products even between two limit points.
If the Fourier support is infinite, bounded integer pairings with \(1\) yield a nonzero point in the tail intersection.
The least positive squared norm there exists by discreteness.
Infinitely many nonzero moments of \(v\,d\beta\) would give a nonzero weak limit of translates of this minimizing \(v\) in the same intersection.
Equality of norms forces strong convergence and integer squared distances force eventual equality, contradicting atomlessness.
Finite Fourier support makes \(v\,d\beta\) absolutely continuous, whereas testing the tail limit against vectors on the absolutely continuous part gives zero there by Fourier decay.
This contradicts \(v\ne0\).
One recurrent prime residue then suffices for each fixed nonzero moment, and periodicity extends the resulting atomic identity to every residue.
The remaining atomless measure is Haar times its mass.
Only finitely many directions are needed simultaneously for the subsequent unit invariance, and the Chinese remainder argument excludes all exceptional primes.
In the torsion-free case the atomic period extends the additional period \(M\) from positive indices to all indices.

**Reconstruction and logarithms.**
Off \(E_v\) the character pushforward of any integrable density is absolutely continuous, which proves (7) there.
Factorial powers converge to one on \(E_v\).
Iteration with earlier indicators preserves integer moments and decreasing intersections give integer stratum masses.
The [primitive basis extension](../../claims/Yin_C_A0692_v1.md#a-subspace-and-its-quotient) applies since taking a positive power cannot turn a nontorsion value into torsion.
Countability, finite mass and the finite lists of basis values give finitely many pairs.
Their Haar laws reproduce every moment, and almost surely the free coordinates impose no further torsion relations.
This identifies the weights uniquely and transfers both symmetries.

The maximal nonzero minor remains nonzero under all cyclotomic automorphisms, with constant multiplicity on the orbit.
The reduction modulo \(p\nmid m\) uses square-freeness of \(x^m-1\) to justify all unit powers.
The product of conjugates is integral, and successive circle means bound its logarithmic integral below by the logarithm of a nonzero integer in absolute value.
Upper bounds on each factor control the separate negative parts.
The exterior power estimate includes rank zero with empty product one and also works on point translates.
After division by \(2^s\), [C1511 (2)](../../claims/Yin_C_A1511_v1.md#statement) gives the rank inequality and, under rank equality, the omitted-zero bound.
For square outputs, (1) of that input gives the full logarithm even when a positive-weight translate has identically zero determinant.

**Projections and ranks.**
For the normal tuple the mixed moments determine the joint spectral measure, and each unitary has integral inverse given by its adjoint.
Faithfulness gives an integrable density for each spectral vector pairing, so (7) proves the asserted weak operator limit in (8).
Each group coefficient is an integer limit and square summability forces finite support.
Primitivity makes each excluded intersection of rational spans proper and each strict inclusion increase rank.
Thus character averaging followed by descending subtraction isolates the exact pair counts, including the zero lattice.
Sign multiplicities give \(2^s\) on a full orbit even at coincident lifts.
Polynomial kernel projections are sums of the resulting orbit projections.

I checked [Ope26g, Corollary 1.2(i), p. 3](../../literature/pdf/Ope26g.pdf#page=3) and [its source unit](../literature/Ope26g/Yin_U001.md#ope26g-u001).
It applies to these algebraic matrix idempotents with the summed trace for torsion-free \(G\).
I accept that theorem as input and did not review the support proof or read R308.
An orbit of size \(l\) has trace \(l w/2^s\), and \(l\) divides \(2^s\).
The regularized generalized inverse has rational entries almost everywhere on each translate since the first nonzero coefficients have fixed orders there and the pointwise limit is finite.
Generic ranks therefore sum with integer orbit traces.

For (4) the last paragraph requires genuine square affiliated inverses.
Every positive-weight translate inherits almost everywhere invertibility at each required step.
Its monomial letters generate the free abelian coordinate group by the unimodular basis change, including the trivial group for a point.
The product trace and fiberwise inverse calculation match [C1746](../../claims/Yin_C_A1746_v1.md#statement).
Signs preserve the output laws, so ranks again sum with integer orbit traces.
The finitely many \(M\)-th root choices preserve the stated computability, and the total trace \(k\) bounds the sum by \(k\) times the largest tail constant with the least exponent.

**Attribution.**
I checked [Rud59, pp. 204–205](../../literature/pdf/Rud59.pdf#page=11) for the coset-ring comparison and Helson attribution and [Tao09, Exercise 12](../literature/Tao09/readme.md) for Fourier decay.
The proof supplies its own circle argument and the integrable-density approximation.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2426_v1.md#statement) | All three parts, including the single-circle exception, rank and logarithm conditions, and the two inverse conventions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2426_v1.md#argument) | Whole proof from integer directional moments through the independent free letters and uniform estimate, with the input and source limits above. |

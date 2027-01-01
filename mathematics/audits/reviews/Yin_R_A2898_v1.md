---
author: Yin
---

# Independent review of the length-six bound and the two remaining markings

## Finding

At 2027-01-01T11:31 UTC an isolated agent for Yin independently checked the entire [statement](../../claims/Yin_C_A2908_v1.md#statement) and [argument](../../claims/Yin_C_A2908_v1.md#argument) of C2908 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the indicated mathematical inputs without earlier findings, development discussion or author defenses.
The proof supports all the stated conclusions, including the two exclusions under positivity with both signs negative regardless of the shortest relation.
The review takes the specified upstream results as inputs and checks their applicability, including the parts of their proofs used under weaker hypotheses here.

### The alternatives at length seven

Right cosets give copies of the regular operator of \(K\), with the identity vector in the copy for \(K\) itself.
Thus both positivity and the probability spectral law pass to \(K\).
[C2906](../../claims/Yin_C_A2906_v1.md#positivity) gives the bound seven without injectivity and rules out any relation through five if the first negative length is seven.
The [eleven rows](../../claims/Yin_C_A2907_v1.md#the-eleven-rows) precede the nonamenability restriction in C2907.
The generator of odd multiplicity has negative sign, and the changes of marking preserve positivity.

In the first six rows the two relations force commutation of \(x_0,x_1\) and give \(\langle x_1,x_2\rangle=\langle x_0,x_1\rangle\) since \(t=\pm1\).
The action polynomial has nonzero values at both signs, excluding rank one and excluding any nonzero fixed vector in the torsion-free subgroup.
The latter excludes every nontrivial power of \(a\) from that subgroup.
The resulting free abelian basis and cyclic complement justify the proposed matrices even in the presence of additional relations.
The three rotated diagonal involutions have product \(I\), so either sign of each exponent gives the required action.
Tensoring and taking left Følner averages is valid for this abelian-by-cyclic group.
The diagonal contribution at \((2,2,1)\) is \(13\) and the off-diagonal contribution is \(-16\).

For each central quotient the [average exponent](../../claims/Yin_C_A2900_v1.md#truncating-by-the-sum-of-lengths) is additive because the left action permutes the representatives.
Over a finite subgroup of size \(m\), an element of its kernel has \(m\)-th power in the central cyclic group and exponent zero, hence is trivial by torsion-freeness of \(K\).
This gives cyclic finite subgroups in both quotients.
The power equations give the exact orders since a lift in the central subgroup would require an integral solution of \(3k=1\), \(5k=1\) or \(2k=1\), and a square of the fourth root there would require \(2k=\pm1\).
For a central character, the [section and Fourier transform](../../claims/Yin_C_A2873_v1.md#the-central-parameter-and-the-sign-on-the-cube-root) apply to any infinite central generator.
A negative value on a finite vector would persist on an interval, so the two individual characters used here are legitimate.

In the next four rows \(u,v\) of order three generate an infinite quotient since a finite cyclic one cannot contain \(vu^{-1}\) of order four.
I checked the [short alternating cases](../../claims/Yin_C_A2904_v1.md#short-alternating-relations) with infinitude replacing nonamenability.
In the cubic product case opposite orientations contradict order four directly.
Equal orientations give commuting generators of order four for a subgroup of index at most three, forcing finiteness.
In the braid case an infinite central cyclic subgroup of finite index would give a nonzero average exponent on the quotient itself, impossible on two torsion generators.
This use requires only additivity.
The other cases give finiteness or a contradiction outright.

The [fourth-step argument](../../claims/Yin_C_A2904_v1.md#coincidences-at-the-fourth-step) uses infinitude to exclude sixteen pairs and cyclic finite subgroups to exclude period four.
One period-two class is forced, a second is optional, and at most one period-eight class contributes.
Thus the edge count is \(2,4,10\) or \(12\).
At character \(-1\), either choice of the central fourth power yields \(U^4=-I\).
In the [compression of C2907](../../claims/Yin_C_A2907_v1.md#the-form-on-one-part-of-the-graph), \(H^2=2I\) gives the inverse \((4I-H)/14\), and \(VP=-P\) gives \(3PHP=9PQP-3P\).
The signed form vanishes on the stated vector since \(30-36+6=0\).
Positivity then forces cancellation in pairs at distance four, as there are at most three paths there and each contributes a sign.
The 24 paths yield twelve cycles at the vertex and eight per edge, a contradiction independent of lengths in \(K\).

### The quotient with two fifth roots

For \(p=u,ud\) and their inverses, \(du=v^{-1}\) and conjugation by \(d\) give the required orders of \(p,dp,dp^{-1}\).
Normalization by \(d\) would make the group finite cyclic and \((dp)^5=d\), impossible.
This verifies the four distinct neighbors and the distinct conjugates \(d_i\).
The product of two distinct involutions has infinite order since otherwise the generated finite group would be cyclic.

I checked the reductions in (2)–(4) cyclically.
In \(d_0d_s d_0=d_t\) the ratios \(2,-1\) recursively express all five conjugates by odd words in two involutions, and ratio \(3\) becomes \(2\) by interchanging \(s,t\).
Their product cannot be trivial because a reduced odd word is conjugate to an involution.
For three factors, opposite exponents leave an involution equal to a power of \(p\).
Repeated \(x\) with a different third exponent forces normalization, while a common \(x=\pm2\) makes \(d_0d_x\) conjugate to \(dp^{-3x}\) of order five.
For four factors, opposite adjacent exponents give a product of two distinct involutions equal to a power of \(p\), and adjacent equal units reduce by (4) to three factors or one.
With total absolute length at most six, the remaining absolute lengths must alternate \(1,2\).
Mixed signs in \(ABA^\epsilon B^\eta\) force inversion by an order-five element, and two negative signs give commuting order-five subgroups in a finite cyclic group.
With two positive signs, the negative double step gives a conjugate of \(d_1d_{-1}\) equal to \(p^2\).
The positive double step makes \(d\) invert \((dp)^3\), forcing finiteness.

Closing the coset path by \(d^\kappa\) on the right translates the entire path and preserves simplicity.
In the resulting identity a sign change without \(d\) cancels two steps even across the closing gap.
Changing \(u\) to \(ud\) toggles exactly the equal-sign gaps, giving \(c\le r\le(n+c)/2\) for the smaller count.
A block of five leaves just \(d\) or a single letter up to conjugacy.
For \(r=6\) full alternation gives \((d_0d_1)^3=1\), impossible.
For \(r=5\) one needs \(n=6,c=4\), and the unique repeated sign pair has three possible positions up to reversal relative to the double step.
As a supplementary check I enumerated all sign and gap strings of lengths three through six with \(d\) at each sign change, keeping the smaller count under the two markings.
The three lists in the proof respectively give an involution equal to \(p^{-2}\), an involutory \(d_0d_2\), and the four exponents \(2,-2,-1,-2\).
All are excluded.
Thus \(r=0\) and the only simple cycles of length at most six are directed pentagons.
The first two steps recover \(b+\kappa\) and \(b\) modulo two, proving uniqueness for each directed two-step path.

The Schur complement of the lower block \(3(1-\pi)\), multiplied by three, is (1) since the off-diagonal block times its adjoint is \(4\pi-TT^*\).
The four pentagons supply all four extra edges of the radius-two ball.
A source of such an edge has an incoming tree edge and only one pentagon on its directed path from the root.
Two neighbors in the ball from outside would close a four- or six-cycle.
Consequently the cross sum for \(T^*f\) is \(36+8+40=84\).
I obtain \(\|f\|^2=318\), \(\langle f,Tf\rangle=-260-156+16=-400\) and \(\|T^*f\|^2=804\), giving \(1590-2400+804=-6\).
This test holds in the actual quotient without a girth assumption on \(K\).

### Logarithm and source scope

For amenable \(K\) the rank is positive since the identity coefficient is three.
Rank one gives injectivity by faithfulness, so the [integral compression bound](../../claims/Yin_C_A2873_v1.md#an-integer-character-and-the-amenable-case) gives nonnegativity.
At smaller rank [C2165 v2 (2)](../../claims/Yin_C_A2165_v2.md#statement) applies to the countable group \(K\) and \(X\in\mathbb ZK\) over \(\mathbb Q\), with one embedding, nonnegative entropy and all three integers at least one.
Infinite abelianization is covered directly by [C2873](../../claims/Yin_C_A2873_v1.md#statement).

For a nonamenable group of finite abelianization, the [short cases](../../claims/Yin_C_A2906_v1.md#when-a-shorter-relation-occurs) use positivity alone.
The [power conjugation](../../claims/Yin_C_A2873_v1.md#conjugation-to-a-power) gives injectivity and a positive lower bound.
For the [unshifted square and cube](../../claims/Yin_C_A2873_v1.md#a-forced-relation-in-the-quotient) positivity already forces amenability.
For the [shifted pair](../../claims/Yin_C_A2873_v1.md#the-pair-with-the-shifted-letter), the fiber lower bound is positive almost everywhere and its logarithm integrates to \(-4-2\log(1+\sqrt2)\).
With no shorter relation the negative word has length six, opposite signs and three occurrences of each generator.
In the [classification](../../claims/Yin_C_A2904_v1.md#the-remaining-negative-words-of-length-six), equal cubes and the braid use only part 1, the central square uses [C2878](../../claims/Yin_C_A2878_v1.md#statement) on the noncommuting pair, and both conjugations give a nonzero integer character on the same group.
None requires prior injectivity.
The two remaining markings give the surjections and signs of [C2905](../../claims/Yin_C_A2905_v1.md#statement), so the additional relation is relative to the respective one-relator group.
Equal signs require odd negative length, giving the asserted improvement to five.

I found no missing substantive citation in the reviewed deduction.
The [lifted triangle example](../../claims/Yin_C_A0204_v1.md#markings-with-the-stated-abelianizations) is a comparison only.
This review did not rerun upstream computations, audit their full dependency chains or verify search history.
The logarithmic estimate leaves the stated exceptional quotients undecided and does not resolve the general contract.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2908 v1 statement](../../claims/Yin_C_A2908_v1.md#statement) | All hypotheses, lengths, exclusions, logarithmic bounds and exceptional markings, allowing a kernel. |
| [Finding](#finding) | [C2908 v1 argument](../../claims/Yin_C_A2908_v1.md#argument) | Whole argument and applicability of the specified inputs, including both central quotients, the cycle classification and the omitted-zero convention. |

---
author: Yin
---

# Two inverse pairs with a relation of length at most five

For Yin on 1 January 2027 UTC a parallel investigation on [S49](../strategies/Yin_S_A0049.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) supplied the tests from conjugation and integer characters.
I combined them with the central power calculation below to treat a short relation in the [scalar case of C2550](Yin_C_A2550_v1.md#statement).
A relation between a square and a cube gives two different cases, depending on which letters occur in the operator.

## Statement

In a torsion-free discrete group let \(a,b\) represent two distinct nonidentity inverse pairs and put
\[
  K=\langle a,b\rangle,\qquad
  A=\alpha(a+a^{-1})+\beta(b+b^{-1}),\qquad X=3-A,
  \qquad \alpha,\beta\in\{1,-1\}.
\]
Use left convolution, regular probability trace \(\tau\), and \(\mathcal P\) the integral of the logarithm on the positive singular values omitting the kernel.
Right cosets preserve the regular law, so we can work in \(K\).

* If \(K\) has infinite abelianization, \(X\) is injective with \(\mathcal P(X)\ge0\), without a positivity hypothesis.
* Suppose \(X\) is positive and injective and a nonempty freely reduced word of length at most five in \(a,b\) and their inverses is the identity.
  Then
  \[
                 \mathcal P(X)\ge -4-2\log(1+\sqrt2).                 \tag{1}
  \]
  In fact \(\mathcal P(X)\ge0\) except possibly in the following case, up to interchanging or inverting the generators and conjugating the pair.
  For a central element \(z\) of infinite order one has
  \[
              c^2=a^3=z,\qquad b=c a^{-1},\qquad \alpha=-1.
  \]
  In that case positivity, injectivity and (1) hold for either \(\beta\).
  When \(b=c\) instead, positivity alone forces \(K\) to be amenable.
* If \(a,b\) do not commute and \(b^{-1}ab=a^m\) for an integer \(m\), then positivity holds exactly for \(\alpha=-1,\ |m|=2\), for either \(\beta\).
  In these cases \(X\) is injective, \(\inf\sigma(X)=0\), and \(\mathcal P(X)\ge2\log(6/5)\).

In particular, a failure of finiteness or unbounded losses in this two-pair positive injective class would have to survive with finite abelianization and no relation of length at most five.
No such failure is established here.

## Argument

### An integer character and the amenable case

An infinite abelianization gives a nonzero homomorphism \(h:K\to\mathbb Z\) since \(K\) is finitely generated.
For an operator polynomial \(F(w)\) with coefficients in the regular von Neumann algebra the function
\[
               w\longmapsto\tau\log(F(w)^*F(w)+tI)
\]
is subharmonic for \(t>0\), by [the circle comparison in C2663](Yin_C_A2663_v1.md#the-comparison-in-the-circle-variable).
Indeed after scaling by \(1/\sqrt t\) and passing to the other Gram operator, the mixed derivative is the trace of the product of \((I+LL^*)^{-1}\) and \(L'(I+L^*L)^{-1}(L')^*\) with \(L=F/\sqrt t\).
It is nonnegative by cyclicity.
When the trace law is constant on the circle, the value at one dominates that at zero.
Passing to \(t\downarrow0\) by monotone convergence after subtracting from a constant counts any kernel of positive trace as a divergent negative logarithm.

In \(X\) give the coefficient at \(g\) the factor \(w^{h(g)-d}\), where \(d\) is the smallest height in its support and is negative.
On the circle the result is a unitary conjugate by \(\delta_g\mapsto w^{h(g)}\delta_g\) times a unit scalar.
At zero it is a signed group unit or a signed sum of two distinct group elements.
The latter reduces by a signed group unit to \(1\pm g\) with \(g\) of infinite order.
Its full logarithm is zero by the cyclic integral in [C2550](Yin_C_A2550_v1.md#at-determinant-two-the-nonconstant-scalar-is-cyclic).
The comparison and faithfulness give the first assertion.

We also use that for positive injective \(X\) on amenable \(K\) one has \(\mathcal P(X)\ge0\).
Indeed the principal compressions on a left Følner sequence are positive definite integral matrices, hence have determinant at least one.
Their normalized trace laws converge to the regular law by moments, since in any fixed power the fraction of sites where a walk can leave the set tends to zero.
Truncate the logarithm from below at a finite level, use continuity of this truncation on the common bounded spectral interval, and then decrease the level to minus infinity.
This proves the assertion.

If a quotient by a central cyclic subgroup is amenable then so is \(K\).
To see this lift a finite Følner set of the quotient by any section.
Above each point take an equal interval in the central generator.
For a fixed finite set of translations the discrepancies inside the quotient set are finitely many central shifts, so the boundary fraction is bounded by the quotient boundary fraction plus an error tending to zero with interval length.
A finite kernel may simply be included in full.
We also use amenability of virtually abelian groups, by taking large boxes in a finite-index finitely generated abelian subgroup together with a full set of left coset representatives.
The same finite list of discrepancies in the subgroup gives the Følner property.

### Conjugation to a power

Suppose now that the generators do not commute and \(b^{-1}ab=a^m\).
For an example take \(a(x)=x+1\) and \(b(x)=x/2\) in the affine group of the real line with the discrete topology.
Here \(m=2\) and every element is an increasing affine map, which has infinite order unless it is the identity.

We have \(m\ne0,1\) by noncommutativity.
The cosets \(b^j\langle a\rangle\) are distinct, since \(b^i=a^k\) implies \(a^{mk}=a^k\) by conjugating by \(b\), hence \(k=i=0\).
For \(z\) on the unit circle let \(\xi_N=N^{-1/2}\sum_{l=0}^{N-1}z^{-l}\delta_{a^l}\).
For fixed \(L\ge1\) the unit vectors
\[
                  L^{-1/2}\sum_{j=0}^{L-1}\beta^j b^j\xi_N
\]
give limiting Rayleigh quotient for \(A\), as \(N\rightarrow\infty\),
\[
                2(1-1/L)+\frac{2\alpha}{L}
                             \sum_{j=0}^{L-1}\Re z^{m^j}.
\]
Indeed \(ab^j=b^ja^{m^j}\), and each fixed power of \(a\) acts on \(\xi_N\) asymptotically by the corresponding power of \(z\).
For \(\alpha=1\) use \(z=1\) and for \(\alpha=-1\) with \(m\) odd use \(z=-1\).
Both give limit four as \(L\rightarrow\infty\).
For even \(m\) and \(\alpha=-1\), put \(n=|m|\) and \(z=\exp(i\pi n/(n+1))\).
Since \(z^{n+1}=1\), every real part in the sum equals \(-\cos(\pi/(n+1))\).
The limit is greater than three for \(n>2\) and equals three for \(n=2\).

For sufficiency in the remaining case set
\[
      U=1+a+a^{-1},\qquad H=1-U/6,\qquad C=H^{-1}-\beta H b.
\]
We have \(-1\le U\le3\), \(H\ge1/2\), and \(b^{-1}Ub=U^2-2U\).
Expansion gives
\[
 X=C^*C+U^2 r(U),\qquad
 r(u)=\frac13-\frac{(u-2)^2}{36}
               -\frac{9-u}{3(6-u)^2}.                                  \tag{2}
\]
Indeed \(C^*C=H^{-2}-\beta(b+b^{-1})+b^{-1}H^2b\), and
\[
   2+u-(1-u/6)^{-2}-(1-(u^2-2u)/6)^2=u^2r(u).
\]
The last fraction in \(r\) has second derivative \((30-2u)/(3(6-u)^4)>0\) on \([-1,3]\), so \(r\) is concave there.
Its endpoint values are \(3/196\) and \(1/12\).
Thus \(X\ge C^*C+(3/196)U^2\).
The bilateral shift on each right coset of \(\langle a\rangle\) has no eigenvectors, so \(U=a^{-1}(a^2+a+1)\) is injective by factoring the quadratic.
This proves positivity and injectivity, and the preceding Rayleigh quotients give the spectral infimum.
The augmentation \(5-2\beta\) is three or seven, neither a square, so the [short-vector criterion of C2866](Yin_C_A2866_v1.md#statement) fails.

In the conjugation case there is a homomorphism \(h(a)=0,\ h(b)=1\).
Indeed every word has a form \(b^i a^k b^{-j}\) with \(i,j\ge0\) and \(i-j\) the original exponent sum of \(b\), by the rules \(a^k b=ba^{mk}\) and \(b^{-1}a^k=a^{mk}b^{-1}\).
An identity word then has \(i=j\) by the coset argument above.
Apply the comparison to \(F(z)=H^{-1}-z\beta H b\) using this character.
By (2) and monotonicity of the trace logarithm,
\[
   \tau\log(X+t)\ge \tau\log(C^*C+t)
        \ge \tau\log(H^{-2}+t)\ge -2\tau\log H
        \ge -2\log\tau(H)=2\log(6/5).
\]
The penultimate inequality uses scalar concavity on the trace law of \(H\).
This yields the stronger bound in the limit.

### The possible short relations

If \(a,b\) commute the first assertion applies.
Otherwise cyclically reduce the given relation.
Both letters must occur, and neither can occur only once since that would express one generator as a power of the other.
The less frequent letter, say \(b\), occurs twice.
With opposite exponents we obtain \(b^{-1}a^i b=a^j\) up to inversion of \(b\), with nonzero \(i,j\) and \(|i|+|j|\le3\).
One absolute exponent is one, so the preceding conjugation test applies after orienting \(b\) suitably.

With the same exponents the word can be written \(b a^i b a^j\) with \(|i|+|j|\le3\).
For \(c=b a^i\) we have \(c^2=a^{i-j}\), central since \(a,c\) generate \(K\).
The differences \(0,\pm1\) imply commutation by torsion-freeness or direct substitution.
At absolute difference two the quotient by this central square is generated by two involutions, hence virtually cyclic by the alternating word form.
This handles that case.

For the remaining difference orient \(a\) to have \(i-j=3\).
Then \(i=0,1,2,3\) and \(c^2=a^3=z\) has infinite order.
At \(i=0,3\) the second generator is \(c\) or \(c^{-1}\).
At \(i=1\) it is \(ca^{-1}\), and at \(i=2\) it is \(c^{-1}a\).
In the last case invert that generator and conjugate the pair by \(a\) to get \(a,ca^{-1}\).

### The central parameter and the sign on the cube root

We give details of the two cases \(b=c\) and \(b=ca^{-1}\).
Let \(\Lambda=K/\langle z\rangle\) with images of \(a,c\) of orders exactly three and two respectively.
Either image being trivial would give commutation.
For any section with the identity fixed, write each group element uniquely as \(z^j s(g)\) with \(g\in\Lambda\).
Transform the \(j\) coordinate by \(\delta_j\mapsto e^{ij\theta}\), with \(-\pi\le\theta\le\pi\) and normalized Lebesgue measure.
Each left translation by \(t\) becomes a field of permutations with phases on \(\ell^2(\Lambda)\).
Specifically, if \(t s(g)=z^d s(\bar t g)\), then \(\delta_g\) maps to \(e^{id\theta}\delta_{\bar t g}\).
These fields and their adjoints are strongly continuous, first on finite vectors and then by uniform boundedness.
Thus positivity of the original convolution implies positivity at every parameter by testing a fixed vector on a small interval.
Conversely positivity in the fibers implies positivity globally.
The trace law averages the spectral measures at \(\delta_1\) in the fibers, by applying the transform to \(\delta_1\) of \(K\).

Put \(h=e^{i\theta/6}\), and in the fiber write
\[
           a=h^2 B,\qquad c=h^3 D,\qquad
           B^3=D^2=I,\qquad P=(I+B+B^{-1})/3 .
\]
Thus \(D\) is a selfadjoint unitary and \(P\) is the projection onto the fixed vectors of \(B\).
At \(\theta=0\) these two shifts are the ordinary regular shifts of \(\Lambda\).

For infinite \(\Lambda\), positivity forces \(\alpha=-1\).
Indeed at zero, on the range of \(P\), the compression of \(A\) in either case is \(2\alpha P+2\beta P D P\).
In the basis of normalized indicators of the cosets \(\langle\bar a\rangle g\), the entries of \(PDP\) are nonnegative multiples of \(1/3\).
Its graph has no loops since \(\bar c\notin\langle\bar a\rangle\).
It is connected since \(\bar a,\bar c\) generate \(\Lambda\), and is locally finite.
Take a shortest path with arbitrarily many vertices, so there are no edges joining nonconsecutive vertices of the path.
The unit vector with entries proportional to \(1,\beta,\beta^2,\ldots\) along it has quadratic form for \(\beta P D P\) at least \(2(l-1)/(3l)\) for \(l\) vertices.
For \(\alpha=1\) the compression of \(A\) would therefore exceed three on some unit vector.
For finite \(\Lambda\) the group is amenable and the required bound on positive injective \(X\) already holds.

### The pair with the shifted letter

Take \(b=c a^{-1}\) and \(\alpha=-1\).
In the above notation \(b=h D B^{-1}\).
Set \(J=\beta D\), \(t=\sin(\theta/6)\) and \(Y=J-2it I-h B^{-1}\).
In each fiber
\[
                X=Y^*Y+(3-12t^2)P .                                 \tag{3}
\]
Indeed the cross terms containing \(J\) are \(-h J B^{-1}-\bar h B J\).
The scalar in \(Y^*Y\) is \(2+4t^2\), and the coefficient of \(B\) is \(2it\bar h=1-\bar h^2\).
Adding \((1-4t^2)(I+B+B^{-1})\) restores the scalar three and the coefficient \(h^2\) with its conjugate on the adjoint.

Since \(|t|\le1/2\), the coefficient of \(P\) is nonnegative.
The norm of \((J-2it I)f\) is \(\sqrt{1+4t^2}\,\|f\|\) because \(J=J^*=J^{-1}\).
The other operator in \(Y\) is unitary.
Thus
\[
       X\ge(\sqrt{1+4t^2}-1)^2 I
             \ge \frac{(|\theta|/\pi)^4}{(1+\sqrt2)^2}\,I .
\]
The last step uses \(|t|\ge|\theta|/(2\pi)\) by concavity on \([0,\pi/6]\).
This proves positivity and injectivity since the bound is positive almost everywhere.
Integrating the logarithm of this bound and using \(\int_0^1\log u\,du=-1\) proves (1).

### An obstruction from the two sides of the trivial central character

Now take \(b=c\).
Suppose \(\Lambda\) is nonamenable and \(X\ge0\), so \(\alpha=-1\).
Keep \(J=\beta D\), let \(R=(I+J)/2\) and denote by \(Q\) the projection onto \(\operatorname{ran}R\cap\ker P\), at the current parameter.
There is a constant \(\rho<1\) such that at **all** parameters
\[
                               \|(I-R)P\|\le\rho.                       \tag{4}
\]
Otherwise there would be unit vectors \(f\) with \(Bf=f\) and \(\|Rf\|\to0\) along a sequence of parameters.
Then \(\|Jf+f\|\to0\).
The coordinatewise absolute values would be unit vectors almost invariant under the ordinary shifts \(\bar a,\bar c\), since the phases disappear in modulus.
For completeness, the squares of those absolute values are probability vectors with translation errors tending to zero in absolute sum by Cauchy–Schwarz.
For each vector the sizes of its upper level sets integrate to one, and their symmetric differences with translates integrate to the corresponding absolute sum errors.
Thus some positive level has a finite nonempty set with relative boundary for the two generators tending to zero.
This gives a Følner sequence, contrary to the hypothesis.

By (4) the operator \(PRP\) on the range of \(P\) is bounded below by \(1-\rho^2\).
Consequently
\[
          Q=R-RP(I-P+PRP)^{-1}PR .
\]
Indeed the term being subtracted is the range projection of \(RP\), whose restriction to \(\operatorname{ran}P\) is bounded below.
The inverse in the formula is strongly continuous, for example by the uniformly convergent Neumann series in \(P(I-R)P\).
So \(Q\) is strongly continuous.
Its orthogonal complement is the sum of \(\operatorname{ran}(I-R)\) and \(\operatorname{ran}P\), since the former together with \(\operatorname{ran}(RP)\) gives that complement.
At zero all these projections belong to \(\mathcal N(\Lambda)\).
The initial support of \(RP\) is \(P\), so polar decomposition in this algebra gives
\[
                    \tau_\Lambda(Q)=1/2-1/3=1/6 .                    \tag{5}
\]
The two traces being subtracted follow from the exact orders of \(\bar c,\bar a\).

On the range of \(Q\), \(J\) acts identically and \(B+B^{-1}\) acts by \(-1\).
It follows that
\[
 QXQ=\big(3-2\cos(\theta/2)-\cos(\theta/3)\big)Q
                +i\sin(\theta/3)\,Q(B-B^{-1})Q .
\]
Divide by \(|\sin(\theta/3)|\) at small nonzero parameters.
The scalar term tends to zero.
The two strong limits from opposite sides must both be positive, hence at \(\theta=0\)
\[
                           Q(B-B^{-1})Q=0 .                           \tag{6}
\]
This comparison does not differentiate the projections or assume norm continuity of the shifts.

### A forced relation in the quotient

Work now at zero.
For \(f\in\operatorname{ran}Q\), equation (6) and the complement description give
\[
                (B-B^{-1})f=u+v,\qquad Ju=-u,\qquad Bv=v.
\]
Put \(w=u+3f\).
Since \(B^2=B^{-1}\) and \((I+B+B^2)f=0\), one has
\[
      (B-I)u=(2B^2-I-B)f=3B^2 f,\qquad
      Bw=u+3(B^2+B)f=u-3f=-Jw .
\]
Also \(Rw=3f\).
Conversely, if \(Bw=-Jw\), then \(PRw=(Pw-PBw)/2=0\), so \(Rw\in\operatorname{ran}Q\).
If \(Rw=0\) as well, then \(Bw=w\) and \(Jw=-w\), forcing \(w=0\) by (4).
Thus \(R\) maps \(\ker(I+JB)\) injectively onto \(\operatorname{ran}Q\).
Polar decomposition of \(R\) times the kernel projection proves that this kernel has trace \(1/6\).

Now \(JB=\beta\,\lambda_\Lambda(\bar c\bar a)\).
For a group element of infinite order its regular shift has no eigenvectors.
At finite order \(j\) each possible eigenvalue has projection trace \(1/j\), by the cyclic decomposition on right cosets.
Hence \(C=\bar c\bar a\) has order six.
The group \(\Lambda\) is generated by \(D_0=\bar c\) and \(C\), with \(D_0^2=C^6=(D_0 C)^3=1\).
Put \(v=D_0 C^{-3}\) and \(v_i=C^i v C^{-i}\).
Writing \(D_0=vC^3\) and \(D_0 C=vC^4\) gives
\[
          v_{i+3}=v_i^{-1},\qquad v_i v_{i+4}v_{i+2}=1 .
\]
At \(i=0,3\) the latter identities give \(v_1=v_2v_0=v_0v_2\).
Thus the \(v_i\) generate an abelian subgroup normalized by \(C\) and of index at most six.
This contradicts nonamenability and proves that \(K\) is amenable in the unshifted positive case.
Together with the short relation analysis this proves the claims.

## Current assessment

[Selected decision](#decision-reviewed-two-pair-words)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T04:51 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two inverse pairs with an integer character or with a relation of length at most five, both central-square cases, and the sharp positivity test under conjugation to a power. |
| argument | [Argument](#argument) | Cyclic grading, a square identity, central Fourier parameters, the angle between two subspaces and the order-six relation forced by positivity. |
| dependency | [C2550](Yin_C_A2550_v1.md#decision-reviewed-identity-determinant) | The cyclic integral at one infinite-order label and the original scalar test. |
| dependency | [C2663](Yin_C_A2663_v1.md#decision-reviewed-transport-heights) | Circle comparison in the proof, with its trace derivative displayed again here. |
| dependency | [C2866](Yin_C_A2866_v1.md#decision-reviewed-short-vectors) | The obstruction to a short vector in the conjugation example. |
| support | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Local trace derivative for the subharmonic comparison. |

### Decision reviewed-two-pair-words

| Field | Value |
| --- | --- |
| date | 2027-01-01T04:56 |
| status | proved |
| reason | The central compression and the shifted square control both forms of the square-cube relation. The character and conjugation tests cover the other short words. The bound is uniform for this scalar class. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two inverse pairs with an integer character or with a relation of length at most five, both central-square cases, and the sharp positivity test under conjugation to a power. |
| argument | [Argument](#argument) | Cyclic grading, a square identity, central Fourier parameters, the angle between two subspaces and the order-six relation forced by positivity. |
| dependency | [C2550](Yin_C_A2550_v1.md#decision-reviewed-identity-determinant) | The cyclic integral at one infinite-order label and the original scalar test. |
| dependency | [C2663](Yin_C_A2663_v1.md#decision-reviewed-transport-heights) | Circle comparison in the proof, with its trace derivative displayed again here. |
| dependency | [C2866](Yin_C_A2866_v1.md#decision-reviewed-short-vectors) | The obstruction to a short vector in the conjugation example. |
| support | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Local trace derivative for the subharmonic comparison. |
| review | [R2862](../audits/reviews/Yin_R_A2862_v1.md#finding) | All statements, including the two-sided limit of the central compression, the exact order-six implication and the comparison using an integer character. |

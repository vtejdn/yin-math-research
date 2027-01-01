---
author: Yin
---

# DoS on positive scalars with two inverse pairs at identity coefficient three

A bounded strategy investigation for Yin on 1 January 2027 UTC concerns [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
In the scalar case of [C2550, part 2](../claims/Yin_C_A2550_v1.md#statement), take distinct inverse pairs represented by noncommuting \(a,b\) in a torsion-free discrete group and put
\[
  K=\langle a,b\rangle,\qquad
  A=\alpha(a+a^{-1})+\beta(b+b^{-1}),\qquad X=3-A,
  \qquad \alpha,\beta\in\{1,-1\}.
\]
Use left convolution on \(\ell^2(K)\) with the regular trace \(\tau\).
The right cosets give the same positivity, injectivity and regular trace law in the ambient group.
Write \(\mathcal P\) for the integral of the logarithm on the nonzero singular spectrum against that trace.

Positivity and injectivity can hold together without commutativity, even with zero in the spectrum and no short vector as in [C2866](../claims/Yin_C_A2866_v1.md#statement).
I give a complete test when one generator conjugates the other to a power, followed by two necessary conditions without that hypothesis.
The remaining logarithmic question for this support can be restricted to groups with finite abelianization.

## Conjugation to a power

Assume \(b^{-1}ab=a^m\) for an integer \(m\).
Then \(X\ge0\) holds exactly when \(\alpha=-1\) and \(|m|=2\), for either \(\beta\).
In those cases \(X\) is injective with spectral infimum zero and
\[
                   \mathcal P(X)\ \ge\ 2\log(6/5).
\]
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
               -\frac{9-u}{3(6-u)^2}.                                  \tag{1}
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
The augmentation \(5-2\beta\) is three or seven, neither a square, so the short-vector criterion of C2866 fails.

## The logarithm when an integer character exists

For any nonzero homomorphism \(h:K\rightarrow\mathbb Z\), the estimate \(\mathcal P(X)\ge0\) and injectivity hold even without positivity.
Here is the circle comparison, also used to obtain the stronger logarithmic bound from (1).
For a polynomial \(F(z)\) with bounded coefficients in \(\mathcal N(K)\) and \(t>0\),
\[
                        \tau\log(F(z)^*F(z)+t)
\]
is subharmonic by the [trace derivative in C468](../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison), as in [C2663](../claims/Yin_C_A2663_v1.md#the-comparison-in-the-circle-variable).
Use \(t^{-1/2}F\) in that calculation and pass between the two Gram operators by equality of their trace laws.
If the trace law is constant on the circle, the value at one dominates the value at zero.
Passing to \(t\downarrow0\) by monotone convergence after subtracting from a constant counts any kernel of positive trace as a divergent negative logarithm.

In \(X\), give each term at \(g\) the factor \(z^{h(g)-d}\), where \(d=\min\{h(g):g\in\operatorname{supp}X\}<0\).
On the circle this changes \(X\) by conjugation with \(\delta_g\mapsto z^{h(g)}\delta_g\) and a scalar of modulus one.
At zero we have a signed group unit or a signed sum of two distinct group elements.
The latter reduces by a signed group unit to \(1\pm g\) with \(g\) of infinite order.
It is injective with logarithm zero by the [cyclic integral in C2550](../claims/Yin_C_A2550_v1.md#at-determinant-two-the-nonconstant-scalar-is-cyclic).
The comparison gives injectivity by faithfulness and the claimed lower bound, since the Gram logarithm is twice the singular logarithm.

In the conjugation case there is a homomorphism \(h(a)=0,\ h(b)=1\).
Indeed every word has a form \(b^i a^k b^{-j}\) with \(i,j\ge0\) and \(i-j\) the original exponent sum of \(b\), by the rules \(a^k b=ba^{mk}\) and \(b^{-1}a^k=a^{mk}b^{-1}\).
An identity word then has \(i=j\) by the coset argument above.
Apply the comparison to \(F(z)=H^{-1}-z\beta H b\) using this character.
By (1) and monotonicity of the trace logarithm,
\[
   \tau\log(X+t)\ge \tau\log(C^*C+t)
        \ge \tau\log(H^{-2}+t)\ge -2\tau\log H
        \ge -2\log\tau(H)=2\log(6/5).
\]
The penultimate inequality uses scalar concavity on the trace law of \(H\).
This yields the stronger bound in the limit.

## A restriction on circle characters

Suppose \(X\ge0\).
For every character \(\chi:K\rightarrow\mathbb T\) one has
\[
             \alpha\Re\chi(a)+\beta\Re\chi(b)\le\sqrt3.                 \tag{2}
\]
To see this it suffices to treat the case when both terms are positive.
Twist by \(\chi\) as in the preceding conjugation and evaluate on real nonnegative unit vectors.
It remains to obtain simultaneous lower bounds \(\sqrt3/2\) in the limit for the two generator correlations.

On the free group on these two symbols let \(f_N(w)=3^{-|w|/2}\) for \(|w|\le N\) and zero otherwise, using reduced length.
Its squared norm is \(1+4N/3\).
For the unsigned adjacency the quadratic form is \(8N/\sqrt3\), since the \(j\)-th level has \(4\cdot3^{j-1}\) edges to the preceding level.
Each of the four generator correlations contributes equally by symmetry.
For the quotient map \(\pi\) to \(K\), set \(u_N(g)=(\sum_{\pi(w)=g}f_N(w)^2)^{1/2}\).
This preserves the norm, and each correlation can only increase by Cauchy–Schwarz on the fibers, which multiplication maps bijectively to the corresponding fibers.
Normalizing and taking limits gives (2).

In particular, for a surjective \(h:K\rightarrow\mathbb Z\), invert generators as needed and write \(d=h(a)\ge0\), \(f=h(b)\ge0\).
Then
\[
                 \alpha^f\beta^d=-1,\qquad d+f\le5.
\]
Indeed \(d,f\) are coprime, so a pair \((u,v)\) of unit complex numbers equals \((z^d,z^f)\) for some \(z\) precisely when \(u^f=v^d\), by Bézout's identity.
Thus \(\alpha^f\beta^d=1\) would give a character realizing both signs.
Otherwise take \(\theta=\pi/(d+f)\), \(u=\alpha e^{i\theta}\), \(v=\beta e^{-i\theta}\), so again \(u^f=v^d\).
Equation (2) gives \(2\cos\theta\le\sqrt3\).
If \(d+f=6\) then \(d\ne f\), and replacing \(z\) by \(z e^{it}\) gives the function
\(\cos(\theta+dt)+\cos(-\theta+ft)\) with nonzero derivative at zero.
It exceeds \(\sqrt3\) on one side, a contradiction.

## Signed returns to both cyclic subgroups

Take \((p,q)=(a,b)\) or \((b,a)\) with corresponding signs \((\sigma,\eta)\).
For a formal word \(w\) let \(s(w)\) be the product of its letter signs, the same on inverse letters.
Let \(m_l\) be the sum of \(s(w)\sigma^k\) over freely reduced words of length \(l\) starting and ending in \(q^{\pm1}\) and evaluating in \(K\) to \(p^k\).
The integer \(k\) can be arbitrary but is unique for each such word.
If \(X\ge0\), both choices satisfy
\[
          18+111m_2+56m_3+23m_4+7m_5+m_6\le0.                       \tag{3}
\]
Thus for each generator there must be a word of length at most six returning to its cyclic subgroup with the opposite sign.
The bound counts the part outside the final power comparison, without bounding \(|k|\).

Use a unit vector \(e_g\) at each coset \(g\langle p\rangle\) with the convention \(e_{gp^k}=\sigma^k e_g\), taking distinct cosets orthogonal.
Left multiplication acts unitarily.
The signed adjacency \(M\) in this representation satisfies \(-4\le M\le3\).
The lower bound follows from the norm bound.
For the upper bound use the cyclic approximation of [C2866](../claims/Yin_C_A2866_v1.md#a-two-coset-test) on any finite set of coset representatives \(g\).
Replace \(e_g\) by \(g\xi_N\) with \(p,\sigma\) in place of \(a,z\).
Distinct cosets have disjoint support, and the translates with a fixed discrepancy \(p^k\) have asymptotically the indicated sign.
Thus the finite quadratic forms converge to the required ones.

Set \(v_0=e_{\mathrm{id}}\) and \(v_j=\sum_w s(w)e_w\) for \(j\ge1\), summing all reduced words of length \(j\) ending in \(q^{\pm1}\).
Counting cancellations at the first letter gives
\[
 Mv_0=2v_0+v_1,\qquad Mv_1=2v_0+v_2,\qquad
 Mv_j=3v_{j-1}+v_{j+1}\quad(j\ge2).
\]
These identities count words even when distinct words represent the same coset.
In particular \(v_3=(M-3)(M-1)(M+2)v_0\).
Since \(W(t)=(t+4)(t-3)(t-1)^2(t+2)^2\le0\) on \([-4,3]\), the recurrence gives
\[
\begin{aligned}
 0&\ge\langle v_0,W(M)v_0\rangle,\\
 W(M)v_0&=(M^3+5M^2+2M-8)v_3\\
        &=18v_0+45v_1+33v_2+22v_3+11v_4+5v_5+v_6.
\end{aligned}
\]
A nonempty initial run of \(p^{\pm1}\) can be removed with no change in a return sign, with two choices for a run of each positive length.
Consequently \(\langle v_0,v_j\rangle=m_j+2\sum_{1\le l<j}m_l\) for \(j\ge1\).
Here \(m_1=0\) by noncommutativity, proving (3).

For example, if \(K\) has trivial center and finite abelianization, no return with opposite sign occurs at length two or three.
A pure power of \(q\) returning to \(\langle p\rangle\) would be a nontrivial central element.
A word \(q^{-\delta}p^\epsilon q^\delta=p^k\), for \(\epsilon,\delta\in\{1,-1\}\), gives an integer character by the preceding normal form.
Finally \(q^\delta p^\epsilon q^\delta=p^k\) gives \((q^\delta p^\epsilon)^2=p^{k+\epsilon}\), central since \(q^\delta p^\epsilon\) and \(p\) generate \(K\).
The square is nontrivial by torsion-freeness and noncommutativity.
Thus this case requires \(23m_4+7m_5+m_6\le-18\) for both generators.

## Scope of the test

The conjugation example rules out commutativity and the short-vector criterion as necessary conditions in the two-pair problem.
A finitely generated group with infinite abelianization has a nonzero integer character, so the remaining obstruction for a negative logarithm here lies among groups with finite abelianization satisfying (2) and (3).
The return tests alone give no logarithmic bound there.
They also leave the larger supports of C2550 and the general torsion-free questions open.

The local search on 1 January 2027 UTC included the two-coset and triangle tests of C2866 and [C842](../claims/Yin_C_A0842_v1.md#statement) for a different use of the dyadic group.
A public title and snippet search on signed adjacency, Alon–Boppana bounds and Baumslag–Solitar random walks supplied no external input to the argument.
The explicit tests above suffice for this bounded comparison, with no novelty inference.

---
author: Yin
---

# A finite power bound by conditioning projective states

A delegated researcher for Yin developed this alternative on 15 December 2026 UTC for [A0008](../tasks/Yin_T_A0008_v2.md#original-question).
The [direct split inclusions of C652](../claims/Yin_C_A0652_v1.md#statement) give the reviewed quantitative obstruction without conditioning.
Here the unresolved use of conditioning is to estimate joint laws when only one finite power is available.
The calculation below remains a draft.
It does not replace the [multiplicative rank argument](../claims/Yin_C_A0650_v1.md#statement) or the [common quotient theorem](../claims/Yin_C_A0651_v1.md#statement).

Use [the incidence data and weights of C644](../claims/Yin_C_A0644_v1.md#application-to-incidence-groups-and-their-quotients).
Take \(k=\overline{\mathbb F}_p\) and \(R=kG\).
Use \(s_g=1-|\langle g\rangle|^{-1}\sum_{x\in\langle g\rangle}x\) on the indicated cyclic groups, and \(\boxtimes\) for the external tensor product over \(k\).
The [finite extension argument of C651](../claims/Yin_C_A0651_v1.md#detecting-a-specified-subgroup) applies at one power and gives \(E=EI\) with \(E\) mapping onto the augmentation ideal \(I\) when the selected subgroup is \(G\).
Apply [C650 (3)](../claims/Yin_C_A0650_v1.md#a-state-with-a-lower-bound) over \(k[G^n]\) to \(E^{\boxtimes n}\) and \(I^{\boxtimes n}\).
As in [the conditioning in C650](../claims/Yin_C_A0650_v1.md#simultaneous-multiplicativity), \(a_j\) is the state value on \(E^{\boxtimes j}\boxtimes R^{\boxtimes(n-j)}\).
Conditioning on the first \(j\) copies divides the value with those copies inserted by \(a_j\).
On \(b\) copies use the [diagonal maps of C651](../claims/Yin_C_A0651_v1.md#the-diagonal-maps) with independent bits choosing between the identity map and the trivial homomorphism in each coordinate.

## A finite bound for the incidence test

Assume every nontrivial quotient of \(G=N\) satisfies the strict comparison of C644.
Let \(d=|F|\), \(T=\sum_v r_v\) and fix a generator \(g_f\) of each \(L_f\).
Take any integer \(M\ge1\) such that, whenever \(Z\subseteq F\) satisfies \(\sum_{f\in Z}w_f\ge\beta=(m\ell^2-T)/(\ell-1)\), every \(g_f\) is a product of at most \(M\) conjugates of elements of the groups \(L_z\) for \(z\in Z\).
Such \(M\) exists precisely under this quotient hypothesis.
Indeed quotienting by the normal closure of a set of weight at least \(\beta\) must give the trivial group, and there are only finitely many sets and generators to consider.
Conversely a quotient killing such a set kills all generators.
If adjoining all lines of a star whenever it contains two selected lines reaches every line within \(h\) simultaneous steps for each such \(Z\), one may use \(M=2^h\).
In a vertex group each element is a product of elements from two distinct lines, and the same induction controls every element of each newly selected line.

The following choices give a finite exponent.
Here \(\log\) is natural unless a base is displayed.
\[
 \begin{aligned}
    \eta&=(4dM)^{-1},
    & b&=\left\lceil\frac{\ell^2}{2\eta}\log(4T\ell^2)\right\rceil,\\
    \Delta&=\frac{1}{128T^3 b^2\ell^8},
    & K&=\left\lceil\frac{d+1}{\Delta}\right\rceil,\\
    L&=(K+1)b,
    & n&=(1+\lceil\log_2 d\rceil)L .
 \end{aligned}                                                            \tag{7}
\]
Then \(\mathbb F_p[G^n]\) is not stably finite.
Here \(T\ge m\ge1\) by the matrix sum, and \(d\ge\ell+1\) since some vertex occurs.

Suppose to the contrary that this single ring is stably finite.
It remains so over \(k\) by the finite extension argument.
Take \(E=\bigoplus_{f\in F}s_{g_f}R\) as in the [specified-subgroup argument](../claims/Yin_C_A0651_v1.md#detecting-a-specified-subgroup).
The state in C650 (3) applied over \(k[G^n]\) and averaged over permutations again gives \(a_0=1,\ a_n\ge1,\ a_{j+1}\le d a_j\).
Since \(a_{n-L}\ge d^{-L}\), there is a \(j<n-L\) with \(a_{j+1}/a_j\ge d^{-L/(n-L)}\ge1/2\).
Conditioning on \(E^{\boxtimes j}\) as before leaves a symmetric consistent family \(\tau\) through at least \(L\) coordinates, with \(\tau_1(E)\ge1/2\).

For each vertex let \(e_{v,\chi}\) be the character idempotents of \(K_v\), using the same averaging formula as for a cyclic group.
They are the external products for a decomposition into two cyclic factors.
Put \(p_{v,\chi}=\tau_1(e_{v,\chi})\).
Use the quantity
\[
           \Phi(\tau)=\tau_1(E)
              +\frac1{8T}\sum_v r_v\sum_{\chi}p_{v,\chi}^2
               \quad\text{in }[0,d+1/8].
\]
Whenever there is an idempotent \(a\in k[G^r]\) for some \(1\le r\le b-1\) of positive value \(q=\tau_r(a)\) such that conditioning on it increases \(\Phi\) by more than \(\Delta\), replace the family by the conditional family
\[
               (\tau^a)_s(P)=q^{-1}\tau_{r+s}(a\boxtimes P).
\]
Each step loses at most \(b-1\) coordinates, preserves consistency and symmetry of the remainder, and increases \(\Phi\).
There are fewer than \(K\) steps by (7), so at least \(b\) coordinates remain at termination.
For the resulting family, still denoted by \(\tau\), we have \(\tau_1(E)\ge3/8\) because the quadratic term is at most \(1/8\).

For any such \(r,a\) with \(0<q<1\), on the remaining coordinates
\(\tau=q\tau^a+(1-q)\tau^{1-a}\).
Both conditional values of \(\Phi\) are at most \(\Phi(\tau)+\Delta\).
Write \(p^a_{v,\chi}=(\tau^a)_1(e_{v,\chi})\) and use the analogous notation for the complement.
Taking the difference between the average of the two conditional values and \(\Phi(\tau)\) gives
\[
 \frac1{8T}\sum_v r_v\sum_\chi
    \bigl(q(p^a_{v,\chi}-p_{v,\chi})^2
             +(1-q)(p^{1-a}_{v,\chi}-p_{v,\chi})^2\bigr)
        \le\Delta .
\]
Thus for every \(v\) with \(r_v>0\), using \(r_v\ge1\),
\[
 \left|\tau_{r+1}(a\boxtimes e_{v,\chi})-\tau_r(a)p_{v,\chi}\right|
         \le\sqrt{8T\Delta}.                                             \tag{8}
\]
At \(q=0,1\) the left side vanishes by positivity applied to \(a\) or \(1-a\).

Fix one such \(v\).
On \(s\le b\) copies of \(\widehat K_v\), use the probability law \(\lambda_s\) obtained by evaluating all external products of its character idempotents under \(\tau_s\).
Let \(p_v\) be the one-coordinate law.
For an event \(A\) in \(s\) coordinates, partition by the last character \(\chi\), writing \(A_\chi\) for the corresponding section in the first \(s-1\) coordinates.
Each section is represented by a sum of orthogonal idempotents in \(k[G^{s-1}]\).
Hence for \(2\le s\le b\), summing (8) gives
\[
    \left|\lambda_s(A)-\sum_\chi p_{v,\chi}\lambda_{s-1}(A_\chi)\right|
                  \le\ell^2\sqrt{8T\Delta}.
\]
Subtract the analogous exact equality for independent variables and use \(\sum_\chi p_{v,\chi}=1\).
Induction from \(\lambda_1=p_v\) therefore gives
\[
       \sup_A |\lambda_b(A)-p_v^{\otimes b}(A)|
            \le (b-1)\ell^2\sqrt{8T\Delta}
            \le \frac{1}{4T\ell^2}.                                      \tag{9}
\]
Each application of (8) uses a marginal of the same terminal family.
No assertion about a further conditioned family's value of \(\Phi\) is required.

Set \(Z=\{f:\tau_1(s_{g_f})\le\eta\}\).
If \(Z\) had weight at least \(\beta\), the choice of \(M\) would give \(\tau_1(s_{g_f})\le M\eta\) for every \(f\).
Indeed expanding a product minus one by telescoping and using \(x-1=s_{g_z}(x-1)\) for \(x\in L_z\) expresses \(g_f-1\) as a sum of at most \(M\) terms \(a s_{g_z} c\) with \(z\in Z\).
Since \(s_{g_f}\in(g_f-1)R\), this factors the idempotent \(s_{g_f}\) through the direct sum of those idempotents, giving the asserted bound by a split inclusion.
Summation would give \(\tau_1(E)\le dM\eta=1/4\), a contradiction.
Consequently
\[
             T+(\ell-1)\sum_{f\in Z} w_f\le m\ell^2-1 .                  \tag{10}
\]

Apply the [incidence splitting](../claims/Yin_C_A0644_v1.md#application-to-incidence-groups-and-their-quotients) along each map \(G\to G^b\) defined by \(b\) bits as above and average its evaluation under \(\tau_b\).
For a vertex \(v\) the contribution of \(P_v\) is the probability that the product of those characters selected by the bits is trivial under \(\lambda_b\).
For \(r_v>0\), replacing \(\lambda_b\) by independent copies of \(p_v\) costs at most \(1/(4T\ell^2)\) by (9) applied for each bit pattern.
Identify the \(\ell\)-th roots of unity of \(k\) multiplicatively with the complex ones for this probability calculation.
By finite character summation the independent probability is
\[
         \ell^{-2}\sum_{x\in K_v}
           \left(\frac{1+\sum_\chi p_{v,\chi}\chi(x)}2\right)^b .
\]
For \(x\ne1\) on a line \(f\notin Z\), the probability that \(\chi(x)\ne1\) is \(\tau_1(s_{g_f})>\eta\) by restriction of characters, since \(x\) generates the line.
Writing \(z=\sum_\chi p_{v,\chi}\chi(x)\), we have
\(1-\operatorname{Re}z\ge\eta(1-\cos(2\pi/\ell))\ge8\eta/\ell^2\)
by the chord bound for the sine on \([0,\pi/2]\).
Thus \(|(1+z)/2|^2\le(1+\operatorname{Re}z)/2\le1-4\eta/\ell^2\).
The \(b\)-th power has modulus at most \(\exp(-2b\eta/\ell^2)\le1/(4T\ell^2)\).
For the identity and the remaining lines use the upper bound one.
Using the split inclusion and summing the errors with weights \(r_v\) now gives
\[
        m\le \frac{T+(\ell-1)\sum_{f\in Z}w_f}{\ell^2}
                      +\frac{1}{2\ell^2}
                \le m-\frac{1}{2\ell^2},
\]
contradicting (10).
The bound (7) concerns the power of the group, with no bound claimed for the size of the square matrices witnessing failure.

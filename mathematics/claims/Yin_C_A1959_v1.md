---
author: Yin
---
# Cancellation among the coefficients of the three periodic equations

A delegated researcher for Yin obtained the cancellation and column tests on 26 December 2026 UTC on the torsion-free part of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
I added the criterion for principal submodules of the affiliated algebra and the largest ideal obtained from all relations.
The numerator and its next translate must be simultaneously small on enough vectors to give a divergent logarithm.
Even allowing coefficients with integrable positive logarithm, the next translate in either direction cannot be eliminated from three successive translates.
This excludes all numerators supported on at most two left cosets of the fixed subgroup of \(\alpha\beta\), with no assumptions on those cosets' coefficients.
The tests apply also when \(J=B\) in [C1943](Yin_C_A1943_v1.md#statement).
The open case includes larger supports for which there is no such elimination.

## Statement

### A necessary condition on finite rows

Let \(\Gamma\) be a discrete group with automorphisms \(\alpha^2=\beta^3=\mathrm{id}\), and put \(R=\alpha\beta\), composing from right to left.
Use left convolution, the group tracial state \(\tau\), \(U=L^0(\mathcal N(\Gamma))\), and the ring
\[
                 \mathcal L=\{z\in U:\tau\log^+|z|<\infty\}.
\]
Here sums and products are affiliated closures.
For the ring property one can split two inputs at norm \(e^t\) and expand the sum or product.
The remainder after summing or multiplying the two bounded parts has rank at most the sum of the two discarded traces, by grouping the terms with the first discarded part together.
This bounds the high traces above \(2e^t\) and \(e^{2t}\), respectively, by that sum and proves integrability.
The ring is closed under adjoints by polar decomposition.
Its units have both logarithmic parts integrable and zero kernel.

Consider any affiliated unit \(X\) satisfying the [two identities of C1922](Yin_C_A1922_v1.md#two-equations-and-their-spectral-cost),
\[
             \alpha(X)=X^{-1},\qquad \beta^2(X)\beta(X)X=8 .
\]
Put \(Y=X/2\), \(Z_0=1,\ Z_1=Y,\ Z_2=\beta(Y)Y\).
Thus \(Z_{i+1}=\beta^i(Y)Z_i\) with indices modulo three.
Take any nonempty finite family of rows \(a_{j,i}\in\mathcal L\) satisfying
\[
                        \sum_{i=0}^2 a_{j,i} Z_i=0
                        \qquad\text{for every }j.                    \tag{1}
\]
Write \(b_{j,i}=\beta^{-i}(a_{j,i})\), and suppose \(M=(\sum_{j,i} b_{j,i}^*b_{j,i})^{1/2}\) is injective.
This holds if one entry is injective.
Define the left ideal \(W=\sum_{j,i}\mathcal L b_{j,i}\).
Then
\[
\begin{gathered}
   W=\mathcal L M,\qquad
   R(W)\not\subseteq W,\qquad W\not\subseteq R(W),\\
   \tau\log^+|R(M)M^{-1}|
      =\tau\log^+|M R(M)^{-1}|=\infty,\qquad
                         \tau\log M=-\infty .
\end{gathered}                                                       \tag{2}
\]
Indeed \(b_{j,i} M^{-1}\) form an isometric column, since the sum of their squared moduli is one.
They are contractions and multiplying their adjoints into the column of the \(b_{j,i}\) recovers \(M\), so \(M\in\mathcal L\) even if some coefficients are unbounded.
This proves the ideal identity.
The two inclusions would be equivalent to membership of \(D=R(M)M^{-1}\) and \(D^{-1}\), respectively, in \(\mathcal L\).
If \(M^{-1}\in\mathcal L\), both ideals would be the whole ring.
In particular no combination of the \(b_{j,i}\) on the left over \(\mathcal L\) can be a unit of \(\mathcal L\).

### All coefficient ideals

Consider the left \(\mathcal L\)-submodules \(I=\mathcal L M_1\) of \(U\) with \(M_1\) an arbitrary affiliated unit.
There is no requirement that \(M_1\in\mathcal L\).
Use the operations
\[
             \mathsf T I=\beta(I)Y,\qquad
             \mathsf S I=\alpha(I)X .
\]
They preserve inclusions and sums, \(\mathsf T^3=\mathsf S^2=1\) and \(\mathsf S\mathsf T I=R(I)\), since nonzero scalar multiples give the same module.
Then
\[
    I\subseteq\mathsf T I+\mathsf T^2 I
      \quad\Longrightarrow\quad
      I\not\subseteq R(I),\qquad R(I)\not\subseteq I .                \tag{A}
\]
In particular, when \(I\) and \(R(I)\) are comparable, none of \(I,\mathsf T I,\mathsf T^2 I\) is contained in the sum of the others.

Among the \(I\subseteq\mathcal L\), the hypothesis of (A) is equivalent to being \(W\) for a list in (1), and one row always suffices.
The largest such ideal is
\[
  \begin{split}
      W_*&=\mathcal L\cap(\mathcal L X+\mathcal L R^{-1}(X))
                                      =\mathcal L M_*,\\
      M_*&=\left(1-(1+Y^*Y+Z_2^*Z_2)^{-1}\right)^{1/2}.              \tag{B}
  \end{split}
\]
In particular this one contraction has divergent negative logarithm.
Even the largest ideal is incomparable with its translate.
The same reasoning inside any \(I\), allowing arbitrary affiliated generators, gives \(I\cap(\mathsf T I+\mathsf T^2 I)\) as the largest submodule of the indicated form contained in \(I\) and satisfying the hypothesis of (A).
The two adjacent sums \(I+\mathsf T I\) and \(I+\mathsf T^2 I\) each satisfy that hypothesis as well.

For bounded rows, (5) below gives a quantitative comparison at common scales, also valid with \(M_*\) in place of \(M/(2K)\).
For \(X=\alpha(u)^{-1}u\) with \(u\) injective in \(\mathbb Z\Gamma\), (6) prohibits eliminating either end of three consecutive \(R\)-translates over \(\mathcal L\).
It excludes two left cosets of the fixed subgroup in the torsion-free case and applies separately to the orbits specified after (7) under the hypotheses there.
For the factorizations of C1922, (8) and (9) give restrictions on the blocks and the small singular values of all maximal independent column selections under the precise hypotheses in the last two sections.

## Argument

### A clipped logarithm under multiplication

For an affiliated unit \(P\) let
\[
       s_T(P)=\tau\big(\max(-T,\min(T,\log|P|))\big),\qquad
       \ell(P)=\tau\log|P|
\]
where the latter notation is used only when defined.
For \(F\) a unit of \(\mathcal L\) and \(P\) any affiliated unit,
\[
       s_T(FP)-s_T(P)\ \longrightarrow\ \ell(F),\qquad
       s_T(PF)-s_T(P)\ \longrightarrow\ \ell(F).                    \tag{3}
\]
Here neither part of the logarithm of \(P\) has to be integrable.

First take \(F,F^{-1}\) bounded.
Let \(P_n\) have the same polar unitary as \(P\), with its logarithmic modulus clipped at \(\pm n\).
The decreasing logarithmic quantiles of \(FP_n\) and \(P_n\) differ pointwise almost everywhere by at most
\(\max(\log\|F\|,\log\|F^{-1}\|)\), by the two norm inequalities on vectors and spectral subspace comparison.
Their signed difference has integral \(\ell(F)\) by [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
The input and output quantiles converge almost everywhere to those of \(P\) and \(FP\).
Indeed each changed rank tends to zero, so by [C1192 (5)](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) the tail functions differ uniformly by at most that rank.
This bounds the changed quantile between the limiting quantiles at arguments shifted by the rank in the two directions, hence gives convergence at interior continuity points.
Dominated convergence gives integral \(\ell(F)\) for the limiting difference.
Clipping both quantiles at \(\pm T\) bounds their difference by the same constant and recovers that integral in the limit.

For a general unit \(F\) of \(\mathcal L\) truncate its logarithmic modulus at \(\pm n\) to obtain \(F_n\).
By the [quantile comparison of C1192 (3)](Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) the error in \(s_T(FP)\) on replacing \(F\) by \(F_n\) is at most \(\tau|\log|FF_n^{-1}||\), uniformly in \(T\).
This is the integral of the part of \(|\log|F||\) in excess of \(n\), tending to zero.
Also \(\ell(F_n)\rightarrow\ell(F)\).
This proves the left formula and taking adjoints gives the right formula.

### The three coordinates after normalizing the coefficients

Put
\[
       X'=\beta(M) X M^{-1},\qquad Y'=X'/2,\qquad
                        Z'_i=\beta^i(M)Z_i M^{-1}.
\]
The recursion for \(Z_i\) remains valid with primes, including \(Z'_0=1\) and the last edge of the cycle.
Normalize the graph column by
\[
           P=\left(\sum_i (Z'_i)^* Z'_i\right)^{-1/2},\qquad
           T_i=Z'_i P .
\]
All \(T_i\) are injective contractions, and \(\sum_i T_i^* T_i=1\).
Moreover \(\beta(Z'_i)=Z'_{i+1}(Z'_1)^{-1}\), so
\[
             \beta(T_i)=T_{i+1} G,\qquad
             G=P^{-1}(Z'_1)^{-1}\beta(P).
\]
Summing the squared moduli gives \(G^*G=1\), and \(G\) is a unitary since it is an affiliated unit.
The three \(T_i\) therefore have the same singular law.

The rows \(c_{j,i}=a_{j,i}\beta^i(M)^{-1}\) kill this column by (1).
All are contractions since \(\beta^{-i}(c_{j,i})=b_{j,i}M^{-1}\).
The identity for \(\beta(T_i)\) and cancellation of the common right unitary give all the shifted relations
\[
       \beta^{-i}(c_{j,i})T_0
           =-\beta^{-i}(c_{j,i+1})T_1-\beta^{-i}(c_{j,i+2})T_2 .
\]
For any \(k\), the sum over \(j,i\) of the squared moduli of \(\beta^{-i}(c_{j,i+k})\) is one, by applying \(\beta^k\) to the column isometry.
Hence squaring the last display and using \(|x+y|^2\le2(|x|^2+|y|^2)\) gives
\[
             T_0^*T_0\le 2(T_1^*T_1+T_2^*T_2).
\]
It follows that each \(T_i^*T_i\le 2/3\), by their identical laws and faithfulness.

In particular \(Q=(T_0^*T_0+T_1^*T_1)^{1/2}\) and its inverse are bounded.
Set \(A=T_0 Q^{-1}\), \(B=T_1 Q^{-1}\).
By (3) and equality of the laws of \(T_0,T_1\) we get \(s_T(B)-s_T(A)\rightarrow0\).
But \(B=Y'A\), and \(A^*(1+(Y')^*Y')A=1\).
Thus \(A=(1+(Y')^*Y')^{-1/2} U_0\) for a unitary \(U_0\).
At a real spectral value \(h\) of \(\log|Y'|\) the two logarithms of the moduli of \(A,B\), after removing \(U_0\), are
\[
       -\tfrac12\log(1+e^{2h}),\qquad
       -\tfrac12\log(1+e^{-2h}).
\]
Their second minus first is \(h\).
They differ from \(-\max(h,0),-\max(-h,0)\), respectively, by the same quantity of absolute value at most \((\log 2)/2\).
Consequently their clipped difference differs from the clipping of \(h\) by at most \(\log 2\) and tends pointwise to \(h\).
Bounded convergence of the error gives \(s_T(Y')\rightarrow0\).
Scaling by two likewise gives
\[
                              s_T(X')\longrightarrow\log 2 .         \tag{4}
\]

### Incompatibility with the involution

If either \(D\) or \(D^{-1}\) belongs to \(\mathcal L\), then both belong to it and \(\ell(D)=0\).
To see this, adjoin a letter \(t\) implementing \(R\) in \(\Gamma\rtimes_R\mathbb Z\).
The identity \(D t= R(M)t R(M)^{-1}\) gives similarity to a unitary, and so does its inverse.
Apply [C1504 (1)](Yin_C_A1504_v1.md#statement) at zero to the one with integrable positive logarithm.
Its full logarithm is zero, giving the assertion by unitary invariance and inversion.
The original singular laws are preserved in this extension by right coset decomposition.

Applying \(\alpha\) to \(X'\) gives the exact equality
\[
           \alpha(X')=R(M) X^{-1} \alpha(M)^{-1}
                       =D (X')^{-1} \alpha(D).
\]
By (3), tracial invariance under \(\alpha\) and inversion of the singular law, we would have \(2s_T(X')\rightarrow 2\ell(D)=0\).
This contradicts (4) and proves (2).
The calculation uses the involution and the finite-period product together.
It requires no integrability assumption on \(M^{-1}\).

### The submodule criterion

To prove (A), normalize with \(M_1\) in place of \(M\), keeping the notation with primes and the column \(T_i\).
The identities of the period-three product, the column isometry and equality of the three coordinate laws still hold.
The hypothesis means that
\[
           M_1=a\beta(M_1)Y+b\beta^2(M_1) Z_2
                          \quad(a,b\in\mathcal L).
\]
Thus \(T_0=a T_1+b T_2\).
By the cyclic shift identity for the column, \(T_2\) is a left combination of \(T_0,T_1\) over \(\mathcal L\).
For \(Q=(T_0^*T_0+T_1^*T_1)^{1/2}\), the operators \(T_0Q^{-1},T_1Q^{-1}\) are contractions.
It follows that \(T_2 Q^{-1}\in\mathcal L\), hence so is
\[
                       Q^{-1}=\sum_i T_i^*(T_i Q^{-1}).
\]
This suffices for (3) and the proof of (4), since \(Q\) is a unit of \(\mathcal L\).
The similarity and involution argument above used no bound on either \(M\) or \(M^{-1}\) in reaching the contradiction with comparability.
It applies with \(M_1\), proving (A).
The assertion about all three containments follows by applying powers of \(\mathsf T\) to a hypothetical containment.

Finite sums and intersections of modules of this form are of the same form.
For generators \(a,b\) the sum is generated by \((a^*a+b^*b)^{1/2}\) by the isometric column argument for (2).
For the intersection put \(H=(a^{-1}(a^{-1})^*+b^{-1}(b^{-1})^*)^{1/2}\).
Then \(x a^{-1},x b^{-1}\in\mathcal L\) is equivalent to \(x H\in\mathcal L\) by using the coisometric row \(H^{-1}[a^{-1}\ b^{-1}]\) and its adjoint.
Thus \(H^{-1}\) generates the intersection.
If \(J=I\cap(\mathsf T I+\mathsf T^2 I)\) and \(x\in J\), write \(x=y+z\) with \(y\in\mathsf T I,\ z\in\mathsf T^2 I\).
Now \(y=x-z\) puts \(y\) in \(\mathsf T J\), and similarly \(z\in\mathsf T^2 J\).
This gives the containment in (A) for \(J\), and maximality follows by monotonicity.
The sums in the statement satisfy the same containment by \(\mathsf T^3=1\).

Any list as in (1) gives \(W\subseteq\mathsf T W+\mathsf T^2 W\).
Indeed shift its \(i\)-th term to coordinate zero by applying \(\beta^{-i}\) and multiplying on the right by the inverse of \(\beta^{-i}(Z_i)\).
The two other terms become \(\beta^k(b_{j,i+k}) Z_k\) for \(k=1,2\), by the cyclic recursion.
Conversely when \(M_1\in\mathcal L\), the displayed relation for \(M_1\) itself gives (1) with coefficients \(M_1,-a\beta(M_1),-b\beta^2(M_1)\).
The rotated coefficients are in \(I\) and include its generator.
Taking \(I=\mathcal L\) in the intersection construction gives the first expression for \(W_*\), since \(Z_2=(\beta^2 Y)^{-1}=2 R^{-1}(X)\).

To compute the generator, take the **unmodified** column \(T_i=Z_i P\), now \(P=(1+Y^*Y+Z_2^*Z_2)^{-1/2}\), and write \(T\) for that column.
The rows of \(I_3-TT^*\) satisfy (1), and their entries in the first position generate \(W_*\).
Indeed any \(x\in W_*\) occurs in that position in a row over \(\mathcal L\) killing \(T\), by the intersection formula.
Such a row is unchanged by multiplying it by \(I_3-TT^*\) on the right.
Conversely the first entry of each such row is in the intersection.
The sum of squared moduli in the first column of this projection is its first diagonal entry \(1-P^2\).
This is injective since \(Y\) is an affiliated unit.
The column argument proves (B).
Finally \(M_*^2=1-T_0^*T_0\) has the law of \(1-T_2^*T_2\), by cyclic symmetry.

### Loss for all the rows at the same scales

In this section assume the coefficients \(a_{j,i}\) are bounded.
For an injective contraction \(L\) put \(F_L(s)=\tau\mathbf1_{(0,e^{-s})}(|L|)\) for \(s\ge0\).
Let \(K=\|M\|\) and \(B_0=|Y|(1+|Y|^2)^{-1/2}\).
For the original ratio \(Y\) we have
\[
        \liminf_{T\rightarrow\infty}
             \int_0^T\min\{F_{M/(2K)}(s), F_{B_0}(T-s)\}\,ds
                        \ \ge\ d,\qquad d=\log 2 .                    \tag{5}
\]
In particular \(F_{B_0}(s)=O(1/s)\) forces \(F_{M/(2K)}(s)\ge c/s\) for all sufficiently large \(s\) and some \(c>0\).

For the proof use the graph construction above with \(Z_i\) in place of \(Z'_i\), again writing \(T_i\) for the coordinates, \(Q^2=T_0^*T_0+T_1^*T_1\) and \(A=T_0Q^{-1}, B=T_1Q^{-1}\).
This time \(Q^{-1}\) can be unbounded.
The same cyclic shifts applied to the original rows yield
\[
            T_2^*\beta^2(M^2) T_2\ \le\ 2K^2 Q^2.
\]
Indeed the terms at coordinate two have squared coefficient sum \(\beta^2(M^2)\), and those at coordinates zero and one have sums \(M^2,\beta(M^2)\), respectively.
For \(s\ge d\) the image under \(T_2\) of the spectral space of \(Q\) below \(e^{-s}\) is closed and has the same trace dimension, since \(T_2^*T_2=1-Q^2\) bounds the squared norm ratio from below by \(3/4\).
The norm of \(\beta^2(M)\) there is at most \(\sqrt{8/3}\, K e^{-s}<2K e^{-s}\).
Spectral subspace comparison therefore gives \(F_Q(s)\le F_{M/(2K)}(s)\).
For \(s<d\) the right side is one.

Write \(L_T(S)=\int_0^T F_S(s)\,ds=-s_T(S)\) for an injective contraction and \(\delta_T(S,Q)=L_T(S)+L_T(Q)-L_T(SQ)\).
As \(AQ,BQ\) have identical singular laws,
\[
      \delta_T(B,Q)-\delta_T(A,Q)=L_T(B)-L_T(A)=-s_T(Y)+o(1)
                                          \longrightarrow d .
\]
Here the scalar clipping computation for the two moduli applies without a bound on \(Q^{-1}\), and \(s_T(X)=0\) by the involution.
The law of \(|B|\) equals that of \(B_0\).
By [C1327 (2)](Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) the second defect is nonnegative, and the first is bounded by the integral in (5) with \(Q\) in place of \(M/(2K)\).
This proves (5).
Before replacing \(F_Q\) by its upper bound the same estimate gives (5) with \(M_*\), by the last equality of laws in the preceding section.
If \(F_{B_0}(s)\le C/s\) for large \(s\), the portion with \(s\le\eta T\) contributes at most \(C\eta/(1-\eta)\) for fixed \(0<\eta<1\) and all large \(T\).
Choose \(\eta\) so this is below \(d/4\).
Then \(T F_{M/(2K)}(\eta T)\ge d/2\) for all large \(T\), proving the pointwise assertion.

### Consequences for the actual numerator

Take an injective \(u\in\mathbb Z\Gamma\) with \(X=\alpha(u)^{-1}u\).
The row \((u,-2\alpha(u),0)\) satisfies (1).
Its ideal in (2) is \(\mathcal L u+\mathcal L R^{-1}(u)\), since \(\beta^{-1}\alpha=R^{-1}\).
Applying \(R\) to the conclusions as needed gives
\[
\boxed{\quad
      R^{-1}(u),\ R^2(u)\ \notin\ \mathcal L u+\mathcal L R(u).
      \quad}                                                         \tag{6}
\]
Indeed the first inclusion would put the original ideal inside its translate, and the second would put the twice translated ideal inside the once translated one.
The positive square root of \(u^*u+R(u)^*R(u)\) has divergent negative logarithm by (2), after applying \(R\) and comparing the coefficient \(4\) with \(1\) in the two Grams.
Every left combination of \(u,R(u)\) over \(\mathcal L\) fails to be a unit of that ring.
In particular any injective finite group-ring combination has divergent negative logarithm.
Under the global rank premise of C1943 this applies to every nonzero such group-ring combination.
By (6) there can be no relation on three successive translates with coefficients in \(\mathcal L\) and a unit coefficient at either end.

If \(F_{u/\|u\|}(s)=O(1/s)\), the joint tail for the column \((u,R(u))^{\mathsf T}\), scaled by any fixed positive constant to be contractive, has order \(1/s\).
Indeed \(F_{B_0}(s)\) is the high trace of \(2u^{-1}\alpha(u)=Y^{-1}\) above \(\sqrt{e^{2s}-1}\).
Splitting \(u^{-1}\) at \(\sqrt{e^{2s}-1}/(2\|u\|)\) bounds it by \(F_{u/\|u\|}(\tfrac12\log(e^{2s}-1)-\log 2)\) for large \(s\).
Use (5) for the single row and the comparison of the two Grams, with a fixed shift of logarithmic thresholds.
The upper bound follows from the first entry alone.

Suppose \(\Gamma\) is torsion-free, put \(H=\operatorname{Fix}_\Gamma(R)\), and let \(u\) be supported on at most two left cosets of \(H\).
One coset gives \(u=a p\), where \(a\in\Gamma\) and \(R(p)=p\).
Then \(R^2(u)=R^2(a)a^{-1}u\), contrary to (6).
For two distinct cosets write \(u=a p+b q\), with \(R(p)=p,\ R(q)=q\).
The elements \(g=R(a)a^{-1},\ h=R(b)b^{-1}\) are distinct since equality would give \(b^{-1}a\in H\).
The two cancellations
\[
          R(u)-h u=(g-h)a p,\qquad
          R(u)-g u=(h-g)b q
\]
put both \(p,q\) in \(\mathcal L u+\mathcal L R(u)\).
Indeed \(g-h\) is a unit of \(\mathcal L\), since \(g^{-1}h\) has infinite order and \(\log|1-e^{it}|\) is absolutely integrable on the circle by comparison with \(\log|t|\) near zero.
Thus \(R^2(u)=R^2(a)p+R^2(b)q\) belongs to the same ideal, again impossible.
This excludes two whole cosets even when both coefficient sums \(p,q\) might themselves have divergent negative logarithms.
More generally the same elimination applies to \(u=a p+b q\) with \(R\)-fixed bounded \(p,q\) whenever the coefficient matrix with rows \((a,b)\), \((R(a),R(b))\) is invertible over \(\mathcal L\), for \(a,b\in\mathcal L\).

### Separate tests on the least supporting coset

Take the assumptions of [C1943](Yin_C_A1943_v1.md#statement) and write \(\mathcal C=rB=A r\) for the least coset supporting \(X\).
We have \(A=\alpha(B)=rBr^{-1}\) and \(\alpha(\mathcal C)=\mathcal C^{-1}\), since \(\alpha(X)=X^{-1}\) and the inverse of an affiliated unit supported on \(r B\) is supported on \(B r^{-1}\).
Applying the same argument to the inverse proves minimality for that coset as well.
On the set of left cosets of \(B\) there is therefore an involution
\[
                \phi(gB)=\alpha(g)r B,
\]
since \(\alpha(B)r=rB\) and \(\alpha(r)r\in B\).
Let \(p_L\) be the portion of the original finite sum \(u\) on the coset \(L\).
Then
\[
                         \alpha(p_L)X=p_{\phi(L)} .                  \tag{7}
\]
In fact each term on the left lies on \(\phi(L)\), and summing gives \(u\).
To compare the cosets one can multiply on the right by a single affiliated unit over \(B\) making all the sums bounded.
For example if \(X=r x\) with \(x\) affiliated over \(B\), take \((1+x^*x)^{-1/2}\).
Then the bounded sums on distinct cosets have disjoint Fourier supports.
Hence (7) holds and the occupied cosets are a union of orbits.

For any such orbit \(\mathcal O\), take the rows \((p_{\phi(L)},-2\alpha(p_L),0)\) for \(L\in\mathcal O\).
The global rank premise makes every nonzero \(p_L\) injective.
Applying (2) to these rows and then applying \(R\) gives an ideal
\[
         I_{\mathcal O}=\sum_{L\in\mathcal O}
                        \big(\mathcal L p_L+\mathcal L R(p_L)\big)
\]
incomparable with \(R(I_{\mathcal O})\).
In particular there is an \(L\in\mathcal O\) with \(R^2(p_L)\notin I_{\mathcal O}\).
The preceding two-coset cancellation applied to that \(p_L\) shows that its support meets at least three left cosets of \(H\).
When \(J=B\), the inclusion \(\beta B\subseteq A\) and \(A=rBr^{-1}\) give \(\sigma B\subseteq B\) for \(\sigma=\operatorname{Ad}_{r^{-1}}\beta\).
Since \(\sigma^3=\mathrm{id}\) by C1943 this is equality, whence \(\beta B=A\) and \(R(B)=B\).
On writing \(L=gB\) the test then requires at least three left cosets of the fixed subgroup of \(R|_B\) in \(\operatorname{supp}(g^{-1}p_L)\).
Indeed for \(x,y\in L\) we already have \(x^{-1}y\in B\), so \(xH=yH\) precisely when \(x^{-1}y\in H\cap B\).
This restriction holds on every orbit separately, even when \(u\) occupies many left cosets of \(B\).

### A restriction on the right factor at any width

Use the [matrix \(C(u)\) of C1922 (4)](Yin_C_A1922_v1.md#a-finite-sufficient-condition-over-a-torsion-free-group).
Assume the actual division closure of \(\mathbb C\Gamma\) is a division ring, as follows from the rank premise used in C1943.
Suppose \(C(u)^{\oplus s}=UV\) over the complex group ring, of intermediate width \(r<3s\), with \(u\ne0\).
Then the regular nullity of \(C(u)\) is a positive integer at most one by the substitution in C1922, giving the two identities for \(X\) above.
One can also see this directly over the division ring by using the first two equations and the nonzero kernel of \(V\).

For a row \(j\) of \(V\) and a copy \(k\), consider its block of three entries \(a_i=V_{j,3(k-1)+1+i}\) with \(0\le i\le2\).
Form the matrix \(F\) over the division ring with \(F_{jk}=\sum_i a_i Z_i\).
Since the columns with the \(Z_i\) in one copy parametrize the full kernel of \(C(u)^{\oplus s}\), the image of this kernel under \(V\) is the kernel of \(U\) inside the image of \(V\).
Taking dimensions gives
\[
                    \operatorname{rank}F=\operatorname{rank}V-2s
                                               \le r-2s.              \tag{8}
\]
All ranks in (8) can be taken over the division ring.
Each nonzero block must give \(F_{jk}\ne0\) if its three rotated coefficients \(\beta^{-i}(a_i)\) generate a left ideal over \(\mathcal L\) comparable with its \(R\)-translate, by (2).
This includes every block having a unit of \(\mathcal L\) in any one position.
At \(r=2s\) every block must satisfy (1), so (2) applies also to the combined list of all nonzero blocks.
At general \(r\), any triangular submatrix on \(m\) rows and \(m\) copies with forced nonzero diagonal entries gives \(r\ge 2s+m\).
For instance it suffices that the corresponding blocks on one strict side of the diagonal vanish.

There is a counting consequence when each nonzero block forces a nonzero entry of \(F\).
Choose a smallest nonempty set of copies \(I\) on which the columns of \(F\) are dependent.
Such a set exists by (8).
For \(k=|I|\) the restricted matrix has rank \(k-1\), so the restriction of \(V\) to those \(3k\) columns has rank \(3k-1\).
Indeed its kernel is parametrized by the kernel on those \(k\) copies of \(F\), since zero output under \(V\) forces zero output under the original three-row equations.
Thus at least \(3k-1\) rows meet \(I\).
Every such row meets at least two copies in \(I\), since a dependence on a minimal set uses every column with a nonzero coefficient.
In particular \(k\ge2\) and at least \(6k-2\) nonzero blocks meet \(I\).

### Every maximal independent set of columns has logarithmic loss

There is a separate estimate for every width, including when none of the individual blocks can be ruled out.
It only uses the tail in C1922 and the kernel parametrization.
For the same factorization write \(\rho=\operatorname{rank}V\), \(\delta=3s-\rho>0\).
Select **any** \(\rho\) independent columns of \(V\) to form a matrix \(W_0\), and write \(V_0\) for the other \(\delta\) columns.
With the sum of the group traces on the \(\rho\) input coordinates,
\[
       \operatorname{Tr}_\Gamma\mathbf1_{(0,\|V_0\|e^{-t})}(|W_0|)
                \ \ge\ \frac{\delta\log 2}{6(t+2\log 2)}
                          \qquad(t\ge0).                            \tag{9}
\]
Thus even a single choice of independent columns carrying a full-size triangular minor with diagonal entries invertible over \(\mathcal L\) excludes a factorization.
It also suffices to find one such column selection whose supports after unitary row and column translations lie in a virtually locally indicable subgroup, by [C513](Yin_C_A0513_v1.md#statement).

Indeed take the omitted coordinates as free variables \(x\).
The selected coordinates of a kernel column of \(V\) are uniquely \(Lx\), with
\[
                W_0L=-V_0,\qquad L=-W_0^\dagger V_0 ,
\]
where \(W_0^\dagger=(W_0^*W_0)^{-1}W_0^*\).
Elimination over the division ring gives \(W_0L=-V_0\) and a left inverse for \(W_0\).
In particular \(W_0\) is injective on affiliated columns, \(W_0^*W_0\) is invertible there, and applying \(W_0^\dagger\) gives the displayed formula for \(L\).
The kernel lies in that of \(C(u)^{\oplus s}\).
At most one variable in each copy can be free, since all its coordinates are related by invertible multipliers.
For a free coordinate \(i\) the next cyclic coordinate is \(\beta^i(Y)\) times that free variable, regardless of the other variables.
Thus \(\delta\) distinct rows of \(L\), in the corresponding order, give a diagonal matrix with diagonal entries of the form \(\beta^i(Y)\).
In particular \(V_0\ne0\).
By [C1922 (3)](Yin_C_A1922_v1.md#two-equations-and-their-spectral-cost) the high trace of this diagonal matrix above \(e^t\) is at least the right side of (9).
Split \(W_0^\dagger\) at \(e^t/\|V_0\|\).
After multiplying by \(V_0\) and restricting rows, the low part has norm at most \(e^t\).
The high part has rank at most the left side of (9) by polar decomposition.
This proves (9) by spectral subspace comparison.
A triangular minor as above would give a left inverse with entries in \(\mathcal L\) by back substitution, putting the diagonal entries of \(L\) in \(\mathcal L\) in contradiction to the same tail bound.

For (9) alone, injectivity of \(u\) and a selection of columns \(W_0\) with zero regular kernel and the same regular rank as \(V\) suffice without the division premise.
Indeed the final support of \(W_0\) is dominated by that of \(V\) and has the same trace, so the two projections agree.
This gives \(W_0W_0^\dagger V_0=V_0\), yielding the same free variables on affiliated columns.
An arbitrary free coordinate in one copy then forces the product identity for \(X\) by the three substitutions around that copy, since the product starting there is the corresponding \(\beta\)-translate of \(\beta^2(X)\beta(X)X/8\).
Such selections always exist at \(r=2s\) with injective \(u\), since keeping any two columns in each copy of \(C(u)\) gives an injective submatrix by substitution, hence so does keeping them in \(V\).
These restrictions still leave open larger supports and factorizations for which all the indicated column selections have divergent logarithms.

## Current assessment

[Selected decision](#decision-reviewed-rotated-coefficients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:30 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Row ideals, the criterion (A) for affiliated generators, maximal ideal by inclusion among the indicated row ideals in (B), common scales, numerator, cosets, factor blocks and all column selections. |
| argument | [Argument](#argument) | Clipped multiplication, normalized column, similarity, sums and intersections, the sharp generator, positive spectral estimates, coset extraction and linear algebra of the right factor. |
| dependency | [C1922](Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Periodic equations, the two tails, the finite matrix with three rows, its kernel and width test. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Logarithmic determinant of a product of bounded units. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Absolute difference of logarithmic quantiles and the rank estimate for tails. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Logarithmic determinant at zero for affiliated similarity when both operators have integrable positive logarithm. |
| dependency | [C1327](Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | Nonnegative clipped product defect and the upper bound by the minimum of the two tail functions. |
| dependency | [C1943](Yin_C_A1943_v1.md#decision-reviewed-coset-period) | Least coset, the global rank premise and the representative with period three in the assertions for that coset. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Finite logarithms for the indicated translated column selections on virtually locally indicable subgroups. |

### Decision reviewed-rotated-coefficients

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:37 |
| status | proved |
| reason | I accept (A), (B) and (1)–(9) after R1926, taking \(t^{-1}xt=R(x)\) for the local generator in the similarity calculation. The maximal column assertion without the division premise retains the stated selection and injectivity conditions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Row ideals, the criterion (A) for affiliated generators, maximal ideal by inclusion among the indicated row ideals in (B), common scales, numerator, cosets, factor blocks and all column selections. |
| argument | [Argument](#argument) | Clipped multiplication, normalized column, similarity, sums and intersections, the sharp generator, positive spectral estimates, coset extraction and linear algebra of the right factor. |
| dependency | [C1922](Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Periodic equations, the two tails, the finite matrix with three rows, its kernel and width test. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Logarithmic determinant of a product of bounded units. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Absolute difference of logarithmic quantiles and the rank estimate for tails. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Logarithmic determinant at zero for affiliated similarity when both operators have integrable positive logarithm. |
| dependency | [C1327](Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | Nonnegative clipped product defect and the upper bound by the minimum of the two tail functions. |
| dependency | [C1943](Yin_C_A1943_v1.md#decision-reviewed-coset-period) | Least coset, the global rank premise and the representative with period three in the assertions for that coset. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Finite logarithms for the indicated translated column selections on virtually locally indicable subgroups. |
| review | [R1926](../audits/reviews/Yin_R_A1926_v1.md#finding) | Independent review of the clipped formula, the ideal criterion, every joint estimate, the numerator and all the width assertions. |

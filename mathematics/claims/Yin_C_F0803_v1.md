---
author: Yin
---

# Centered sparse indicators can prevent matching at every ordinary site

<a id="statement"></a>
<a id="bernoulli"></a>
## Why the support of the indicators does not suffice

For [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider [the reproduction (11)](Yin_C_F0800_v1.md#matching) and the [actual first matching equations](Yin_C_F0643_v1.md#matching) at a nonconstant strict numerator.
It adapts the [isolated-site obstruction](Yin_C_F0663_v1.md#dynamic) to a growing kernel.
A development agent for Yin obtained this example and the cyclic variant on 2026-12-27.
**Every** independent strict upper entry in **every** letter is a centered standardized Bernoulli variable divided by \(\sqrt n\).
All probabilities lie between \(d_n/n\) and \(2d_n/n\), with any \(d_n\rightarrow\infty\), \(d_n=o(\log n)\).
All signs of transposition are positive and the diagonals vanish.
There are choices of the parameters for which the failure below holds with probability tending to one and almost surely along the dyadic sizes under any coupling.
It concerns the full physical matching, even with arbitrarily many primary axes on the ordinary sites.
It gives no failure of Brown convergence.
There is also a [cyclic variant](#ordered) with the same obstruction for each nonzero level-independent restriction of the ordinary site space, with the level exceptions specified there.
Take the initial omission to include the deterministic sublinear set used below, and require the axes of the first matching to avoid that set.
Use the full middle forcing space on the ordinary nonreserved sites.

Use the same thirteen-letter matrices as in [the example with growing nullity](Yin_C_F0800_v1.md#example), replacing \(W_1\) throughout by
\[
           A=W_1-W_{14}+\sqrt 2\,(W_2-W_{15}).
\]
In particular \(X=W_2,\ Z=W_3,\ Y=A+\sum_{j=2}^{13}W_j\).
This does not change the span of the noise coefficients, since the original first coefficient is still present and subtracting \(\sqrt 2\) times that coefficient recovers the original second one.
The numerator is therefore still strictly expanding and inequivalent to constants, and every letter occurs in \(Y\) with a nonzero coefficient.
The free first entry is a semicircular element of variance six, so \(Q(s)\) is injective.
Indeed in [the Fock space realization](Yin_C_F0740_v1.md#pencil) the combination divided by \(\sqrt6\) is the sum of creation by the normalized coefficient vector and the adjoint creation operator, with the standard semicircle law.

<a id="argument"></a>
<a id="isolated"></a>
### Making the kernel exact on a growing set

Take \(F=[\lfloor n^{1/4}\rfloor]\) and use success probability \(p\) on every strict upper pair in every letter, except on the square \(F^c\) of the first letter, where we use \(q'\).
Choose both parameters in the open interval \((d_n/n,2d_n/n)\) as specified below.
At parameter \(p\), if \(M\) is the indicator, the entry is
\[
        \frac{M-p}{\sqrt{n p(1-p)}}
               =n^{-1/2}\big((v+v^{-1})M-v\big),\qquad
                                 v=\sqrt{p/(1-p)} .
\]
Use \(u=\sqrt{q'/(1-q')}\) at parameter \(q'\).
The input assumptions hold since the normalized entries are uniformly \(O(d_n^{-1/2})\).
[The concentration condition (1)](Yin_C_F0800_v1.md#conditions) holds without exceptional columns, for example with \(v_n=4\log n,\ \lambda_n=d_n/2\) eventually.
By [the graph estimate](Yin_C_F0800_v1.md#graph), (2) with \(t_n=\sqrt{\lambda_n}\) would hold at every fixed depth **for the graph of the successes**.

For the four letters in \(A\) require no success inside \(F\), at most one success across these letters and all the sites of \(F\) into each fixed site of \(F^c\), and fewer than \(n/3\) successes from \(F\) to \(F^c\) in total.
The three failure probabilities are respectively
\[
             O(|F|^2p),\qquad O(n|F|^2p^2),\qquad O(|F|p)
\]
by union bounds on edges or pairs and the first moment.
They tend to zero and are summable on the dyadic sizes.
Let \(K\subseteq F\) consist of those sites with no crossing success in any of the four letters.
Before the three restrictions this count is binomial with mean
\[
                     |F|(1-p)^{4(n-|F|)}=n^{1/4-o(1)},
\]
since different rows from \(F\) have disjoint crossing pairs.
With probability tending to one and summable dyadic error, \(|K|\) is at least half the mean by the variance bound.

On these events, \(\sqrt n A\) has zero rows and columns on \(K\).
On \(F\setminus K,F^c\) the remaining square has blocks
\[
           \begin{pmatrix}
              0 & (v+v^{-1})T\\
              (v+v^{-1})T^{\mathsf T} & A_0(u,v)
           \end{pmatrix}.
\]
The real \(T\) has nonzero rows with mutually disjoint supports, using fewer than \(n/3\) columns in total.
It consists of the indicator differences with the indicated coefficients in \(A\).
The entries of \(A_0\) are Laurent polynomials in \(u,v\) for fixed indicators.
Scale the first block rows and columns by \(1/(v+v^{-1})\) at positive real \(v\).
The determinant of the resulting square is a nonzero Laurent polynomial.
Indeed at \(u={\rm i},\ v=-{\rm i}\) in that polynomial the lower block is
\[
                  -2{\rm i}(\mathbf 1\mathbf 1^{\mathsf T}-I)
\]
of order \(m'=n-|F|\), since all the indicator coefficients vanish there.
The inverse of \(\mathbf 1\mathbf 1^{\mathsf T}-I\) is \(-I+\mathbf 1\mathbf 1^{\mathsf T}/(m'-1)\).
Its compression by \(T,T^{\mathsf T}\) is strictly negative definite on the real row coordinates by Cauchy–Schwarz, since every vector \(T^{\mathsf T}x\) uses fewer than \(m'-1\) positions and \(T^{\mathsf T}\) is injective.
This gives an invertible Schur complement, including the empty case.
The substitution at the complex values is made only after the factors \(v+v^{-1}\) have been removed from the off-diagonal blocks.

At this size take the product of those nonzero polynomials for every admissible pattern of indicators, of which there are finitely many.
A nonzero Laurent polynomial cannot vanish on an open rectangle of positive real arguments, by clearing the powers and applying the one-variable identity successively.
Choose \(p,q'\) in the stated interval so the product is nonzero.
They are deterministic and the probability bounds hold uniformly in this choice.
We have proved \(\ker A=\mathbb C^K\) on the events above.
If \(E\) inserts those site coordinates, then \(\ker Q\) consists of \((E t,0,0,0)\), while \(\ker Q^*\) has column basis
\[
                L=\begin{pmatrix}E\\-X E\\Y X E\\-Z Y X E\end{pmatrix}.
\]
For every \(i\notin F\) we have exactly
\[
                      (X E)_{i,:}=-v\,\mathbf 1^{\mathsf T}/\sqrt n .  \tag{12}
\]
Indeed all indicators in the second letter from \(K\) to these sites vanish.
The deterministic term in the centered indicator has survived on every one of these rows.

<a id="obstruction"></a>
### Failure on the full physical columns

Use the [initial unprojected slots](Yin_C_F0659_v1.md#slots) and require the [initial omission](Yin_C_F0623_v1.md#certificates) to contain \(F\), which is permitted since its size is sublinear.
The full middle group is the nonconstant type.
Use the original equation order \((r,(x,y),w)\) of [the bordered matrix](Yin_C_F0621_v1.md#border), undoing all fixed channel changes.
For the right solution of one circular Gaussian middle probe on the ordinary nonreserved sites \(O_1\), its first group is
\[
                       r=L t,\qquad
                       \mathbf 1^{\mathsf T}t\ne0                    \tag{13}
\]
almost surely at almost every regular level.

To verify the second assertion, allow arbitrary ordinary forces on all middle coordinates.
Undoing the triangular changes gives zero source in the equation for \(r\), arbitrary middle source \((b_x,b_y)\) on these sites by invertibility of the middle change, and possibly an extra source in the last equation still supported there.
That extra source is perpendicular to \(\ker Q\), so the condition on \(y\) is unchanged.
Transversality forces the border term to vanish.
The middle equations give
\[
       Bx+Qy-b_y=Lt,\qquad y\perp\ker Q,\qquad
       x=(R_n-z)^{-1}(b_x-CQ^\dagger b_y),\qquad
       t=(L^*L)^{-1}L^*(Bx-b_y).
\]
Take \(b_x=0\) and \(b_y\) a single site coordinate in the second denominator channel at a site of \(O_1\).
As \(z\) tends to infinity the displayed rational formula for \(\mathbf 1^{\mathsf T}t\) tends to
\[
                -\frac{v}{\sqrt n}\,
               \mathbf 1^{\mathsf T}(L^*L)^{-1}\mathbf 1\ne0
\]
by (12).
Thus the functional on the middle forces is nonzero except at finitely many levels, also after the invertible channel changes on the regular sets.
The independent Gaussian probe gives (13) by integration over levels.
This argument uses the full nonconstant middle group and no continuity of an entry law.

At every \(h\notin F\), \(r_1(h)=0\).
On the first diagonal group the normalized noise generators of \(Q^*\) preserve the subspace with first channel zero and act there by strictly lower triangular matrices, in the displayed order of \(L\).
Indeed the substitution is lower triangular with invertible diagonal, and on this subspace each noise is strictly lower triangular.
The drift generators on the subspace are lower triangular.
Consequently every stable ideal word combination vanishes there, including after auxiliary amplification.
The full normalized products restrict to those of this diagonal group on taking its first output in the original equation order, since the first equation is independent of the later groups before bordering.
Undoing the channel changes conjugates the input actions and preserves this assertion.
Thus the first group of \(N_* D' S_h\) in the original output coordinates vanishes for each \(D'\in\mathcal V\), on the indicated right column of the stack.
But for every marked letter the third channel in that group of \(N_* S_i\) is the nonzero coefficient of that letter in \(Y\) times \(v\mathbf 1^{\mathsf T}t/\sqrt n\) at every \(i\notin F\).
This disproves the reproduction there with ordinary primary sites by [the stable factorization (3)](Yin_C_F0800_v1.md#paths), regardless of the coefficient bound.

In fact the [homogeneous first matching](Yin_C_F0636_v1.md#statement) itself fails at every ordinary comparison site.
Use any nonempty list of primary centers in \(O_1\), with any first axes avoiding \(F\).
Write \(G\) for the actual bordered inverse in the changed coordinates, \(f\) for the inserted probe, \(\delta=R_h G f\) for the stacked primary coordinates and \(\dot H=E_h\alpha_x+\beta_xR_h\) for the combined increment in a direction \(x\) on the axes.
Here \(x\) denotes the direction, distinct from the output variable above.
The common conditions give \(\alpha_xG f=0,\ R_hG\beta_x=0\).
Thus the source \(\beta_x\delta\) is \(\dot H G f\).
Write \(r'\) for the first group of \(G\beta_x\delta\) on undoing the channel changes.
Its equation has right side \(\dot Q^* r\), where the dot denotes complex-linear variation of the coefficients in the selfadjoint letters.
The first two channels of this right side vanish, since \(\dot A E=\dot X E=0\).
In particular it is perpendicular to \(\ker Q\), so the border term vanishes by transversality.
The first two equations are now
\[
                    A r'_1=0,\qquad X r'_1+r'_2=0.
\]
Hence \(r'_1=E t'\) and \(r'_2=-X E t'\) for some \(t'\).
The common condition \(R_hG\beta_x=0\) forces \(r'\) to vanish at each primary center.
By (12) one such center already forces \(\mathbf 1^{\mathsf T} t'=0\).
It follows that \(r'_2(i)=0\) for every \(i\notin F\).
The third channel at the first group of the required matching equation with first coordinate \(\xi_0\) therefore reads
\[
           0=\xi_0\,Y_*\, v\mathbf 1^{\mathsf T}t/\sqrt n ,
\]
where \(Y_*\ne0\) is the coefficient of the mark in \(Y\).
This forces \(\xi_0=0\) by (13).
The row extracting that coordinate violates the first condition of [the marked coordinate test](Yin_C_F0635_v1.md#statement) on every comparison site in \(O_1\).
All these assertions are conditional only on the indicated support and ordinary tests, with the original almost sure Gaussian qualifications.
In particular a sparse graph of the Bernoulli indicators cannot replace (2) in this argument.
This does not exclude other spectral comparisons or changes of the physical system.

<a id="ordered"></a>
### Testing separate site subspaces for successive letters

There is a variant in which the same obstruction survives every nonzero level-independent restriction of the ordinary site space, even with separate choices of the restriction for different letters.
This addresses a possible use of [ordered derivative tests on smaller domains](Yin_C_F0781_v1.md#statement).
It concerns the attempt to verify them by this full first matching.
It does not assert that the derivative bounds in those tests are false.

Keep the preceding probabilities and construction on letters one through four and fourteen and fifteen.
Only on letters five through thirteen now use deterministic probabilities \(p_{j,ih}\) allowed to vary independently in \((d_n/n,2d_n/n)\).
We choose these before sampling at each size.
The isolation event, kernel formulas and (12) are unaffected, and the graph of all the indicators has the same degree bound in expectation.

Use the notation of (13) and define
\[
             b=\mathbf 1^{\mathsf T}(L^*L)^{-1} L^* B .
\]
On every pattern of indicators satisfying the preceding events, the new probabilities can be chosen so that
\[
             b,\ b R_n,\ \ldots,\ b R_n^{n-1}
                           \quad\text{span }\mathbb C^{1\times n}.     \tag{C}
\]
To prove this fix the first four and last two letters at any such pattern.
Regard the other nine real symmetric zero-diagonal matrices as free real variables.
With \(\ker Q\) fixed, \(Q^\dagger=(Q^*Q+\pi_{\ker Q})^{-1}Q^*\), by the singular value decomposition.
Thus the determinant in (C) is a rational function with nonvanishing denominators on these variables.

Adapt the [path witness for a simple kernel](Yin_C_F0663_v1.md#dynamic) as follows.
Take the letter carrying \(E_{11}\) equal to the adjacency matrix of the path \(1,2,\ldots,n\), and first set the other eight matrices to zero.
Choose \(h\in K\) for which the component of \(\mathbf 1^{\mathsf T}(L^*L)^{-1}\) indexed by \(h\) is nonzero.
Such a component exists by invertibility.
Now set the letter carrying \(E_{21}\) equal to \(\epsilon(e_he_n^{\mathsf T}+e_ne_h^{\mathsf T})\) for a sufficiently small nonzero real \(\epsilon\).
The selected component stays nonzero by continuity, even though \(Y\) and \(L\) may have changed.
We still have \(C=0\) in the realization and \(R_n\) equals the path adjacency matrix.
Only the first denominator channel of \(B\) is nonzero.
Since \(n\notin K\), \(L^*B\) has just the row at \(h\) with entry \(\epsilon\) in column \(n\).
Thus \(b\) is a nonzero multiple of \(e_n^{\mathsf T}\), and its successive products in (C) are independent by reaching one further vertex at each step.

For each pattern of the remaining indicators, varying the probabilities varies their normalized real matrix entries independently in open intervals.
Indeed in the coordinate \(w=\sqrt{p_{j,ih}/(1-p_{j,ih})}\) each is \(1/(w\sqrt n)\) or \(-w/\sqrt n\).
The nonzero rational determinant therefore stays nonidentically zero in the \(w\)'s for that pattern.
Clear denominators and take the finite product over **all** the patterns, also over the original letters subject to the isolation and count events.
The same nonvanishing argument as before (12) gives deterministic probabilities satisfying (C) simultaneously.
No choice made using the indicators replaces the sampling law.

For any nonzero subspace \(U'\subseteq\mathbb C^{O_1}\) fixed over the levels, take a nonzero vector \(a\in U'\), extended by zero to all sites.
By (C) and expansion at infinity,
\[
                         b(R_n-z)^{-1}a
\]
is not the zero rational function.
With middle source \((a,0)\) it equals \(\mathbf 1^{\mathsf T}t\).
The undoing of the channel changes permits all middle forces on \(U'\) at each regular level, since those changes act on channels and the induced last source is still perpendicular to \(\ker Q\).
Consequently at almost every regular level the functional is nonzero on the full middle group over \(U'\).
Some unit-ball source there violates the matching at every comparison site as before.
For any fixed finite list of subspaces the assertion holds for all of them at the same levels outside a finite exceptional set depending on the list and sample.
A site subspace of codimension \(o(n)\) in the full site space can first be intersected with \(\mathbb C^{O_1}\).
This conclusion is simultaneous over choices of the list in the sense that each choice has its own level exceptions.
It is the full middle forcing space on these sites which is tested.
Allowing level-dependent subspaces or using estimates only on selected contractions of the matching equations would require another argument.

## Current assessment

[Selected decision](#decision-sparse-indicators-reviewed)

## Assessment history

### Decision sparse-indicators-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:06 |
| status | open |
| reason | The proposed obstruction uses growing nullity and a cyclic restriction on ordinary axes. The dependence of exceptional levels on each restriction and the force obstruction need independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Failure of first matching](#statement) | Centered sparse Bernoulli laws with growing nullity and obstructions at every ordinary site and in the indicated restrictions. |
| argument | [Kernel](#argument) | Isolation, finite polynomial choice across all patterns, and the precise kernel on the stated events. |
| argument | [Actual matching](#obstruction) | Full unprojected columns, impossibility for a nonzero first coordinate and the role of the specified omission. |
| argument | [Restricted domains](#ordered) | Cyclicity of an output functional and the dependence of level exceptions on the chosen subspaces. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations and the almost sure problem. |
| dependency | [the reproduction (11)](Yin_C_F0800_v1.md#matching) | First reproduction on the sample at ordinary sites. |
| dependency | [actual first matching equations](Yin_C_F0643_v1.md#matching) | Actual simultaneous matching conditions. |
| dependency | [path witness for a simple kernel](Yin_C_F0663_v1.md#dynamic) | Isolated-site counterexample and polynomial path witness for the strengthened obstruction. |
| dependency | [the example with growing nullity](Yin_C_F0800_v1.md#example) | Original thirteen-letter family and the meaning of the spectral assertion. |
| dependency | [the Fock space realization](Yin_C_F0740_v1.md#pencil) | Free semicircle law of the specified real linear combination. |
| dependency | [The concentration condition (1)](Yin_C_F0800_v1.md#conditions) | Concentration and support graph conditions under test. |
| dependency | [the graph estimate](Yin_C_F0800_v1.md#graph) | Degree calculation for the success graph alone. |
| dependency | [initial unprojected slots](Yin_C_F0659_v1.md#slots) | Full physical Gaussian forces and absence of an initial kernel projection. |
| dependency | [initial omission](Yin_C_F0623_v1.md#certificates) | Permitted sublinear initial site exclusions. |
| dependency | [the bordered matrix](Yin_C_F0621_v1.md#border) | Original three-block equations before changing the channel coordinates. |
| dependency | [the stable factorization (3)](Yin_C_F0800_v1.md#paths) | Final stable noise action on the chosen ordinary primary sites. |
| dependency | [homogeneous first matching](Yin_C_F0636_v1.md#statement) | Two first equations and homogeneous conditions used on the actual axes. |
| dependency | [the marked coordinate test](Yin_C_F0635_v1.md#statement) | Test on the first coordinate in each kernel. |
| dependency | [ordered derivative tests on smaller domains](Yin_C_F0781_v1.md#statement) | Interpretation for possible uses of shorter domains, without refuting the derivative inequality. |

### Decision sparse-indicators-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:11 |
| status | proved |
| reason | The review verifies that the obstruction forces the first coordinate of the matching system to vanish on the indicated ordinary sites. In the cyclic case the exceptional levels are allowed to depend on the finite list of subspaces. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Failure of first matching](#statement) | Centered sparse Bernoulli laws with growing nullity and obstructions at every ordinary site and in the indicated restrictions. |
| argument | [Kernel](#argument) | Isolation, finite polynomial choice across all patterns, and the precise kernel on the stated events. |
| argument | [Actual matching](#obstruction) | Full unprojected columns, impossibility for a nonzero first coordinate and the role of the specified omission. |
| argument | [Restricted domains](#ordered) | Cyclicity of an output functional and the dependence of level exceptions on the chosen subspaces. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations and the almost sure problem. |
| dependency | [the reproduction (11)](Yin_C_F0800_v1.md#matching) | First reproduction on the sample at ordinary sites. |
| dependency | [actual first matching equations](Yin_C_F0643_v1.md#matching) | Actual simultaneous matching conditions. |
| dependency | [path witness for a simple kernel](Yin_C_F0663_v1.md#dynamic) | Isolated-site counterexample and polynomial path witness for the strengthened obstruction. |
| dependency | [the example with growing nullity](Yin_C_F0800_v1.md#example) | Original thirteen-letter family and the meaning of the spectral assertion. |
| dependency | [the Fock space realization](Yin_C_F0740_v1.md#pencil) | Free semicircle law of the specified real linear combination. |
| dependency | [The concentration condition (1)](Yin_C_F0800_v1.md#conditions) | Concentration and support graph conditions under test. |
| dependency | [the graph estimate](Yin_C_F0800_v1.md#graph) | Degree calculation for the success graph alone. |
| dependency | [initial unprojected slots](Yin_C_F0659_v1.md#slots) | Full physical Gaussian forces and absence of an initial kernel projection. |
| dependency | [initial omission](Yin_C_F0623_v1.md#certificates) | Permitted sublinear initial site exclusions. |
| dependency | [the bordered matrix](Yin_C_F0621_v1.md#border) | Original three-block equations before changing the channel coordinates. |
| dependency | [the stable factorization (3)](Yin_C_F0800_v1.md#paths) | Final stable noise action on the chosen ordinary primary sites. |
| dependency | [homogeneous first matching](Yin_C_F0636_v1.md#statement) | Two first equations and homogeneous conditions used on the actual axes. |
| dependency | [the marked coordinate test](Yin_C_F0635_v1.md#statement) | Test on the first coordinate in each kernel. |
| dependency | [ordered derivative tests on smaller domains](Yin_C_F0781_v1.md#statement) | Interpretation for possible uses of shorter domains, without refuting the derivative inequality. |
| review | [Independent review](../audits/reviews/Yin_R_F0807_v1.md#finding) | Independent review of the ordinary matching obstruction and its cyclic variant. |

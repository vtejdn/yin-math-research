---
author: Yin
---

# Matching the observed channels when every letter enters the denominator

The [mixed derivative](Yin_C_F0636_v1.md#statement) compares two members at a center \(i\) if the first group of variables can reproduce two site values of the original solutions.
When the marked letter enters \(Q\), those values include auxiliary coordinates which can be arbitrarily large.
We use distinct primary centers for the first group and vary several colors there.
We select the centers so their **actual solution columns** span the columns at all but a small fraction of the comparison sites, with bounded coefficients at one level and subexponential cost on a disk.
The targets for the first group are then fixed channel matrices times those coefficients.
The second group uses a single center and the [lifted middle targets](Yin_C_F0631_v1.md#statement).

<a id="statement"></a>
## Two sufficient conditions for the full sequence

Use the [single strict numerator and array hypotheses](Yin_C_F0633_v1.md#statement) in [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
In particular \(M_z=\left(\begin{smallmatrix}D-z&C\\ B&Q\end{smallmatrix}\right)\) is generically strictly expanding, has active noise and is inequivalent over \(F=\mathbb C(z)\) to a constant tuple.
Keep the [signed separation condition](Yin_C_F0561_v1.md#statement) for \(M_z\), also when working on a deterministic subsequence.
Write \(A\) for the physical pencil \(\mathcal H\) of the [square projection system](Yin_C_F0624_v1.md#pencil), \(a\) for its order, \(A_j\) for its coefficients, and \(A_0\) for its drift.
Use any fixed strict flag of \(Q^*\) over \(\mathbb C\), where the adjoint acts on the coefficients in the selfadjoint letters.

Suppose first that **every strict diagonal factor of \(Q^*\) has a nonzero noise coefficient**.
Either of the following additional conditions suffices.

1. For each ordered pair of noisy strict factors \(P,C'\) in the flag of \(A\), including equal factors, test every sign pattern \(\sigma\) giving an equivalence
   \[
    (C'_0)^{\mathsf T}T=H P_0,\qquad
    (C'_j)^{\mathsf T}T=\sigma_j H P_j\quad (j>0)
   \]
   by invertible \(T,H\) over \(F\).
   The sizes and active sets must agree for an equivalence.
   For each such pattern require
   \[
    \liminf_n\ \min_{|\lambda_i|=1}
     n^{-2}\sum_{i\ne l,\,j:\,P_j\ne0}
       \big(1-\operatorname{Re}(\sigma_j\bar\lambda_i\lambda_l\rho_{il,j})\big)>0,
          \qquad \rho_{il,j}=n\mathbb E[(W_j)_{il}^2].
                                                               \tag{1}
   \]
   For the two copies of \(M_z\) in this test one already has (1) by hypothesis.
   No signed equivalence between \(M_z\) and a constant factor is possible.
2. There are deterministic unit scalars \(\lambda_i\) and signs \(\sigma_j\) such that, with \(\Lambda=\operatorname{diag}(\lambda_i)\),
   \[
                 \overline{W_j}=\sigma_j\Lambda W_j\Lambda^*
                           \qquad\text{almost surely}                 \tag{2}
   \]
   for all active letters of \(A\), including their diagonals.
   The scalars and signs may vary with the size.
   In this case the two lists of solutions can be put in a single equation with the original letters.
   The constant factors need no separation in this case.

Under these conditions
\[
    \mu_{D(W)-C(W)Q(W)^\dagger B(W)}
       \Longrightarrow \mu^{\mathrm{Br}}_{D(s)-C(s)Q(s)^{-1}B(s)}
                            \qquad\text{almost surely}.               \tag{3}
\]
This includes singular sizes, arbitrary cross-size coupling under (L-off) and (D-trunc), the affiliated free inverse of the injective \(Q(s)\), eigenvalue weights \(1/(mn)\) and normalized channel trace for output order \(m\).
The same means and centered potential conclusions as in [the theorem with a letter outside \(Q\)](Yin_C_F0637_v1.md#statement) follow.
In both cases the nonzero noise hypothesis on every diagonal factor can be replaced by the following algebraic test.
There is a [version using only some simple types](#fewer) and a [reduction of the denominator](#reduction) when the two kernels admit smaller representations.

<a id="argument"></a>
<a id="actions"></a>
## Channel actions needed for the comparison

Choose any marked letter \(*\) active in \(M_z\).
In case 1 take each of the two tuples \(N=A,A^{\mathsf T}\) separately.
In case 2 take one tuple of order \(2a\),
\[
       N_j=\operatorname{diag}(A_j,\sigma_j A_j^{\mathsf T}),
                     \qquad \sigma_0=1 .
\]
Work for each sign pattern in use, of which there are only finitely many.
Fix an invertible substitution \(U=\sum_{j\ge0} N_j\otimes U_j\) of auxiliary order \(b_0\), \(U_0=I\), over \(F\).
Such a substitution exists by the [amplification argument](Yin_C_F0623_v1.md#active), using a common amplification and the intersection of finitely many nonempty Zariski open sets also for the signed and transposed tuples.
For auxiliary matrix units \(E_{rs}\) let
\[
      L_{j,rs}=U^{-1}(N_j\otimes E_{rs}),\qquad
      \mathscr A=\operatorname{alg}_F\{L_{j,rs}\},\qquad
      \mathscr I=(L_{j,rs}:j>0)
\]
with the two-sided ideal in \(\mathscr A\).
The powers of this ideal stabilize by finite dimension.
Write \(\mathscr I_\infty\) for the stable power and \(\mathcal T(N)\) for the span of all channel blocks of \(D' U^{-1}\), \(D'\in\mathscr I_\infty\), taking blocks in the auxiliary coordinates.
All the spaces and finite choices of bases here specialize on compact regular charts after finitely many exclusions, by using bases from words and clearing their minors.

Our sufficient test for the chosen \(*\) is the existence, for every indicated \(N\), of maps \(K_j\in\mathcal T(N)\) with
\[
                    N_* \sum_{j>0} K_j N_j=N_* .                      \tag{4}
\]
In case 2 the actions on the two summands must come from the **same** \(K_j\) for each \(j\).
Zero noise coefficients can always be omitted.
Solutions over \(F\) have bounded norm on regular compact sets after excluding their finitely many poles.

To see why all noisy diagonal factors suffice, use the upper triangular flag and the normalized actions on its strict factors.
On each factor the stack of the normalized noise generators is injective by [strict expansion and amplification](Yin_C_F0424_v1.md#pairs).
Consequently one can take a sum of left multiples of those generators giving identity on every diagonal factor simultaneously.
Indeed prescribe the left multipliers separately on one representative of each simple type by [simultaneous density](Yin_C_F0490_v1.md#density), and use the same generator relations on isomorphic copies.
The linear prescription for identity descends to \(F\) by elimination.
The resulting upper triangular element is invertible, with inverse in \(\mathscr A\) by the characteristic polynomial.
Thus identity itself is a sum \(\sum D_{j,rs} L_{j,rs}\) over \(j>0\) with \(D_{j,rs}\in\mathscr A\).
In particular \(\mathscr I_\infty=\mathscr A\).
Taking its first diagonal auxiliary block gives \(\sum K_j N_j=I\), proving (4).

<a id="prescription"></a>
## Prescribing the larger space of actions

The single-list assertion below for the combined tuple in case 2 uses exact phases (2) and does not require signed separation of the numerator.
The last second-axis prescription in the convergence proof does use that separation in both cases.

Use the [ordinary sites, available sparse sources and Gaussian enlargement](Yin_C_F0631_v1.md#gaussian).
For a tuple \(N\) of order \(d\) take the identity drive of width \(d\).
At each primary axis this means solving the physical equations for the scalar sparse source times every coordinate vector, with arbitrary corrections in the allowed columns.
Use the support and least stretch conditions of [the simultaneous prescription](Yin_C_F0631_v1.md#statement).
In case 1 the two lists can be prescribed simultaneously on
\(\mathcal T(A)\oplus\mathcal T(A^{\mathsf T})\) under (1).
In case 2 use the single list on \(\mathcal T(N)\) after the change of phases in (2).
With \(s_0\) arbitrary common homogeneous scalar conditions take at least \(4a^2+s_0\) axes.
Almost surely eventually, on the indicated regular compact sets, the right inverse on the specified target space costs at most \(\exp(C(\log n)^3)\) at all but \(\eta n\) available sites for each list and constraint, for every fixed \(\eta>0\).
We verify the changes to the earlier proofs because their statements only prescribe actions generated by the nonconstant factor.

First use the [one-orientation scalar estimate](Yin_C_F0626_v1.md#linear) with \(\mathcal T=\mathcal T(N)\).
The trace on \(d\) copies sees the whole indicated space at the source test (7) there.
In fact every \(D'\in\mathscr I_\infty\) is a sum of words containing arbitrarily many noise generators, so the trace multiplied by \(D'\) belongs to the final input row space after the successive removals of the common noise kernel.
The output row space contains that row multiplied further by \(U^{-1}\), as in [the quotient calculation](Yin_C_F0623_v1.md#active).
For the identity drive, (7) therefore tests all the contractions of the coefficient row at each axis with the blocks defining \(\mathcal T\).
Choosing a finite basis controls the row norm restricted to this space.
The uniform upper test, recurrence and separation of the sparse sources from the omitted column space used in (5)–(7) there require only the fixed invertible substitution, the final quotient with zero common noise kernel, and those same source conditions.
They apply also to the direct sum \(N\) of case 2.
This proves (5) there with the enlarged target, also with any fixed positive observation fraction as used in the [transport of sources](Yin_C_F0631_v1.md#transport).

For clarity, the amplified space of matrices with every auxiliary block in \(\mathcal T\) is \(\mathscr I_\infty U^{-1}\).
Indeed \(\mathscr A\) contains all \(I\otimes E_{rs}\) by the substitution, and the conjugate algebra \(U\mathscr A U^{-1}\) contains them as well, by summing \((N_j\otimes E_{rs}U_j)U^{-1}\).
Thus multiplication on either side by these units preserves \(\mathscr I_\infty U^{-1}\).
It follows by multiplying on the left by \(U\) that the coefficient image span of this input space is its image by the substitution, of equal dimension.
Here inclusion of every image follows from stability under \(L_{j,rs}\), and the reverse inclusion follows by summing the coefficients with the \(U_j\).
In particular the unamplified equal pair consists of \(\mathcal T\) and \(\sum_{j\ge0}N_j\mathcal T\).
The drift adds no output direction.
Indeed a functional annihilating the noise images agrees after composition with \(U\) on this amplified space with its composition with the drift alone.
That composition vanishes on the image of each normalized noise generator.
Using \(L_{0,E}=I\otimes E-\sum_{j>0}U^{-1}(N_j\otimes U_j E)\), it vanishes on all words containing a noise generator applied to the space.
Here \(L_{0,E}=U^{-1}(N_0\otimes E)\).
Those images span the space since \(\mathscr I\mathscr I_\infty=\mathscr I_\infty\).
This proves the drift inclusion used in [the fresh column test](Yin_C_F0626_v1.md#rectangle).

This already gives the one-orientation assertion by the [exact correction](Yin_C_F0626_v1.md#failure) and [interpolation rank comparison](Yin_C_F0626_v1.md#rank).
The old equations there use the full tuple repeated on the \(d\) source columns of each axis.
It still has nullity \(o(n)\) uniformly on the regular compact set by [the same weak singular comparison](Yin_C_F0626_v1.md#variables), since transposition with the change of signs in (2) gives an equivalent transposed evaluation.
The correction on each axis uses a basis vector of the new \(\mathcal T\), and all its coefficient images remain in the fresh span by the drift inclusion.
The gain in (18) there is the number of axes minus \(d^2-1+s_0\) per offending site, at least one.
The common Gaussian columns are allowed as in the cited enlargement.
More explicitly, after multiplying the transpose solution by \(\Lambda^*\) the conjugated omitted input ranges are the original ranges by (2).
The projected-system Gaussian columns needed on the two sides are from disjoint groups \(U_{\rm border},G_Y,S_w,S_\xi\) and \(\bar V_{\rm border},\bar G_X,\bar T_w,\bar T_\xi\) in the notation of the square system.
Multiplication of the second group by deterministic phases preserves independence and the masked Gaussian laws.
Use the union of the two lists for availability in this argument and intersect with the original set of available sites.
This loses \(o(n)\) sites and uses only the same data exposed before the interior marks.

<a id="separation"></a>
### The two lists under the pairwise separation condition

For case 1 we justify the [joint scalar test](Yin_C_F0631_v1.md#row) with both enlarged spaces.
The [normalized realization](Yin_C_F0631_v1.md#balanced) of the second observation and its [localized inverse estimate](Yin_C_F0631_v1.md#observability) are unchanged.
The first restricted tuple now acts on the copies of \(\mathcal T(A)\) and its coefficient image space.
It has an invertible substitution by the equal-pair calculation above and the noise images span its output.
The [source transport](Yin_C_F0631_v1.md#transport) uses just the one-orientation scalar estimate with these images.
Indeed the sources varied in (6) there are arbitrary sources for this restriction, and their outputs on the fresh rows are killed by the annihilator of the fresh span.
The count for the projected old equations loses the same number of independent coordinates in that proof.
The [input transport](Yin_C_F0631_v1.md#inputs) and [limiting equations (12)](Yin_C_F0631_v1.md#graph) use the invertible substitutions and the observability of the second tuple.
Up to identifying the strict quotient, the argument there uses strict expansion only on the chosen diagonal factor of the second tuple.

For the identification, every simple quotient of the restriction in this proof is a simple type of the original tuple.
Indeed the amplified restriction is a submodule of copies of the original representation, and a simple subquotient occurs in the full flag by the [faithful representation argument](Yin_C_F0631_v1.md#notation).
This persists at regular limiting levels by the same finite word bases.
The quotient appearing in (12) has active noise, since the noise images of the restriction span the whole output.
Thus, up to fixed choices of representatives, the nonzero equations give strict tuples \(P\) and \(V=(C')^{\mathsf T}\), of equal order and with the same active letters, and invertible maps satisfying
\[
       V_0 R_i=D_i P_0,\qquad
       V_j R_l=\rho_{il,j}D_i P_j,\qquad |\rho_{il,j}|=1
                                      \quad(j\text{ active})
\]
in the limit.
The maps are essentially bounded by fixing one typical invertible map on the other side and using the joint noise margins.
As in the last paragraph of the limiting argument, selecting the fixed sections of the quotient and truncating beyond these essential bounds gives bounded maps on the finite samples with positive limiting mean squared norm on the output side.
The mean squared errors of both equations and the averages of \((1-|\rho_{il,j}|^2)\|D_iP_j\|^2\) tend to zero.

For these two possibly different tuples the [three-site argument](Yin_C_F0424_v1.md#triangles) still applies.
Here are the changes.
Use good edges in both orders and \(u_{il,j}=\rho_{il,j}/|\rho_{il,j}|\), taking one at zero.
At a good reference site with output map bounded away from zero, a good triangle and its reverse give in the limit
\[
              V_j R=\sigma_j D P_j,\qquad V_0R=D P_0 .
\]
In fact the two products of the phases are conjugates, and one choice first gives an intertwining pair between strict tuples with phase multiples of their coefficients.
Both maps are invertible by [the pair calculation](Yin_C_F0424_v1.md#pairs), forcing the conjugate products to agree and be signs on every active letter.
For another good site compare through a common good neighbor.
With \(R',D'\) the corresponding limits we get \(V_j R'=v_j V_j R\) and \(D'P_j=v_j D P_j\) with the same unit \(v_j\) by reflection.
Indeed \(V_j R'R^{-1}=v_j V_j=D'D^{-1}V_j\) by the reference relation.
Hence \(R'R^{-1},D'D^{-1}\) intertwine \(V\) with itself, including its drift, so both equal one unit scalar times identity.
Compactness makes this approximation uniform on good sites.
Thus \(\rho_{il,j}=\sigma_j\lambda_l\bar\lambda_i+o(1)\) on good edges between good sites, for site phases \(\lambda_i\).
This contradicts (1) after conjugating the site phases there.
Equivalences at an isolated exceptional level have been excluded, since the linear intertwining systems have constant rank away from finitely many levels and every nonzero solution for strict tuples of the same order is invertible.
Exchanging the two orientations conjugates the pseudovariances and gives the same test by inverting the equivalences.

The joint scalar test now gives [the fresh coefficient estimate (13)](Yin_C_F0631_v1.md#fresh) with bases of these two target spaces.
The [sampling of columns](Yin_C_F0631_v1.md#pilot), [uniform interpolation](Yin_C_F0631_v1.md#tables) and [complementary equations](Yin_C_F0631_v1.md#rank) require precisely the two counts from that estimate, the inclusion of the drift images and the old nullity bound just verified.
The gain in (19) there is the number of axes minus \(2a^2-1+s_0\) per changed site.
This proves the two-list prescription with the same [explicit precision](Yin_C_F0631_v1.md#precision).
Neither prescription adds any condition involving a postselected set of changed leaves.

<a id="fewer"></a>
### A choice of types in case 1

The test on pairs can be restricted as follows.
In each orientation separately take a two-sided ideal \(\mathscr J\subseteq\mathscr I_\infty\) with \(\mathscr J^2=\mathscr J\) and replace \(\mathscr I_\infty\) by this ideal in the definition of \(\mathcal T\).
Keep (4) for the resulting smaller spaces.
Require (1) only between a strict type on which this ideal acts nontrivially and any strict type on the opposite side.
Use this condition in both orientations, with the opposite side already transposed when making the comparison.
Indeed \(\mathscr I\mathscr J=\mathscr J\) gives the same drift inclusion, and every simple quotient of the restriction receives the whole action of \(\mathscr J\) in the sense that the image span of \(\mathscr J\) on it is the quotient.
This follows by passing \(\mathscr J(\mathscr J U^{-1})=\mathscr J U^{-1}\) to the quotient.
Thus the limiting argument only uses the indicated pairs.
Take fixed field bases and retain the product identities at specialization.

For example one may take the ideal generated by the nonconstant idempotent \(\iota\pi\) in [the lifted action](Yin_C_F0623_v1.md#active).
It is idempotent and contained in every power of the noise ideal.
Its blocks after multiplying by \(U^{-1}\) include all the products \(v w_*^{\mathsf T}\) of compatible lifts, by [the calculation with the two orientations](Yin_C_F0626_v1.md#algebra).
When the marked letter is absent from \(Q\), (4) then holds with a single \(K_*\) obtained from any matrix \(C_*\) on the middle satisfying \(M_* C_* M_*=M_*\), by lifting both its column and row factors.
This recovers the earlier scope without imposing a condition on unrelated constant factors.

<a id="sites"></a>
## Selecting several primary sites

Use the [one-column system and independent probes](Yin_C_F0633_v1.md#probes), at first on the original sample.
Write \(L=\mathscr L_z,\ Z=L^{-1},\ \Delta=\det L,\ f=J_f f_0,\ g=g_0^*J_g^*\).
The column \(f\) and row \(g\) will be the same throughout each comparison with fixed dimension labels.
Set
\[
       X_i=\pi_i Z f,\qquad Y_i=(g Z I_i)^{\mathsf T},\qquad
       S_i=\binom{X_i}{\mu_i Y_i},\qquad d_0=2a,
\]
where \(I_i,\pi_i\) are the physical inclusion and extraction.
Use \(\mu_i=1\) in case 1 and \(\mu_i=\bar\lambda_i\) in case 2.
We describe how to choose \(d_0\) distinct sites \(h_1,\ldots,h_{d_0}\) from a pool of at least \(n/6\) sites so that, for a prescribed small \(\omega>0\), on all but \(\omega n\) of the pool,
\[
               S_i(z)=\sum_{k=1}^{d_0} c_{ik}(z) S_{h_k}(z),
                   \qquad |c_{ik}(z)|\le e^{g_1/100},                 \tag{5}
\]
outside a common vanishing relative area of a disk \(D\).
Use the [height parameters](Yin_C_F0637_v1.md#heights) \(w=n^{1-1/1000},\ g_1=n/(\log n)^6\).
The pool may depend on the marks.
No hypothesis on the ratio between the largest and smallest channel norms is needed.

For each \(1\le r\le d_0\), take all \(r\)-column minors of the \(d_0\)-row matrix with columns \(\Delta S_i\), over the whole site set.
These are polynomials of degree \(O(n)\).
At a test point \(z_*\in D\) require all nonzero such polynomials to be nonvanishing and, for each \(r\), at most \(\nu n^r\) minors to have log modulus below their log supremum modulus on \(8D\) by more than \(w\).
Here \(\nu>0\) will be fixed sufficiently small depending on \(d_0,\omega\).
Identically zero polynomials are ignored in these deficit tests.
The total area of failure summed over the grid disks tends to zero, by averaging [the local oscillation estimate (4)](Yin_C_F0500_v1.md#oscillation) and using bounded overlap as for the individual site vectors in the height argument.
The zero sets removed at each finite size have area zero.

At \(z_*\) perform the following selection on the columns \(\Delta S_i\) of the pool.
Fix \(0<\delta<\omega/(4d_0+4)\), also taking \(\omega<1/20\).
Measure distance to the span already selected.
If fewer than \(\lceil\delta n\rceil\) remaining columns have positive distance, discard those and stop.
Otherwise choose any one of the \(\lceil\delta n\rceil\) largest distances and discard the others in that group.
Stop also when \(d_0\) independent columns have been selected.
Pad a shorter list arbitrarily by distinct unused sites of the pool.
At every stage there are at least \(\delta n\) choices for the next site.
Consequently at least \(c n^{d_0}\) ordered lists work, with fixed \(c>0\).
If \(r\) independent columns were selected, each surviving column is a combination of the first \(r\) with coefficients of modulus at most \(2^{d_0}\).
Indeed in the successive orthogonal directions every later column, including every later selected one, has coefficient at most the length of the corresponding pivot residual.
Back substitution after division by each such length gives the bound.
The discarded sites cost less than \(\omega n/2\) eventually.

For each \(r\) we can avoid lists whose first \(r\) columns have any deficient minor, and those for which more than \(\omega n/2\) replacements by an individual site yield a deficient minor in any one of the \(r\) positions.
The number of forbidden lists is at most \(C_{d_0}(1+\omega^{-1})\nu n^{d_0}\) by counting the possible completions and averaging the replacement counts.
Choose \(\nu\) small enough to leave some list.
Fix any nonzero pivot minor on the \(r\) independent columns.
Every exact span relation continues with rational coefficients wherever this pivot minor is nonzero, since all the corresponding larger minors vanishing at \(z_*\) vanish identically.
The same applies when \(r=0\), with zero coefficients.
Every numerator in Cramer's rule on the retained sites is bounded on \(8D\) by \(2^{d_0}e^w\) times the pivot modulus at \(z_*\).
By the submean inequality for the log modulus with its log supremum subtracted, outside relative area \(O(w/g_1)\) the pivot modulus is at least \(e^{-g_1/200}\) times its value at \(z_*\).
This proves (5) with the stated simultaneous quantifiers.

<a id="matching"></a>
## Matching the two actual solutions

Take one more distinct primary center \(h_0\).
Use \(y\) axes of the marked letter \(*\) at \(h_0\), and \(x\) axes at \(h_1,\ldots,h_{d_0}\) in separate lists for each center and each active letter \(j\).
Each axis is a signed sum of nonzero candidate changes on available leaves, on disjoint nonempty supports within its list.
For the mixed derivative use width \(r_0=(d_0+1)a\), stacking the primary inclusions \(I_{h_k}\) as a block row and the extractions \(\pi_{h_k}\) as a block column.
These are \(E_h,R_h\) in [the mixed estimate](Yin_C_F0636_v1.md#statement).
At a center \(h_k\) let \(d_l\) be the oriented change in entry \((h_k,l)\) of the indicated letter on one axis.
The blocks in slot \(k\) of the row and column increments \(\alpha,\beta\) on this axis are
\[
                  \sum_l d_l A_j\pi_l,\qquad
                  \sum_l\bar d_l I_l A_j .
\]
All other slots are zero.
Extend the two lists complex-linearly in the axes.
Write \(\gamma=g Z_s E_h,\ \delta=R_h Z_s f\) at the initial member \(s\), so their blocks are \(Y_{h_k}^{\mathsf T},X_{h_k}\).
At a secondary center \(i\) use \(E_i=I_i A_*,\ R_i=A_*\pi_i\), padding by zeros after the first slot.
For a change with oriented weights \(d_{il}\) in letter \(*\) use \(u=\sum_l d_{il}\pi_l,\ v_0=\sum_l\bar d_{il} I_l\), with the corresponding zero padding.
Thus \(L_{t'}-L_s=E_i u+v_0 R_i\) for the alternative \(t'\) whenever the three labels of the square systems agree.

Take at least \(4a^2+C_{r_0}+1\) axes in each \(x\) list, where \(C_{r_0}\) bounds the number of common conditions \(\Gamma_s\) in the mixed estimate.
Let \(p_x\) be their total number.
For any additional single common row \(l_0\) restrict each list by \(\Gamma_s x=l_0x=0\) with all other lists set to zero.
Choose \(b_y\) large enough for the \(y\) prescription with all the \(C_{r_0,p_x}\) restrictions and deletions there.
These choices precede the site tolerances.

We claim that on the sites of (5), apart from the exceptions in the enlarged prescriptions, there is an \(x\) of norm at most \(e^{g_1/30}\) satisfying the common equations and
\[
    A_* \pi_i Z_s\beta_x\delta=A_*X_i,\qquad
    A_*^{\mathsf T}(\gamma\alpha_x Z_s I_i)^{\mathsf T}
                                  =A_*^{\mathsf T}Y_i .                 \tag{6}
\]
In case 1 the sparse scalar drives for the right and transpose equations on an axis are respectively \((\bar d_l)_l\) and \((d_l)_l\).
Use the identity drives in the enlarged prescription.
The actual responses to such drives are the columns of \(Z_s\sum_l\bar d_l I_l\) and \(Z_s^{\mathsf T}\sum_l d_l\pi_l^{\mathsf T}\), restricted to the physical sites.
They satisfy exactly the required ordinary equations by the [calculation of the omitted ranges](Yin_C_F0631_v1.md#gaussian).
At \(i\), on list \((k,j)\), prescribe \(c_{ik}K_j^+\) and \(c_{ik}K_j^-\), with the matrices in (4) for \(A,A^{\mathsf T}\).
On multiplication by \(A_jX_{h_k}\) and \(A_j^{\mathsf T}Y_{h_k}\) respectively, these are precisely the contributions of this list to the two left sides of (6) before the final channel multiplications.
Summing over \(j,k\) gives (6) by (4) and (5).

In case 2 the candidate increments obey \(d_l=\sigma_j\lambda_l\bar\lambda_{h_k}\bar d_l\) almost surely on every eligible pair.
Indeed the two candidates belong to the same prescribed line since both have positive conditional probability and the original law is supported there.
The transpose equation, with its solution and source at each site \(l\) multiplied by \(\mu_l\), now has coefficients \(\sigma_j A_j^{\mathsf T}\) on \(W_j\).
After this multiplication the combined source on an axis is
\[
                     (\bar d_l N_j S_{h_k})_l .
\]
The two identity-drive solution matrices, in the second block with the source phases undone before solving and solution phases applied afterward, form a block diagonal solution matrix for the identity drive of \(N\) on \((\bar d_l)_l\).
Prescribe \(c_{ik}K_j\) on this matrix.
Each element of \(\mathcal T(N)\) respects the two summands because the coefficients and substitution do.
Equations (4)–(5) give both equalities in (6) after undoing the phase at \(i\).
This use of the same coefficients \(c_{ik}\) explains why the two original site values were stacked before selecting the centers.

In both cases the sparse least stretch is at least \(1/(3n)\) by the [candidate weights](Yin_C_F0441_v1.md#statement).
The right inverse costs, bounded channel norms, fixed list count and (5) give the asserted bound on \(\|x\|\).
The exceptional fraction is summed over finitely many lists, separately for each \(l_0\).
For the kernels \(K_i(z)\) of the mixed estimate we have obtained \((1,x)\in K_i(z)\).
For every \(\ell=(1,l_0)\), at every such site,
\[
            \sup_{\xi\in K_i(z),\,\|\xi\|\le1}|\ell\xi|
                            \ge (1+e^{g_1/15})^{-1/2}
                            \ge e^{-g_1/20}.                           \tag{7}
\]
This argument never divides by the norms of the auxiliary coordinates.

For the \(y\) list at \(t'\) take the lifted columns \(v,w_*\) with \(w_*^{\mathsf T}A_*v\ne0\) from [the one-column comparison](Yin_C_F0633_v1.md#probes).
Use only [the original simultaneous prescription (1)](Yin_C_F0631_v1.md#statement) for
\[
          \alpha_y Z_{t'} I_i=(A_*v)w_*^{\mathsf T}
                       \ \text{in slot }0,\qquad
          \pi_i Z_{t'}\beta_y=0
\]
with the common restrictions and after any allowed deletion.
The two prescribed responses in the mixed estimate are consequently \((A_*v)w_*^{\mathsf T}A_*\) on the first slot and zero.
In particular (2) there gives
\[
 \left| (Y_{h_0}^{\mathsf T}A_*v)\sum_l d_{il}\xi^{\mathsf T}\mathcal Y_l\right|
              \le C\|y\|\|\xi\|(M_1+|g Z_s f|M_0),\qquad \xi\in K_i(z),
                                                                       \tag{8}
\]
where on \(O_1\) the column \(\mathcal Y_l\) has first component \(w_*^{\mathsf T}A_* X_l\) and subsequent components
\[
             - w_*^{\mathsf T}A_*\pi_l Z_s\beta_{e_j}\delta
                            \qquad(1\le j\le p_x).
\]
Put zero on the other sites.
The common denominator is \(\Delta^2\) up to fixed field factors, and all numerator degrees are \(O(n)\).
Both the kernel and this entire column use only the initial member and the fixed primary data.
The unprescribed leaf responses in the mixed derivative cancel exactly.

<a id="selection"></a>
## One primary cube for the several centers

We give the probability and area details for using (7)–(8).
Keep the [height test and failure event](Yin_C_F0637_v1.md#heights), using the first component of \(\mathcal Y_l\) for the observation on each leaf.
Thus, for any small fixed relative area tolerance \(\epsilon>0\), we seek at most \(n^{3/100}\) families on \(D\), each with fixed observation set \(J'\subseteq O_1\) of size at least \(\eta n\) and fixed observation space of dimension at most \(n^{2/100}\).
The distance on its family is to be at most \(e^{20g_1}\) and the union may miss relative area \(\epsilon\).
We bound the probability of failure together with goodness at each specified point \(z_*\in D\) and the uniform prescription tests by \(n^{-6}\).
Use \(v_0,v_1,t=v_1-v_0\) for the disk heights in the cited proof, with \(v_0\) here a real scalar.

For goodness use the determinant, maximum cofactor, Gaussian bounds, transversality and dimension tests of [the one-column comparison](Yin_C_F0633_v1.md#probes).
Use its test \(|\Delta Y_h^{\mathsf T} A_*v|\ge e^{v_1-4w}\) at \(z_*\) and log deficit at most \(w\) from \(8D\) on at least \(0.9n\) available sites.
Add the tests on minors for (5).
Almost surely the areas failing goodness summed over the disks tend to zero.
For the first tests the argument in that comparison gives this directly for the polynomial deficits and the eventual site estimates, since the oscillation bounds are deterministic and the coordinate observation is uniform on the regular compact set.
For the Gaussian row lower bounds, integrate the conditional exceptional probability \(n e^{-2w}\) per site and use summability, as in [the height argument for the full sequence](Yin_C_F0637_v1.md#heights).
The new tests were checked above for the full matrix of site values, before any choice of pool.

Divide the sites into four nearly equal fixed intervals, intersecting them with the available set.
Use the first for centers, the second for leaves of every \(x\) list, the third for leaves of the \(y\) list and the fourth for secondary leaves.
Use the independent candidate representation separately on each active color, with a common slowly diverging \(b_n\le\log n\).
This can be done by using the smallest permitted intensity in the [construction on a single color](Yin_C_F0441_v1.md#sampling).
Expose the candidates, Gaussian data and then the omitted data as in [the primary comparison](Yin_C_F0633_v1.md#primary), leaving independent marks in these cuts.
For each cut and color retain centers with at least \(n/20\) eligible neighbors.
The cut tests and independent binomial bounds ensure that at least \(n/5\) centers are retained and have marked degree between \(b_n/50\) and \(2b_n\) in **all** the required cuts and colors, except for probability \(o(n^{-6})\) when the size tests of goodness hold.
Indeed the fixed tolerated fraction of excluded centers can be divided by the fixed number of cuts and colors before the estimates.
The upper and lower tails at a specified eligible center are \(e^{-c b_n}\), and rows in one cut are independent.
Require also these bounds on all but \(n/100\) retained centers of the secondary cut.
Use the joint pool of \(n/5\) or more centers for (5).
There is a choice of \(h_0\) passing its scalar test among these centers outside the selected \(d_0\)-tuple, by the \(0.9n\) count.

Suppose the probability bound fails.
Fix one exposure with at least \(n^{-8}\) remaining probability of failure and the stated tests, and fix \(h_0,\ldots,h_{d_0}\) on this event by pigeonholing at cost at most \(n^{d_0+1}\).
Fix also a common residue triple for the three square-system dimensions at constant cost, as in [the dimension comparison](Yin_C_F0630_v1.md#dimensions).
For this use take a modulus larger than \(2(d_0+1)(p q^2+q)\), where \(p=m+q\) and \(q\) is the order of \(Q\).
Then any two members with those residues differing on at most \(d_0+1\) stars have identical dimensions.
In particular this works on the whole primary cube and across a single secondary change.
All auxiliary matrices are fixed by their prefix convention at each common label.

Here are details on retaining the cube after the site selection.
Let \(m'\) count the required primary axes, multiplying the number in every list by the common grouping length for [simultaneous maxima](Yin_C_F0624_v1.md#selection) with rank bound \(2r_0\).
That proof uses only the rank bound and linearity, so it applies to the stacked primary increments.
Choose \(B>d_0+12\) so the retained probability exceeds \(n^{-B}\).
Take \(k>4\cdot 2^{m'}(B+4)\) marks per original axis.
All retained rows have enough marks for large \(n\), since the counts of centers, letters and axes are fixed.
At each selected primary row and color use an independent uniform ordering and condition on the degree and the unused marks, choosing these values by averaging.
The used positions are uniform injections from their remaining eligible alphabets, independently over the lists and independently of the exterior.
Partition each of these alphabets into one part per original axis of the corresponding list, as in [the successful cube argument](Yin_C_F0442_v1.md#proof).
For suitable fixed partitions the success probability stays at least \(n^{-B}\), with independent uniform \(k\)-subsets in each part.
The [box inequality](Yin_C_F0442_v1.md#box) applies to the product of **all** the lists at once.
The alphabet sizes are bounded below by a fixed positive multiple of \(n\), so coincidence of the two subsets at any axis costs at most \(m'n^{-k/3}\).
There is a fixed cube of distinct choices retaining exterior probability at least \(n^{-(B+1)2^{m'}}\).
In particular every corner satisfies the choice of the same centers for the spanning property at \(z_*\).
The coefficients and pivot minors witnessing (5) may differ among the corners.

Group axes only within their own list and choose the base at \(z_*\) by simultaneous maxima for the full coordinate lists of the projected inverse.
There are boundedly many possible retained strings and bases.
After a finite pigeonhole and fixing remaining marks outside the secondary cut, the choices are common on an event \(\mathcal F\) of probability at least \(n^{-B'}\) for some fixed \(B'\) on the secondary product.
Remove the \(d_0+1\) primary centers from this product by fixing those rows too.
The constants \(B,B'\) need no dependence on \(\omega,\nu\), the prescription tolerances or the chart.
At each member, (5) holds for the actual base on its own good region.
The [same height comparison and submean argument](Yin_C_F0633_v1.md#primary) gives, outside relative area \(O(w/g_1)\),
\[
        M_0=e^{2g_1},\qquad M_1=e^{t+2g_1},
                     \qquad |Y_{h_0}^{\mathsf T} A_*v|\ge e^{t-2g_1},
\]
where \(M_0,M_1\) are valid upper bounds on the normalized determinant and cofactor over the primary corners.
Use these two disk constants to choose the finite polynomial list of common equations in the mixed estimate.

<a id="recovery"></a>
## The marked positions and the limit

Apply the [ordered packet choice](Yin_C_F0497_v1.md#statement) with exponent greater than \(B'+4\), one packet per group, pool exponent \(1/100\), constant scores and the two labels from [the one-center proof](Yin_C_F0637_v1.md#cube).
The positive label at a comparison member requires the prescribed \(y\) response, after every allowed deletion, with cost at most \(e^{g_1/100}\) outside relative area at most \(\epsilon_2\) of \(D\).
It uses that member alone.
Choose \(4\epsilon_2<\epsilon/2\) and the simultaneous prescription tolerance sufficiently small for the finite deletion list and the averaging there.
Then fewer than \(n/100\) centers are negative.
In particular at least \(n/6\) positive centers pass the degree bounds after removing the primary centers for all sufficiently large \(n\).
For packet length \(k_2\) take \(\theta=1/(10^5k_2)\).
Use [the prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement) with dimension \(1+p_x\), its exponent \(A=6\) and \(\xi=\lambda=1/100\).
The finite matrix lists come from the mixed derivative, and the menus are all signed changes on at most \(2k_2\) other eligible edges divided by the distinguished weight, specified before the secondary marks.
After obtaining its constants \(\kappa,\eta\), take \(\omega<\kappa/4\) and then \(\nu\) as in the selection of sites.
Take the tolerance in the enlarged prescriptions so the union of their exceptions over lists costs less than \(\kappa n/4\).
If needed, take the total fraction lost to the degree and eligibility tests across the cuts smaller than \(\kappa/4\) as well.
The binomial and cut estimates hold with these smaller fixed tolerances.
All constants determining the retained probability and packet length precede these choices.
The further finite level exclusions can now be imposed.

Since the exceptional probabilities of the packet and prescribed-coordinate implications are smaller than the mass of \(\mathcal F\), some initial member \(s\) has at least \(4\theta n b_n\) distinguished marks with two alternatives of positive label and a common pool of size at most \(n^{1/100}\), as in the cited one-center proof.
The graph here can be taken on the entire retained secondary cut with the selected primary centers removed.
The kernel at each center uses just the original member and (6), homogenized by \(\xi_0\) on the two right sides, together with \(\Gamma_s x=0\).
The finite polynomial choices have degrees \(O(n)\) by [the mixed derivative calculation](Yin_C_F0636_v1.md#choices).
All but fewer than \(\kappa n\) centers meet (7) for each row, counting also the retained centers outside the original pool as exceptions.
This holds off the common exceptional area for (5) and the heights.

On the passing points of each alternative, (8) after division by the pivot bounds the resulting functional on unit vectors of this kernel by \(e^{8g_1}\).
Subtract the two bounds as estimates on the difference of the functionals and divide by the nonzero distinguished weight.
This gives the required test with bound \(e^{9g_1}\) and other positions in the common pool.
Each pair costs at most \(2\epsilon_2\) relative area beyond the common exceptions.
Averaging, at least half the pairs pass off relative area \(4\epsilon_2+O(w/g_1)\).
The prescribed-coordinate estimate therefore gives the required families with error at most \(e^{19g_1}\), up to a further vanishing relative area.
This contradicts failure at \(s\).

Finally integrate the \(n^{-6}\) bound over the test points and sum over disks with bounded overlap, as in [the height test](Yin_C_F0637_v1.md#heights).
Almost surely the discarded disks have total area tending to zero, since the uniform prescriptions hold eventually on the original samples and the failure area of goodness tends to zero.
Apply [the finite probe argument](Yin_C_F0637_v1.md#assembly) with \(2a\) independent right probes.
Here the scalar observation for [reconstruction](Yin_C_F0622_v1.md#reconstruct) is \(\rho=w_*^{\mathsf T}A_*\), with \(\rho v\ne0\).
As in [the earlier projection estimate](Yin_C_F0633_v1.md#sketch), its lifted coordinate after projection gives exactly the desired middle column times \(\rho v\).
The fixed field factors in this row cost only the finitely many constant channel units and bounded chart norms.
The dimension cost beyond the common arbitrarily small fraction is \(O(a n^{1/100+3/100+2/100+1/10})=o(n)\).
The last projection estimate, the [fixed cutoff](Yin_C_F0625_v1.md#statement) and [logarithmic cutoff](Yin_C_F0623_v1.md#statement) thus give the same vanishing sum of leading inverse logarithms after division by \(n\) in local area measure.
Let the area and dimension losses tend to zero by stages on the common event.
The [middle comparison](Yin_C_F0621_v1.md#statement) with its centered area bounds proves (3), and [centering](Yin_C_F0510_v1.md#centering) gives the remaining conclusions.

<a id="reduction"></a>
## Representing the two kernels by different pencils

The auxiliary copies of \(Q^*\) in this argument can first be changed as follows.
Keep the original denominator \(Q\), the numerator \(M_z\) and its Moore–Penrose output.
Write \(K=\ker Q,\ L_0=\ker Q^*\) on a sample and \(J,P\) for the [denominator injection and extraction](Yin_C_F0621_v1.md#statement).
Let \(N_L,N_R\) be fixed square affine pencils of orders \(q_L,q_R\), injective at the free tuple.
Suppose there are fixed affine matrices \(B_L,B_R\) giving isomorphisms on the indicated kernels at every finite Hermitian tuple,
\[
     B_L:\ker N_L\longrightarrow L_0,\qquad
     B_R^*:\ker N_R^*\longrightarrow K .                               \tag{9}
\]
All four matrices are independent of \(z\).
In particular the two kernel dimensions are both \(k=\dim K=o(n)\) almost surely.
The tests above can use as their physical pencil
\[
  A=\begin{pmatrix}
        N_L&0&0\\ -J B_L&M_z&0\\ 0&-B_RP&N_R
    \end{pmatrix}
       \ \oplus\ N_L^{\oplus p q_L}\ \oplus\ N_R^{\oplus p q_R} .         \tag{10}
\]
Use the strict factors of \(N_L,N_R\) for the constant types.
If the marked letter is active in \(M_z\) and absent from all four auxiliary matrices in (9), the ideal generated by the nonconstant idempotent suffices, with only the original signed separation on \(M_z\).

Here are the changes in the proof.
Border the upper right corner of the first summand by \(UV^*\), with \(k\) independent Gaussian columns in each matrix, of heights \(q_L n,q_R n\) respectively.
For a pure middle source \(b\), projection of the first row onto \(\ker N_L^*\) forces \(V^*u=0\) on the last unknown \(u\) by transversality.
Thus \(r\in\ker N_L\) on the first group.
The last row \(N_R u=B_R P c\) is solvable precisely when \(P c\perp K\) by (9), and the solution with \(V^*u=0\) is unique.
The middle row says \(M_z c-b=J B_L r\).
The right side runs bijectively through \(J L_0\) as \(r\) varies in \(\ker N_L\).
Thus the middle solution is exactly \(G_z b\), and the full system is invertible off the spectrum by the same reasoning with zero source.
The transpose applied to a middle source satisfies its unbordered equation too, by projecting the last row onto the complementary kernel and using the other transversality.

The determinant is a nonzero constant times \(\det(R-z)\), with \(R=D-C Q^\dagger B\).
In fact in the homogeneous equations leave the \(mn\) original output variables free and solve all the other equations for the remaining variables.
At zero value of the free variables the condition on the denominator inputs \(y\) says \(y\perp K,\ Qy\in L_0\), hence \(y=0\) and then all other variables vanish.
The fixed complementary square is therefore invertible.
At any free input \(x\) we obtain \(y=-Q^\dagger Bx\) from \(Bx+Qy\in L_0\), so the Schur complement is \(R-z\).

For the [square projection equations](Yin_C_F0624_v1.md#pencil) use the sums of physical channel images of \(\ker N_L,\ker N_R^*\) in place of those of \(\ker Q^*,\ker Q\) respectively.
In particular the physical images of the maps \(B_L,B_R^*\) need not occur in these preliminary projections.
Use \(p q_L\) copies of \(N_L\) in the \(w\) equation and \(p q_R\) copies of \(N_R\) in the \(\xi\) equation.
Take the two contraction maps \(\mathcal D_L,\mathcal D_R\) with the corresponding channel counts.
Write \(d_L=p q_L k,\ d_R=p q_R k\) and let \(d_X,d_Y\) be the ranks of the restricted kernel images under \(\mathcal D_L,\mathcal D_R\), respectively.
The four widths of \(S_w,S_\xi,T_w,T_\xi\) become
\[
                     d_L,\quad d_R-d_Y,\quad d_L-d_X,\quad d_R .
\]
The two auxiliary square systems are again solved before and after the middle equation, since their two dimension counts are separate.
On the right use \(\mathcal D_R^*\) on the \(\xi\) source and \(\mathcal D_L w\) in the output.
On the left the roles are exchanged.
This proves the same fixed input and output formula for the oblique compression of \(G_z\).
For the residue test the three changes per star are bounded by \(2q,\ 2p q_L^2,\ 2p q_R^2\), respectively, by restricting the differences to the kernels and then taking the indicated fixed images.
Choose the modulus accordingly.

For the [lifted observations](Yin_C_F0623_v1.md#active) the triangular normalized algebra has the same isolated nonconstant type.
The two lifts again have first group zero on the right and last group zero on the left.
Even for affine \(B_L,B_R\) we still have \(w_*^{\mathsf T}A_jv=w_c^{\mathsf T} M_j v_c\), since the extra off-diagonal coefficients are strictly below the diagonal.
The detected coordinates are the middle coordinates plus fixed channel images of \(r\in\ker N_L\) or of the adjoint last unknown in \(\ker N_R^*\).
The preliminary projections kill those terms exactly.
In the [Gaussian source comparison](Yin_C_F0623_v1.md#deletion), equations (7) there use the two contractions just specified.
The isometries of (8) and the pairing in (21) there follow because the right output is \(c+\mathcal D_L w\) and the adjoint output uses \(\mathcal D_R\).
The physical equations still have a fixed-size affine coefficient on each fresh row.
Take the source schedule large enough for both copy counts and use the order of (10) as \(D_0\).
This gives the same logarithmic cutoff.
The [fixed cutoff](Yin_C_F0625_v1.md#cube) uses those same paired equations across members, the nonzero pairing of the lifts and the unchanged middle inverse minor formula.
Its deletion count and number of columns use the new order as well.
The common space in [the final projection step](Yin_C_F0625_v1.md#last) kills the first group using the new preliminary spaces.
The simultaneous prescription uses the flag of (10), the unchanged sparse source equations modulo omitted columns and the same Gaussian transversality, so the preceding arguments apply throughout.
For the very last compression add the **original** \(P^*K,J L_0\) on the sides required in [the middle criterion](Yin_C_F0621_v1.md#statement), at cost \(2k\) dimensions.
This proves (3) under the tests on (10).

For example if \(Q=U_0(Q_c\oplus Q_e)V_0\) with constant invertible channel changes and \(Q_e\) universally invertible, take \(N_L=N_R=Q_c^*\).
The embeddings \(B_L,B_R^*\) are the inclusions followed by \(U_0^{-*},V_0^{-1}\), respectively.
This uses no covariance formula for the Moore–Penrose inverse under arbitrary basis changes.
For a nonsplit triangular example take \(Q=\left(\begin{smallmatrix}Q_c&H\\0&I\end{smallmatrix}\right)\) with affine \(H\).
Now \(B_L\ell=(\ell,-H^*\ell)\) and \(B_R^*k=(k,0)\), as follows directly by solving the two kernel equations.
In both examples \(Q_c(s)\) is injective by the free triangular equations and injectivity of \(Q(s)\).
All noise coefficients in \(H\) are included in (10).

<a id="tests"></a>
## Tests and limits

Take \(D=0,\ C=W_2,\ B=W_3,\ Q=W_1+W_2+W_3\) with one output channel.
The three numerator noise coefficients are \(E_{22},E_{12}+E_{22},E_{21}+E_{22}\).
They span both output coordinates on every line with nonzero second input coordinate.
On the first input line the third noise and the drift span both at \(z\ne0\).
A two-sided change preserving all three noise matrices fixes \(E_{11}\) too, as seen by first separating the three matrix units, so the drift cannot be made constant.
There is no signed equivalence to the transpose since the first two noises have a common kernel and their transposes do not.
The scalar free denominator is injective by [free injectivity for full pencils](Yin_C_F0385_v15.md#statement).
All three letters enter it.
Purely imaginary off-diagonals and zero diagonals give (2) with all signs negative and all \(\lambda_i=1\).
In every odd size \(Q\) is alternating and singular.
Thus the second case includes samples where eventual exact invertibility cannot hold.

For an example of the role of (9), use four numerator channels with the first as output, drift \(-z E_{11}+E_{33}+E_{44}\), and nine noises \(E_{34}+G\), one for each
\[
             G\in\{0,E_{11},E_{12},E_{13},E_{14},
                                  E_{21},E_{31},E_{41},E_{22}\}.
\]
Their span contains all first row and first column units, \(E_{22}\) and \(E_{34}\).
On a subspace with any nonzero first coordinate the images span the entire output.
On a subspace of the last three coordinates the drift plus \(E_{22}\) acts as identity, and on any nonzero such subspace the first row units supply the additional first coordinate.
The numerator is strictly expanding, and preserving all the first row and first column units forces inverse scalar channel changes, so it is inequivalent to constants.
The denominator is the direct sum of the ninth letter and the triangular matrix with identity diagonal and sum of all the letters above it.
It is freely injective.
With zero pseudovariances the signed separation is automatic.
For the original physical pencil, on a separate copy of the adjoint triangular summand every product with two normalized noise generators vanishes.
Indeed the noise coefficient is a square-zero matrix unit, the inverse substitution is triangular with off-diagonal in that same direction, and every intervening drift generator preserves that triangular order.
The stable ideal acts by zero there, whereas **every** marked coefficient is nonzero there.
Thus (4) fails for every choice in the original system.
After discarding the universally invertible summand by (9), the only constant type is noisy and (1) holds, so (3) follows.

The two phase conditions leave a gap even for the first two-channel example.
For instance let the three independent colors have zero diagonal, and on each strict upper entry use zero with probability \(1-p_n\) and otherwise modulus \((n p_n)^{-1/2}\).
Given a nonzero value, take a uniform real sign with probability \(1-\delta_n\) and a uniform imaginary sign with probability \(\delta_n\).
Here \(p_n=\sqrt{\log n}/n,\ \delta_n=1/\log n\) for sufficiently large sizes.
These are centered with second moment \(1/n\) and satisfy (L-off) by the vanishing upper bound.
The pseudovariances tend to one, violating (1) on the scalar constant type with positive signs.
The laws are supported on two different lines, so (2) fails.
The expected number of sites isolated in all three colors is \(n(1-p_n)^{3(n-1)}\rightarrow\infty\).
Its variance divided by the square of this mean is at most the reciprocal of the mean plus \((1-p_n)^{-3}-1\), by counting the three shared edges of each pair of sites.
Consequently the probability of singularity tends to one.
This isolation count supplies no upper bound on the full kernel support.
There is no inference here against almost sure convergence.
In particular a proof for arbitrary separated numerators still needs to handle nearly signed constant factors without a common exact change of phases when the kernels move on most sites, and to replace (4) when the observed coefficient cannot be reproduced after a kernel reduction.

## Current assessment

[Selected decision](#decision-matching-reviewed)

## Assessment history

### Decision matching-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T17:58 |
| status | open |
| reason | Using several primary sites and all active colors allows both enlarged responses to be matched on the original solution columns. The two sufficient phase regimes and the change of kernel representations await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Separated numerator](#statement) | Both sufficient conditions for (3), the algebraic replacement, kernel representation extension and examples. |
| argument | [Stable noise ideal](#argument) | Whole proof of the implication including action spaces, the two phase tests, site selection and projections. |
| support | [One combined list](#prescription) | Enlarged prescription in the exact phase case, independently of separation on the numerator. |
| support | [Two lists](#separation) | Identification of noisy simple quotients in the pairwise separation case. |
| support | [Restricted ideal](#fewer) | Conditions using only the types involved in the two-sided ideal. |
| support | [Site selection](#sites) | Spanning by actual primary columns of unbounded sizes. |
| support | [Mixed matching](#matching) | Reproduction of the required two channel vectors and bound (8). |
| support | [Full sequence](#recovery) | Area costs, kernel choices and fixed probe transfer. |
| support | [Kernel representations](#reduction) | Substitution of other fixed affine systems, including nonsplit examples. |
| support | [Examples](#tests) | Alternating scalar denominator, triangular summand and rare departures from a common sign. |
| dependency | [the mixed estimate](Yin_C_F0636_v1.md#statement) | Mixed equations, derivative estimate and cancellation at the second site. |
| dependency | [the original simultaneous prescription (1)](Yin_C_F0631_v1.md#statement) | Full physical prescription for the second group of axes. |
| dependency | [single strict numerator and array hypotheses](Yin_C_F0633_v1.md#statement) | Array, level and single strict block assumptions. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sizes under the Moore–Penrose convention. |
| dependency | [signed separation condition](Yin_C_F0561_v1.md#statement) | Separation of the nonconstant tuple from each compatible sign pattern. |
| dependency | [square projection equations](Yin_C_F0624_v1.md#pencil) | System, oblique projection and prefix choices. |
| dependency | [the theorem with a letter outside \(Q\)](Yin_C_F0637_v1.md#statement) | Conclusions on the centered powers and the means. |
| dependency | [lifted observations](Yin_C_F0623_v1.md#active) | Invertible substitution, isolated nonconstant action and lifted middle components. |
| dependency | [the pair calculation](Yin_C_F0424_v1.md#pairs) | Strict expansion margins and invertible intertwiners. |
| dependency | [simultaneous density](Yin_C_F0490_v1.md#density) | Common left multipliers on simple types. |
| dependency | [calculation of the omitted ranges](Yin_C_F0631_v1.md#gaussian) | Sparse available forces, extra slots and transposed corrections. |
| dependency | [one-orientation scalar estimate](Yin_C_F0626_v1.md#linear) | Testing the larger target on a single orientation. |
| dependency | [source transport](Yin_C_F0631_v1.md#transport) | First map on the restricted system from visible inverse sources. |
| dependency | [the fresh column test](Yin_C_F0626_v1.md#rectangle) | Fresh spans for the coefficient images. |
| dependency | [exact correction](Yin_C_F0626_v1.md#failure) | Correction into the prescribed basis. |
| dependency | [interpolation rank comparison](Yin_C_F0626_v1.md#rank) | Counting retained variables and changed sites. |
| dependency | [the same weak singular comparison](Yin_C_F0626_v1.md#variables) | Small nullity after deleting old columns. |
| dependency | [joint scalar test](Yin_C_F0631_v1.md#row) | Two-list linear estimate with its larger target. |
| dependency | [normalized realization](Yin_C_F0631_v1.md#balanced) | Limits of induced observable tuples. |
| dependency | [localized inverse estimate](Yin_C_F0631_v1.md#observability) | Rank over a positive fraction of sites. |
| dependency | [input transport](Yin_C_F0631_v1.md#inputs) | Transport on the opposite side by the row equations. |
| dependency | [limiting equations (12)](Yin_C_F0631_v1.md#graph) | Limiting identities for the site maps. |
| dependency | [faithful representation argument](Yin_C_F0631_v1.md#notation) | Simple subquotient types of the restricted tuple. |
| dependency | [three-site argument](Yin_C_F0424_v1.md#triangles) | Orientation comparison and phases across active colors. |
| dependency | [the fresh coefficient estimate (13)](Yin_C_F0631_v1.md#fresh) | Initial fresh coordinates for the joint estimate. |
| dependency | [sampling of columns](Yin_C_F0631_v1.md#pilot) | Selecting the spans without a fixed rank on each row. |
| dependency | [uniform interpolation](Yin_C_F0631_v1.md#tables) | Weighted interpolation at the selected sites. |
| dependency | [complementary equations](Yin_C_F0631_v1.md#rank) | Dimension count for the projected equations. |
| dependency | [explicit precision](Yin_C_F0631_v1.md#precision) | Size of the resulting right inverses. |
| dependency | [the calculation with the two orientations](Yin_C_F0626_v1.md#algebra) | Lifted targets for a smaller ideal. |
| dependency | [the one-column comparison](Yin_C_F0633_v1.md#probes) | Fixed probes, physical variables and the scalar pivot. |
| dependency | [the height test](Yin_C_F0637_v1.md#heights) | Disk goals and joint pointwise failure events. |
| dependency | [the local oscillation estimate (4)](Yin_C_F0500_v1.md#oscillation) | Integrated comparison of each determinant across a grid. |
| dependency | [candidate weights](Yin_C_F0441_v1.md#statement) | Weights, incidence and eligible cuts on each color. |
| dependency | [construction on a single color](Yin_C_F0441_v1.md#sampling) | Common intensity in the separate color constructions. |
| dependency | [same height comparison and submean argument](Yin_C_F0633_v1.md#primary) | Exposure, both height ratios and submean bounds. |
| dependency | [the dimension comparison](Yin_C_F0630_v1.md#dimensions) | Dimension changes over stars and the residue labels. |
| dependency | [simultaneous maxima](Yin_C_F0624_v1.md#selection) | Simultaneous determinant and cofactor comparisons. |
| dependency | [the successful cube argument](Yin_C_F0442_v1.md#proof) | Uniform subsets after the initial sites are fixed. |
| dependency | [box inequality](Yin_C_F0442_v1.md#box) | Lower probability for the combined selection. |
| dependency | [ordered packet choice](Yin_C_F0497_v1.md#statement) | Two replacements on the secondary product. |
| dependency | [the one-center proof](Yin_C_F0637_v1.md#cube) | Positive labels and the packet count. |
| dependency | [the prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement) | Recovery with the center equations and a prescribed coordinate. |
| dependency | [the mixed derivative calculation](Yin_C_F0636_v1.md#choices) | Finite polynomial lists of the common equations. |
| dependency | [the finite probe argument](Yin_C_F0637_v1.md#assembly) | Passage from scalar measurements to finitely many columns. |
| dependency | [reconstruction](Yin_C_F0622_v1.md#reconstruct) | Minimal system and the trace on the enlarged tuple. |
| dependency | [the earlier projection estimate](Yin_C_F0633_v1.md#sketch) | Observing the remaining leading singular directions. |
| dependency | [fixed cutoff](Yin_C_F0625_v1.md#statement) | First uncontrolled direction after a bounded number. |
| dependency | [logarithmic cutoff](Yin_C_F0623_v1.md#statement) | Tail through the final sublinear upper cutoff. |
| dependency | [the middle criterion](Yin_C_F0621_v1.md#statement) | Pathwise convergence from the small projected inverse sum. |
| dependency | [centering](Yin_C_F0510_v1.md#centering) | Mean and centered potential conclusions. |
| dependency | [Gaussian source comparison](Yin_C_F0623_v1.md#deletion) | Modification with the two new auxiliary kernel representations. |
| dependency | [fixed cutoff](Yin_C_F0625_v1.md#cube) | Use of the physical order and two common label constraints in the new system. |
| dependency | [the final projection step](Yin_C_F0625_v1.md#last) | Eliminating the represented kernel terms in the projected estimate. |
| dependency | [free injectivity for full pencils](Yin_C_F0385_v15.md#statement) | Free injectivity of the stated examples. |

### Decision matching-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:09 |
| status | proved |
| reason | The stable actions reproduce both actual solutions at most comparison sites using a fixed number of primary sites and all active colors. The independent review verifies the two phase regimes, enlarged prescriptions, reduction on the kernel representations and examples. The second prescription uses signed separation for the nonconstant numerator. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Separated numerator](#statement) | Both sufficient conditions for (3), the algebraic replacement, kernel representation extension and examples. |
| argument | [Stable noise ideal](#argument) | Whole proof of the implication including action spaces, the two phase tests, site selection and projections. |
| support | [One combined list](#prescription) | Enlarged prescription in the exact phase case, independently of separation on the numerator. |
| support | [Two lists](#separation) | Identification of noisy simple quotients in the pairwise separation case. |
| support | [Restricted ideal](#fewer) | Conditions using only the types involved in the two-sided ideal. |
| support | [Site selection](#sites) | Spanning by actual primary columns of unbounded sizes. |
| support | [Mixed matching](#matching) | Reproduction of the required two channel vectors and bound (8). |
| support | [Full sequence](#recovery) | Area costs, kernel choices and fixed probe transfer. |
| support | [Kernel representations](#reduction) | Substitution of other fixed affine systems, including nonsplit examples. |
| support | [Examples](#tests) | Alternating scalar denominator, triangular summand and rare departures from a common sign. |
| dependency | [the mixed estimate](Yin_C_F0636_v1.md#statement) | Mixed equations, derivative estimate and cancellation at the second site. |
| dependency | [the original simultaneous prescription (1)](Yin_C_F0631_v1.md#statement) | Full physical prescription for the second group of axes. |
| dependency | [single strict numerator and array hypotheses](Yin_C_F0633_v1.md#statement) | Array, level and single strict block assumptions. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sizes under the Moore–Penrose convention. |
| dependency | [signed separation condition](Yin_C_F0561_v1.md#statement) | Separation of the nonconstant tuple from each compatible sign pattern. |
| dependency | [square projection equations](Yin_C_F0624_v1.md#pencil) | System, oblique projection and prefix choices. |
| dependency | [the theorem with a letter outside \(Q\)](Yin_C_F0637_v1.md#statement) | Conclusions on the centered powers and the means. |
| dependency | [lifted observations](Yin_C_F0623_v1.md#active) | Invertible substitution, isolated nonconstant action and lifted middle components. |
| dependency | [the pair calculation](Yin_C_F0424_v1.md#pairs) | Strict expansion margins and invertible intertwiners. |
| dependency | [simultaneous density](Yin_C_F0490_v1.md#density) | Common left multipliers on simple types. |
| dependency | [calculation of the omitted ranges](Yin_C_F0631_v1.md#gaussian) | Sparse available forces, extra slots and transposed corrections. |
| dependency | [one-orientation scalar estimate](Yin_C_F0626_v1.md#linear) | Testing the larger target on a single orientation. |
| dependency | [source transport](Yin_C_F0631_v1.md#transport) | First map on the restricted system from visible inverse sources. |
| dependency | [the fresh column test](Yin_C_F0626_v1.md#rectangle) | Fresh spans for the coefficient images. |
| dependency | [exact correction](Yin_C_F0626_v1.md#failure) | Correction into the prescribed basis. |
| dependency | [interpolation rank comparison](Yin_C_F0626_v1.md#rank) | Counting retained variables and changed sites. |
| dependency | [the same weak singular comparison](Yin_C_F0626_v1.md#variables) | Small nullity after deleting old columns. |
| dependency | [joint scalar test](Yin_C_F0631_v1.md#row) | Two-list linear estimate with its larger target. |
| dependency | [normalized realization](Yin_C_F0631_v1.md#balanced) | Limits of induced observable tuples. |
| dependency | [localized inverse estimate](Yin_C_F0631_v1.md#observability) | Rank over a positive fraction of sites. |
| dependency | [input transport](Yin_C_F0631_v1.md#inputs) | Transport on the opposite side by the row equations. |
| dependency | [limiting equations (12)](Yin_C_F0631_v1.md#graph) | Limiting identities for the site maps. |
| dependency | [faithful representation argument](Yin_C_F0631_v1.md#notation) | Simple subquotient types of the restricted tuple. |
| dependency | [three-site argument](Yin_C_F0424_v1.md#triangles) | Orientation comparison and phases across active colors. |
| dependency | [the fresh coefficient estimate (13)](Yin_C_F0631_v1.md#fresh) | Initial fresh coordinates for the joint estimate. |
| dependency | [sampling of columns](Yin_C_F0631_v1.md#pilot) | Selecting the spans without a fixed rank on each row. |
| dependency | [uniform interpolation](Yin_C_F0631_v1.md#tables) | Weighted interpolation at the selected sites. |
| dependency | [complementary equations](Yin_C_F0631_v1.md#rank) | Dimension count for the projected equations. |
| dependency | [explicit precision](Yin_C_F0631_v1.md#precision) | Size of the resulting right inverses. |
| dependency | [the calculation with the two orientations](Yin_C_F0626_v1.md#algebra) | Lifted targets for a smaller ideal. |
| dependency | [the one-column comparison](Yin_C_F0633_v1.md#probes) | Fixed probes, physical variables and the scalar pivot. |
| dependency | [the height test](Yin_C_F0637_v1.md#heights) | Disk goals and joint pointwise failure events. |
| dependency | [the local oscillation estimate (4)](Yin_C_F0500_v1.md#oscillation) | Integrated comparison of each determinant across a grid. |
| dependency | [candidate weights](Yin_C_F0441_v1.md#statement) | Weights, incidence and eligible cuts on each color. |
| dependency | [construction on a single color](Yin_C_F0441_v1.md#sampling) | Common intensity in the separate color constructions. |
| dependency | [same height comparison and submean argument](Yin_C_F0633_v1.md#primary) | Exposure, both height ratios and submean bounds. |
| dependency | [the dimension comparison](Yin_C_F0630_v1.md#dimensions) | Dimension changes over stars and the residue labels. |
| dependency | [simultaneous maxima](Yin_C_F0624_v1.md#selection) | Simultaneous determinant and cofactor comparisons. |
| dependency | [the successful cube argument](Yin_C_F0442_v1.md#proof) | Uniform subsets after the initial sites are fixed. |
| dependency | [box inequality](Yin_C_F0442_v1.md#box) | Lower probability for the combined selection. |
| dependency | [ordered packet choice](Yin_C_F0497_v1.md#statement) | Two replacements on the secondary product. |
| dependency | [the one-center proof](Yin_C_F0637_v1.md#cube) | Positive labels and the packet count. |
| dependency | [the prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement) | Recovery with the center equations and a prescribed coordinate. |
| dependency | [the mixed derivative calculation](Yin_C_F0636_v1.md#choices) | Finite polynomial lists of the common equations. |
| dependency | [the finite probe argument](Yin_C_F0637_v1.md#assembly) | Passage from scalar measurements to finitely many columns. |
| dependency | [reconstruction](Yin_C_F0622_v1.md#reconstruct) | Minimal system and the trace on the enlarged tuple. |
| dependency | [the earlier projection estimate](Yin_C_F0633_v1.md#sketch) | Observing the remaining leading singular directions. |
| dependency | [fixed cutoff](Yin_C_F0625_v1.md#statement) | First uncontrolled direction after a bounded number. |
| dependency | [logarithmic cutoff](Yin_C_F0623_v1.md#statement) | Tail through the final sublinear upper cutoff. |
| dependency | [the middle criterion](Yin_C_F0621_v1.md#statement) | Pathwise convergence from the small projected inverse sum. |
| dependency | [centering](Yin_C_F0510_v1.md#centering) | Mean and centered potential conclusions. |
| dependency | [Gaussian source comparison](Yin_C_F0623_v1.md#deletion) | Modification with the two new auxiliary kernel representations. |
| dependency | [fixed cutoff](Yin_C_F0625_v1.md#cube) | Use of the physical order and two common label constraints in the new system. |
| dependency | [the final projection step](Yin_C_F0625_v1.md#last) | Eliminating the represented kernel terms in the projected estimate. |
| dependency | [free injectivity for full pencils](Yin_C_F0385_v15.md#statement) | Free injectivity of the stated examples. |
| review | [Independent review](../audits/reviews/Yin_R_F0647_v1.md#finding) | Independent review of convergence under the channel matching tests with the marked letters in the denominator. |

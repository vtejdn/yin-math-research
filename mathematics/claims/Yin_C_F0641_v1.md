---
author: Yin
---

# Two equations with the same marked drive and different kernel constraints

<a id="statement"></a>
## Projected tests without an identity between the kernels

We treat [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) under [the array and strict expansion hypotheses](Yin_C_F0623_v1.md#statement).
In particular use (L-off), (D-trunc), arbitrary coupling across sizes and
\[
           M_z=\begin{pmatrix}D_{\rm out}-z&C_{\rm out}\\ B_{\rm in}&Q\end{pmatrix},
       \qquad R=D_{\rm out}-C_{\rm out}Q^\dagger B_{\rm in}
\]
of orders \(p_0=m+q\) and \(m\), with \(Q(s)\) injective at the free standard semicirculars.
Assume generic strict expansion of \(M_z\), active noise and inequivalence to a constant tuple over \(\mathbb C(z)\).
Omit inactive letters.
Assume there is a fixed invertible matrix \(S\) over that field and signs \(\tau,\sigma_j\in\{1,-1\}\) with \(\sigma_0=1\) such that the coefficients of this pencil satisfy
\[
            (S M_j)^{\mathsf T}=\tau\sigma_j S M_j
                             \qquad(0\le j\le g_*).                    \tag{1}
\]
Here \(M_0\) includes the spectral parameter.
Choose a letter of coefficient zero in \(Q\), with nonzero coefficient \(d e^{\mathsf T}\) in \(M_z\), using constant matrices \(d,e\) of full column rank \(r\).
Write \(\sigma\) for its input sign.

After deterministic diagonal unitary conjugation on the sites take the off-diagonal parts of the letters to satisfy
\[
           (W_j^\circ)^{\mathsf T}=\sigma_j W_j^\circ
                                  \quad\text{almost surely}.
\]
Suppose the number of sites where some negative-sign letter has nonzero diagonal is \(o(n)\) almost surely.
All hypotheses can be taken on a deterministic subsequence.
Work in this basis, which preserves the original sample assumptions and conjugates the output.
There is no requirement that \(S J\ker Q^*=P^*\overline{\ker Q}\), with \(P\) extraction and \(J=P^*\) insertion of the denominator coordinates as in [the paired comparison](Yin_C_F0638_v1.md#statement).

Use \(G=G_z\) from [the constrained middle equations](Yin_C_F0621_v1.md#border).
In the ordinary construction below use \(O_1=O\setminus A_{\rm res}\) and write \(\mathcal E=(\mathbb C^{O_1})^{p_0}\).
Let \(\mathcal R\) be the [site projection specified below](#projection), the same on every channel, interpreted by restriction and zero extension.
Define on \(\mathcal E\)
\[
 \begin{split}
             A&=\mathcal R^{\mathsf T} S^{\mathsf T}G\mathcal R,\qquad
             B=(A-A^{\mathsf T})/2,\\
             N&=\max(1,\|A\|),\qquad D=\max(1,\|B\|),\\
             T(f,g;h)&=(h^{\mathsf T}A^{\mathsf T}g)Af+
                                  \tau(h^{\mathsf T}Af)A^{\mathsf T}g .
 \end{split}
\]
The two arguments \(f,g\) are source vectors.
We use \(h\) to evaluate a row on both columns.
Put \(g_1=n/(\log n)^6\).
Use \(k_n=\lceil(\log n)^{22}\rceil\).

Take any fixed number of independent Gaussian probes in \(\mathcal E\), obtained by restricting full circular Gaussian columns of variance \(1/n\), independent of the arrays and projection data.
Include in these initial probes one distinguished column \(g\).
Then take \(k_n\) more independently drawn probes \(q_j\), \(1\le j\le k_n\).
The following holds on this extension almost surely, locally in the level up to area tending to zero.
Use common constants in the exponents on all the regular compact sets by starting sufficiently late for each set.

* There is an orthogonal projection \(\Pi_{\rm in}\) of codimension \(o(n)\) chosen before the \(q_j\)'s, independent of the level, such that for every triple of initial probes, allowing repetitions,
\[
                 \|\Pi_{\rm in} T(f,g';h)\|\le e^{50g_1}N .            \tag{2}
\]
* For \(\tau=-1\) there is a further orthogonal projection \(\Pi\) of codimension \(o(n)\), independent of the level, with \(\Pi\Pi_{\rm in}=\Pi\).
  Before drawing the \(q_j\)'s one can specify a family of at most \(\exp(C_1 n\log n)\) orthogonal projections.
  At each retained level, for at least \(k_n/2\) indices there is a member \(P_j\) of that family, possibly depending on the level and all probes, with
\[
 \begin{split}
        &\Pi P_j=\Pi,\qquad P_j\Pi_{\rm in}=P_j,\\
        &\|P_j(T(q_j,g;g)-T(g,q_j;g))\|
                                                  \le e^{50g_1}D .     \tag{3}
 \end{split}
\]
  The bound uses the **skew part only**, even when \(N/D\) is arbitrarily large.

Here the assertions on shrinking exceptions can equivalently be used on each fixed bounded disk with arbitrarily small fixed area and dimension losses, eventually almost surely for each choice of losses.
The menu exponent \(C_1\) can be kept fixed.
The common projections can be taken to remove the same physical subspace on all channels and to remove its conjugate as well.
Arbitrary further such exclusions of sublinear dimension are allowed for \(\Pi\).
For (2) any further orthogonal projection of the output preserves the bound.

<a id="argument"></a>
<a id="projection"></a>
## Ordinary equations with the same final component

Take the [ordinary sites with their two ranges](Yin_C_F0502_v1.md#ordinary) and [the deterministic stages for the source count](Yin_C_F0623_v1.md#certificates).
Include the negative-sign diagonal exceptions in the initial omissions.
This is permitted since they use only diagonal data and their count is \(o(n)\) almost surely.
In detail, for fixed stage parameters one can delay the stage so the large diagonal count together with this count fits in \(m_n/4\) eventually almost surely by the tail supremum argument.
Use fallback when the count exceeds that budget.
The exterior argument uses the initial set through its size and independence of the upper entries.
Its summable estimates on the allowed sets are unchanged.
Take a deterministic initial omitted interval of size \(s_n\) with \(s_n\gg (\log n)^{24},\ s_n=o(m_n)\) and \(k=\dim\ker Q=o(s_n)\) almost surely.
This is possible by delaying stages, using \(k/n\to0\) almost surely.
The last relation is used only on the realized samples.
The resulting omitted set \(T_0\), its complement \(O\) and \(O_1\) are fixed before the interior marks.
The relations \(W_j^{\mathsf T}=\sigma_j W_j\) hold on \(O,O\) and on the two crossing rectangles with \(T_0\), by restriction of that matrix equality to those positions.

Let \(V\) on \(O_1\) be the restriction of the sum of the individual site spans of \(\ker Q,\ker Q^*\) and their conjugates.
Its dimension is at most \(4qk\).
Take the first \(\dim V\) columns of an independent circular Gaussian list of width \(s_n\), variance \(1/n\), on \(O_1\).
Let \(\mathcal R\) be projection onto \(V^\perp\) along those columns, repeated on every channel.
The [Gaussian column estimate](Yin_C_F0624_v1.md#pencil) gives transversality and a polynomial norm bound almost surely eventually.
Use zero projections as fallback in the finite tests if these choices fail, including insufficient width.
Changing the marked letter leaves \(Q,V,\mathcal R\) fixed.

Let \(L=H_E\) in the constrained middle equations, with the fixed Gaussian border choices there, \(Z=L^{-1},\ \Delta=\det L\).
For a vector \(f\) on \(\mathcal E\) define
\[
          x_f=G\mathcal R f,\qquad y_f=S^{-\mathsf T}G^{\mathsf T}S\mathcal R f,
      \qquad d_f=e^{\mathsf T}x_f,\qquad b_f=e^{\mathsf T}y_f .
\]
In particular \(\mathcal R^{\mathsf T} S^{\mathsf T}(x_f,y_f)=(Af,A^{\mathsf T}f)\).
Write \(Q=\sum Q_j W_j\) with \(W_0=I\) and put \(Q^\sharp=\sum\sigma_j\bar Q_j W_j\).
On \(O\) each of \(x_f,y_f\) is the last component of a solution of
\[
    \mathcal L=
        \begin{pmatrix}
          Q^*&0&0\\0& Q^\sharp &0\\
                -J&-\tau S^{-1} P^{\mathsf T}&M_z
        \end{pmatrix}.                                               \tag{4}
\]
The right sides have only last components \(\mathcal R f,\tau\mathcal R f\), respectively, modulo copies of
\(\mathcal J=\sum_j\operatorname{ran}W_{j,O,T_0}\).
Indeed the first residual for the original inverse is \(J r_0,\ r_0\in\ker Q^*\).
For the transpose the residual is \(P^{\mathsf T} r_1,\ r_1\in\overline{\ker Q}\), since \(G^{\mathsf T}\) is obtained from the adjoint equations by conjugation.
On the rows in \(O\) the identity \(M_z^{\mathsf T}S^{\mathsf T}=\tau S M_z\) holds, including columns on \(T_0\), and \(\bar Q=Q^\sharp\) on these rows.
Multiplication by \(\tau S^{-1}\) and restriction prove (4).
The same descriptions apply with an arbitrary middle force in place of \(\mathcal R f\), including the sparse forces below.

<a id="visibility"></a>
## Algebra and relative visibility of all combinations

Use an invertible matrix substitution with drift slot the identity for (4), as in [the normalized algebra construction](Yin_C_F0623_v1.md#active).
It exists simultaneously on the three diagonal blocks.
Indeed \(Q^\sharp\) has a finite invertible substitution by conjugating one for \(Q\) and changing the variable signs, and \(Q^*\) by taking adjoints.
A common multiple of the substitution sizes works by taking block repetitions and then intersecting the nonempty determinant open sets, including that for \(M_z\).
Denote the substituted matrix by \(U_0\).
Use the input algebra generated by \(U_0^{-1}(\mathcal L_j\otimes E_{uv})\), with \(\mathcal L_j\) the coefficients of (4), including the drift.
Auxiliary coordinate factors are implicit below.

The last diagonal representation is full by strict expansion.
It is inequivalent to every simple type of the other diagonal blocks, whose coefficients are constant, by the [simple type argument](Yin_C_F0628_v1.md#actions).
In this algebra we have a selector
\[
                     \begin{pmatrix}0&0\\ E&I\end{pmatrix}
\]
with the first group comprising both earlier blocks.
Indeed lift the identity on the last simple and zero on every other simple in the ideal generated by the noise letters.
The image on the last simple is the full algebra since a noise acts nontrivially, and the simultaneous prescription follows from the same density argument.
A sufficiently high power has the displayed form since the action on the earlier blocks is nilpotent.
The selector is idempotent and hence in every power of the noise ideal.
Sandwiching arbitrary lifts gives all maps with last row of blocks \((C E,C)\), zero elsewhere, with arbitrary matrix \(C\) on the amplified last block.
All choices use the fixed field, with finite exclusions and bounded coefficient representations on regular compacts.

In the [minimal row pair](Yin_C_F0622_v1.md#statement) for the observation \(\rho\) given by the first row of \(e^{\mathsf T}\) on the last block, take the final quotient obtained by [removing common kernels of the noise maps](Yin_C_F0622_v1.md#reconstruct).
The rows of \(\rho\) in each auxiliary position multiplied by all the displayed maps factor through that quotient, since they use arbitrarily many noise generators as in the normalized algebra construction.
Consequently on inputs \((r_0,r_1,z_0)\) it recovers the last component \(z_0\) up to fixed channel images of \(r_0,r_1\).
In particular when \(r_0\in\ker Q^*, r_1\in\overline{\ker Q}\) before restriction, applying \(\mathcal R^{\mathsf T} S^{\mathsf T}\) kills the two contributions, since the kernel of \(\mathcal R^{\mathsf T}\) contains \(\overline V=V\).

The same quotient also recovers **exactly** \(e^{\mathsf T}z_0\).
Indeed the marked coefficient of (4) has only the last diagonal block \(d e^{\mathsf T}\).
Right multiplication by its normalized generator after an arbitrary displayed map gives on the last columns the row of
\[
            \rho_{\rm last} C\,M_z(U_0)^{-1}
                         (d e^{\mathsf T}\otimes E_{uv})
\]
with the chosen auxiliary index on \(\rho_{\rm last}\).
Here \(M_z(U_0)\) denotes the last diagonal block of \(U_0\).
All earlier columns vanish.
By full column rank of \(d\) these rows give each row of \(e^{\mathsf T}\) individually, by varying \(C\) and the matrix unit as in [the relative pivot argument (3)](Yin_C_F0637_v1.md#relative).

Take any fixed number of the columns \(x_f,y_f\) with \(f\) among all the probes.
For any linear combination \(z_0\) of those columns, almost surely eventually on the regular compact set, for all but \(n/100\) available sites,
\[
   \|e^{\mathsf T} z_{0,i}\|
     \ \ge\ e^{-2(\log n)^3}
          \max(\|(e^{\mathsf T} z_0)_O\|,
                                \|\mathcal R^{\mathsf T}S^{\mathsf T}z_0\|).
                                                                         \tag{5}
\]
The exceptions can depend on the combination and level.
To see this use (4) with the same combination and the quotient above.
Its norm on \(O\) dominates the maximum up to polynomial factors by the two recovery calculations.
The sources have arbitrary coefficients in the combined masked Gaussian columns on \(O_1\), including the projection columns.
These have total count \(O(s_n)\).
Use [the two-range recurrence (15) and vector test (18)](Yin_C_F0623_v1.md#spread) as in the relative pivot argument.
The first range sees zero Gaussian columns on the reserved interval and the second range loses only \(o(n)\) rows by their mask, with values drawn independently on \(O_1\).
For the upper vector test omit the reserved sites too and supply the Gaussian slots from the initial \(s_n\) omitted sites of a fixed number of extra independent Gaussian colors.
A failed inequality on \(n/100\) sites with nonzero maximum would give a squared tail bounded by \(C n e^{-4(\log n)^3}\) times its square by the vector test at this fixed fraction.
Recurrence from index zero costs only \(e^{O((\log n)^2)}\), impossible.
This argument works simultaneously in the coefficients and draws no additional columns per combination.

<a id="prescription"></a>
## A joint prescription on the original and transposed columns

For (4) take the drive matrix with \(2r\) columns, zero in the upper blocks and \((d,d)\) in the last.
On \(b\) scalar sources \(u_a\) satisfying the bounded supports, availability and \(n^{-C}\) least stretch hypotheses of [the single-orientation prescription](Yin_C_F0626_v1.md#statement), use solutions with last components
\[
   \big( G(u_a\otimes d),\
                  \tau S^{-\mathsf T}G^{\mathsf T} S(u_a\otimes d)\big) .
\]
They have the indicated **same** drive in (4), modulo \(\mathcal J\) on \(O\), since the extra \(\tau\) cancels the sign of the second forcing.
At all but an arbitrarily small fixed fraction of sites, the linear combinations in the \(b\) axes can prescribe an arbitrary **common** \(r\)-square value on these two blocks after \(e^{\mathsf T}\) at cost \(e^{O((\log n)^3)}\).
Allow \(s_0\) arbitrary common homogeneous scalar conditions and \(m_0\) arbitrary coordinate deletions, with
\[
                       b\ge 2r(p_0+2q)+s_0+m_0 .
\]
As in that result the assertion is simultaneous in these data, with exceptions counted for each list of solutions and conditions separately.

Here are the details of the substitution into the proof.
For \(b\) sources and \(2r\) columns per source use target space
\(\mathscr T\) of independent blocks \((C,C)\) on the last channels, zero elsewhere, \(C\in\mathbb C^{p_0\times r}\), one such block per source.
All its drift images lie in the sum of its noise images by joint surjectivity of the span of the images of the nonzero \(M_j,\ j>0\), from strict expansion and duality.
Indeed a common nonzero annihilating row would have its image under the dual tuple of dimension at most one, from the drift alone.
This contradicts strict expansion of the dual for \(p_0>1\), and the scalar case follows from active noise.

In [the single-row test (5)–(8)](Yin_C_F0626_v1.md#linear), take the trace on \(p_0+2q\) copies of (4).
The same upper vector bound and recurrence there use bounded sparse sources and (4), with no Gaussian terms needed for these particular solutions.
For (7) there the displayed selector maps applied after \(U_0^{-1}\) to the drive give exactly the span of our target space at a given source, since the earlier components vanish and \(M_z(U_0)^{-1}(d\otimes e_u)\) has full column rank.
Thus testing the source list after the quotient, using availability to separate it from \(\mathcal J\), bounds the restriction of the row to all of \(\mathscr T\) exactly as in that proof.
This gives (8) there with the stated target, including drift.

For the remaining [rectangle and interpolation proof](Yin_C_F0626_v1.md#rectangle) the needed rank hypothesis holds because the diagonal blocks in (4) have nullity \(o(n)\) on the realized samples.
For \(Q^\sharp\) its difference from \(\bar Q\) has rank \(o(n)\) by the diagonal exceptions.
For \(M_z\) use the invertibility of the completed middle matrix off the finite spectrum and its difference of rank \(O(k)\).
The [old equation count](Yin_C_F0626_v1.md#variables) now has \(2r(p_0+2q)b\) stacked coordinates, and the failure correction lies in \(\mathscr T\), whose coefficient images all lie in the cross span by (8) there.
These are the only tuple inputs after the scalar test.
The same interpolation rank comparison with [the explicit precision](Yin_C_F0626_v1.md#precision) therefore gives the prescription, composing with a fixed right inverse of \(e^{\mathsf T}\) in the last block.
The scalar sources need not be fixed before the original sample, as the argument works over all choices of their bounded supports.

<a id="mixed"></a>
## Contracting the mixed derivative without identifying the inverses

For a fixed triple \(f,g',h\), use the row \((g')^{\mathsf T}\mathcal R^{\mathsf T} S^{\mathsf T}\) and column \(\mathcal R f\) acting in the middle block of \(L\).
For (3) take the difference of this pairing and the one with \(f,g'\) exchanged, using \(f=q_j,\ g'=h=g\).
Write \(\mathscr D\) for the list of the corresponding observed columns \(d_f,b_{g'}\), adjoining \(d_{g'},b_f\) in the difference case.
Let \(\mathscr D_{\rm all}\) stack these columns on \(O\) with the corresponding columns \(Af,A^{\mathsf T}g'\) and, when needed, \(Ag',A^{\mathsf T}f\).
For a list \(H\) of primary sites let \(\mathscr D_H\) denote just the stack on \(H\).

Use \(E_i,R_i\) for insertion of \(d\) and extraction by \(e^{\mathsf T}\) in the middle channels.
Write \(S d=e T_1,\ T_1^{\mathsf T}=\tau\sigma T_1\) with \(T_1\) invertible as in [the channel calculation (3)](Yin_C_F0638_v1.md#form).
For \(H\) stack the insertions horizontally and the extractions vertically, using \(T_H=I_{|H|}\otimes T_1\).
At a primary row with oriented weight \(a_j\) on a leaf \(j\), the two factors in its increment are \(a_j R_j,\sigma a_j E_j\), added over the leaves.
Use complex linear extension separately for the two groups \(x,y\) of axes.
With \(\alpha\) stacked vertically and \(\beta\) horizontally the total increment in the first group is
\[
                        E_H\alpha_x+\beta_x R_H ,
\]
and similarly in the second.
Write the change at a secondary site \(i\) as
\[
           E_i u+v R_i,\qquad
           u=\sum_j d_{ij}R_j,\qquad v=\sigma\sum_j d_{ij}E_j
\]
using signed weights \(d_{ij}\), from member \(s\) to \(t'\).
Pad this secondary block by zeros to the primary width.

Apply [the mixed derivative estimate](Yin_C_F0636_v1.md#statement) for \(Z_s=L_s^{-1}\), \(Z_{t'}=L_{t'}^{-1}\).
We spell out the version for the difference of cofactors.
Use the same normalized determinant \(F\) as there and take \(P_{\rm cof}\) to be the difference of the two normalized cofactors, with \(M_0,M_1\) bounding these two polynomials in this order on the Boolean corners.
Thus the second bound need only control the difference.
In [the first derivative estimate (4)](Yin_C_F0636_v1.md#argument) use the entries of both fixed squares in a single list and the difference of their coefficient polynomials.
The degree and the dimensions of the square-free quadratic and linear data are still bounded solely by the indicated widths and first axis count, since the rank of the change in each square is bounded.
Impose (3) there for both pairs.
In [the weighted argument (5)–(6)](Yin_C_F0636_v1.md#weights) use \(J\) there with these two polynomials \(F,P_{\rm cof}\).
For each fixed second direction the derivative of the difference uses only the entries and differentiated entries of both squares as inputs, a bounded list independent of both axis counts.
Thus the common first equations and the [finite polynomial choices](Yin_C_F0636_v1.md#choices) still apply, adjoining (1) there for both pairs.
The derivative of the determinant in the first direction and of each rational pairing in that direction is zero at the base.
Dividing by the same \(F\) therefore bounds the first and mixed derivatives of the rational difference with
\[
             m_*=M_1+|P_{\rm cof}(0,0)|M_0 .
\]
Then [the ordered subtraction](Yin_C_F0636_v1.md#cancellation) works by linearity, imposing both pairs of matching equations.
The resulting bound on the difference of the expressions in (2) there is \(C\|y\|\|\xi\|m_*\), with \(\xi=(\xi_0,x)\) in the common kernel.
All fixed rational entries of \(S\) may have their denominators cleared in the finite lists.
The number of common \(x\) conditions is bounded in terms of the width alone.
The common \(y\) conditions and further deletions are bounded in terms of the width and first axis count alone.
The same reasoning for one pairing is the cited result.

Put
\[
   U_i=R_i Z_s\beta_x,\quad V_i=\alpha_x Z_s E_i,\quad
          a=\alpha_y Z_{t'} E_i,\quad c=R_i Z_{t'}\beta_y .
\]
At \(s\) require as extra equations
\[
            U_i=T_1^{-1} V_i^{\mathsf T} T_H,\qquad
                  U_i\mathscr D_H=\xi_0\mathscr D_i .                 \tag{6}
\]
Use these with the common first conditions \(\Gamma_s x=0\) as the kernel \(K_i\) for the scalar observation.
For the pairing \(f,g'\) the two pivot vectors are
\[
                 \delta=d_{f,H},\qquad \gamma=b_{g',H}^{\mathsf T} T_H .
\]
Indeed \(T_1^{-\mathsf T}d^{\mathsf T}=e^{\mathsf T} S^{-\mathsf T}\) and the probes act only on the middle block.
As \(U_i^{\mathsf T}T_1=T_H V_i\) in (6), the matching equations of the mixed derivative hold for each pairing.
At \(t'\) prescribe
\[
                              c=T_1^{-1}a^{\mathsf T}T_H              \tag{7}
\]
with arbitrary \(a\).
Here we impose the relations from the [compatible case](Yin_C_F0638_v1.md#directions) by choosing the directions.

To see the available directions, restrict the common equations to axes at just one primary row, setting all other rows to zero, and similarly for deletions.
For a first axis the corresponding columns of \(U_i\) and \(T_1^{-1} V_i^{\mathsf T} T_H\) are the two responses above with scalar weights \(\sigma a_j\).
This follows from \(T_1^{-1}d^{\mathsf T}=\tau\sigma e^{\mathsf T}S^{-\mathsf T}\).
The same holds for \(c,T_1^{-1}a^{\mathsf T}T_H\) on the second axes.
Thus we may prescribe any \(U_i\) jointly with the first equality of (6), or any \(a\) jointly with (7), at cost at most \(e^{g_1/100}\) on the passing sites for the respective member, in Hilbert–Schmidt norms.
One adds the solutions from the individual rows.
Choose \(p\) first axes per row large enough for \(2r(p_0+2q)\), the common first conditions and one extra row on \(x\), then \(b\) second axes per row large enough for \(2r(p_0+2q)\), the common second conditions and deletions.
Use finite intersections at reduced site tolerances.
All these counts can be chosen for four primary sites and both versions of the cofactor.

At a point where
\[
             \|\mathscr D_{\rm all} u'\|\le
                       e^{g_1/100}\|\mathscr D_H u'\|
                                   \quad\text{for all }u',             \tag{8}
\]
prescribe \(U_i=\mathscr D_i\mathscr D_H^\dagger\).
This works with \(\xi_0=1\) and has norm at most \(2 e^{g_1/100}\) since there are at most four input columns.
Consequently for any row \(\ell=(1,\ell')\), imposing \(\ell'x=0\), we have on all its passing sites
\[
               \sup_{\xi\in K_i,\ \|\xi\|\le1}|\ell\xi|
                                          \ge e^{-g_1/20}.             \tag{9}
\]
The prescription used only the original member and the chosen extra row, with the site exceptions counted separately for each such row.
The extra row is used to prove (9) and is absent from \(K_i\).

Let \(h\) have polynomially bounded norm.
Choose \(a\) with only its first column possibly nonzero and with
\[
     b_{g',H}^{\mathsf T}T_H a=(h^{\mathsf T}A^{\mathsf T}g')e_1^{\mathsf T},
      \qquad d_{f,H}^{\mathsf T}T_H a=(h^{\mathsf T}Af)e_1^{\mathsf T}, \tag{10}
\]
also with the probes exchanged when required.
All right sides refer to the original member \(s\).
Condition (8) gives one such column of norm at most \(e^{g_1/50}\) for large \(n\), since the required row on the range of \(\mathscr D_H\) factors through the corresponding linear combination of the projected columns.
Use ordinary transpose for that row.
Select the actual formula from finitely many rational expressions of degree \(O(n)\) after clearing denominators.
Indeed choose rows and columns giving a largest nonzero minor of order the rank of \(\mathscr D_H\), and express the required row on the selected rows by solving on the selected columns.
Every other row of \(\mathscr D_H\) has bounded coordinates on those rows, so this costs a bounded factor compared with the norm of the row extension just obtained, absorbed in \(e^{g_1/50}\).
The zero rank uses the zero column.
Thus (10) can be realized using the matrix unit tests for (7) with \(\|y\|\le e^{g_1/25}\).

<a id="observation"></a>
## The coefficient to recover

On the last components set
\[
           z(f,g';h)=(h^{\mathsf T}A^{\mathsf T}g')x_f+
                                \tau(h^{\mathsf T}Af)y_{g'} .
\]
Thus \(\mathcal R^{\mathsf T}S^{\mathsf T} z(f,g';h)=T(f,g';h)\).
Use \(z_*=z(f,g';h)\) or, for (3), \(z_*=z(q_j,g;g)-z(g,q_j;g)\).
We use \(z_*\) here as a column and denote spectral points by \(z'\) below.
At a leaf \(l\) the coefficient of \(\xi_0\) in the mixed estimate before weighting by \(d_{il}\) is
\[
        \gamma a\,d_{f,l}+\sigma b_{g',l}^{\mathsf T} T_1 c\,\delta
                    =\big(e^{\mathsf T}z(f,g';h)_l\big)_1 .
\]
Indeed \(T_1 c=a^{\mathsf T}T_H\) and \(T_H^{\mathsf T}=\tau\sigma T_H\).
The \(x\) part for that leaf is the linear form
\[
           -\gamma a R_l Z_s\beta_x\delta
                        -\sigma\gamma\alpha_x Z_s E_l c\,\delta .
\]
Use the differences of these coefficients in the second test.
Thus for each choice in (10) the leaf column \(Y_l\) of coefficients, extended by zero off \(O_1\), has first entry \((e^{\mathsf T} z_{*,l})_1\) on \(O_1\).
Its other entries use only that choice and the original member.
The finite lists of \(K_i\) and the entries of all \(Y_l\) have polynomial expressions of degree \(O(n)\) after clearing common denominators.
For a fixed choice the data do not depend on the alternatives.
The mixed estimate gives
\[
                 \left|\sum_l d_{il}\xi^{\mathsf T}Y_l\right|
                     \le C e^{g_1/25} m_* \|\xi\|
                       \quad(\xi\in K_i)                               \tag{11}
\]
at every passing alternative.
No equality between the two inverse responses is used on the \(x\) coefficients in this leaf formula.

<a id="disk"></a>
## Small disks with an arbitrary rank of the observed columns

Use the [height grid](Yin_C_F0637_v1.md#heights) of radius \(n^{-1/200}\) and put \(w=n^{1-1/1000}\).
Write \(\mathcal D\) for one grid disk.
Use \(A_*=A\) in the first test and \(A_*=B\) in the second.
Use the notation
\[
 \begin{split}
        H_0&=\log\sup_{8\mathcal D}|\Delta|,\qquad
        H_1=\log\sup_{8\mathcal D}
                  \max(|\Delta|,\|\Delta A_*\|_{\max}),\qquad
        t=H_1-H_0 .
 \end{split}
\]
The max norm is entrywise.
Thus \(t\ge0\).
Work on bounded regions away from the finite exclusions with all enlarged disks inside regular charts.
The rational factors in the height vectors have only fixed poles outside the enlarged disks.
One may clear them for the oscillation tests since their logarithmic costs on these compact regions are bounded.

Take a small fixed area tolerance \(\epsilon>0\).
We require on \(\mathcal D\), off relative area at most \(\epsilon\), coverage by at most \(n^{3/100}\) pairs \(J',V'\), each with
\[
  J'\subset O_1,\quad |J'|\ge\eta n,\quad
          V'\subset\mathbb C^{J'},\quad \dim V'\le n^{2/100},\qquad
   \operatorname{dist}\left(\big((e^{\mathsf T}z_{*,l})_1\big)_{l\in J'},V'\right)
                              \le e^{t+20g_1}.                        \tag{12}
\]
Each pair is fixed across the disk.
We restrict single pairs to a family of size \(\exp(C_1n\log n)\) determined by the marked letter candidate data and site sets, prior to all probes.
The pairs are obtained by [the prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement).
In its [construction of the fixed spaces](Yin_C_F0635_v1.md#fixed), each leaf belongs to a class labeled by a polynomial-size index and uses a bounded number of coefficient lists from its initial menus including zero.
The span uses only these coefficient columns on each class and the common pool.
Recording the leaf set, pool, class and ordered choices per leaf, including the center of each choice, gives the asserted count.
This count is for one pair and the exponent can depend on all fixed axis and packet counts.
The menus use all signed changes of bounded support divided by a distinguished weight and depend on no probes.

At a specified point \(z'\) in the disk impose height deficits at most \(w\) for \(\Delta\) and the combined height vector for \(H_1\) with the maximum norm, and require the polynomial probe and projection bounds, the initial size bounds, transversality, (5) for every combination in \(\mathscr D\) and \(|V_0|\ge0.99 n\) for the available sites of the single-orientation prescription.
For \(1\le l\le4\) let \(W_l(U)\) list all minors of order \(l\).
Take the rank \(l\) of \(\mathscr D_{\rm all}\) at \(z'\) equal to its generic rank.
If positive, impose log norm deficit at most \(w\) from the supremum on \(8\mathcal D\) for
\[
       W_l(\Delta\mathscr D_{\rm all}),\qquad
            W_l(\Delta\mathscr D_H)
\]
for the full list and all but \(10^{-12}n^4\) ordered quadruples \(H\), ignoring identically zero functions.
Take the height tests at a nonsingular point and call a point meeting all these requirements good.

Almost surely the areas failing goodness summed over the disks tend to zero.
Use [the integrated deficit bound (4)](Yin_C_F0500_v1.md#oscillation), giving \(O(n^{1-1/400}/w)\) for these tests by averaging over the quadruples, as in [the two-column test](Yin_C_F0638_v1.md#sites).
One can replace the maximum norm by the Euclidean norm for this estimate with cost \(O(\log n)\).
All ranks here are at most four, so all cleared degrees are \(O(n)\).
The displayed rate still tends to zero when multiplied by \(k_n\), and (5) is simultaneous.
We may also impose at the running level, off vanishing area, both height deficits at most \(w\).
There \(e^t\le e^w\max(1,\|A_*\|)\) by the upper height of \(\Delta\) and lower height of the second vector.

We claim the probability of joint failure of (12) with goodness at \(z'\) and the eventual simultaneous prescription tests used below is at most \(n^{-6}\), uniformly over these disks and points for large sizes.
Use [the disjoint star selection](Yin_C_F0638_v1.md#cube) with four primary sites.
Here are the changes and counts.
Use the [independent candidate representation](Yin_C_F0441_v1.md#statement) for the marked letter, preserving the reflection sign on both candidates, with mark parameter \(b_n/n\).
Divide each of the first two quarters into four parts, pairing corresponding parts across the primary cut.
Use the final two quarters as one secondary cut.
Intersect with \(V_0\) and use only primary centers with at least \(n/100\) eligible neighbors in their part, and secondary centers with at least \(n/20\).
In the primary parts every available leaf set has size at least \(0.05n\) for large \(n\), so the eligible cut estimate removes fewer than \(n/100\) available centers per part.
The same applies on the secondary cut.
Impose degrees in \([b_n/200,2b_n]\) at all but \(n/100\) retained centers per primary part and \([b_n/50,2b_n]\) with the same exception on the secondary cut.
The eligible cuts, degrees and incidence tests lose \(o(n^{-6})\) in probability as in the disjoint star selection.
Use the same [exposure order](Yin_C_F0633_v1.md#primary), since the extra initial omissions use only the diagonals and since the projection and border remain fixed across the cut products.

At a good point we require a quadruple \(H\) with the individual deficit and
\[
           \|W_l(\Delta\mathscr D_H)\|\ge
              e^{-12(\log n)^3}\|W_l(\Delta\mathscr D_{\rm all})\| .    \tag{13}
\]
For rank zero there is no restriction.
Otherwise normalize the full stack on its kernel complement to an isometry at \(z'\).
In each of the first \(l\) primary intervals use a unit direction annihilating the rows already selected in these normalized coordinates.
By (5) there are at most \(n/100\) further exceptions to selecting one row at a site acting on this direction with modulus at least \(e^{-2(\log n)^3}/\sqrt{2r}\).
This bounds the distance of each new row from the span of its predecessors.
Each interval has at least \(0.015n\) choices after all these exclusions.
Fill any remaining intervals arbitrarily among admissible sites.
The volume bound gives (13) on changing back, by taking the top exterior power on the rank-\(l\) column space.
Explicitly, factoring the full stack as an isometry times an \(l\)-row matrix, the vector of all order-\(l\) minors has norm equal to the product of their exterior norms, with the isometric factor of norm one.
For the selected stack the second factor is the same.
After removing the deficit failures we have at least \(10^{-9}n^4\) choices.
At a base member with these properties, submean as in the two-column test keeps the left side in (13) within log loss \(g_1/1000\) of its upper height except on relative area \(O(w/g_1)\).
A largest \(l\)-minor there gives row replacement coefficients for all rows of the full stack bounded by \(C e^{g_1/500}\), using (13) at \(z'\) and the full deficit.
This proves (8) throughout the retained part of the disk.
The argument uses no absolute lower bound on any column and allows rank to vary between base members.

If the claimed probability bound fails, the exposure retains at least \(n^{-8}\) probability in the two cut products.
Use \(m'=4(p+b)L_1\) initial axes equally divided among the four rows and \(k'>4\cdot2^{m'}\cdot12\) marks per packet.
Choose \(L_1\) large enough for the grouping below.
By the count above and averaging we can fix one quadruple with event probability at least \(10^{-9} n^{-8}\).
Expose the degrees and ordered tails at these four rows, as in the disjoint star argument.
The first \((p+b)L_1 k'\) ordered positions per row remain independent uniform injections before restricting to success.
The four independent partitions and [the box inequality](Yin_C_F0442_v1.md#box) give a fixed cube with common exterior probability at least \(n^{-12\cdot 2^{m'}}\) on which all its corners pass.
Indeed a fixed partition retains probability at least \(n^{-9}\) on average over the independent subsets and the other marks, and coincident subsets cost at most \(m'n^{-k'/3}\).
Apply [the simultaneous grouping](Yin_C_F0624_v1.md#selection) at \(z'\), keeping the axes of each row in their own groups, with the entire list consisting of the determinant and the entries of \(\Delta A_*\).
For \(B\) take the differences of cofactors with their factor \(1/2\) before maximizing.
The grouping proof needs only the Boolean degree bound on each entry, at most \(8r\) by the rank of the primary increment, also for the difference and the determinant.
Choose the base maximizing the determinant modulus on the retained cube.
By finite pigeonholing and freezing remaining marks outside the secondary cut, a common grouping and base work over an event \(\mathcal F\) of secondary product probability at least \(n^{-12\cdot2^{m'}-1}\).
The primary lists have scalar least stretch at least \(1/(3n)\) by disjoint nonempty changes.

On each resulting member the upper heights on the primary corners exceed the respective base heights by at most \(O(w)\) by the [comparison of the two ratios](Yin_C_F0633_v1.md#primary).
Off relative area \(O(w/g_1)\), submean gives \(|\Delta|\ge e^{H_0-g_1}\) at the base.
Therefore along with (8) we can use
\[
              M_0=e^{2g_1},\qquad M_1=e^{t+2g_1},
                                 \qquad m_*\le e^{t+5g_1},            \tag{14}
\]
since all probe lengths are polynomially bounded.
The nonzero height for the difference case was guaranteed by including the determinant.

<a id="secondary"></a>
## Passing from two alternatives to a scalar observation

Use [the ordered packet theorem](Yin_C_F0497_v1.md#statement) with exponent \(B_2>12\cdot 2^{m'}+4\), one part of one packet, constant scores and pool exponent \(1/100\).
Take the resulting packet length \(k_2\) and \(\theta=1/(10^5k_2)\).
Use the prescribed-coordinate estimate at this \(\theta\) with dimension \(1+4p\), \(A=6,\ \xi=\lambda=1/100\) in its notation.
Its constant \(\eta\) is used for (12).
Take its other constant \(\kappa\) for (9).
Use all polynomial choices of \(\Gamma_s\) and (6) in its fixed lists.
Prescribe the menus of signed changes at up to \(2k_2\) other eligible edges divided by the distinguished weight, including both signs.
The packet and menu choices are independent of \(\epsilon\).

At each second member require every matrix unit prescription in (7) under its common \(y\) conditions after every permitted set of deletions, with cost at most \(e^{g_1/100}\).
A center is labeled positive if the requirement holds on relative area at least \(1-\epsilon_2\) in \(\mathcal D\).
Take \(\epsilon_2>0\) small compared with \(\epsilon\).
Use the original sample tests with site tolerance below \(\epsilon_2/100\) for that finite intersection and below \(\kappa/2\) for each common \(x\) condition choice separately.
These are the simultaneous prescription tests in the claimed probability bound.
At each member of \(\mathcal F\) fewer than \(n/100\) centers have negative label by integration.
The tests involve only that member and its primary axes, with no constraint from a proposed change.
As in [the one-site packet count](Yin_C_F0637_v1.md#cube), there is some \(s\in\mathcal F\) satisfying the uniform prescribed-coordinate event and having at least \(4\theta n b_n\) distinguished marks with two positive alternatives in \(\mathcal F\).
Indeed the two failure probabilities together are below its retained mass in the secondary product.
At least \(n/6\) positive centers have admissible degrees and each gives at least \(b_n/(100 k_2)\) complete packets.
The differences retain only the distinguished position and at most \(2k_2\) positions in the common pool.

For the original member use (9) with the choices in (14) and the extra row before counting exceptions.
Equation (11) has right side at most \(e^{t+6g_1}\|\xi\|\) at a passing alternative.
Subtract the two functionals and divide by the distinguished weight.
The resulting bound is \(e^{t+7g_1}\|\xi\|\) since the additional cost is at most \(6n\).
Each pair loses at most \(2\epsilon_2\) relative area beyond the common exclusions.
Markov's inequality retains at least half the pairs off relative area \(4\epsilon_2+O(w/g_1)\).
Apply the prescribed-coordinate estimate at threshold \(-t-7g_1\) for each of the finitely many formulas in (10), on the set where that formula is used.
Each set uses one common denominator for the leaf list and the same kernel choices at all pairs of a center.
This gives distance at most \(e^{t+17g_1}\) for the observation in (12), on \(O(n^{2/100})\) families up to a further vanishing relative area.
Choose \(4\epsilon_2<\epsilon/2\) to contradict the failure of (12).
This proves the joint probability bound.

The tests can be made measurable as in [the finite-dimensional selection convention](Yin_C_F0583_v1.md#convention).
Use fixed pivot lists and rank strata, and integrals of Borel inequalities for the area tests.
The rank at generic levels is a finite polynomial coefficient test.
In (12) one can choose the first passing list in the finite family.
For the choices in (10) the finite number of pivots permits testing each rational formula where its denominators are nonzero.

Integrate \(n^{-6}\) over the bounded-overlap grid and take a union over all probes used here, at most \(O(1+k_n)\) triples.
Summability implies that the total area of joint failures tends to zero almost surely.
The simultaneous tests hold eventually, and the total area of disks with fewer than half of their points good tends to zero, even summing over these probes by the common and averaged estimates above.
Hence the total area of disks failing (12) tends to zero, using that for the others a failed disk would cost at least half its area in the integrated bound.
Within disks where (12) holds allow the additional relative loss \(\epsilon\) per triple.
For the finitely many initial probes take their union.
For the \(k_n\) difference tests discard points failing more than half of them.
The area cost for the latter step is at most \(2\epsilon\) times the total grid area, by averaging.
No multiplication of the fixed tolerance by \(k_n\) is needed here.

<a id="recovery"></a>
## Recovery without spending the second set of probes

The tuple (4) and its scalar row \(\rho\) are the same in all applications of (12).
For each leaf set and space apply the minimal row recovery estimate on \(O_1\), with omitted set \(T_0\cup A_{\rm res}\) and dimension exponent \(1/10\).
The recovery error is at most \(e^{O((\log n)^2)}\) times the scalar error whenever the right side is in the omitted ranges.
This holds for the first tests because the initial probes and oblique projection columns may be supplied on \(O_1\) by independent additional colors on the first \(s_n\) omitted sites, as in [the final projection estimate](Yin_C_F0633_v1.md#sketch).
Their coefficients can be arbitrary.
Terms coming from newly omitted sites lie in the omitted column ranges as well.

For the difference in (3) the last equation of (4) has right side, writing \(u=g^{\mathsf T}Ag\),
\[
 \begin{split}
   z_* &= u(x_{q_j}+y_{q_j})-
                     (g^{\mathsf T}Aq_j)y_g-(g^{\mathsf T} A^{\mathsf T}q_j)x_g,\\
   \mathcal L(\text{corresponding columns})_{\rm last}
          &=(g^{\mathsf T}Aq_j-g^{\mathsf T}A^{\mathsf T}q_j)\mathcal R g
                                            \quad\bmod\ \mathcal J^{p_0}
                                             \quad\text{on } O .
 \end{split}
\]
Indeed the two \(q_j\) forcings cancel since \(\tau=-1\).
Thus the **same** initial Gaussian columns suffice for the recovery in this test, regardless of the choice of \(q_j\).

The recovered quotient coordinates determine \(z_*\) up to channel images of the two upper components.
After applying \(\mathcal R^{\mathsf T} S^{\mathsf T}\) these images vanish by the definition of \(V\).
Take all fixed channel coordinate maps to cover the level dependence of this calculation, using the physical components of the resulting spaces on \(O_1\).
Adjoin the complex conjugates of these physical spaces and take all channel copies.
Thus one common space of arbitrarily small dimension fraction and an additional \(O(n^{1/10+2/100})\) dimensions per individual pair suffice.
Projecting off their sum leaves the required output of the pairing or difference with norm at most
\[
           n^{C} e^{O((\log n)^2)} e^{t+20g_1}
                     \le e^{50g_1}\max(1,\|A_*\|)
\]
on the retained levels, by the height comparison.
All constants from fixed regular regions and fixed dimension and area tolerances fit the stated exponent for large \(n\).

The common space and every additional space for one allowed pair can be chosen **before** drawing the \(q_j\)'s.
Use the level-independent construction in the minimal row recovery estimate with the fixed initial omitted columns.
The zero choice on failure of that construction at a size suffices for defining the finite families.
Take \(\Pi_{\rm in}\) to project off the common space and the additional spaces used for (2) over the grid, using only the initial probes to select their lists in (12).
Use fallback empty lists on failing disks.
The simultaneous tests proving adequacy need not be used in that selection.
For each individual menu pair take one potential projection \(P_j\) by further discarding its additional space.
These form the asserted family.
After the \(q_j\)'s take \(\Pi\) by discarding all the additional spaces on the selected lists for the difference tests.
The dimension cost beyond common spaces on each fixed bounded region is at most
\[
     O\!\left((1+k_n)n^{1/100+3/100+1/10+2/100}\right)=o(n)
\]
by the disk count and (12).
One pair per passing probe suffices at each retained level.
This proves (2)–(3) with the fixed tolerances.

Finally take successively larger bounded regions with tolerances decreasing to zero.
Use the single grid on each bounded disk up to arbitrarily small fixed neighborhoods of the finite exclusions.
The area tolerance and dimension fraction can be fixed before these exclusions, since the total grid area depends only on the outer radius and the fractions in the packet and prescription tests precede the regular chart restrictions.
Use [deterministic stages](Yin_C_F0507_v1.md#columns) starting late enough that violations of the fixed allowances on any subsequent size have summable stage probabilities.
All initial choices on each stage use only the permitted earlier data.
In particular the menu exponent is fixed by the counts in the scalar test, unaffected by the decreasing tolerances.
This proves the stated almost sure conclusions.

## Current assessment

[Selected decision](#decision-constraints-reviewed)

## Assessment history

### Decision constraints-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T17:45 |
| status | open |
| reason | The same drive in the triangular equations suggests a joint prescription and two projected estimates without any kernel identity. Independent inspection of the rank, contraction, subtraction and projection choices is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Paired projected tests](#statement) | Both tests, all stated levels up to vanishing area, initial choices, projection families and order of sampling. |
| argument | [Common forcing](#argument) | Whole proof including the common tuple, mixed derivatives and level-independent recovery. |
| support | [Relative visibility](#visibility) | All linear combinations of observed and projected columns, including dependent lists. |
| support | [Two solutions](#prescription) | Simultaneous response from equal sparse drives in (4). |
| support | [Mixed cancellation](#mixed) | Difference of cofactors, finite choices, and compatible prescriptions (6) and (7) for possibly incompatible inverses. |
| support | [Column observation](#observation) | First coefficient and explicit remainder in the leaf tests. |
| support | [Grid](#disk) | Area deficits, changing ranks, incidence and grouping at four primary sites. |
| support | [Recovery](#recovery) | Separate treatment of the second Gaussian list and a fixed count of possible projections. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular samples of the rational expression. |
| dependency | [the array and strict expansion hypotheses](Yin_C_F0623_v1.md#statement) | Array, channel, strict block and free denominator assumptions. |
| support | [the paired comparison](Yin_C_F0638_v1.md#statement) | Earlier result requiring the two kernel spaces to match. |
| dependency | [the constrained middle equations](Yin_C_F0621_v1.md#border) | Physical residuals for both orientations and the fixed border. |
| dependency | [ordinary sites with their two ranges](Yin_C_F0502_v1.md#ordinary) | Choice of omitted sites and the two exterior bounds. |
| dependency | [the deterministic stages for the source count](Yin_C_F0623_v1.md#certificates) | Initial interval and auxiliary Gaussian slots. |
| dependency | [Gaussian column estimate](Yin_C_F0624_v1.md#pencil) | Square projections, transversality and polynomial upper bounds. |
| dependency | [the normalized algebra construction](Yin_C_F0623_v1.md#active) | Finite substitution, selector on the nonconstant part and the trace on the final quotient. |
| dependency | [simple type argument](Yin_C_F0628_v1.md#actions) | Separation of the simple nonconstant channel action from constant types. |
| dependency | [minimal row pair](Yin_C_F0622_v1.md#statement) | Minimal scalar observation, common space and individual additional spaces. |
| dependency | [removing common kernels of the noise maps](Yin_C_F0622_v1.md#reconstruct) | Final quotient after the common kernel removals. |
| dependency | [the relative pivot argument (3)](Yin_C_F0637_v1.md#relative) | Recovering all marked coordinates by one more noise generator. |
| dependency | [the two-range recurrence (15) and vector test (18)](Yin_C_F0623_v1.md#spread) | Uniform scalar visibility and the extra Gaussian columns. |
| dependency | [the single-orientation prescription](Yin_C_F0626_v1.md#statement) | Scalar supports, interpolation theorem and its dimension count. |
| dependency | [the single-row test (5)–(8)](Yin_C_F0626_v1.md#linear) | Actual forces in the quotient and the restricted row estimate. |
| dependency | [rectangle and interpolation proof](Yin_C_F0626_v1.md#rectangle) | Simultaneous interpolation from the cross span. |
| dependency | [old equation count](Yin_C_F0626_v1.md#variables) | Use of small full nullity and missing columns. |
| dependency | [the explicit precision](Yin_C_F0626_v1.md#precision) | Precision at the scale of the cube of the logarithm. |
| dependency | [the channel calculation (3)](Yin_C_F0638_v1.md#form) | Marked factorization and its transpose sign. |
| dependency | [the mixed derivative estimate](Yin_C_F0636_v1.md#statement) | Kernel, conditions, deletions and mixed estimate. |
| dependency | [the first derivative estimate (4)](Yin_C_F0636_v1.md#argument) | Both pairing lists in the Boolean argument. |
| dependency | [the weighted argument (5)–(6)](Yin_C_F0636_v1.md#weights) | Weighted control on the full second set of variables. |
| dependency | [finite polynomial choices](Yin_C_F0636_v1.md#choices) | Common first conditions chosen from a finite polynomial list. |
| dependency | [the ordered subtraction](Yin_C_F0636_v1.md#cancellation) | Mixed derivative subtraction for each orientation. |
| dependency | [compatible case](Yin_C_F0638_v1.md#directions) | Paired matrix response to be prescribed here. |
| dependency | [height grid](Yin_C_F0637_v1.md#heights) | Shrinking grid, height tests and pointwise failure bound. |
| dependency | [the prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement) | Recovery of the first component from the prescribed subspaces. |
| dependency | [construction of the fixed spaces](Yin_C_F0635_v1.md#fixed) | Counting the possible individual pairs and their dimensions. |
| dependency | [the integrated deficit bound (4)](Yin_C_F0500_v1.md#oscillation) | Integrated log norm deficits for each fixed vector. |
| dependency | [the two-column test](Yin_C_F0638_v1.md#sites) | Relative comparison from the largest nonzero minors. |
| dependency | [the disjoint star selection](Yin_C_F0638_v1.md#cube) | Selection at several disjoint rows with common exterior. |
| dependency | [independent candidate representation](Yin_C_F0441_v1.md#statement) | Eligible cuts, frequencies and fixed weights of the two candidates. |
| dependency | [comparison of the two ratios](Yin_C_F0633_v1.md#primary) | Exposure and propagation of the two heights. |
| dependency | [the box inequality](Yin_C_F0442_v1.md#box) | Independent group inequality at the four rows. |
| dependency | [the simultaneous grouping](Yin_C_F0624_v1.md#selection) | Degree argument for the whole cofactor list including differences. |
| dependency | [the ordered packet theorem](Yin_C_F0497_v1.md#statement) | Two alternatives with the same label and a common leaf pool. |
| dependency | [the one-site packet count](Yin_C_F0637_v1.md#cube) | Counts on the secondary product and summable exception estimates. |
| dependency | [the finite-dimensional selection convention](Yin_C_F0583_v1.md#convention) | Borel tests for finite-dimensional choices. |
| dependency | [the final projection estimate](Yin_C_F0633_v1.md#sketch) | Supplying Gaussian sources as omitted columns before reconstruction. |
| dependency | [deterministic stages](Yin_C_F0507_v1.md#columns) | Shrinking area and dimension losses on larger regions. |

### Decision constraints-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T17:56 |
| status | proved |
| reason | The two ordinary equations admit equal marked drives even for different constraints. The common joint prescription, rank-dependent minors and mixed subtraction recover the prescribed scalar. The independent review confirms that the last forcing cancels the later probes and that the individual projection family is chosen before them. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Paired projected tests](#statement) | Both tests, all stated levels up to vanishing area, initial choices, projection families and order of sampling. |
| argument | [Common forcing](#argument) | Whole proof including the common tuple, mixed derivatives and level-independent recovery. |
| support | [Relative visibility](#visibility) | All linear combinations of observed and projected columns, including dependent lists. |
| support | [Two solutions](#prescription) | Simultaneous response from equal sparse drives in (4). |
| support | [Mixed cancellation](#mixed) | Difference of cofactors, finite choices, and compatible prescriptions (6) and (7) for possibly incompatible inverses. |
| support | [Column observation](#observation) | First coefficient and explicit remainder in the leaf tests. |
| support | [Grid](#disk) | Area deficits, changing ranks, incidence and grouping at four primary sites. |
| support | [Recovery](#recovery) | Separate treatment of the second Gaussian list and a fixed count of possible projections. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular samples of the rational expression. |
| dependency | [the array and strict expansion hypotheses](Yin_C_F0623_v1.md#statement) | Array, channel, strict block and free denominator assumptions. |
| support | [the paired comparison](Yin_C_F0638_v1.md#statement) | Earlier result requiring the two kernel spaces to match. |
| dependency | [the constrained middle equations](Yin_C_F0621_v1.md#border) | Physical residuals for both orientations and the fixed border. |
| dependency | [ordinary sites with their two ranges](Yin_C_F0502_v1.md#ordinary) | Choice of omitted sites and the two exterior bounds. |
| dependency | [the deterministic stages for the source count](Yin_C_F0623_v1.md#certificates) | Initial interval and auxiliary Gaussian slots. |
| dependency | [Gaussian column estimate](Yin_C_F0624_v1.md#pencil) | Square projections, transversality and polynomial upper bounds. |
| dependency | [the normalized algebra construction](Yin_C_F0623_v1.md#active) | Finite substitution, selector on the nonconstant part and the trace on the final quotient. |
| dependency | [simple type argument](Yin_C_F0628_v1.md#actions) | Separation of the simple nonconstant channel action from constant types. |
| dependency | [minimal row pair](Yin_C_F0622_v1.md#statement) | Minimal scalar observation, common space and individual additional spaces. |
| dependency | [removing common kernels of the noise maps](Yin_C_F0622_v1.md#reconstruct) | Final quotient after the common kernel removals. |
| dependency | [the relative pivot argument (3)](Yin_C_F0637_v1.md#relative) | Recovering all marked coordinates by one more noise generator. |
| dependency | [the two-range recurrence (15) and vector test (18)](Yin_C_F0623_v1.md#spread) | Uniform scalar visibility and the extra Gaussian columns. |
| dependency | [the single-orientation prescription](Yin_C_F0626_v1.md#statement) | Scalar supports, interpolation theorem and its dimension count. |
| dependency | [the single-row test (5)–(8)](Yin_C_F0626_v1.md#linear) | Actual forces in the quotient and the restricted row estimate. |
| dependency | [rectangle and interpolation proof](Yin_C_F0626_v1.md#rectangle) | Simultaneous interpolation from the cross span. |
| dependency | [old equation count](Yin_C_F0626_v1.md#variables) | Use of small full nullity and missing columns. |
| dependency | [the explicit precision](Yin_C_F0626_v1.md#precision) | Precision at the scale of the cube of the logarithm. |
| dependency | [the channel calculation (3)](Yin_C_F0638_v1.md#form) | Marked factorization and its transpose sign. |
| dependency | [the mixed derivative estimate](Yin_C_F0636_v1.md#statement) | Kernel, conditions, deletions and mixed estimate. |
| dependency | [the first derivative estimate (4)](Yin_C_F0636_v1.md#argument) | Both pairing lists in the Boolean argument. |
| dependency | [the weighted argument (5)–(6)](Yin_C_F0636_v1.md#weights) | Weighted control on the full second set of variables. |
| dependency | [finite polynomial choices](Yin_C_F0636_v1.md#choices) | Common first conditions chosen from a finite polynomial list. |
| dependency | [the ordered subtraction](Yin_C_F0636_v1.md#cancellation) | Mixed derivative subtraction for each orientation. |
| dependency | [compatible case](Yin_C_F0638_v1.md#directions) | Paired matrix response to be prescribed here. |
| dependency | [height grid](Yin_C_F0637_v1.md#heights) | Shrinking grid, height tests and pointwise failure bound. |
| dependency | [the prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement) | Recovery of the first component from the prescribed subspaces. |
| dependency | [construction of the fixed spaces](Yin_C_F0635_v1.md#fixed) | Counting the possible individual pairs and their dimensions. |
| dependency | [the integrated deficit bound (4)](Yin_C_F0500_v1.md#oscillation) | Integrated log norm deficits for each fixed vector. |
| dependency | [the two-column test](Yin_C_F0638_v1.md#sites) | Relative comparison from the largest nonzero minors. |
| dependency | [the disjoint star selection](Yin_C_F0638_v1.md#cube) | Selection at several disjoint rows with common exterior. |
| dependency | [independent candidate representation](Yin_C_F0441_v1.md#statement) | Eligible cuts, frequencies and fixed weights of the two candidates. |
| dependency | [comparison of the two ratios](Yin_C_F0633_v1.md#primary) | Exposure and propagation of the two heights. |
| dependency | [the box inequality](Yin_C_F0442_v1.md#box) | Independent group inequality at the four rows. |
| dependency | [the simultaneous grouping](Yin_C_F0624_v1.md#selection) | Degree argument for the whole cofactor list including differences. |
| dependency | [the ordered packet theorem](Yin_C_F0497_v1.md#statement) | Two alternatives with the same label and a common leaf pool. |
| dependency | [the one-site packet count](Yin_C_F0637_v1.md#cube) | Counts on the secondary product and summable exception estimates. |
| dependency | [the finite-dimensional selection convention](Yin_C_F0583_v1.md#convention) | Borel tests for finite-dimensional choices. |
| dependency | [the final projection estimate](Yin_C_F0633_v1.md#sketch) | Supplying Gaussian sources as omitted columns before reconstruction. |
| dependency | [deterministic stages](Yin_C_F0507_v1.md#columns) | Shrinking area and dimension losses on larger regions. |
| review | [Independent review](../audits/reviews/Yin_R_F0645_v1.md#finding) | Independent review of the two tests with unequal denominator constraints and the order of projection choices. |

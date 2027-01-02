---
author: Yin
---

# Two diagonal entries suffice for arbitrarily slow decay with the comparison and zero logarithm

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route), I investigated the loss allowed at size two by C3042 on 2 January 2027 UTC.
The construction uses the form of C2622 (5) with the adjusted function from C3061.
The choice of this function will depend on a prescribed rate.
The integral matrix and the action will stay fixed.

## Statement

### Commuting tests

Use left convolution, regular trace summed on matrix diagonals, and
\[
 b_T(s)=\mathrm t\mathbf1_{(0,s]}(|T|),\qquad
 \mathcal P(T)=\mathrm t\log |T|\quad\text{omitting zero}.
\]
Take \(L=\mathbb Z^6\) with basis \(u,v,u',v',z,z'\).
For the functions constructed in C3061 put
\[
 F=f(u,v),\quad F'=f(u',v'),\quad
 d=z+z^{-1}-z'-{z'}^{-1},\qquad D=dF/F'.                             \tag{1}
\]
Here the functions are evaluated in the torus coordinates dual to the indicated group elements.
These \(D\) are smooth, selfadjoint, of infinite support, injective and satisfy \(\mathcal P(D)=0\).
The dyadic denominator and decay bounds of C2622 (2) hold with uniform constants.

For **every** torsion-free abelian extension \(A\supset L\), the scalar and matrix bounds C2709 (1)–(3) hold with constants uniform over this family of \(D\).
In particular, at bounded degree and number of collected terms, a nonzero \(P\in(\mathbb C A)[t]\) satisfies
\[
             \Pr\{|P(D)|\le x\max|c_{a,j}|\}\le C x^\gamma
                   \qquad(0<x\le1),                                   \tag{2}
\]
where \(c_{a,j}\) are its formal coefficients at \(a t^j\), with Haar probability on \(\widehat A\).
With bounded dimensions as well, a polynomial matrix \(M\) with these bounds per entry has its formal generic rank \(r\) almost everywhere.
In decreasing order of its positive singular values, for \(1\le j\le r\),
\[
 \Pr\{|\log\sigma_j(M(D))-\log(h_j/h_{j-1})|>t_0\}
          \le C e^{-\gamma t_0},\qquad
 |\mathcal P(M(D))-\log h_r|\le C .                                  \tag{3}
\]
Here \(t_0\ge0\), \(h_0=1\) and \(h_j\) is the largest modulus of a collected coefficient in any formal \(j\)-minor.
The determinant assertion includes \(r=0\).
The constants \(C<\infty,\gamma>0\) in (2) and (3) may depend on the indicated bounds alone.

### Two occurrences

Let \(G=L\rtimes\langle s\rangle\) with \(s\) of infinite order acting by conjugation according to
\[
  u\mapsto u',\quad v\mapsto u'{v'}^{-1},\quad
  u'\mapsto u,\quad v'\mapsto uv^{-1},\quad
  z\mapsto z,\quad z'\mapsto z'.
\]
It is torsion-free and finitely presented with an abelian subgroup of index two.
Use the fixed selfadjoint integral matrix
\[
           X=\begin{pmatrix}0&d s\\s^{-1}d&0\end{pmatrix}.
\]
For **every** nonnegative function \(p(t)\to0\) at positive infinity there is one \(D\) in (1) for which \(T=X-D I_2\) is injective and
\[
         b_T(e^{-t})\ge p(t)\quad\text{for all sufficiently large }t,
         \qquad
         \mathrm t\big((\log^-|T|)^q\big)=\infty\quad\text{for every }q>0 .         \tag{4}
\]
Here \(\log^- a=\max(0,-\log a)\) on \(a>0\), with integration of its \(q\)-th power over the positive spectrum.
Thus \(\mathcal P(T)=-\infty\).
In a two-by-two abelian representation after unitary conjugation, the larger singular value has bounded negative logarithmic moments of every positive order, uniformly in the choice of \(D\).
For this same family and group, every scalar difference \(Y-D\) with \(Y\) in the division closure of \(\mathbb C G\) is an affiliated unit with both parts of the logarithm integrable.

The construction persists in a fixed finitely presented torsion-free metabelian extension in which the double exponential summability of C2622 (3) also holds for \(D\).
Moreover the same \(D\) retains the comparison by the quotient in C2622 (6) if one includes the indicated additional signed permutations of the lamps in an action.
This last assertion concerns the extended action.
No integral example of (4) follows, since \(D\) has infinite support.

## Argument

### The uniformity over the functions

We use a consequence of the proof of C2708.
For fixed dimension and list length its estimate (1) holds uniformly for a family of smooth lists \(\Phi\) if every sequence has a subsequence converging in all derivatives and every such limit has the stated absence of flat points for exponential polynomial combinations.

Indeed, in a contradiction to C2708 (2) for the family, pass first to a subsequence converging in all derivatives.
The grouping, coefficient normalization by \(M\) there and estimates for the bounded frequency sums \(P_j/M\) do not use \(\Phi\).
At the points \(x_n\) converging to \(x_*\), the jets of \(\Phi_n(x_n+\cdot)\) at zero converge to those of \(\Phi_*(x_*+\cdot)\) for the limiting list.
Thus all derivatives of fixed orders of the normalized amplitudes \(B_j\) at zero remain bounded.
The elimination in C2708 (3) applies unchanged to the distant frequencies.
The group attaining \(M\) has a nonzero limiting exponential polynomial vector and gives a flat point for the limiting list, a contradiction.
This proves the same derivative estimate with uniform order \(J\) and constants.
The proof of C2708 (4) then uses only a common bound for the derivatives of the lists through \(J+1\), which follows by the subsequence hypothesis.

To see that no additional dependence is needed when removing frequency costs, run the induction there on the number of characters with the family allowed at each step.
The one-character case uses the uniform box estimate at frequency zero.
In the first case after C2708 (7) the replacement inside each cluster uses only a common supremum bound.
The merged coefficient estimate uses the character bound C2708 (5), independent of the lists, and then the uniform version of (4) there.
In the second case the exceptional set for \(U_I\) uses the uniform induction hypothesis with fewer characters.
The estimate upon freezing the amplitudes uses only common bounds on values and first derivatives.
The final rescaled box estimate uses just the constant list \(1\).
Thus the same two contradictions to (7) prove the asserted consequence.

Apply this to \((1,D,\ldots,D^l)\) at each fixed \(l\).
By C3061 every sequence has a subsequence converging in all derivatives, since \(f\) is uniformly bounded away from zero.
For an exponential polynomial test \(\sum_j B_j(x,y)D^j\) in the limit, use \(x\) for the first two angles, \(y\) for the last four.
At least one \(B_j\) is nonzero.
As in C2709, for this index \(B_j d^j\) is nonzero analytic, so has nonzero Taylor series at the point under consideration.
The series remains nonzero upon multiplication by the smooth unit \((F')^{-j}\).
Some derivative in \(y\), restricted to the given \(y\), therefore leaves a coefficient with nonzero jet in \(x\).
All coefficients so differentiated in \(B_j d^j (F')^{-j}\) are exponential polynomials in \(x\).
A flat point for the original test would now give a flat point for the resulting nontrivial test on \(F\), excluded by C3061 property 4.
This also covers the actual functions by constant sequences.

Grouping by \(a\), the largest Euclidean norm of a coefficient vector is at least \(\max|c_{a,j}|\).
Normalizing by the largest norm gives (2) by the uniform estimate just proved.
The exterior power proof of C2709 applies with the same uniformity.
In detail, a generic maximal nonzero minor remains nonzero almost everywhere by (2), and all larger minors vanish identically.
In rank \(r>0\), the product of the first \(j\) singular values is at most \(C h_j\), by the common supremum bound on \(D\) and the bounded dimensions, degrees and term counts for the minors.
It dominates the absolute value of a minor having a coefficient of modulus \(h_j\).
Hence by (2) the logarithm of the ratio of this product to \(h_j\) has a uniform exponential tail in absolute value.
Taking successive differences and integrating at order \(r\) give the two bounds in (3).
At rank zero the matrix is zero.

### Operations on the six coordinates

All the coefficients in (1) use the two reciprocal bounds in C3061 (1) on disjoint pairs, with \(d\) using only the two remaining coordinates.
Thus the coefficient argument of C2622 (2) applies with uniform constants, including absolute summability.
Finite support would contradict (2) here by taking the indeterminate minus that group-ring element.
The functions \(F,F'\) are positive with identical laws, so their logarithmic contributions cancel.
The factor \(d=(z-z')(1-(zz')^{-1})\) is injective with logarithm zero by the circle integral as in C2622.
Each factor in absolute value has the law of \(|1-w|\) for \(w\) uniform on the circle, with sublevel at most \(C x\) for \(0<x\le1\).
Thus \(\Pr\{|d|\le x\}\le C'\sqrt x\) by using threshold \(\sqrt x\) on the two factors, with no independence needed.
This proves the assertions on \(D\).

The formula for the action of \(s\) squares to the identity.
An explicit finite presentation uses the commuting basis of \(L\) and these conjugation relations.
Indeed every word collects as \(l s^n\) and the semidirect product distinguishes these forms.
Projection to the integers and torsion-freeness of \(L\) prove torsion-freeness.
The subgroup \(L\times\langle s^2\rangle\) has index two.
The scalar conclusion follows from C3042 (1) and (3), with its abelian subgroup \(N=L\) and locally indicable quotient \(\mathbb Z\).
Its hypothesis on all nonzero polynomials follows from (2) and boundedness for each fixed polynomial.

### The two singular values

Conjugate \(T\) by multiplying on the left by \(\operatorname{diag}(1,s)\) and on the right by its adjoint.
The resulting matrix lies over the abelian subgroup \(L\), where the regular trace is unchanged by restriction.
Put \(a=(\theta,\phi)\), \(a'=(\theta',\phi')\) for the two pairs of angles.
They are independent and uniform.
The matrix becomes
\[
           d K,\qquad
           K=\begin{pmatrix}
              -f(a)/f(a') & 1\\
              1 & -f(\sigma a')/f(\sigma a)
             \end{pmatrix},
           \qquad
           \det K=\frac{R_f(a)}{R_f(a')}-1 .                           \tag{5}
\]
Indeed conjugation by \(s\) takes \(F\) to \(f(u',u'{v'}^{-1})\) and \(F'\) to \(f(u,uv^{-1})\).
The independent ratios have no atoms by C3061, so equality has probability zero.
This proves injectivity since \(d\ne0\) almost everywhere.
The larger singular value of \(K\) is between one and a common constant by the off-diagonal entry and the bounds on \(f,f^{-1}\).
The larger singular value of \(d K\) therefore has the asserted moments by the bound on \(d\).
The smaller singular value is at most \(4|\det K|\).

For \(a,a'\in E_j\) we have \(|\log(R_f(a)/R_f(a'))|\le2\epsilon_j\).
When \(0<\epsilon_j\le1/100\), the smaller singular value of \(dK\) is at most \(16\epsilon_j\).
The probability of this event on the two pairs of angles is at least
\[
            c_* 4^{-j},\qquad c_*=\big(1/(10(2\pi)^2)\big)^2,
\]
because \(E_j\) has side lengths \(2^{-j}\) and \(1/10\).
Enlarge the required lower bound to \(p_*(t)=\max(p(t),1/\log(e+t))\).
Choose \(1\le T_1<T_2<\cdots\) tending to infinity so that \(p_*(t)\le c_*4^{-j}\) whenever \(t\ge T_j\).
Use the **one** function supplied by C3061 with \(\epsilon_j=e^{-T_{j+1}}/100\) for all \(j\).
For \(T_j\le t\le T_{j+1}\) the smaller singular value is then at most \(e^{-t}\) on the indicated event and is positive almost everywhere.
It contributes one unit per such fiber to the count.
This proves the lower bound for all \(t\ge T_1\).
For \(q>0\), the moment is at least \(t^q/\log(e+t)\) for every such \(t\), hence infinite.
The positive log part is bounded by the norm and the finite trace.

### Additional actions

Replace \(L\) by \(N=\mathbb Z[1/2]^6\) and add a commuting infinite letter \(h\) to the acting group with \(h\) doubling all coordinates.
The result \(N\rtimes\mathbb Z^2\) is metabelian and torsion-free by projection.
A finite presentation uses the previous relations, \([h,s]=1\) and \(h l h^{-1}=l^2\) for each basis element.
In the presented group the subgroups \(h^{-n}L h^n\), \(n\ge0\), are nested, and the natural map to the semidirect product is injective on each, by the commuting generators and their independent images.
Their union is normal by the relations, with quotient freely generated as an abelian group by \(h,s\), as seen also by projection.
This proves the presentation.
The laws persist by restriction and the scalar assertion still applies with quotient \(\mathbb Z^2\).
Binary expansion gives length \(O(\log(2+\|m\|_\infty))\) for \(m\in L\), by conjugating by \(h\) to double the preceding integer powers.
Thus the decay in C2622 (2) again implies its (3) by the proof there, with an exponent independent of the chosen rate.

Finally one can separately include further free acting letters on the six coordinates, inverting \(u\), exchanging \(u,v\), exchanging the ordered pairs, and exchanging \(z,z'\), respectively.
They can commute with the dilation since their actions do.
These additions need not preserve the previously asserted index or metabelian property.
As in C2622 (6), if \(U=D-D^\iota\) uses the inversion and \(V=U+U^\pi\) uses the exchange of \(u,v\), they equal \(d\delta/F'\) and \(d a_0/F'\), respectively, with \(a_0\) the sum of the two differences in C3061 property 2.
Consequently \(V\) is injective with finite logarithm and \(V^{-1}U\) is the comparison projection of trace \(1/2\).
Ordinary pair exchange sends \(D\) to \(d F'/F\) and exchange of \(z,z'\) sends it to \(-D\).
All these conjugates belong to the same abelian algebra.

## Current assessment

[Selected decision](#decision-reviewed-two-entries)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T09:24 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrarily slow positive singular decay at size two on a fixed torsion-free virtually abelian group with uniform commuting tests and zero logarithm for the infinite diagonal coefficient. |
| argument | [Argument](#argument) | Uniformity by convergence of jets, the two independent quotients in the determinant and a choice of one function for all thresholds. |
| dependency | [C3061](Yin_C_A3061_v1.md#statement) | Simultaneous bounds, comparison, atomlessness with prescribed small variations, and compactness with nonflatness of limits. |
| dependency | [C2708](Yin_C_A2708_v1.md#decision-reviewed-uniform-characters) | The proof of (1) through (7), with uniform derivative estimates proved here for varying smooth lists. |
| dependency | [C2709](Yin_C_A2709_v1.md#decision-reviewed-minor-scales) | Separation of the six variables and the exterior power argument for (1)–(3). |
| dependency | [C2622](Yin_C_A2622_v1.md#decision-reviewed-single-dyadic-coefficient) | The form (5), circle integral, coefficient bounds, binary length argument and additional comparison actions (6). |
| dependency | [C3042](Yin_C_A3042_v1.md#decision-reviewed-sharp-separation) | The scalar difference conclusion of (3) under (1) in a locally indicable quotient. |

### Decision reviewed-two-entries

| Field | Value |
| --- | --- |
| date | 2027-01-02T09:30 |
| status | proved |
| reason | The uniform commuting estimates survive the variation of the function. At two occurrences the determinant compares independent atomless ratios. A single sequence of tolerances gives the required lower bound at every sufficiently large threshold. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrarily slow positive singular decay at size two on a fixed torsion-free virtually abelian group with uniform commuting tests and zero logarithm for the infinite diagonal coefficient. |
| argument | [Argument](#argument) | Uniformity by convergence of jets, the two independent quotients in the determinant and a choice of one function for all thresholds. |
| dependency | [C3061](Yin_C_A3061_v1.md#decision-reviewed-amplitude) | Simultaneous bounds, comparison, atomlessness with prescribed small variations, and compactness with nonflatness of limits. |
| dependency | [C2708](Yin_C_A2708_v1.md#decision-reviewed-uniform-characters) | The proof of (1) through (7), with uniform derivative estimates proved here for varying smooth lists. |
| dependency | [C2709](Yin_C_A2709_v1.md#decision-reviewed-minor-scales) | Separation of the six variables and the exterior power argument for (1)–(3). |
| dependency | [C2622](Yin_C_A2622_v1.md#decision-reviewed-single-dyadic-coefficient) | The form (5), circle integral, coefficient bounds, binary length argument and additional comparison actions (6). |
| dependency | [C3042](Yin_C_A3042_v1.md#decision-reviewed-sharp-separation) | The scalar difference conclusion of (3) under (1) in a locally indicable quotient. |
| review | [R3057](../audits/reviews/Yin_R_A3057_v1.md#finding) | Independent check of uniformity, both singular values, the scalar distinction, and the two kinds of extensions. |

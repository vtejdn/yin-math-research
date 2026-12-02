---
author: Yin
---

# A single rational stable letter in the scaling HNN extension

The group and accepted vertex inputs are those of [L88 v1](../ledger/Yin_L_A0088_v1.md) and [L88 v2](../ledger/Yin_L_A0088_v2.md), whose added coverage is independently checked in [R313 v2](../audits/reviews/Yin_R_A0313_v2.md#positive-comparison-finding).
This mixed source-and-project argument identifies an actual rational-coefficient subspace on which a single-stable-letter map is injective, an obstruction to universal scalar clearing, and its exact first possible two-term failure.
It does not assert injectivity on every rational tensor or equality of canonical and abstract matrix ranks.
The complete argument and its input interfaces were independently checked in [R316](../audits/reviews/Yin_R_A0316_v1.md#single-letter-finding).

## Statement

Let
\[
 V=\Gamma(3)\le\mathrm{SL}_3(\mathbb Z),\qquad
 b=I+3E_{12},\qquad
 G=\langle V,t\mid t^{-1}bt=b^2\rangle,
\]
\[
 R=\mathbb CV,\quad\Lambda=\mathbb C[b^{\pm1}],\quad
 D=\operatorname{Div}_{U(V)}(R),\quad F=\mathbb C(b),\quad
 \theta(f(b))=f(b^2).
\]
Use the known actual division-ring property of \(D\) and the canonical subgroup affiliated inclusions.
Set
\[
 M=D_F\otimes_F{}_{\theta}D,\qquad
                 \mu(a\otimes d)=atd\in U(G).
\]
The first factor has ordinary right \(F\)-multiplication; on the second, \(q\in F\) acts on the left as multiplication by \(\theta(q)\).
All tensors are algebraic.
The map is well-defined because \(qt=t\theta(q)\).

The following assertions hold.

1. If a finite tensor presentation \(\xi=\sum_i a_i\otimes d_i\) has nonzero \(s,u\in R\) with \(sa_i,d_i u\in R\) for every \(i\), then \(\mu(\xi)=0\) implies \(\xi=0\).
   This is a sufficient certificate for the presented tensor, not a claim that arbitrary vertex rational lists have common scalar denominators.
2. Put \(c=I+3E_{13}\), \(z=I+3E_{32}\), and \(H=\langle b,c,z\rangle\).
   This is the actual Heisenberg centralizer of \(b\) in \(V\), with \([c,z]=b^3\), and its actual division closure \(K_H=D(H)\) is the two-sided Ore field of fractions of \(\mathbb CH\).
   Let \(X_H=K_HR\), \(Y_H=RK_H\), with finite sums understood, and put
   \[
   \mathcal M_H=\operatorname{span}_{\mathbb C}
        \{a\otimes d:a\in X_H,\ d\in Y_H\}\subset M.
   \]
   Then \(\mu|_{\mathcal M_H}\) is injective, in particular on the embedded \(K_H\otimes_F{}_{\theta}K_H\).
   No \(F\)-module closure of the two leg spaces is assumed.
   The actual first-leg space is proper: \((2-e)^{-1}\), where \(e=I+3E_{21}\) is a group element, belongs to \(D\) but not to \(X_H\).
3. Set \(u_0=e=I+3E_{21}\), \(v_0=beb^{-1}\), \(p=2-u_0\) and \(q=2-v_0\), as elements of the group ring.
   The actual inverses \(p^{-1},q^{-1}\in D\cap\mathcal N(V)\) are bounded, but no nonzero \(s\in R\) has both \(sp^{-1},sq^{-1}\in R\).
   This refutes a universal common-scalar-denominator step, not the injectivity of \(\mu\).
4. With \(E=D\cap tDt^{-1}\) inside \(U(G)\),
   \[
   \begin{split}
   &\mu\text{ has no nonzero kernel tensor with a presentation of length at most two}\\
   &\hspace{35mm}\Longleftrightarrow E=F,
   \end{split}
   \]
   and the exact actual intersection is
   \[
   E=\{f(b)\in U(\langle b\rangle):f(b)\in D,\ f(b^2)\in D\}.
   \]
   Here \(f\) may be a measurable function modulo Haar-null sets.
   The equality \(E=F\) itself is not asserted.
5. If \(f\in U(\langle b\rangle)\) and either \(sf=p\) or \(fs=p\) for \(0\ne s\in R\), \(p\in R\), then \(f\in F\).
   Thus any nonrational candidate for the preceding intersection lies beyond both single scalar group-ring fraction classes.

These are conclusions about one actual stable-letter interface.
They do not prove a full graph-ring injection, whole-group complex strong Atiyah, or an equality between abstract division ranks and canonical regular ranks.

## Argument

### The actual map and its sides

Put
\[
 V=\Gamma(3),\quad b=I+3E_{12},\quad
 G=\langle V,t\mid t^{-1}bt=b^2\rangle,\quad
 R=\mathbb C V,\quad \Lambda=\mathbb C[b^{\pm1}],
\]
\[
 D=\operatorname{Div}_{U(V)}(R),\qquad F=\mathbb C(b).
 \tag{1}
\]
The retained congruence-vertex result makes this particular \(D\) a division ring.
The canonical subgroup maps put it inside \(U(G)\).
Define
\[
 \theta:F\longrightarrow D,\qquad f(b)\longmapsto f(b^2).
 \tag{2}
\]
This map has image \(\mathbb C(b^2)\); it is not asserted to be onto \(F\).
Conjugation by the actual unit \(t\), and uniqueness of inverses in \(U(G)\), extend the group relation to
\[
                         qt=t\theta(q)\qquad(q\in F).
 \tag{3}
\]

In
\[
                    M=D_F\otimes_F{}_\theta D
 \tag{4}
\]
the first factor is a right \(F\)-module by ordinary right multiplication, and the second is a left \(F\)-module by \(q\cdot d=\theta(q)d\).
Both also have their outer \(D\)-actions.
The map to be tested is therefore well-defined:
\[
                  \mu:M\longrightarrow U(G),\qquad
                         a\otimes d\longmapsto atd.
 \tag{5}
\]
Indeed \((aq)td=at\theta(q)d\), with no reversal of \(\theta\).

The [FSP26 ring normal-form input](../audits/literature/FSP26/Yin_U001.md#normal-form-and-semifir-chain) puts the corresponding tensors in the one-positive-stable-letter part of the abstract HNN ring of the vertex division ring.
Its map to \(U(G)\) uses the actual inclusion of \(D\) and the actual \(t\).
The established abstract normal form does not assert that this further map is injective.
Even injectivity of (5) would concern just this part of the ring.
Injectivity on the full graph ring, and equality of its abstract division rank with canonical regular matrix rank, would still be further requirements.

### What survives exact clearing of vertex denominators

First consider
\[
 \mu_0:R_\Lambda\otimes_\Lambda{}_\theta R
                  \longrightarrow\mathbb C G,\qquad
                         x\otimes y\longmapsto xty.
 \tag{6}
\]
Here \(\theta\) on \(\Lambda\) is the same substitution as in (2).
This map is injective.
For completeness choose representatives \(v\) of the distinct sets \(v\langle b\rangle\) in \(V\).
The first \(R\) is the free right \(\Lambda\)-module \(\bigoplus_v v\Lambda\), so the tensors \(v\otimes y\), \(y\in V\), are a complex basis of the source of (6).
If \(v_1ty_1=v_2ty_2\), then
\[
                 t^{-1}v_2^{-1}v_1t=y_2y_1^{-1}\in V.
 \tag{7}
\]
Britton reduction forces \(v_2^{-1}v_1\in\langle b\rangle\).
The representatives coincide, and then \(y_1=y_2\).
Thus their images are distinct group elements.
This uses the actual HNN embedding, not a homomorphism to a residually finite image.

Let \(j\) be the canonical map from the source of (6) to \(M\).
Since \(\mu j\) is (6) followed by the faithful group-ring inclusion, \(j\) is injective too.
No localization-flatness assertion is used to establish this fact.

Suppose a finite tensor presentation
\[
                           \xi=\sum_i a_i\otimes d_i
 \tag{8}
\]
has nonzero \(s,u\in R\) satisfying
\[
                            sa_i\in R,\qquad d_i u\in R
                                    \quad\text{for every }i.
 \tag{9}
\]
Then
\[
                           \mu(\xi)=0\quad\Longrightarrow\quad\xi=0.
 \tag{10}
\]
To see this, left multiplication by \(s\) on the first factor is right \(F\)-linear, and right multiplication by \(u\) on the second factor is left \(F\)-linear for the twisted action.
They induce an automorphism \(L_s\otimes R_u\) of \(M\), since both elements are units in the actual \(D\).
Its value on (8) lies in the image of \(j\), with polynomial tensor representative
\[
                            \eta=\sum_i sa_i\otimes d_i u.
 \tag{11}
\]
Moreover \(\mu j(\eta)=s\mu(\xi)u\).
If the latter is zero, injectivity of (6) gives \(\eta=0\), and the automorphism gives \(\xi=0\).
The multiplication orders in (9)--(11) are essential.

For fixed \(s,u\), this proves injectivity on
\[
              (L_{s^{-1}}\otimes R_{u^{-1}})
                        j(R\otimes_\Lambda{}_\theta R).
 \tag{12}
\]
A supplied finite certificate (9) is checkable by exact finite group-ring identities after clearing its stated denominators.
The union of (12) is not asserted to exhaust \(M\).

### An actual arithmetic rational-coefficient family

Take
\[
 c=I+3E_{13},\qquad z=I+3E_{32},\qquad H=\langle b,c,z\rangle\le V.
 \tag{13}
\]
Matrix multiplication gives
\[
 b\text{ central in }H,\qquad[c,z]=b^3,
\]
\[
 b^m c^n z^k=
 \begin{pmatrix}
  1&3m+9nk&3n\\
  0&1&0\\
  0&3k&1
 \end{pmatrix}
       \qquad(m,n,k\in\mathbb Z).
 \tag{14}
\]
The entries give unique triples.
Thus \(H\) is torsion-free nilpotent, with central subgroup \(\langle b\rangle\) and quotient \(\mathbb Z^2\).
It is elementary amenable.
In fact it is the full centralizer of \(b\) in \(V\): commuting with \(E_{12}\) forces the \(21,23,31\) entries to vanish and the \(11,22\) entries to agree; the determinant and level-three condition force all diagonal entries to be one, and the remaining three entries are multiples of three.
Formula (14) supplies all of them.
No assertion about the centralizer of \(b\) in \(D\) follows from this group calculation.

Write
\[
                           K_H=D(H)\subset U(H)\subset U(G).
 \tag{15}
\]
The published [Rei06 scalar Ore input](../audits/literature/Rei06/Yin_U001.md#scalar-ore-input), Addendum 6.4(O), printed p. 127/PDF p. 137, gives the actual classical Ore description for this torsion-free elementary-amenable group.
That exact paragraph was re-read for this application.
Its right Ore condition becomes the left Ore condition by taking adjoints.
Every nonzero element of \(\mathbb CH\) is an actual unit, also independently because it lies in the known \(D\).
Consequently \(K_H\) is its two-sided classical fraction division ring and embeds in \(D\).
The actual identification and common-denominator conventions are precisely the ones proved in [C370 v2](../claims/Yin_C_A0370_v2.md#the-vertex-division-ring-is-an-actual-affiliated-localization).
This invocation uses the stated Ore theorem, not an audit of its external proof.

Since \(F\) and \(\theta(F)\) are contained in \(K_H\), the map
\[
                         K_H\otimes_F{}_\theta K_H\longrightarrow M
 \tag{16}
\]
is injective: it tensors inclusions of right and left vector spaces over the field \(F\).
For any finite tensor in (16), the left and right Ore conditions supply (9) with \(s,u\in\mathbb CH\setminus\{0\}\).
Thus (5) is injective on the whole image of (16), allowing arbitrary finite rational expressions in this noncommutative Heisenberg division ring.

There is a useful larger, precisely stated complex subspace:
\[
 X_H=K_HR,\qquad Y_H=RK_H,\qquad
 \mathcal M_H=\operatorname{span}_{\mathbb C}
                 \{a\otimes d:a\in X_H,\ d\in Y_H\}\subset M.
 \tag{17}
\]
The spans defining \(X_H,Y_H\) are finite sums in the actual \(D\).
No \(F\)-module structure on \(X_H\) or \({}_\theta Y_H\) is assumed.
For a finite presentation from (17), expand its first coefficients as finite sums \(kv\) and its second coefficients as finite sums \(vk\), with \(k\in K_H,v\in V\).
A common left Ore denominator clears all first \(k\)'s; a common right one clears all second \(k\)'s.
This gives (9), so \(\mu\) is injective on the complex subspace \(\mathcal M_H\).
Original numerators can therefore involve any finite set of elements of \(V\), while the rational denominators in this certified family lie in the stated arithmetic subgroup.

For a noncyclic example, the tensor
\[
 (c-2)^{-1}\otimes(z-3)^{-1}
       +(z-2)^{-1}\otimes(c-3)^{-1}
 \tag{18}
\]
lies in (16) and has nonzero image under \(\mu\).
Its first two coefficients are \(F\)-linearly independent.
Otherwise, since \(F\) is central in \(K_H\), a nontrivial relation between their inverses gives an \(F\)-linear relation between \(c-2\) and \(z-2\).
The distinct \(H/\langle b\rangle\) components \(1,c,z\) forbid that relation after clearing the scalar Laurent denominators.
The second coefficients are nonzero, so (18) is a nonzero tensor, and injectivity applies.
This is actual affiliated nonvanishing, not an assertion that the resulting sum has full canonical support.

The finite-coset first-leg space in (17) is genuinely smaller than \(D\).
For \(e=I+3E_{21}\), all nonzero powers of \(e\) lie outside \(H\), and
\[
                        (2-e)^{-1}
                            =\sum_{n\ge0}2^{-n-1}e^n
 \tag{19}
\]
converges in operator norm.
The summands have distinct \(He^n\) supports.
If (19) had a finite expression in \(U(H)R\), the common left cutoff from [C373 v3](../claims/Yin_C_A0373_v3.md#the-noncommutative-cutoff-gives-the-induced-module-embeddings) would make its finitely many coefficients bounded.
Multiplying the series by this same nonzero \(q\in\mathcal N(H)\) leaves the nonzero component \(2^{-n-1}qe^n\) in every one of those cosets, a contradiction.
Hence (19) is not in \(X_H\).
This proves a restriction of the leg condition; it does not prove that the tensor subspace \(\mathcal M_H\) is intrinsically proper after all \(F\)-balancing.

### A bounded coefficient list that cannot be cleared

The matrices \(b=I+3E_{12}\) and \(e=I+3E_{21}\) generate a free group.
Here is an elementary check on their upper-left two-dimensional block.
On the real projective line, \(b^n\) sends \(x\) to \(x+3n\), and \(e^n\) sends \(x\) to \(x/(3nx+1)\).
For every nonzero integer \(n\), the former sends \(\{|x|<1\}\) into \(\{|x|>1\}\), while the latter sends \(\{|x|>1\}\), including infinity, into \(\{|x|<1\}\).
A cyclically reduced alternating word starting with \(b^n\) and ending with an \(e\)-power sends the outside region into the proper interval \(3n+(-1,1)\); it cannot be the identity.
Conjugation reduces a general mixed reduced word to this case, and nonzero powers of either generator are nonidentity.

Inside this free group, \(u=e\) and \(v=beb^{-1}\) are again a free pair.
A reduced word in \(u,v\) expands to alternating nonzero \(e\)-blocks, with the nontrivial \(b\) separators between blocks of different type; those separators cannot cancel.
Set
\[
                            p=2-u,\qquad q=2-v.
 \tag{20}
\]
Both inverses are actual bounded elements of \(D\), by their geometric series.
Nevertheless no nonzero \(s\in R\) satisfies simultaneously
\[
                              sp^{-1},\ sq^{-1}\in R.
 \tag{21}
\]
Indeed (21) would give \(s=\alpha p=\beta q\).
The [free-pair common-left-multiple obstruction](../ledger/Yin_L_A0081_v2.md#the-free-face-condition-forbids-a-finite-scalar-row-elimination), applied to this explicit pair with nonzero scalar weights, gives \(Rp\cap Rq=0\), a contradiction.
That argument works in the actual \(R=\mathbb CV\), by decomposing over left cosets of the free subgroup.

Thus even two bounded rational vertex coefficients need not admit the common scalar denominator used in (9).
A bounded analytic cutoff does not repair this: its coefficients need not belong to \(R\), so the finite group-element normal form in (6) is then unavailable.
This refutes a proposed universal clearing step, not injectivity of \(\mu\).
It does not prove that every tensor presentation involving this list remains outside the certified subspaces after re-expression.

### The exact first possible two-term failure

There is a smaller precise obstruction than a universal Tor statement.
Let
\[
                               E=D\cap tDt^{-1}\subset U(G).
 \tag{22}
\]
It contains \(F\) by (3).
Then
\[
 \begin{split}
 &\mu\text{ has no nonzero kernel tensor admitting a presentation
             with at most two simple tensors}\\
 &\hspace{45mm}\Longleftrightarrow\quad E=F.
 \end{split}
 \tag{23}
\]
The assertion is about presentation length, not Hilbert rank.

To prove the forward implication, take \(x\in E\) and write \(x=tyt^{-1}\) with \(y\in D\).
Then \(x\otimes1-1\otimes y\) maps to zero.
This tensor is zero if and only if \(x\in F\) and \(y=\theta(x)\).
For necessity, if \(x\notin F\), the two right \(F\)-vectors \(1,x\) are independent; extend them to a basis of \(D_F\), which places the nonzero coefficients \(1,-y\) in separate tensor coordinates.
The case \(x\in F\) reduces by balancing to \(1\otimes(\theta(x)-y)\).
This proves that implication.

Conversely suppose
\[
                              a_1td_1+a_2td_2=0.
 \tag{24}
\]
A one-term relation is trivial because every nonzero coefficient in \(D\) and \(t\) is an actual unit.
For a genuine two-term presentation all four coefficients may therefore be taken nonzero.
Multiplying (24) on the left by \(a_2^{-1}\) and on the right by \(d_1^{-1}t^{-1}\) gives
\[
                    x:=a_2^{-1}a_1
                          =-td_2d_1^{-1}t^{-1}\in E.
 \tag{25}
\]
If \(E=F\), then \(\theta(x)=-d_2d_1^{-1}\).
The original tensor is
\[
 a_1\otimes d_1+a_2\otimes d_2
          =a_2\otimes\bigl(\theta(x)d_1+d_2\bigr)=0,
 \tag{26}
\]
proving (23).

The actual group intersection is \(V\cap tVt^{-1}=\langle b\rangle\), by the same Britton pinch in (7).
For any two subgroups \(J_1,J_2\) of a discrete group,
\[
 U(J_1)\cap U(J_2)=U(J_1\cap J_2)
 \tag{27}
\]
inside the actual affiliated algebra.
For bounded elements this follows from Fourier support in \(\mathcal N(J_1)\cap\mathcal N(J_2)\).
For an element \(x\) of the left side, the two bounded operators
\[
 h=(1+x^*x)^{-1/2},\qquad xh
\]
belong to both subgroup von Neumann algebras by affiliated functional calculus.
Their Fourier supports lie in the subgroup intersection, and \(h\) has zero kernel.
Its inverse is an affiliated operator of that intersection, so \(x=(xh)h^{-1}\) proves (27).
Therefore
\[
                              F\subset E\subset D\cap U(\langle b\rangle).
 \tag{28}
\]

Conjugation extends (2) to the actual measurable-function embedding
\(\theta_U:U(\langle b\rangle)\to U(\langle b^2\rangle)\).
Consequently (22) has the entirely vertex-side description
\[
 E=\{f(b)\in U(\langle b\rangle):
                    f(b)\in D,\quad f(b^2)\in D\}.
 \tag{29}
\]
The notation means measurable functions modulo Haar-null sets, not just rational functions.
If a nonrational \(f\) meeting both conditions in (29) were supplied, it would give the explicit nonzero kernel tensor
\[
                        f(b)\otimes1-1\otimes f(b^2).
 \tag{30}
\]
It would still not by itself be an Atiyah counterexample.
Conversely a proof that (29) equals \(F\) would settle every two-term case of (5), without settling arbitrary tensor lengths.

The inspected subgroup inputs do not establish \(D\cap U(\langle b\rangle)=F\) for this vertex.
FSP26's assertion that the division closure of the edge algebra *inside* the vertex division ring is \(F\) does not identify this intersection with all affiliated edge functions.
C373's actual induced-module injections require the specified finite-coset legs and do not supply that missing equality.
No equality of this kind is assumed here.
The [bounded Kie20 source inspection](../audits/literature/Kie20/Yin_U001.md#complex-coefficients-and-intersection-limit) checks the source cited by FSP26: Proposition 4.6 in arXiv v3 gives subgroup embedding and automorphism extension, with its division closure defined from \(\mathbb ZG\).
It supplies no affiliated-intersection equality and is not silently replaced by a complex-coefficient theorem.
The required complex subgroup inclusion is the separate actual argument of C373 cited above.
A bounded search did not verify a stronger theorem applicable to this vertex; no nonexistence of such a theorem is claimed.

There is a further useful exclusion of simple candidates for (29).
If \(f\in U(\langle b\rangle)\) and
\[
                              sf=p,\qquad 0\ne s\in R,\quad p\in R,
 \tag{31}
\]
then \(f\in F\).
Decompose the two finite group-ring elements over the sets \(g\langle b\rangle\):
\[
                       s=\sum_g g s_g,\qquad p=\sum_g g p_g,
                              \qquad s_g,p_g\in\Lambda .
\]
Choose the common right cutoff \(h=(1+f^*f)^{-1/2}\in\mathcal N(\langle b\rangle)\).
It is an affiliated unit, and both \(h\) and \(fh\) are bounded.
Multiplying (31) on the right by \(h\) gives a finite sum of vectors in disjoint \(g\langle b\rangle\) Hilbert subspaces.
Its coefficients give \(s_gfh=p_gh\), hence \(s_gf=p_g\).
For at least one \(g\), \(s_g\) is a nonzero Laurent polynomial.
It is a unit in the cyclic affiliated algebra, so \(f=s_g^{-1}p_g\in F\).
Taking adjoints gives the same conclusion from \(fs=p\) with \(s\ne0\).
Thus a nonrational member of (29) cannot have a scalar group-ring denominator on either side, even individually.
Any such proposed member must involve vertex rational expressions beyond both single scalar-fraction classes.
This narrows the next test without asserting that all elements of \(D\) admit scalar fractions.

### Contribution and remaining boundary

The positive result is an exact actual-map certificate for the arithmetic rational family (17), including noncommuting vertex fractions and arbitrary finite vertex numerators.
It is obtained by clearing to the already faithful polynomial normal form; it is not new canonical-rank coverage.
The two bounded inverse coefficients in (20) show that this clearing method cannot be extended to arbitrary \(D\)-coefficients merely by invoking their boundedness or their actual division-ring membership.
Repeating larger word sets within the cleared family would add no missing interface.

The next genuinely discriminating input for the shortest unresolved cancellation is the vertex-only simultaneous rationality problem (29), beyond the scalar-fraction exclusion (31).
An explicit nonrational member would refute length-two injectivity by (30); equality with \(F\) would remove all such cancellations and leave higher relative linear dependence as the next question.
Neither outcome can be obtained from the already inspected graph-ring normal form or one-sided finite-coset theorem alone.

No whole-graph ring injection, canonical matrix-rank comparison, unrestricted Tor vanishing, or whole-group A0001 result has been proved.
The retained conclusions are the certified arithmetic family, the explicit clearing obstruction and the exact two-term interface above.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-02T10:46 |
| status | open |
| reason | The actual rational stable-letter subspace theorem, explicit scalar-clearing obstruction, length-two criterion and scalar-fraction exclusion await independent inspection; arbitrary tensors and canonical whole-group ranks remain outside the conclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All five assertions with the actual division ring, module sides, arithmetic family, bounded inverse pair, exact intersection criterion and scalar-fraction boundary. |
| argument | [Argument](#argument) | Whole polynomial normal form, two-sided scalar clearing, arithmetic Ore application, finite-coset and free-pair obstructions, actual affiliated intersection, two-term equivalence and source-scope checks. |

### Decision reviewed-single-letter-interface

| Field | Value |
| --- | --- |
| date | 2026-12-02T11:14 |
| status | proved |
| reason | Independent inspection verifies all five assertions, the actual arithmetic coefficient family, both clearing boundaries and the exact two-term criterion, while leaving its intersection equality and canonical rank comparison open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All five assertions with their finite-presentation quantifiers, actual rings, twisted module sides and stated limitations. |
| argument | [Argument](#argument) | Whole polynomial normal form, scalar clearing, Heisenberg Ore application, finite-coset and free-pair obstructions, affiliated intersection and scalar-fraction exclusion. |
| dependency | [Actual vertex inputs](../ledger/Yin_L_A0088_v2.md#source-inputs) | The actual congruence vertex division ring, scaling HNN embeddings and distinction between abstract and canonical conclusions. |
| dependency | [Actual Ore localization](Yin_C_A0370_v2.md#the-vertex-division-ring-is-an-actual-affiliated-localization) | Realization of two-sided scalar fractions after verifying the elementary amenable and actual unit hypotheses. |
| dependency | [Subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Canonical complex affiliated inclusion and containment of the subgroup division closure, without an intersection equality. |
| dependency | [Finite cutoffs](Yin_C_A0373_v3.md#the-noncommutative-cutoff-gives-the-induced-module-embeddings) | Common left and right bounded cutoffs and finite-coset support independence only. |
| dependency | [Weighted free-pair obstruction](../ledger/Yin_L_A0081_v2.md#the-free-face-condition-forbids-a-finite-scalar-row-elimination) | Zero intersection of the two left ideals for a free pair with nonzero scalar weights, extended to the actual vertex by coset decomposition. |
| dependency | [Published Ore theorem](../audits/literature/Rei06/Yin_U001.md#rei06-u001) | Only Addendum 6.4(O) in the scalar-ore-input section, for the actual torsion-free elementary amenable Heisenberg subgroup; statement and applicability accepted without a new full external proof audit. |
| dependency | [Abstract normal form](../audits/literature/FSP26/Yin_U001.md#fsp26-u001) | Only the normal-form-and-semifir-chain interpretation of the one-stable-letter tensor in the abstract graph ring, not faithfulness of its map into the actual affiliated algebra. |
| review | [Independent whole finding](../audits/reviews/Yin_R_A0316_v1.md#single-letter-finding) | All five assertions, complete proof and examples, exact source and project interfaces, and the original Task boundaries. |

## Current assessment

[Selected decision](#decision-reviewed-single-letter-interface)

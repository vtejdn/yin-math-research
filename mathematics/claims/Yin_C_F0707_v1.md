---
author: Yin
---

# Different diagonal shifts and arbitrary constant layers

## Scope

For the [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider finitely many classes of sites.
The question is to use products of normalized noise matrices even in the presence of noiseless factors.
The [two identities for the full input and output](Yin_C_F0702_v1.md#statement) used in the [comparison with noisy factors](Yin_C_F0703_v1.md#algebra) can fail on a constant summand.
Here we construct identities between the active subspaces for different site classes and keep the original physical equations on all the other coordinates.

<a id="statement"></a>
## The comparison and the form of its directions

Use the [realization, completion and fixed flags of the scalar shift comparison](Yin_C_F0694_v1.md#statement).
Thus \(Q\) is injective at the free standard semicirculars.
Write \(m,q,p=m+q\) for the orders of the output, \(Q\) and the middle pencil \(M_z\), respectively.
Use the actual Hermitian matrices \(W_j\) in \(M_z\), in the completion \(N_z\) and in the three physical groups \(Q^*,M_z,Q^*\) of total order \(d=m+3q\).
Allow arbitrary constant layers and triangular extensions.
Write \(a\) for the total order of the nonconstant layers, counting all copies.
All these layers occur in the middle.
Take \(a>0\), since for \(a=0\) the [empty comparison](Yin_C_F0627_v1.md#assembly) already applies.

Partition the sites into \(c\) classes of sizes at least \(\delta n\), with \(c,\delta>0\) fixed.
Let \(r(i)\) be the class of \(i\) and \(\Pi_s\) the coordinate projection of class \(s\).
For signs \(\sigma_j\in\{1,-1\}\) put
\[
  W_j=V_j+\sum_s t_{sj}\Pi_s,\qquad
  \max_{s,j}|t_{sj}|\longrightarrow0,\qquad
  \mathcal E_j:=\sigma_j V_j^{\mathsf T}-V_j .
\]
The real shifts, signs and classes may depend on the size and data and must be independent of the spectral level.
Use a level-independent conjugation-invariant site space \(E\) of dimension \(o(n)\) containing the omitted axes and the individual channel images of \(\ker Q,\ker Q^*\).
Require that \(E\) be invariant under all \(\Pi_s\) and that \(U^{\mathsf T}\mathcal E_j U=0\) for a real isometry \(U\) onto \(E^\perp\).
One can impose the invariance by summing the projections of the original exclusions onto the classes, at a dimension cost of at most a factor \(c\).
One can then omit at most three further real directions within classes to have \(N:=n-\dim E\) divisible by four.
Choose \(U\) independently of the level, with its columns within individual classes.

Start with the [fixed signed coordinates](Yin_C_F0694_v1.md#selectors) at zero shifts.
Write \(H^f\) for this three-group pencil, \(A_j\) for its coefficients including the drift \(A_0\), and \(J\) for the coordinate injection of the active channels into the three groups.
Put \(\mathbf J:=\operatorname{diag}(J,J)\), \(P:=\mathbf J\mathbf J^{\mathsf T}\).
The two orientations use
\[
 N_j:=\operatorname{diag}(A_j,\sigma_j A_j^{\mathsf T})\quad(j>0),
 \qquad
 N_{s0}:=\operatorname{diag}(D_s,D_s^{\mathsf T}),\qquad
 D_s:=A_0+\sum_{j>0}t_{sj}A_j .
\]
Write \(\Phi(X):=\mathcal J X^{\mathsf T}\mathcal J\), with \(\mathcal J\) exchanging the orientations in their respective dimensions.
Thus \(\Phi(N_j)=\sigma_j N_j\) and \(\Phi(N_{s0})=N_{s0}\).
Use the reversed flag in the second orientation.

We construct sitewise input and output changes \(S_s,B_s=\Phi(S_s)\), upper triangular with identity diagonal blocks, bounded together with their inverses on regular compacts.
The two orientations remain separate.
Write \(U_M,V_M\) for the middle blocks of the total output and input changes on the first orientation, including the fixed ones.
Use \(\iota,\kappa\) to insert the active channels on \(U\) in the changed middle input and output.
Set
\[
 A:=U_M N_z V_M,\qquad D^0:=\kappa^* A\iota,\qquad
 Z:=\iota^* A^{-1}\kappa .
\]
There are finite lists of pairs \(C_\nu=(C_\nu^+,C_\nu^-)\), \(T_\nu=(T_\nu^+,T_\nu^-)\) of \(a\)-square matrices on these coordinates, given by fixed formulas in the level and the shifts for each choice of signs.
Define
\[
 \mathcal D(F):=\tfrac12\sum_\nu
   \big(C_\nu^+\otimes F_\nu+(C_\nu^-)^{\mathsf T}\otimes F_\nu^{\mathsf T}\big),
 \qquad
 K_k(Z):=\max_{\|F_\nu\|\le1,\ \operatorname{rank}F_\nu\le k}
                         |\det(I+\mathcal D(F)Z)| .
\]
Use the analogous \(\mathcal T(F)\) with \(T_\nu\) in place of \(C_\nu\).
The \(F_\nu\) range over complex \(N\)-square matrices without any class restriction.

Assume the [ordinary product and tail hypotheses](Yin_C_F0694_v1.md#statement) for the compressed letters and the retained singular values of the active diagonal copies of \(D^0\).
In particular \(\Sigma>0\) is the product outside the last \(\ell_i\) values on each such copy, \(\sum_i\ell_i=o(n)\).
Then at invertible levels on the indicated regular sets,
\[
        \log|\det A|+\log K_k(Z)=\log\Sigma+\log B_*+o(n) .             \tag{1}
\]
This holds uniformly under uniform hypotheses for every sublinear \(k\) above a common sufficient sublinear sequence.
Here \(B_*>0\) is the [inverse polynomial maximum below](#minors), with the same level degree bounds and consequently the same centered comparison under the ordinary limits as in the scalar case.
The [two marked factors](#directions) can be taken from any one prescribed class, with common exterior observations starting in that class.
The [physical equations](#observations) use only the fixed coordinates of \(H^f\).
No estimate on the sampled maximum or on the cost of the observations is assumed in (1).

<a id="argument"></a>
<a id="paths"></a>
## Products with specified endpoint classes

Use the same fixed auxiliary matrices \(U_j\) as in the [simultaneous substitution](Yin_C_F0653_v1.md#flip).
The substitutions
\[
 \mathcal U_s:=N_{s0}\otimes I+\sum_{j>0}N_j\otimes U_j
\]
are invertible with uniformly bounded inverses on each regular compact for all sufficiently small shifts.
Write \(F_{s,ab}\) for the channel blocks of \(\mathcal U_s^{-1}\).
We call expressions bounded when they use boundedly many products of bounded length with bounded scalar coefficients, uniformly for these shifts and levels.
All expressions specifying the changes and lists below use rational functions of bounded degree in the fixed field generators and the shifts, with denominators nonzero at zero shifts on the regular sets.

Take an input and an output for each class.
Allow \(F_{s,ab}\) from output \(s\) to input \(s\), \(N_{s0}\) from input \(s\) to output \(s\), and \(N_j\), \(j>0\), from any input to any output.
For all products of composable maps, the first subscript is the target class and the second the source.
Use \(\mathscr R_{st},\mathscr L_{st}\) for the spans on inputs and outputs, and \(\mathscr Q_{st},\mathscr T_{st}\) for those from input to output and output to input, respectively.
Include identities only at the same object.

Let \(\mathscr B_s\) be the span of positive products
\[
     F_{s,ab}N_j\,F_{r,uv}N_k\cdots F_{w,xy}N_l ,
\]
where the length can be one normalized factor, every noise index is positive and all classes after the first are free.
Let \(\mathscr R\) be the unital algebra generated by all the \(F_{s,ab}N_j\) and \(\mathscr R_s\) the one using just class \(s\).
Writing \(F_s\) in a space product for the list of blocks of class \(s\), we have
\[
 \mathscr R_{st}=\mathscr B_s+\delta_{st}\mathbb C I,\qquad
 \mathscr T_{st}=\mathscr R_{st} F_t .                                 \tag{2}
\]
Indeed \(F_{s,ab}N_{s0}=\delta_{ab}I-\sum_{j>0,h}(U_j)_{hb}F_{s,ah}N_j\) by the inverse identity.
The other order gives \(N_{s0}F_{s,ab}=\delta_{ab}I-\sum_{j>0,h}(U_j)_{ah}N_j F_{s,hb}\).
Reducing adjacent drifts gives (2) with bounded expressions and gives the reversed description on outputs.
A bare drift is allowed only on its own class.
In particular no identity between different full inputs has been used.
On a direct summand with constant invertible drift and all noises zero, every positive product vanishes.
Restriction to that summand rules out both an identity built from these products between different classes and the two full identities within one class.

The flip exchanges the input and output spaces and preserves the kinds of the two spaces between them, reversing the classes in all four cases.
For an inverse block this follows by using the flipped substitution with auxiliary matrices \(\sigma_j U_j^{\mathsf T}\) at its own class.
The ratio to the original substitution on input is identity plus a sum of normalized noises with auxiliary coefficients.
Its inverse is a bounded polynomial in that ratio by the characteristic polynomial and uniform invertibility.
Consequently the flipped inverse blocks have bounded expressions in \(\mathscr R_s F_s\), by [the substitution change](Yin_C_F0653_v1.md#flip).
This proves the assertion on every product by reversal.

One can also work on the original letters \(W_j\) using \(N_{s0}^{W}:=N_{s0}-\sum_{j>0}t_{sj}N_j\).
This does not change any of the spaces in (2), even with the bounds on expressions.
Indeed one can use \(U_j+t_{sj}I\) as the auxiliary matrices for that class, giving exactly the original \(\mathcal U_s\).
The flip argument uses the \(V_j\) convention.

<a id="selectors"></a>
## Identifying the active coordinates across classes

For class \(s\) alone apply the [moving selector construction](Yin_C_F0694_v1.md#selectors) at \(t_s=(t_{sj})_j\).
It yields \(e_s\in\mathscr R_s\) with a bounded positive expression in that class alone, \(e_s^2=e_s\), and \(p_s:=\Phi(e_s)\) on output.
Indeed the word for \(P\) at zero lies in the noise ideal.
Its evaluation at \(t_s\) has two separated clusters near one and zero on the active and remaining blocks.
The polynomial congruent to one on the first cluster and zero on the second, with multiplicities and with a further zero at the origin, gives the idempotent.
Its zero constant coefficient preserves the positive expression.
The diagonal blocks of \(e_s\) agree exactly with those of \(P\) and \(e_s\) tends to \(P\).

Choose
\[
 S_1:=e_1P+(I-e_1)(I-P),\qquad
 S_s:=e_s S_1 P+(I-e_s)(I-P)\quad(s\ne1),\qquad B_s:=\Phi(S_s).
\]
In each flag these are upper triangular with identity diagonal blocks.
They tend to identity, and inversion is a finite geometric sum in the strictly upper part.
We have
\[
   e_s S_s=S_sP=e_s S_1P,\qquad B_s p_s=P B_s .
\]
Each individual plus change and its inverse belong to the corresponding fixed unshifted algebra, and the same holds in the transposed spaces on the minus side.
In fact the [individual substitution argument](Yin_C_F0694_v1.md#fixed) applies separately at each \(t_s\) since each drift on either orientation differs from the original one by a linear combination of individual noises.
It puts the individual components of every \(e_s\) and \(P\) in the same fixed input algebra.
This justifies multiplying these components in the formula for \(S_s\) even though their simultaneous expressions use different classes.

Put
\[
   g_{s1}:=e_s e_1 .
\]
This is in \(e_s\mathscr R_{s1}e_1\) because the expression for \(e_s\) ends on the right in a noise, which can accept input from class 1.
Moreover \(g_{s1}S_1=S_sP\).
For the opposite map put \(H_s:=e_1-e_1 e_s e_1\).
It is a strictly upper triangular member of the \(e_1\) corner at class 1, using the same freedom at the rightmost noise in each positive expression.
Hence \(H_s^{2d}=0\).
Define
\[
 g_{1s}:=\left(e_1+\sum_{v=1}^{2d-1} H_s^v\right)e_1e_s
                                      \in e_1\mathscr R_{1s}e_s .
\]
Then \(g_{1s}g_{s1}=e_1\) by the geometric sum and \(g_{s1}g_{1s}=e_s\) by equal ranks.
Both conventions give \(g_{11}=e_1\).
Thus for arbitrary classes
\[
 \begin{aligned}
   g_{st}&:=g_{s1}g_{1t}=S_s P S_t^{-1}\in e_s\mathscr R_{st}e_t,\\
   h_{st}&:=\Phi(g_{ts})=B_s^{-1}P B_t\in p_s\mathscr L_{st}p_t .
 \end{aligned}                                                        \tag{3}
\]
The right sides have bounded path expressions by the constructions on the left.
In particular the products \(g_{sr}g_{rt}=g_{st}\) and \(h_{sr}h_{rt}=h_{st}\) are exact.

In changed coordinates restrict the four spaces to the numerical active positions, obtaining
\[
 \begin{array}{ll}
 P S_s^{-1}\mathscr R_{st} S_t P, & P B_s\mathscr L_{st} B_t^{-1}P,\\
 P B_s\mathscr Q_{st} S_t P, & P S_s^{-1}\mathscr T_{st} B_t^{-1}P .
 \end{array}                                                          \tag{4}
\]
Each is independent of \(s,t\), including bounded conversions between the expressions.
For instance \(M\in p_s\mathscr Q_{st}e_t\) goes to \(h_{1s}M g_{t1}\) and back by \(h_{s1}\) and \(g_{1t}\).
Both passages are the identity in the displayed active coordinates by (3).
The other spaces use \(g\) at each input and \(h\) at each output.
The four common spaces therefore inherit composition and the flip, since \(B_s=\Phi(S_s)\) and \(\Phi(P)=P\).
In particular the first space \(\mathscr A\) is a unital algebra on the paired active inputs.
We use its physical expressions on class 1 to measure boundedness.

<a id="directions"></a>
## One list and a choice of class for both marks

For every class \(\lambda\) take the [invertible direction using one noise twice](Yin_C_F0694_v1.md#words), with just the drift \(N_{\lambda0}\) and the original noises.
Pull its two maps back to the fixed coordinates and denote them by
\(\mathsf D_\lambda\in p_\lambda\mathscr Q_{\lambda\lambda}e_\lambda\) and \(\mathsf T_\lambda\in e_\lambda\mathscr T_{\lambda\lambda}p_\lambda\).
The construction uses only this class, since its own selector is \(e_\lambda\) before the change of coordinates.
In detail the zero-shift multipliers for (5) there are evaluated at this drift with \(p_\lambda,e_\lambda\) on their respective sides.
This step only uses the single-class changes in that construction, which need not equal \(S_\lambda,B_\lambda\) above.
The sum of the resulting marked products is invertible between the selected spaces by the nonzero triangular diagonal on the copies at zero shifts and continuity on regular compacts.
The reverse map is corrected by inversion in the \(e_\lambda\) corner as there.
This gives bounded expressions with
\[
 \begin{aligned}
  \mathsf D_\lambda\mathsf T_\lambda&=p_\lambda,\qquad
  \mathsf T_\lambda\mathsf D_\lambda=e_\lambda,\\
  \mathsf D_\lambda&=\sum L^0 N_j K_{\lambda\lambda}N_j R^0 ,
                       \qquad j>0 .
 \end{aligned}                                                        \tag{5}
\]
In each summand \(L^0=p_\lambda L^0p_\lambda\) is a local output action, \(R^0=e_\lambda R^0e_\lambda\) a local input action and
\[
 K_{\lambda\lambda}=e_\lambda K_{\lambda\lambda}p_\lambda
                    \in \mathscr R_\lambda e_\lambda\mathscr R_\lambda F_\lambda .
\]
Here local means that only \(\lambda\) is used, including in the terminal inverse block.
Indeed the middle multiplier before applying its selectors is a local map from output to input, and multiplying by the selectors preserves that space by (2).
The reverse map \(\mathsf T_\lambda\) is likewise supported on \(e_\lambda,p_\lambda\).

Let \(D_*,T_*\) denote \(\mathsf D_1,\mathsf T_1\) in (4), inverse to one another on the active coordinates.
Choose a finite list \(R_\nu\) for \(\mathscr A\) including its unit by the [polynomial module argument](Yin_C_F0694_v1.md#lists).
More precisely use the physical products \(e_1 w e_1\) where \(w\) runs through the words of (2) for \(s=t=1\), including the empty word.
Use the entries of all normalized generators of all classes and \(e_1\) as formal variables.
The submodule generated by these products in the finite free matrix module is generated by a finite sublist.
Thus every further fixed product has an expansion with polynomial coefficients, bounded after specialization.
For products involving intermediate selectors expand them by their bounded expressions before this step.
Applying \(S_1^{-1}\) and \(S_1\) and restricting to the active positions gives \(R_\nu\) with these same expansion bounds.
Take
\[
                  C_\nu:=D_* R_\nu,\qquad T_\nu:=R_\nu T_* .
\]
These generate the third and fourth spaces of (4), with bounded expansions for bounded expressions, by composing with \(T_*,D_*\), respectively.
The same is true of the flipped expressions by (2)–(4).
In particular this construction never inverts a matrix of values of words that may become dependent.

Fix \(C=C_\nu\) and write its physical expression from class \(t\) to class \(s\) as
\[
 \widehat C_{st}:=B_s^{-1}\mathbf J C\mathbf J^{\mathsf T} S_t^{-1}
                  =h_{s1}\widehat C_{11} g_{1t}.
\]
For any \(\lambda\) factor this same expression as
\[
 \begin{aligned}
 \widehat C_{st}&=h_{s\lambda}\mathsf D_\lambda
              \big(\mathsf T_\lambda h_{\lambda1}\widehat C_{11}g_{1t}\big)
           =\sum L_{s\lambda} N_j K_{\lambda\lambda} N_j R_{\lambda t},\\
 L_{s\lambda}&:=h_{s\lambda}L^0,\qquad
 R_{\lambda t}:=R^0\mathsf T_\lambda h_{\lambda1}\widehat C_{11}g_{1t}.
 \end{aligned}                                                        \tag{6}
\]
The first equality uses \(\mathsf D_\lambda\mathsf T_\lambda=p_\lambda\).
The second uses (5) without varying the mark or the middle multiplier with \(s,t\) in a given summand.
In particular \(L_{s\lambda}\) depends only on the output class and \(R_{\lambda t}\) only on the input class.
Both \(R_{\lambda t}\) and \(\Phi(L_{s\lambda})\) have a left factor \(e_\lambda\), so they are bounded expressions in \(e_\lambda\mathscr R\) and also in \(\mathscr B_\lambda\), even at a coincident endpoint.
For the reversed observation \(\Phi(\widehat C_{st})\) exchanges \(s,t\), flips and interchanges the exterior factors, and replaces \(K_{\lambda\lambda}\) by its flip, still in the same local space.
The two signs on \(N_j\) cancel.

There is also a bounded identity for arbitrary forces in the selected output.
For \(A'\in\mathscr B_\lambda F_t\), or for a bare block of \(F_\lambda\) if \(t=\lambda\), put
\[
  \mathsf D_{t\lambda}:=h_{t\lambda}\mathsf D_\lambda,\qquad
  \mathsf T_{\lambda t}:=\mathsf T_\lambda h_{\lambda t}.
\]
Then \(\mathsf D_{t\lambda}e_\lambda\mathsf T_{\lambda t}=p_t\) by (3) and (5), and
\[
 A' p_t=(A'\mathsf D_{t\lambda})e_\lambda\mathsf T_{\lambda t}
     \ \in\ (\mathscr B_\lambda+\mathbb C I)e_\lambda\mathscr R F_t .   \tag{7}
\]
Indeed \(A'\) is in \(\mathscr T_{\lambda t}\), so the first parenthesis is in \(\mathscr R_{\lambda\lambda}\) and (2) applies with bounded conversions on bounded expressions.
The terminal class stays \(t\) on the last factor.

<a id="determinant"></a>
## The determinant on the common active space

For a combined map put \([M]:=\mathbf J^{\mathsf T} M\mathbf J\).
Let \(\Pi_s^0:=U^{\mathsf T}\Pi_s U\), \(V_j^0:=U^{\mathsf T}V_j U\).
The center in the two orientations is
\[
 \begin{aligned}
 \mathscr D^0&:=\operatorname{diag}(D^0,(D^0)^{\mathsf T})\\
 &=\sum_s[B_s N_{s0} S_s]\otimes\Pi_s^0
    +\sum_{s,t,j>0}[B_s N_j S_t]\otimes\Pi_s^0 V_j^0\Pi_t^0 .
 \end{aligned}                                                        \tag{8}
\]
Here and below the sum over \(s,t\) runs through all classes.
Indeed \(\Pi_s U=U\Pi_s^0\) by invariance.
Every sitewise change therefore preserves the spaces on \(E\) and \(E^\perp\).
All completion corrections vanish between the latter spaces by [the kernel exclusions](Yin_C_F0627_v1.md#balance).
This proves the plus formula.
The full flip fixes (8) since \((V_j^0)^{\mathsf T}=\sigma_j V_j^0\) and \(\Phi(B_s N_j S_t)=\sigma_j B_t N_j S_s\), with the diagonal drifts fixed after the changes.
This proves the minus formula.
Each channel coefficient belongs to the third space of (4) with a bounded expansion, since the drift is used only at its own class and the noises are allowed between every pair.
In particular removing the classes from the active coordinates has left just one space of directions on all the sites.

Apply the [paired algebra construction](Yin_C_F0694_v1.md#algebra) with \(\mathscr A,D_*,T_*\) above.
In detail, pair the \(N\) coordinates into two copies of \(N'=N/2\) sites, with \(N'\) even, and use
\[
 \mathcal B:=\mathscr A\otimes M_2(\mathbb C),\qquad
 J_*:=\begin{pmatrix}0&D_*\\\Phi(D_*)&0\end{pmatrix},\qquad
 X^\sharp:=J_*^{-1}\Phi(X)J_* .
\]
The flip includes transpose on the two auxiliary indices here.
The composition rules in (4) give \(X^\sharp\in\mathcal B\) and \(\Phi(J_*)=J_*\) makes this an anti-involution.
Represent on the doubled plus inputs and write \(\widehat X\) for this representation including site coefficients.
The representation and its transpose after \(\sharp\) detect both orientations.
In a maximum-volume basis of the evaluated list \(R_\nu\otimes E_{ij}\), each list element has coordinate moduli at most one by replacement.
The bounded expansions in (4)–(6) therefore give bounded structure constants, unit, involution and representation, also when the dimension drops.
In particular \(Y^0:=J_*^{-1}\mathscr D^0\) belongs to \(\mathcal B\otimes M_{N'}\) and is fixed by \(\sharp\otimes\mathsf T\), by the full flip identity in (8).

The [two coefficient ball comparisons](Yin_C_F0694_v1.md#unpack) apply to the plus parts of \(J_* X\) and \(X J_*^{-1}\) for such fixed points.
Indeed each auxiliary block after multiplication has a bounded expansion in the respective list, and averaging with the flip gives exactly \(\mathcal D\) or \(\mathcal T\) on the original sites.
Conversely average a list expression with its flip, pair the sites and multiply on the left by \(J_*^{-1}\) or on the right by \(J_*\), respectively.
The same expansions give bounded coordinates in the numerical basis.
Only boundedly many subblocks, transposes and sums occur in either conversion.
Thus the two inclusions in each comparison cost fixed factors in norm and rank with no restriction on the classes within an auxiliary pair.

<a id="minors"></a>
### Exceptional axes and the polynomial degrees

Put
\[
 u:=1+p\dim E,\qquad A_0':=A-\kappa D^0\iota^*,\qquad
 P_0(Y):=\det(A_0'+\kappa Y\iota^*).
\]
Use the [complementary minor argument](Yin_C_F0694_v1.md#polynomial) on the full \(aN\)-square.
Its hypotheses hold after these sitewise changes.
On the free square the only entries of \(A_0'\) are upper triangular in the original middle flag of \(b\) strict layers, and its active-to-active square is zero.
The constant diagonal blocks there are level independent, since both moving changes have identity diagonal blocks even when the row and column sites belong to different classes.
The changes before compression are applied to the actual completion, including every exceptional entry.

For any surviving inserted minor of an upper triangular \(Y\), complete a complementary permutation by an upper triangular matching of the inserted rows and columns.
At most \(2p\dim E\) entries meet exceptional axes, including every downward step.
The total change of block index is zero, so there are at most \(2(b-1)p\dim E\) strictly upward steps.
Every remaining entry of the complementary permutation lies in a constant diagonal block.
Thus at most \(2bu\) complementary entries can depend on the level, and the number of unfilled free active rows is at most \(2bu\) as well.
Jacobi's identity gives a polynomial \(G_0\) with
\[
 P_0(Y)=\det Y\,G_0(Y^{-1}),\qquad \deg G_0\le 2bu,
 \qquad B_*:=\max_{\|F_\nu\|\le1}|G_0(\mathcal T(F))|                 \tag{9}
\]
for invertible upper triangular \(Y\), using the indicated block order.

Use
\[
   P_{\rm alg}(X):=(\det J_*^+)^{-N'}P_0(J_*^+\widehat X),\qquad
   G_{\rm alg}(X):=G_0(\widehat X(J_*^+)^{-1}) .
\]
Here each auxiliary channel matrix on the arguments is repeated on \(N'\) sites.
Both arguments have the required flag order by (4).
Equation (9) gives \(P_{\rm alg}(X)=\det(\widehat X)G_{\rm alg}(X^{-1})\) for units, and \(P_{\rm alg}(Y^0)=(\det J_*^+)^{-N'}\det A\ne0\).
The determinant line degree is \(O(k)\) for increments with each coefficient of rank at most \(k\), by the bounded number and order of represented blocks.

<a id="tails"></a>
### Singular values and volume

Each coefficient of \(Y^0\) is a bounded linear combination of site subblocks of \(\Pi_s^0\) and \(\Pi_s^0 V_j^0\Pi_t^0\) by (8) and the bounded expansions.
The [positive tail bound](Yin_C_F0694_v1.md#tails) holds for each such coefficient, meaning that the sum of \(\log^+\) of its first \(k\) decreasing singular values is \(o(n)\) whenever \(k=o(n)\).
Indeed the projections are contractions, \(V_j^0\) differs from the compressed \(W_j\) by a bounded matrix and the number of terms is fixed.
The same applies to the strictly upper blocks.
Each active diagonal copy is precisely the original fixed diagonal pencil on \(W\) compressed by \(U\).
Thus the ordinary hypotheses, including [the ordinary cutoffs](Yin_C_F0627_v1.md#ordinary) with \(u_i=d_i\dim E\) for a copy of order \(d_i\) when using those estimates, concern the original letters.

Replace just the omitted singular parameters on these diagonal copies by ones and keep the upper entries.
The resulting matrix \(D^{\rm rep}\) and its inverse have the positive tail bound by the two retained tails and finite triangular inversion.
The rank difference from \(D^0\) is at most \(\ell:=\sum_i\ell_i\), and \(|\det D^{\rm rep}|=\Sigma\).
The same two tail bounds hold for \((J_*^+)^{-1}D^{\rm rep}\) and its inverse.
Consequently [the rank comparison (13)](Yin_C_F0694_v1.md#tails) gives both retained tails for \(\widehat{Y^0}\) and
\[
 \sum_{j=1}^{aN-\ell}\log s_j^\downarrow(\widehat{Y^0})
     =\log\Sigma-N'\log|\det J_*^+|+o(n).
\]
The missing indices in the two bounds cost at most the tails of \(2\ell\) values of the replacement or the positive tail of the first \(\ell\) values of the center.

All hypotheses of the [varying algebra comparison](Yin_C_F0692_v1.md#statement) now hold at even order \(N'=\lfloor n/2\rfloor-o(n)\).
Use its uniform version and [the removal of the auxiliary grouping](Yin_C_F0694_v1.md#comparison).
The fixed radius changes in the two ball comparisons cost \(O(u)\) in logarithms for the inverse polynomial and \(O(k)\) for the determinant increment by the degree bounds.
The fixed rank factors preserve the existence of a common sufficient sublinear rank.
The factor \(|\det J_*^+|^{N'}\) cancels the displayed volume term and \(B_*>0\) follows from nonvanishing in the comparison.
Finally \(P_0(D^0+\mathcal D(F))=\det A\det(I+\mathcal D(F)Z)\), proving (1).

<a id="levels"></a>
### Dependence on the level

The changes and lists have a common denominator of bounded degree in the fixed field generators, since there are only finitely many classes and no denominator used to construct them vanishes at zero shifts on the regular sets.
The class projections and \(U\) are independent of level and sheet.
Formula (9) uses at most \(2bu\) level-dependent complementary entries and at most \(2bu\) inverse entries per term.
One power of the common denominator with exponent \(O(u)\) therefore clears the inverse polynomial coefficients with degree \(O(u)\).
The numerical choice of basis of \(\mathcal B\) never enters these coefficients.
They form a nonzero vector over the field by positivity at regular invertible levels, which exist since the completed determinant is a nonzero constant times the characteristic determinant before the changes.
Thus \(n^{-1}\log B_*=b_n+o(1)\) for real \(b_n\) common to all disks and sheets in the local powers of [the scalar level calculation](Yin_C_F0694_v1.md#degree).

Write \(U_M^f,V_M^f\) for the fixed middle channel changes before the sitewise changes.
Since the latter have determinant one on each site,
\[
 P_0(D^0+\mathcal D(F))=
   (\det U_M^f\det V_M^f)^n
     \det\left(N_z+U_M^{-1}\kappa\mathcal D(F)\iota^* V_M^{-1}\right).
\]
The increment has rank \(O(k)\) on the prescribed ball and its entries have a common denominator of bounded degree.
The original \(N_z\) is affine in the level, so after extracting the volume the restricted determinant has denominator degree \(O(k+1)\) and numerator degree \(O(n)\) by the minor expansion.
The balls are independent of the level, including across sheets.
These are exactly the inputs to [the centered comparison (14)–(16)](Yin_C_F0694_v1.md#degree) with the original ordinary and free determinant identities and the ordinary limits.
In particular there is no additional factor involving a determinant of a class projection or a relative change of classes.

<a id="observations"></a>
## Reading the directions in the fixed physical equations

For a site of class \(s\) use the insertion, extraction and left inverse
\[
  C_s^{\rm in}:=(B_s^+)^{-1}J,\qquad
  R_s^{\rm out}:=J^{\mathsf T}(S_s^+)^{-1},\qquad
  L_s^{\rm in}:=J^{\mathsf T}B_s^+ .
\]
Thus \(L_s^{\rm in}C_s^{\rm in}=I_a\).
For \(D=C_\nu^+\) or \(D=(C_\nu^-)^{\mathsf T}\), the extension \(JDJ^{\mathsf T}\) belongs to the [fixed individual active corner](Yin_C_F0694_v1.md#fixed).
Indeed each individual component of a path is a composition in the fixed spaces, since the drifts on each orientation individually add linear combinations of its noises, and all individual inverse blocks lie in the unchanged reverse space.
The two changes in (4) are also in the fixed individual algebras.
For the transposed minus component first take the flip.
Consequently, for the fixed stable input and output noise ideals \(\mathscr I_f,\mathscr I_f^{\rm out}\), respectively,
\[
 C_s^{\rm in}D R_t^{\rm out}\in\sum_{j>0}A_j\mathscr I_f,\qquad
 C_t^{\rm in}L_s^{\rm in}\in\mathscr I_f^{\rm out}
\]
by the [stable corner inclusion](Yin_C_F0691_v1.md#corner) and the two-sided ideal property for the output selector \(JJ^{\mathsf T}\).
The two endpoint classes need not coincide.
The bounded expressions in fixed bases on regular charts follow as in [the fixed equation calculation](Yin_C_F0694_v1.md#sources).

Write \(\mathcal C,\mathcal R\) for the sitewise maps with blocks \(C_s^{\rm in},R_s^{\rm out}\).
Take the [transversely bordered inverse](Yin_C_F0659_v1.md#slots) \(G\) in the fixed coordinates of \(H^f\), using the actual \(W_j\).
Let \(I\) extend an initial set of sites \(O_1\) by zero, with \(\mathbb C^{O_1^c}\subset E\), and use it in each channel.
For active columns \(f,g\) on \(O_1\) put
\[
 X:=I^{\mathsf T}\mathcal R G\mathcal C I,\qquad
 x:=G\mathcal C I f,\qquad y:=G^{\mathsf T}\mathcal R^{\mathsf T}I g,\qquad
 z_i:=\binom{x_i}{y_i}.
\]
On compressing \(X\) further by the common real isometry from the final site coordinates into \(O_1\) one obtains \(Z\).
In fact after undoing the changes a source on \(E^\perp\) has zero last component, first component in \((\ker Q)^\perp\) and middle component given by \(U_M^{-1}\kappa\).
The last unknown lies in \(\ker Q^*\) and contributes only in \(E\) after extraction.
These assertions use invariance under the class projections for each of the sitewise changes.
The [middle solution calculation](Yin_C_F0628_v1.md#middle) then gives the claimed equality, since the partial isometry correction also has image in the excluded space after extraction.
If the original constant diagonal blocks have nullity \(o(n)\), the [complementary rank argument](Yin_C_F0698_v1.md#inverse) gives nullity \(o(n)\) for \(X\) as well.
Indeed the complementary square of \(A\) is obtained from the triangular constant square by adjoining \(o(n)\) axes and changing rank by \(o(n)\) for the completion, since the moving changes preserve the diagonal blocks before completion.
The map \(A^{-1}\kappa\) injects \(\ker Z\) into the kernel of that square, and passing from \(Z\) back to \(X\) adds at most \(a\dim E\) to the nullity.

Before this compression the border term vanishes on \(x,y\) by transversality, as in the [raw source equations](Yin_C_F0659_v1.md#slots).
Only triangularity is needed for the zero last component of the original source and the analogous zero in reversed order for the transpose.
Thus on every site \(i\) of class \(s\),
\[
 \begin{aligned}
 N_{s0} z_i+\sum_{j>0,l} V_{j,il}N_j z_l
    &=q_i-\binom{0}{\sum_{j>0,l}\sigma_j(\mathcal E_j)_{il} A_j^{\mathsf T}y_l},\\
 q_i&:=B_s^{-1}\mathbf J\binom{(I f)_i}{(I g)_i},\qquad p_s q_i=q_i,\\
 \binom{(X f)_i}{(X^{\mathsf T} g)_i}
       &=\mathbf J^{\mathsf T} S_s^{-1} z_i\quad(i\in O_1).
 \end{aligned}                                                        \tag{10}
\]
Here \(l\) runs through all physical sites.
Indeed \(B_s^-=(S_s^+)^{\mathsf T}\), \(S_s^-=(B_s^+)^{\mathsf T}\), and \(V_j^{\mathsf T}=\sigma_j(V_j+\mathcal E_j)\).
The displayed error is retained on the initial set, where a recovery estimate must include its range among the allowed translations.
The compression hypothesis alone gives no assertion about that estimate.
Equivalently one may use \(N_{s0}^W,W_j\) on the left of (10).
The matrices on a changing off-diagonal edge are the fixed \(A_j\) and its transpose, with the original edge weights in the corresponding orders.
When using (10) across changes of entries, hold the classes, shifts, signs and border lists fixed at equal widths.
Then the insertion and extraction blocks are unchanged throughout the comparison.
For level-independent border lists and site restrictions, \(\Delta:=\det G^{-1}\) and the entries of \(\Delta X\) and \(\Delta z_i\) for fixed input columns have degree \(O(n)\) after common clearing, by the cofactor expansion in the fixed channel system and the bounded degrees of the sitewise changes.

For site columns \(u,w\) on \(O_1\) set
\[
 \mathcal V_C(u,w):=C^+\otimes uw^{\mathsf T}
                    +(C^-)^{\mathsf T}\otimes wu^{\mathsf T}.
\]
Using (10), then (6), gives
\[
 \begin{aligned}
  g^{\mathsf T} X\mathcal V_C(u,w)X f
   &=\sum_{i,l\in O_1}u_i w_l z_i^{\mathsf T}
                   \mathcal J\widehat C_{r(i),r(l)}z_l\\
   &=\sum_{\text{terms of (6)}}
      \left(\sum_{i\in O_1}u_i\Phi(L_{r(i),\lambda}) z_i\right)^{\mathsf T}
       \mathcal J N_j K_{\lambda\lambda}N_j
      \left(\sum_{l\in O_1}w_l R_{\lambda,r(l)} z_l\right).
 \end{aligned}                                                        \tag{11}
\]
The first equality uses \(S_s^{-\mathsf T}\mathcal J=\mathcal J B_s^{-1}\) and the two orientations of [the insertion identity](Yin_C_F0694_v1.md#bilinear).
The second uses \(L^{\mathsf T}\mathcal J=\mathcal J\Phi(L)\).
The half in \(\mathcal D\) is omitted in \(\mathcal V_C\).

More explicitly let a polynomial in the pairings \(g_\alpha^{\mathsf T}X f_\alpha\) have partial derivatives \(p_\alpha\) at the current values.
Keep the channel factors fixed and write \(z_{\alpha,i}\) for the columns in (10).
For one summand of (6) the [two ordered responses](Yin_C_F0698_v1.md#observation) use \(A_j,K_{\lambda\lambda}\) in the fixed tuple.
With forward and reverse edge changes in ratio \(1:\sigma_j\), their scalar expression at primary site \(h\) and leaf \(i\) is
\[
 Y_{h,i}=\sigma_j\sum_\alpha p_\alpha z_{\alpha,i}^{\mathsf T}
                     \mathcal J N_j K_{\lambda\lambda} N_j z_{\alpha,h}.
\]
Indeed the two channel blocks of \(N_j K_{\lambda\lambda} N_j\) are
\(A_j K_{\lambda\lambda}^+ A_j\) and \(A_j^{\mathsf T}K_{\lambda\lambda}^- A_j^{\mathsf T}\), using \(\sigma_j^2=1\).
For a target site \(\mu\), replacing the full primary row of columns by \(R_{\lambda,r(\mu)}z_{\alpha,\mu}\) gives the weights
\[
 \Theta^\mu_\alpha:=
   \sigma_j p_\alpha
    \big(\mathcal J N_j K_{\lambda\lambda}N_j
                R_{\lambda,r(\mu)}z_{\alpha,\mu}\big)^{\mathsf T}.
\]
The observed scalar at a site \(i\) uses \(\sum_\alpha\Theta^\mu_\alpha z_{\alpha,i}\).
The required transformed scalar there is
\(\sum_\alpha\Theta^\mu_\alpha\Phi(L_{r(i),\lambda})z_{\alpha,i}\).
Summing the latter against \(u_i\), multiplying by \(\sigma_j\) for this summand and adding over (6) gives precisely the derivative in direction \(X\mathcal V_C(u,e_\mu)X\) by (11).
Each exterior factor preserves the orientations, so the two groups paired within one occurrence are still opposite groups when variables are shared.
These identities specify the two observations, the middle response and the selected force condition (7) for a recovery argument.
They do not supply a probabilistic derivative bound or a simultaneous singular value estimate.

## Current assessment

[Selected decision](#decision-classes-reviewed)

## Assessment history

### Decision classes-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:48 |
| status | open |
| reason | The proposed comparison uses one common active input and output across classes, with the original physical equations on all channels. The identification, determinant and two observations await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Class comparison](#statement) | All of (1) including the level bounds, form of the directions and physical equations. |
| argument | [Proof](#argument) | Whole argument with classes on every path. |
| support | [Corner identifications](#selectors) | The exact maps in (3) and their use in (4). |
| support | [Marked products](#directions) | Factorization (6) and force identity (7). |
| support | [Volume](#determinant) | Comparison on a common real compression with sitewise triangular changes. |
| support | [Equations](#observations) | Original sources and transpose error in (10), inserted scalar in (11). |
| support | [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for Moore–Penrose evaluation at all sizes. |
| dependency | [two identities for the full input and output](Yin_C_F0702_v1.md#statement) | The full identities used only for contrast. |
| dependency | [comparison with noisy factors](Yin_C_F0703_v1.md#algebra) | Earlier application of the full identities. |
| dependency | [ordinary product and tail hypotheses](Yin_C_F0694_v1.md#statement) | Realization, flags, ordinary hypotheses and meaning of the centered comparison. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | Case in which there are no active channels. |
| dependency | [moving selector construction](Yin_C_F0694_v1.md#selectors) | The fixed signed coordinates and the single-class idempotent. |
| dependency | [the substitution change](Yin_C_F0653_v1.md#flip) | Flip of the substitution blocks. |
| dependency | [fixed individual active corner](Yin_C_F0694_v1.md#fixed) | Unchanged algebra for each orientation individually. |
| dependency | [invertible direction using one noise twice](Yin_C_F0694_v1.md#words) | Local invertible direction and reverse, with two occurrences of the same noise. |
| dependency | [polynomial module argument](Yin_C_F0694_v1.md#lists) | Bounded finite word lists without inverting dependent words. |
| dependency | [the kernel exclusions](Yin_C_F0627_v1.md#balance) | Exclusion of the two kernels and the completion correction. |
| dependency | [paired algebra construction](Yin_C_F0694_v1.md#algebra) | The auxiliary pair and anti-involution. |
| dependency | [two coefficient ball comparisons](Yin_C_F0694_v1.md#unpack) | Ball comparisons and the two rank inclusions. |
| dependency | [complementary minor argument](Yin_C_F0694_v1.md#polynomial) | Upper triangular minor counting and the inverse polynomial. |
| dependency | [the rank comparison (13)](Yin_C_F0694_v1.md#tails) | Effect of a rank perturbation on both retained tails. |
| dependency | [the ordinary cutoffs](Yin_C_F0627_v1.md#ordinary) | Singular value cuts with the same final excluded dimension. |
| dependency | [varying algebra comparison](Yin_C_F0692_v1.md#statement) | Uniform clipping for varying algebras with even site order. |
| dependency | [the removal of the auxiliary grouping](Yin_C_F0694_v1.md#comparison) | Return to the list balls and sublinear ranks. |
| dependency | [the centered comparison (14)–(16)](Yin_C_F0694_v1.md#degree) | Low degree coefficients and the centered limit with all sheets. |
| dependency | [stable corner inclusion](Yin_C_F0691_v1.md#corner) | Stable input corner and output ideal. |
| dependency | [the fixed equation calculation](Yin_C_F0694_v1.md#sources) | Expressions in fixed bases on regular charts. |
| dependency | [raw source equations](Yin_C_F0659_v1.md#slots) | Transverse border, raw equations and source supports. |
| dependency | [middle solution calculation](Yin_C_F0628_v1.md#middle) | Middle compression and partial isometry. |
| dependency | [complementary rank argument](Yin_C_F0698_v1.md#inverse) | Nullity after restriction back to initial sites. |
| dependency | [the insertion identity](Yin_C_F0694_v1.md#bilinear) | The two orientations of the bilinear pairing. |
| dependency | [two ordered responses](Yin_C_F0698_v1.md#observation) | Use of the primary site and the leaf in the derivative. |

### Decision classes-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:55 |
| status | proved |
| reason | The independent review verifies the active corner identifications with bounded expressions, both determinant balls and degrees, the physical slots and the sign of the retained transpose error. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Class comparison](#statement) | All of (1) including the level bounds, form of the directions and physical equations. |
| argument | [Proof](#argument) | Whole argument with classes on every path. |
| support | [Corner identifications](#selectors) | The exact maps in (3) and their use in (4). |
| support | [Marked products](#directions) | Factorization (6) and force identity (7). |
| support | [Volume](#determinant) | Comparison on a common real compression with sitewise triangular changes. |
| support | [Equations](#observations) | Original sources and transpose error in (10), inserted scalar in (11). |
| support | [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for Moore–Penrose evaluation at all sizes. |
| dependency | [two identities for the full input and output](Yin_C_F0702_v1.md#statement) | The full identities used only for contrast. |
| dependency | [comparison with noisy factors](Yin_C_F0703_v1.md#algebra) | Earlier application of the full identities. |
| dependency | [ordinary product and tail hypotheses](Yin_C_F0694_v1.md#statement) | Realization, flags, ordinary hypotheses and meaning of the centered comparison. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | Case in which there are no active channels. |
| dependency | [moving selector construction](Yin_C_F0694_v1.md#selectors) | The fixed signed coordinates and the single-class idempotent. |
| dependency | [the substitution change](Yin_C_F0653_v1.md#flip) | Flip of the substitution blocks. |
| dependency | [fixed individual active corner](Yin_C_F0694_v1.md#fixed) | Unchanged algebra for each orientation individually. |
| dependency | [invertible direction using one noise twice](Yin_C_F0694_v1.md#words) | Local invertible direction and reverse, with two occurrences of the same noise. |
| dependency | [polynomial module argument](Yin_C_F0694_v1.md#lists) | Bounded finite word lists without inverting dependent words. |
| dependency | [the kernel exclusions](Yin_C_F0627_v1.md#balance) | Exclusion of the two kernels and the completion correction. |
| dependency | [paired algebra construction](Yin_C_F0694_v1.md#algebra) | The auxiliary pair and anti-involution. |
| dependency | [two coefficient ball comparisons](Yin_C_F0694_v1.md#unpack) | Ball comparisons and the two rank inclusions. |
| dependency | [complementary minor argument](Yin_C_F0694_v1.md#polynomial) | Upper triangular minor counting and the inverse polynomial. |
| dependency | [the rank comparison (13)](Yin_C_F0694_v1.md#tails) | Effect of a rank perturbation on both retained tails. |
| dependency | [the ordinary cutoffs](Yin_C_F0627_v1.md#ordinary) | Singular value cuts with the same final excluded dimension. |
| dependency | [varying algebra comparison](Yin_C_F0692_v1.md#statement) | Uniform clipping for varying algebras with even site order. |
| dependency | [the removal of the auxiliary grouping](Yin_C_F0694_v1.md#comparison) | Return to the list balls and sublinear ranks. |
| dependency | [the centered comparison (14)–(16)](Yin_C_F0694_v1.md#degree) | Low degree coefficients and the centered limit with all sheets. |
| dependency | [stable corner inclusion](Yin_C_F0691_v1.md#corner) | Stable input corner and output ideal. |
| dependency | [the fixed equation calculation](Yin_C_F0694_v1.md#sources) | Expressions in fixed bases on regular charts. |
| dependency | [raw source equations](Yin_C_F0659_v1.md#slots) | Transverse border, raw equations and source supports. |
| dependency | [middle solution calculation](Yin_C_F0628_v1.md#middle) | Middle compression and partial isometry. |
| dependency | [complementary rank argument](Yin_C_F0698_v1.md#inverse) | Nullity after restriction back to initial sites. |
| dependency | [the insertion identity](Yin_C_F0694_v1.md#bilinear) | The two orientations of the bilinear pairing. |
| dependency | [two ordered responses](Yin_C_F0698_v1.md#observation) | Use of the primary site and the leaf in the derivative. |
| review | [Independent review](../audits/reviews/Yin_R_F0711_v1.md#finding) | Independent review of the determinant comparison and original equations for several diagonal shifts with arbitrary constant factors. |

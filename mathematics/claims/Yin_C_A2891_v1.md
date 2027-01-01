---
author: Yin
---

# What is lost when the contributions of individual earlier carries are summed

On 1 January 2027 UTC a delegated investigation for Yin on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) identified a loss in interchanging two limits for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
I used support expansion to localize the individual contributions and bound the whole distant sum at small priorities.
Every fixed pair can be charged to the earlier carry under right translation, but the remaining loss can be arbitrarily large per coordinate.

## Statement

### Two orders of summation

Use [C2872 (1)–(4)](Yin_C_A2872_v1.md#digits-noise-and-carries) with one block of six uniforms, including the independent noise.
Write \(T\in M_n(\mathbb ZG)\) for its input, with \(G\) countable and every finite set of rows independent.
Take \(q=2^j\), \(j\ge1\), and put
\[
 Y=TX+E/q,\qquad C=\lfloor Y\rfloor,\qquad R=\lfloor q\{Y\}\rfloor,\qquad W=qC+R.
\]
Write \(u_x\) for a site's priority, smaller first.
Use nats, the regular trace summed on matrix diagonals, \(\nu=\mathrm t\mathbf1_{\{0\}}(|T|)\), and \(J=\tfrac12\mathrm t\log(T^*T+q^{-2}I)\).
Use independent uniform priorities in \((0,1)\) on the sites \(G\times[n]\).
All entropies below are computed at the fixed order independent of the fields.
Write \(P_x=\{z:z\prec x\}\) and \(\Sigma_x\) for the sum at the \(n\) root types of expectations over the order.
Use \(I_q,U_q\) for the two infinite-past quantities in C2872 (3).

For \(y\prec x\) and a set \(D\subseteq P_y\) define
\[
       j(x,y;D)=I(R_x;C_y\mid R_{P_x}, C_D),\qquad
       j_\infty(x,y)=j(x,y;P_y).
\]
Choose an increasing exhaustion of the site set by finite sets \(F\) and translate each set on the right to \(F_x\) at the group label of \(x\).
Put \(j_F(x,y)=j(x,y;F_x\cap P_y)\) when \(y\in F_x\) and zero otherwise.
Then
\[
 \begin{split}
 \lim_F\Sigma_x\sum_{y\prec x}j_F(x,y)&=I_q,\\
 D_q^\circ:=\Sigma_x\sum_{y\prec x}j_\infty(x,y)
      &\le U_q-\Sigma_y H(C_y\mid R_{\rm all},C_{P_y}).
 \end{split}                                                     \tag{1}
\]

For every fixed pair, \(j_F\rightarrow j_\infty\), with a bound \(\log q\).
Consequently the nonnegative difference
\[
   L_q=I_q-D_q^\circ=
      \lim_{K\uparrow G\times[n]}\lim_F
          \Sigma_x\sum_{\substack{y\prec x\\y\notin K_x}}j_F(x,y)        \tag{2}
\]
measures precisely what is missed by summing the limiting contributions.
Here \(K\) runs through a finite exhaustion translated like \(F\).
This also proves independence of the two exhaustions.
In (2) one first takes \(F\) to the whole space at **fixed** \(q,K\).
It would be incorrect to take \(K\) to the whole space first.

Write \(a=a_1,\ b=b_1,\ c=c_1\) from C2872 and let \(h=\max_i\log(6(\sum_j\|T_{ij}\|_1+1)+1)\), bounding the log carry alphabet in every row.
Since \(0\le U_q-D_q^\circ\le nh\), C2872 (4) gives
\[
                 -J-n(b+c)\le L_q\le -J+n(a+h-c).                  \tag{3}
\]
In particular a bound on \(L_q-\nu\log q\) uniform in \(q\) would give the individual lower bound, or a complexity bound if uniform in the size and total absolute coefficient sum.
Conversely these conclusions bound the corrected difference, by monotone convergence on the positive singular values in \(J+\nu\log q\).
The transfer to arbitrary squares uses the lift below.

For every multiplicity and every prefix \(Q\) of an orthogonal word in [C2880](Yin_C_A2880_v1.md#a-single-coefficient-at-two-sites), let \(B(Q)\) be half the mean increase of Rényi entropy of order one half at regularization \(s=q^{-1}\).
Then simultaneously
\[
                  B(Q)\le\log(K_1(T)+q^{-1})+c+b+L_q/n.            \tag{4}
\]
This does not prove a new bound on the supremum by itself.
The point of (1) is to remove every contribution charged at a fixed pair before testing the remainder.
It uses the original integral convolution in the carry process even when the words use a free extension.

### How many sites must cooperate

Take the lift
\[
           T=D^*D\otimes I_m+I_{r+1}\otimes A,\qquad A=B^*B
\]
of [C2865 (1)](Yin_C_A2865_v1.md#statement) for any integral square \(B\) of size \(m\) over a countable group.
Now the ambient group is the direct product with the indicated free group.
Let \(d\) bound the number of nonzero entries per column of the full site matrix of \(A\).
Choose \(r\ge4\) large enough for \(c_0>0\), where
\[
       c_0=(r-2)(r-1)-d>0,\quad
       \Delta=1+r^2+d,\qquad \theta=c_0/\Delta .
\]
Write a site as \((v,l)\) where \(v\) is a tree column and \(l\) a group and type site of \(A\).
Join two sites if they move between tree columns sharing a row at fixed \(l\), or follow a nonzero entry of \(A\) at fixed \(v\).
Use the resulting graph distance, allowing infinite distances, and denote closed neighborhoods by \(N_t\).
A closed neighborhood of radius one has at most \(\Delta\) sites, since a column has \(r\) adjacent tree rows, each giving \(r\) other columns.

For a finite nonempty set \(U\) of \(s\) sites, the conditional law of \(W_U\) given **any** \(R_P\) depends only on the residues in \(P\) on a set \(S(U)\) satisfying
\[
       U\subseteq S(U)\subseteq N_{t(s)}(U),\quad
       |S(U)|\le s/\theta,\qquad
       t(s)=1+2(1+\lfloor\log_{r-1}(\Delta s)\rfloor).               \tag{5}
\]
Partition \(S(U)\) by connected components with steps of length at most two in the site graph.
The lists \(W_{U\cap H}\) on these components \(H\) are independent conditional on \(R_P\), and \(|H\cap U|\ge\theta |H|\) for each.

Consequently, a nonzero \(j(x,y;D')\) for any finite \(D'\subseteq P_y\) requires a set \(H\) connected at step length two, containing \(x,y\), with at least \(\theta |H|\) of its sites in \(D'\cup\{y\}\).
In the tree rooted at the column of \(x\), every one of its \(r\) branches through the incident rows must contain a site of \(D'\cup\{y\}\).
In particular
\[
        |D'|+1\ge r,\qquad
        \operatorname{dist}(x,y)\le 2\big((|D'|+1)/\theta-1\big).      \tag{6}
\]
There is also a uniform estimate on all pairs with small earlier priorities.
For any \(0<v<1\), distance \(l\ge0\), finite \(F\) and dyadic \(q\), at each root \(x\) we have
\[
 \mathbb E_\prec \sum_{\substack{y\prec x,\ u_y\le v\\
                                \operatorname{dist}(x,y)>l}}
       j_F(x,y)
 \ \le\
         h \sum_{j>l/2} j\Delta^{4(j-1)}2^j v^{\theta j}.             \tag{7}
\]
For \(2\Delta^4 v^\theta<1\) this decreases to zero as \(l\) tends to infinity.
Thus in (2) we can discard all pairs with \(u_y\le v\) at such a fixed \(v\).

### A large loss for one matrix and one precision

For every \(M>0\) one may fix a single positive boundedly invertible integral lift \(T\) on a torsion-free group, of size \(n\), and a single dyadic \(q\) such that
\[
                         L_q/n>M .                                   \tag{8}
\]
The row and column sums of absolute coefficients are at most \(165\).
One can use \(r=12,\ d=9\).
For this **fixed** \(T,q\) the mean in (2) beyond every distance, even restricted to \(u_y>v\) with \(2\Delta^4v^\theta<1\), exceeds \(M\) per coordinate in the limit over \(F\).
Replacing the sets of earlier conditioning carries there by sets of any bounded cardinality makes all contributions vanish beyond a fixed distance by (6).
The sets may depend on the order, \(T,q\), and the supports of a prescribed finite orthogonal word and its prefixes, independently of the fields.

The size \(n\) can grow with \(M\).
The estimate needed at bounded complexity and the question of finiteness at arbitrary fixed input both remain open on the torsion-free class.

## Argument

### Charging contributions to the earlier site

The finite sum in the first line of (1) is the chain rule for \(C_{P_x\cap F_x}\) given the entire earlier residue field.
Conditional entropies of a finite symbol converge under increasing observations by convergence of the conditional probabilities in \(L^2\) and continuity of entropy on the finite simplex.
The probability convergence follows by orthogonal projection on the increasing subspaces of functions of those observations, whose union is dense in the limiting subspace by cylinder approximation.
Thus the limit is \(I(R_x;C_{P_x}\mid R_{P_x})\) before summing and averaging.
This equals the limit in C2872 since the joint past there increases to the same field and the residues are independent.

For the second line use [the transport in C1414](Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) to sum first over all later \(x\) at a root \(y\).
For a finite ordered list of these \(x\), each summand is the decrease in entropy of \(C_y\) on adjoining \(R_x\) to \(C_{P_y},R_{P_x}\).
The conditioning sets increase along the list, so the sum is at most the initial entropy given \(C_{P_y},R_{P_y},R_y\) minus the final entropy given \(C_{P_y},R_{\rm all}\).
Taking the supremum over finite lists proves the bound.
There is no enumeration of the whole later set in increasing order implicit in this proof.

For fixed \(x,y\), the same convergence of conditional entropies proves \(j_F(x,y)\to j_\infty(x,y)\).
Each term is bounded by the entropy of \(C_y\), at most \(h\).
Subtract the contributions from \(K_x\) at fixed finite \(K\), passing to the limit under that finite sum.
Now exhaust the sites by \(K\) and use nonnegativity to obtain (2).
Put \(D=F_x\cap P_y,\ Z=P_y\setminus D\), and \(V=(R_{P_x},C_D)\).
The chain rule gives the signed difference
\[
 j_F(x,y)-j_\infty(x,y)
   =I(C_y;C_Z\mid V)-I(C_y;C_Z\mid V,R_x)
                       \qquad(y\in F_x,\ y\prec x).
\]
Summing first at finite \(F\) and taking the limit gives \(L_q\) by (1).
The carries in \(Z\) are outside the observation set of \(x\).

By (1), \(0\le U_q-D_q^\circ\le nh\).
Since \(I_q-U_q+nc\) is between \(-J-nb\) and \(-J+na\) by [C2872 (4)](Yin_C_A2872_v1.md#two-entropy-quantities), subtraction gives (3).
Here \(J+\nu\log q\) decreases to the omitted-zero logarithm.
For the [orthogonal words in C2880](Yin_C_A2880_v1.md#a-single-coefficient-at-two-sites), the same absolute column sum bound applies at every prefix.
The mean logarithmic Hilbert norm is at least \(J/n\) by C2880 (7), using orthogonality on all translates of each intermediate word.
Now apply (3).
The same \(L_q\) works for all prefixes without a cost per reflection.

### Preservation of the two questions

The incidence proof of [C2865 (2)](Yin_C_A2865_v1.md#the-two-incidence-estimates) works for every such \(r\), independently of the extra choices to obtain the finite section bounds.
The summand on the kernel of \(D\) gives the law of \(A\).
The rest has mass \(rm\) and spectrum in \([(\sqrt r-\sqrt{r-1})^2,r(r+1)+\|A\|]\).
Thus the nullity is unchanged from \(B\) and the omitted logarithm is \(2\mathcal P(B)\) up to the integral on this fixed interval.
This preserves both questions, including the complexity since one can fix \(r\) from the size and coefficient sum and use \(\|A\|_1\le\|B\|_1^2\).
The group extension is a direct product with a free group.
Right cosets permit passage to the countable subgroup generated by the original coefficients.
The lift has independent finite rows as proved next and can be used throughout (1)–(4).
In particular the bounds in (3) after subtracting \(\nu\log q\) from \(L_q\) preserve explicit estimates in the two original complexity parameters.

### Support expansion and localization

For the incidence graph in C2865 the degrees at tree columns and tree rows are \(r\) and \(r+1\).
With one group and type coordinate fixed, let \(V\) be the support of a finite input at the columns.
The forest consisting of \(V\), its incident rows and the edges from \(V\) has \(r|V|\) edges.
It has at least \((r-1)|V|\) incident rows by counting vertices.
At least \((r-2)|V|\) of them have a single neighbor in \(V\), by counting the edges again.
These entries survive in \(Df\).
Apply the other direction of the count to the actual support of \(Df\), obtaining a factor of \(r-1\).
Sum over group and type and subtract the possible cancellations from \(Af\).
For any finitely supported real field \(f\) this gives
\[
                        |\operatorname{supp}Tf|\ge c_0|\operatorname{supp}f| .
\]
This proves finite row independence by selfadjointness.

Take \(S(U)\) to be the union of supports of finite real \(f\) with \(\operatorname{supp}Tf\subseteq N_1(U)\).
It contains \(U\) by using single entries.
Every finite subset of this union is covered by the support of a single such \(f\), by choosing in a finite span outside the finitely many proper hyperplanes of vanishing at these sites.
Thus \(S(U)\) is finite with cardinality at most \(\Delta s/c_0\).
Take \(f\) realizing its full support and split along the components \(H\) of (5).
The neighborhoods \(N_1(H)\) are disjoint, hence \(T(f\mathbf1_H)\) is supported on \(N_1(H)\cap N_1(U)=N_1(H\cap U)\).
The same count gives \(c_0|H|\le\Delta|H\cap U|\).

For the distance bound take any nonzero such \(f\), and set \(b'=Tf\).
Root the tree component at the column of any nonzero entry \(f_v(l)\).
Write \(z=Df\).
For each child row \(u\) of \(v\) find either a nonzero entry of \(b'\) or a new nonzero entry of \(f\) strictly below \(v\) in that branch within graph distance two.
If \(z_u(l)=0\), some child column of \(u\) cancels part of \(f_v(l)\).
Otherwise take a child column \(w\) of \(u\).
Use \(b'_w(l)\) if nonzero.
If \((Af_w)(l)\ne0\), a nonzero \(f_w(l')\) is within the required distance.
When both vanish, a child row of \(w\) must have nonzero \(z\) at \(l\) to cancel \(z_u(l)\).
That row sees a nonzero entry at \(w\) or one of its child columns.
These choices can be repeated in disjoint descendant subtrees, with at least \(r-1\) branches at each step.
Finite support forces a hit on \(b'\) in each surviving subtree.
If no hit occurs within distance \(2p\), at least \((r-1)^p\) distinct entries of \(b'\) are necessary.
Apply this with \(p=1+\lfloor\log_{r-1}|\operatorname{supp} b'|\rfloor\) to see that every site of the support of \(f\) is within \(2p\) of the support of \(b'\).
Since that support lies in \(N_1(U)\), this proves (5).

### Fourier characters and the conditional laws

Condition first on the full fractional parts \(\xi=\{Y\}\) on \(P\).
These have product Haar law by the character argument of C2872.
For any function of \(W_U\), its expectation against the character of a finite integer frequency \(a'\) on \(P\) vanishes unless
\[
                            \operatorname{supp}(Ta')\subset N_1(U).
\]
Indeed a nonzero frequency outside \(N_1(U)\) acts on an independent uniform summand of the input \(X\) absent from the function, since \(T=T^*\).
Thus every surviving frequency belongs to the defining space for \(S(U)\).
The characters span the required \(L^2\) space by finite torus Fourier approximation and density of cylinder functions.
This proves localization for \(\xi\).
Conditioning down to \(R_P\) preserves the localization by independence of the fractional parts on distinct sites.
In particular the conditional law depends only on \(R_{P\cap S(U)}\).
For each component \(H\) of \(S(U)\), the pair of observations \(W_{U\cap H},R_{P\cap H}\) uses independent inputs from \(N_1(H)\) only.
These pairs are independent across components by disjointness.
Conditioning on the respective residue lists therefore preserves the product, and localization of the joint conditional law proves the asserted independence even given all of \(R_P\).

Take \(U=D'\cup\{y\}\), which omits \(x\).
Given \(R_{P_x}\), \(R_x\) is independent of \(W_U\) if \(x\notin S(U)\).
Indeed the law conditional on \(R_{P_x},R_x\) then uses only \(R_{P_x\cap S(U)}\).
More precisely each component uses only the conditioned residues on that component, and the joint conditional law is a product.
If \(x\in S(U)\) but \(y\) is in a different component, the law on the latter is unchanged on revealing \(R_x\), and the other components stay independent of it given \(R_{P_x}\), even jointly with \(R_x\).
In either case conditioning also on \(C_{D'}\) preserves independence between \(C_y\) and \(R_x\) by conditioning separately in each factor.
Thus positive information requires that \(x,y\) lie in the same component of \(S(U)\).
Its size is at most \((|D'|+1)/\theta\), giving the distance bound in (6) by a simple path.

Suppose a branch through a row incident to the root column of \(x=(v,l)\) contains no site of \(U\).
Take \(f\) realizing \(S(U)\), so \(f_v(l)\ne0\).
The support of \(Tf\) in the branch can meet only its first generation of columns.
If \(f\) were nonzero anywhere in that branch, take a deepest such column and a nonzero entry there.
At any child column through one of its child rows, that entry survives in \(Tf\) at the same group and type coordinate, since all deeper input columns are zero.
This contradicts the support condition.
So \(f\) vanishes in the whole branch.
At each first generation column in the branch, \(Tf\) therefore equals \(f_v(l)\) at coordinate \(l\).
No such site is in \(N_1(U)\), as the only possible neighbor from outside this branch is the omitted site \(x\).
This contradiction proves the assertion about the \(r\) branches and the cardinality bound in (6).
At finite \(D'\) only finitely many residues need be read, with rational joint probabilities by [C2872 (2)](Yin_C_A2872_v1.md#digits-noise-and-carries).

### The priority estimate and the example

For a term of (7) with positive information, the connecting set \(H\) has size \(j>l/2\).
All sites of \(U\) in \(H\) have priority at most \(v\).
At least \(\theta j\) sites in \(H\) must therefore have such priorities.
For a fixed set of size \(j\) this has probability at most \(2^j v^{\theta j}\), by the union bound on subsets.
For each size there are at most \(\Delta^{4(j-1)}\) candidate sets containing \(x\).
Indeed each is the visited set of a walk traversing a spanning tree twice from \(x\) in the graph allowing steps of length two, with at most \(\Delta^2\) choices per step.
Each set gives at most \(j\) possible \(y\), and each information is at most \(h\).
This proves (7).
When the indicated geometric ratio is less than one this proves vanishing of the distant contribution uniformly in \(F,q\).
For application to (2) we can take \(K_x\) to be increasing balls, adding the other components in a finite exhaustion.
Pairs at infinite distance have zero contribution for all \(F\) by (6).
The limit in \(F\) at each fixed ball, including a restriction on the priority of \(y\), exists by the chain rule for the initial segment of the carries up to that priority and convergence on the fixed ball.

Choose \(B\) from [C1222 (2)–(4)](Yin_C_A1222_v1.md#consequences), with at most three terms per row and column, bounded inverse and \(-\mathcal P(B)/m\) arbitrarily large.
The absolute row and column sums of \(A\) are at most nine, so \(\|A\|\le9\).
One can fix \(r=12\) throughout.
Even the [signed lifting argument](Yin_C_A2865_v1.md#lifting-by-signed-copies) works because each row of \(A\) has absolute sum at most nine, so the two additional terms in [C2865 (6)](Yin_C_A2865_v1.md#lifting-by-signed-copies) still fit into the eleven child rows per type.
Since the absolute row and column sums of \(D^*D\) are \(12\cdot13\), the positive invertible lift has \(n=13m\), row and column sums at most \(165\), a uniformly bounded graph degree and
\[
                  -\mathcal P(T)/n
                    \ge -2\mathcal P(B)/(13m)-(12/13)\log 165 .
\]
Hence for any prescribed \(M>0\) we may first fix **one** such \(T\), then fix **one** dyadic \(q\) so large that (3) gives \(L_q/n>M\).
This uses \(J\rightarrow\mathcal P(T)\) at the fixed input.
The same reasoning forces unbounded \(L_q\) for a fixed lift of the injective example on the unrestricted group class in [C1108](Yin_C_A1108_v1.md#statement).
For any fixed ball, the loss from the retained pairs outside the ball is at least \(L_q\), since the omitted finite sum of limiting contributions is at most the sum over all retained pairs.
Together with (6) this proves the failure of bounded replacements in (8).
It does not exclude estimates using the whole family of translates at once.

## Current assessment

[Selected decision](#decision-reviewed-carry-limits)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T07:44 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two summations and logarithmic comparison, the prefix estimate, localization and distance bounds, uniform control of low priorities, and the large-loss example. |
| argument | [Argument](#argument) | Translation of the limiting contributions, finite Fourier support in the lifted equations, forest counting, independent neighborhoods, the priority sum and transfer from sparse invertibles. |
| dependency | [C2872](Yin_C_A2872_v1.md#decision-reviewed-carry-information) | Independent residues, entropy terms and the two-sided logarithmic comparison with bounded noise. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Exchange of sums for a nonnegative transport invariant under simultaneous right translation. |
| dependency | [C2880](Yin_C_A2880_v1.md#decision-reviewed-single-column) | The entropy and Hilbert norm comparison for every prefix of the orthogonal words. |
| dependency | [C2865](Yin_C_A2865_v1.md#decision-reviewed-signed-lifts) | The incidence operator, spectral summands, finite row independence and signed section. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Sparse boundedly invertible inputs on a torsion-free group with unbounded loss per coordinate. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | The injective example on the unrestricted group class. |

### Decision reviewed-carry-limits

| Field | Value |
| --- | --- |
| date | 2027-01-01T07:48 |
| status | proved |
| reason | Right translation pays for all fixed limiting pairs. The missing sum still controls the entire logarithmic loss up to the stated constants. Support expansion gives the linear distance and priority bounds without removing the examples of large losses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two summations and logarithmic comparison, the prefix estimate, localization and distance bounds, uniform control of low priorities, and the large-loss example. |
| argument | [Argument](#argument) | Translation of the limiting contributions, finite Fourier support in the lifted equations, forest counting, independent neighborhoods, the priority sum and transfer from sparse invertibles. |
| dependency | [C2872](Yin_C_A2872_v1.md#decision-reviewed-carry-information) | Independent residues, entropy terms and the two-sided logarithmic comparison with bounded noise. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Exchange of sums for a nonnegative transport invariant under simultaneous right translation. |
| dependency | [C2880](Yin_C_A2880_v1.md#decision-reviewed-single-column) | The entropy and Hilbert norm comparison for every prefix of the orthogonal words. |
| dependency | [C2865](Yin_C_A2865_v1.md#decision-reviewed-signed-lifts) | The incidence operator, spectral summands, finite row independence and signed section. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Sparse boundedly invertible inputs on a torsion-free group with unbounded loss per coordinate. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | The injective example on the unrestricted group class. |
| review | [R2880](../audits/reviews/Yin_R_A2880_v1.md#finding) | Both orders of limits, (1)–(8), the signed difference, tree expansion, conditional laws, example and transfer to the original questions. |

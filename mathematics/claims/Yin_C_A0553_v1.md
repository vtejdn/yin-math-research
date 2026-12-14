---
author: Yin
---
# Recovering finite colorings by comparing odd roots on expanding components

The construction in [C492](Yin_C_A0492_v1.md#statement) reads a coloring from the orders of central elements in finite groups attached to expanding components.
There a detected involution makes one of the orders even.
Here a nontrivial commutator certifies that a central element lies outside a subgroup containing its square.
This permits the central element to have infinite order.

## Statement

Take the [local coloring data of C492](Yin_C_A0492_v1.md#local-coloring-rules), consisting of a finite presentation \(\langle S\mid R\rangle\), a nonempty finite alphabet \(A\), the ball \(W\) of radius \(l\ge 1\) in \(F(S)\) and allowed patterns \(\mathcal A\subseteq A^W\).
Suppose a sofic group contains finitely generated Kazhdan subgroups \(\Theta\le\Delta\), a central element \(j\in Z(\Delta)\), a family \((a_\alpha)_{\alpha\in\mathcal A}\) in \(Z(\Delta)\), and an element \(x\) satisfying
\[
           j^2\in\Theta,\qquad x\theta=\theta x\quad(\theta\in\Theta),
             \qquad xj\ne jx.                                      \tag{1}
\]
Suppose also that \(b_0\) and the members of two families \((d_\alpha)_{\alpha\in\mathcal A}\) and \((g_s)_{s\in S}\) in the same group normalize \(\Delta\) and fix \(j\) under conjugation.
Write the center additively, let \(a=\sum_\alpha a_\alpha\) and denote conjugation by a dot.
Require \(r((g_s)_{s\in S})=1\) for \(r\in R\) and the relations of [C492, (4)](Yin_C_A0492_v1.md#a-finite-presentation),
\[
 \begin{aligned}
 d_\alpha\cdot a_\beta
     &=\begin{cases}2a_\beta&\alpha=\beta,\\ a_\beta&\alpha\ne\beta,\end{cases}
       & b_0\cdot a&=a+j,\\
 g_s\cdot\sum_{\alpha:\,\alpha(ws)=i}a_\alpha
     &=\sum_{\alpha:\,\alpha(w)=i}a_\alpha
       &&(s\in S,\ w,ws\in W,\ i\in A).
 \end{aligned}                                                      \tag{2}
\]
In (1) and when taking powers we use multiplicative notation for \(j\).

Then for every \(\epsilon>0\) there are a nonempty finite set \(Y\), a homomorphism \(\sigma:F(S)\rightarrow\operatorname{Sym}(Y)\) and a coloring \(c:Y\rightarrow A\) such that a fraction greater than \(1-\epsilon\) of \(v\in Y\) satisfy
\[
          \sigma(r)v=v\quad(r\in R),\qquad
          \big(c(\sigma(w)v)\big)_{w\in W}\in\mathcal A.             \tag{3}
\]
Here the rightmost letter acts first.
The conclusion requires no separation of words in the coloring model.

## Argument

### Odd roots for two approximate actions

We first give the comparison needed for the smaller subgroup.
All estimates refer to sequences of nonempty finite sets \(V=V_n\) with the uniform probability measure.
For a nonempty subset \(D\) write \(d_D(u,v)\) for the fraction of points of \(D\) at which the two maps disagree, allowing their values to lie anywhere in \(V\).
Write \(d=d_V\).
Let \(T\) be a family of permutations of \(V\) with uniformly bounded cardinality whose graph components \(D\) have a common expansion bound \(\kappa>0\).
Thus the number of pairs \((v,t)\) with \(v\in B,\ t\in T,\ tv\notin B\) is at least \(\kappa\min(|B|,|D\setminus B|)\) for every \(B\subseteq D\).
Write \(D(v)\) for the component of \(v\).

Let \(L=\mathbb Z/m\mathbb Z\) with \(m=m_n\) odd, with no bound on its size.
Consider two families \(P_i,Q_i\) of permutations indexed by \(L\).
For \(P\) assume
\[
 \sup_{i,h\in L}d(P_{i+h},P_hP_i)
    +\sup_{i\in L}\sum_{t\in T}d(P_it,tP_i)=o(1),
   \qquad \Pr_v[D(P_2v)\ne D(v)]=o(1),                            \tag{4}
\]
and assume the same for \(Q\).
We claim that
\[
            \Pr_v[P_2v=Q_2v,\ P_1v\ne Q_1v]=o(1).                 \tag{5}
\]
We use the entire families to avoid accumulating an error proportional to \(m\).

### The action on components

For each \(h\) there is a partial injection \(\pi_h\) between components such that
\[
           \Pr_v[D(P_hv)\ne\pi_h(D(v))]=o(1)
\]
uniformly in \(h\), counting undefined values as failures.
Indeed, color \(v\) by \(D(P_hv)\).
The number of edges crossing colors is \(o(|V|)\) by (4).
In each component all color classes except a chosen largest one have size at most half.
Summing their expansion inequalities bounds the total number of vertices outside the chosen classes by \(o(|V|)\).
Apply the same argument to \(P_h^{-1}\), whose commutation errors are the same, and keep mutual choices.
The two tests at \(v\) and \(P_hv\) succeed simultaneously except on \(o(|V|)\) vertices, proving the assertion.

Take \(i,h\) independent uniform in \(L\), independently of \(v\).
Set \(w_v(i)=D(P_i v)\).
For a fixed \(v\) let \(e_v\) be the failure probability over \(i,h\) in
\[
                   w_v(i+h)=\pi_h(w_v(i)),                         \tag{6}
\]
and \(f_v\) the failure probability over \(h\) in \(w_v(h)=\pi_h(D(v))\).
Both have expectation \(o(1)\) over \(v\), by the matching estimate at \(P_i v\) and \(v\) and the product estimate in (4).

For each \(s\in L\) put \(r_v(s)=\Pr_i[w_v(i+s)\ne w_v(i)]\).
When (6) holds at \(i\) and \(i+s\) for the same \(h\), injectivity leaves this disagreement indicator unchanged under translation by \(h\).
Since \(i,i+h\) are independent uniform indices,
\[
                     2r_v(s)(1-r_v(s))\le 2e_v
                          \quad\text{for every }s\in L.           \tag{7}
\]
The right side is independent of \(s\).
Also \(\mathbb E_v r_v(2)=o(1)\).
Indeed \(P_{i+2}v=P_iP_2v\) and \(D(P_2v)=D(v)\) with probability tending to one.
The matching for \(P_i\) at \(v\) and \(P_2v\) then gives the same target component outside a further exceptional set of vanishing probability.

By averaging, outside \(o(|V|)\) vertices we have \(e_v+f_v+r_v(2)=o(1)\) uniformly.
For each remaining \(v\), (7) puts every \(r_v(s)\) within \(o(1)\) of zero or one.
Since \(r_v(0)=0\) and \(r_v(s+t)\le r_v(s)+r_v(t)\) by translation invariance of the index law, the shifts with \(r_v(s)<1/2\) form a subgroup for all sufficiently large \(n\).
It contains \(2\), which generates \(L\).
Thus \(\sup_s r_v(s)=o(1)\).
If \(w_v(i)\ne D(v)\), then \(w_v(i+h)\ne w_v(h)\) whenever both (6) and \(w_v(h)=\pi_h(D(v))\) hold.
Consequently
\[
          \Pr_i[w_v(i)\ne D(v)]\le e_v+f_v+\mathbb E_i r_v(i).
\]
Integrating over \(v\) gives \(\Pr_{v,i}[D(P_i v)\ne D(v)]=o(1)\).
The same holds for \(Q\).

### Comparison within a component

For each \(i\) complete the restriction \(D\cap P_i^{-1}D\rightarrow D\) of \(P_i\) to a permutation of \(D\), for every \(D\).
Their union \(F_i\) preserves the components and satisfies \(\mathbb E_i d(F_i,P_i)=o(1)\).
Do the same for \(Q_i\), obtaining \(G_i\).
Define
\[
 \begin{aligned}
 b_D(F)&=\mathbb E_{i,h}d_D(F_{i+h},F_iF_h),\\
 c_D(F)&=\mathbb E_i\sum_{t\in T}d_D(F_it,tF_i),\\
 U_{s,i}&=F_{s+i}F_i^{-1},\qquad V_{s,i}=G_{s+i}G_i^{-1}.
 \end{aligned}
\]
With weights \(|D|/|V|\), the averages of \(b_D(F),c_D(F)\) and their counterparts for \(G\) are \(o(1)\).
This follows from (4) and bi-invariance of \(d\), since \(i,h,i+h\) are each uniform.
For \(k=1,2\) we also have
\[
      \mathbb E_i d(U_{k,i},P_k)
         \le 2\mathbb E_i d(F_i,P_i)+\mathbb E_i d(P_{k+i},P_k P_i)
         =o(1),                                                     \tag{8}
\]
and the same for \(V_{k,i},Q_k\).
We may therefore restrict to components of total weight \(1-o(1)\) where \(b_D,c_D\) for both families and both left sides of (8) with \(d_D\) in place of \(d\) for \(k=1,2\) are uniformly \(o(1)\).
Here and below finitely many nonnegative errors with vanishing means can be bounded simultaneously off a set of vanishing weight by taking the square root of the sum of their means as threshold.

On each such \(D\), put \(q_D(s)=\mathbb E_i d_D(U_{s,i},V_{s,i})\).
The identity \(U_{s+t,i}=U_{s,i+t}U_{t,i}\) and its counterpart for \(V\) give
\[
           q_D(0)=0,\qquad q_D(s+t)\le q_D(s)+q_D(t),               \tag{9}
\]
since all factors preserve \(D\).
To see that these distances are uniformly near zero or one, first observe
\[
 \begin{aligned}
 \mathbb E_{i,h}d_D(U_{s,i+h},U_{s,i})
     &\le \mathbb E_{i,h}\big[
         d_D(F_{s+i+h},F_{s+i}F_h)+d_D(F_{i+h},F_iF_h)\big]\\
     &=2b_D(F).
 \end{aligned}                                                      \tag{10}
\]
In fact the two products on the right give the quotient
\((F_{s+i}F_h)(F_iF_h)^{-1}=U_{s,i}\).
Also \(\mathbb E_i\sum_{t\in T}d_D(U_{s,i}t,tU_{s,i})\le 2c_D(F)\) by the product and inverse inequalities for commutation errors.
Both bounds are uniform in \(s\) and hold for \(G,V\) as well.

Fix \(s\) and let \(z_i=d_D(U_{s,i},V_{s,i})\).
Independence of \(i,i+h\) and (10) imply
\[
        \mathbb E_i|z_i-q_D(s)|
          \le\mathbb E_{i,h}|z_i-z_{i+h}|
          \le 2b_D(F)+2b_D(G).
\]
An edge leaving the set of agreement of \(U_{s,i}\) and \(V_{s,i}\) fails a commutation test for at least one of them.
Expansion now gives
\[
       \kappa\,\mathbb E_i\min(z_i,1-z_i)\le 2c_D(F)+2c_D(G).
\]
The two estimates imply \(\min(q_D(s),1-q_D(s))=o(1)\) uniformly over all shifts and retained components.
By (9) the shifts with \(q_D(s)<1/2\) again form a subgroup for large \(n\).
By (8), \(q_D(k)=d_D(P_k,Q_k)+o(1)\) for \(k=1,2\).
If \(2\) belongs to this subgroup, so does \(1\), and \(P_1,Q_1\) agree almost everywhere in \(D\).
Otherwise \(P_2,Q_2\) disagree almost everywhere there.
Weighting by component size proves (5).

### The finite groups for the larger subgroup

We return to (1)–(3).
If \(\mathcal A\) is empty, the shear in (2) forces \(j\) to be the identity, contradicting (1).
If \(\Delta\) is finite, conjugacy to the double forces each \(a_\alpha\) to have odd order.
The commuting sum \(a\), its conjugate \(a+j\) and their difference \(j\) all have odd order.
Then \(j\) is a power of \(j^2\), again contradicting (1).
Thus \(\Delta\) is infinite.

Restrict to the subgroup generated by the indicated data and take a sofic approximation on \(V_n\), using [JZ19, the sofic approximation convention](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) with inversion to obtain left actions.
Fixed words representing equal elements agree on a fraction \(1-o(1)\) of the vertices, and those representing distinct elements agree on a fraction \(o(1)\).
These estimates persist after changing finitely many generator permutations on \(o(|V_n|)\) points, by the union bound along each fixed word.
Use \(X\) for the permutation of \(x\).

For a finite symmetric generating set of \(\Delta\), use [AT26, Theorem 2.5, p. 4](../literature/pdf/AT26.pdf#page=4) on the restricted approximation.
We obtain edited generator permutations differing from the original ones by \(o(1)\) in \(d\), whose components \(C\) expand uniformly, allowing singletons.
Write \(\rho\) for evaluation of fixed \(\Delta\)-words in these generators and \(J=\rho(j)\).
We apply the [component calculation of C492](Yin_C_A0492_v1.md#reading-a-pattern-from-a-sofic-quotient) without its involution relation.
The details about uniformity for arbitrary powers are important here.

For each of our finitely many normalizers and their inverses, with permutation \(\tau\), use fixed words \(w_t\) representing the conjugates of the generators \(t\) of \(\Delta\).
Coloring by \(C(\tau v)\) and using \(\tau\rho(t)v=\rho(w_t)\tau v\) outside \(o(|V_n|)\) points gives mutual component matches as in (6).
On matched pairs \(C,C'\) the sum of \(|\tau C\mathbin{\triangle}C'|\) is \(o(|V_n|)\), since misses on either side are failures of the two majority choices.
Thus on pairs covering vertex weight \(1-o(1)\) the relative losses tend uniformly to zero.

Test the central words in (2), all subset sums, doubles, \(j,a+j\), their needed addition and commutation identities, commutation with generators, and the prescribed conjugations including those fixing \(j\).
When \(j\) has finite order \(u\), include the identity test for \(j^u\) and movement tests for \(j^k\), \(1\le k<u\).
By averaging with vertex weights, we can bound the relative errors on the components and the relative overlap losses by a common \(\delta_n>0\) tending to zero off components and pairs of vanishing weight.

Use [BJ26, Lemma 2.1, p. 4](../literature/pdf/BJ26.pdf#page=4) with repair factor larger than \(2\) and every sum \(\sum_t |w_t|\) in this finite list.
Pass to the supplied subsequence.
On components of total weight \(1-o(1)\) the lemma gives finite groups \(H_C\) with the following common bounds.
A partial permutation is allowed when the number of failed generator commutation tests, including undefined values, divided by \(|C|\) is at most \(\varepsilon_n\), where \(\varepsilon_n\rightarrow 0\) and \(\delta_n=o(\varepsilon_n)\).
Two allowed representatives in the same class agree on at least a fraction \(1-\eta_n\) of \(C\), where \(\eta_n\rightarrow 0\).
Agreement on at least four fifths suffices for equality of classes.
Composition followed by repair gives an allowed representative of the product agreeing with the composition on at least a fraction \(1-\eta_n\).
In particular these bounds apply to every pair of allowed maps on each retained component.

Retain only components with the stated word tests as well.
The central words have allowed representatives given by \(\rho\), and their classes, denoted by \(z_C\) for a word \(z\), commute and satisfy the indicated additions by the product and agreement estimates.
For a matched pair the pullback of [BJ26, Lemma 2.2, pp. 5–6](../literature/pdf/BJ26.pdf#page=5) gives an injective homomorphism \(H_{C'}\rightarrow H_C\) taking \((h\cdot z)_{C'}\) to \(z_C\) for the tested relations of the normalizer \(h\).
Indeed the overlap and conjugation errors cost \(O(\delta_n)\) in the pulled back defect, and commuting past the conjugate words costs at most \((|C'|/|C|)\varepsilon_n\sum_t|w_t|\).
The ratio tends uniformly to one on the retained pairs, so the chosen factor works simultaneously.
The proof of that lemma uses only these tests for the individual normalizer.
Discarding pairs with either endpoint exceptional costs vanishing weight by the overlap estimate.
Writing \(k_C(z)=v_2(\operatorname{ord}(z_C))\) on retained components and zero elsewhere, we get
\[
       k_{C(\tau v)}(h\cdot z)=k_{C(v)}(z)
                        \quad\text{with probability }1-o(1).        \tag{11}
\]

### A lower bound for the mass of components where the central class has even order

Let \(O\) be the union of the retained \(C\) on which \(j_C\) has odd order and \(Y\) the union of the retained \(C\) on which it has even order.
If \(\Theta\) is finite, then \(j\) has finite order \(u\) by (1), and \(u\) must be even since otherwise \(j\) is a power of \(j^2\).
Each fixed power \(J^k\) for \(1\le k\le u\) has defect \(O(u\delta_n)\) on retained components, by telescoping the commutation tests.
The finite list of power tests gives order exactly \(u\) in each retained \(H_C\) for large \(n\), by the product rule and movement tests.
In this case \(|Y|/|V_n|=1-o(1)\).

Suppose now that \(\Theta\) is infinite.
Independently apply AT26, Theorem 2.5 to a finite symmetric generating set of \(\Theta\), giving the permutations \(T\) and components \(D\) used in (4).
We need no inclusion between the edited components \(D\) and \(C\).
Each \(t\in T\) differs in \(d\) by \(o(1)\) from the evaluation of a fixed \(\Delta\)-word, since the edits at both levels affect fixed words on vanishing fractions.
Also \(X\) almost commutes with every \(t\) by (1).
Choose a fixed \(\Theta\)-word for \(j^2\) and let \(B\) be its evaluation in \(T\).
Then \(d(B,J^2)=o(1)\), \(d(BX,XB)=o(1)\), and \(B\) preserves every \(D\).

At each \(n\) take an odd integer \(m\ge 3\) divisible by all orders of \(j_C\) on \(O\).
For \(i\in L=\mathbb Z/m\mathbb Z\), on each \(C\subseteq O\) take any allowed representative of \(j_C^i\) and extend it arbitrarily to a permutation of \(C\).
Use the identity at \(i=0\) and \(J|_C\) at \(i=1\).
Let \(P_i\) be the union of these permutations and the identity on the complement of \(O\).

Every \(P_i\) almost commutes with the edited \(\Delta\)-generators with error at most \(\varepsilon_n\) per generator, since an extension can only reduce the number of failed tests.
Consequently \(P_i\) almost commutes with the generators in \(T\) uniformly in \(i\), by using their fixed \(\Delta\)-words.
Moreover,
\[
                 \sup_{i,h\in L}d(P_{i+h},P_hP_i)\le 2\eta_n .
\]
On each odd component a repair of the composition of the partial representatives agrees with that composition on a fraction at least \(1-\eta_n\).
Its class is \(j_C^{i+h}\), so it agrees with the representative chosen for \(i+h\) on a fraction at least \(1-\eta_n\).
Extending the factors and the chosen output preserves their values at every common point of agreement.
This estimate uses no long word tests.
In particular \(P_2\) agrees with \(B\) on \(O\) up to \(o(|V_n|)\) exceptions and is the identity off \(O\).

Let \(Q_i=X^{-1}P_i X\).
This family satisfies the same uniform product estimate and almost commutes with \(T\) uniformly by the commutation estimates for \(X\).
On \(X^{-1}O\), \(Q_2\) agrees with \(B\) up to \(o(|V_n|)\) exceptions because \(X^{-1}BX\) agrees with \(B\) up to this error.
Off \(X^{-1}O\) it is the identity.
Thus both families satisfy (4).
On \(O\cap X^{-1}O\) the squares agree outside \(o(|V_n|)\) points, so (5) gives \(Jv=X^{-1}JXv\) there up to \(o(|V_n|)\) exceptions.
But \(xj\ne jx\) implies that this equality holds on only \(o(|V_n|)\) points in all.
Therefore
\[
     |O\cap X^{-1}O|=o(|V_n|),\qquad
     2|O|\le |V_n|+o(|V_n|),\qquad
     |Y|\ge (1/2-o(1))|V_n|.                                      \tag{12}
\]
The bound for \(Y\) now holds in both cases.

### Comparing the orders and recovering the coloring

At a uniform \(v\in V_n\) set \(q=k_{C(v)}(j)\) and \(p_\alpha=k_{C(v)}(a_\alpha)\).
Thus \(Y=\{v:q>0\}\).
At the image under the permutation for \(d_\alpha^{-1}\), (11) preserves \(q\) and all \(p_\beta\) for \(\beta\ne\alpha\), and replaces \(p_\alpha\) by \(\max(p_\alpha-1,0)\), with probability \(1-o(1)\).
For the last assertion apply (11) to \(2a_\alpha\).
If \(M=\max(1,q)\) or \(M=\max(1,p_\beta)\) for \(\beta\ne\alpha\), the strict inequality \(p_\alpha<M\) after transport is equivalent to \(p_\alpha\le M\) before transport on this event.
The permuted vertex is uniform, so
\[
          \Pr[p_\alpha=M]=o(1).
\]
In particular positive ties between the exponents of distinct patterns and equality of any \(p_\alpha\) to a positive \(q\) occur only on a set of vanishing weight.

For a sum of commuting elements the exponent of two in its order is at most the maximum of the exponents and equals that maximum when it is positive and unique.
For the latter assertion multiply first by the product of the odd parts of the orders and then by \(2^{p-1}\), where \(p\) is the maximum.
This leaves exactly one nonzero term.
It follows that \(\Pr[k_{C(v)}(a)=q>0]=o(1)\).
The same estimate holds for \(a+j\) in place of \(a\), by (11) for \(b_0\) and its action on \(a,j\).
If \(q>0\) and all \(p_\alpha<q\), then \(k_{C(v)}(a+j)=q\).
Thus outside \(o(|V_n|)\) vertices in \(Y\) the maximum \(p\) among the \(p_\alpha\) is unique and exceeds \(q\).

Choose the maximizing \(\alpha_v\), arbitrarily in case of a tie.
At the indicated vertices, for every \(E\subseteq\mathcal A\),
\[
  \alpha_v\in E
      \quad\Longleftrightarrow\quad
  k_{C(v)}\left(\sum_{\alpha\in E}a_\alpha\right)=k_{C(v)}(a).
                                                                    \tag{13}
\]
Indeed the unique largest term occurs in the sum precisely on the left.
By summing the last equation of (2) over \(i\) at \(w=1\), we have \(g_s\cdot a=a\) for every \(s\).
Write \(\tau_s\) for the permutation of \(g_s\).
It preserves membership in \(Y\) except on \(o(|V_n|)\) vertices by (11) for \(j\).
Using (11) and (13) on the two sides of the last equation of (2) gives
\[
             \alpha_{\tau_s v}(w)=\alpha_v(ws)
                    \quad(s\in S,\ w,ws\in W)                      \tag{14}
\]
outside \(o(|V_n|)\) vertices in \(Y\), since images of uniform vertices are uniform and we have only finitely many tests.

Complete each restriction \(Y\cap\tau_s^{-1}Y\rightarrow Y\) of \(\tau_s\) to a permutation \(\sigma(s)\) of \(Y\).
The omitted portion has size \(o(|V_n|)=o(|Y|)\) by (12), and the inverse permutation also agrees with \(\tau_s^{-1}\) on \(Y\) up to \(o(|Y|)\) points.
For each fixed relator the new evaluation therefore agrees with the original on \(Y\) except at \(o(|Y|)\) points by taking preimages of the exceptions along the new permutation paths.
The original relator errors on \(V_n\) have size \(o(|Y|)\) as well.
Equation (14) holds with \(\sigma(s)\) on \(Y\) with vanishing relative error, and changing variables gives the inverse letter identity.

Set \(c(v)=\alpha_v(1)\).
For \(ws\) a reduced word with last signed letter \(s\), use the assertion \(c(\sigma(w)u)=\alpha_u(w)\) at \(u=\sigma(s)v\) and then (14).
Induction from the empty word gives \(c(\sigma(w)v)=\alpha_v(w)\) simultaneously for all \(w\in W\) up to a set of vanishing relative size.
All the intermediate prefixes belong to \(W\).
Together with the relator tests this proves (3) along the chosen subsequence and hence for every positive tolerance.

### Sources and scope

This result has mixed provenance and was developed for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S28](../strategies/Yin_S_A0028.md#mechanism) on 14 December 2026 UTC.
The coordinating agent for Yin proposed detecting the commutator, comparing odd roots through the smaller subgroup, using a common odd multiple and translated rows of component labels, and restricting the coloring to the even part.
A research delegate for Yin developed the comparison (4)–(10) with vertexwise estimates and averaged distances between increments, and the argument above for the full implication.
The [selection argument in C492](Yin_C_A0492_v1.md#selecting-one-of-the-allowed-patterns) supplies the fixed-order precedent for (13)–(14).
Its hypothesis that \(j\) is an involution is absent here.

I accept the statements of AT26, arXiv v1, Theorem 2.5, and BJ26, arXiv v1, Lemmas 2.1 and 2.2 at the applications given above.
I checked the labeled expansion statement in AT26 and the simultaneous repair and agreement bounds and the matching and pullback argument in BJ26 against the cited passages.
The [earlier review of the extraction in C492](../audits/reviews/Yin_R_A0434_v1.md#recovering-the-colors) covers the common scale for a fixed finite list.
I did not re-audit the underlying expander decomposition or repair theorem.
A bounded search on 14 December 2026 UTC for odd roots in cyclic approximations, Kazhdan centralizers and expanding components returned the component methods above but did not supply (5).
The direct estimates suffice for this application without a priority claim.
The argument supplies only the implication from a detecting sofic group to approximate finite colorings.
It assumes neither torsion-freeness nor a determinant bound and establishes no group construction or determinant assertion on its own.

## Current assessment

[Selected decision](#decision-reviewed-odd-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T03:23 |
| status | open |
| reason | The odd root comparison, its use with a growing cyclic group and the extraction on the even components await mathematical review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Approximate models for every positive tolerance under the two Kazhdan subgroup hypotheses, the commutator test and the normalizer relations. |
| argument | [Argument](#argument) | Uniform odd root comparison, finite groups on the larger components, lower bound on even mass and restriction to that mass. |
| dependency | [AT26](../literature/pdf/AT26.pdf#page=4) | ArXiv v1, Theorem 2.5 for the restrictions to the infinite Kazhdan subgroups in use. |
| dependency | [BJ26](../literature/pdf/BJ26.pdf#page=4) | ArXiv v1, Lemmas 2.1 and 2.2 for simultaneous repair, exact finite groups and order transport on the larger components. |
| support | [C492](Yin_C_A0492_v1.md#decision-reviewed-local-coloring) | Local model convention, component calculation for finitely many normalizers and the pattern selection argument adapted to variable orders. |

### Decision reviewed-odd-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-14T03:46 |
| status | proved |
| reason | Averaging both component agreement and the increments of the two repaired actions rules out a discrepancy on the odd part. The even part then suffices for the variable thresholds and for extraction of the colors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Approximate models for every positive tolerance under the two Kazhdan subgroup hypotheses, the commutator test and the normalizer relations. |
| argument | [Argument](#argument) | Uniform odd root comparison, finite groups on the larger components, lower bound on even mass and restriction to that mass. |
| dependency | [AT26](../literature/pdf/AT26.pdf#page=4) | ArXiv v1, Theorem 2.5 for the restrictions to the infinite Kazhdan subgroups in use. |
| dependency | [BJ26](../literature/pdf/BJ26.pdf#page=4) | ArXiv v1, Lemmas 2.1 and 2.2 for simultaneous repair, exact finite groups and order transport on the larger components. |
| support | [C492](Yin_C_A0492_v1.md#decision-reviewed-local-coloring) | Local model convention, component calculation for finitely many normalizers and the pattern selection argument adapted to variable orders. |
| review | [Independent finding R496](../audits/reviews/Yin_R_A0496_v1.md#finding) | All hypotheses, the comparison uniform in the period, even mass and recovery of arbitrarily accurate finite models. |

---
author: Yin
---

# Intermediate singular values after compression to few sites for Lindeberg Wigner pencils

<a id="statement"></a>
## A common physical compression for strict blocks

Use the [independent arrays](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off) and (D-trunc) on each of the \(g\) colors.
No restriction on pseudovariances or discrete supports is imposed.
For a fixed \(q\ge1\) let \(\mathcal K\) be a compact set of coefficient tuples \(T=(D,B_1,\ldots,B_g)\) of complex \(q\)-square matrices.
Require
\[
 \dim(DE+\textstyle\sum_j B_j E)>\dim E
        \quad(0<\dim E<q),\qquad
 \bigcap_j\ker B_j=\bigcap_j\ker B_j^*=\{0\}.
\]
A monic pencil with irreducible noise tuple satisfies this if some noise coefficient is nonzero.
For \(q=1\) only this latter condition is needed.
Write
\[
      M=M(T)=D\otimes I_n+\sum_j B_j\otimes W_j^{(n)},\qquad
      k_M(t)=\#\{i:s_i(M)\le e^{-t}\}.
\]
For a physical subspace \(U\subset\mathbb C^n\), write \(M_U\) for the orthogonal compression to \(\mathbb C^q\otimes U\), and \(k_{M_U}=0\) if \(U=0\).

For every sufficiently small fixed \(\theta>0\), there is a random physical space \(U=U_n\), \(\dim U\le4\theta n\), with the following property.
There are constants \(C,\alpha>0\) **independent of \(\theta\)** and \(t_\theta<\infty\).
For each deterministic \(T\in\mathcal K\), outside probability \(O(n^{-30})\), simultaneously at dyadic \(t\in[t_\theta,n^2]\), if \(k=k_M(t)\ge\lceil 40 q\log n\rceil\), then
\[
            k\le Cn\exp(-t/C)\qquad\text{or}\qquad
            k\le4k_{M_U}(\alpha t).                                      \tag{1}
\]
The space \(U\) works for any fixed finite collection of such compact sets, even of different channel sizes.
It is common to all parameter values.
The probability estimate is uniform for each deterministic tuple separately.
In particular, for a Borel family on a parameter set of finite area the set of parameters failing (1) has area tending to zero almost surely under every coupling.
An assertion about logarithms at a single level requires more information on the compression and the excluded indices.

<a id="proof"></a>
## Input bounds shared by all coefficient tuples

We extend the [principal-site argument](Yin_C_F0398_v1.md#deletion).
Put \(m=\lfloor\theta n\rfloor\).
For a set of sites \(F\), write \(\pi_F\) for restriction keeping all channels.
A site vector has its usual Euclidean norm.
A row of a matrix with several columns uses Hilbert--Schmidt norm.

We use three input estimates.

1. For any fixed \(\tau>0\), with failure \(O(e^{-c_\tau n})\), for every scalar vector \(y\) and every color \(j\), at most \(\tau n\) sites have
\[
           |(W_j^\circ y)_i|>C_\tau\|y\|/\sqrt n ,
\]
where the circle removes the diagonal.
This follows by the [two triangles and bounded differences](Yin_C_F0398_v1.md#spread), choosing the expectation threshold and tolerance below \(\tau/4\) for each of the four pieces.
For cross images of vectors with \(q\) channels under the bounded coefficients here, the norm outside \(\tau n\) sites is thus at most a fixed \(C_{\tau,\mathcal K}\) times the input norm, by union over scalar components.
This applies also to vectors chosen from the data.

2. Outside exponentially small failure, there is a set \(S\) of size at most \(2m\) containing every site with a diagonal entry of modulus greater than one in any color, such that the following holds for all \(n\)-row matrices \(Y_1,\ldots,Y_g\) with the same number of columns.
For \(J\subset S^c,\ l\le |J|\le4l,\ 1\le l\le m\), write \(u\) for the \(l\)-th largest value on \(J\) of \((\sum_j\|(Y_j)_i\|^2)^{1/2}\).
Then for \(F=S\cup J\)
\[
       \sum_j\|\pi_{F^c}Y_j\|_{\rm HS}^2+
                \|\pi_{F^c}\textstyle\sum_j W_jY_j\|_{\rm HS}^2
                                      \ge c l u^2,                      \tag{2}
\]
with \(c>0\) independent of \(\theta\).

Here are the details of the extension of the [common exceptional-set proof](Yin_C_F0398_v1.md#spread).
The initial diagonal set has fewer than \(m/2\) sites with exponentially small failure by (D-trunc) and concentration of the bounded averages.
For each support \(F\) of at most \(6m\) sites, test \(\sum_j W_j y_j\) off \(F\) on inputs supported in \(F\) with stacked norm at least \(1/2\) at \(m/10\) sites.
On at least \(m/(10g)\) sites one color has modulus at least \(1/(2\sqrt g)\).
Allow the smaller threshold \(1/(3\sqrt g)\) for a countable approximation.
Apply [the row concentration bound (6)](Yin_C_F0398_v1.md#proof) to this color, conditioning on the others in each tested row.
All but \(o(n)\) rows are good simultaneously for these fixed colors.
For a sufficiently small absolute multiple depending on \(g\) of \(\sqrt\theta\), the probability of a small row is at most \(1/20\) there.
The rows outside \(F\) use disjoint unordered edges.
For the copied-row comparison the count of patterns on both samples is now at most \(\sum_{a\le2g|F|}\binom{8n}{a}\), by the same linear hyperplane argument.
Together with choices of \(F\) this costs \(\exp(O_g(\theta\log(1/\theta))n)\) against the sign bound \(e^{-n/32}\).
Thus more than \(n/3\) exterior rows have modulus above \(c_g\sqrt\theta\) for all such inputs with exponentially small failure.

For arbitrary inputs whose restrictions to \(F\) meet the same lower counts, include the large diagonal sites in \(F\).
If \(\sum_j\|\pi_{F^c}y_j\|^2\le c' m\), the contribution from outside \(F\) has size at most \(C_g\sqrt{c'\theta}\) except on \(n/8\) rows by item 1 and the bounded remaining diagonals (using also the squared norm bound on the diagonal contribution).
The exterior output must then have squared norm at least \(c' m\) for sufficiently small \(c'\) independent of \(\theta\).
Starting with the large diagonal sites, append disjoint violating \(J\)'s in (2), normalizing \(u=1\).
At the first crossing of \(m\) added sites the union with the initial set has at most \(6m\) sites and \(m/4\le\sum l\le5m\).
Combine the witnesses using independent standard complex Gaussian column vectors, one per witness and common to its \(g\) matrices.
At least \(m/4\) sites have stacked expected squared norm at least one.
At each such site the stacked Gaussian squared norm exceeds or equals \(1/4\) with probability greater than \(0.46\).
Indeed its law is that of a multiple, by a factor at least one, of a weighted sum \(\sum a_j E_j\) of independent mean-one exponentials with \(\sum a_j=1\) from diagonalizing its covariance and normalizing.
At parameter \(3\) the exponential Markov estimate gives \(e^{3/4}/\prod_j(1+3a_j)\le e^{3/4}/4\).
Thus this probability bound is uniform over all covariance ranks.
The expected number of successes among \(\lceil m/4\rceil\) of those sites exceeds \(0.46\lceil m/4\rceil\).
Hence the probability of at least \(m/10\) successes is bounded below by an absolute positive constant.
The two squared norms in the exterior test have expected sum at most \(5cm\) by the failing inequalities.
Taking \(c\) small contradicts that test.
This proves (2).
One may select the first admissible \(S\) in a fixed order, since rational matrix tests in each finite dimension suffice by continuity.

3. Each \(W_j\) has at most any prescribed positive fraction of singular values above \(K=3\) outside exponentially small failure, for all sufficiently large \(n\).
This follows from the [array comparison and row concentration](Yin_C_F0397_v1.md#weak), testing beyond the free semicircle support with a bounded variation cutoff.
One may use one minus a compactly supported cutoff.
The same upper count holds on all principal compressions by the variational principle.

Take \(U\) to contain the coordinate space of \(S\) and the spectral spaces of all \(|W_j|\) above \(K\), using item 3 so that \(\dim U\le4\theta n\).
On failure set \(U=0\).
Both \(M\) and \(M^*\) have bounded norm on \(\mathbb C^q\otimes U^\perp\), uniformly on \(\mathcal K\).

<a id="flat"></a>
## A rectangular estimate allowing arbitrary values on exceptional sites

For \(q>1\), we claim that for sufficiently small fixed \(\delta>0\) there is \(a>0\) as follows.
For any fixed \(L<\infty\), except for probability at most \(C_L e^{-c_L n}\), there is **no** set \(S_0\) of at most \(\delta n\) sites and vector \(y=(y_i)\), \(y_i\in\mathbb C^q\), with
\[
  Q_0=\sum_{i\notin S_0}y_i y_i^*,\qquad
  \operatorname{Tr}Q_0=1,\quad \max_{i\notin S_0}\|y_i\|\le L/\sqrt n,
  \quad \lambda_{\min}(Q_0)\le a,\quad \|My\|\le a .                      \tag{3}
\]
Here and throughout, the exponential estimates for \(T\) are uniform for each deterministic tuple.
The values on \(S_0\) in (3) have no size restriction.
The same assertion applies to \(M^*\).
Indeed the adjoint tuple is also strictly expanding on proper planes by [duality](Yin_C_F0385_v12.md#low).
This estimate replaces the [fixed-law rectangular estimate](Yin_C_F0385_v11.md#statement) on the specific vectors needed here.

Write \(\Phi(Q)=\sum_j B_j Q B_j^*\).
By compactness there is a \(\kappa>0\) such that
\[
       D P_E D^*+\Phi(P_E)
\]
has at least \(r+1\) eigenvalues at least \(\kappa\) for every \(r\)-plane \(E,\ 1\le r<q\), where \(P_E\) is the orthogonal projection.
Choose \(\eta_1=1/q\), take a large fixed integer \(H\), and use \(\eta_{r+1}=c_*\eta_r/H^2\) with a sufficiently small fixed \(c_*>0\).
If \(a<\eta_q\), there is a leading \(r\)-plane \(E\) of \(Q_0\) with
\(\lambda_r^\downarrow(Q_0)\ge\eta_r,\ \lambda_{r+1}^\downarrow(Q_0)<\eta_{r+1}\).
Divide \(S_0^c\) into \(H\) groups of size at most \(\lceil n/H\rceil\).
There is a union \(J\) of at most \(q^2+1\) groups with
\[
             Q_J=\sum_{i\in J}y_i y_i^*\succeq Q_0/H\succeq
                            (\eta_r/H) P_E .
\]
Indeed the average of the group covariances belongs to their convex hull in real dimension \(q^2\), and the sum over a Carathéodory representation dominates that average.
This is the [cell argument](Yin_C_F0385_v11.md#branches), now keeping the exceptional sites out of \(J\).

Fix \(S_0,J,\ I=J^c\).
Use a net \(E'\) of the \(r\)-planes in projection norm and a net \(v\) of the unit ball of cross vectors on \(J\) obeying the same bound \(L/\sqrt n\) per site.
Both nets have mesh \(\epsilon=c_0\eta_r/H\) with centers in the indicated sets.
They may be chosen with total cardinality at most \((C/\epsilon)^{C_q(1+|J|)}\) by packing.
For centers approximating \(E\) and \(y|_J\),
\[
                    Q_v=\sum_{l\in J}v_l v_l^*
                     \succeq (\eta_r/H) P_{E'}-3\epsilon I_q.           \tag{4}
\]
This follows by Cauchy--Schwarz for the two covariance differences and the projection error.

Freeze the old principal inputs on \(I\).
Suppose each has at most \(n/(100gq)\) singular values above \(K=3\), using item 3.
For each fixed set of erased rows \(R\subset I,\ |R|\le 4\tau n\), let \(P\) be the orthogonal projection on the old output perpendicular to all of the following spaces.

* The image of \(E'\otimes\mathbb C^I\) under \(M_{I,I}\).
* The image of all columns on \(S_0\) under the same matrix.
* The row-coordinate space of \(R\) with all channels.
* The high left singular spaces just described for the old inputs, with all channels.

The rank removed is at most \(r|I|+q(\delta+4\tau)n+n/100\).
In particular \(P M_{I,I}\) has bounded norm.
We have
\[
        \operatorname{Tr} P(\Phi(P_{E'})\otimes I_I) \ge c_1 n .          \tag{5}
\]
To verify this, including \(DP_{E'}D^*\) in the coefficient on the left gives the lower bound by the rank budget and \(\kappa\), for small enough \(\delta,\tau\) and large \(H\).
But
\[
       P(DP_{E'}\otimes I_I)
         =-\sum_j P(B_j P_{E'}\otimes I_I)(I_q\otimes W^{\rm low}_{j,I}).
\]
Here \(W^{\rm low}_{j,I}\) keeps the old singular values at most \(K\).
The high left spaces were removed by \(P\), and the full old map from \(E'\) was annihilated.
Taking Hilbert--Schmidt norms shows the drift trace is bounded by \(gK^2\) times the noise trace, proving (5).
Thus even expansion using a drift direction gives the required noise after this projection.

<a id="cross"></a>
## The cross rows at fixed accuracy

At the fixed center \(v\) the scaled cross sum
\[
             Z_i=\sqrt n\sum_{j=1}^g\sum_{l\in J}
                          (W_j)_{il}B_j v_l,\qquad i\in I,                 \tag{6}
\]
where \(j\) runs over all colors and \(l\) over \(J\), has centered independent row vectors with complex covariance \(\Phi(Q_v)\).
They are independent of the old inputs.
The covariance trace in (5) and a uniform operator norm bound imply that \(P(\Phi(P_{E'})\otimes I_I)P\) has \(c_2 n\) eigenvalues at least \(c_2\).
Equation (4) gives \(c_2 n\) eigenvalues at least \(c_3\eta_r/H\) for the projected complex covariance of (6), if \(c_0\) is small enough.

Use independent centered real Gaussian vectors \(G_i\) in the realification of \(\mathbb C^q\), each with the actual real covariance of \(Z_i\).
This covariance need not be invertible.
The real covariance \(\Sigma\) of \(P G\) plus its conjugate under multiplication by \(i\) equals the realification of the projected complex covariance.
For example this follows by testing real and imaginary parts of a complex scalar inner product.
Hence \(\Sigma\) has at least \(c_2 n/2\) eigenvalues at least \(c_3\eta_r/(2H)\), by the eigenvalue sum inequality.
The exponential lower tail for a sum of independent Gaussian squares gives, for \(c_4,c_5>0\),
\[
           \mathbb P\{\|P G\|\le c_4\sqrt{n\eta_r/H}\}\le e^{-c_5 n}.      \tag{7}
\]
Indeed rotate to independent coordinates and apply the exponential Markov inequality to the negative of their squared standard norms.
The constants here are independent of \(H,L,\delta,\tau\) and the tier, once the stated rank and mesh requirements hold.

On all but \(o(n)\) deterministic row sites the sum of the normalized second moments above some common \(b_n\downarrow0\) over columns and colors is \(o(1)\), uniformly on the retained sites by (L-off).
There each independent summand of \(Z_i\) has norm at most \(C L |(W_j)_{il}|\).
Thus the multivariate Lindeberg comparison to its matching \(G_i\) holds at every fixed accuracy, uniformly over the tested centers and tuples.
Explicitly, along any proposed failing sequence extract a subsequence of real covariances tending to a finite matrix.
For every scalar projection of positive limiting variance, divide by its current standard deviation and apply the [scalar Lindeberg theorem](../audits/literature/Chi21/Yin_U001.md#lindeberg-array).
Projections of zero limiting variance tend to zero by their second moments.
The matching Gaussians have the same weak limit.
Partition a sufficiently large bounded box into finitely many sets of diameter below the prescribed error, choosing the boundaries null for that limit.
Match the common masses in the same cells and couple the remainders arbitrarily.
This gives error below the prescribed value with arbitrarily high probability, a contradiction to failure of such a coupling.
This argument covers singular limiting covariances and uses no rate of Lindeberg decay.

For each fixed choice of sets and centers couple independently across \(I\), conditionally on the old data.
Use error \(c_4\sqrt{\eta_r/H}/8\) and a sufficiently small fixed failure probability per good row so that more than \(\tau n\) failures have probability at most \(e^{-n}\) by the binomial bound.
Erase the failures and all bad rows.
By item 1 erase also at most \(\tau n\) rows so the unscaled cross error on replacing \(y|_J\) by \(v\) has norm at most \(C_{\tau,\mathcal K}\epsilon\).
These sites fit in \(R\).
The bound on the old residual after projection is
\[
         \|P M_{I,I} y|_I\|\le C_{\mathcal K,K}
                              (\sqrt{q\eta_{r+1}}+\epsilon).
\]
In fact all \(S_0\) columns vanish under \(P M_{I,I}\), and the projection error onto \(E'\) on the remaining sites gives this inequality.
If (3) holds, the projected cross norm after replacing the center and using the Gaussian coupling is at most
\[
     \|P G\|/\sqrt n
          \le a+C_{\mathcal K,K}(\sqrt{q\eta_{r+1}}+\epsilon)
                   +C_{\tau,\mathcal K}\epsilon+c_4\sqrt{\eta_r/H}/8 .
\]
This is less than \(c_4\sqrt{\eta_r/H}\) with the choices below.
For the probability bound take a union over all possible \(R\) in (7), since fixing any such \(R\) makes \(P\) independent of the new Gaussian vector.
No coupling is conditioned on actually having erased the specified sites.
The common input events are used for the deterministic implication and their failures are counted just once.

Choose \(\tau,\delta\) sufficiently small to meet the rank condition and to pay for the choices of \(S_0,R\) within one quarter of \(\min(c_5,1)n\) in log cardinality.
Then choose \(c_*,c_0\) sufficiently small, and \(H\) large.
The cost of \(J\) and the nets is \(O((\log H)n/H)+O_H(1)\), since \(|J|\le(q^2+1)\lceil n/H\rceil\) and the fixed number of \(\eta_r\)'s are inverse powers of \(H\) up to constants.
Take this cost below a further quarter.
All mesh and old-space errors then fit the displayed width since \(\sqrt{\eta_{r+1}}=\sqrt{c_*\eta_r}/H\).
Choose \(a\) sufficiently small for all tiers.
The comparison at fixed \(L\) takes \(n\) large last.
This proves (3), with \(\delta,a\) independent of \(L\).

<a id="visibility"></a>
## What a whole low singular space reveals at different sites

Use
\(\gamma=1/(16(q+1))\), \(b_t=e^{-\gamma t}\).
We claim there are \(C_1,\alpha>0\) independent of \(\theta\), and \(\beta>0\) and \(T_\theta<\infty\) possibly depending on \(\theta\), with the following consequence on the preceding tests.
If a \(d\)-plane \(V\) satisfies
\[
        \|M|_V\|\le e^{-t},\qquad
                t\ge C_1\log(eq n/d)+T_\theta,
\]
then either \(k_{M_U}(\alpha t)\ge d/2\), or for **every** unit \(a_0\in\mathbb C^q\),
\[
      \#\left\{i:\max_j
           \|\pi_V(B_j^* a_0\otimes e_i)\|\ge b_t\right\}\ge\beta n,      \tag{8}
\]
where \(\pi_V\) is orthogonal projection.
The same dichotomy holds with \(M^*\) and \(B_j^*\) in place of \(M,B_j\).
The first alternative uses the same count because the compression of the adjoint is the adjoint of the compression.

Take an isometry \(Z\) onto \(V\), with \(q\)-by-\(d\) site blocks \(Z_i\).
Write their Hilbert--Schmidt norms outside \(S\) in decreasing order \(u_1,u_2,\ldots\), all at most \(\sqrt q\).
Put \(f(l)=\sum_{i>l}u_i^2+d e^{-2t}\).
Apply (2) with row \(i\) of \(Y_j\) the entries of \(B_jZ_i\) flattened in a fixed order.
The stacked row norms are uniformly comparable to \(\|Z_i\|_{\rm HS}\) by the joint kernel hypothesis.
The output row is the corresponding flattening of \((MZ)_i-DZ_i\).
Taking the \(l\) largest site blocks outside \(S\) for \(J\) gives
\[
               l u_l^2\le C_2 f(l),\qquad
                f(l-1)\le(1+C_2/l)f(l),\qquad l\le m .                   \tag{9}
\]
All constants here are independent of \(\theta\).

If \(f(m)\le d e^{-\gamma t}\), the [compression iteration](Yin_C_F0398_v1.md#compression) gives \(\sum_i u_i^2\le d e^{-4\alpha t}\).
Indeed a larger sum would give \(f(j_0)>d e^{-4\alpha t}/2\) at \(j_0=\lfloor d e^{-4\alpha t}/(2q)\rfloor\), whereas \(f(j_0)\le d e^{-\gamma t}(2eqn e^{4\alpha t}/d)^{C_2}\) by (9) or monotonicity.
Choose \(4\alpha(1+C_2)<\gamma/2\) and then \(C_1\) large.
Projection to the orthogonal complement of \(\mathbb C^q\otimes U\) on \(V\) has norm at most \(\sqrt2 e^{-2\alpha t}\) on at least half the dimensions.
Project those dimensions into \(\mathbb C^q\otimes U\).
The projection is injective there and its compressed residual relative to the projected norm is at most \(e^{-\alpha t}\) by the bound on \(M\) on the omitted subspace, taking \(T_\theta\) large.
This proves the first alternative.

Otherwise omit \(S\) and the top \(m\) sites outside it.
On the remaining sites the sum \(s^2\) of squared row norms is at least \(d e^{-\gamma t}/2\), with maximum squared norm at most \(2C_2s^2/m\) by (9).
If (8) fails for \(a_0\), omit its fewer than \(\beta n\) detected sites as well.
For \(\beta\) sufficiently small compared to \(\theta\), the remaining set \(I\) has row mass at least \(3s^2/4\).
Take a unit top eigenvector \(e\) of \(\sum_j B_j^*a_0 a_0^* B_j\).
The corresponding eigenvalue has a uniform positive lower bound by the dual noise kernel condition.
Thus
\[
                         \sum_{i\in I}\|e^*Z_i\|^2\le C n b_t^2.         \tag{10}
\]
At \(q=1\) this contradicts the retained row mass for large enough \(C_1,T_\theta\), proving (8).

For \(q>1\) choose a standard complex Gaussian \(g'\in\mathbb C^d\), \(y=Zg'\).
The sum of squared norms of \(y_i\) on \(I\) is at least \(s^2/4\) with fixed positive probability by its first two moments, since the second is at most twice the square of the first.
Moreover
\[
  \mathbb E\|My\|^2\le d e^{-2t},\qquad
  \mathbb E\sum_{i\in I}|e^*y_i|^2\le Cn b_t^2,\qquad
  \mathbb E\sum_{i\in I}\|y_i\|^4\le C s^4/m .
\]
The last inequality uses the Gaussian fourth moment and the maximum row bound.
One realization satisfies the lower bound and all three upper bounds up to a fixed multiplier by Markov.
From \(I\) erase also the sites with \(\|y_i\|>L_\theta s/\sqrt n\).
The fourth-power bound shows their squared mass is at most \(C s^2 n/(m L_\theta^2)\) and their count is at most \(C n^2/(m L_\theta^4)\).
Choose \(L_\theta\) large enough to leave squared mass at least \(s^2/8\) while erasing at most \(\theta n\) sites.
In total at most \(\delta n\) sites have been omitted if \(\theta,\beta\) were chosen small enough.

Divide the **entire** vector by its norm on the final retained sites.
On these sites it now has norm one and individual norms at most \(3L_\theta/\sqrt n\).
Its covariance there has smallest eigenvalue at most \(C (n/d)e^{-\gamma t}\), by (10) and the lower bound on \(s^2\).
Its global residual is at most \(C e^{-t+\gamma t/2}\).
Both bounds are at most the \(a\) in (3) after increasing \(C_1,T_\theta\).
This contradicts the rectangular estimate with \(L=3L_\theta\), proving (8).

<a id="exterior"></a>
## Testing an adaptive channel on a restored row

The following estimate is conditional on a fixed orthogonal projection \(Q\) on the channels at a set \(I\) of remaining sites.
Use the genuine row at a good site \(i\notin I\), independent of \(Q\), and put
\[
 T_0 a= Q\sum_{j=1}^g\sum_{l\in I}
                     \overline{(W_j)_{il}}\,(B_j^*a\otimes e_l).
\]
Good means that the row meets the [linear concentration estimate (6)](Yin_C_F0398_v1.md#proof) for every color and either orientation, with \(\eta_n\to0\).
Only \(o(n)\) rows are excluded.
We will use the following condition for \(b>0\).
For every unit \(a\) and every \(F\subset\operatorname{ran}Q\) of dimension at most \(q^2\), at least \(\beta n\) sites \(l\in I\) have
\[
               \max_j\|\pi_{F^\perp}Q(B_j^*a\otimes e_l)\|\ge b.          \tag{11}
\]
Given any \(p_0>0\), for \(n\) sufficiently large and \(u/b^q\) sufficiently small,
\[
                  \mathbb P\{s_{\min}(T_0)\le u\}\le p_0.                \tag{12}
\]
The constants may depend on \(\beta,p_0\) and the compact coefficient bounds.
No uniform positive lower bound on \(b\) is needed.

First, a vector-valued sum of the independent scalar entries with at least \(c n\) coefficients of norm at least \(b'\) in one color has small-ball probability at radius \(v b'\) at most \(C_c(\sqrt v+\eta_n)\) for \(0<v<1\).
Use [the Gaussian testing proof of (7)](Yin_C_F0398_v1.md#proof) with the given coefficient vectors in place of \(Qe_l\).
A standard complex Gaussian inner product has variance the squared coefficient norm.
The proof allows independent added terms, so also differences of copies.

Choose a fixed \(K_0\) so the event \(\|T_0\|>K_0\) has probability at most \(p_0/2\) by its bounded expected squared Hilbert--Schmidt norm.
On the remaining small singular event
\(\|\bigwedge^q T_0\|\le K_0^{q-1}u\).
Choose \(q\) disjoint sets of sites in \(I\), each of size \(\lfloor\beta n/(4q)\rfloor\), uniformly in succession and independently of the row.
Resample each set with an independent copy.
If the remaining small singular event has probability \(p\), then for any fixed sets the probability it holds at every vertex of the resulting box is at least \(p^{2^q}\) by successive Cauchy--Schwarz on the independent groups and Jensen on the rest.
Write \(T_j\), \(1\le j\le q\), for the difference maps supported by those groups before applying \(Q\), with \(Q\) included in each output.
The alternating difference of the top exterior power, evaluated at an orthonormal basis, is the sum
\[
           \sum_{\sigma\in\mathfrak S_q}
                      T_{\sigma(1)} e_1\wedge\cdots\wedge T_{\sigma(q)}e_q .
\]
Here the \(e_i\)'s are channel basis vectors.
Its norm on that event is at most \(2^q K_0^{q-1}u\).

For \(r=0,\ldots,q\) let \(H_r\) be the largest norm of the analogous mixed sum on \(r\) distinct basis inputs, with maps \(T_1,\ldots,T_r\), taking \(H_0=1\).
Expose the groups and their differences in that order.
Given the first \(r-1\), take a maximizing list and adjoin one more basis input.
Put \(F=\sum_{j<r}\operatorname{ran}T_j\).
Project the mixed sum on this list to the part of the exterior power with exactly one factor in \(F^\perp\).
After moving this factor to the last position, contract the other factors with a norm-one functional attaining \(H_{r-1}\) on the old sum.
The result is \(\pi_{F^\perp}T_r a\) for a vector \(a\) determined by the previous maps.
Its coordinate for the added input has modulus \(H_{r-1}\), including when \(r=1\).
The identification of this exterior component with \(\bigwedge^{r-1}F\otimes F^\perp\) is isometric, so \(H_r\) bounds the contracted norm.

When \(H_{r-1}>0\), at least \(3\beta n/4\) sites meeting (11) for \(a/\|a\|\) remain before the next random group.
By sampling without replacement, except with probability \(o(1)\) the group contains a fixed positive fraction of \(n\) such sites, for example by the variance bound for a hypergeometric count.
One color covers a fixed fraction of these.
The vector small-ball estimate gives
\[
                 \mathbb P\{H_r\le v b H_{r-1}\mid\text{past}\}
                              \le C_\beta(\sqrt v+\eta_n)+o(1).
\]
Take \(v>0\) sufficiently small and \(n\) sufficiently large to make the sum of these \(q\) bounds below \((p_0/2)^{2^q}\).
Then with failure at most this sum \(H_q>(vb)^q\).
Choosing \(2^q K_0^{q-1}u<(vb)^q\) forces \(p<p_0/2\), proving (12).

<a id="deletion"></a>
## Applying the estimate with both reflected edges still unexposed

Assume (1) fails at \(t\) with the stated \(k\).
Choose \(C\) large and then \(t_\theta\) large, so
\(t\ge C_1\log(eq n/d)+T_\theta\) for all \(d\ge k/2\), using failure of the first bound.
Failure of the second bound implies (8) for all subspaces of the right and left low singular spaces of dimension at least \(k/2\), using the corresponding side of the argument.

Select \(d_0=\lfloor10\log n\rfloor\) distinct good sites.
At each step restrict the original left low space to vectors vanishing on the previously selected sites.
Its dimension is still at least \(k/2\).
By the adjoint form of (8) there are at least \(\beta n/2\) good sites still available at which a unit vector in this restricted space has site norm at least \(c b_t\).
Indeed use any fixed unit test channel in (8) and the coefficient norm bound, taking a unit vector attaining the projection norm.
Select one such site \(i\).
Let \(I\) be the complement of the sites selected through this step, and \(Q\) the right singular projection of the principal matrix \(M_{I,I}\) up to \(e^{-t/2}\).

For every \(F\subset\operatorname{ran}Q\) of dimension at most \(q^2\), restrict the original right low space to vectors vanishing on all selected sites and perpendicular to \(F\), by zero extension.
The total dimension cost is at most \(qd_0+q^2\le k/2\) for all large \(n\).
Each unit vector in this restricted space is within \(e^{-t/2}\) of its projection by \(Q\), by the residual bound, and the projection still lies in \(F^\perp\).
For every channel \(a\), (8) on that space therefore implies (11) with \(b=b_t/2\).
Indeed each site norm in (8) is attained by pairing with such a unit vector, and the error after projection is at most \(C e^{-t/2}\).
All the detected sites lie in \(I\).

On the left, apply the restricted low vector to the columns in \(I\) and follow by \(Q\).
The earlier sites contribute zero and the principal term has norm at most \(e^{-t/2}\).
Since the selected site's vector has norm at least \(c b_t\), this gives
\[
                 s_{\min}(Q M_{i,I}^*)\le C e^{-t/2}/b_t .               \tag{13}
\]
The ratio of this bound to \(b^q\) tends to zero as \(t\to\infty\) by the choice of \(\gamma\).

For any fixed list restore sites in reverse order, exposing both directions of each edge at the same step.
Just before a restoration the projection \(Q\) is known, and the current edges to \(I\) are independent of all data exposed so far.
Thus (11) and (13) together have conditional probability at most \(p_0=\beta e^{-10}/4\), taking \(t_\theta,n\) sufficiently large.
The event (11) concerns \(Q\) alone and is measurable by compactness on the relevant unit spheres and Grassmannians, or by finite-dimensional real algebraic quantifier elimination at fixed size.
No subspace taken from the original low spaces is conditioned upon here.
As in [the scalar list count](Yin_C_F0398_v1.md#deletion), the expected number of lists passing both tests at each step is at most \((np_0)^{d_0}\).
Yet failure of (1) on the preceding input and rectangular events would give at least \((\beta n/2)^{d_0}\) such lists.
Markov's inequality gives an upper bound \(e^{-10d_0}\) on that failure apart from the exponentially small exceptions.
Summing over the dyadic levels through \(n^2\) proves (1).

For a finite collection of compact coefficient sets take the same \(\theta\) small enough for all of them.
The chosen \(S\) and \(U\) depend only on the physical data, the colors and \(\theta\).
All tests in (1) use Borel operations, with projection onto a span defined by the range projection of the sum of the generating projections.
For a Borel parameter family, Fubini and summability of the expected exceptional areas prove the last assertion.

## Current assessment

[Selected decision](#decision-channels-reviewed)

## Assessment history

### Decision channels-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T13:34 |
| status | open |
| reason | The candidate combines a uniform sparse test, a rectangular estimate on the remaining flat inputs and an exterior-power estimate for one restored site. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Compression alternative](#statement) | Uniform single-tuple probability, common physical subspace and integration over parameters. |
| argument | [Shared input estimates](#proof) | Complete proof through principal-site deletion. |
| support | [Rectangular estimate](#flat) | Bounded site vectors outside arbitrary exceptional sites and expansion after projection of the old columns. |
| support | [Gaussian comparison](#cross) | Matching real covariances, erasures, net entropy and parameter order. |
| support | [Visibility](#visibility) | Channel tests for all subspaces on both sides of a strict block. |
| support | [Exterior power](#exterior) | Adaptive restored channel and the mixed exterior product with independent groups. |
| support | [Deletion](#deletion) | Projection budgets, genuine reflected variables, counting and parameter measurability. |
| dependency | [Array hypotheses](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, centering, unit second moments, (L-off) and (D-trunc). |
| dependency | [Scalar row bounds](Yin_C_F0398_v1.md#proof) | Independent linear concentration and Gaussian testing. |
| dependency | [Scalar exceptional sites](Yin_C_F0398_v1.md#spread) | Symmetrization, hyperplane counts and simultaneous Gaussian witnesses. |
| dependency | [Scalar iteration](Yin_C_F0398_v1.md#compression) | From a tail recursion to a fixed physical compression. |
| dependency | [Principal lists](Yin_C_F0398_v1.md#deletion) | Reverse restoration and joint probability bound. |
| dependency | [Array comparison](Yin_C_F0397_v1.md#weak) | Fixed high singular count and exponential bounded-test concentration. |
| dependency | [Strict expansion](Yin_C_F0385_v12.md#low) | Dual dimension argument. |
| dependency | [Prior rectangular bound](Yin_C_F0385_v11.md#statement) | Scope of the fixed-law estimate being replaced. |
| dependency | [Covariance groups](Yin_C_F0385_v11.md#branches) | Selection by finitely many groups in the space of channel covariances. |
| dependency | [Finite convex representation](Yin_C_F0385_v10.md#tiers) | Reduction to at most one more than the real dimension of the covariance space. |
| dependency | [Scalar Gaussian limit](../audits/literature/Chi21/Yin_U001.md#lindeberg-array) | Convergence of real projections after variance normalization. |

### Decision channels-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T13:40 |
| status | proved |
| reason | The rectangular estimate treats the exceptional coordinates as arbitrary old columns, and the exterior product reduces the restored test to one predetermined direction at a time. Independent inspection verifies the estimates and their probability scope. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Compression alternative](#statement) | Uniform single-tuple probability, common physical subspace and integration over parameters. |
| argument | [Shared input estimates](#proof) | Complete proof through principal-site deletion. |
| support | [Rectangular estimate](#flat) | Bounded site vectors outside arbitrary exceptional sites and expansion after projection of the old columns. |
| support | [Gaussian comparison](#cross) | Matching real covariances, erasures, net entropy and parameter order. |
| support | [Visibility](#visibility) | Channel tests for all subspaces on both sides of a strict block. |
| support | [Exterior power](#exterior) | Adaptive restored channel and the mixed exterior product with independent groups. |
| support | [Deletion](#deletion) | Projection budgets, genuine reflected variables, counting and parameter measurability. |
| dependency | [Array hypotheses](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, centering, unit second moments, (L-off) and (D-trunc). |
| dependency | [Scalar row bounds](Yin_C_F0398_v1.md#proof) | Independent linear concentration and Gaussian testing. |
| dependency | [Scalar exceptional sites](Yin_C_F0398_v1.md#spread) | Symmetrization, hyperplane counts and simultaneous Gaussian witnesses. |
| dependency | [Scalar iteration](Yin_C_F0398_v1.md#compression) | From a tail recursion to a fixed physical compression. |
| dependency | [Principal lists](Yin_C_F0398_v1.md#deletion) | Reverse restoration and joint probability bound. |
| dependency | [Array comparison](Yin_C_F0397_v1.md#weak) | Fixed high singular count and exponential bounded-test concentration. |
| dependency | [Strict expansion](Yin_C_F0385_v12.md#low) | Dual dimension argument. |
| dependency | [Prior rectangular bound](Yin_C_F0385_v11.md#statement) | Scope of the fixed-law estimate being replaced. |
| dependency | [Covariance groups](Yin_C_F0385_v11.md#branches) | Selection by finitely many groups in the space of channel covariances. |
| dependency | [Finite convex representation](Yin_C_F0385_v10.md#tiers) | Reduction to at most one more than the real dimension of the covariance space. |
| dependency | [Scalar Gaussian limit](../audits/literature/Chi21/Yin_U001.md#lindeberg-array) | Convergence of real projections after variance normalization. |
| review | [Independent review](../audits/reviews/Yin_R_F0403_v1.md#finding) | Full proof including the true real covariance, simultaneous sparse witnesses, parameter order and the two-sided deletion budgets. |

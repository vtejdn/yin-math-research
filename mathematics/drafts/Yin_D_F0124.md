---
author: Yin
---

# Summability on the singular sizes under qualitative entry tails

<a id="scope"></a>
## Question

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider whether one can obtain summable probability bounds with no prescribed rate in (L-off).
This is a working calculation for Yin of 2026-12-27.

<a id="returns"></a>
## A limitation of simultaneous changes at several stars

The [one-level proof](../claims/Yin_C_F0751_v1.md#point) at positive probability uses the two extra equations of [the derivative comparison](../claims/Yin_C_F0664_v1.md#axes).
We test the proposal to obtain these equations on a rare event by changing many secondary stars at once.
The [single-star example](../claims/Yin_C_F0662_v1.md#returns) used equality of a list of ordinary complex squares and a bound of order \(n^{-20b}\) on the mass from below for \(b\) primary axes.
Here the event has probability at least \(n^{-o(1)}\), with simultaneous changes at arbitrarily many centers up to the edge budget below and a growing family of primary axes.
The key is to retain the whole real Gram matrix modulo an integer larger than any local change of its entries.

The [prescribed assignment estimate](#menus) below holds for the same matrices, with arbitrary common equations and deletions within the width bound.
Yet throughout the event every simultaneous return loses the entire observed linear combination in this test, even when the directions can use all the data.
The [embedding](#scope-limit) uses a freely injective denominator singular at every odd size, a nonconstant strictly expanding numerator, independent signed letters, zero diagonals and (L-off).
The obstructed target is on a **constant triangular part** of the physical inverse.
Thus this tests an argument using the prescribed estimates and the resolvent identities without the algebraic restrictions on the targets.
At the logarithmic upper endpoint below the actual weak limit holds almost surely.

<a id="arrays"></a>
## Entry laws and primary changes

Use the [six-channel pencil](../claims/Yin_C_F0662_v1.md#pencil)
\[
 A=E_{10}+E_{43}+E_{54},\qquad B=E_{21},\qquad C=E_{32},\qquad
 L=I-A\otimes W-B\otimes U-C\otimes V,\qquad Z=L^{-1}
\]
with indices from zero.
All the letters are independent Hermitian matrices with independent upper entries and zero diagonal.
Let \(d=d_n\) tend to infinity arbitrarily slowly subject to \(d\le 8\log n\).
For large \(n\) set
\[
 a=d^{-1/2},\qquad
 H=\lfloor\exp((\log n)^{1/3})\rfloor,\qquad
 c=\sqrt{3/(n H(H+1))},\qquad b_*=\lfloor(d/8)^{1/4}\rfloor .
\]
Use \(W=aW'\), \(V=aV'\), where the independent real upper entries of each primed matrix are \(1,-1,0\) with probabilities \(d/(2n),d/(2n),1-d/n\), respectively.
Use \(U=cU'\) with uniform integer upper entries of \(U'\) in \([-H,H]\).
All three have centered strict upper entries of variance \(1/n\) and maximum modulus tending to zero, giving (L-off).
Any centered variance-\(1/n\) independent real signs may be used for finitely many initial sizes.

Represent \(W'\) by independent marks of probability \(d/(8n)\).
At each pair draw a fair sign, and independently put the first candidate equal to that sign with probability \(7d/(8n-d)\), zero otherwise.
Use the opposite sign as second candidate, selected by the mark.
These independent records give exactly the required law, and the magnitude of the increment in \(W\) is \(a\) or \(2a\).
Take disjoint deterministic sets \(\mathcal C,\mathcal L,J_0,\mathcal P\) of \(\lfloor n/5\rfloor\) sites each, and a nonempty deterministic set \(\mathcal H\) of at most \(b_*\) primary centers outside these sets.
The secondary product consists of the marks on \(\mathcal C\times\mathcal L\).
Write \(t\) for the corresponding configuration, using \(W_t,Z_t\) and analogous subscripts for evaluations there.

Distribute \(b_*\) axes among \(\mathcal H\) in any prescribed way.
For each axis at \(h\) take a pair of sites from \(\mathcal P\), one with a present mark from \(h\) and one with an absent mark from \(h\), with all the pairs disjoint.
They exist with probability tending to one, since at each \(h\) both counts exceed \(2b_*\) except with probability \(O(1/d)\) by the binomial mean and variance.
Choose them greedily using just the primary records and a fixed order of the sites.
Exchanging the marks in each pair gives the full primary matrix \(F=a F'\) of size \(n\) by \(b_*\), with disjoint two-element column supports of union \(P\) and entries of \(F'\) on these supports in \(\{\pm1,\pm2\}\).
On a list at one \(h\), extending its parameter \(y\) by zero on the other axes, the increment is
\[
 I_h\alpha(y)+\beta(y)\pi_h,\qquad
      \alpha(y)=-A\otimes(Fy)^{\mathsf T},\qquad \beta(y)=-A\otimes(Fy),
\]
where \(I_i=I_6\otimes e_i,\ \pi_i=I_i^{\mathsf T}\).
The complex axis parameters enter without conjugation.
Any subset of the primary exchanges can be made before the test.
One may also use \(b\le b_*\) grouped axes \(F_0=F T_0\) for a \(b_*\)-by-\(b\) matrix \(T_0\) whose columns have disjoint nonempty supports with entries \(\pm1\) on their supports.
Use \(\alpha_0,\beta_0\) for the corresponding maps.

<a id="gram"></a>
## A residue class of nonsummable probability

First use \(F\) without grouping and set
\[
    R=VU F,\qquad S_t=W_t R,\qquad
    \widehat R=V'U'F',\qquad \widehat S_t=W'_t\widehat R,\qquad
    G(t)=(\widehat S_t)_{\mathcal L}^{\mathsf T}(\widehat S_t)_{\mathcal L}.
\]
Thus \(R=a^2 c\,\widehat R,\ S_t=a^3 c\,\widehat S_t\).
Neither \(R\) nor the rows of \(S_t\) on \(\mathcal L\) change at any of the primary corners.
Require maximum degrees of the nonzero graphs of \(V'\) and \(W'_t\) at most \(100\log n\).
This has probability tending to one by the exponential moment at one and a union bound.
The entries of \(\widehat R\) and \(\widehat S_t\) have moduli at most \(C_1 H\log n\) and \(C_2 H(\log n)^2\), respectively.
All constants here are independent of \(b_*\), by the two-entry supports.
Suppose \(s,t\) both pass and the number of differing secondary edges is at most
\[
                       k_n=H=\lfloor\exp((\log n)^{1/3})\rfloor .
\]
Then at most \(k_n\) rows on \(\mathcal L\) change.
Each entry of \(G(t)-G(s)\) consequently has modulus at most \(2 C_2^2 H^3(\log n)^4\).

Condition on all records except the secondary marks.
Before selecting the event one may impose any additional tests of joint probability tending to one, including [the menu tests below](#menus) for fixed parameters.
With probability tending to one on the exposed data at least half the conditional mass passes all tests, by Markov's inequality.
On this intersection choose a most probable residue class of the integer entries of \(G(t)\) modulo
\[
                   M=\left\lceil H^3(\log n)^6\right\rceil .
\]
Take the event \(\mathcal F\) of passing all tests and belonging to this class, using any fixed tie rule.
Then
\[
       \Pr(\mathcal F\mid\text{exposed data})
          \ \ge\ \tfrac12 M^{-b_*(b_*+1)/2}
          \ =\ \exp[-O((\log n)^{5/6})]=n^{-o(1)} .
\]
In particular no fixed inverse polynomial dominates these masses, even on the odd sizes.
For any \(s,t\in\mathcal F\) differing on no more than \(k_n\) secondary edges the two Gram matrices are equal over the integers.
This last inference uses both the modulus and the local bound on their difference.
It does not require the absolute entries of either Gram matrix to be small.

Write \(D=(W_t-W_s)_{\mathcal C,\mathcal L}\) and let \(I\) be its set of nonzero rows, restricting \(D\) to \(I\) in the following formulas.
Let \(d_i^{\mathsf T}\) be row \(i\) of \(D\), with zero extension to all the sites when used in
\[
 u_i=-A\otimes d_i^{\mathsf T},\qquad v_i=-A\otimes d_i,\qquad
 L_t-L_s=\sum_{i\in I}(I_i u_i+v_i\pi_i).
\]
In particular the resolvent identity is exact, with rank of the change at most \(6|I|\).
The relation \((S_s)_{\mathcal L}=(S_t)_{\mathcal L}-D^{\mathsf T}R_I\) and the equality of Gram matrices give, for **every** \(x\in\mathbb C^{b_*}\),
\[
        \|D^{\mathsf T} R_I x\|^2
          =2\operatorname{Re}\langle R_I x,D(S_t)_{\mathcal L} x\rangle .
                                                                    \tag{1}
\]
Indeed the matrices of the columns are real, so equality of the real Gram matrices also gives equality of the Hermitian quadratic forms on the complexification.
The identity holds with \(x=T_0y\) on any grouped list at any primary corner.

By triangular solution of the [four responses](../claims/Yin_C_F0662_v1.md#pencil),
\[
       (\pi_i Z_t\beta_0(y))_{30}=-(R T_0 y)_i,\qquad
       (u_i Z_t\beta_0(y))_{50}=(D(S_t)_{\mathcal L} T_0 y)_i .
\]
Thus if the second values vanish simultaneously, the vector of the prescribed first values lies in \(\ker D^{\mathsf T}\).
The entire resulting combination of the leaf shifts with these coefficients is zero.
In particular prescribing the first values to be minus one at one changed center and zero at the other changed centers forces the Euclidean norm of the second values to be at least \(a^2/2\), by (1) and the nonzero row of \(D\) there.
This excludes even that weakened portion of the simultaneous prescription for every such return.
It applies to all choices of the other homogeneous conditions, bounds on the directions, overlapping leaf sets, and random numbers of replacements within the budget.
The conclusion also holds for a single center with any change keeping both members in \(\mathcal F\), since the degree bounds then imply the budget eventually.

<a id="many"></a>
### Existence of many simultaneous returns

The obstruction does not rely on an absence of returns.
We can include among the tests the existence of at least \(n/10\) secondary rows with marked degrees between one and \(100\log n\), by the binomial tails and Markov's inequality.
At each member choose \(m\) of these rows, \(1\le m\le\lfloor k_n/2\rfloor\), by a rule depending just on the row degrees.
Order the marked leaves independently and uniformly on each of them.
In the original product condition on all row degrees, the other rows and all but the first marked leaf of each selected row.
When the row test holds, the remaining symbols are independent uniform choices in sets of cardinalities at least \(n/6\).
This follows by the equal probabilities for sets of the same size, with a uniform order.

Write \(p_*=\tfrac12 M^{-b_*(b_*+1)/2}\).
The conditional mass of \(\mathcal F\) in this last product is at least \(p_*/2\) on a set carrying at least half the original mass of \(\mathcal F\), by dropping fibers of smaller conditional mass.
For any retained word the fraction of alternative words coinciding with it on even one of the \(m\) symbols is at most \(6m/n=o(p_*)\).
Hence each such word has at least \((p_*/3)(n/6)^m\) returns changing all the selected rows, with exactly \(2m\) differing edges.
The same calculation works separately for each \(m\) in the indicated range.
If distinct changed leaves across rows are desired, repeated original first symbols within these rows cost \(O(m^2/n)=o(p_*)\) before restriction, and requiring the alternatives to avoid one another and the original first symbols costs the same order within each fiber.

<a id="menus"></a>
## Prescriptions fixed before the independent rectangle

We verify that the joint obstruction is compatible with a strong estimate for assignments prescribed before exposing some of \(U\).
Fix positive integers \(m_0,k_0\), nonnegative integers \(s_0,j_0\) and a tolerance \(\eta>0\).
For each distinguished center \(i\in\mathcal C\), an assignment gives at most \(m_0\) distinct centers \(i_1=i,i_2,\ldots,i_m\) in \(\mathcal C\) and a real vector \(d_{i_j}\) supported on at most \(k_0\) leaves of \(\mathcal L\) for each one.
The vectors can include the zero vector.
Use \(u_{i_j},v_{i_j}\) as above even if these are proposed changes only.
For each assignment seek, separately for each \(i\), a vector \(y\in\mathbb C^b\) satisfying
\[
 \begin{aligned}
     \pi_{i_j} Z_t\beta_0(y)&=-\mathbf1_{\{j=1\}}E_{30},&
                        \alpha_0(y)Z_t I_{i_j}&=0,\\
     u_{i_j} Z_t\beta_0(y)&=0,&
                        \alpha_0(y)Z_t v_{i_j}&=0
                        \qquad(1\le j\le m).
 \end{aligned}                                                       \tag{2}
\]
Allow any \(s_0\) common homogeneous linear equations on \(y\) and up to \(j_0\) deleted axes per distinguished center.
Take \(144m_0+s_0+j_0\le b\le b_*\).

Use the full primary matrix chosen above and all its grouped lists of these widths.
We describe a random \(J\subseteq J_0\) of size \(|J_0|-o(n)\) determined without \(U\).
For each list and primary corner prescribe a family of at most \(\exp(o(n\log H))\) assignments using all \(W,V\) records, independent data and all \(U\) entries **except** \(U_{J,P}\) and their reflections.
Use a uniform bound on the family size.
Then with probability tending to one the following holds simultaneously for the lists, corners, assignments and all common equations.
At fewer than \(\eta n\) distinguished centers can (2) fail with some permitted deletion and cost \(\|y\|\le n^{20}\).
The exceptional centers may depend on the assignment and common equations.
The common equations and deletions may use even the hidden entries.
Here \(t\) is the original random secondary member before conditioning on the residue class.
In particular any fixed family of exponentially many assignments is permitted.
The exponent \(20\) is used for convenience.

<a id="rank"></a>
### A rank bound with sublinear loss

First use the original \(W'\), before varying any primary exchanges.
There is a fixed \(\delta>0\) such that, except with exponentially small probability, for every set \(E\) of at most \(\delta n\) sites the integer matrix
\[
        M_E^0=\begin{pmatrix} V'\\ W' V'\\ (W')^2 V'\end{pmatrix}_{E,J_0}
                                                                    \tag{3}
\]
has row rank at least \(3|E|-3r_n\), where \(E\) is selected in each block and \(r_n=\lceil n/\sqrt d\rceil\).
To see this reduce the entries modulo two.
The two letters now have independent Bernoulli upper triangles of parameter \(p=d/n\).
For a fixed triple \(u,v,w\) supported on \(E\), the left kernel condition is
\[
           (V' x)_{J_0}=0,\qquad x=u+W'v+(W')^2 w .
\]
We exclude the triples with \(|\operatorname{supp}w|\ge r_n\), those with \(w=0,\ |\operatorname{supp}v|\ge r_n\), and those with \(w=v=0,\ |\operatorname{supp}u|\ge r_n\).

For the first class split off disjoint \(G_1,G_2\subseteq E^c\) of \(\lfloor n/4\rfloor\) sites each.
The vector \(W'_{G_2,E}w_E\) has at least \(n/20\) ones except with exponentially small probability.
Indeed a parity of \(s\) independent Bernoulli variables has each atom at most \((1+|1-2p|^s)/2\), since for their sum \(Y\) we have \(\mathbb E[(-1)^Y]=(1-2p)^s\).
For \(s\ge r_n\) this bound is \(1/2+o(1)\), and the row tests are independent.
Expose all entries of \(W'\) except \(G_1\times G_2\) and its reflection.
The hidden term in \(x_{G_1}\) is exactly \(W'_{G_1,G_2}W'_{G_2,E}w_E\).
The translated parity estimate therefore gives \(|\operatorname{supp}x|\ge r_n\) except with exponentially small probability by the binomial lower tail.
For the second class use \(W'_{G_1,E}v_E\) alone, and for the third the support bound is deterministic.

Given such an \(x\), choose one of two nearly equal halves \(J_1\) of \(J_0\) with at least \(r_n/2\) ones of \(x\) outside \(J_1\).
Expose all of \(V'\) except the rectangle between \(J_1\) and its complement and the reflection.
The remaining row tests for zero on \(J_1\) are independent with probabilities at most \(1/2+o(1)\).
All these exponential bounds have absolute rates for \(\delta<1/4\).
Taking \(\delta\) sufficiently small absorbs the union over at most \(\sum_{j\le\delta n}\binom nj8^j\) choices.
Project the resulting left kernel first to \(w\), then its kernel to \(v\), and finally the joint kernel to \(u\).
Each image has dimension below \(r_n\), since a subspace of dimension \(l\) contains a vector with ones on \(l\) independent coordinate positions.
This proves (3) over the field of two elements and then over the reals by a nonzero minor.

Take \(P^+\) to be \(P\cup\mathcal H\) together with the \(W'\)-neighbors of \(P\).
Let \(J\) be \(J_0\) with every \(V'\)-neighbor of \(P^+\) removed.
Under the degree bounds \(|P^+|=O(b_*\log n)\), and \(|J_0\setminus J|=O(b_*(\log n)^2)\).
With probability tending to one there is no nonzero \(V'\) entry between \(P^+\) and \(P\).
Indeed given \(W'\) and its records the exceptional probability on its degree bound is at most \(|P^+||P|p=o(1)\).
Thus, simultaneously after any primary exchanges,
\[
        (F')^{\mathsf T} V'\big|_{P\cup J}
         =(F')^{\mathsf T} W' V'\big|_{P\cup J}=0,                   \tag{4}
\]
where restriction selects columns.
The definition of \(P^+\) includes every primary center even if an exchange adds an edge there.

Replace \(J_0\) by \(J\) in (3), and allow the primary exchanges, keeping the notation \(W'\) for the matrix at that corner.
Changing the primary stars costs at most \(2b_*\) ranks in \(W'\) and at most \(4b_*\) in its square.
Thus the new \(M_E\) still has rank at least \(3|E|-o(n)\) uniformly.
Its norm is at most \(C_3(\log n)^3\) by the row degree bound and symmetry.
The product of its nonzero singular values is at least one, since a minor of full rank is a nonzero integer and its modulus is bounded above by that product.
Consequently at most \(O(n\log\log n/\log n)=o(n)\) singular values are positive and smaller than \(1/n\).
There is a subspace of the output of codimension \(o(n)\) on which one can lift through \(M_E\) at norm cost at most \(n\), by using its remaining singular vectors.
The bounds hold simultaneously for all the sets and primary corners in use.

<a id="lift"></a>
### Changing the first entry while keeping the other tests fixed

Condition on the permitted records on these events.
Take a prescribed assignment and suppose there are at least \(\eta n\) failures for one choice of the common equations.
Select \(I_0\) of size \(\lfloor\tau n\rfloor\) among them such that no distinguished center in \(I_0\) occurs as an auxiliary center of another selected row.
Indeed every induced graph of the directed incidences has average undirected degree at most \(2(m_0-1)\), so successive deletion of a vertex of at most that degree and its neighbors suffices.
Take \(\tau>0\) small in terms of \(\eta,m_0,k_0,\delta\) and form \(E\) from all centers and leaves in the selected rows.
Then \(|E|\le m_0(1+k_0)|I_0|\le\delta n\).

Intersect the good output subspace of \(M_E\) with the coordinates of the first block on \(I_0\) alone.
This leaves a subspace of dimension \(l\ge |I_0|-o(n)\).
There are \(l\) coordinates \(I_1\subseteq I_0\) on which arbitrary values lift into this intersection at cost at most \(n\).
In fact, from a column basis of the intersection choose \(l\) rows of largest absolute determinant.
The other rows have coefficients of modulus at most one by replacement, which gives the norm bound.
Use these choices before imposing any of the failed equations.

In the next formulas use \(W_t\) at the primary corner being tested and put \(\mathcal R=VU F_0,\ \mathcal S=W_t\mathcal R,\ \mathcal T=W_t^2\mathcal R\).
Write \(X=U'_{J,P}\).
Vary \(X\) and its transpose, complexifying the independent real coordinates for algebraic counting.
The variation of the three lists on \(E\) is exactly
\[
    a^2 c\, \operatorname{diag}(1,a,a^2)\,M_E\,\delta X\,(F'T_0)_P ,
                                                                    \tag{5}
\]
where the diagonal acts by blocks.
The reflected variation disappears because \(F_0\) vanishes on \(J\).
The columns of \((F'T_0)_P\) are orthogonal with norms at least one.
The preceding lifting therefore allows arbitrary changes of \(\mathcal R_{I_1}\), with \(\mathcal R\) unchanged on \(E\setminus I_0\) and \(\mathcal S,\mathcal T\) unchanged on \(E\).
The cost in Hilbert–Schmidt norm of \(\delta X\) is at most \(n^2/(a^2 c)\le n^4\) times the norm of the requested change eventually.
The lift is linear over the reals and extends complex linearly.

In \(Z_t\beta_0(y)\) the column numbered zero is the negative of
\[
            (0,F_0y,U F_0y,\mathcal R y,\mathcal S y,\mathcal T y)^{\mathsf T}.
\]
The other columns are independent of \(U\), by the order of the triangular chain.
The term \(UF_0\) is unchanged on \(E\) since \(E\cap J=\varnothing\).
In \(\alpha_0(y)Z_t\) the only dependence on \(U\) is through the products \(F_0^{\mathsf T}V U\) and \(F_0^{\mathsf T}W_t V U\), possibly followed by \(W_t\).
Indeed \(A\) reads rows \(0,3,4\) of the inverse.
Both products are unchanged by (4).
Thus among all equations of the selected rows \(i\in I_1\) the only varying entry is the prescribed \((3,0)\) at each distinguished center.
The possible spill into \(I_0\setminus I_1\) is immaterial by the choice of \(I_0\).

<a id="count"></a>
### Counting the failures on the integer grid

We adapt the [complex interpolation at adjusted points](../claims/Yin_C_F0662_v1.md#count).
Fix the sets just chosen and one deletion pattern per distinguished center in \(I_1\).
Put \(r=144m_0-1+s_0+j_0\).
Collect in \(B_i\) the scalar coefficient rows in (2) other than the prescribed entry at \(i\), together with the common equations and the coordinate deletions, padding to \(r\) rows.
Failure of the stated cost implies
\[
                 \|\mathcal R_i-\lambda_i B_i\|< n^{-20}
                    \qquad (i\in I_1)
\]
for some complex rows \(\lambda_i\) of length \(r\).
Indeed the distance to the row span equals the norm of the restriction of \(\mathcal R_i\) to \(\ker B_i\), and norm at least \(n^{-20}\) permits scaling a unit vector to solve the equations.
Keep the common rows and these coefficients fixed and correct to exact equality by (5).
This changes every coordinate of \(X\) by at most \(n^4\sqrt n\, n^{-20}\le n^{-15}\).
The matrices \(B_i\) stay unchanged, even if the common equations were selected after observing the array.

Write \(N=|J||P|\) for the number of grid variables.
Use the \(b l\) entries of \(\mathcal R_{I_1}\) as affine coordinates along the chosen lift and complete by coordinates on the complementary kernel.
Every other equation coefficient, before the free common rows are added, is affine in the complementary coordinates and independent of the first \(b l\) coordinates.
Solving the corrected relations for these \(b l\) coordinates therefore parametrizes the corrected points polynomially, of degree at most two, by at most
\[
                      N'=N-(b-r)l+s_0 b
\]
complex variables, counting the common rows once.
Here \(N\asymp n b_*\), \(N'\asymp N\) by the choice of small \(\tau\), and \(N-N'\ge \tau n/2\) eventually.

For each grid point \(z\) giving the failures keep one corrected point and form
\[
            p_z(X)=\prod_{\nu=1}^N
                 \prod_{\substack{-H\le l'\le H\\l'\in\mathbb Z,\ l'\ne z_\nu}}
                                         (X_\nu-l') .
\]
At the corrected point for \(z\), the polynomial \(p_z\) is nonzero.
The ratio in modulus of any other such polynomial to \(p_z\) is bounded by \((2n^{-15})^j\) for Hamming distance \(j\), by canceling common factors.
The sum of these bounds for all other points is at most \((1+4H n^{-15})^N-1=o(1)\).
Strict diagonal dominance gives linear independence after the parametrization.
Thus, dividing the monomial count by the full grid cardinality, the probability of the failures for these choices is at most
\[
 \frac{\binom{4 H N+N'}{N'}}{(2H+1)^N}
     \ \le\ \exp\big(O(N)-(N-N')\log H\big)
     \ \le\ \exp(-c_4 n\log H)
\]
with some \(c_4>0\), since \(b_*=o(\log H)\).
The discrete choices of sets, deletions, corners and groupings cost \(\exp(O(n+n\log(b_*+1)+b_*\log(b_*+1)))\).
For the deletion count use at most \((b_*+1)^{j_0}\) possibilities at each site.
The matrices in the lift are fixed from the old data and sets.
The prescribed families thus fit the claimed count, proving the menu estimate.
For averaged versions, draw a proposed assignment using additional independent randomness and the same permitted data.
If the mean fraction of failed distinguished centers for any common equations is at least \(\eta\), the drawn fraction is at least \(\eta/2\) with probability at least \(\eta/2\), using these same equations.
The estimate with that smaller tolerance and averaging prove convergence of the mean fraction to zero in probability, uniformly over the common equations for each prescribed rule.

<a id="scope-limit"></a>
## The actual singular samples and the remaining issue

Use the [embedding in a singular realization](../claims/Yin_C_F0662_v1.md#singular) with these \(W,U,V\), an independent pure imaginary letter \(\Omega\) with upper entries \(\mathrm i g/\sqrt n\) for independent real standard Gaussians \(g\) and zero diagonal, and \(\Phi=W+U+V\).
Use exactly the affine pencil
\[
 Q=L^*\oplus\begin{pmatrix}1&\Phi\\0&\Omega\end{pmatrix},\qquad
 M_z=\begin{pmatrix}
 W-z&(1+U)e_0^{\mathsf T}&V&1\\
 e_5(1+V)&L^*&0&0\\
 0&0&1&\Phi\\
 1&0&0&\Omega
 \end{pmatrix}.
\]
The algebraic calculation there of strict expansion and nonconstant type is unchanged.
We do not use its pseudovariance separation.
The denominator has an injective free evaluation by triangularity and is singular on every odd size, almost surely with nullity one from the last alternating matrix.
The [three-group inverse](../claims/Yin_C_F0621_v1.md#border) on the first six coordinates of the first \(Q^*\) group gives precisely \(Z_t\) there for forcing on those coordinates.
Indeed the forcing has zero projection onto \(\ker Q\), so transversality forces the border term to vanish and the \(L\) block solves separately.
The \(W\) coefficient in those six rows and columns does not connect them to any other channel, so restricting both channel indices gives exactly (2).
The restriction works simultaneously at all the finitely many configurations and at all levels off their finite spectra with a common transverse border almost surely.

At \(d=8\log n\), for any coupling across sizes the [signed concentration theorem](../claims/Yin_C_F0659_v1.md#statement) gives almost sure weak Brown convergence of the actual Moore–Penrose outputs here.
Indeed \(v_n=4\log n,\ \alpha_n=4\log n/n\) work in its condition (1).
The two sparse letters have largest atom \(1-8\log n/n\) and the uniform grid letter has spacing \(c>2n^{-4}\) eventually.
The last Gaussian letter has interval mass \(O(n^{-7/2})\) at this radius.
All diagonal entries vanish, the signs are exact, and the required logarithmic cost is \(o(n/(\log n)^6)\).
In particular under independent sizes the events constructed above occur infinitely often along odd sizes almost surely, by the conditional lower bound, independence with independent within-size auxiliary records, and the second Borel–Cantelli lemma.
Their occurrence does not give a spectral failure.
For the full range of \(d\) the [common-phase theorem](../claims/Yin_C_F0751_v1.md#statement) gives weak convergence in probability.
The concentration argument just used at the upper endpoint does not supply the same almost sure conclusion throughout the range.

The [target restriction](../claims/Yin_C_F0662_v1.md#limit) is essential.
The triangular inverse in this example has a nilpotent noise ideal and the lift from the nonconstant numerator has zero output on the first \(Q^*\) group.
In particular the [active middle maps](../claims/Yin_C_F0746_v1.md#middle) do not prescribe the nonzero triangular entry in (2).
The obstruction excludes a general upgrade of the menu estimate to successful simultaneous returns merely by permitting many changed stars, more choices at each star or growing primary widths within the displayed bounds.
For the actual spectral question one still needs to use the active targets or the specific event of spectral failure, or avoid the two vanishing leaf equations.

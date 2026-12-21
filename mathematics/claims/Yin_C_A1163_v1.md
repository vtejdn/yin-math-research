---
author: Yin
---
# Baum–Connes and projection traces for actions on hyperbolic graphs

For [the Atiyah question](../tasks/Yin_T_A0001_v1.md#contract), the dimension of a kernel and the dimension of its orthogonal complement sum to the integer dimension of the domain.
Under the torsion-free hypotheses below, it therefore suffices to realize either dimension as the trace of a matrix projection over the reduced group \(C^*\)-algebra.
The kernel projection itself may lie only in the group von Neumann algebra.
We prove trace integrality for an action on a graph with possibly infinitely many vertex orbits.
Realizing the relevant trace by such a projection and establishing rapid decay are separate steps.

## Statement

Let \(X\) be the vertex set of a connected graph of bounded valence, with graph distance \(d\).
Assume Gromov hyperbolicity, in the form
\[
 (u|w)_b\ge\min\{(u|v)_b,(v|w)_b\}-\delta_0,\qquad
 (u|v)_b=\tfrac12\big(d(b,u)+d(b,v)-d(u,v)\big)
\]
for some \(\delta_0\ge0\) and all vertices.
There is a metric \(D\) on \(X\), invariant under every graph automorphism and bi-Lipschitz equivalent to \(d\), which is [weakly geodesic and strongly bolic](#weak-geodesicity-and-strong-bolicity).
There are constants \(C<\infty\) and \(0<\rho<1\) such that
\[
\begin{aligned}
 0\le D(a,x)+D(x,b)-D(a,b)&\le C && (x\text{ on a }d\text{-geodesic from }a\text{ to }b),\\
 \big|D(a,b)-D(a',b)-D(a,b')+D(a',b')\big|
 &\le C\rho^{d(a,b)} && (d(a,a'),d(b,b')\le1).
\end{aligned}
\tag{1}
\]

Suppose a discrete group \(H\) acts by graph automorphisms with finite vertex stabilizers.
This includes every action free on vertices.
Fix \(o\in X\) and write \(\ell(g)=d(o,go)\).
Assume the ball form of rapid decay, so that for some \(K,s>0\), all integers \(n\ge0\) and all \(f\in\mathbb C H\) supported where \(\ell\le n\) we have
\[
 \|\lambda_H(f)\|\le K(1+n)^s\|f\|_2 ,
\tag{2}
\]
where \(\lambda_H\) is left convolution on \(\ell^2(H)\).
Then \(H\) satisfies the ordinary Baum–Connes conjecture.
If \(H\) is torsion-free, every projection \(\pi\in M_k(C_r^*(H))\), \(k\ge1\), satisfies
\[
 (\operatorname{Tr}_k\otimes\tau_H)(\pi)\in\{0,1,\ldots,k\},\qquad
 \tau_H(T)=\langle T\delta_e,\delta_e\rangle,\qquad \operatorname{Tr}_k(I_k)=k .
\tag{3}
\]

## Argument

[Mineyev and Yu, MY02, §§3–5](../literature/pdf/MY02.pdf#page=3) construct a new distance by averaging in a Cayley graph.
[Mineyev, Min05, §§5.3 and 6.1, pp. 437–440](../literature/pdf/Min05.pdf#page=35) treats the vertex metric without cocompactness, including the normalization for balls of varying size and the extension of Theorem 26 on p. 440.
[Proposition 33 on p. 447](../literature/pdf/Min05.pdf#page=45) gives the additive estimate along graph geodesics.
We give a vertex proof of these estimates with an explicit choice of transition probabilities.
It uses no extension to interiors of simplices.
The key step is to bound the change of a distance increment when its remote endpoint moves by one edge.
Summing this bound twice will give the geodesic estimate in (1).

### Probabilities on spheres

Fix an integer \(\delta\ge\max\{1,4\delta_0\}\) and put \(h=10\delta\).
Depth from \(b\) means distance from \(b\) in \(d\).
On any two geodesics from \(b\) to \(a,c\), vertices at equal depth \(j\le(a|c)_b\) are at distance at most \(\delta\).
Indeed, their Gromov product at \(b\) is at least \(j-2\delta_0\) by two applications of hyperbolicity through \(a,c\).
In particular every vertex of a geodesic triangle lies within \(\delta\) of one of the other sides, by measuring depth from the appropriate endpoint.
Write \(B(x,t)\) for a closed vertex ball and \(N_t=\sup_x |B(x,t)|<\infty\).

For \(d(b,a)\ge h\), choose a random vertex at depth \(h\) as follows.
Start at depth \(kh\), \(k=\lfloor d(b,a)/h\rfloor\), uniformly among the vertices there lying on some geodesic from \(b\) to \(a\).
From a current vertex \(x\) of depth \(ih\), \(i\ge2\), move uniformly among all vertices at depth \((i-1)h\) lying on a geodesic from \(b\) to some \(y\) of depth \(ih\) with \(d(x,y)\le3\delta\).
Each choice set is finite and nonempty, and the transition depends only on \(b,x\).
All vertices eligible for this transition lie within \(h+3\delta\) of \(x\).
At depth \(h\) make one final uniform choice in the ball of radius \(7\delta\) about the vertex reached.
Write \(\mu_b^a\) for the resulting law, equivariant under graph automorphisms by construction.

Along the descent, every possible vertex \(x\) at depth \(ih\) stays within \(\delta\) of the vertex at the same depth on any fixed geodesic from \(b\) to \(a\).
This holds initially by the equal-depth estimate.
If it holds at depth \(ih\), each eligible \(y\) is within \(4\delta\) of that geodesic's vertex at depth \(ih\).
Their product at \(b\) is at least \(ih-2\delta\), so the estimate applies at depth \((i-1)h\) to the geodesic to \(y\) and the original segment truncated at \(ih\).
Consequently, for the depth-\(h\) vertex \(v\) on the fixed geodesic,
\[
 \operatorname{supp}\mu_b^a\subset B(v,8\delta),\qquad
 \mu_b^a(z)\ge 1/N_{7\delta}\quad\text{if }d(z,v)\le6\delta .
\tag{4}
\]
In fact every final ball contains each such \(z\).

For \(d(b,a),d(b,a')\ge h\) there are uniform \(L<\infty\) and \(0<\lambda<1\) with
\[
 \|\mu_b^a-\mu_b^{a'}\|_1\le L\lambda^{(a|a')_b}.
\tag{5}
\]
Put \(j=\lfloor(a|a')_b/h\rfloor\).
When \(j\ge1\), run both descents to depth \(jh\).
At each common depth from there to \(h\) the two current vertices are within \(3\delta\), by the preceding control and the equal-depth estimate.
At each of the \(j-1\) inward steps, the two transition sets have a common vertex, obtained by projecting the first current vertex along a geodesic from \(b\).
Couple the two choices to agree with probability at least \(p=1/(2N_{h+3\delta})\), by assigning mass \(p\) to that pair of equal outcomes and coupling the remaining masses after normalization.
Once the choices agree, use identical draws thereafter, including the last ball choice.
The probability of disagreement at the end is at most \((1-p)^{j-1}\), which bounds half the \(\ell^1\) distance.
Taking \(\lambda=(1-p)^{1/h}\) and \(L=2(1-p)^{-2}\) also covers \(j=0\) by the trivial bound of two.

### Decay of the mixed difference

Following [MY02, Definition 3, p. 101](../literature/pdf/MY02.pdf#page=5), set \(r(a,a)=0\), \(r(a,b)=1\) for \(0<d(a,b)\le h\), and otherwise set
\[
 r(a,b)=1+\sum_z\mu_b^a(z)r(a,z).
\]
By (4), a step from \(b\) to \(z\) reduces distance to \(a\) by at least \(2\delta\) and at most \(18\delta\).
Thus the recursion defines an invariant function and induction gives
\[
 d(a,b)/(18\delta)\le r(a,b)\le d(a,b).
\tag{6}
\]
In particular (6) supplies uniform bounds on all bounded configurations, replacing the finiteness of triple orbits used in [MY02, Proposition 4, p. 101](../literature/pdf/MY02.pdf#page=5).

Fix \(a,a'\) with \(d(a,a')\le1\) and write \(F(b)=r(a,b)-r(a',b)\).
For \(n=d(a,b)>h+1\),
\[
 F(b)=\sum_z\mu_b^a(z)F(z)+e_b,\qquad
 |e_b|\le(n+1+18\delta)L\lambda^{n-1}.
\tag{7}
\]
Indeed \(e_b=\sum_z(\mu_b^a-\mu_b^{a'})(z)r(a',z)\).
On either support \(d(b,z)\le18\delta\), and \((a|a')_b\ge n-1\), so (5) and (6) give the bound.

We adapt the two cases of [MY02, Proposition 7, pp. 106–112](../literature/pdf/MY02.pdf#page=10).
For \(l=d(b,b')\le30\delta\) and \(t=d(a,b)+d(a,b')\), we claim
\[
 |F(b)-F(b')|\le A(W+l)\rho^t
\tag{8}
\]
with constants independent of the four vertices.
Put \(\eta=1/N_{7\delta}\) and choose \(W>0\) so large that \((1-\eta)(W+30\delta)<W\).
Then choose \(\sqrt\lambda<\rho<1\) close enough to one, and \(\varepsilon>0\) small enough, that
\[
\begin{aligned}
 (W+l-1)\rho^{-18\delta}&\le W+l-\varepsilon && (1\le l\le30\delta),\\
 (1-\eta)(W+30\delta)\rho^{-36\delta}&\le W-\varepsilon .
\end{aligned}
\tag{9}
\]
Both inequalities are strict at \(\rho=1,\ \varepsilon=0\) and there are only finitely many integer values of \(l\).
By (6) a uniform \(A\) suffices for \(t\le100\delta\).
For \(t>100\delta\), each of the two distances in \(t\) is at least \((t-30\delta)/2>h+1\).
By (7) we can increase \(A\) so that \(|e_b|+|e_{b'}|\le A\varepsilon\rho^t\) throughout this range, since \((1+t)(\sqrt\lambda/\rho)^t\) is bounded.

Induct on \(t\), assuming \(l>0\) since equality of the vertices is immediate.
If \((a|b')_b\ge h\), the depth-\(h\) vertices on geodesics from \(b\) to \(a,b'\) are within \(\delta\).
Every \(z\) in the support of \(\mu_b^a\) therefore satisfies \(d(z,b')\le l-h+9\delta\le l-1\).
The new sum \(d(a,z)+d(a,b')\) is strictly smaller than \(t\) and at least \(t-18\delta\).
Apply the induction hypothesis to \(F(z)-F(b')\) in (7).
The resulting bound is \(A(W+l-1)\rho^{t-18\delta}+|e_b|\), which gives (8) by (9).
The same argument with \(b,b'\) exchanged covers \((a|b)_{b'}\ge h\).

Otherwise both products are less than \(h\).
On geodesics from \(b,b'\) to \(a\), mark the respective depth-\(h\) vertices \(v,v'\).
Their distances from \(a\) are at most \((b|b')_a\), since \(d(a,b)=(b|b')_a+(a|b')_b\) and likewise for \(b'\).
These distances differ by at most \(h\).
Comparing at the smaller depth from \(a\) gives \(d(v,v')\le h+\delta=11\delta\).
A vertex nearest the midpoint on a geodesic between \(v,v'\) is within \(6\delta\) of each.
By (4) both measures \(\mu_b^a,\mu_{b'}^a\) put mass at least \(\eta\) there.
Cancel this common mass in the difference of the two averages in (7).
The remainder has absolute value bounded by \(1-\eta\) times the largest \(|F(z)-F(z')|\) over the two supports, by averaging over pairs.
Every pair has \(d(z,z')\le27\delta\) and \(t-36\delta\le d(a,z)+d(a,z')<t\).
Induction now bounds \(|F(b)-F(b')|\) by
\[
 A(1-\eta)(W+30\delta)\rho^{t-36\delta}+|e_b|+|e_{b'}|,
\]
which again gives (8) by (9).
This argument uses overlap only at distances greater than \(h\).

### From the mixed difference to a metric

Put \(S(a,b)=(r(a,b)+r(b,a))/2\).
Applying (8) in both orders shows that the second inequality of (1) holds for \(S\) with \(C_0=A(W+1)\), since \(t\ge d(a,b)\).
This yields both estimates needed in [MY02, Propositions 10–12, pp. 115–116](../literature/pdf/MY02.pdf#page=19).

First, for adjacent \(a,a'\), telescope \(S(a,b)-S(a',b)\) in the second variable along a geodesic from \(a\) to \(b\).
Its initial absolute value is at most one by (6), and the change at step \(j\) from depth \(j\) to \(j+1\) is at most \(C_0\rho^j\).
Hence \(S\) is Lipschitz in each variable with constant \(M=1+C_0/(1-\rho)\).

Second, if \(x\) lies on a geodesic from \(a\) to \(b\), enumerate the two parts from \(x\) outward as \(a_0=x,\ldots,a_m=a\) and \(b_0=x,\ldots,b_n=b\).
Since \(d(a_i,b_j)=i+j\), summing the mixed differences for the two successive pairs \((a_i,a_{i+1})\) and \((b_j,b_{j+1})\) gives
\[
 \big|S(a,b)-S(a,x)-S(x,b)\big|
 \le C_0\sum_{i=0}^{m-1}\sum_{j=0}^{n-1}\rho^{i+j}
 \le C_1:=C_0/(1-\rho)^2.
\tag{10}
\]

In a triangle with vertices \(a,b,c\), take \(u\in[a,b]\) and \(v\in[a,c]\) at distance \(\lfloor(b|c)_a\rfloor\) from \(a\).
Take \(w\in[b,c]\) at distance \(\lfloor(a|c)_b\rfloor\) from \(b\).
Here the segments denote chosen graph geodesics.
Then \(d(u,v)\le\delta\) and \(d(u,w)\le\delta+1\), since the distance from \(b\) to \(u\) is \(\lceil(a|c)_b\rceil\).
By (10), Lipschitz continuity and nonnegativity,
\[
\begin{aligned}
 S(a,b)&\le S(a,u)+S(u,b)+C_1\\
 &\le S(a,v)+S(w,b)+M(2\delta+1)+C_1\\
 &\le S(a,c)+S(c,b)+C_2,\qquad C_2=M(2\delta+1)+3C_1 .
\end{aligned}
\]
Thus \(D(a,b)=S(a,b)+C_2\,\mathbf 1_{\{a\ne b\}}\) is a metric.
The constant absorbs the defect for three distinct points and the other triangle inequalities follow from symmetry and nonnegativity.
It is invariant, and (6) gives \(d/(18\delta)\le D\le (1+C_2)d\).
The geodesic defect in (1) is bounded by \(E=C_1+2C_2\) by (10).
In the mixed difference, the extra constants cancel unless one of \(a,a'\) equals one of \(b,b'\), in which case \(d(a,b)\le2\).
Thus (1) holds with \(C=\max\{E,C_0+4C_2\rho^{-2}\}\).

### Weak geodesicity and strong bolicity

We check the conditions of [MY02, pp. 117–119, including Definition 15](../literature/pdf/MY02.pdf#page=21), following the argument of Propositions 13–16.
Put \(J=1+C_2\).
For \(0\le t\le D(x,y)\) take the first vertex \(m\) on a graph geodesic from \(x\) to \(y\) with \(D(x,m)\ge t\).
Consecutive values differ by at most \(J\), so
\[
 t\le D(x,m)\le t+J,\qquad
 D(x,y)-t-J\le D(m,y)\le D(x,y)-t+E .
\]
This gives weak geodesicity with constant \(J+E\).

For (B1), fix \(R>0\) and suppose
\[
 D(a,a')+D(b,b')\le R,\qquad D(a,b)+D(a',b')\ge R'.
\]
The two short pairs are joined by graph geodesics of lengths at most \(N=\lceil18\delta R\rceil\).
Double telescoping along them in (1) bounds the absolute mixed difference for \(D\) by \(CN^2\rho^{d(a,b)-2N}\).
Since \(d(a,b)\ge D(a,b)/J\ge(R'-R)/(2J)\), this tends uniformly to zero as \(R'\) increases.
In particular \(D(a,b')+D(a',b)\le D(a,b)+D(a',b')+2\varepsilon\) for any prescribed \(\varepsilon>0\) once \(R'\) is large enough.

For (B2), fix one such \(m=m(x,y)\) with \(t=D(x,y)/2\) for every pair.
Given \(z\), there is a vertex \(w\) on one of the graph geodesics from \(z\) to \(x,y\) with \(d(m,w)\le\delta\).
Write \(u\) for the corresponding endpoint \(x\) or \(y\).
By (1),
\[
 D(m,z)+D(u,m)\le D(w,z)+D(u,w)+2J\delta
 \le D(u,z)+E+2J\delta .
\]
Set \(P=\max\{D(x,z),D(y,z)\}\), \(Q=\min\{D(x,z),D(y,z)\}\) and \(V=D(x,y)\).
Since \(D(u,m)\ge V/2-J\) and \(|P-V|\le Q\),
\[
 2D(m,z)\le 2P-V+2(J+E+2J\delta)
 \le \sqrt{2P^2+2Q^2-V^2}+2(J+E+2J\delta).
\]
Indeed, subtracting \((2P-V)^2\) from the radicand gives \(2(Q^2-(P-V)^2)\ge0\).
This gives (B2) with a fixed constant and completes the strong bolicity assertion.

### Assembly and trace

The \(D\)-balls of any fixed radius have uniformly bounded cardinality by comparison with \(d\).
In particular \(X\) is discrete, and the action on \((X,D)\) is isometric and proper.
Indeed, for each pair of vertices the set of elements carrying one to the other is empty or a coset of a finite stabilizer.
Compact subsets are finite, so this gives [MY02, Definition 18, p. 120](../literature/pdf/MY02.pdf#page=24).
The group is countable because \(X\) is a union of countably many finite balls and the orbit map has finite fibers.

The orbit length vanishes at the identity, is invariant under inversion and is subadditive by the isometric action.
For \(f_n=f\mathbf 1_{\{\ell=n\}}\), (2) and Cauchy–Schwarz give
\[
 \|\lambda_H(f)\|\le K\sum_{n\ge0}(1+n)^s\|f_n\|_2
 \le K\left(\sum_{n\ge0}(1+n)^{-2}\right)^{1/2}
       \left(\sum_{g\in H}|f(g)|^2(1+\ell(g))^{2s+2}\right)^{1/2}.
\]
This is property RD in [LR05, pp. 775–776, following Theorem 123](../literature/pdf/LR05.pdf#page=73).
The unitary \(\delta_g\mapsto\delta_{g^{-1}}\) changes left multiplication into right multiplication by the element with inverted group indices, preserving the weighted norm.

Lafforgue's theorem in [MY02, Theorem 19, p. 121](../literature/pdf/MY02.pdf#page=25) now applies to \(H\) acting on \((X,D)\).
It gives the isomorphism of the ordinary reduced assembly map
\[
 \mu_*^H\colon K_*^H(\underline EH)\longrightarrow K_*(C_r^*(H)).
\]
Here \(\underline EH\) is the classifying space for proper actions.
The theorem requires neither cocompactness nor a choice of coefficients beyond the trivial complex ones.

For a countable discrete group the Kaplansky trace on the image of \(\mu_0^H\) takes values in the subring of \(\mathbb Q\) generated by reciprocals of finite subgroup orders, by [BCM04, Definition 3.5 and Theorem 6.3](../audits/literature/BCM04/Yin_U001.md#assembly-trace).
For torsion-free \(H\) this ring is \(\mathbb Z\).
Surjectivity places \([\pi]\) in the image.
The trace on this class is the sum of \(\tau_H\) on the diagonal, as in [LR05, pp. 727–728, (2.7) and Consequence 38](../literature/pdf/LR05.pdf#page=25).
Since \(0\le\pi\le I_k\), this proves (3).

### Source scope

The search on 21 December 2026 for Baum–Connes and strong bolicity under proper or uniformly proper actions on hyperbolic graphs of bounded valence led to the graph metric statements of Min05 above.
The graph proof here adapts the method of MY02 and establishes the estimates it uses directly.
[MY02, Theorem 17](../literature/pdf/MY02.pdf#page=24) concerns hyperbolic groups.
Here hyperbolicity is assumed only for the graph.
We accept the stated assembly criterion of MY02, Theorem 19, also recorded in [LR05, Theorem 123(ii)](../literature/pdf/LR05.pdf#page=73), and the assembly-image trace theorem at the cited BCM04 inspection scope.
Their statements and applicability were checked, without rechecking the underlying assembly or trace proofs.

## Current assessment

[Selected decision](#decision-reviewed-graph-assembly)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T21:42 |
| status | open |
| reason | The proof for a graph with unrestricted vertex orbits and the application to projection traces await mathematical review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Invariant metric and (1), ordinary assembly under (2) and finite stabilizers, and the torsion-free conclusion (3). |
| argument | [Argument](#argument) | Sphere probabilities, recursion, mixed differences, both bolicity conditions, assembly and the trace pairing. |
| dependency | [MY02, Theorem 19](../literature/pdf/MY02.pdf#page=25) | Lafforgue's criterion for a discrete group with property RD acting properly by isometries on a strongly bolic, weakly geodesic, uniformly locally finite metric space. |
| dependency | [BCM04, Theorem 6.3](../audits/literature/BCM04/Yin_U001.md#assembly-trace) | The image of the degree-zero assembly map for a countable discrete group under the Kaplansky trace, using Definition 3.5. |
| support | [MY02, §§3–5](../literature/pdf/MY02.pdf#page=3) | Source of the recursion, the two cases for decay and the strong bolicity argument, proved here on the graph. |
| support | [Min05, §6.1](../literature/pdf/Min05.pdf#page=37) | Graph version of the metric estimates on pp. 439–440 and 447, including Proposition 33, proved here with a choice of sphere transitions. |
| support | [LR05, Theorem 123(ii)](../literature/pdf/LR05.pdf#page=73) | Rapid decay convention and the same assembly criterion on pp. 775–776. |
| support | [LR05, (2.7) and Consequence 38](../literature/pdf/LR05.pdf#page=25) | Trace convention and torsion-free implication on pp. 727–728. |

### Decision reviewed-graph-assembly

| Field | Value |
| --- | --- |
| date | 2026-12-21T21:49 |
| status | proved |
| reason | Independent inspection confirms the uniform metric estimates and the assembly argument. Integer traces are concluded here in the untwisted torsion-free case. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Invariant metric and (1), ordinary assembly under (2) and finite stabilizers, and the torsion-free conclusion (3). |
| argument | [Argument](#argument) | Sphere probabilities, recursion, mixed differences, both bolicity conditions, assembly and the trace pairing. |
| dependency | [MY02, Theorem 19](../literature/pdf/MY02.pdf#page=25) | Lafforgue's criterion for a discrete group with property RD acting properly by isometries on a strongly bolic, weakly geodesic, uniformly locally finite metric space. |
| dependency | [BCM04, Theorem 6.3](../audits/literature/BCM04/Yin_U001.md#assembly-trace) | The image of the degree-zero assembly map for a countable discrete group under the Kaplansky trace, using Definition 3.5. |
| support | [MY02, §§3–5](../literature/pdf/MY02.pdf#page=3) | Source of the recursion, the two cases for decay and the strong bolicity argument, proved here on the graph. |
| support | [Min05, §6.1](../literature/pdf/Min05.pdf#page=37) | Graph version of the metric estimates on pp. 439–440 and 447, including Proposition 33, proved here with a choice of sphere transitions. |
| support | [LR05, Theorem 123(ii)](../literature/pdf/LR05.pdf#page=73) | Rapid decay convention and the same assembly criterion on pp. 775–776. |
| support | [LR05, (2.7) and Consequence 38](../literature/pdf/LR05.pdf#page=25) | Trace convention and torsion-free implication on pp. 727–728. |
| review | [R1114](../audits/reviews/Yin_R_A1114_v1.md#finding) | Whole argument, including the vertex metric, both bolicity conditions, the rapid decay convention, assembly and the external trace theorem. |

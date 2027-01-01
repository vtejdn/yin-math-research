---
author: Yin
---

# Short integral vectors and triangles at identity coefficient three

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on S49, a parallel investigation for Yin on 1 January 2027 UTC gave the short-vector criterion and the two-coset estimate below.
They distinguish the two reductions at small parameters in [L178](../ledger/Yin_L_A0178_v1.md#capacity-identity-determinant-mahler-measure-and-discrete-rounded-entropy-compressions).

## Statement

Consider the positive injective scalar left convolution
\[
                X=3+\sum_{g\in S}\epsilon_g g
\]
on a torsion-free discrete group \(G\), with finite inverse-closed \(S\subset G\setminus\{e\}\) and \(\epsilon_g=\epsilon_{g^{-1}}\in\{1,-1\}\).
Write \(\mathcal P_G\) for the integral of the logarithm on the positive singular spectrum against the regular group trace, omitting zero.
[C2550, part 2](Yin_C_A2550_v1.md#statement) leaves this full class at determinant three.
[C2651](Yin_C_A2651_v1.md#statement) tests signed trinomials under a different hypothesis on independent determinant measures.

1. With \(v_g=X^{1/2}\delta_g\) and \(\delta_h\cdot g=\delta_{hg}\), the element \(X\) is the square \(T^*T\) of a signed sum of three distinct group elements if and only if there is a real vector \(w\in\ell^2(G)\) of squared norm one or two such that
   \[
                   \langle w,v_g\rangle,\ \langle w,w\cdot g\rangle
                                           \ \in\mathbb Z\qquad(g\in G).
   \]
   Consequently in every other case, \(\langle f,Xf\rangle\ge3\) for each nonzero finite integer column \(f\).
2. If \(S\) consists of three distinct inverse pairs represented by \(a,b,c=a^{-1}b\), then \(\epsilon_a\epsilon_b\epsilon_c=1\) and
   \[
                     X=(1+\epsilon_a a+\epsilon_b b)^*
                          (1+\epsilon_a a+\epsilon_b b).
   \]
   This part requires only positive semidefiniteness.
   In fact for those three distinct inverse pairs and arbitrary signs,
   \[
                         \|1+\alpha a+\beta b\|^2\ge 4+\sqrt5,
                              \qquad\alpha,\beta\in\{1,-1\}.
   \]
3. With other pairs present, the two-coset inequality (1) below holds for all choices indicated there.

## Argument

### What a short vector would force

Use the real Hilbert space \(\ell^2(G,\mathbb R)\), write \(\delta_h\cdot g=\delta_{hg}\) and put \(v_h=X^{1/2}\delta_h=v_e\cdot h\).
These vectors have integral pairings and squared norm three.
I obtain the equivalence of the following assertions.

1. \(X=T^*T\) for a signed sum \(T\) of three distinct group elements.
2. There is a vector \(w\) of squared norm one or two with both \(\langle w,v_g\rangle\) and \(\langle w,w\cdot g\rangle\) integral for every \(g\in G\).

Indeed, for the first implication write \(T=UX^{1/2}\).
The polar isometry is unitary, since its initial projection is the identity by injectivity and the two projections have the same finite faithful trace.
It preserves the real space and commutes with right translations by its action on the dense range of \(X^{1/2}\).
Take \(w=U^*\delta_e\).

For the converse every matrix coefficient of the right action on this space vanishes at infinity, by approximation with finite vectors.
Two translates of a nonzero vector by distinct elements cannot be collinear, since their relative translation has infinite order and iteration would contradict this decay.
In particular, if \(w\) has squared norm one, its translates are orthonormal.
For any unit vector \(u\) with orthonormal translates, the translates are complete, since for each \(h\)
\[
                  \sum_g |\langle\delta_h,u\cdot g\rangle|^2
                    =\sum_g |u(hg^{-1})|^2=1 .
\]
If these translates pair integrally with \(v_e\), its coordinates in this basis have sum of squares three and give a signed trinomial \(T\).
Right translation gives the columns of \(T\) as the coordinates of the \(v_h\), so \(X=T^*T\).

Suppose next that \(w\) has squared norm two.
If its translates are orthogonal, use \(u=w/\sqrt2\) in the same argument.
The coordinates of \(\sqrt2 v_e\) now give an integral \(R\in\mathbb ZG\) with \(2X=R^*R\).
This is impossible on applying the augmentation.
The augmentation of \(X\) is odd by inverse pairing, whereas twice an odd integer cannot be a square modulo four.

Otherwise some nonidentity pairing is nonzero and has modulus one.
Only finitely many are nonzero by integrality and decay.
Choose \(t\) to be the last positive power with nonzero pairing along such a label.
Choose \(\rho\in\{1,-1\}\) so that \(w_j=\rho^j(w\cdot t^j)\) have consecutive pairing \(-1\).
All pairings at greater distances vanish.
As in [the cyclic argument of C2550](Yin_C_A2550_v1.md#at-determinant-two-the-nonconstant-scalar-is-cyclic), these vectors are isometric to \(e_j-e_{j+1}\) in \(\ell^2(\mathbb Z,\mathbb R)\).
The differences span densely since a square summable constant vanishes.
The image \(u\) of \(e_0\) is therefore a unit vector and the weak limit of \(\sum_{j=0}^N w_j\).
Each translate of \(u\) pairs integrally with each \(v_h\) and each translate of \(w\), since a convergent sequence of integers has integral limit.
Taking the weak limit a second time gives integral pairings between translates of \(u\).
The unit vector argument applies.
No injectivity hypothesis on a convolution formed from \(w\) was used.

Consequently, in every nonsquare case and for every finite nonzero integral column \(q\) on \(G\),
\[
                         \langle q,Xq\rangle\ge3 .
\]
Indeed \(X^{1/2}q\) satisfies both pairing conditions and the form takes a strictly positive integral value.
For instance, four sites cannot have exactly five nonzero pairings that all become negative after changing signs at the sites.
Their signed sum would have squared norm \(12-10=2\).
Even in an enlarged system of integral pairings, adjoining such a short vector inside the regular Hilbert space would already force a square.

### A two-coset test

Let \(p\ne e\), \(H=\langle p\rangle\), \(s\notin H\), and write \(x_g\) for the coefficient of \(X\) at \(g\).
For every \(|z|=1\) set
\[
        A_p(z)=\sum_j x_{p^j}z^j,\qquad
        B_{s,p}(z)=\sum_j x_{sp^j}z^j .
\]
Compress to the orthonormal pair \(\xi_N,s\xi_N\), where
\[
         \xi_N=N^{-1/2}\sum_{j=0}^{N-1}z^{-j}\delta_{p^j}.
\]
The two diagonal entries converge to \(A_p(z),A_{sps^{-1}}(z)\) and the entry \(\langle s\xi_N,X\xi_N\rangle\) converges to \(B_{s,p}(z)\), taking the inner product linear in the second variable.
In each sum the coefficient of \(z^j\) is multiplied before passage to the limit by \((1-|j|/N)_+\).
Thus positivity of the finite sections implies
\[
             |B_{s,p}(z)|^2\le A_p(z) A_{sps^{-1}}(z).             \tag{1}
\]
For example, suppose \(S\cap H=\{p,p^{-1}\}\), \(S\cap sH=\{s,sp\}\) and \(\epsilon_p\epsilon_s\epsilon_{sp}=-1\).
At \(z=-\epsilon_p\) the first diagonal equals one and the off-diagonal has modulus two.
Hence \(A_{sps^{-1}}(z)\ge4\), forcing a support element in \(sHs^{-1}\).
This condition also applies when further inverse pairs are present outside the indicated sets.

### Three inverse pairs forming a triangle

Suppose \(S\) consists of the three distinct inverse pairs represented by \(a,b,c=a^{-1}b\).
If \(\epsilon_a\epsilon_b\epsilon_c=1\), then \(X=(1+\epsilon_a a+\epsilon_b b)^*(1+\epsilon_a a+\epsilon_b b)\).
In the other case \(X=6-T^*T\) with \(T=1-\epsilon_a a-\epsilon_b b\).
I claim that for any \(T=1+\alpha a+\beta b\) with these distinct inverse pairs and arbitrary signs,
\[
                             \|T\|^2\ge 4+\sqrt5>6 .               \tag{2}
\]
This rules out the other sign even for positive semidefinite \(X\).

Work in \(K=\langle a,b\rangle\), since the right cosets give copies of its regular representation.
First suppose \(K\) is abelian.
If it is noncyclic, \(a,b\) freely generate a group isomorphic to \(\mathbb Z^2\), and their signs can be prescribed by a character.
Normalized character vectors on increasing square boxes then give norm three, since each generator moves only a vanishing fraction of the box.
In the cyclic case, translate the three exponents by their minimum and change the overall sign to get \(1+\gamma t^n+\delta t^m\) with \(0<m<n\), where \(t\) generates \(K\).
As the pairs are distinct, \(2m\ne n\).
Among \(z^n=\gamma\), the values of \(\delta z^m\) form a rotated set of \(n/\gcd(m,n)\ge3\) equally spaced points.
One has real part at least \(1/2\), giving squared modulus at least seven for the polynomial there.
The vectors \(\xi_N\) for \(p=t\) approximate that evaluation.

Suppose now that \(K\) is nonabelian.
Left multiplication by a signed group unit and a permutation of terms allow us to write \(T\), up to that unit, as \(1+\gamma p+\delta q\) for any of
\[
                   (p,q)=(a,b),\quad (b,a),\quad (c,a^{-1}) .
\]
The three inverse pairs are represented by \(p,q,p^{-1}q\).
Each pair of these representatives generates \(K\).
Apply the compression above to \(6-T^*T\), without assuming its positivity, with \(s=q^{-1}\) and \(H=\langle p\rangle\).
If none of
\[
           qpq^{-1}\in H,\qquad q^2\in H,\qquad (p^{-1}q)^2\in H    \tag{3}
\]
holds, the limiting matrix at \(z=\gamma\) has diagonal \(1,3\) and off-diagonal of modulus two.
Indeed \(q\notin H\) and \(p^{-1}q\notin H\) by noncommutativity.
The coset \(q^{-1}H\) contains \(q^{-1},q^{-1}p\).
The other possible labels \(q,p^{-1}q\) would require \(q^2\in H\) or \(qp^{-1}q=p(p^{-1}q)^2\in H\), respectively.
For the second diagonal, conjugating the representatives \(p,q,p^{-1}q\) by \(q\) gives \(qpq^{-1},q,qp^{-1}\), all outside \(H\).
The limiting matrix has least eigenvalue \(2-\sqrt5\), proving (2) by testing its unit eigenvector in each finite compression.

It remains to consider a collision in (3) for every choice of \(p,q\).
Each of the last two collisions makes the indicated square central in \(K\), since its base and \(p\) generate \(K\).
If none of \(a^2,b^2,c^2\) is central, the first two choices give \(bab^{-1}=a^k\) and \(aba^{-1}=b^l\).
Then \(a^{k-1}=b^{1-l}\) is central, so conjugation by \(b\) gives \(a^{(k-1)^2}=e\).
Torsion-freeness forces \(k=1\), a contradiction.
If \(p^2\) is central, the first collision would give \(qpq^{-1}=p^k\) and hence \(p^{2k}=p^2\), again impossible.
Thus at least two representatives \(u,v\) among \(a,b,c\) have central squares.

Put \(d=uv\) and \(C=\langle u^2,v^2\rangle\).
Modulo \(C\) the images of \(u,v\) are involutions and the image of \(d\) has infinite order.
Indeed if \(d^m\) were central for some positive \(m\), conjugating by \(u\) would give \(d^m=(vu)^m\).
Since \(vu=u^2v^2d^{-1}\) commutes with \(d\), torsion-freeness would imply \(uv=vu\).
Every element of \(K/C\) is represented uniquely by \(d^j\) or \(ud^j\), since \(u\) inverts \(d\) modulo \(C\) and cannot be a power of its infinite-order image.
The quotient therefore admits arbitrary signs on \(u,v\).
In particular it admits the prescribed signs \(\alpha,\beta\) on \(a,b\), since the sign of \(c=a^{-1}b\) must be \(\alpha\beta\) and any two determine the third.

For clarity, these characters also give approximate vectors in the regular representation.
Take all \(d^j h,ud^j h\) for \(|j|\le N\) and \(h\) in an increasing coordinate box of radius \(N\) in the finitely generated torsion-free abelian group \(C\).
Left multiplication by \(u\) exchanges the two forms with central factors \(e,u^2\).
Left multiplication by \(v\) sends the first to \(ud^{j+1}u^{-2}h\) and the second to \(d^{j-1}u^2v^2h\).
Each changes a vanishing fraction of the set, hence so do the fixed words \(a,b\).
Normalized vectors with coordinates given by the character on these sets are approximate eigenvectors for \(a,b\) with eigenvalues \(\alpha,\beta\).
This gives norm three and completes (2).

### Remaining scope

With exactly three inverse pairs, a triangle using all three forces a signed trinomial square.
In this case put \(Y=1+\epsilon_a a+\epsilon_b b\).
Then \(\mathcal P_G(X)=2\mathcal P_G(Y)\), including the possibility of divergence, by the spectral change of variable for \(Y^*Y=X\).
For nonsquares one must still control supports without such a triangle, or with additional pairs that affect the compression.
For example, on an infinite cyclic group the scalar \(3+t+t^{-1}+t^2+t^{-2}\) has minimum \(3/4\) by writing its symbol as \(1+2\cos\theta+4\cos^2\theta\).
It cannot be a trinomial square since its augmentation is seven.
Thus positivity alone cannot supply the short vector above.
The estimates here give neither a uniform logarithmic lower bound in the remaining class nor a solution of either torsion-free question in A0006.

## Current assessment

[Selected decision](#decision-reviewed-short-vectors)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T03:41 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The short-vector equivalence and minimum, the norm bound for all three distinct inverse pairs forming a triangle, and the general two-coset test. |
| argument | [Argument](#argument) | Weak limits of integral pairings, compression to two cyclic cosets, and the group relations forced by collisions. |
| support | [C2550](Yin_C_A2550_v1.md#decision-reviewed-identity-determinant) | Source of the determinant-three test and related weak limit of consecutive differences, given here in the required form. |
| support | [C2651](Yin_C_A2651_v1.md#decision-reviewed-minimal-trinomial-test) | The different signed-trinomial test using the independent Mahler parameter. |

### Decision reviewed-short-vectors

| Field | Value |
| --- | --- |
| date | 2027-01-01T03:48 |
| status | proved |
| reason | The short-vector equivalence and the two-coset compressions distinguish the full coefficient-three class from signed trinomial squares. Positivity forces the correct sign on a triangle with no additional inverse pairs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The short-vector equivalence and minimum, the norm bound for all three distinct inverse pairs forming a triangle, and the general two-coset test. |
| argument | [Argument](#argument) | Weak limits of integral pairings, compression to two cyclic cosets, and the group relations forced by collisions. |
| support | [C2550](Yin_C_A2550_v1.md#decision-reviewed-identity-determinant) | Source of the determinant-three test and related weak limit of consecutive differences, given here in the required form. |
| support | [C2651](Yin_C_A2651_v1.md#decision-reviewed-minimal-trinomial-test) | The different signed-trinomial test using the independent Mahler parameter. |
| review | [R2855](../audits/reviews/Yin_R_A2855_v1.md#finding) | The equivalence, norm threshold, collision analysis, cyclic example and scope of the earlier comparisons. |

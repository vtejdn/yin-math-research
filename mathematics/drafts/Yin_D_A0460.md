---
author: Yin
---

# Equal fifth powers and the square of the product

For Yin on 1 January 2027 UTC, this delegated argument addresses the length-seven case of [S49](../strategies/Yin_S_A0049.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The fifth-power configuration is incompatible with positivity, even allowing extra relations of arbitrary lengths.
The argument uses the central character at one and a Schur complement over the pairs interchanged by the image of \(ab\).
The resulting graph has four directed pentagons through each vertex and no other short cycles.
The proof below is self-checked and awaits independent review.
It leaves the other configurations and the general torsion-free determinant questions to their respective arguments.

## Statement and central quotient

Let \(K=\langle a,b\rangle\) be a discrete torsion-free group with
\[
                        a^5=b^5=(ab)^2=z\ne 1 .
\]
Then \(X=3+a+a^{-1}+b+b^{-1}\) is not positive semidefinite in the left regular representation.
In particular positivity under the specified relations forces the trivial group if \(z=1\) is allowed, since then \(a=b=1\).

The element \(z\) commutes with both generators and has infinite order.
Write \(L=K/\langle z\rangle\), let \(u,v\) be the images of \(a,b\), and set \(d=uv\).
Their orders are \(5,5,2\), respectively.
Indeed a trivial image would make one of \(a,b,ab\) a power of \(z\) whose fifth or second power is \(z\), an impossibility.
Every finite subgroup of \(L\) is cyclic by the [lift exponent calculation of C2900](../claims/Yin_C_A2900_v1.md#truncating-by-the-sum-of-lengths).
For a subgroup of size \(m\), averaging the exponents of \(z\) in the left action on representatives embeds its full preimage in \(m^{-1}\mathbb Z\), since the kernel has trivial \(m\)-th powers.

Write \(U,V,W\) for the left translations by \(u,v,d\) on \(\ell^2(L)\).
By [the central Fourier transform in C2873](../claims/Yin_C_A2873_v1.md#the-central-parameter-and-the-sign-on-the-cube-root), positivity of \(X\) would give
\[
                  H=3+U+U^*+V+V^*\ge 0.
\]
Indeed every finite-vector quadratic form is continuous in the character of \(z\), so positivity passes to the trivial character.
The short-cycle test below adapts the method of [C2904](../claims/Yin_C_A2904_v1.md#coincidences-at-the-fourth-step) to this different quotient.

## The Schur complement

Set \(\pi=(1+W)/2\) and \(T=2\pi U\pi\) acting on the range of \(\pi\).
As \(V=U^{-1}W\), we have \(H=3+2\pi U+2U^*\pi\).
In the orthogonal decomposition into the ranges of \(\pi\) and \(1-\pi\), the lower diagonal block is \(3(1-\pi)\), and the upper off-diagonal block is \(2\pi U(1-\pi)\).
The product of this last block with its adjoint is \(4\pi-TT^*\).
Thus positivity would imply
\[
                      S=5\pi+3(T+T^*)+TT^*\ge 0 .                   \tag{1}
\]
In fact for every \(f\) in the range of \(\pi\), the quadratic form of \(H\) at \(f-\tfrac23(1-\pi)U^*f\) equals \(\langle f,Sf\rangle/3\).

Let \(D=\langle d\rangle\).
An orthonormal basis for the range of \(\pi\) consists of \(e_{Dg}=(\delta_g+\delta_{dg})/\sqrt2\).
Then
\[
                        T e_{Dg}=e_{Dug}+e_{Dudg}.
\]
Use the directed graph with these two outgoing edges and the two incoming edges obtained by replacing \(u\) by \(u^{-1}\).
Right multiplication is transitive on vertices and preserves the directed graph.

## Relations with few occurrences of the involution

We use \(p=u\) or \(p=ud\), and may also invert either marking.
For each choice, \(p,dp,dp^{-1}\) have order five and \(p,d\) generate \(L\).
This follows from \(du=v^{-1}\) and conjugation by \(d\).
The involution \(d\) cannot normalize \(\langle p\rangle\).
Otherwise \(L\) is finite and hence cyclic, whereas for commuting \(d,p\) one has \((dp)^5=d\).
In particular the four neighbors above are distinct and none is the vertex itself.
Indeed equality \(Du^s=Du^t d\) for \(s,t\in\{1,-1\}\) would put \(u^s d u^{-t}\) in \(D\), either putting \(d\) in \(\langle u\rangle\) or making it normalize that subgroup.
The other comparisons reduce to \(u\) or \(u^2\) lying in \(D\).

Use indices modulo five and write \(d_i=p^i d p^{-i}\).
These involutions are distinct since any nonzero power of \(p\) generates the same cyclic group.
The product of two distinct involutions in \(L\) has infinite order.
Otherwise they generate a finite dihedral group, impossible in view of the cyclicity of finite subgroups.
We have
\[
 d_0d_1d_2d_3d_4=(dp)^5p^{-5}=1,\qquad
 \prod_{j=1}^r(d p^{x_j})=d_0 d_{x_1}\cdots d_{x_1+\cdots+x_{r-1}}p^{x_1+\cdots+x_r}. \tag{2}
\]

For \(s\ne0\) the identity \(d_0d_s d_0=d_t\) is impossible for every \(t\).
The cases \(t=0,s\) contradict distinctness or the infinite order of \(d_0d_s\).
If \(t=2s\), translating the indices by multiples of \(s\) shows successively that every \(d_i\) belongs to \(\langle d_0,d_s\rangle\) and is an odd word in those two generators.
The same reasoning runs backwards for \(t=-s\), since the identity expresses \(d_{-s}\) in terms of \(d_0,d_s\).
For \(t=3s\), interchange \(s,t\) in the identity by conjugating by \(d_0\), reducing to the ratio two.
An odd word in two involutions whose product has infinite order cannot equal one.
Indeed after cancellation it is a conjugate of one of them.
This contradicts the first equality of (2).

Consider an identity
\[
                     (d p^{x_1})\cdots(d p^{x_r})=1                 \tag{3}
\]
with each exponent nonzero modulo five.
For \(r=1\) this is impossible, and \(r=2\) would make \(d\) normalize \(\langle p\rangle\).
For \(r=3\) an adjacent opposite pair, read cyclically modulo five, makes the involution \(d_0d_s d_0\) a power of \(p\) by (2).
Without such a pair two exponents agree, since there are only two inverse pairs of nonzero residues.
For exponents \(x,x,y\), the equation gives \((dp^x)^3=p^{x-y}\).
If \(x\ne y\) modulo five then \(dp^x\) commutes with a generator of \(\langle p\rangle\), which is impossible.
If all agree with \(x=\pm1\), the order five excludes (3).
For \(x=\pm2\) set \(q=p^x\).
Then \((dq)^3=1\) gives \(dqd=q^{-1}dq^{-1}\), hence
\[
                      d_0d_x=q^{-1}dq^{-2}.
\]
This is conjugate to \(dq^{-3}\) of order five, since \(-3x=\pm1\) modulo five.
The product on the left has infinite order.

For \(r=4\), adjacent opposite residues are again impossible, now without a bound on the sizes of the other exponents.
Indeed the product of involutions in (2) is then \(d_0d_s d_0d_t\), of infinite order by the preceding exclusion of \(d_0d_s d_0=d_t\).
Adjacent equal exponents \(1,1\) are impossible as well, by
\[
                       d p d p d=p^{-1}d p^{-1}d p^{-1},            \tag{4}
\]
which follows from \((dp)^5=1\).
This leaves three occurrences of \(d\), or only one if a zero exponent permits cancellation.
The same argument works for \(-1,-1\) by inverting \(p\).

It follows that (3) cannot hold with \(r=4\) and \(\sum |x_i|\le6\).
Indeed, if no exponents of absolute value one are adjacent, their absolute values must alternate with twos, by the length bound.
After rotation and inversion of the marking, the word is \(A B A^\epsilon B^\eta\) with
\[
             A=dpd,\qquad B=p^{2\sigma},\qquad \epsilon,\eta,\sigma\in\{1,-1\}.
\]
If exactly one of \(\epsilon,\eta\) is negative, one element of order five conjugates the other to its inverse, impossible after five iterations.
If both are negative, \(A,B\) commute and generate a finite cyclic subgroup, so \(\langle A\rangle=\langle p\rangle\), again impossible.
If both are positive and \(\sigma=-1\), (2) gives \(d_0d_1d_{-1}d_0=p^2\), contradicting the infinite order of \(d_1d_{-1}\).
If both are positive and \(\sigma=1\), write \(q=dp\).
Then \(AB=q^2p=q^2dq\) is conjugate to \(dq^3\), so \((AB)^2=1\) forces \(d\) to invert the generator \(q^3\) of \(\langle q\rangle\).
This makes \(L=\langle q,d\rangle\) finite, which was excluded above.

## All cycles through length six

In the underlying undirected graph take a simple cycle of length \(n\le6\) starting at \(D\).
Each successive step is left multiplication of the current representative by \(u^{s_i}d^{b_i}\), with \(s_i=\pm1\) and \(b_i=0,1\).
The product of the steps, last step on the left, is \(d^\kappa\) for \(\kappa=0,1\).
Multiply the product on the right by \(d^\kappa\) to get an identity.
This changes only the first step's exponent of \(d\) modulo two and right translates the entire cycle by \(d^\kappa\), fixing its starting vertex.
Every cyclic sign change in this identity has an intervening \(d\), since otherwise two consecutive steps backtrack.
For the pair across the end this follows by starting at the preceding vertex and right translating its representative to one, using the exact product identity.

Expand the cyclic word as \(n\) letters \(u^{\pm1}\), with zero or one \(d\) per gap.
Writing \(u=(ud)d\) and \(u^{-1}=d(ud)^{-1}\) toggles the \(d\) in every gap between equal signs and preserves it in every gap between opposite signs.
If \(c\) is the cyclic number of sign changes, the two numbers of occurrences of \(d\) thus sum to \(n+c\).
Choose \(p=u\) or \(p=ud\) giving the smaller number \(r\), so \(2r\le n+c\).
For \(r>0\), collecting the blocks gives (3) with nonzero integer exponents and \(\sum|x_i|=n\).
A block of length five is impossible since the word would reduce to either \(d\) or \(p^{\pm1}\) up to cyclic order.
A block of length six can occur only for \(r=1\), also impossible.
The preceding arguments exclude \(1\le r\le4\).

For \(r=6\) we must have \(n=c=6\), yielding \((d_0d_1)^3=1\) by (2) after orienting \(p\), contrary to infinite order.
For \(r=5\), \(c\) is even and at most four, hence \(n=6,c=4\).
Exactly one block has length two.
Orient it positively and place it first.
Among the five cyclic block signs just one adjacent pair agrees.
Up to reversal the possibilities are
\[
               (2,1,-1,1,-1),\qquad(2,-1,-1,1,-1),\qquad(2,-1,1,1,-1).
\]
Reversal is allowed by inverting the word and the marking and rotating.
For the first list rotate the two to the end, obtaining \(d_0d_1d_0d_1d_0=p^{-2}\) by (2), impossible for an involution.
The second gives \(d_0d_2d_1d_0d_1=1\), making \(d_0d_2\) an involution.
The third reduces by (4) to \((2,-2,-1,-2)\), excluded by the adjacent opposite residues for four factors.

Thus \(r=0\).
Every sign is the same and \(n=5\).
After choosing the positive direction, the only cycles through \(D\) are
\[
                   D(ud^b)^j d^\kappa,\qquad j=0,\ldots,5,\qquad b,\kappa\in\{0,1\}.
\]
Indeed before the change of marking all the gaps of the adjusted identity had the same exponent \(b\).
Conversely these cycles exist since \(ud^b\) has order five and its cyclic group meets \(D\) trivially.
They give the four distinct directed paths of length two from \(D\), each exactly once.
The first vertex after \(D\) determines \(b+\kappa\) modulo two, and the next step determines \(b\).
By transitivity every directed path of length two belongs to exactly one directed pentagon, and there are no other simple cycles of length at most six.

## A negative quadratic form

The ball of radius two at \(D\) has one root, two outgoing and two incoming neighbors and twelve vertices at distance two, by the exclusion of shorter cycles.
Besides its tree edges the ball contains exactly four edges, one closing each pentagon through \(D\).
Indeed a further edge between two vertices at distance two would close a triangle or a pentagon along their tree path.
Set \(f\) equal to \(10\) at the root, \(-6\) on its outgoing neighbors, \(-7\) on its incoming neighbors and \(2\) on the twelve vertices at distance two, with zero elsewhere.
Then
\[
\begin{aligned}
 \|f\|^2 &=100+2\cdot36+2\cdot49+12\cdot4=318,\\
 \langle f,Tf\rangle &= 2\cdot10(-6-7)+6\cdot2(-6-7)+4\cdot4=-400 .
\end{aligned}
\]

For each vertex \(x\), write \(y_x,z_x\) for its two outgoing neighbors.
The sum of the cross terms in the squared norm of \(T^*f\) is determined by
\[
                 \sum_x f(y_x)f(z_x)=36+2\cdot4+2\cdot10\cdot2=84 .
\]
Here the root gives the first term, its outgoing neighbors the second and its incoming neighbors the third.
A vertex at distance two has at most one outgoing neighbor in the ball.
Indeed an outgoing edge to another vertex at distance two completes a directed pentagon, so the two tree steps reaching its source are directed outwards and that directed path has only one pentagon.
A vertex outside the ball cannot have two neighbors in it.
Both would be at distance two, and the tree path joining them would close a simple cycle of length four or six via that vertex.
Finally every vertex has two predecessors.
Thus \(\|T^*f\|^2=2\cdot318+2\cdot84\), and (1) gives the contradiction
\[
                    \langle f,Sf\rangle=7\cdot318-6\cdot400+2\cdot84=-6 .
\]
The entire calculation holds in the actual quotient \(L\).
Neither faithfulness of a triangle group presentation nor any restriction on other relations in \(K\) is needed.

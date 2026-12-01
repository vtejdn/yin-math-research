---
author: Yin
---

# A vanishing mixed physical area for the word with two cubic powers

<a id="statement"></a>
## Three simultaneous projected columns

Let \(P(X,Y)=I+X^3Y^3+YX\) on real symmetric physical matrices.
There is an open subset of the nonreal plane on which each \(w\) admits bounded real symmetric pairs in dimensions \(n=24k\) with the following properties.
The operator \(M=P(X,Y)-wI\) has three-dimensional left and right kernels and its positive singular spectrum stays bounded away from zero uniformly in \(k\).
After restriction to a smaller open neighborhood all constants, including the operator-norm bound, can be taken uniform in \(w\).
For \(n\) sufficiently large, every \(|T|\le\lfloor n/\log^2n\rfloor\), every complex polynomial \(F\) of degree at most three with Euclidean coefficient norm one, and each left or right unit vector \(f\) with the corresponding residual at most a fixed sufficiently small constant, one has
\[
 \|\pi_{T^c}F(X)f\|\ge c\quad\text{on the left},\qquad
 \|\pi_{T^c}F(Y)f\|\ge c\quad\text{on the right}.
\]
Yet for any orthonormal left kernel frame \(U_0\) the actual three-column projection satisfies
\[
           \det U_0^*[X^3Yg,\ X^3g,\ g]=0\quad(g\in\mathbb R^n).
\]
These are the initial columns for the scalar old block in the affine three-coordinate augmentation: if \(V\) is the removed \(Y\)-cross block and \(D\) its diagonal corner, the old Schur correction is \(X^3(YVV^{\mathsf T}+VV^{\mathsf T}Y+VDV^{\mathsf T})\).
The coordinates \(s_1=V^{\mathsf T}f,\ s_2=V^{\mathsf T}Yf+Ds_1\) express this as \(X^3YV s_1+X^3V s_2\); the last exterior border column is \(V\).
The counterexample concerns this specific implication from the two pure-direction bounds of the [two-power trim](Yin_C_F0367_v4.md#directions) to mixed volume.
Its samples are deterministic and impose no conclusion on the probability of such alignment for independent Wigner inputs.

<a id="argument"></a>
## An exact mixed relation at a nonreal eigenvalue

Work first over \(\mathbb C^4\).
Take \(X=\operatorname{diag}(-2,-1,1,2)\), \(a=(1,1,1,1)^{\mathsf T}/2\) and \(e=X^3a\).
For real \(\tau,b\) near \(0,1\) set
\[
 g_1=(-1/6,1/3,-1/3,1/6)^{\mathsf T},\qquad
 g_2=(1/6,-4/3,4/3,-1/6)^{\mathsf T},\qquad
 g=g_1+(\tau+ib)g_2,\qquad z=\|g\|^2+\tau+ib .
\]
Then \(a^*g=e^*a=e^*Xg=0\), \(e^*g=1\), and \(a^*Xg=\tau+ib\).
Let \(U=[e,a,g]\) and \(V=[a,g,za-Xg]\).
The columns of \(U\) are independent since \(a\) is even under reversal and the odd vectors \(e,g\) are independent at this parameter and nearby.
For the Hermitian completion observe that the off-diagonal pairings of \(U^*V\) in positions \(12,13,23\) are \(1,0,\|g\|^2\), with the corresponding conjugate transposes identical, and its diagonal entries are \(0,0,-g^*Xg\).
Using \(L=V(U^*U)^{-1}U^*\) and \(R=I-U(U^*U)^{-1}U^*\), put
\[
                               Y=L+L^*R+R .
\]
Indeed \(L(I-R)=L\), and the compression of \(L\) to \(\operatorname{ran}U\) is Hermitian since \(U^*V\) is.
It follows from the two complementary blocks that \(Y=Y^*\) and \(YU=V\).
Thus \(Y X^3a=a,\ Ya=g,\ Yg=za-Xg\), giving
\[
          (Y^3X^3+XY)a=za,\qquad (YX^3-I)a=0 .
\]
For \(K=X^3Y^3+YX\) this identifies the left kernel at \(w=1+\bar z\) for the polynomial \(I+K\).

<a id="certificate"></a>
## Exact matrices and rank certificates

Here are exact nonvanishing certificates for the corresponding right kernel on this same block.
At \((\tau,b)=(0,1)\) the entries belong to \(\mathbb Q(i)\) and \(z=35/9+i\).
At this parameter put \(Y=(A+iD)/27084\), where
\[
A=\begin{pmatrix}4411&-14207&-6003&6771\\-14207&33031&6771&-7539\\-6003&6771&-19489&665\\6771&-7539&665&9131\end{pmatrix},\qquad
D=\begin{pmatrix}0&19368&-14584&4244\\-19368&0&-38272&-14584\\14584&38272&0&19368\\-4244&14584&-19368&0\end{pmatrix}.
\]
One way to evaluate the completion is to put \(r=(1,-1,-1,1)^{\mathsf T}/2\) and \(s=(1077-135i)g_2/2257\).
Then \(Y=ga^*+ag^*+sr^*+rs^*+rr^*\): this Hermitian matrix sends \(e,a,g\) to their specified values and has \(r^*Yr=1\), which fixes its last diagonal block.
Reduce the displayed formulas modulo \(101\), with \(i\mapsto10\); to take a conjugate, first change \(i\) to \(-i\) in the rational formula.
The denominators in \(Y\) are invertible under this evaluation.
The matrices \(Y\) and \(K-\bar zI\) reduce respectively to
\[
 \begin{pmatrix}80&25&48&52\\55&76&93&53\\98&59&76&96\\100&2&25&72\end{pmatrix},
 \qquad
 \begin{pmatrix}70&45&94&8\\7&2&55&11\\26&69&74&76\\99&86&80&6\end{pmatrix}.
\]
The first column \(h\) of \(\operatorname{adj}(K-\bar zI)\) reduces to \((24,69,16,85)^{\mathsf T}\), so the kernel has dimension one and this column is an actual right kernel vector.
The determinants with columns \([a,Xa,X^2a,X^3a]\) and \([h,Yh,Y^2h,Y^3h]\) reduce to \(55\) and \(57\), respectively.
For the conjugate block \(\det(\bar K-\bar zI)\) reduces to \(42\); one can use \(Y^{\mathsf T}\) for \(\bar Y\) in this computation.
Thus, after replacing each Hermitian matrix by its realification \(\left(\begin{smallmatrix}\Re H&-\Im H\\\Im H&\Re H\end{smallmatrix}\right)\), the decomposition into the original four-dimensional sector and its conjugate leaves precisely these left and right kernels at the specified shift.
Their pure-power estimates of degrees through three are strict by the two Krylov determinants, whereas the left mixed test has an exact null direction with coefficients proportional to \((-1,0,1)\) on \(a,X^3a,YX^3a\).
All nonvanishing determinants remain nonzero in a neighborhood of \((0,1)\).
Since \(\partial_\tau\Re z=1+2g_1^{\mathsf T}g_2=-8/9\) there and \(\Im z=b\), the real inverse function theorem gives an open set of shifts, with uniform positive bounds on a smaller compact neighborhood.

<a id="copies"></a>
## Three complete physical directions and coordinate erasures

To keep both near-kernels spread in arbitrarily large dimension, put \(n=8k\) and embed \(\mathbb R^8\) isometrically by \(Jv=v\otimes\mathbf1_k/\sqrt k\).
Use \(JX_{\mathbb R}J^{\mathsf T}\) and \(JY_{\mathbb R}J^{\mathsf T}\) as the physical pair.
On the orthogonal complement the polynomial is the identity; at the chosen shifts its lower singular bound is \(|1-w|\).
On the embedded block the second ascending singular value stays bounded below on the smaller neighborhood.
Every unit vector with residual \(\delta\) is therefore within \(O(\delta)\) of the corresponding unit kernel line, up to phase.
Deleting a physical set \(T\) costs at most \(|T|\|v\|^2/k\) in squared norm for \(Jv\).
In particular normalized pure polynomials of degrees at most three retain a constant norm on each required side after any \(\lfloor n/\log^2 n\rfloor\) erasures and sufficiently small residual.
The left mixed relation survives identically on the same pair.
Taking three orthogonal copies of the eight-dimensional block before the flat embedding makes the entire left and right kernels at the shift three-dimensional.
The same lower bound for each normalized pure polynomial holds on every unit vector in the corresponding three-dimensional kernel, since the three squared norms add on orthogonal blocks.
The previous flat embedding and the spectral gap on the kernel complement again give the punctured near-vector bounds in the large physical system.
For every left kernel vector \(u\) one has \(YX^3u=u\).
In any basis of the three-dimensional left kernel the projected columns \(X^3Yg\) and \(g\) therefore agree for every real fresh column \(g\), by adjunction.
The actual left three-column determinant is identically zero despite the two full pure-power guards.
This construction has deterministic dependent entries and supplies no probability estimate for independent Wigner arrays.

## Current assessment
[Selected decision](#decision-mixed-area-obstruction-reviewed)

## Assessment history

### Decision mixed-area-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:31 |
| status | open |
| reason | Explicit Hermitian interpolation, a rational rank certificate and three spread real copies give a candidate counterexample to the deterministic mixed-area implication, pending independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Simultaneous pure guards and mixed-area failure](#statement) | A bounded deterministic real pair for an open set of shifts with three-dimensional full kernels, both punctured pure guards and a vanishing left area. |
| argument | [Hermitian interpolation](#argument) | Construction of the base block and exact mixed relation. |
| support | [Exact numerical certificates](#certificate) | Gaussian rational matrices, 101 reduction, two cyclic vectors, the other sector and the open parameter set. |
| support | [Three real copies](#copies) | Entire near-kernels, physical coordinate erasures and identically vanishing projected determinant. |

### Decision mixed-area-obstruction-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:35 |
| status | proved |
| reason | An exact real-symmetric realization preserves the two pure power estimates yet makes the required mixed initial volume vanish identically. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Deterministic obstruction](#statement) | The double cubic, both exact kernel spaces, punctured pure powers and a zero three-direction mixed determinant. |
| argument | [Rational construction](#argument) | The prescribed root vectors and Hermitian interpolation followed by realification. |
| support | [Exact certificate](#certificate) | Integer data, finite-field checks, kernel dimension and the two independent Krylov lists. |
| support | [Three copies and punctures](#copies) | Same-column volume vanishing on the three-dimensional left space and robustness of the pure power estimates. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0383_v1.md#double-cubic-mixed-whole-proof) | Explicit matrices, open-set calculation, realification and the boundary of the deterministic implication. |

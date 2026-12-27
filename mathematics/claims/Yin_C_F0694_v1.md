---
author: Yin
---

# Perturbations in a common algebra for shifted pairs

<a id="statement"></a>
<a id="scope"></a>
## A determinant test with the off-diagonal entries between copies

In [the singular problem of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use the [three groups, completion and fixed algebraic flag](Yin_C_F0628_v1.md#statement).
Thus
\[
  M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix},\qquad
  N_z=\begin{pmatrix}
          D-z&C\pi_{K^\perp}\\
          \pi_{L^\perp}B&Q+F_0
       \end{pmatrix},
  \qquad K=\ker Q,\quad L=\ker Q^*,
\]
with \(F_0\) the level-independent partial isometry from \(K\) onto \(L\) there.
The orders of \(D,Q,M_z\) are \(m,q,p=m+q\).
Assume \(Q(s)\) injective at the free standard semicirculars.
Let
\[
           W_j=V_j+t_j I_n,\qquad V_j^{\mathsf T}=\sigma_j V_j,\qquad
               \sigma_j\in\{1,-1\},\qquad \max_j|t_j|=o(1).
\]
The shifts can vary with size and data but must be independent of the spectral level.
Use the same signs on all occurrences of a letter.
There is no restriction on the multiplicities or upper triangular extensions, including those involving constant and noiseless types.
We construct a deterministic comparison in the presence of the ordinary tail estimates stated below.

Use the strict flag on the middle numerator and the two \(Q^*\) groups over a fixed finite extension of \(\mathbb C(z)\), with constant representatives on the constant types.
Call the positions of all nonconstant types active.
Their total channel order, counting all copies, is \(a\).
We treat \(a>0\), since for \(a=0\) the [empty comparison](Yin_C_F0627_v1.md#assembly) already has no perturbation.
Take a level-independent conjugation-invariant site space \(E\) of dimension \(o(n)\) containing the omitted axes and the individual channel images of \(K,L\).
Use one real isometry onto \(E^\perp\) on every channel, on both input and output.
We may enlarge \(E\) by at most three dimensions so that \(N=n-\dim E\) is divisible by four.
The division into pairs of the \(N\) coordinates will be used only inside the proof.

In [the channel coordinates below](#selectors), write \(U_M,V_M\) for the left and right changes on the middle block.
They are upper triangular changes of the original flag coordinates with identity diagonal blocks after the fixed initial normalization.
Use
\[
       A=U_M N_z V_M,\qquad Z=\iota^* A^{-1}\kappa ,
       \qquad D^0=\kappa^* A\iota ,
\]
where \(\iota,\kappa\) are the isometric inclusions of the \(a\) active channels on \(E^\perp\) into the changed middle input and output, respectively.
The square \(D^0\) includes all the entries between active copies, also between distinct types.
Use regular compact sets after fixed finite exclusions, with the original sheet convention.

We construct a fixed finite list of pairs of \(a\)-square matrices \(C_\nu=(C_\nu^+,C_\nu^-)\), depending on the level and the shifts, and use
\[
 \begin{aligned}
   \mathcal D(F)&=\frac12\sum_\nu
      \big(C_\nu^+\otimes F_\nu+(C_\nu^-)^{\mathsf T}\otimes F_\nu^{\mathsf T}\big),\\
   K_r(Z)&=\max_{\substack{\|F_\nu\|\le1,\ \operatorname{rank}F_\nu\le r}}
                              |\det(I+\mathcal D(F)Z)| .
 \end{aligned}                                                       \tag{1}
\]
The entries of \(F_\nu\) are independent complex variables on the original \(N\) sites in the compression.
Each pair is upper triangular in its two respective flags, with the opposite flag reversed.
Its two matrices in the first line of (1), extended by zero, belong to the [fixed unshifted active corner](#fixed).
The construction uses [bounded simultaneous words](#words) in the two orientations of the shifted three-group tuple.
Each \(C_\nu\) is a bounded sum of products
\[
                             L_j N_j T_j N_j R_j,\qquad j>0,           \tag{2}
\]
on the combined system with the same marked coefficient twice.
Here \(N_j\) is the combined noise coefficient, \(T_j\) is a map from output to input, and \(L_j,R_j\) are output and input actions.
All three maps can be taken in the respective stable noise spaces.
There is no small denominator from separating nearly equivalent types.
We give [the resulting bilinear formula](#bilinear).

Let \(\Sigma\) be the [ordinary product on the diagonal copies](Yin_C_F0627_v1.md#ordinary) of \(D^0\), excluding the final \(\ell_i\) singular values in each such copy.
Assume \(\sum_i\ell_i=o(n)\), \(\Sigma>0\), and the positive and negative logarithmic tail bounds there on these retained values.
Also assume the positive logarithmic tail bound on the compressed letters.
In each case the sum on any \(o(n)\) indices is \(o(n)\).
All bounds may be used uniformly on the same retained levels as in that comparison.
These are the ordinary input estimates for [the independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), (D-trunc) with centered strict upper entries of second absolute moment \(1/n\) and arbitrary coupling across sizes.

For a sufficiently large \(r=o(n)\), uniformly on the indicated sets where \(A\) is invertible,
\[
                 \log|\det A|+\log K_r(Z)
                       =\log\Sigma+\log B_*+o(n).                     \tag{3}
\]
Here \(B_*>0\) is the [maximum of a polynomial in inverse variables](#polynomial) on a product of coefficient unit balls without rank constraints.
Its degree in those variables is \(O(u)\), where \(u=1+p\dim E=o(n)\).
The level expressions of its coefficients have degree \(O(u)\) in fixed field generators after clearing one common denominator of degree \(O(u)\).
The ball is fixed over the levels and sheets.
The rank can likewise be chosen independently of the level, and the conclusion holds for every larger sublinear rank.
In particular the [algebraic norm comparison](#degree) and the original ordinary and free determinant identities yield the same centered potential comparison with (1) at this rank.
No matching assumption on the mark is used.
For the arrays we also have the [simultaneous logarithmic bound for the moving inverse](#stack), with the ordinary preparation there.
The comparison leaves open the smallness of this determinant maximum on the sampled arrays.
The sufficient rank from the deterministic comparison need not be bounded as \(n\) grows.

<a id="example"></a>
## Why to retain the entries between copies

Consider [the two Jordan pencils](Yin_C_F0689_v1.md#realization) of orders \(r,s\), with letter \(W=V+t I_n,\ V^{\mathsf T}=-V\).
For this illustration \(r\) denotes a block order.
Take the negative sign on this letter.
On the plus \(x-z\) and minus \(-x-z\) copies the common \(V\)-coefficient is identity.
The shifted drifts there, after adding \(zI\), give the pair
\[
                     (J_r+t I_r,\ J_s^{\mathsf T}-t I_s).
\]
At a regular point the substitution with this letter zero has inverse on the pair, and its product with the identity coefficient recovers the inverse drift.
Inverting on the pair is a bounded polynomial operation by the characteristic polynomial with nonzero constant term.
The pair is selected by the cluster near \(-1/z\), separated from the one near \(1/z\) and from zero in [the normalized noise calculation](Yin_C_F0689_v1.md#units).
For the indicated pair the polynomial algebra is
\(\mathbb C[T]/((T-t)^r(T+t)^s)\) at \(t\ne0\).
The list of powers of orders \(0,\ldots,r+s-1\) works through the collision, becoming redundant at zero.
For example \(T+t\) gives the pair \((J_r+2t I_r,J_s^{\mathsf T})\).
The diagonal term of order \(t\) is accompanied by entries of order one.
Requiring those entries separately zero gives the [loss for a pure repeated unit](Yin_C_F0689_v1.md#jets).
We use bounded lists of products in place of separate interpolation at the two nearby roots.

<a id="argument"></a>
<a id="selectors"></a>
## The moving selector on the full three groups

Use the [upper triangular order](Yin_C_F0628_v1.md#actions) for the unbordered pencil
\[
           H=\begin{pmatrix}Q^*&-P_0&0\\0&M_z&-J_0\\0&0&Q^*\end{pmatrix}.
\]
Initially make the fixed [simultaneous changes for a signed pair](Yin_C_F0653_v1.md#signed) at zero shifts.
These use the signs on coefficients and are algebraic, independent of the actual array.
One can also make the [designated noise normalization](Yin_C_F0628_v1.md#units) within the plus copy spaces, together with the transposed change on the minus side.
This last adjustment commutes with the total active input and output selectors.
Use the transformed versions of all the simultaneous maps under this adjustment.
Denote the resulting fixed pencil by \(H^f\), and its coefficients by \(A_j,\ 0\le j\le g\), including the drift \(A_0\).

On the two orientations write
\[
   N_0(t)=\operatorname{diag}\left(A_0+\sum_{j>0}t_j A_j,\
                                    (A_0+\sum_{j>0}t_j A_j)^{\mathsf T}\right),
   \qquad
   N_j=\operatorname{diag}(A_j,\sigma_j A_j^{\mathsf T})\quad(j>0).
\]
Here \(N_0(t)\) is a channel coefficient, distinct from the completed matrix \(N_z\).
This tuple on \(V\) gives exactly \(H^f(W)\) and its ordinary transpose on the full array.
Write \(\Phi\) for transpose followed by exchange of the two summands by conjugation.
Thus \(\Phi(N_j)=\sigma_j N_j\) with \(\sigma_0=1\), including the shifted drift, and \(\Phi\) reverses products.
On amplification use transpose on the auxiliary indices as well.

Recall the [substitution spaces and flip](Yin_C_F0653_v1.md#flip).
Use one substitution \(\mathcal U=\sum N_j\otimes U_j,\ U_0=I\), with the shifted drift understood, invertible on every diagonal layer at zero shifts.
The auxiliary order is fixed.
All these inverses remain bounded for small shifts on the chosen regular compacts.
With \(\mathscr R,\mathscr L\) the normalized input and output algebras and \(\mathscr Q,\mathscr T\) the spaces from input to output and output to input, their amplified versions satisfy
\[
     \mathscr L=\mathcal U\mathscr R\mathcal U^{-1},\qquad
     \mathscr Q=\mathcal U\mathscr R,\qquad
     \mathscr T=\mathscr R\mathcal U^{-1} .
\]
Subsequently use the channel spaces, obtained by taking auxiliary blocks.
Here \(\mathscr T\) denotes the full space until restricted by the active selectors.
The normalized generators on input are
\(\mathcal U^{-1}(N_j\otimes D)\) for auxiliary matrix units \(D\), including \(j=0\).
The auxiliary units themselves are present, as are the corresponding ones on output.
Thus compositions of compatible kinds give maps of the indicated kinds, with arbitrary intermediary block indices, by inserting auxiliary units.
The flip exchanges the two algebras and preserves each of the other two spaces.

By a bounded word expression we mean a sum of a fixed number of products of fixed bounded lengths using these coefficients, substitution inverses and auxiliary units, with bounded scalar coefficients on the regular compacts.
The expressions used in constructing the lists have rational dependence of bounded degree on fixed field generators and the shifts.
The flip preserves this convention.
Indeed the flipped substitution is another substitution.
Its ratio to the original one in input coordinates is an invertible normalized matrix, with bounded inverse.
The characteristic polynomial expresses this inverse by bounded coefficients, so the flipped inverse can be written using the original one.
In the same way a composition beginning and ending on input can be put in normalized input words, with the appropriate analogous conversions for the other three spaces.
The rational coefficients require only a fixed number of inversions of fixed-size matrices nonsingular at zero shifts after the stated exclusions.
The bounds are independent of rates of approach to zero.

Let \(P\) denote the numerical coordinate projection onto all active positions in both summands.
It has the same entries on input and output and \(\Phi(P)=P\).
At zero shifts it belongs to both normalized algebras by (S4) of the simultaneous changes.
Choose an input word expression for it at zero consisting of terms each containing a noise.
Evaluate at the shifted tuple.
The result is upper triangular in each flag with diagonal blocks tending to identity on active layers and to zero elsewhere.
Apply the [spectral idempotent construction](Yin_C_F0683_v1.md#units).
More explicitly use the product of characteristic polynomials on the active diagonal blocks and the product on the other diagonal blocks times the variable itself.
They approach powers of \(x-1\) and \(x\) respectively.
The polynomial congruent to one modulo the first and zero modulo the second can be chosen by the Bézout equations with bounded rational coefficients.
Its evaluation is an idempotent \(e(t)\) by the characteristic polynomial, with the desired exact diagonal blocks and \(e(0)=P\).
Its zero constant term retains the occurrence of a noise in each term.
In particular \(e(t)\) is in every power of the input noise ideal by idempotence.
The flipped output selector has the corresponding property.

Make the further input and output changes
\[
                S=e(t)P+(I-e(t))(I-P),\qquad B'=\Phi(S).
\]
These have identity diagonal blocks in each of the flags, including on the constant layers.
They and their inverses are bounded with the same degree convention.
Since \(e(t)S=SP\), the two selectors in the transformed tuple \(B' N_j S\) are the pure \(P\) on their respective sides.
The flip identities survive by reversal of products.
Use these coordinates henceforth, writing \(N_j\) and the four spaces also for the transformed objects.
This construction acts on the entire three-group pencil, respecting its triangular groups.
The middle diagonal changes on the plus copy, including the initial fixed ones, are precisely \(U_M,V_M\) used in (3).
The corresponding changes on the opposite orientation are the transposes in exchanged roles.
Word expressions in the changed tuple pull back to words on the original shifted tuple by (S7) of the flip calculation.
In particular the numerical \(P\) in such an expression denotes the transformed word for \(e(t)\) or \(\Phi(e(t))\).
No assertion that the unchanged coordinate projection belongs to the **simultaneous** algebra in the old coordinates at nonzero shifts is needed.

<a id="fixed"></a>
### The individual unshifted spaces

Let \(\mathscr R_f,\mathscr L_f,\mathscr Q_f,\mathscr T_f\) be the individual spaces of \(H^f\) at zero shifts.
Before the last changes, the plus spaces are exactly these spaces even after the scalar shifts.
Indeed shifting the drift adds a linear combination of noises.
The ratio of substitutions is an invertible element of the original normalized algebra and passing back uses the opposite shifts.
This also preserves the individual noise ideals, as in [the substitution change](Yin_C_F0653_v1.md#flip).
On the minus side the individual spaces are the transposed ones in the corresponding roles, since signs of individual noise generators can be absorbed in their substitution matrices.
Consequently \(S^+\in\mathscr R_f,\ (B')^+\in\mathscr L_f\), together with their inverses, since the four individual selectors used in the formula for \(S,B'\) belong to those algebras.
By the bimodule identities, changing by these two matrices again leaves the four individual spaces unchanged.

It follows that the plus component of any member of \(P\mathscr Q P\), and the transpose of its minus component, extended by zero to the fixed three groups, belong to
\[
               P^+\mathscr Q_f P^+
                   \ \subseteq\ \sum_{j>0} A_j\mathscr I_f,           \tag{4}
\]
where \(\mathscr I_f\) is the stable power of the input noise ideal of \(H^f\).
Indeed the right selector is in that ideal, the left selector belongs to the output algebra, and the last equality of spaces needed for the inclusion is the [first-noise calculation (2)](Yin_C_F0688_v1.md#algebra) at a stabilized power.
For inverse directions \(P\mathscr T P\) the analogous inclusion is in the individual stable maps from output to input.
The same extensions by zero are valid in the [larger fixed system with separate constant summands](Yin_C_F0632_v1.md#observations) by the pure selector argument there.
This is the fixed channel condition in [the stack test (1)](Yin_C_F0691_v1.md#statement).
It concerns the matrices themselves.
We describe the changes of the inverse and the corresponding source maps [below](#sources).

<a id="words"></a>
## An invertible direction using the same marker twice

Suppress the zero positions outside \(P\) when multiplying within these corners.
There is an invertible map \(D_*\in P\mathscr Q P\) on the active coordinates such that it and its inverse \(T_*\in P\mathscr T P\) have bounded word expressions.
Moreover \(D_*\) is a sum of the form (2).
Here \(N_j\) is always the full noise coefficient, including its entries away from the selected positions.

First work at zero shifts before the optional designated noise normalization.
For each combined class \(b\) of [the simultaneous construction (S3)](Yin_C_F0653_v1.md#signed), take an entry \((i,l)\) of the representative noise \(j\) with value \(c\ne0\).
Use the coordinate insertions \(\mathbf C_{b,k}\), extractions \(\mathbf D_{b,k}\) and multiplicity sign \(S_b\) of that construction.
For every channel coordinate \(k\) of the class, form
\[
      (\mathbf C_{b,k}\mathbf D_{b,i})\, N_j\,
      (\mathbf C_{b,l}S_b\mathbf D_{b,i})\, N_j\,
      (\mathbf C_{b,l}\mathbf D_{b,k}) .                              \tag{5}
\]
By (S4) the three multipliers are an output action, an output-to-input map and an input action, respectively, all supported on \(P\).
The middle map on the copies at coordinate \(k\) in the resulting expression is \(B_b S_b B_b\) for \(B_b=\mathbf D_{b,i}N_j\mathbf C_{b,l}\).
It is triangular in the two copy orders with diagonal entries \(c^2 S_b\), by [the marked block calculation](Yin_C_F0653_v1.md#recovery).
In particular the sum of (5) over all these classes and coordinates is invertible on the active channels, including missing partners and either sign at a fixed point.
An invertible map in the reverse space is obtained by summing \(\mathbf C_{b,k} S_b\mathbf D_{b,k}\).
Transport both constructions through the optional normalization by their two-sided change rules, preserving supports and invertibility on the active corner.

Choose expressions for these finitely many multipliers in the zero-shift words.
Evaluate them with the current coefficients, putting the corresponding pure selectors on both sides of each multiplier.
Use the same product and sum for \(D_*\), and write \(T_0'\) for the lifted reverse map.
All the expressions vary continuously from their zero-shift values uniformly on the regular compact sets.
Thus the two sums \(D_*,T_0'\) remain invertible on the active positions.
Now put
\[
                       T_*=(T_0' D_*)^{-1}T_0' .
\]
The inverse inside the formula is in the active input algebra by its characteristic polynomial with corner unit \(P\).
It is bounded with the stated word and degree properties.
This proves the assertion and puts the three multipliers in (2) in their stable spaces by the selectors.
For any bounded input word \(R\in P\mathscr R P\), \(D_*R\) has the same form by right multiplication in (5).
The marker can depend on the class but both occurrences within a term are the same.

<a id="lists"></a>
## Finite lists without inverse word matrices

Put \(\mathscr A=P\mathscr R P\), now viewed on the two active input spaces.
Take a finite list \(R_\nu\) of compressed normalized words, including the corner identity, such that any further fixed compressed word has a bounded expansion in the list.
Here and in this assertion an expansion for a fixed word has constants independent of the level on the chosen regular compacts and independent of all sufficiently small shifts.

For clarity, use as letters the channel blocks of the finitely many normalized generators and the matrix \(P\).
Apply [the polynomial module argument](Yin_C_F0688_v1.md#words) to \(P w P\) for all words \(w\), allowing the empty word.
Indeed before specialization treat the entries of all the letters as scalar indeterminates, using the same entries on every appearance of a letter.
Over the Noetherian polynomial ring their span as a module in the finite free module of matrices is finitely generated.
A finite subset of the products suffices.
All coefficients in an expansion for a further fixed word can be chosen polynomial in those entries.
This proves the assertion and applies also to products because \(P\) was included as a letter.
Word expressions with already bounded rational scalar coefficients can then be expanded by linearity.
In particular we have a generating list with uniformly bounded multiplication coefficients even if its numerical rank drops.

Define
\[
                       C_\nu=D_* R_\nu,\qquad
                       T_\nu=R_\nu T_* .                              \tag{6}
\]
They span the two map spaces of the active corner.
For the first space this follows by left multiplication by \(T_*\) and then \(D_*\), and for the second by right multiplication by \(D_*\) and then \(T_*\).
These operations preserve bounded word expressions.
Thus for any fixed finite list of bounded words in either space the required expansions in (6) have bounded coefficients.
The same is true after applying \(\Phi\).
We take the first list in (6) for (1) and the second for
\[
              \mathcal T(F)=\frac12\sum_\nu
              \big(T_\nu^+\otimes F_\nu+(T_\nu^-)^{\mathsf T}
                                                    \otimes F_\nu^{\mathsf T}\big).
                                                                        \tag{7}
\]
These definitions use no level-dependent pivot to specify the domain of the coefficient variables.

<a id="algebra"></a>
## The finite-dimensional algebra with its anti-involution

We use [the comparison with a varying algebra](Yin_C_F0692_v1.md#statement), including its [representation condition](Yin_C_F0692_v1.md#quotient).
There is a small issue in converting the two spaces of maps to one algebra.
A single invertible identification of input with output need not be fixed by the flip.
We handle it by grouping the \(N\) site coordinates into two copies of \(N'=N/2\) coordinates.
The latter number is even.
In the next calculation transpose on the two auxiliary indices is included in \(\Phi\).
Take
\[
    \mathcal B=\mathscr A\otimes M_2(\mathbb C),\qquad
    J_*=\begin{pmatrix}0&D_*\\\Phi(D_*)&0\end{pmatrix},
    \qquad X^\sharp=J_*^{-1}\Phi(X)J_* .                              \tag{8}
\]
The two by two display is on the auxiliary indices, preserving the orientation summands of the channel spaces.
The inverse of \(J_*\) has off-diagonal entries \(\Phi(T_*),T_*\) in that order.
In particular \(J_*\) is an invertible map from the doubled input to the doubled output with \(\Phi(J_*)=J_*\).
The anti-involution in (8) takes values in \(\mathcal B\) by the composition rules, reverses multiplication and squares to identity.
It is complex linear, so its extension \(\natural\) using ordinary transpose on the \(N'\) sites is exactly the corresponding formula with full site transpose.
We use just the positive sign in that comparison.

Take the representation \(\rho\) on the doubled plus inputs of order \(2a\).
It is unital, and \(\rho(X)\) and \(\rho(X^\sharp)^{\mathsf T}\) together determine \(X\).
Indeed the latter determines the minus matrix by conjugation and transposition using \(J_*^+\).
All the determinant polynomials below in fact use only the plus representation.
No determinant of the second orientation needs to be introduced.

At each numerical point use a maximum-volume basis from \(R_\nu\otimes E_{ij}\), for the auxiliary two by two matrix units \(E_{ij}\), in the span of the evaluated list.
Give this basis Euclidean coordinates.
Every listed matrix has coefficients of absolute value at most one by replacement of one basis vector at a time.
The products of listed elements have bounded expansions by the module argument.
So do the images under \(\sharp\), by (8) and the bounded conversion of compatible compositions to normalized words.
This verifies the uniform bounds for the unit, multiplication and anti-involution in these coordinates.
The representation matrices are bounded because the original finite list is bounded.
The dimension is uniformly bounded, with no bound assumed on the inverse of the coordinate map from its image.
This numerical basis is used only in applying the determinant comparison.

In the original \(N\) coordinates, take the simultaneous map \(\mathscr D^0=(D^0,(D^0)^{\mathsf T})\) in the two orientations.
In fact
\[
              \mathscr D^0=\sum_{j\ge0} (P N_j P)|_{\rm act}
                                             \otimes V_j^0,            \tag{9}
\]
where \(V_0^0=I_N\) and \(V_j^0\) is the common compression of \(V_j\) for \(j>0\).
The completion correction vanishes between the two site complements by [the kernel calculation](Yin_C_F0627_v1.md#balance).
The changing bases act only on channels, so the same vanishing holds for these bases, and the shifted drift includes all \(t_j\).
The site isometry is real, giving the second orientation in (9) by the sign relation.
In paired site coordinates set
\[
                         Y^0=J_*^{-1}\mathscr D^0 .
\]
This is in \(\mathcal B\otimes M_{N'}\) and \((Y^0)^\natural=Y^0\), since both factors \(J_*,\mathscr D^0\) are fixed by the full flip.
Its coefficient matrices are bounded linear combinations of the two by two site blocks of the \(V_j^0\), including identity.
Indeed each channel part of \(J_*^{-1}(P N_j P\otimes E_{il})\) is a bounded word expression in the doubled input corner.
We will use this fact for the first tail assumption.

<a id="unpack"></a>
### Returning to the original site coordinates

For \(X\in\mathcal B\otimes M_{N'}\) with \(X^\natural=X\) consider the plus components of the two maps
\[
                             J_* X,\qquad X J_*^{-1}.
\]
Both are fixed by the full flip, including site transpose.
They will give the perturbation and inverse variables respectively.
The following comparisons of balls hold in both cases.

* The image of the symmetric coefficient ball of radius one, with ranks at most \(k\) per basis coefficient, is contained in the corresponding list ball (1) or (7) of radius \(C\) and ranks at most \(Ck\).
* Conversely the list ball of radius one and ranks at most \(k\) lies in the corresponding image of the symmetric coefficient ball of radius \(C\) and ranks at most \(Ck\).
* Both comparisons hold also without rank constraints.

For the first assertion expand in the numerical basis.
After multiplication each of the four auxiliary blocks of each channel matrix is a bounded word expression in the appropriate space.
Use (6) to expand it with bounded coefficients.
Returning each scalar \(N'\)-square matrix to its position in the \(N\)-square matrix preserves its norm and rank.
There are boundedly many terms.
Average with the full flip, which leaves the map unchanged and gives exactly the formula of (1) or (7) on the plus side.

For the converse form the simultaneous matrix by averaging the unprojected sum in the appropriate list with its full flip.
Group its site coordinates in pairs and multiply on the left by \(J_*^{-1}\) for (1), or on the right by \(J_*\) for (7).
The resulting \(X\) satisfies \(X^\natural=X\) by (8).
Every channel expression is in the input corner with bounded expansion by the preceding calculation.
Each subblock of a site coefficient or its transpose has norm and rank at most those of that coefficient.
Since the number of terms is bounded, this gives the second assertion.
In particular the numerical choice of a maximum-volume basis affects these estimates only by fixed factors, even at a point of rank change.

<a id="polynomial"></a>
## One complementary minor expansion on the entire active square

Set
\[
           B_0=A-\kappa D^0\iota^*,\qquad
                   P_0(Y)=\det(B_0+\kappa Y\iota^*) .
\]
Here \(Y\) is any block upper triangular matrix on the \(a\) active channels and their \(N\) sites, with the blocks in the original strict flag order.
In particular \(Y\) may have entries between the copies, and the same is true of its inverse when it exists.
For an invertible such matrix there is a polynomial \(G_0\) with
\[
           P_0(Y)=\det Y\ G_0(Y^{-1}),\qquad
                            \deg G_0\le 2 b u,                        \tag{10}
\]
where \(b\) is the number of strict layers in the middle flag and \(u=1+p\dim E\).
The inverse polynomial used in (3) will give
\[
                      B_*=\max_{\|F_\nu\|\le1}
                                    |G_0(\mathcal T(F))| .             \tag{11}
\]

Here is the change to [the balance argument for the diagonal variables](Yin_C_F0628_v1.md#polynomial).
Use the same real orthonormal splitting of sites in every block, with exceptional axes on \(E\) in all channels.
Expand the determinant in minors of the inserted \(Y\).
Retain only those choices of inserted rows and columns admitting a bijection of the rows to the columns with no downward step in the flag.
The other inserted minors vanish identically on the upper triangular domain.
The retained choices can have different row and column counts in a single copy.
For any nonzero permutation term of the complementary minor of \(B_0\), complete it by such an upper triangular bijection.
Over this complete permutation, column block index minus row block index sums to zero.
Outside entries meeting the exceptional axes the completion correction is zero, so every downward step in the complete permutation must meet one of these axes.
There are at most \(2p\dim E\) entries meeting them.
Consequently at most \(2(b-1)p\dim E\) entries step strictly upward, counting the inserted part too.

On free rows and columns \(B_0\) has zero active-to-active square.
Every entry of its complementary term outside the counted entries is on a constant diagonal block.
These diagonal entries are independent of the level, because the fixed flag normalized the constant types and the moving changes have identity diagonal blocks.
Thus at most \(2bu\) entries in the term can involve the level.
Also every retained free active row of \(B_0\) uses one of the counted entries.
There are at most \(2bu\) such rows.
If the inserted minor has order \(aN-v\), there are exactly \(v\) such rows.
By [Jacobi's identity](Yin_C_F0506_v1.md#inverse) replace that whole minor by \(\det Y\) times the signed complementary minor of \(Y^{-1}\), of order \(v\).
This gives (10), with the original permutation signs included.
The argument needs upper triangularity only for \(Y\) in (10), and the resulting polynomial can be evaluated on arbitrary matrices.
In particular on the whole active square there is no need to divide by a separate determinant for each copy.

For the comparison algebra identify paired and original site coordinates by the same permutation on input and output.
Write \(\widehat X\) for the plus representation with site coefficients.
Use the polynomials
\[
       P(X)=\frac{P_0(J_*^+\widehat X)}
                       {(\det J_*^+)^{N'}},\qquad
       G(W)=G_0(\widehat W (J_*^+)^{-1}) .                             \tag{12}
\]
The channel matrices \(J_*^+\) on the arguments are repeated on \(N'\) sites.
Both arguments have the required flag order on the plus side because the normalized words, their corner products and the corner inverse are upper triangular.
For units \(X\) equation (10) gives
\[
                   P(X)=\det\widehat X\ G(X^{-1}).
\]
The degree of \(G\) in the coefficient matrices is at most \(2bu=o(n)\).
On a line of coefficient ranks at most \(k\) the matrix inside the determinant for \(P\) changes by rank at most \(Ck\).
Indeed the channel order and number of coefficient matrices are fixed or uniformly bounded.
Thus the line degree of \(P\) is at most \(Ck\) by determinant multilinearity.
Finally \(P(Y^0)=(\det J_*^+)^{-N'}\det A\) is nonzero at the points in use.
Both polynomials depend only on the indicated representation, satisfying also the [quotient condition](Yin_C_F0692_v1.md#quotient).

<a id="tails"></a>
## Ordinary products in the presence of the upper entries

Call the positive tail bound for a single matrix the condition that the sum of \(\log^+\) of its first \(k=o(n)\) decreasing singular values is \(o(n)\).
We use it also with the size \(N'\), since \(N'\) is of order \(n\).
The bound is preserved by fixed finite sums, products and compressions and by uniformly bounded factors.
For a sum, cut each term after its first \(l-1\) singular values.
The rank loss is at most the number of terms times \(l-1\), and the rest has norm at most the sum of the \(l\)-th singular values.
For a product \(D_1 D_2\), writing the product of the two remaining parts leaves rank loss at most \(2(l-1)\) since either removed factor has that individual rank bound.
The remaining norm is at most the product of the \(l\)-th singular values.
Summing the resulting \(\log^+\) inequalities with the bounded repetitions proves the assertion.
Projections and inclusions are contractions.

By (9) this proves the required coefficient tail bound for \(Y^0\) from that for the ordinary compressed letters, since the shifts are bounded and \(W_j=V_j+t_j I_n\).
It also bounds all strictly upper blocks of \(D^0\).
For the diagonal blocks use their original retained estimates from the statement, with the ordinary positive bound on the whole blocks following again from the letters.
The moving changes leave these diagonal blocks unchanged.

For each active diagonal copy replace the last \(\ell_i\) singular parameters by one in any singular bases, retaining all strictly upper entries.
Write \(D_1\) for the resulting full matrix.
Then
\[
        \operatorname{rank}(D_1-D^0)\le\ell:=\sum_i\ell_i,\qquad
                        |\det D_1|=\Sigma .
\]
Both \(D_1\) and \(D_1^{-1}\) have the positive tail bound.
Indeed on the diagonal this follows from both retained tails, and the strictly upper part gives a finite geometric sum for the inverse after diagonal inversion.
The number of blocks is fixed.
Consequently the same two bounds hold for \(X_1=(J_*^+)^{-1}D_1\) and its inverse.
Its difference from \(\widehat{Y^0}\) has rank at most \(\ell\).

Let \(\Sigma'\) be the product outside the last \(\ell\) singular values of \(\widehat{Y^0}\).
This product is positive, has both retained logarithmic tail bounds and satisfies
\[
                    \log\Sigma'=\log\Sigma
                                  -N'\log|\det J_*^+|+o(n).          \tag{13}
\]
For the lower bound on each retained singular value use \(s_j(\widehat{Y^0})\ge s_{j+\ell}(X_1)\) by the rank comparison.
For the upper bound at \(j>\ell\) use \(s_j(\widehat{Y^0})\le s_{j-\ell}(X_1)\).
The first \(\ell\) positive logarithms are controlled directly by the positive tail bound for \(\widehat{Y^0}\).
Thus the lower comparison omits just \(\ell\) logarithms of \(X_1\), and the upper one omits \(2\ell\) and adds at most \(o(n)\).
The same inequalities give the two tails on the retained indices.
This proves (13) since \(|\det X_1|=|\det J_*^+|^{-N'}\Sigma\).
The logarithm of the modulus of the volume factor in (12) contributes exactly the term \(-N'\log|\det J_*^+|\) in (13).

<a id="comparison"></a>
## Applying the comparison and removing the auxiliary grouping

All hypotheses of [the varying-algebra comparison (2)](Yin_C_F0692_v1.md#statement) now hold for (12) with the coefficient algebra (8) and the symmetric center (9).
Here \(N'=n/2-o(n)\) is even.
Use the size parameter \(\lfloor n/2\rfloor\) in that comparison, taking the two parity sequences separately if needed.
All logarithmic errors remain \(o(n)\).
Apply the result in its uniform form on the retained sets.
The numerical basis and even the dimension of the algebra can vary.
The first comparison of [the two balls](#unpack) for the inverse variable shows that the unrestricted maximum of \(|G|\) on its symmetric coefficient ball is at most \(C^{2bu} B_*\), enlarging \(C\ge1\) if necessary.
Indeed use the corresponding radius-\(C\) ball in (7) and the reversed polynomial on a common scalar multiplying the arguments.
The reverse inequality up to the same factor follows from the second comparison.
Thus the logarithms differ by \(o(n)\).
In particular \(B_*>0\) by nonvanishing in the varying-algebra comparison.

Let \(M_{\rm alg}(k)\) denote the symmetric coefficient maximum of \(|P(Y^0+F)|\) at rank \(k\) and radius one in that comparison.
Let
\[
          M_{\rm list}(r)=
           \max_{\substack{\|F_\nu\|\le1,\ \operatorname{rank}F_\nu\le r}}
                                |P_0(D^0+\mathcal D(F))|.
\]
For \(c=|\det J_*^+|^{N'}\), the same ball comparisons give, with a fixed sufficiently large integer \(C\),
\[
 \begin{aligned}
           c M_{\rm alg}(k)&\le e^{Ck} M_{\rm list}(Ck),\\
              M_{\rm list}(k)&\le e^{Ck} c M_{\rm alg}(Ck).
 \end{aligned}
\]
Scale the increments alone, since the base on the represented side is precisely \(D^0\).
On both lines the corresponding determinant degree is \(O(k)\) by the rank bound.
The upper comparison at every sublinear rank and the lower comparison at a sufficiently large one therefore give, by (13),
\[
                    \log M_{\rm list}(r)=\log\Sigma+\log B_*+o(n)
\]
for all sufficiently large \(r=o(n)\).
This means every sublinear rank at least a common sufficient sequence, as in [the uniform rank choice](Yin_C_F0692_v1.md#uniform).
The needed rank may be chosen common on a countable compact exhaustion by a sufficiently slow diagonal choice.
In fact the estimates for each fixed compact use only its fixed data bounds and its uniform tail and dimension conditions.
For the first \(j\) compacts take the maximum of the sufficient sequences there and start that step sufficiently late that the rank is below \(n/j\).
The resulting rank sequence works eventually on every fixed compact.
Finally
\[
              M_{\rm list}(r)=|\det A| K_r(Z)
\]
by the determinant identity for rectangular factors.
This proves (3).

<a id="degree"></a>
## Dependence on the spectral level

All channel lists in (6) are fixed finite formulas.
One may clear their entries and those of the changes and their inverses by one nonzero polynomial expression \(\Delta(t,z)\) in fixed field generators, of bounded degree with coefficients allowed to depend on the shifts.
The notation \(z\) in such an expression includes the choice of sheet.
Take the product of the finitely many denominators after expressing all operations as rational functions.
The denominators in this construction are nonzero at zero shifts on the regular sets, so their product is not identically zero at the shifts under consideration for all sufficiently large sizes.
It can include the fixed denominators of the initial algebraic changes.
The coordinate projection and its transpose use the common real site coordinates independent of the level.
The ordinary adjoints in \(Q^*\) conjugate only the original constant coefficients.
The simultaneous flip, the substitution identities and the projections in (1), (7) involve ordinary transpose.
Thus the formulas require no conjugation of field values.
The maximum-volume basis of the numerical algebra enters none of them.

For \(G_0\) the expansion in (10) has at most \(2bu\) possibly level-dependent entries in each term of each complementary coefficient.
Each such entry has bounded expression degree after clearing \(\Delta\), including the entries of the changed completion.
The other entries are independent of the level.
The inverse minor contributes at most \(2bu\) further entries of (7) on substituting \(\mathcal T(F)\).
Consequently one power \(\Delta^{C u}\) clears all coefficients for (11), leaving a polynomial expression of degree \(O(u)\) in the field generators.
The coefficients of this vector expression are polynomials in the entries of the list variables \(F_\nu\), with their supremum norm on the fixed product of balls.
That norm is independent of the level and the sheets.
The vector is nonzero over the field by the preceding positivity at regular invertible levels.
Apply [the algebraic norm estimate (1)](Yin_C_F0506_v1.md#statement) both to that vector and to its common denominator.
Since \(u=o(n)\), there are real \(b_n\), common to all disks and sheets, with
\[
                         \frac1n\log B_*=b_n+o(1)                    \tag{14}
\]
in all finite local powers with maximum absolute error over sheets.

For clarity the determinant maximum itself need not carry a moving denominator to power proportional to \(n\).
In the original completed coordinates the determinant is
\[
    P_0(D^0+\mathcal D(F))
     =(\det U_M\det V_M)^n
         \det\left(N_z+U_M^{-1}\kappa\mathcal D(F)\iota^* V_M^{-1}\right).
                                                                        \tag{15}
\]
The two determinants in the prefactor are channel determinants.
The moving changes have determinant one on the middle, so this is just the original common volume.
Apart from this volume, the original \(N_z\) is affine in \(z\).
The increment inside the determinant has rank at most \(C r\) on the list ball with rank bound \(r\).
Its entries have bounded degree after clearing \(\Delta\), enlarging \(\Delta\) by a bounded power if needed.
Expand in minors of that increment, dropping orders above \(Cr\) identically on the indicated ball.
Thus a denominator of degree \(O(r+1)\) suffices for the restricted expression.
The numerator has degree \(O(n)\).
Use the norm of the restricted polynomials modulo the kernel of restriction, as in [the common determinant argument](Yin_C_F0628_v1.md#joint).
The compact set of variables is again fixed across levels and sheets, and the zero increment gives nonvanishing over the field.
In particular the auxiliary determinant in (12) has disappeared entirely.
Formula (15) also makes sense at levels where \(Z\) is undefined.

With the [ordinary free limits](Yin_C_F0627_v1.md#ordinary) on the retained sets, use the [two determinant identities in the original comparison](Yin_C_F0627_v1.md#assembly) in (3).
The moving changes have not altered the diagonal pencils or the common volume.
Writing \(R=D-CQ^\dagger B\), \(l\) for the normalized free log determinant and \(\mu\) for the Brown measure there, one obtains
\[
 \begin{aligned}
    &\frac{\log|\det(R-z)|+\log K_r(Z)}n-c_n
                                     \longrightarrow m U_\mu(z),\\
    &c_n=b_n+q l(Q(s))-\sum_{i\ {\rm constant}}p_i l(M_i(s))
                         -n^{-1}\log|\det(Q+F_0)| .
 \end{aligned}                                                        \tag{16}
\]
The sum counts every constant middle copy in the chosen bases.
The deduction first gives convergence in area for the level estimates above.
For the finite local powers use the [centered exponential bounds and passage from area](Yin_C_F0506_v1.md#limit) applied to (15), its denominator, the common volume, \(\det A\) and \(\det(R-z)\) as needed.
The degree in each application is \(O(n)\).
By the maximum norm restriction only that of (15) needs to treat a variable list.
The argument applies pathwise whenever the ordinary hypotheses and limits hold, using an exhaustion of regular regions.
This yields the same interpretation of (16) with maximum absolute error over sheets as in the original comparison.
It gives no estimate of \(K_r(Z)\) by itself.

<a id="sources"></a>
## The fixed equations and the moving channel maps

There are two ways to express the perturbations in the three-group system.
In the changed coordinates they act only on the numerical active positions and the channel maps themselves satisfy (4).
In the fixed equations of \(H^f\) their extension to the auxiliary positions is explicit.
We give the formulas since using a fixed compression of the old inverse in place of \(Z\) would require an additional argument.

Write \(J\) for the numerical injection of the \(a\) active channels into the three groups.
Put
\[
            C_t=((B')^+)^{-1}J,\qquad
            R_t=J^*(S^+)^{-1},\qquad
            L_t=J^*(B')^+,\qquad L_t C_t=I_a .
\]
These act only on channels.
Then \(C_tL_t\) belongs to the fixed stable output ideal by conjugation of the fixed output selector.
For \(D\) any of \(C_\nu^+\) or \((C_\nu^-)^{\mathsf T}\), we have
\[
                       C_t D R_t=\sum_{j>0} A_j R_{Dj},
                    \qquad R_{Dj}\in\mathscr I_f .                    \tag{17}
\]
Indeed (4) gives the membership before multiplication on the left and right by these individual coordinate changes.
The space of maps is preserved by these changes.
Use the same argument for the [extension by zero to the fixed larger system](Yin_C_F0632_v1.md#observations).
One may either extend the stable selector and use the bimodule property there, or lift the words for the changes and multiply on both sides of the extension in (4).
Lifts of the changes need only agree on the original summand since the middle term is zero on the extra summands.
In this larger system (17) holds with the extended coefficients and stable ideal.
The expansion coefficients in a fixed basis can be bounded uniformly by choosing independent images spanning the fixed space and inverting a nonzero minor on the regular charts.

For an input supported on \(E^\perp\), use \(C_t\) to insert and \(R_t\) to extract in the fixed physical system, restricting the extraction again to \(E^\perp\).
At a nonsingular level this gives exactly \(Z\), by [the middle solution calculation](Yin_C_F0628_v1.md#middle) with the full triangular changes.
Indeed undoing the changes leaves the last source zero and adds in the first equation only terms with physical entries perpendicular to the individual images of \(K\).
The correction in the last unknown takes values in \(L\) and vanishes on the extraction after projection.
The partial isometry in the completion vanishes there too.
This gives the same identity for the transverse border and for the solvable unbordered source equations with the projected extraction.
The adjoint equations use \(R_t^*\) for insertion and \(C_t^*\) for extraction.
The common auxiliary columns in [the source equations (7)](Yin_C_F0632_v1.md#sources) can keep their original site maps because the kernel conditions are the same on every coordinate of the active space.

For example, in the notation of [the channel pairing for a stack](Yin_C_F0691_v1.md#pairing), replace the output witness \(J P^* w_0\) by \(L_t^* P^* w_0\), where \(P\) in this sentence is the channel similarity used in the stack.
Then multiplication of (17) by \(w_0^*P L_t\) gives the right observation using \(w_0^*P D R_t\).
For the conjugated left solution, multiplication by the fixed-algebra action \((C_t L_t)^{\mathsf T}\) gives \(L_t^{\mathsf T}\) times the conjugate of the new extraction \(C_t^*\).
These use \(L_t C_t=I_a\) without any orthogonality of the moving selectors.
They are deterministic identities for use with those equations.
We include the moving maps in the tests below.

<a id="stack"></a>
## The singular estimate for this compression

For the indicated independent arrays, take \(E\) containing the initial \(E_0\) of [the simultaneous estimate (2)](Yin_C_F0691_v1.md#statement) with the ordinary schedule there.
Then that estimate holds almost surely for \(Z\) and the stack in [the coupled rank test (2)](Yin_C_F0690_v1.md#statement) with the two slots \(\tfrac12 C_\nu^+,\tfrac12(C_\nu^-)^{\mathsf T}\), simultaneously on the regular compacts off area tending to zero, on every sheet.
The constants can depend on the compacts.
This version concerns the moving channel changes above.

Indeed return to the fixed physical tuple in the [scalar Gaussian equations](Yin_C_F0691_v1.md#sources).
Use \(E_0\) first.
Take the right main insertion \(C_t\), the left insertion \(R_t^*\), and replace the main terms of \(X(\mathbf x),Y(\mathbf y)\) by \(R_t x,C_t^* y\), respectively.
The two additional summands, their source and extraction maps and the projections on the repeated scalar sources are unchanged.
The preceding identities give the two solution formulas in these coordinates, hence (5) there for the new compressed matrix \(B=T_1^* Z S\).
For a slot \(D\) the expansion (17) holds in the fixed enlarged system, with coefficients bounded in its fixed stable actions.
The substitution in the channel pairing is precisely the one just checked.
In particular the right scalar test uses the same fixed quotient of the trace row for \(w_*^*\mathcal H_j\), now with \(w_*=L_t^*P^*w_0\) extended by zeros, and the left test reads \(\rho(C_t L_t)^{\mathsf T}\overline y\).
Here \(P\) on the witness denotes the balancing similarity.
After applying the conjugated scalar source test, the latter row gives \(\rho L_t^{\mathsf T}\overline{P^*}\,\overline V R\) with the column restriction \(R\) of that calculation.
All entries needed in the trace quotient for the left test are bounded combinations of fixed actions, since \(C_t L_t\) belongs to the stable output ideal, extended by zero using the same lifts as in (17).
Thus the two observations (7)–(8) and the [site estimates](Yin_C_F0691_v1.md#visibility) there apply with fixed spaces and thresholds.

In [the deleted row test](Yin_C_F0691_v1.md#deletion) the restricted domain can now depend on \(C_t\) through the right-hand side.
For clarity we describe how to make the count uniform.
Use the entries of \(C_t,R_t\) as extra parameters, alongside the slot matrices, similarity and witness.
For fixed parameters the restricted equations and the modified norm (10) there are still given by the revealed data.
For a common parameter description, use all vector and source variables on the restricted sites before imposing the linear equations.
Let \(H_1\) be the matrix imposing these equations including their sources.
Let \(G_1\) be the Gram matrix of (10) on the ambient variables, positive definite by invertibility of the similarity and the positive regularization there.
Every entry of both matrices has bounded real polynomial degree in a fixed number of parameters.
Their sizes are \(O(n)\).
For a column of coefficients \(a'\) of a complex linear functional its squared dual norm on the constrained domain is
\[
           \lim_{u\to+\infty}
             (a')^* \left((G_1+u H_1^* H_1)^{-1}\right)^{\mathsf T}a' .
\]
In fact after changing coordinates by \(G_1^{1/2}\) the inverse penalty converges to orthogonal projection onto the kernel of \(H_1 G_1^{-1/2}\), by the singular decomposition.
The transposition in the dual formula uses column coordinates for the linear functional.
The functional from the subtraction of the two systems still has entries of bounded degree with the new \(Y\), and the right side of the subtraction pairs the left sources with the new \(X\).
The norm and the revealed distance estimates are therefore exactly those of that test.

Use the adjugate formula in the limit.
The denominator has a strictly positive leading coefficient in \(u\) by positivity and is of degree \(O(n)\).
The entries of the adjugate divided by this determinant have finite limits by the projection formula.
For each possible denominator degree take the coefficients of this same power of \(u\) in the numerators, using zero if absent.
Testing the degree and forming the fixed-size minors after clearing this positive coefficient uses polynomially many real polynomial signs of degree \(O(n)\).
Thus the sign count on the rows and their independent copies still has size \(n^{O(1)}\), since the extra parameters are fixed in number.
This justifies the same conditioning and union bound even with a changing domain.
The [two Gaussian transfers and the area argument](Yin_C_F0691_v1.md#transfer) apply with the arrays fixed in the Gaussian tests.
The actual \(Z\) is then fixed, and the estimates for the row tests already covered every permitted value of the parameters.
Finally compression from \(E_0\) to \(E\) is by common isometries on sites, so each singular value for a given similarity can only decrease.

<a id="bilinear"></a>
## Two observations for one insertion

Let \(x=Z f,\ y=Z^{\mathsf T}g\) in the \(a\) active channels and the common site coordinates.
For a site vector \(u\) write
\[
       z_u=\binom{(I_a\otimes u^{\mathsf T})x}
                         {(I_a\otimes u^{\mathsf T})y}.
\]
Use the exchange matrix \(\mathcal J\) between the two summands, so \(\Phi(C)=\mathcal J C^{\mathsf T}\mathcal J\), and use zero extensions of these vectors to the full groups when appropriate.
For \(C=(C^+,C^-)\) in (6),
\[
       z_u^{\mathsf T}\mathcal J C z_w
        =g^{\mathsf T} Z
               \big(C^+\otimes u w^{\mathsf T}
                    +(C^-)^{\mathsf T}\otimes w u^{\mathsf T}\big)Z f .
                                                                        \tag{18}
\]
Indeed the two terms are the minus coordinate of \(z_u\) paired with the plus image of \(z_w\), and the reverse pairing after transposition.
They are exactly twice the insertion from (1) at \(F_\nu=uw^{\mathsf T}\).
For one term of (2) the left side in (18) becomes
\[
             \big(\Phi(L_j) z_u\big)^{\mathsf T}
                      \mathcal J N_j T_j N_j\big(R_j z_w\big).
\]
Here \(\Phi(L_j)\) and \(R_j\) are stable input actions of the same shifted tuple.
If \(A_j'\) denotes the changed plus coefficient, the two middle blocks of \(N_j T_j N_j\) are \(A_j' T_j^+ A_j'\) and \((A_j')^{\mathsf T} T_j^- (A_j')^{\mathsf T}\), since \(\sigma_j^2=1\).
Thus the [mixed derivative calculation](Yin_C_F0653_v1.md#mixed) uses this expression multiplied by \(\sigma_j\) when the reverse edge has weight \(\sigma_j\) times the forward one.
The sign can be absorbed in the common scalar.
All three multipliers have bounded word expressions before the common site variables are introduced.

This supplies the deterministic directions of [the rank comparison with coupled channel coefficients](Yin_C_F0690_v1.md#statement).
It does not prove that the two observed solution lists realize the multipliers with a prescribed cost on the random sample.
The derivative bounds for the indicated polynomials with shared variables still require a random estimate.

## Current assessment

[Selected decision](#decision-shifted-determinant-reviewed)

## Assessment history

### Decision shifted-determinant-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:35 |
| status | open |
| reason | The comparison uses a simultaneous algebra with the shifted drift, pairing the sites to restore an anti-involution. Its applicability to the moving compression, rank cost and degree bounds are under independent examination. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Shifted pairs](#statement) | Whole comparison for the shifted signed tuple, including the logarithmic estimate for the actual compression. |
| argument | [Proof](#argument) | Construction of the directions, determinant identity, truncation, level and stack estimates. |
| support | [Example](#example) | Interpretation of the direction containing the Jordan entries. |
| support | [Upper entries](#polynomial) | Complementary polynomial and the level degree budget. |
| support | [Stack](#stack) | Uniform bound for the moving inverse, with the fresh row domain using physical insertions. |
| support | [Bilinear expression](#bilinear) | Placement of the two marks in the insertion on the initial inverse. |
| support | [the singular problem of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Role in the Moore–Penrose comparison. |
| dependency | [three groups, completion and fixed algebraic flag](Yin_C_F0628_v1.md#statement) | Completion, affine notation and the generic strict layers. |
| dependency | [two determinant identities in the original comparison](Yin_C_F0627_v1.md#assembly) | Free and finite determinant identities in the normalization of (16), including the case of no active types. |
| dependency | [ordinary free limits](Yin_C_F0627_v1.md#ordinary) | Ordinary product and tail hypotheses and their free limits on the array application. |
| support | [the independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, second moments, diagonal assumptions and coupling. |
| dependency | [the two Jordan pencils](Yin_C_F0689_v1.md#realization) | Realized repeated pencils. |
| dependency | [the normalized noise calculation](Yin_C_F0689_v1.md#units) | Selected pair of shifted blocks at the marked noise. |
| dependency | [loss for a pure repeated unit](Yin_C_F0689_v1.md#jets) | Scope of the cost obstruction. |
| dependency | [upper triangular order](Yin_C_F0628_v1.md#actions) | Three groups and the normalized algebras at a common substitution. |
| dependency | [the simultaneous construction (S3)](Yin_C_F0653_v1.md#signed) | Paired units and the flip-compatible choice of coordinates at zero shifts. |
| dependency | [designated noise normalization](Yin_C_F0628_v1.md#units) | Optional choice within each repeated class. |
| dependency | [the substitution change](Yin_C_F0653_v1.md#flip) | Bimodule properties, change of substitution and reversal of products. |
| dependency | [spectral idempotent construction](Yin_C_F0683_v1.md#units) | Selection at small shifts by separated clusters. |
| dependency | [first-noise calculation (2)](Yin_C_F0688_v1.md#algebra) | Stable power inclusion in the fixed channel system. |
| dependency | [extension by zero to the fixed larger system](Yin_C_F0632_v1.md#observations) | Lifting through the additional summands. |
| dependency | [the simultaneous estimate (2)](Yin_C_F0691_v1.md#statement) | Logarithmic test, geometry and the repeated channel stack. |
| dependency | [the marked block calculation](Yin_C_F0653_v1.md#recovery) | Two appearances of one nonzero entry and invertibility on the copies. |
| dependency | [the polynomial module argument](Yin_C_F0688_v1.md#words) | Uniform expansion of finite lists by polynomial modules. |
| dependency | [the varying-algebra comparison (2)](Yin_C_F0692_v1.md#statement) | Determinant comparison at sublinear coefficient rank. |
| dependency | [quotient condition](Yin_C_F0692_v1.md#quotient) | Representation and quotient conventions. |
| dependency | [the kernel calculation](Yin_C_F0627_v1.md#balance) | Vanishing of the completion on common site complements. |
| dependency | [the balance argument for the diagonal variables](Yin_C_F0628_v1.md#polynomial) | Balance of rows and columns away from the exceptional axes. |
| dependency | [Jacobi's identity](Yin_C_F0506_v1.md#inverse) | Complementary minors in the full square. |
| dependency | [the uniform rank choice](Yin_C_F0692_v1.md#uniform) | Common sublinear rank schedule. |
| dependency | [the algebraic norm estimate (1)](Yin_C_F0506_v1.md#statement) | Algebraic expressions in fixed variables and their norms. |
| dependency | [the common determinant argument](Yin_C_F0628_v1.md#joint) | Restriction to polynomial functions on the product of low-rank balls. |
| dependency | [centered exponential bounds and passage from area](Yin_C_F0506_v1.md#limit) | Passage to local powers off the excluded levels. |
| dependency | [the middle solution calculation](Yin_C_F0628_v1.md#middle) | Compression of the projected solution of the three-group equations. |
| dependency | [the source equations (7)](Yin_C_F0632_v1.md#sources) | Extra source equations and Gaussian projections for the two kernels. |
| dependency | [the channel pairing for a stack](Yin_C_F0691_v1.md#pairing) | The paired channel witnesses and the fixed trace observations. |
| dependency | [the rank comparison with coupled channel coefficients](Yin_C_F0690_v1.md#statement) | Stack convention and the position of the similarity. |
| dependency | [scalar Gaussian equations](Yin_C_F0691_v1.md#sources) | Frame and solution identities with the altered sources. |
| dependency | [site estimates](Yin_C_F0691_v1.md#visibility) | Site estimates through the fixed quotient positions. |
| dependency | [the deleted row test](Yin_C_F0691_v1.md#deletion) | Polynomial sign count and simultaneous conditional deletions with the changed domain. |
| dependency | [two Gaussian transfers and the area argument](Yin_C_F0691_v1.md#transfer) | Uniform Gaussian estimates and exceptional area. |
| dependency | [mixed derivative calculation](Yin_C_F0653_v1.md#mixed) | Order and signs in the two products. |

### Decision shifted-determinant-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:44 |
| status | proved |
| reason | The independent review verifies the paired coefficient algebra, the polynomial on the whole active square and its degree after the volume is separated. It also checks the simultaneous row test with moving source maps at all ranks of the restricted equations. The comparison and the insertion identity follow for the stated shifts and ordinary products. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Shifted pairs](#statement) | Whole comparison for the shifted signed tuple, including the logarithmic estimate for the actual compression. |
| argument | [Proof](#argument) | Construction of the directions, determinant identity, truncation, level and stack estimates. |
| support | [Example](#example) | Interpretation of the direction containing the Jordan entries. |
| support | [Upper entries](#polynomial) | Complementary polynomial and the level degree budget. |
| support | [Stack](#stack) | Uniform bound for the moving inverse, with the fresh row domain using physical insertions. |
| support | [Bilinear expression](#bilinear) | Placement of the two marks in the insertion on the initial inverse. |
| support | [the singular problem of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Role in the Moore–Penrose comparison. |
| dependency | [three groups, completion and fixed algebraic flag](Yin_C_F0628_v1.md#statement) | Completion, affine notation and the generic strict layers. |
| dependency | [two determinant identities in the original comparison](Yin_C_F0627_v1.md#assembly) | Free and finite determinant identities in the normalization of (16), including the case of no active types. |
| dependency | [ordinary free limits](Yin_C_F0627_v1.md#ordinary) | Ordinary product and tail hypotheses and their free limits on the array application. |
| support | [the independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, second moments, diagonal assumptions and coupling. |
| dependency | [the two Jordan pencils](Yin_C_F0689_v1.md#realization) | Realized repeated pencils. |
| dependency | [the normalized noise calculation](Yin_C_F0689_v1.md#units) | Selected pair of shifted blocks at the marked noise. |
| dependency | [loss for a pure repeated unit](Yin_C_F0689_v1.md#jets) | Scope of the cost obstruction. |
| dependency | [upper triangular order](Yin_C_F0628_v1.md#actions) | Three groups and the normalized algebras at a common substitution. |
| dependency | [the simultaneous construction (S3)](Yin_C_F0653_v1.md#signed) | Paired units and the flip-compatible choice of coordinates at zero shifts. |
| dependency | [designated noise normalization](Yin_C_F0628_v1.md#units) | Optional choice within each repeated class. |
| dependency | [the substitution change](Yin_C_F0653_v1.md#flip) | Bimodule properties, change of substitution and reversal of products. |
| dependency | [spectral idempotent construction](Yin_C_F0683_v1.md#units) | Selection at small shifts by separated clusters. |
| dependency | [first-noise calculation (2)](Yin_C_F0688_v1.md#algebra) | Stable power inclusion in the fixed channel system. |
| dependency | [extension by zero to the fixed larger system](Yin_C_F0632_v1.md#observations) | Lifting through the additional summands. |
| dependency | [the simultaneous estimate (2)](Yin_C_F0691_v1.md#statement) | Logarithmic test, geometry and the repeated channel stack. |
| dependency | [the marked block calculation](Yin_C_F0653_v1.md#recovery) | Two appearances of one nonzero entry and invertibility on the copies. |
| dependency | [the polynomial module argument](Yin_C_F0688_v1.md#words) | Uniform expansion of finite lists by polynomial modules. |
| dependency | [the varying-algebra comparison (2)](Yin_C_F0692_v1.md#statement) | Determinant comparison at sublinear coefficient rank. |
| dependency | [quotient condition](Yin_C_F0692_v1.md#quotient) | Representation and quotient conventions. |
| dependency | [the kernel calculation](Yin_C_F0627_v1.md#balance) | Vanishing of the completion on common site complements. |
| dependency | [the balance argument for the diagonal variables](Yin_C_F0628_v1.md#polynomial) | Balance of rows and columns away from the exceptional axes. |
| dependency | [Jacobi's identity](Yin_C_F0506_v1.md#inverse) | Complementary minors in the full square. |
| dependency | [the uniform rank choice](Yin_C_F0692_v1.md#uniform) | Common sublinear rank schedule. |
| dependency | [the algebraic norm estimate (1)](Yin_C_F0506_v1.md#statement) | Algebraic expressions in fixed variables and their norms. |
| dependency | [the common determinant argument](Yin_C_F0628_v1.md#joint) | Restriction to polynomial functions on the product of low-rank balls. |
| dependency | [centered exponential bounds and passage from area](Yin_C_F0506_v1.md#limit) | Passage to local powers off the excluded levels. |
| dependency | [the middle solution calculation](Yin_C_F0628_v1.md#middle) | Compression of the projected solution of the three-group equations. |
| dependency | [the source equations (7)](Yin_C_F0632_v1.md#sources) | Extra source equations and Gaussian projections for the two kernels. |
| dependency | [the channel pairing for a stack](Yin_C_F0691_v1.md#pairing) | The paired channel witnesses and the fixed trace observations. |
| dependency | [the rank comparison with coupled channel coefficients](Yin_C_F0690_v1.md#statement) | Stack convention and the position of the similarity. |
| dependency | [scalar Gaussian equations](Yin_C_F0691_v1.md#sources) | Frame and solution identities with the altered sources. |
| dependency | [site estimates](Yin_C_F0691_v1.md#visibility) | Site estimates through the fixed quotient positions. |
| dependency | [the deleted row test](Yin_C_F0691_v1.md#deletion) | Polynomial sign count and simultaneous conditional deletions with the changed domain. |
| dependency | [two Gaussian transfers and the area argument](Yin_C_F0691_v1.md#transfer) | Uniform Gaussian estimates and exceptional area. |
| dependency | [mixed derivative calculation](Yin_C_F0653_v1.md#mixed) | Order and signs in the two products. |
| review | [Independent review](../audits/reviews/Yin_R_F0698_v1.md#finding) | Independent review of the determinant comparison and the moving compression for shifted signed letters. |

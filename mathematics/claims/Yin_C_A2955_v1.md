---
author: Yin
---

# Retaining the entire singular law under a tree extension with left inverses on coefficient spaces

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I applied the two incidence estimates of [C2865](Yin_C_A2865_v1.md#the-two-incidence-estimates) on 1 January 2027 UTC.
The input here may be nonnormal and singular.
It acts directly on a summand of full original trace size, without first passing to its Gram matrix.
The other summand is boundedly invertible.
The tree part is multiplied by a large Laurent polynomial whose two outer coefficients are units, to retain a section over every abelian group.
This will allow changes of the cubic construction in [C2930](Yin_C_A2930_v1.md#finite-vectors-and-common-input-slots) without adding singular values arbitrarily close to zero through an auxiliary cyclic factor.

## Statement

### Law and inverses

Let \(T\in M_k(\mathbb ZG)\) for any discrete group \(G\), with left convolution on sites and the regular trace summed on matrix diagonals.
Assume each row and each column has at most \(b\) terms, counting signed unit occurrences, where \(b\ge1\) is an integer.
Thus the total coefficient sum can be as large as \(kb\).
Fix a rational \(p_0\) with \(1\le p_0<2\).
There are computable \(r\ge4,\ v=r+1,\ J\ge3\), with \(r\) depending only on \(p_0\) and \(J\) only on \(p_0,b\), for the matrix
\[
 \begin{split}
   D&=(a_{ij})_{1\le i\le r,\,1\le j\le v},
       \quad C=J+w+w^{-1},\\
   H&=(D^*D)\otimes C\otimes I_k + I_v\otimes I\otimes T               \tag{1}
 \end{split}
\]
over \(F_{rv}\times\langle w\rangle\times G\), with \(a_{ij}\) the free generators and \(w\) infinite cyclic.
Put \(B=rv(J+2)+b\).
All of the following hold.

1. Each row and column of \(H\) has at most \(B\) signed occurrences.
   For the singular laws of total masses \(vk,k\) one has
   \[
        \mu_H=\mu_T+\rho,\qquad
                  \rho([1,B])=\rho(\mathbb R)=rk.                    \tag{2}
   \]
   In particular the nullities agree, bounded invertibility is equivalent, and
   \[
          \mathcal P(T)\le\mathcal P(H)
                     \le\mathcal P(T)+rk\log B
   \]
   for the omitted-zero logarithms, including divergence.
2. Each of \(H,H^*\) has a bounded linear left inverse on every coefficient space \(\ell^p\) for \(1\le p\le p_0\), with a norm bound depending effectively only on \(p_0,b\).
   The coefficient norm counts all types and sites together.
   For each orientation the same matrix of coefficients works for all those \(p\).
   These left inverses need not commute with the group action.
3. For each of \(H,H^*\) there is a row-finite integral right inverse acting on all configurations with values in any abelian group.
   Here row-finite means every output of the inverse is a finite integer combination of inputs.
   Both orientations therefore have integral left inverses on every finite column restriction, retaining all touched rows.
   The integral and bounded inverses need not be the same.

At fixed \(p_0\) these assertions keep all small singular values with the original trace and give bounds independent of \(k\) at fixed local degree \(b\).
In [C2764](Yin_C_A2764_v1.md#left-inverses) the hypothesis of Hilbert space injectivity permits every \(p<2\) for one operator with bounds allowed to depend on the input.
Here \(p_0\) is chosen before the extension and no injectivity hypothesis is imposed.

### Coefficients in a single list of signed positions

One can also make the signs of the occurrences and their row and column positions independent of the input.
For this variant take the direct product with \(F(u_1,u_2)\) and use as input in (1)
\[
        T'=T\Lambda,\qquad
        \Lambda=4-u_1-u_1^{-1}-u_2-u_2^{-1}.
\]
Take \(8b\) in place of \(b\) in the choice of constants.
Then (2) holds with \(\mu_{T'}\) in place of \(\mu_T\).
Its first summand has the law of products of the singular values of \(T\) with an independent variable in \([1/2,8]\).
The logarithm contributed by the replacement on this summand is between zero and \(k\log 8\), and the other properties above hold for this variant.
Padding by zeros in the form of canceling terms is permitted.
The number of positions per row and column for the fixed list can depend on \(k,b,p_0\).

## Argument

### Left inverses of the incidence maps

Use the forest of C2865 with degree \(r\) on the columns, \(v\) on the rows.
Its edges are the entries of \(D\) acting by translations of the first factor.
Orient towards an end in each component, with one parent at each vertex.
Put \(d=r-1,\ e=v-1\).
Choose \(r\) large enough for
\[
  \alpha=d^{1/p_0}-e^{1-1/p_0}>0,\qquad
  \beta=e^{1/p_0}-d^{1-1/p_0}>0.
\]
This is possible since \(d/e\to1\) and \(1/p_0>1-1/p_0\).
The inequalities are decidable by taking integer powers.

For \(D\) use the decomposition \(D=P+S\) of C2865 (5), copying a parent column to its \(d\) child rows in \(P\), and summing child columns at each row in \(S\).
Write \(L\) for the average over the \(d\) child rows of each column.
Then for \(1\le p\le p_0\)
\[
      LP=I,\qquad
      \|L\|_{p\to p}\le d^{-1/p},\qquad
      \|S\|_{p\to p}\le e^{1-1/p}
\]
by Hölder's inequality and disjointness of the sets of children.
The extra site coordinates pass through unchanged.
It follows that \((I+LS)^{-1}L\) is a left inverse of \(D\), of norm at most \(\alpha^{-1}\), by the geometric series.
Interchange rows and columns for \(D^*\) to obtain the bound \(\beta^{-1}\) for its left inverse.
All matrices and the approximating series are independent of \(p\).

Put \(\lambda=(\sqrt e-\sqrt d)^2\) and choose an integer \(J\ge3\) satisfying
\[
                (J-2)\min(\lambda,\alpha\beta)>b+1 .
\]
This is effective by approximation from below to positive numbers.
On the whole coefficient range, \(C^{-1}\) is given by the geometric series after factoring out \(J\), of norm at most \(1/(J-2)\).
For the first summand of (1) these three inverses, applied in the reverse order of the factors, give a left inverse \(L_0\) with
\[
                \|L_0\|_{p\to p}\le ((J-2)\alpha\beta)^{-1}.
\]
Write \(T_0=I_v\otimes I\otimes T\).
Both \(T_0,T_0^*\) have norm at most \(b\) for every \(1\le p<\infty\), by the row sum bound to the power \(p-1\) and the column sum bound to the power one on summing \(p\)-th powers.
Thus \((I+L_0T_0)^{-1}L_0\) is a left inverse of \(H\), of norm below one.
The first summand of (1) is selfadjoint, so replacing \(T_0\) by \(T_0^*\) gives the same conclusion for \(H^*\).
The geometric series converge in each of the indicated operator norms and give the same values on finitely supported columns, hence the same coefficients.

### The two spectral summands

On Hilbert space, by C2865 the kernel projection of \(D\) has summed trace one, and on its complement \(D^*D\) has spectrum in \([\lambda,rv]\).
Here the first assertion uses \(DD^*\ge\lambda I\) and polar decomposition, with the [zero-atom comparison in C2865](Yin_C_A2865_v1.md#the-two-incidence-estimates) giving the corresponding tree normalization.
Both summands in (1) reduce along this projection.
On its range the law is the original singular law of \(T\) since all other traces on that summand have total mass one.
On its complement the first summand is positive with lower bound \(\lambda(J-2)>b+1\).
Adding \(T_0\) leaves a boundedly invertible operator with least singular value above one by the norm bound and geometric inversion.
The row and column counts follow by listing \(rv\) occurrences for \(D^*D\) at each column and at each row, before collection.
They give the upper norm bound \(B\).
This proves (2) and all the assertions in part 1.

### An integral solution at every output

For any abelian coefficient group the equation \(Cz=y\) on a copy of the cyclic factor has a row-finite integral solution operator.
Set \(z_0=z_1=0\) and use
\[
                     z_{m-1}+Jz_m+z_{m+1}=y_m .
\]
Solve forward from \(m=1\) and backward from \(m=0\).
Each value needs finitely many steps and both leading coefficients for these recursions are units.

Now root each incidence tree at a column as in [C2865 (6)](Yin_C_A2865_v1.md#lifting-by-signed-copies).
Treat the other factors and the \(k\) types as fields at each vertex.
For a prescribed output \(y\) on columns let \(f\) be the desired input and introduce a row field \(z\).
At a column \(x\) starting from \(f_x=0\) at each root, prescribe
\[
        \sum_{u\text{ child of }x} z_u
                        =y_x-T f_x-z_{\rm parent\ of\ }x ,
\]
where the parent term is absent at the root.
Use the first child for the entire right side and zeros on the others.
At a row \(u\) use the cyclic solution above with right side \(z_u\), calling the answer \(h_u\), and prescribe
\[
            \sum_{x\text{ child of }u} f_x=h_u-f_{\rm parent\ of\ }u
\]
by the same first-child rule.
Thus \(C D f=z\) and \(D^*z+T_0 f=y\).
The recursion is row-finite by induction on depth, using finite propagation of \(T\) and row-finiteness of the cyclic solution.
The same construction works for the adjoint with \(T^*\).
These are integral identities, since the maps use only integer linear combinations and work also over the integers.
For a finite set of rows, restrict the right inverse to the touched columns and that set of output indices.
The product remains the identity.
Applying this fact to the opposite orientation and transposing proves the assertion for finite column restrictions.

### Fixing the signed positions

The [free tree estimate of C1483](Yin_C_A1483_v1.md#the-spectral-gap-at-the-ends) puts \(\Lambda\) between \(4-2\sqrt3>1/2\) and \(4+2\sqrt3<8\).
The law of \(W=4-\Lambda\) is symmetric by alternating the signs of the tree vertices, preserving the root vector.
Consequently
\[
               \tau\log\Lambda=\tfrac12\tau\log(16-W^2)
                                  \ge\tfrac12\log4 .
\]
The product trace gives the asserted independent law and adds the trace rank of \(T\) times \(\tau\log\Lambda\) to the omitted logarithm.
This applies also with divergence by boundedness of \(\log\Lambda\).
The local degree bound multiplies by at most eight.
For each entry take \(b\) places for signed unit occurrences of \(T\).
In each place write four positive and four negative terms in the same fixed positions.
A term \(x\) gives four positive occurrences of \(x\) paired with negatives at \(x u_1,x u_1^{-1},x u_2,x u_2^{-1}\).
For \(-x\) exchange the two lists of labels.
An empty place uses four canceling identity pairs.
The tree part is already fixed.
All operator bounds use the actual matrix after ignoring these canceling pairs.
This establishes the variant.

## Current assessment

[Selected decision](#decision-reviewed-tree-extension)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T20:40 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A direct spectral summand, left inverses on a prescribed range of coefficient norms, integral solutions on all configurations and the version with a fixed list of signs and positions. |
| argument | [Argument](#argument) | Tree incidence comparisons in complementary directions, simultaneous geometric inverses, the two outer cyclic recursions and a free Laplacian with controlled positive log integral. |
| dependency | [C2865](Yin_C_A2865_v1.md#decision-reviewed-signed-lifts) | The incidence forest and both of its norm estimates, the trace of the kernel projection and the alternating recursion. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Regular norm bound for the free adjacency in the variant with fixed signs. |
| support | [C2930](Yin_C_A2930_v1.md#decision-reviewed-cubic-template) | Earlier encoding of a common list of input positions using the cyclic difference. |
| support | [C2764](Yin_C_A2764_v1.md#decision-reviewed-left-inverses) | Comparison with left inverses at every exponent below two for an injective input. |

### Decision reviewed-tree-extension

| Field | Value |
| --- | --- |
| date | 2027-01-01T20:44 |
| status | proved |
| reason | The tree kernel gives the input singular law with weight one and the other summand stays above one. The two cyclic recursions give row-finite integral sections separately from the geometric left inverses. R2945 checks all estimates including the dependence of the summed log correction on the input size and the fixed-position variant. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A direct spectral summand, left inverses on a prescribed range of coefficient norms, integral solutions on all configurations and the version with a fixed list of signs and positions. |
| argument | [Argument](#argument) | Tree incidence comparisons in complementary directions, simultaneous geometric inverses, the two outer cyclic recursions and a free Laplacian with controlled positive log integral. |
| dependency | [C2865](Yin_C_A2865_v1.md#decision-reviewed-signed-lifts) | The incidence forest and both of its norm estimates, the trace of the kernel projection and the alternating recursion. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Regular norm bound for the free adjacency in the variant with fixed signs. |
| support | [C2930](Yin_C_A2930_v1.md#decision-reviewed-cubic-template) | Earlier encoding of a common list of input positions using the cyclic difference. |
| support | [C2764](Yin_C_A2764_v1.md#decision-reviewed-left-inverses) | Comparison with left inverses at every exponent below two for an injective input. |
| review | [R2945](../audits/reviews/Yin_R_A2945_v1.md#finding) | Independent review of both orientations, signed positions, arbitrary kernels, coefficient norms, integral sections and the law with summed trace. |

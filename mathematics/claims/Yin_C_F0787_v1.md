---
author: Yin
---

# Completing unit phases on a common set of rows

<a id="statement"></a>
## A uniform completion and its description by short lists

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) the estimates on a small pool of sites may still miss a fixed small fraction of that pool separately for each input outside it.
Choosing a common row by averaging those losses can discard too many of the outside inputs.
We give a deterministic completion in a form that permits algebraic parameter counts.
A development agent for Yin obtained the product estimates and the choice of common blocks on 2026-12-27.

Take a set \(I\) of \(M\) sites and rows \(Y_i\in\mathbb C^d\), where \(d\) is fixed.
We view \(Y_i z\) as row times column without conjugating the variables.
Put \(r=d+1\) and for unit scalars \(q_i\) write
\[
                        v_i(q)=(q_i,Y_i).
\]
There are two assertions.

1. For a sufficiently small fixed \(\epsilon>0\) there is a subset \(I_*\) missing at most \(C_d\epsilon M\) sites, depending only on the ordinary rows \(Y_i\).
   For **every** unit list \(q\) one can choose units \(\widehat q_i\) on \(I_*\) such that, simultaneously for all \(c,z\) and \(t\ge0\),
   \[
        |q_i c+Y_i z|\le t\text{ off at most }\epsilon M\text{ sites}
          \quad\Longrightarrow\quad
        |\widehat q_i c+Y_i z|\le C_d t\qquad(i\in I_*).               \tag{1}
   \]
   The new list can be taken equal to the old one except at most \(r\epsilon M\) sites of \(I_*\).
   We give also [the consequence for a fitted unit profile](#fit).
2. Suppose \(c_0 n\le M\le n\) for fixed \(c_0>0\) and take at most \(n\) unit lists \(q^k\), indexed by outside labels \(k\).
   For any sufficiently small fixed \(\epsilon_1>0\) there is \(\epsilon_0>0\), depending only on the dimension and \(\epsilon_1\), with the following property.
   There is a common \(I_*\) missing at most \(C_d\epsilon_1 M\) sites and, for \(i_0\in I_*\), unit choices \(\widehat q_{i_0 k}\) such that
   \[
     \left.
       \begin{array}{c}
         B_k \text{ an independent list of at most }r\text{ rows},\\
         v_i(q^k)\in L H(B_k)
                    \text{ off at most }\epsilon_0 M\text{ sites}
       \end{array}
     \right\}
     \ \Longrightarrow\
       (\widehat q_{i_0 k},Y_{i_0})\in C'_d L H(B_k) .                \tag{2}
   \]
   Here \(L>0\), \(H(B)\) is the set of combinations with coefficient moduli at most one, and the rows of \(B_k\) can be arbitrary in \(\mathbb C^r\).
   The conclusion holds for **every** such covering list with the same completed row.
   The phases can be chosen [by rational formulas](#code) of bounded degree at each label, using known \(q^k\)'s, the row \(Y_{i_0}\) and \(O(\log n)\) other common rows \(Y_i\), and their conjugates.
   All the discrete choices for a fixed \(i_0\), including the choice of the common rows, cost \(\exp(O(n))\) possibilities.
   In particular the phases need not depend on which covering lists subsequently succeed.

The completed units in the two assertions may differ.
The rational description is claimed for (2).
For \((1,\bar q_i Y_i)\) one takes the same completion followed by multiplication of that entire row by the reciprocal unit, which preserves absolute coefficient bounds.

<a id="argument"></a>
## Controlling a phase by two ordinary products

Let
\[
               \mathscr P=\operatorname{span}_{\mathbb C}
                            \{1,Y_a,Y_a\bar Y_b:1\le a,b\le d\}
\]
where the functions \(Y_a\) are the columns of the row list.
Apply [the profile extension estimate](Yin_C_F0757_v1.md#profiles) on this space with allowance \(\lfloor 2\epsilon M\rfloor\).
It gives \(I_*\) of the stated size with a fixed factor \(C_0\) from a bound off the allowed exceptions to a bound everywhere on \(I_*\).
For any two witnesses \((c,z),(c',z')\) for the left side of (1) at \(t=1\), write \(f_i=Y_i z,\ f'_i=Y_i z'\).
On \(I_*\),
\[
 \left||f_i|^2-|c|^2\right|\le C_0(2|c|+1),\qquad
       |c f'_i-c'f_i|\le C_0(|c|+|c'|) .                           \tag{3}
\]
Indeed off the corresponding failures use \(\big||f_i|-|c|\big|\le1\) for the first bound.
For the second subtract the two expressions after multiplying respectively by \(c',c\).
These products belong to \(\mathscr P\).
In particular \(\big||f_i|-|c|\big|\le C_2\) everywhere on \(I_*\), by division by \(|f_i|+|c|\) for \(|c|\ge1\) and the squared estimate for smaller \(|c|\).

We record how to choose a single unit at a given \(i\in I_*\) for a family of these witnesses.
Suppose one member has \(|c|\) at least \(1/K\) of the largest modulus, for a fixed \(K\ge1\).
If this \(|c|\) is below a sufficiently large fixed bound, every \(|c'|+|f'_i|\) is bounded by the preceding estimate, so any unit suffices.
Otherwise put \(x=-f_i/c\).
Then
\[
     \big||x|-1\big|\le C_2/|c|,\qquad
             |x c'+f'_i|\le C_0(1+K).
\]
Any unit within \(O(1/|c|)\) of \(x\) gives a fixed bound for every witness in the family.
An explicit rational choice is [given below](#code).

For (1) truncate the coefficient ball at radius \(j\) and maximize \(|c|\) among its witnesses, a compact set because failure of the premise requires more than \(\epsilon M\) strict inequalities.
Take \(K=1\).
Use the chosen units and pass at fixed size to a common converging subsequence as the truncation increases.
The bound holds for every witness by eventual inclusion.
Before this operation keep \(q_i\) unchanged on the good sites of the profile extension for \(\operatorname{span}\{q,Y_1,\ldots,Y_d\}\) at allowance \(\lfloor\epsilon M\rfloor\).
That extension gives (1) directly on those sites and misses at most \(r\epsilon M\).
Scaling proves (1) at positive threshold, and a decreasing limit proves it at zero.

<a id="fit"></a>
### A prescribed site profile and level dependence

For an extra column \(\bar h_i\) of unit values included in \(Y_i\), suppose
\(|q_i-\xi\bar h_i|\le u\) off \(\epsilon M\) sites, with \(\xi\) a unit.
Apply (1) with \(c=1\) and \(Y_i z=-\xi\bar h_i\).
Then \(|\widehat q_i-\xi\bar h_i|\le C_d u\) everywhere on \(I_*\).
Equivalently if only \(h_i\) is included, use (1) on the conjugated units with \(Y_i z=-\bar\xi h_i\), and conjugate the completion back.
For an equation with \(c+q_i f_i\) one multiplies by \(\bar q_i\) first, so that exactly this last convention applies.

If the rows depend on a spectral level, the product extension giving \(I_*\) can be taken independently of level whenever every function tested in \(\mathscr P\), after multiplication by a common scalar profile bounded above and away from zero, belongs to a prescribed space of fixed bounded dimension independent of level.
Apply the extension to that space and undo the multiplication.
The constants can then depend also on these bounds and this dimension.
The exceptional rows on which a given list is changed can still depend on the level.
For instance for entries of a local inverse one can clear the determinant and its conjugate in the products, with bounded local inverses on the prescribed compact region.
Only the values at a given level are being tested here.

<a id="blocks"></a>
## Blocks of rows for the description at many labels

For (2) use the ordinary product extension at \(\epsilon_1\) in place of \(\epsilon\), without yet choosing any phases.
For each \(k\) apply the profile extension on \(\operatorname{span}\{q^k,Y_1,\ldots,Y_d\}\) at \(\lfloor\epsilon_0 M\rfloor\) to get \(I_k\subset I\) missing at most \(r\epsilon_0 M\).
Take \(r\epsilon_0<\epsilon_1/4\).
If \(B_k\) meets the premise of (2), every row \(v_i(q^k)\) on \(I_k\) belongs to \(2r L H(B_k)\).
Indeed any linear functional vanishing on \(B_k\) vanishes on the covered rows and hence on \(I_k\).
Each coordinate functional on the span of \(B_k\) extended to the full space is bounded by \(L\) on the covered rows and therefore by \(2rL\) on \(I_k\).

Choose blocks of a fixed number \(s\) of indices in \(I\) as follows.
For each \(k\) we want one entire block in \(I_k\), with an independent sublist \(B^0_k\) of its \(v_i(q^k)\)'s representing all but \(\epsilon_1 M\) rows on \(I\) with coefficient moduli at most one.
Draw independent uniform indices with replacement in each block.
For any fixed \(k\) the probability of the block lying in \(I_k\) is at least \((1-r\epsilon_0)^s\).
Conditioned on this inclusion the draws are independent uniform on \(I_k\).
A maximum-volume basis of the drawn rows represents all those draws within the unit bounds.
If it misses more than \(\epsilon_1 M/2\) rows of \(I_k\), every other draw avoided those misses.
Choosing the basis positions first gives probability at most
\[
             \sum_{j=0}^r\binom{s}{j}
                              (1-\epsilon_1/2)^{s-j}.
\]
Take \(s\) sufficiently large that this is below \(1/2\).
A success then gives the desired bound on all of \(I\) after adding the loss to \(I_k^c\).
Thus the first successful block number for each label has a geometric tail with fixed parameters.
By a union bound for the maximum and Markov's inequality for the sum, there is a common sequence of \(O(\log n)\) blocks with successful numbers summing to \(O(n)\).
This needs no independence of successes at different labels.
All choices use the lists \(q^k,Y\) and do not involve \(B_k\).

<a id="code"></a>
## Unit choices with bounded local rational degree

At a fixed \(k\) consider the coefficient columns \((c,z)\) for which
\[
                     \left\|B^0_k\binom{c}{z}\right\|_\infty\le1 .     \tag{4}
\]
For these witnesses \(|q_i^k c+Y_i z|\le r\) on the represented rows, missing at most \(\epsilon_1 M\).
Thus after dividing by \(r\) they satisfy (3) on \(I_*\).

If the kernel of \(B^0_k\) contains a vector with \(c=1\), choose such a vector \((1,z)\) by a nonsingular minor.
Then \(Y_i z=-q_i^k\) on every represented row.
Consequently \(|Y_{i_0}z|=1\) by the product extension at zero error.
Use \(\widehat q_{i_0 k}=-Y_{i_0} z\).
For any witness in (4), now written \((c',z')\), the function \(Y_i(z'-c'z)\) is bounded by \(r\) on those represented rows, hence by a fixed constant at \(i_0\).
This gives a uniform bound for \(|\widehat q_{i_0 k} c'+Y_{i_0}z'|\).

Otherwise \(c\) depends only on the image column in (4).
Choose a right inverse of \(B^0_k\) on its row coordinates by an independent column minor.
Its column with largest modulus of \(c\) gives at least \(1/r\) of the supremum of \(|c|\) in (4), by the triangle inequality.
The list is nonempty since a represented row has first coordinate of modulus one.
Use the bounded and large alternatives of (3) after the fixed rescaling.
In the large case with \(x=-Y_{i_0}z/c\), choose \(\sigma\in\{1,-1\}\) so \(y=\sigma x\) has nonnegative real part.
Set
\[
             \widehat q_{i_0 k}=\sigma\frac{1+y}{1+\bar y}.
\]
This is a unit with nonzero denominator.
Its distance from \(x\) is \(|1-|y|^2|/|1+\bar y|=O(1/|c|)\), as needed.
In the bounded case use one.
We have obtained the same bound on all witnesses of (4) in every case.

Testing annihilators and then coordinate functionals on \(B_k^0\) proves that the new row belongs to \(C_d H(B_k^0)\).
Since every row of \(B^0_k\) is in \(2r L H(B_k)\) under the premise of (2), substitution in its bounded number of coordinates proves (2).
All choices at a label are rational of bounded degree in the entries at \(i_0\), the chosen block and their conjugates, once the minors, column, alternatives and sign have been fixed.
The common blocks cost \(n^{O(\log n)}\) possibilities.
The sequence of successful block numbers costs \(\exp(O(n))\) by the count of compositions of their \(O(n)\) sum into at most \(n\) parts.
Positions in a block, minors, columns and alternatives cost at most a fixed number of choices per label.
Thus the total is \(\exp(O(n))\) and the number of common numerical row coordinates is \(O(\log n)\).
This proves the asserted description, without taking a root of a parameter-dependent polynomial at each of the \(n\) labels.

## Current assessment

[Selected decision](#decision-unit-completion-reviewed)

## Assessment history

### Decision unit-completion-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:49 |
| status | open |
| reason | A common set of ordinary profiles permits separate completed phases at all labels. The proposed short description uses a rational formula mapping to the circle. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Unit completions](#statement) | A regular set determined by the ordinary rows and a common target on all the prescribed lists with a logarithmic description. |
| argument | [Product estimates](#argument) | Uniform completion on one list including the zero threshold. |
| argument | [Level dependence](#fit) | Fitted unit profiles and clearings for the ordinary functions. |
| argument | [Common blocks](#blocks) | Covering by fixed-length blocks, keeping the sum and maximum of their indices small. |
| argument | [Rational formulas](#code) | Exact kernel case, bounded alternatives, direct unit choice, coefficient and description bounds. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the profile extension estimate](Yin_C_F0757_v1.md#profiles) | Deterministic extension from the complement of a prescribed number of sites. |

### Decision unit-completion-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:54 |
| status | proved |
| reason | Independent review verifies the product estimates, choice of a regular set independent of the phases, the covering blocks and rational formula at each label. I adopt both assertions with the separate common-denominator hypothesis for uniformity in level. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Unit completions](#statement) | A regular set determined by the ordinary rows and a common target on all the prescribed lists with a logarithmic description. |
| argument | [Product estimates](#argument) | Uniform completion on one list including the zero threshold. |
| argument | [Level dependence](#fit) | Fitted unit profiles and clearings for the ordinary functions. |
| argument | [Common blocks](#blocks) | Covering by fixed-length blocks, keeping the sum and maximum of their indices small. |
| argument | [Rational formulas](#code) | Exact kernel case, bounded alternatives, direct unit choice, coefficient and description bounds. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the profile extension estimate](Yin_C_F0757_v1.md#profiles) | Deterministic extension from the complement of a prescribed number of sites. |
| review | [Independent review](../audits/reviews/Yin_R_F0791_v1.md#finding) | Independent review of unit completion on a common row set by a logarithmic list. |

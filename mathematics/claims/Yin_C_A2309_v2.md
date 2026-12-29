---
author: Yin
---

# Exact evaluation of a sequence of inverse corners on successive return events

I obtained this construction for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract).
The short instructions of [C482](Yin_C_A0482_v1.md#permutations-and-the-number-of-steps) can run inside the bits already prescribed by a return event.
Three short cycles provide enough time to read all address lists.
The output on the event is exact even when the full inverses are unbounded.

## Statement

Write \(R(G)\) for the actual \(*\)-regular closure of \(\mathbb Q G\) in the affiliated algebra for left convolution and \(\tau\) for the regular probability trace.
Let \(P\) be a countable group with a projection \(p\in R(P)\) of trace \(1/2\).
Use one specified expression for \(p\).

For each \(j\ge0\), take a countable group \(G_j\), an injective \(M_j\in M_{N_j}(\mathbb Z G_j)\) of absolute coefficient sum at most three in each row and column, and \(1\le n_j\le N_j\).
Suppose the first \(n_j\) by \(n_j\) corner of \(M_j^{-1}\) equals \(r_j I_{n_j}\), with \(r_j\in\mathbb Q\).
Assume for some \(\epsilon>0\) that
\[
             \log_2 N_j=O(j+1),\qquad
             \log_2(N_j/n_j)\le(1-\epsilon)j+O(1).                  \tag{1}
\]
There is a finitely generated group \(G\) with the following properties.

* There is a projection \(C\in R(G)\) of trace \(1/4\) and on it independent commuting fair bits \(b_i\in R(G)\), \(i\in\mathbb Z\).
  In the corner, fair means that each prescribed pattern on \(l\) distinct bits has normalized trace \(2^{-l}\).
  Put
  \[
                 e=b_0,\qquad
                 E_j=e(C-b_1)\cdots(C-b_j)b_{j+1}.
  \]
  The \(E_j\) partition \(e\), with \(\tau(E_j)=2^{-j-4}\).
  A group element preserving \(C\) can be required to permute the bit indices by any prescribed permutation, and another to interchange the outcomes of a specified bit while fixing the rest.
  One may specify any fixed finite list of these actions.
* The single scalar affiliated operator
  \[
                          X=\sum_{j\ge0} r_j E_j                     \tag{2}
  \]
  with value zero off \(e\) belongs to \(R(G)\).
  The conclusion means equality with one finite expression in the group algebra, adjoints and relative inverses.
  No limit closure is used.
* If \(P\) and all the \(G_j\) are torsion-free then \(G\) may be taken torsion-free.
  With recursively presented torsion-free input, including a uniform enumeration of the presentations of \(G_j\), computable matrices, sizes, rational values and additional permutations, the whole construction can instead be placed in the single finitely presented torsion-free universal group of [C1093](Yin_C_A1093_v1.md#statement).

The assertion allows varying group elements for different input sequences.
The group constructed from an amenable \(P\) need not be amenable.

## Argument

### Operations and groups

We work first in countable groups.
Relative inverse, denoted by \(\dagger\), means inverse between kernel complements, zero on the orthogonal complement of the closed range.
Use the [matrix operations of C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns), including for square matrices whose entries are regular expressions.
All operations restrict to common reducing projections, with the same projection on each coordinate.
For the relative inverse this follows by taking the two diagonal parts separately on the projection and its complement.
A sum of orthogonal reducing projections is again reducing, as seen for affiliated operators on their graphs.
Equality on a partition by reducing projections determines the operator, also for an unbounded diagonal sum.
Subgroup inclusions preserve these operations and traces by right coset decomposition.

We use countable restricted direct sums, direct products of finitely many groups, actions by free groups or free abelian groups, and HNN extensions along specified isomorphisms of subgroups.
All preserve torsion-freeness of the base groups here.
For the semidirect products check first the quotient and then the base.
For the HNN extensions use the [normal form of C377 v3](Yin_C_A0377_v3.md#normal-form-source), as in [C491](Yin_C_A0491_v1.md#argument).
It embeds the base, and a cyclically reduced word of positive stable-letter length has infinite order.
In particular we can implement any chosen permutation of the indices of a direct sum of copies of \(P\) by conjugation by a new letter on that subgroup, even after it has been embedded in a larger group.
We impose only the stated actions, without imposing finite orders on their lifts.
Successive embeddings also allow countably many such extensions.

### Independent bits and a common corner

Here is the specific bit model, using the [first disagreement formula of C2202](Yin_C_A2202_v1.md#reading-a-comparison-on-a-common-corner).
Give each bit its own two streams of sites indexed by \(\mathbb Z\), with a copy of \(P\) and its projection \(p\) at each site.
Use the direct sum of the site groups.
The bit is the indicator that the first disagreement of its streams at positions \(0,1,\ldots\) is of type \((1,0)\).
This is a projection in the abelian von Neumann algebra of the site projections.
These events have the asserted independent fair laws.
All sites of a system may use the same two spare sites, prescribing zero and one there respectively, with joint projection \(C\).
Every bit used as an operator is multiplied by \(C\).

To see regularity, implement the shift along the two streams by a group letter and the two transpositions of the first stream's site at zero with the spare sites by two others.
The next-disagreement return has a finite geometric sum on each prescribed length between stops.
It gives the first subsequent outcome on a disagreement at zero.
On an agreement at zero the transposition with the opposite spare value creates the required initial disagreement and leaves later positions unchanged.
Thus [C2202 (3)](Yin_C_A2202_v1.md#reading-a-comparison-on-a-common-corner) gives the bit on \(C\).
These calculation letters may be added **after** forming the other groups.
The resulting projections are the stated diagonal events, so commutations and permutations can be checked on the actual site groups.

Permutations of bits are obtained by permuting the stream pairs, and a flip by exchanging the two streams of a pair.
For the address bits used below, include commuting exchanges \(f_i\) already in the address group, by the action of a direct sum of copies of \(\mathbb Z\).
Each acts on just its own pair and fixes the spare sites.
In the common corner we have commuting selfadjoint involutions
\[
                           F_i=f_i b_i+b_i f_i^{-1}.                 \tag{3}
\]
Indeed \(f_i b_i\) has initial projection \(b_i\) and final projection \(C-b_i\), and the operators for different bits commute.
This produces actual matrix units on any \(d\) address bits.
If \(p_0\) is their all-zero event in \(C\) and \(F^i\) is the product of the flips prescribed by the binary string \(i\), the units are \(F^i p_0 F^l\) with row \(i\) and column \(l\).
In particular no additional spectral restriction is needed for the flips.

### Reading a list from first returns

We give details about the variable labels used below.
On a two-sided track of bits let \(b\) be the bit at site zero and \(S\) a group shift, oriented so that \(S^{-l}bS^l\) tests position \(l\).
Work on \(C\), with inverses in this corner.
On \(b\) the gap \(m\) counts the zeros before the next one.
For a group element \(a\) in an independent factor, put
\[
                 W_a=b(1-Sa(1-b))^{-1}Sa b .
\]
Then \(W_1^*W_a a^{-1}\) equals \(a^m\) on gap \(m\), by [C2196](Yin_C_A2196_v1.md#two-uses-of-the-next-marked-site).
Indeed the inverse is justified by finite geometric sums until a stop on projections exhausting the corner, giving full range support, and the forward and backward first returns match.
Use the corner relative inverse for the formula in the full algebra.

For finitely many tracks on which the initial markers are one, any countable table of group labels \(l_{\mathbf m}\) in an independent data group can now be read by one regular expression.
Enlarge that group by a direct product with a free group on \(a_1,\ldots,a_s,x\) for \(s\) tracks.
Use the distinct words and conjugates
\[
        v_{\mathbf m}=a_1^{m_1}\cdots a_s^{m_s},
                    \qquad c_{\mathbf m}=v_{\mathbf m}x v_{\mathbf m}^{-1}.
\]
Adjoin an HNN letter \(h\) with \(h c_{\mathbf m}h^{-1}=l_{\mathbf m}c_{\mathbf m}\).
Both lists freely generate by the same normal form and projection as in [C482 (6)](Yin_C_A0482_v1.md#reading-a-list-of-group-elements-by-binary-addresses).
Every putative relation uses only finitely many indices.
Take this enlarged group in direct product with the tracks.
The gap expressions give the product \(v_{\mathbf m}\) in order on the initial events, hence give \(h c_{\mathbf m}h^{-1}c_{\mathbf m}^{-1}\) there.
These operators preserve the initial gap projections and read the desired labels.
For a Boolean choice read either an independent infinite cyclic generator \(z\) or the identity, subtract the identity and multiply on the right by \((z-1)^\dagger\).
This gives the exact indicator since \(z-1\) is injective by circle integration.
All table constructions below use only finitely many simultaneous readings, and entries outside a prescribed set can be filled with identities.
In particular on the bits of the statement the indicator of **any** prescribed set of gaps \(j\) in \(e\) is available on adding these letters.

### Allocation of the bits

Choose a fixed integer \(D>4\) with \(4/D<\epsilon\).
Treat separately the finitely many progressions \(j=Dm+r\), \(0\le r<D\), ignoring finitely many initial values.
We can use separate systems of sites and groups for these progressions.
For each one identify the stream pairs of the statement with their designated copies in the system by a single HNN letter on the direct sums of sites, also matching the spare sites.
More precisely, take the direct product of the original and the additional groups, and adjoin a stable letter between the indicated isomorphic subgroups.
Conjugation then identifies all corresponding diagonal events.
Thus we can compute in the new system and conjugate the result back.
We use the gap indicator above to restrict to the chosen progression and the retained values of \(m\).

Use \(b_0\) as initial marker of an index track.
Its successive positive positions are bits
\[
                        b_{D l+r+1},\qquad l=0,1,\ldots .
\]
On \(E_j\) the gap on this track is \(m\).
Use three other distinct residues among the \(D\) progressions of positive positions, in each case listing positions of the form \(D l+s+1\) for \(l\ge0\).
These three lists are time tracks, with \(l=0\) as their initial sites.
Use fresh bits to extend tracks to negative positions.
Each time track has at least its first \(m\) bits zero on \(E_j\).
On all three tracks flip the bits at \(l=0,1\) by fixed group elements, to be undone after the computation.
Call the image of \(E_j\) under these flips \(E'_j\).
There is now a one at the initial site of each track.
At positions \(1,\ldots,L_i\) of track \(i\) only position one is marked initially, with lengths
\[
                        L_1=m-3,\quad L_2=m-2,\quad L_3=m-1 .
\]
Use \(m\) large enough for positive lengths.

The remaining \(D-4\) lists supply \(s_m=(D-4)m\) address bits, taking their first \(m\) each.
They are zero on \(E'_j\).
Append \(\ell_m=\lfloor\log_2 n_j\rfloor\) fresh independent address bits and put \(d_m=s_m+\ell_m\).
Use the prescribed zeros as the most significant bits in binary order.
By (1), for large \(m\),
\[
         d_m=O(m),\qquad 2^{d_m}\ge N_j,\qquad
                \text{the first }2^{\ell_m}\text{ addresses lie
                         among the first }n_j .
\]
Indeed \(s_m-(1-\epsilon)j\) tends to infinity linearly.
Pad \(M_j\) by an identity to size \(2^{d_m}\), denoting the result by \(B_m\).
The event \(E'_j\) uses only addresses among those first \(2^{\ell_m}\).
It may prescribe additional bits, which will do no harm once the inverse has been compressed.

### Instructions on the addresses

Place all \(G_j\) in a countable restricted direct sum.
In direct product with the address group, a matrix over \(G_j\) on the \(2^{d_m}\) addresses acts by its entries times the matrix units of (3).
Call this representation \(\Phi_m\).
On any independent time and index event in \(C\) of positive trace, its normalized trace is the normalized matrix trace of the original.
Indeed the diagonals have equal traces by independence and the off-diagonal units have zero trace.
For a group entry only the identity label contributes, by the direct product.
Equivalently, on the all-zero address one has a faithful normal copy of the group von Neumann algebra, and the units give its matrix amplification.
Thus \(\Phi_m\) preserves the affiliated inverse wherever it exists, by the spectral calculus and polar decomposition.

We spell out the uniform instruction set for computing \(\Phi_m(B_m)\).
By [C482](Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) color the signed terms with five colors and extend each matching to a permutation with zero weights on unused edges.
Each term is a diagonal signed list followed by a permutation.
A diagonal list of unsigned group entries is read from the \(d_m\) address bits by the binary list identity [C482 (6)](Yin_C_A0482_v1.md#reading-a-list-of-group-elements-by-binary-addresses).
In detail use distinct words \(v_i\) of length \(d_m\) in two free letters, given by the bits of address \(i\).
The diagonal word is a product of the \(d_m\) factors
\[
                          a_0(C-b_l)+a_1 b_l
\]
for the chosen bit positions.
With a third free letter \(x\), conjugating \(x\) by this diagonal word and using the stable letter for the list reads the given label at each address.
The free letters and these stable letters are in the data factor, commuting with the address group.
Use the same method for two Boolean lists selecting the positive and negative terms and multiply by the difference of the two indicators.
For a permutation, [C482, alternating routing](Yin_C_A0482_v1.md#permutations-and-the-number-of-steps) gives at most \(2d_m-1\) successive layers.
Each has the form \(C-J+F_l J\) with \(J\) a diagonal Boolean list constant on the pairs to be interchanged along bit \(l\).

Consequently each of the five operators is a product of \(O((1+d_m)^2)\) instructions on a fixed finite number of registers.
Indeed the list words and their inverses are applied one letter at a time.
Copies, addition, subtraction and clearing registers take a bounded number of steps to combine a bounded number of lists in one layer.
Keep the incoming value while computing the required list outputs on copies, then clear the additional registers.
Only a bounded number of copies per layer is needed.
Each step is a matrix of fixed size from a finite set of formulas with a bounded number of group labels as parameters.
The bit at a variable position can be read by conjugating a fixed bit by a permutation letter, and (3) then uses the corresponding exchange label.
All these parameters belong to the combined data and address group.
There is one binary list letter for each list needed in the countable family of instructions.
They can use the same free alphabet, adjoining successive HNN letters in the data factor, as in C482.
This calculation needs no power of a variable length inside an individual instruction.

### Three cycles of time positions

Let \(S_m\) be a group letter in the time group rotating the three segments of lengths \(L_1,L_2,L_3\) simultaneously, in the order of increasing positions with wraparound.
It fixes the initial sites and acts trivially on the index and data groups.
On the prescribed patterns the orbit has length
\[
                        T_m=\operatorname{lcm}(m-3,m-2,m-1).
\]
The three lengths are consecutive and the two outside lengths have greatest common divisor at most two, so \(T_m\ge(m-3)(m-2)(m-1)/2\).
This is eventually enough for the \(O(m^2)\) steps.
Pad each product by identities to length \(T_m\).
Write \(R_{t,i}\) for its register matrices in chronological order for color \(1\le i\le5\), with \(m\) implicit, and \(v\) for the inclusion of the first register.
Then
\[
                 \sum_{i=1}^5 v^* R_{T_m-1,i}\cdots R_{0,i} v
                             =\Phi_m(B_m).                          \tag{4}
\]

On the orbit of the prescribed initial pattern the gaps on the three time tracks are \(t\bmod L_i\) for \(0\le t<T_m\).
They determine \(t\) uniquely in that range.
Thus the four gaps, including the index gap \(m\), specify every label and the choice of formula in each instruction at the current time.
Use the four-track table construction with the combined data and address group to evaluate the five register matrices \(R_i\) at the current positions.
For the finite formula choice, read Boolean indicators and multiply the corresponding formulas by them before summing.
The indicators are diagonal in the four tracks and commute with the data on their initial marker corner.
A completed Boolean list is a projection, although an intermediate step using \((z-1)^\dagger\) can be unbounded even here.
Each register step belongs to the matrix algebra of affiliated operators and commutes with the projections testing the initial markers and the four gaps.
In particular those projections commute with the entire register calculation, including relative inverses.
For unused cases outside the required orbits one may use relative inverses throughout.
Read also \(S_m\) and \(S_m^{-T_m}\) by two tables on the **index track alone**, writing the results as \(S\) and \(Z\).

For clarity, all these groups can be formed with the required commutations.
First enlarge the data group containing the \(G_j\) by the binary list letters.
Take its direct product with the address group, and enlarge this combined group by the letters reading the four-gap tables.
Independently form the three time tracks with their shifts and rotations, and enlarge their group for the two index tables with entries \(S_m,S_m^{-T_m}\).
Take the direct product of these two enlarged groups and the independent index track group.
Include the two spare sites independently, and then add the letters for the first-disagreement calculations on the full subgroup of site lamps.
Thus the four-gap readings act by data labels on the indicated events and the two index readings act there by time labels.
In particular the data instructions commute with the rotations when evaluated at **fixed** time and index values.
No commutation of an unevaluated time-dependent instruction with the rotation is required.

On the joint initial marker corner let \(P_*\) test that the three time positions numbered one are marked, and put \(Q_*=S^*P_* S\).
For a fixed retained \(m\) let \(D_m\) be the index-gap event together with the three initial markers and the union of the \(T_m\) time patterns in the prescribed orbit, inside \(C\).
These projections are used to verify the computation.
In the formulas the initial markers of all four tracks are imposed.
Then \(D_m\) reduces each evaluated \(R_i,S,Z,P_*,Q_*\), because the readings preserve gaps where required and the simultaneous rotation preserves this orbit.
On \(D_m\), \(P_*\) selects exactly time zero and \(Q_*\) exactly time \(T_m-1\).
In particular no formula needs to recognize the full orbit among arbitrary bit patterns.

With identities, projections and shifts amplified on the register space where needed form the scalar expression
\[
          B=\sum_{i=1}^5 v^* Z S Q_* R_i
                      \big(1-S R_i(1-Q_*)\big)^\dagger P_* v .      \tag{5}
\]
On \(D_m\) the subtracted operator in each relative inverse is nilpotent of order at most \(T_m\), since it advances the time and stops on the last position.
The geometric sum sends a time-zero input to the partial products at the successive positions.
The row in (5) takes the last step and then cancels the rotation by \(S_m^{-T_m}\).
The correction is needed even though the positions have returned.
Therefore the restriction of \(B\) is (4) on the starting event, zero on the other positions, exactly as in the [finite clock calculation of C491](Yin_C_A0491_v1.md#an-operator-with-fixed-formulas).
The formula has fixed finite size independent of \(m\).

### The final compression

On the start in \(D_m\), \(B^\dagger\) is \(\Phi_m(B_m^{-1})\).
Compressing it to the first \(n_j\) addresses gives \(r_j\) times that projection.
The starting event \(E'_j\) is a subprojection of this address cut, so
\[
                        E'_j B^\dagger E'_j=r_j E'_j .              \tag{6}
\]
The selected addresses need not reduce the original matrix.
This is why the inverse is taken before the address cut.

Use the projection onto all the retained \(E'_j\) in this progression, obtained by transporting the single gap indicator and making the six initial flips.
Cross terms in the compression by this projection vanish since different \(m\)'s lie in orthogonal reducing \(D_m\).
Thus the compression is precisely the sum (6), by restriction to the \(D_m\) and their joint complement.
This argument uses affiliated operations, without an upper bound on the inverses as \(m\) varies.
Undo the flips and transport to the original bits.
Sum over the fixed \(D\) progressions and add the finitely many remaining \(r_j E_j\) directly.
This proves (2) by a finite expression.

### Choice of the final group

The original bit family can include a single shift along the indices, so all its projections are obtained from \(b_0\) by this shift.
Include also the prescribed finite list of permutations and flips, implemented on the original site subgroup.
Take the subgroup generated by these letters and the finitely many group elements in the expressions for \(C,b_0,X\).
The right coset decomposition noted above gives every asserted equality and trace there.
In particular the countably many instruction letters are only needed in the ambient construction proving the identities.

Under the effective assumptions use a computable enumeration of all lamp sites and lists, filling unused instructions with identities.
One can fix the integers \(D\) and a sufficiently large starting threshold for \(m\) once.
If needed, first search for lists with at most three signed terms per row and column, enumerating proofs of equality to the given entries in the presentations.
Such a certificate exists by the assumed bounds, since only finitely many cancellations and identifications of equal words are required for each matrix.
The padding, coloring, alternating routing and finite list words are computable.
The countable direct sums have enumerated commutations, and the shifts, exchanges, comparison letters and identifications of the site subgroups have enumerated conjugation relations.
Likewise each table extension has enumerated relations on its displayed free generators, so no word decision is needed to present it.
The countable ambient group is therefore recursively presented.
In the torsion-free case embed it into the indicated universal group by [C1093](Yin_C_A1093_v1.md#statement), preserving traces and all regular operations.
No claim of a computable inverse to the embedding is needed.

## Current assessment

[Selected decision](#decision-reviewed-return-corners)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:56 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact diagonal sum with a prescribed inverse corner at every gap, the bit actions, torsion-freeness and the recursive version. |
| argument | [Argument](#argument) | First returns, countable tables, address units, three time cycles, inverse compression and transfer between site systems. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Relative inverses, including matrix operations in the regular closure. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#normal-form-source) | Normal forms for the HNN embeddings and torsion check. |
| dependency | [C2202](Yin_C_A2202_v1.md#decision-reviewed-amenable-periods) | First disagreement as a regular projection on the spare-site corner. |
| dependency | [C2196](Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay) | Return between markers and reading an independent power. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Free list words, matching colors and alternating routing through address bits. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | The universal finitely presented torsion-free group for countably generated recursive presentations. |
| support | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Finite time computation with a last-position cut and a correcting group power. |
| support | [Original proposal](Yin_C_A2309_v1.md#statement) | Same statement with an unnecessary boundedness assertion in the time calculation removed here. |

### Decision reviewed-return-corners

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:58 |
| status | proved |
| reason | The register products restrict to the required data on every time cylinder. Nilpotence there on each complete orbit justifies the finite inverse in the affiliated ring even with unbounded instructions. R2277 v2 verifies the resulting compression and confirms the full argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact diagonal sum with a prescribed inverse corner at every gap, the bit actions, torsion-freeness and the recursive version. |
| argument | [Argument](#argument) | First returns, countable tables, address units, three time cycles, inverse compression and transfer between site systems. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Relative inverses, including matrix operations in the regular closure. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#normal-form-source) | Normal forms for the HNN embeddings and torsion check. |
| dependency | [C2202](Yin_C_A2202_v1.md#decision-reviewed-amenable-periods) | First disagreement as a regular projection on the spare-site corner. |
| dependency | [C2196](Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay) | Return between markers and reading an independent power. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Free list words, matching colors and alternating routing through address bits. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | The universal finitely presented torsion-free group for countably generated recursive presentations. |
| support | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Finite time computation with a last-position cut and a correcting group power. |
| support | [Original proposal](Yin_C_A2309_v1.md#statement) | Same statement with an unnecessary boundedness assertion in the time calculation removed here. |
| review | [R2277v2](../audits/reviews/Yin_R_A2277_v2.md#finding) | Independent recheck of register operations, reduction and compression, with unchanged parts covered by the first inspection as specified there. |

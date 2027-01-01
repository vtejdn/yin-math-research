---
author: Yin
---

# Simultaneous abelian cosets and the prime rank obstruction in C2898 v1

## Finding

At 2027-01-01T09:13 UTC I independently checked the full [statement](../../claims/Yin_C_A2898_v1.md#statement) and [argument](../../claims/Yin_C_A2898_v1.md#argument) of C2898 v1 for Yin.
I had no role in developing the proof.
In an isolated initial review I received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the specified inputs below, without proof discussions, defenses, assessments or prior findings on the claim.
I find the argument sufficient for all the stated necessary conditions and the contrapositive rate.
I checked the cited results as inputs at their points of use, without a new audit of their proofs or of Gupta's structure theorem.

### Obtaining one set of words

The [cyclic stabilizer bound](../../claims/Yin_C_A2773_v1.md#cyclic-stabilizers) costs at most a factor of \(2^4\) in passing from the word count to the energy of the distinct images.
If the resulting lower bound is \(cN^3\), then \(c^{1/3}N\le |B_n|\le N\) and the [counting argument](../../claims/Yin_C_A2773_v1.md#extracting-a-nilpotent-coset) applies with \(d=\lceil 2/c\rceil\).
In [C2549 (5)](../../claims/Yin_C_A2549_v1.md#a-large-subset-with-few-differences) and [the passage to (6)–(7)](../../claims/Yin_C_A2549_v1.md#from-differences-to-an-ordered-subgroup) this fixes the loss independently of \(n\).
The popular differences \(B\) supply both the bounds on all fixed powers and the approximate group \(B^2\) with the required symmetric covering set.
The [global version of Gupta v2, Corollary 1.2(1)](../literature/Gup26/Yin_U001.md#approximate-groups-and-the-bound) therefore applies.
Torsion-freeness removes the finite kernel, and the [triangular relations](../literature/Gup26/Yin_U001.md#from-the-local-box-to-a-global-subgroup) give the bounded cyclic series used in [C2774](../../claims/Yin_C_A2774_v1.md#tracking-the-group-extracted-from-the-fourth-moment).
Right translation sends \(xL\) to \(xy(y^{-1}Ly)\), while the differences of the retained points in \(By\) lie in \(y^{-1}B^2y\).

For each fixed virtually abelian \(H\), [C2897 (4)](../../claims/Yin_C_A2897_v1.md#orbit-averages-and-small-singular-values) permits arbitrary nonempty word subsets and uses the full \(N=2^n\) in the energy normalization.
The smallest eigenvalue of \(P_e\) supplies the required \(\delta>0\).
Fixing a prefix of maximal conditional density and applying its inverse to the old cosets loses no density and multiplies the old product constants by at most \(2^b\) for \(b\) letters removed.
With \(T=2^L\), \(m=\lfloor e^{T/2}\rfloor\), the first term is \(O_{H,P,\eta}(T^2 e^{-\beta T/2})\), and \(T\ge\log(4Cm)\) eventually.
Choose \(L\) before taking the subsequence for the new label.
Since \(TN\le t_i<2TN\), the lower bound \(Np(TN)\ge c_*/(2T)\) then forces a positive energy bound independent of \(i\) outside \(H\).
An empty complement would give zero energy.
Restricting to the extracted images preserves a positive fraction of all words and can only shrink earlier difference sets.
Thus finite support forces termination with a non-virtually-abelian generated group.

### Common suffixes and the rank comparison

The [height and center facts](../../claims/Yin_C_A2774_v1.md#counting-the-possible-prefixes) apply inside the extracted torsion-free nilpotent groups and their subgroups.
The minimum of the ambient height sum exists by integrality.
For that sequence the sum for any frequent list is bounded by the ambient sum, so its maximum is attained even though list lengths vary.
Two extensions occurring together with positive frequency give a combined list whose difference groups contain both translates in every coordinate.
An infinite index in even one coordinate would strictly raise the sum.
At each fixed extension length only finitely many pairs occur, so the exceptional fraction tends to zero.
A trivial coordinate would admit a strict increase by choosing a length with more than two successful extensions on a positive fraction of prefixes and using the point multiplicity bound on \(v_0(g)\).

For each fixed \(m\), averaging outside the exceptional prefixes gives an atom of mass at least \(c/2\) for the tuple at time \(m\).
The [ordered masses in C2776](../../claims/Yin_C_A2776_v1.md#an-atom-persisting-at-unbounded-lengths) admit a strict gap with the next limit below \(c/4\).
Fix \(m\) large enough that the sets of the \(s\) heaviest atoms satisfy \(aE_j=bE_j=E_{j+1}\) and contain all atoms of mass at least \(c/4\) for every \(j\ge m\).
Discarding exceptional prefixes and conditional densities below \(c/4\) costs at most \(o(1)+c/4\) of all prefix mass.
Every remaining successful extension maps into \(E_m\), hence the full prefix maps into \(E_{n-l}\).
One tuple therefore accounts for at least \(c/(2s)\) of all prefixes.
This order of choices requires no uniform exceptional estimate as \(m\) varies.

At each coordinate the chosen central element now has \(\gg 2^{n-l}\) distinct images, all in a fixed power of the difference set.
The centers of the selected \(uJ_g\) are commensurable, so powers of all these images lie in one center.
Unique roots in the ambient torsion-free nilpotent subgroup imply pairwise commutation by conjugating twice.
The generated abelian subgroup \(B_{g,n}\) thus has rank at most \(h(J_g)\).
Products of the images with separate left coset representatives in \(A_{g,n}\) are disjoint and lie in \(a_*(A_{g,n}^{-1}A_{g,n})^{b+1}\) for any \(a_*\in A_{g,n}\).
The bound \(O(2^n)\) and fixed \(l\) bound the number of occupied cosets.
Choosing one by word count would preserve the other coordinates, so a recurrent strict drop in rank would contradict the minimum after passage to a constant-rank subsequence.
Consequently \(\operatorname{rank} B_{g,n}=h(J_g)=h(L_{g,n})\) eventually for every \(g\).
Both \(B_{g,n}\) and every successful \(uJ_g\) have finite index in \(L_{g,n}\), and commuting powers make \(L_{g,n}\) itself abelian.
The comparison needs no actual deletion of words and no uniform index bound.

### The orbit and the unique class

Commensurability preserves the root generators by taking further powers.
For a successful prefix, \(u(v_0(g))\in x_{g,n}L_{g,n}\) gives the second coordinate of the triple, and conjugating the finite-index inclusion by this same element gives the third.
This uses no normalizing assumption on \(R(L_{g,n})\).
The atom argument applies to the whole tuple under bijections, giving one word \(w\) and \(v=wv_0\).
Rank one is impossible by the cyclic class stabilizer bound and the noncommuting powers in every finite-index subgroup of \(\Lambda\) from [C2776](../../claims/Yin_C_A2776_v1.md#the-action-on-rational-vectors).

Uniqueness of the class puts every element of \(X=v(D)\) in the commensurator, so that commensurator contains the non-virtually-abelian group \(L=\langle X\rangle\).
When \(R(U)\) is abelian, common powers embed it in \(V=U\otimes\mathbb Q\), and its rational span is all of \(V\).
The tuple stabilizer acts faithfully by restriction of the class stabilizer representation.
A proper nonzero invariant rational subspace would supply a different finite-orbit class by intersecting with \(U\).
Normalization of \(R(U)\) extends \(\lambda(x)\in xR(U)\) from \(X\) to \(L\), so conjugation by \(L\) commutes on \(V\) with the stabilizer action.
For \(y\in\ker\sigma\), write \(\lambda(y)=yz\) and choose \(d>0\) with \(z^d\in U\cap\lambda(U)\).
Then \(\lambda(y)^d=y^d z^d\), so adjoining \(y^d\) to this intersection gives finite index in both \(\langle U,y\rangle\) and its image.
Uniqueness forces \(y\in R(U)\), making the kernel abelian and the image infinite.
In prime dimension any commuting endomorphism generates a field over \(\mathbb Q\) by irreducibility.
Degree greater than one would make the faithful nonabelian action linear on a line over that field.
Thus all conjugations act by rational scalars, and some generator has scalar \(s/m\ne\pm1\), giving the same exponents on all of \(U\).
Unique roots ensure the needed abelianness by the same commuting-powers argument.

Finally [C2771](../../claims/Yin_C_A2771_v1.md#the-gram-equation) applies with \(\alpha=a^{-1}\), \(\beta=b^{-1}\) and \(C=|\lambda|^2\).
An injective square has injective adjoint by finiteness of the matrix group von Neumann algebra, so the Gram compression at the identity is positive definite and the two conventions for the zero endpoint agree.
With the summed trace the estimate is \(\liminf_{t\to\infty}t p(t)\ge k\log|\lambda|>0\).
Failure of the necessary conditions under the other hypotheses forces \(t p(t)\to0\) by nonnegativity.
This rate alone does not ensure integrability of \(p\), and the review establishes neither determinant-class finiteness nor the uniform bounds of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2898 v1 statement](../../claims/Yin_C_A2898_v1.md#statement) | All hypotheses and conclusions, including simultaneous density, finite indices, the orbit, the prime rank case, the Gram specialization and the rate. |
| [Finding](#finding) | [C2898 v1 argument](../../claims/Yin_C_A2898_v1.md#argument) | Whole argument and applicability of the specified inputs at the uses detailed above. |

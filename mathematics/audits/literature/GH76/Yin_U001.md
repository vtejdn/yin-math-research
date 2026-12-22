---
author: Yin
---
# Yin: GH76, functionals and evaluation intervals on directed abelian groups with strong unit

<a id="gh76-u001"></a>
## Inspected object and scope

The inspected source is K. R. Goodearl and D. Handelman, *Rank functions and \(K_0\) of regular rings*, Journal of Pure and Applied Algebra 7 (1976), 195–216 ([local PDF](../../../literature/pdf/GH76.pdf), printed pp. 195–216 corresponding to PDF pp. 1–22; see [source notes](readme.md#yin)).
On 22 December 2026 UTC I directly inspected the definitions and complete on-page proofs of Section 2 (printed pp. 197–201 / PDF pp. 3–7), Section 3 through Corollary 3.3 (printed pp. 201–202 / PDF pp. 7–8), and Section 4 through Lemma 4.1 (printed pp. 203–204 / PDF pp. 9–10).
All proofs in those passages for partially ordered abelian groups are self-contained and invoke only Zorn's lemma and the equivalence between directedness of a partially ordered abelian group \(G\) and generation of \(G\) as a group by its positive cone \(G^+\) (cited on p. 198 to Fuchs, *Partially Ordered Algebraic Systems*, Proposition 3, p. 13, which holds immediately because \(x\le z\) and \(y\le z\) give \(x=z-(z-x)\in G^+-G^+\), while \(x=a_1-b_1\) and \(y=a_2-b_2\) with \(a_i,b_i\in G^+\) have upper bound \(a_1+a_2\in G^+\)).
Ring-theoretic applications in Sections 4–6 depending on external regular-ring inputs were not audited in this unit.

<a id="state-extension-and-intervals"></a>
## Definitions, state extension and allowable intervals

**Definitions (printed pp. 198, 200–201, 203 / PDF pp. 4, 6–7, 9).**
A **partially ordered abelian group** is an abelian group \(G\) equipped with a reflexive, antisymmetric, transitive relation \(\le\) satisfying \(x\le y\implies x+z\le y+z\) for all \(x,y,z\in G\), with **positive cone** \(G^+:=\{x\in G\mid x\ge 0\}\).
It is **directed** if its partial order is upward (equivalently downward) directed, equivalently if \(G=G^+-G^+\) is generated as an abelian group by \(G^+\).
A **strong unit** in \(G\) is an element \(u\in G\) satisfying \(u>0\) (meaning \(u\ge 0\) and \(u\ne 0\)) such that for every \(x\in G\) there exists an integer \(n>0\) with \(x\le nu\).
(Note that if \(G\) has a strong unit \(u\), every \(x\in G\) satisfies \(-x\le mu\) for some integer \(m>0\), so \(x=mu-(mu-x)\in G^+-G^+\) and \(G\) is automatically directed.)
A **(normalized) functional** on \((G,u)\) is a group homomorphism \(f\colon G\rightarrow\mathbb R\) satisfying \(x\le y\implies f(x)\le f(y)\) (equivalently \(f(G^+)\subseteq[0,\infty)\)) and \(f(u)=1\).
For any \(t\in G^+\), set
\[
 f_*(t):=\sup\bigl\{h/m\mid h,m\in\mathbb Z,\ h\ge 0,\ m>0,\ hu\le mt\bigr\},
 \qquad
 f^*(t):=\inf\bigl\{k/n\mid k,n\in\mathbb Z,\ k>0,\ n>0,\ nt\le ku\bigr\}.
\]
(Note that on p. 203 the printed definition of \(f^*(t)\) writes \(k,n>0\), whereas allowing \(k\ge 0\) leaves \(f^*(t)\) unchanged: if \(nt\le 0\cdot u=0\) for some \(n>0\), then \(0\le t\le nt\le 0\) gives \(t=0\) by antisymmetry, so \(1\cdot t=0\le ku\) for every \(k>0\) and \(\inf_{k,n>0}\{k/n:nt\le ku\}=\inf_{n>0} 1/n=0\).)

**Verified statements and proofs (printed pp. 201–202, 204 / PDF pp. 7–8, 10).**

1. **Lemma 3.1 (p. 201).**
   Let \(G\) be a partially ordered abelian group with strong unit \(u\), let \(H\le G\) be a subgroup containing \(u\), let \(f\) be a functional on \((H,u)\), and let \(t\in G^+\).
   Put \(p:=\sup\{f(x)/m\mid x\in H,\ m\in\mathbb Z_{>0},\ x\le mt\}\) and \(q:=\inf\{f(y)/n\mid y\in H,\ n\in\mathbb Z_{>0},\ nt\le y\}\).
   Then:
   * \(0\le p\le q<\infty\) (as \(0\le 1\cdot t\) gives \(p\ge 0\), \(t\le ku\) for some \(k>0\) gives \(q\le k\), and \(x\le mt\) with \(nt\le y\) implies \(nx\le mnt\le my\), hence \(nf(x)\le mf(y)\));
   * every functional \(g\) on \((H+\mathbb Z t,u)\) extending \(f\) satisfies \(p\le g(t)\le q\);
   * for every real \(r\in[p,q]\), there exists a unique functional \(g\) on \((H+\mathbb Z t,u)\) extending \(f\) with \(g(t)=r\), defined by \(g(z+kt):=f(z)+kr\) (\(z\in H,\ k\in\mathbb Z\)).
2. **Theorem 3.2 and Corollary 3.3 (p. 202).**
   Let \(G\) be a directed abelian group with strong unit \(u\).
   Every functional \(f\) on a subgroup \((H,u)\) (\(u\in H\le G\)) extends by Zorn's lemma and Lemma 3.1 (choosing \(t\in G^+\setminus K\) whenever a maximal extension subgroup \(K\ne G\)) to a functional on \((G,u)\).
   In particular, because \(u>0\) and antisymmetry force \(nu>0\) for all integers \(n>0\) and \(nu<0\) for all \(n<0\) (if \(nu\le 0\) for \(n>0\), \(0\le u\le nu\le 0\) would force \(u=0\)), \(f_0(nu):=n\) defines a unique functional on \((\mathbb Z u,u)\) and therefore extends to a functional on \((G,u)\).
3. **Lemma 4.1 (p. 204).**
   Let \(G\) be a directed abelian group with strong unit \(u\) and let \(t\in G^+\).
   Applying Lemma 3.1 and Theorem 3.2 to \(H=\mathbb Z u\) and \(g(nu)=n\) (where elements \(x=hu\in\mathbb Z u\) with \(h<0\) contribute \(h/m<0\le f_*(t)\), and as noted above \(nt\le 0\) implies \(t=0\) so \(f^*(0)=0=\inf_{y\in\mathbb Z u,n>0,0\le y} g(y)/n\)) gives \(0\le f_*(t)\le f^*(t)<\infty\), \(f_*(t)\le f(t)\le f^*(t)\) for every functional \(f\) on \((G,u)\), and attainment of every \(r\in[f_*(t),f^*(t)]\) by some functional \(f\) on \((G,u)\).

## Preordered-monoid interface

When applying Corollary 3.3 and Lemma 4.1 to a preordered or partially ordered commutative monoid \((\mathcal M,+,0,\le,u)\) in which \(0\le x\le m_x u\) (\(m_x\in\mathbb Z_{>0}\)) for every \(x\in\mathcal M\), the Grothendieck difference group \(G_0:=\mathcal M-\mathcal M\) with submonoid \(G_0^+:=\{[y]-[x]\mid x+z\le y+z\text{ for some }z\in\mathcal M\}\) need only be quotiented by its order-kernel \(I:=G_0^+\cap(-G_0^+)\) so that \(G:=G_0/I\) becomes an antisymmetric partially ordered directed abelian group.
The image \(\bar u\in G^+\) satisfies \(\bar u>0\) (that is, \(\bar u\ne 0\), meaning \(-[u]\notin G_0^+\)) if and only if \(u+z\not\le z\) for every \(z\in\mathcal M\), which is equivalent to \((M+1)u\not\le Mu\) for every \(M\in\mathbb N\) (since \(0\le z\le Mu\) and \(u+z\le z\) yield \((M+1)u\le(M+1)u+z\le z\le Mu\), and conversely \((M+1)u\le Mu\) gives \(u+Mu\le Mu\)).
Under that condition \(\bar u\) is a strong unit of \(G\), functionals on \((G,\bar u)\) correspond bijectively to normalized monotone monoid homomorphisms \(\mathcal M\rightarrow\mathbb R\), and Lemma 4.1 identifies the range of values at each \(x\in\mathcal M\) with \([f_*(\bar x),f^*(\bar x)]\) (where \(k=0\) in \(f^*\) can also be included seamlessly).

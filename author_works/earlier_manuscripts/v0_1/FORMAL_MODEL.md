# Formal model and proof descendants

These definitions are introduced for this manuscript. They are not attributed to
automatic derivation by the plugin or to a universal physical/cognitive theorem.

A descriptive chart b consists of a carrier V_b, a reference r_b, an aperture
A_b and a list of retained distinctions. Its local object/reference roles are
distinct without limiting the carrier to two states. Lawful edge transports
T_e:V_b -> V_c compose in path order. A closed path returns to the same declared
base chart. When the transports are invertible and reversed edges carry their
inverse, the closed-path product H_gamma is a discrete holonomy operator. For a
general lossy action/recovery cycle, use the weaker name return endomorphism.

Proposition 1 (pathwise invariant): if p_c(T_e x)=p_b(x) on every edge, then
p_b(H_gamma x)=p_b(x) on a closed path. Proof: substitute the edge identities in
path order. Preserving p does not imply H_gamma=identity.

Proposition 2 (conjugate loops): if invertible h_b obey
T'_e h_b=h_c T_e for every edge, then H'_gamma=h_b H_gamma h_b^-1.
Proof: expand the primed edge product; all adjacent h^-1 h cancel. Thus the
matrix trace and characteristic polynomial agree. The two coordinate vectors
need not agree, and a lossy intertwiner only establishes the weaker relation
H'_gamma h_b=h_b H_gamma.

Proposition 3 (pure reference changes): if T_e=h_c h_b^-1 on every edge, then
H_gamma=identity. Proof: the product telescopes and the terminal chart equals
the initial chart. Mere relabelling cannot explain nontrivial holonomy.

Proposition 4 (loss obstruction): if Ax=Ay but f(x)!=f(y), there is no function
g with f=g o A on a domain containing x and y. Proof: such g would give
f(x)=g(Ax)=g(Ay)=f(y), a contradiction. Retaining an additional channel B can
remove this obstruction when [A;B] is injective on the admitted carrier.

Exact examples: a four-edge graph has edge maps A, B, A^-1, B^-1 with A a
quarter-turn about z and B a quarter-turn about x. Its holonomy is the
commutator B^-1 A^-1 B A. An invertible C supplies a second presentation with
edge maps C T_e C^-1. A pure-gauge four-edge control uses h_next h_prev^-1.
These are synthetic finite algebra controls, not new physical measurements.

The internal 5/6-rank example separately has B5=[[25,30],[30,36]],
B6=[[36,30],[30,25]] and P=[[0,1],[1,0]]. P B5 P=B6; both spectra are {61,0}.
This proves this matrix conjugation. It does not identify a cycle with a DAG.

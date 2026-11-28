# constructive and pathological pathway model of cognition

**Consolidated mathematical construction v0.1 | 25 November 2026**

## 1. Research object and construction order

The object is a model of cognition that admits both ordinary functional and pathological pathways through a common generative environment. Pathology is treated as a positive construction constraint: what mathematical conditions allow the dysfunctional process to occur and remain dynamically operative? The ordinary cognitive pile is constructed independently, from the other end: what conditions allow the functional process to occur and remain operative?

The two experiments consist of mechanism catalogues, local mathematical representations, positive operating conditions, proposed distinguishing interventions and selected executable numerical witnesses. They are not a clinical experiment, a fitted neural model or a completed PIE execution. The common generator was derived subsequently, in the conversation, from the two candidate generator forms.

| Experiment | Mechanism records | Families | Source anchors | Selected numerical checks |
|---|---:|---:|---:|---:|
| Pathological pathways | 146 | 12 | 50 | 17/17 |
| Constructive pathways | 170 | 12 | 71 | 24/24 |
| Combined | 316 | | 121 anchor entries (not deduplicated) | 41/41 |

Original catalogues and receipts: [pathological](experiments/pathological/pathology_mechanism_pile_v0_1.md), [constructive](experiments/constructive/cognitive_mechanism_pile_v0_1.md). The original catalogue boundaries and source attributions apply throughout. A record is a model or enabling condition at a chosen functional granularity, not necessarily an independent biological cause. "Constructive" here refers to the ordinary functional side of the investigation; it does not imply global optimization or a separate kind of substance.

For each record $i$, $C_i$ is its positive operating condition, $R_i$ its readout into locally defined variables, and $\mathcal L_i$ its stated operating conditions. The two families of demands can be written separately:

$$\mathfrak G_{b}=\bigcap_{i\in I_b}\{G:\exists(\lambda_i,x_i,e_i)\in\mathcal L_i,\ C_i[R_i(\operatorname{Traj}(G;\lambda_i,x_i,e_i))]=1\},\qquad b\in\{P,C\}.$$

Here $I_P$ and $I_C$ refer to the two inventories, not switches supplied to the generator. A satisfactory binding must recover the local variable maps and operating contrasts, not simply invoke an arbitrary universal simulator or a mechanism-ID dispatch. No exhaustive binding of these intersections has been completed.

## 2. Pathological pathway construction

The first pile yielded an adaptive, stochastic, nonlinear dynamical hypergraph with state-dependent causal coupling.

$$S_t=(x_t,m_t,w_t,g_t,e_t).$$

Active internal states $x$, retained information $m$, relation strengths $w$, activation or access conditions $g$, and environmental states $e$ are distinguishable and may evolve. A directed hyperedge $\alpha$ defines an effect, its source and destination, and the conditions under which it is transported:

$$S_{t+1}=S_t+\sum_{\alpha\in\mathcal E}\nu_\alpha g_\alpha(S_t)f_\alpha(S_{t-d_\alpha},\xi_t).$$

$\nu_\alpha$ embeds the local effect in the full state, $d_\alpha$ is its delay, and $\xi_t$ allows stochastic motion. On numerical coordinates write

$$G_P(s)=s+B D_g F,\qquad D_g=\operatorname{diag}(g).$$

The gate and its transported content are not the same mathematical object. In particular, a stored distinction can survive while the relation enabling its influence is inactive. State-dependent activation, competition, delay, feedback and adaptation can produce recurrent, amplifying or context-inappropriate operation without introducing a pathology-specific primitive.

For fixed $B$ and differentiable scalar channels, on an instantaneous state space:

$$J_P=I+B(D_gJ_F+D_FJ_g).$$

The two product-rule contributions distinguish variation of transported content and variation of the effective coupling. Delayed or discontinuous gates require history augmentation or finite changes, respectively.

## 3. Constructive pathway construction

The second pile yielded an open, recursively writable, typed relational state space.

$$\mathcal S_C=\bigsqcup_{\Gamma\in\mathfrak C}\left[\prod_{v\in V(\Gamma)}X_v\times\prod_{e\in E(\Gamma)}\mathcal R_e\right].$$

Here $\Gamma$ is an admissible typed relational structure, $X_v$ contains states of objects, and $\mathcal R_e$ contains realizations of relations. This allows changes in object state, relation state and structure itself:

$$\Delta x,\qquad\Delta R,\qquad\Delta\Gamma.$$

Ordinary cognitive operations repeatedly instantiate conditioned relational composition:

$$U(z)=\bigoplus_h\bigotimes_{e\in\mathcal E}R_e((z,h)|_e;c).$$

The intermediate coordinates $h$ are eliminated; $z$ is retained; $c$ is the operating context. Each composition is defined in its own compatible domain. Examples include numerical sum/product, probabilistic likelihood combination and marginalization, Boolean disjunction/conjunction, and max-plus or min-plus optimization. These are related contraction forms, not a claim that every domain is the same algebra. A readout (such as normalization, selection, expectation or sampling) converts the result to an admissible proposed successor $V$.

For numerical coordinates, selective incorporation is

$$G_C(s)=\operatorname{Write}_g(s,V)=(I-D_g)s+D_gV.$$

Typed replacements and graph edits are used for structural coordinates. Retrieval, inference, simulation and evaluation need not write into their source objects; writes are conditional. Constructing a hypothetical state need not actuate the corresponding real-world transition.

## 4. A and B: one object, two construction pressures

The user posed two questions: (A) find a generator that generates both candidate generators; (B) find a transformation, extension or reinterpretation revealing sameness or conjugacy. They target the same underlying object from different directions. Conjugacy preserves distinctions under transport; it does not mean the representations are indistinguishable or have no distinctions.

### 4.1 Common generator

The elementary identity is

$$s'=(1-g)s+gv=s+g(v-s).$$

Let $P_\alpha$ extract affected coordinates and $B_\alpha$ transport local displacement into the full state. Let

$$V_\alpha=\operatorname{Read}_\alpha\left[\bigoplus_h\bigotimes_{e\in\mathcal E_\alpha}R_e\right].$$

Then the consolidated numerical generator is

$$\boxed{s_{t+1}=s_t+\sum_\alpha B_\alpha g_\alpha(V_\alpha-P_\alpha s_t)}$$

or

$$\boxed{\Delta s=B D_g(V-Ps).}$$

The four factors distinguish extraction $P$, construction of a proposed successor $V$, conditional incorporation $D_g$, and transport $B$. The matrices are block-compatible when a gate controls several coordinates. All bindings are part of the candidate; a subtraction is meaningful only for compatible numerical coordinates. General typed edits are the corresponding structural operation, not literal subtraction of graphs or symbols.

The pathology form is recovered with $V=Ps+F$:

$$s'=s+B D_gF.$$

The coordinatewise cognitive form is recovered with $B=P=I$:

$$s'=s+D_g(V-s)=(I-D_g)s+D_gV.$$

There is no term selected by a label identifying a process as functional or pathological.

### 4.2 Invertible transport between representations

$$\boxed{F=V-Ps,\qquad V=Ps+F.}$$

For fixed $P$ the change of coordinates is a linear shear:

$$T(s,F)=(s,Ps+F),\qquad T^{-1}(s,V)=(s,V-Ps),$$

$$T=\begin{pmatrix}I&0\\P&I\end{pmatrix},\qquad T^{-1}=\begin{pmatrix}I&0\\-P&I\end{pmatrix}.$$

If $P$ moves, retain it in the state:

$$T(s,F,P)=(s,Ps+F,P),$$

$$\boxed{\Delta V=\Delta F+P_t\Delta s+\Delta P\,s_{t+1}.}$$

The latter identity includes the contribution from motion of the projection. On the extended spaces, with matched dynamics for the additional coordinates, the transport satisfies

$$T\circ G_P=G_C\circ T.$$

The equality of the displayed state updates is algebraically exact. Full dynamical conjugacy is conditional on matching the evolution of the other coordinates, history for delayed effects, and stochastic inputs (or transporting their transition kernels). The two original generator forms do not uniquely determine all such dynamics. Arbitrary independently bound members of the two families are not necessarily conjugate. This is a construction of compatible representations, not a claim that every functional trajectory is conjugate to every pathological trajectory.

### 4.3 Transport between the environments

The variable typed structure can be encoded in a potential hypergraph with separate presence coordinates $a_v,a_e\in\{0,1\}$. Encode

$$\iota(\Gamma,x,R)=(a_v,a_e,x,R).$$

For representable labelled nodes and edges, retaining types and incidence and using canonical empty coordinates for absent objects gives an invertible encoding on the valid image. Construction/removal becomes a change in presence. Activation is a separate distinction:

$$a_e=1,\qquad g_e=0$$

means that the relation exists but does not currently exert its effect. If history or dormant payload is retained on inactive/absent coordinates, that payload must also be carried in the encoding rather than erased. The potential hypergraph is a representational extension; an arbitrary fixed finite graph does not automatically contain all possible structures.

### 4.4 Relational contraction in both representations

The numerical displacement itself is a contraction:

$$U_i=\sum_\alpha B_{i\alpha}g_\alpha F_\alpha
=\sum_\alpha R_1(i,\alpha)R_2(\alpha)R_3(\alpha).$$

Conversely, construct a successor via a typed relational contraction/readout and take its difference from the current local state to obtain $F$. The algebra appropriate to the local operation is retained inside the construction of $V$. This is the overlap between the two forms, not a proof of universal expressivity or minimality.

### 4.5 Local dynamics and recursive modification

With fixed $B,P$ and differentiable scalar channels, the common Jacobian is

$$J=I+B[D_g(J_V-P)+D_{V-Ps}J_g].$$

Since $J_F=J_V-P$ under these conditions,

$$\boxed{J=I+B(D_gJ_F+D_FJ_g).}$$

For state-dependent $B$ or $P$, the corresponding derivative terms must be carried (or those coordinates retained in the extended state). The common form permits the destination of a write to be a state, relation, gate or transport operator. For a gate update, for example,

$$g_{t+1}=g_t+B_gD_{g_c}(V_g-P_gg_t).$$

A gate can thus regulate changes to another gate. The system can modify the conditions of its own generation through the same update grammar that governs ordinary state evolution. The law accommodates both construction and the operation of an already constructed relation.

## 5. Representative source-bound distinctions

These local examples are from the inventories and prior derivations; they are not a new set of clinical or numerical experiments.

### 5.1 Retention versus access (constructive D08, pathological D15)

$$m_{t+1}=m_t,\qquad r_t=\mathbf1_{\operatorname{sim}(q_t,m)>\theta}m.$$

A retained trace may have no operative influence for the current cue; changing the cue may restore access without additional storage. In the functional regime relevant retrieval succeeds; in the pathological regime required access fails. The activation law is shared. The observed conversational analogy to changing a prompt while retained instructions remain available does not establish the actual mechanism in an LLM.

### 5.2 Knowledge versus action selection (constructive E03, pathological E01)

$$a^*=\arg\max_a[Q(a)+gC_k(a)].$$

For a required action $a_r$ and competitor $a_d$ with $\Delta Q=Q(a_d)-Q(a_r)>0$ and $\Delta C=C_k(a_r)-C_k(a_d)>0$, $a_r$ outranks $a_d$ when $g>\Delta Q/\Delta C$ and $a_d$ outranks $a_r$ when $g<\Delta Q/\Delta C$. Knowledge $k$ is unchanged. The equality is a tie, and other competitors require their own conditions. The difference between stored instruction and operative control authority is explicit.

### 5.3 Correction versus delayed instability (constructive L04, pathological L09)

$$e_{t+1}=(1-k)e_t$$

is stable for $0<k<2$, while the one-step delayed version

$$e_{t+1}=e_t-ke_{t-1}$$

has characteristic polynomial $r^2-r+k$. For $1<k<2$ the first system converges and the delayed system has complex roots of modulus $\sqrt{k}>1$. The same correction gain, with different temporal transport, gives opposite stability outcomes.

### 5.4 Other constructive relations

- B04: Bayesian conditioning multiplies prior and likelihood and normalizes.
- D05: binding adds $uc^\top$ to $M$; retrieval contracts $Mc'$.
- G07: Boolean composition of edges generates transitive relations.
- C01: a prediction error modifies the relation responsible for the prediction.
- E02: a goal coordinate is invariant while unrelated state coordinates change; valid goal-change cues may update it.
- G10: a simulated trajectory and actual actuator occupy distinguishable coordinates.
- C14: a newly selected latent cause may expand the structure.

These examples show the need for more than a fixed state vector with undifferentiated updates. Each record's actual equation, conditions and discriminating intervention remain in its own source catalogue.

## 6. The permissible environment

A dynamic, typed, recursively writable relational environment admits:

| Capability | What it makes possible |
|---|---|
| Distinguishable state and type coordinates | Preservation of task-relevant differences |
| Composition and readout | Construction of new relations, predictions and inferences |
| Presence distinct from activation | Dormant but retained information/relations |
| Conditional causal transport | Access, competition, control and inhibition |
| Selective persistence and incorporation | Memory, maintenance, learning, context-dependent change |
| Relation and transport updates | Adaptation of the mechanisms of change |
| Structural edits | New representations, hypotheses and relations |
| Distinct hypothetical and actual coordinates | Simulation without execution |
| History, delay and stochastic transitions | Temporal, uncertain and recurrent dynamics |
| Feedback into construction conditions | Monitoring, regulation, amplification and destabilization |

The pathology and constructive candidates describe compatible faces of this environment. Pathological operation need not be inserted as a separate component. The catalogue of pathological pathways restricts and informs our understanding of admissible operating regimes; it is not an operational prerequisite of functional cognition at the common-generator level.

## 7. Complementarity and limits of constraining the generator

Removing the pathology inventory or its explicit constraints does not remove the displayed common law. The functional construction remains; the information supplied by the pathological examples disappears. The capacity for pathological operation may remain because the same operations and degrees of freedom are still present. This is a statement about the constructed law, not a proof that every component or biological pathway in the two inventories is independent.

For example, conditional access $r=gm$ can make $g=0$ appropriate when information is irrelevant and inappropriate when the required trace is retained. Equally, $g=1$ may permit relevant recall or interference. A fixed restriction on $g$ cannot by itself separate all such contexts.

Let $\mathcal F$ and $\mathcal P$ denote the functional and pathological trajectory sets under externally or contextually specified operating conditions. For the projection $\pi$ that retains only elementary operation choices, overlap can occur:

$$\pi(\mathcal F)\cap\pi(\mathcal P)\ne\varnothing.$$

If the same projected operation has both functional and pathological realizations, a constraint defined solely on that projection cannot discriminate the two. An indiscriminate prohibition can eliminate functional trajectories alongside dysfunctional ones. A constraint application is itself an operation within the environment and can instantiate an inappropriate regime. This is not a proof that all restrictions are harmful; whether a restriction discriminates appropriate from inappropriate trajectories depends on what distinctions and context it preserves.

## 8. Established result and retained residue

The two separately constructed catalogues led to compatible generator forms. Their common numerical update and displacement/successor change of coordinates are explicit algebraic constructions. The relational environment permits the generator to act upon the conditions of its own operation. The same mathematical grammar admits both constructive and pathological motion, without an added pathology-specific operator in the displayed law.

What remains unresolved is the exhaustive mapping and realization of all 316 records, minimality or uniqueness of the common generator, full dynamics of the gates and structural edit selection, and empirical applicability to humans or language-model infrastructure. The 41 original numerical checks are selected reduced-model witnesses, not tests of all records, the consolidated generator, or the proposed LLM pathology. No causal identification of the observed LLM behavior, PIE core modification, or native PIE verification is claimed here.

The original distinction motivating the investigation remains: an entity may preserve information or a represented objective while the relation governing its operative influence changes. Purpose, goal representation, selection authority and observed consequence remain distinct. This model is consolidated from the two experiments and their A/B derivations; further collision or constraint design is outside this package's scope.

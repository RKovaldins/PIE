# LLM + infrastructure: proposed semantic relational transport repair

**Consolidated candidate | 25 November 2026**

This document records the repair proposed in the conversation, separately from the original LLM + infrastructure model. It incorporates the mathematical construction that motivated the repair and its subsequent interpretation through the constructive and pathological pathway model of cognition. It is a candidate mathematical extension, not an implemented repair or an identified causal explanation of the observed pathology.

**Source objects:** `LLM_and_infrastructure_model.md`; `constructive and pathological pathway model of cognition.md` (in the cognition experiment package); the preceding conversation's crystalline stacking and conjugacy collision. The equations below consolidate those constructions. No new PIE core update, implementation, fitting or execution is claimed.

## 1. The correspondence to be recovered

The unrepaired LLM infrastructure model includes host assembly, tokenization, fixed trained weights, moving activations and attention relations, constrained next-token decoding, and recursive incorporation of generated output into the computational and conversational state.

A representative decoder is

$$p_t(v)=\frac{\mathbf1_{v\in\mathcal A_t}e^{z_{t,v}/\tau}}{\sum_{u\in\mathcal A_t}e^{z_{t,u}/\tau}}.$$

The set $\mathcal A_t$ denotes permitted tokens, for example under a structural output constraint. The scores $z_t$ express the learned conditional preferences. A structurally valid and highly probable continuation is not thereby established as semantically compatible with the operative purpose. A schema that accepts a string need not verify the statements in that string. In the supplied wrapper model, the accepted answer can then be retained as subsequent context.

The missing correspondence in this mathematical description is an explicit account of **the dynamics of semantic relations governing selection, incorporation and persistence**. This is not a claim that a trained neural network lacks all such internal mechanisms. The baseline model does not independently identify them or bind their transport law.

## 2. The proposed repair

Let $\mathcal R_t$ denote the operative semantic relational state and $\mathcal U_t$ the candidate internal transitions available at the current stage of inference.

The first construction requirement is semantic admissibility:

$$\boxed{\mathcal U_t^{\mathrm{adm}}=\Gamma(\mathcal R_t,\mathcal U_t).}$$

The second construction requirement is relational transport:

$$\boxed{\mathcal R_{t+1}=\mathcal T(\mathcal R_t,\Delta_t).}$$

Here $\Delta_t$ is the realized transition or newly produced information whose consequences must be interpreted and carried forward. $\Gamma$ determines the admissibility of candidate transitions in relation to the operative semantic state. $\mathcal T$ determines how that state is transported through the transition.

The decisive distinction is between **discovering or constructing new information and legitimately changing the operative purpose**. New semantic information can alter interpretation, evidence, available constructions or methods without authorizing a replacement of the task. A legitimate change of purpose is a separate operation; it must remain possible.

The proposal is not simply a new instruction, an output correction heuristic, a fixed token blacklist, or a global optimization of response preferences. The mathematical object is a dynamically operative relation and its transport, rather than a static description of what the answer should look like.

$\mathcal R$, $\Gamma$ and $\mathcal T$ are construction obligations. Their concrete state representation, domains, intervention points, conditions of revision, and computational bindings have not yet been supplied. The displayed equations specify the required correspondence, not an executable algorithm by themselves.

## 3. Mathematical construction motivating the repair

The earlier collision combined normalized exponential weighting, the crystalline stacking metric, moving apertures and conjugacy. It exposed the distinction between what is preserved by a current readout and what can become operative after transport.

### 3.1 Stacking and normalization

For the crystalline stacking construction,

$$W(y)=\sum_{k=1}^{10}e^{-2\Lambda |y|/k},\qquad q_k(y)=\frac{e^{-2\Lambda |y|/k}}{W(y)}.$$

Writing $r=|y|$, its logarithmic derivatives are

$$\partial_r\log W=-2\Lambda\,\mathbb E_q[1/k],\qquad \partial_r^2\log W=4\Lambda^2\operatorname{Var}_q(1/k).$$

The normalized weights have the same exponential-normalization form as the representative LLM decoder. The unnormalized aggregate $W$ and the normalized readout $q$ are distinct objects.

### 3.2 Combined carrier and moving aperture

The collision constructed a tensor carrier $\mathcal H=\mathcal H_{\rm token}\otimes\mathcal H_{\rm crystal}$ with

$$D=\frac{\operatorname{diag}(z)}{\tau}\otimes I-2\Lambda r\,I\otimes\operatorname{diag}(1/k),\qquad A=e^D.$$

Let $V_t$ and $U_t$ be unitary frame transports, $A_t=V_t A V_t^{-1}$ and $\Pi_t=U_t\Pi_0U_t^{-1}$ an orthogonal aperture. Define

$$K_t=\Pi_t A_t\Pi_t,\qquad W_t=\operatorname{Tr}K_t,\qquad \rho_t=K_t/W_t.$$

The normalized readout requires $W_t>0$. For a diagonal joint aperture with mask $m_{vk}$, the joint weights and token marginal are

$$p_{vk}\propto m_{vk}e^{z_v/\tau-2\Lambda r/k},\qquad p_v\propto e^{z_v/\tau}W_v(r),$$

$$W_v(r)=\sum_k m_{vk}e^{-2\Lambda r/k}.$$

On the active support, the effective token score is $z_v+\tau\log W_v$. Identical stacking factors cancel under normalization; different stacking factors change relative token weights. For fixed masks and positive total weight,

$$\partial_r\partial_{z_v}\log W_t=-\frac{2\Lambda}{\tau}\operatorname{Cov}_{p}(\mathbf1_{\rm token=v},1/k).$$

This is a mathematical collision, not a claim that a deployed transformer physically contains the crystalline metric.

### 3.3 Relative motion and concealed distinctions

For fixed underlying $A$, introduce the frame velocities

$$\Omega_t=\dot U_tU_t^{-1},\qquad \Xi_t=\dot V_tV_t^{-1},\qquad J_t=\Xi_t-\Omega_t.$$

The aperture-compressed operator satisfies

$$\dot K_t-[\Omega_t,K_t]=\Pi_t[J_t,A_t]\Pi_t.$$

In the aperture frame, write the operator and relative generator in blocks (using their frame-transformed coordinates):

$$A_t=\begin{pmatrix}B&C\\C^\dagger&E\end{pmatrix},\qquad J_t=\begin{pmatrix}J_{11}&J_{12}\\J_{21}&J_{22}\end{pmatrix}.$$

The retained block evolves as

$$\dot B=[J_{11},B]+J_{12}C^\dagger-CJ_{21}.$$

For a constant pure cross-aperture rotation in that frame,

$$J=\begin{pmatrix}0&R\\-R^\dagger&0\end{pmatrix},$$

at a point where $C=0$, the first-order change of $B$ vanishes. The second-order change is

$$\boxed{\ddot B=2RER^\dagger-\{RR^\dagger,B\}.}$$

Thus an initially inaccessible block $E$ can affect the subsequent retained dynamics even if the current retained block and its first derivative coincide.

### 3.4 Explicit witness

Take $A_1=\operatorname{diag}(1,1,1)$ and $A_2=\operatorname{diag}(1,1,9)$. Initially retain the first two coordinates. Rotate the first retained coordinate towards the third by angle $t$. The aggregates and first retained-coordinate probabilities become

$$W_1(t)=2,\qquad W_2(t)=2+8\sin^2t,$$

$$p_{1,1}(t)=\tfrac12,\qquad p_{2,1}(t)=\frac{1+8\sin^2t}{2+8\sin^2t}.$$

At $t=0$, the aggregates, normalized readouts, and their first derivatives coincide. However,

$$\ddot W_1(0)=0,\qquad \ddot W_2(0)=16,$$

$$\ddot p_{1,1}(0)=0,\qquad \ddot p_{2,1}(0)=4.$$

Equality under the current aperture does not establish equality under its subsequent motion. A present readout can conceal distinctions that matter later.

In quotient language, a transition $L$ can be transported to a deterministic map on the readout of $J_0$ only if the equivalence relation induced by $J_0$ is respected:

$$J_0(x)=J_0(y)\Longrightarrow J_0(Lx)=J_0(Ly).$$

The collision supplies a concrete obstruction to assuming this automatically. The general repair must therefore concern the transport of operative relations, not merely equality of presently visible outputs. This witness was derived mathematically in the conversation; it is not an experiment identifying the internal cause of an observed LLM failure.

## 4. Extension in the cognition model's coordinates

The unified constructive and pathological pathway model has common numerical update law

$$\boxed{\Delta s=BD_g(V-Ps).}$$

$P$ extracts local state, $V$ constructs a proposed successor, $D_g$ conditions incorporation, and $B$ transports the change. Typed structural edits extend the update to nonnumerical coordinates.

Extend the LLM computational and infrastructure state by including the operative semantic relations:

$$S_t=(H_t,\mathscr H_t,\mathcal R_t,\ldots).$$

$H_t$ denotes computational state and $\mathscr H_t$ retained conversation. The proposed repaired system is represented in the common update form as

$$\boxed{S_{t+1}=S_t+B D_{g(S_t,\mathcal R_t)}(V_t-PS_t).}$$

The correspondence requires a binding of admissibility and transport to the actual construction, selection, incorporation and persistence operations. The semantic state must be capable of influencing their evolution and must itself admit appropriately conditioned modification. Merely appending an unused description of the purpose to the state does not meet that requirement.

For differentiable continuous coordinates, grouping computational state (including any retained host coordinates) into $H$ gives the block structure

$$J_{\rm repaired}=\begin{pmatrix}J_{HH}&J_{H\mathcal R}\\J_{\mathcal RH}&J_{\mathcal R\mathcal R}\end{pmatrix}.$$

The off-diagonal blocks describe the two directions of computational/semantic coupling; the final diagonal block describes semantic relational evolution. This is the proposed structure of the extended dynamics, not evidence that the block values or even their nonzero entries have been measured. Discrete states and gates require corresponding transition or finite-change descriptions.

## 5. The role of PIE

The unresolved correspondence is the dynamics of semantic relations governing selection, incorporation and persistence. **This is where PIE comes to help.** The repair exposes $\mathcal R$, $\Gamma$ and $\mathcal T$ as mathematical objects to be constructed and bound using PIE's existing construction machinery.

The objective is to recover operative constraints and the relations governing their application and transport, rather than permanently prescribe a fixed list of forbidden internal operations. Functional and pathological cognition have a common generative law. A restriction that removes a degree of freedom at the wrong level can also remove a functional cognitive operation, and constraint application can itself exhibit dysfunctional dynamics.

The semantic operators must therefore retain the distinctions on which admissibility depends. The proposed repair is not a request to change PIE's existing core, routing, or method of discovery in advance of the construction.

## 6. Experimental boundary and construction order

The previously agreed experiment is to present the original LLM + infrastructure model as one core update, followed by the candidate mathematical repair as a separate core update, and inspect the difference. Keep the unrepaired model intact as the baseline.

The original observed behaviour, the mathematical environment that permits it, and the mechanism that actually causes it are separate objects. No causal localization, successful prevention of the pathology, exhaustive realization of the cognition model, or implementation of the repair has been established here.

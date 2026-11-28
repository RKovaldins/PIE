"""Make the earlier manuscript independently readable; preserve its audit sources."""
from pathlib import Path
import hashlib, json, re

HERE=Path(__file__).resolve().parent
OLD=HERE.with_name('multifaceted_holonomy_v0_1')
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def replace_once(s,a,b):
    assert s.count(a)==1, (a[:100],s.count(a))
    return s.replace(a,b)

s=(OLD/'manuscript.tex').read_text(encoding='utf-8')
s=s.replace('31 October 2026\\quad\\textbullet\\quad Research manuscript v0.1',
            '1 November 2026\\quad\\textbullet\\quad Self-contained research manuscript v0.2')
s=re.sub(r'\\claim\{[^}]*\}', '', s)
s=s.replace(r'\tableofcontents',r'\begingroup\small\setlength{\parskip}{0pt}\tableofcontents\endgroup')
a=s.index('The manuscript is an additive child')
b=s.index('There are four claim roles',a)
s=s[:a]+r'''This paper supplies its definitions, assumptions, proofs, finite inputs,
decision rules and numerical conventions directly. The internal constructions
are original project material developed in the sections and appendices below;
they are not citations to unavailable publications. References identify public
mathematical literature or the publicly available authoring software.
The archived software executions are reported observations. Their relevant
mathematical inputs and outputs are reproduced here so the argument can be
checked without access to the project repository. Documentary source hashes
and machine-specific receipts remain in the authors' audit record, outside
the reader's dependency chain.

'''+s[b:]
s=s.replace('throughout the accompanying ledger','throughout the paper')
s=s.replace(r'\cite{PIEHolonomy}',r'(specified here in Equation~\eqref{eq:split})')
s=s.replace(r'\cite{PIEGauge}',r'(defined here by the following reference choices)')
s=s.replace(r'\cite{PIEConjugate}',r'(the finite construction given below)')
s=s.replace(r'\cite{PIEDiscovery}',r'(Appendix~\ref{app:discovery})')
s=s.replace(r'\cite{PIEProducer}',r'(Appendix~\ref{app:producer})')
s=s.replace(r'\cite{PIESelection}',r'(Appendix~\ref{app:producer})')
s=s.replace(r'\cite{PIENull}',r'(Appendix~\ref{app:null})')
s=s.replace(r'\cite{PIEObserver}',r'(Appendix~\ref{app:null})')
s=s.replace(r'\cite{PIEProof}',r'(Appendix~\ref{app:closure})')
s=s.replace('the source index keeps these objects distinct.',
            'the distinct roles are the dimensionless admissibility ratio, a dimensional export, and a realization scaffold; they are not interchangeable.')
s=s.replace('The separate optimized constants normalization\n$C_{\\mathrm{constants}}$ is not this $\\Omega$.',
            'The separate optimized constants normalization\n$C_{\\mathrm{constants}}$, defined in Appendix~\\ref{app:discovery}, is not this $\\Omega$.')
s=s.replace('The three source-bound cases are\nalso sent through the installed',
            'The three cases were also sent through the installed')
s=s.replace('Native\nreceipts retain the actual matrices, composed maps and readouts; they do not\nreplace the proofs above.',
            'Those archived executions returned the matrices and readouts displayed above; the proofs and Appendix~\\ref{app:controls} make their mathematical content independently checkable.')
s=s.replace('The source then gives two different operational realizations.',
            'The project associates this finite rank construction with two operational realizations.')
s=s.replace('The package explicitly says these lanes\nshare an interface, not a mechanism.',
            'Here their shared interface means the retained off-diagonal count $I=60$; it does not assert a shared whole-system mechanism.')
s=s.replace('The source quadratic $(x_1-x_2)^2$', 'The source-state quadratic $(x_1-x_2)^2$')
s=s.replace('The native witness records where the probe\nis measured',
            'The probe is measured on the source state before the even projection; its two values are $0$ and $36$')
s=replace_once(s,r'''The recent research made those moves callable.''',r'''PIE is the project name for the executable research system considered here.
Its relevant operations preserve an input, a declared transformation, the
executed consequence and a comparison with the initial demand as separate
records. A \emph{pile} is a structured demand: capabilities, constraints,
constituent evidence, and the relations still requiring construction.
A \emph{seat} is an explicitly assigned operational role, not an assertion of
physical truth. \emph{Residue} is an unresolved distinction retained with its
scope and consequence. These terms will be realized by explicit maps and
finite decision rules below.

The recent research made those moves callable.''')
s=replace_once(s,r'''The project contribution is not that writing these two expressions proves''',r'''Here $m_{\mathrm{Pl}}=\sqrt{\hbar c/G}$ is the unreduced Planck mass,
$m_p$ the proton mass, $\alpha_{\mathrm{fs}}=k_e e^2/(\hbar c)$ the
fine-structure constant and $k_e$ Coulomb's constant. Dividing
$k_e e^2/r^2$ by $Gm_p^2/r^2$ gives the first identity directly.
The candidate's $|I_X|$ denotes the scalar interface count $I=60$ in this
branch; it is not a norm of the operator $I_X$ in Equation~\eqref{eq:split}.
The repeated notation is resolved by this explicit typing.

The project contribution is not that writing these two expressions proves''')
a=s.index('ENGINE carries the request, stages and actual executor returns.')
b=s.index('\\section{Conclusion',a)
s=s[:a]+r'''The orchestration layer, ENGINE, retains the demand and the returned
consequence at each development stage. Preparation checks byte identity and
keeps claim roles; compilation checks that the authored document renders.
Neither operation supplies a missing physical premise or proves a theorem
because a PDF exists. The current revision changes presentation and exposes
the existing inputs. Earlier scientific and software executions are not
described as newly repeated experiments.

'''+s[b:]
a=s.index('\\section{Evidence map and reproduction}')
b=s.index('\\section{Compact notation',a)
s=s[:a]+r'''\section{A reproducible finite discovery construction}
\label{app:discovery}

\subsection{Three policies and their exact decision domain}
Write $s,r,p,v\in\{0,1\}$ for retained support, residue, physical/readout
correspondence and provenance. The domain is all $2^4=16$ valuations.
The three supplied policies set the admission variable $a$ by
\begin{equation}
 a_{\mathrm{internal}}=s,\qquad
 a_{\mathrm{scalar}}=p,\qquad
 a_{\mathrm{coupled}}=s\land r\land p\land v.
 \label{eq:policies}
\end{equation}
The requested property is $a\Rightarrow(s\land r\land p\land v)$.
The first policy fails at $(s,r,p,v)=(1,0,1,1)$; the second fails at
$(0,1,1,1)$. The coupled policy satisfies it and admits $(1,1,1,1)$.
The latter nonempty admission is required: the reject-everything policy
$a=0$ would otherwise satisfy the implication vacuously.

For the surviving policy, search all subsets $U$ of the four conditions.
Require that $\bigwedge U$ be satisfiable and that it imply the coupled
admission. The unique inclusion-minimal sufficient set is all four
conditions. Deleting any one leaves a counterexample with that condition
false and the other three true. Reordering their conjunction leaves the
result unchanged. Exhaustive Boolean enumeration reproduces this solver
result; no repository-specific solver or private data are needed.
This is the executable meaning of owner abstraction, inverse sufficient
conditions and deletion discrimination in this example. The candidate
policies and their interpretation are supplied premises, not inferred laws
of physics.

\subsection{The numerical construction that supplies the conditions}
Let $u=2\pi$, $\beta=1/60$, $\Omega=2640/2641$ and $\rho=1/2641$.
Besides that retained normalization, let $\Omega_q$ be a distinct, externally
supplied mass-branch coordinate. The construction is
\begin{align}
 \alpha&=\frac{11\beta}{4u\Omega},&
 r_{pe}&=\frac{\Omega_q}{\epsilon}
       \left(1+\frac\beta4\right)
       \left(1+\frac{s_0\beta}{44}\right),\\
 m_{\mathrm{Pl}}&=\sqrt{\hbar c/G},&
 q&=\frac{m_p/m_{\mathrm{Pl}}}{r_{pe}^{\mathrm{ref}}},\\
 F_{\mathrm{constructed}}&=\frac{\alpha}{(r_{pe}q)^2},&
 F_{\mathrm{reference}}&=\frac{k_e e^2}{Gm_p^2},\\
 L_{\mathrm{candidate}}&=36+\frac{11}{2I}
               +\log_{10}(1+8\beta^2/5),& I&=2k(11-k).
 \label{eq:fullnumeric}
\end{align}
Here $r_{pe}$ is the generated proton/electron mass ratio and $q$ is the
electron/Planck bridge formed from the supplied reference ratio. This use
of a reference ratio is an input, not an independently derived electron
mass. The value $\Omega_q$ is not $\Omega$.

All floating inputs used in the recorded example are given here. They are
fixed historical calculation inputs, not a claim to replace current
recommended values; NIST supplies the conventional constants reference
\cite{NISTConstants}.
\begin{center}\small
\begin{tabular}{ll}
\toprule
Input & Value\\\midrule
$n,k$ & $11,5$\\
$\epsilon$ & $0.0006631455962162305$\\
$\Omega_q$ & $1.2124998920863397$\\
$s_0$ & $0.18700344626421092$\\
$r_{pe}^{\mathrm{ref}}$ & $1836.152673426$\\
$k_e$ & $8987551792.3\ \mathrm{N\,m^2\,C^{-2}}$\\
$e$ & $1.602176634\,10^{-19}\ \mathrm C$\\
$G$ & $6.6743\,10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$\\
$m_p$ & $1.67262192595\,10^{-27}\ \mathrm{kg}$\\
$\hbar$ & $1.054571817\,10^{-34}\ \mathrm{J\,s}$\\
$c$ & $299792458\ \mathrm{m\,s^{-1}}$\\
\bottomrule
\end{tabular}\end{center}
The separate normalization is
\begin{equation}
 C=1-\left(\frac{\beta^2}{120}-\frac{2\epsilon^2}{16}\right)
   =0.9999977401554454\quad\hbox{for these inputs}.
\end{equation}
Its normalization trial multiplies both $\alpha$ and $r_{pe}$ by $C$.
Reconstruction equalities use relative tolerance $10^{-11}$ and zero
absolute tolerance. This tolerance compares reconstructions of the same
calculation; physical agreement is not an admission predicate.

For clarity, the twelve tests are stated explicitly. Support is the
conjunction of $n=11$, $k\in\{5,6\}$, $S+I+R=121$, $\beta=1/I$,
$\Omega=44I/(44I+1)$ and $u=2\pi$. Residue requires
$\Omega+\rho=1$, $0<\Omega\leq1$, $\rho\geq0$. Physical correspondence
requires $(11/(4\alpha))/(u/\beta)=\Omega$ and preservation of baseline
$\alpha$ and $F_{\mathrm{constructed}}$. Provenance requires the displayed
generated $r_{pe}$, fixed reference $\alpha_{\mathrm{reference}}$ and
$F_{\mathrm{reference}}$, and no post-construction retuning of $q$.
The reference fine structure is $k_e e^2/(\hbar c)$.
A missing bridge makes the force comparison unknown, rather than false.
Known failed tests take precedence over unknown ones when assigning rejection.

\subsection{All eleven interventions and their returned groups}
Each row starts afresh from the baseline. A $1$ is a passed group, $0$ a
failed group and $?$ a missing comparison. ``Admit'' is bounded to these
construction checks.
\begin{center}\small
\begin{tabular}{p{.55\linewidth}cccc l}
\toprule
Intervention & $s$ & $r$ & $p$ & $v$ & Result\\\midrule
Identity &1&1&1&1& Admit\\
Complement $k=6$, same EM channel &1&1&1&1& Admit\\
Coherent kg-to-g unit transport &1&1&1&1& Admit\\
Remove orbit factor: $u=1$ &0&1&0&1& Reject\\
Erase residue: $\rho=0$ &1&0&1&1& Reject\\
Promote retained face: $\Omega=1,\rho=0$ &0&1&0&1& Reject\\
Change $\beta$ alone by factor $1.01$ &0&1&0&1& Reject\\
Replace $\Omega_q$ by $\Omega$ &1&1&0&1& Reject\\
Apply $C$ to $\alpha,r_{pe}$ &1&1&0&0& Reject\\
Remove bridge $q$ &1&1&?&1& Open\\
Compensating scalar camouflage &0&0&1&0& Reject\\
\bottomrule
\end{tabular}\end{center}
Unit transport replaces $(m_p,G,\hbar,k_e)$ by
$(tm_p,G/t,t\hbar,tk_e)$ with $t=1000$; both masses then scale together.
Scalar camouflage multiplies both $\beta$ and $\Omega$ by $1.01$, sets
$\rho=1-\Omega$, computes the altered force, and multiplies its bridge by
$\sqrt{F_{\mathrm{altered}}/F_{\mathrm{baseline}}}$. The two scalar
readouts survive, but counted support, residue domain and bridge provenance
do not. This is a constructive example of why equal outputs alone do not
identify equal generating routes.

With the displayed inputs the baseline returns
\begin{align}
 \log_{10}F_{\mathrm{reference}}&\simeq36.0918608988356,\\
 L_{\mathrm{candidate}}&\simeq36.09185964355583,\\
 \log_{10}F_{\mathrm{constructed}}-L_{\mathrm{candidate}}
   &\simeq7.904047478746179\,10^{-7},\\
 \log_{10}F_{\mathrm{reference}}-L_{\mathrm{candidate}}
   &\simeq1.255279769907247\,10^{-6}.
\end{align}
These are different residuals against different operands. Neither is used
as a truth grade. A common rescaling of $\beta$ and $\Omega$ can leave
$\alpha$ fixed; reciprocal changes of $r_{pe}$ and $q$ can leave the force
fixed. Source constraints therefore carry information those two readouts
alone cannot recover.

\section{Producer construction and finite selection, without a hidden action}
\label{app:producer}
The actual finite domain is
\begin{equation}
 \Lambda\in\{11/4,11/5\},\quad \zeta>0,\quad\zeta^2=2,
 \quad s\in\{-1,+1\},\quad
 R_s=s\,\diag(\Lambda/\zeta,\Lambda/\zeta,\Lambda).
\end{equation}
The bridge is the identity and the spatial reference metric is positive
Euclidean. Thus $g=R_s^TR_s$, $g_L/g_T=\zeta^2$ and
$\det R_s=s\Lambda^3/\zeta^2$. Here the same sign multiplies all three
diagonal entries, as in the main-text producer definition.
The restrictions $\zeta^2-2=0$ and $4\Lambda-11=0$ are explicit polynomial
premises. They are the clean finite restriction used by the software, not
a numerical solution of a general action field equation.

After the first restriction the two scales and two signs yield four
members. The second selects $\Lambda=11/4$ and yields two. Restricting to
positive orientation selects $s=+1$ and yields one. To reproduce the empty
case, instead restrict $0<\zeta\leq1$ while retaining $\zeta^2=2$:
there is no admissible member. To reproduce the independent parameter
control, remove the clean-anisotropy premise, take $\zeta=3/2$, and compute
$g_L/g_T=9/4$ from the same formula. These are different domains, not a
single domain with its rules altered invisibly.

The broader proposed field has a response producer $R^a{}_i$, an internal
index $i$, a response-frame index $a$ and a state field $\Xi$.
It is meant to obey stationarity of an action
$S_{\mathrm{engine}}[\Xi,R]$ with respect to both fields. The finite
example above does not require that functional to be known. In particular,
the relation $R^a{}_i=e^a{}_{\mu}\Pi^{\mu}{}_i$ identifies the intended
frame/bridge roles without specifying a unique spacetime solution.
The missing numerical functionals, couplings and boundary data remain open.
No omitted action is being invoked as a proof of the four finite counts.

\section{All maps needed for null and shell recovery}
\label{app:null}
Take the declared signature space $V=\mathbb R^4$, with coordinates
$(g_{11},g_{22},g_{33},\det R)$. The transport before readout is $I_4$.
The visible aperture and complementary retained channel are
\begin{equation}
 A=\begin{pmatrix}1&0&0&0\\0&1&0&0\\0&0&1&0\end{pmatrix},
 \qquad B=\begin{pmatrix}0&0&0&1\end{pmatrix}.
\end{equation}
For erased recovery take $B_0=(0,0,0,0)$ instead.
Then $\rank[A;B_0]=3$, whereas $[A;B]=I_4$ has rank four and its
left inverse is $I_4$. On the clean pair
\begin{equation}
 x_\pm=(121/32,121/32,121/16,\ \pm1331/128)^T,
\end{equation}
$Ax_+=Ax_-$ but $Bx_+\ne Bx_-$. The difference in retained determinant
is $1331/64$. The visible metric-volume product is
$g_{11}g_{22}g_{33}=1771561/16384$ on both states.
These explicit matrices reproduce the reported rank and comparison
statuses. The rank is ambient-signature rank; on the two-member family it
expresses the loss or retention of orientation. Neither case purports to
recover nine arbitrary matrix entries from four coordinates.

For the shell example define
\begin{equation}
 J=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
 P_+=(I+J)/2,\quad P_-=(I-J)/2.
\end{equation}
Then $J^2=I$, $P_+P_-=0$, and $P_++P_-=I$. The maps $E,O$ in the
main text are precisely $P_+,P_-$. Joint recovery is addition:
$(y_+,y_-)\mapsto y_++y_-$. A more general retained transport
$(gP_+x,hP_-x)$, for specified nonzero scalars $g,h$, has inverse
$y_+/g+y_-/h$ on its image. A zero even readout of a redistribution
therefore need not erase its odd carrier. This is the complete two-sector
algebra; no unprovided galaxy data or physical shell model is needed to
check this calibration.

\section{Proof closure as an explicit conditional construction}
\label{app:closure}
The project's proof discipline can be stated here without an external
theorem packet. Fix a domain $D$, a set $K$ of admitted inference rules,
and a packet
\begin{equation}
 \theta=(A,C,\mathcal P,B,\rho,\mathrm{Prov}).
\end{equation}
These entries mean assumptions, conclusion, proof graph, claim boundary,
unresolved residue and provenance. The graph is finite or well-founded:
every premise has lower rank than the conclusion it supports. A proof
transition is sound if its premises imply its conclusion on $D$.
Two packets are equivalent only if the admitted conclusions, interventions,
boundaries and separator tests do not distinguish them.

An essential distinction is one whose change alters a conclusion, domain,
active obligation or equivalence class. Let $\mathcal D(\theta)$ contain
the assumptions, inference receipts, derived claims, failures and boundaries
made available to the recovery process. Assume a sorting map preserves
all genuine separators, ancestry and residue. A recovery map is faithful
on the admitted packet family if it returns each packet's correct
equivalence class from that sorted evidence.

\begin{proposition}[Conditional proof closure]
Suppose every proof leaf is an admitted assumption or established premise,
every edge is sound on $D$, and the graph is well-founded. Then $A$
entails $C$ on $D$. If, additionally, essential distinctions are faithfully
exported, sorting preserves separators, recovery is faithful, the claim
boundary is witnessed and all active obligations are discharged, the
packet may close on that domain. Remaining residue can be carried with
closed status only if varying it cannot alter an admitted conclusion,
boundary or active obligation.
\end{proposition}
\begin{proof}
Well-founded induction propagates consequence from the leaves through every
sound edge to $C$. For recoverability, suppose two admitted packets differ
essentially but their exported, sorted evidence is identical. A recovery
function receives the same input and returns the same class for both,
contradicting faithfulness. Thus essential distinctions must have
separating descendants; the stated sorting condition prevents their
erasure. The additional closure gates inspect the boundary and unresolved
obligations. Outcome-changing residue leaves the packet open by the
given definition of closure; outcome-invariant residue does not change
the established consequence. This is a conditional construction, not a
method for deriving soundness from a packet's self-description.
\end{proof}
This proposition states the needed discipline directly. Byte hashes locate
evidence; they do not establish soundness. A rendered paper can contain
labelled hypotheses and open constructions without promoting them to
closed theorems.

\section{Independent computation from the printed controls}
\label{app:controls}
The following Python 3 example requires only the publicly available
SymPy package for exact matrices. It reads no external files and contacts
no services. The Boolean part can equally be checked by hand over sixteen
valuations. Every matrix it uses is printed in the main text or above.
\begin{Verbatim}[fontsize=\scriptsize]
from itertools import product, combinations
from sympy import Matrix, eye, diag, Rational, symbols
A = Matrix([[0,-1,0],[1,0,0],[0,0,1]])
B = Matrix([[1,0,0],[0,0,-1],[0,1,0]])
C = Matrix([[1,1,0],[0,1,0],[0,0,2]])
H = B.inv()*A.inv()*B*A
assert H == Matrix([[0,0,-1],[1,0,0],[0,-1,0]])
x = Matrix([1,2,3])
assert H*x == Matrix([-3,1,-2])
assert (H*x).dot(H*x) == x.dot(x) == 14
Hp = C*H*C.inv()
metric = C.inv().T*C.inv()
assert Hp.T*metric*Hp == metric
assert Hp*C*x == C*H*x
lam = symbols('lam')
assert H.charpoly(lam).as_expr() == lam**3-1
assert Hp.charpoly(lam) == H.charpoly(lam)
h = [eye(3), A, B*A, B, eye(3)]
T = eye(3)
for i in range(4): T = (h[i+1]*h[i].inv())*T
assert T == eye(3)
assert A*B != B*A
P = Matrix([[0,1],[1,0]])
B5 = Matrix([[25,30],[30,36]])
B6 = Matrix([[36,30],[30,25]])
assert P*B5*P == B6 and P*P == eye(2)
assert set(B5.eigenvals()) == set(B6.eigenvals()) == {0,61}
for k in (5,6):
    assert k*k + 2*k*(11-k) + (11-k)**2 == 121
visible = Matrix([[1,0,0,0],[0,1,0,0],[0,0,1,0]])
retained = Matrix([[0,0,0,1]])
assert visible.rank() == 3
assert visible.col_join(retained) == eye(4)
rows = list(product((False,True),repeat=4))
policies = [lambda z:z[0], lambda z:z[2], lambda z:all(z)]
survive = [i for i,f in enumerate(policies)
           if any(f(z) for z in rows)
           and all(not f(z) or all(z) for z in rows)]
assert survive == [2]
for size in range(5):
    for U in combinations(range(4),size):
        sufficient = all(not all(z[i] for i in U) or all(z)
                         for z in rows)
        assert sufficient == (size == 4)
print('Exact transport, rank and finite-policy checks passed')
\end{Verbatim}
For numerical reconstruction, substitute the printed constants into
Equation~\eqref{eq:fullnumeric}, apply each intervention independently,
and evaluate the twelve tests in Appendix~\ref{app:discovery}. Ordinary
double precision reproduces the displayed rounded residuals; exact
arithmetic gives the algebraic identities. Reproducing those consequences
does not reproduce unreported measurements or fill the open action problem.

'''+s[b:]
# The bibliography must contain public sources only; original project material
# is now mathematical content of the article, with labelled sections.
a=s.index(r'\bibitem{PIEHolonomy}')
b=s.index(r'\end{thebibliography}',a)
s=s[:a]+r'''\bibitem{NISTConstants} National Institute of Standards and Technology.
\emph{Fundamental Physical Constants: 2022 CODATA recommended values}.
\url{https://physics.nist.gov/cuu/Constants/}. Accessed 1 November 2026.
The numerical example in this paper fixes its own listed historical inputs.
\bibitem{ORX} alphaXiv/OpenResearch. \emph{orx-paper authoring skill},
public software source, commit
\texttt{f6b1ff31b25e3252143f31911c34ce4135000a8e}.
\url{https://github.com/alphaXiv/OpenResearch/blob/f6b1ff31b25e3252143f31911c34ce4135000a8e/agent-skills/orx-paper/SKILL.md}.
Used for adapted authoring mechanics, not for the physical calculations.
'''+s[b:]
s=s.replace('Accessed 31 October 2026.','Accessed 1 November 2026.')
s=s.replace(r'\begin{Verbatim}[fontsize=\scriptsize]',r'{\scriptsize'+'\n'+r'\begin{verbatim}')
s=s.replace(r'\end{Verbatim}',r'\end{verbatim}'+'\n}')
(HERE/'manuscript.tex').write_text(s,encoding='utf-8')
case=json.loads((OLD/'MANUSCRIPT_CASE.json').read_text())
case['target']='Self-contained revision of The Dichotomy of a Multifaceted Holonomy: definitions, proofs, inputs, transformations and recovery methods included; public references only in reader-facing bibliography.'
case['claims'].append({'id':'self_contained_revision','kind':'design_commitment','statement':'The article supplies the finite mathematical content formerly delegated to internal references.','assumptions':[], 'boundary':'Local audit sources remain metadata; public literature is not substituted as evidence for original unpublished results.','evidence':[{'source':{'path':str((OLD/'manuscript.tex').resolve()),'sha256':sha(OLD/'manuscript.tex')},'role':'earlier_manuscript'}]})
(HERE/'MANUSCRIPT_CASE.json').write_text(json.dumps(case,indent=2)+'\n',encoding='utf-8')
mapping={
 'PIEHolonomy':'section: generator, cut product and reservoir',
 'PIEGauge':'subsection: invariant seat can change',
 'PIEConjugate':'section: earlier conjugate construction',
 'PIEDiscovery':'appendix: complete finite discovery construction',
 'PIEProducer':'appendix: producer construction and finite selection',
 'PIESelection':'appendix: producer construction and finite selection',
 'PIENull':'appendix: all maps needed for null and shell recovery',
 'PIEObserver':'appendix: all maps needed for null and shell recovery',
 'PIEProof':'appendix: proof closure as explicit conditional construction',
 'companion file prerequisites':'appendix: independent computation and inline input tables'}
(HERE/'REFERENCE_MIGRATION.json').write_text(json.dumps({'parent':{'path':str(OLD/'manuscript.tex'),'sha256':sha(OLD/'manuscript.tex')},'replacements':mapping},indent=2)+'\n')
print(json.dumps({'tex':str(HERE/'manuscript.tex'),'characters':len(s),'internal_bibitems_remaining':re.findall(r'\\bibitem\{PIE[^}]*\}',s)}))

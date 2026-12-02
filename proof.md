# Certified finite-grid minimization of finite-time work

## Result

Fix a compact set of control values and a finite time horizon. Consider an overdamped Langevin particle driven by a predetermined control, with instantaneous jumps admitted and with equilibration allowed after the switch. Under the uniform regularity and moment hypotheses below, the best protocol chosen from a finite control grid and held constant on each of $N$ equal time intervals has mean work $W_{N,\delta}$ satisfying

$$
0\le W_{N,\delta}-\inf W\le C_t\,\frac{\tau}{N}+C_a\,\delta .
$$

Here $\delta$ is the cover radius of the control grid. We give constants in terms of bounds on the supplied potential and the initial law. The competing protocols have no common bound on the number of jumps, switching rate, or total variation. The theorem applies to smooth anharmonic as well as harmonic potentials. A localization argument gives a convergent sequence with explicit truncation error for a wider class that includes dissipative quartic traps. The order-one bound for the untruncated problem is asserted under the uniform derivative hypotheses of the first theorem.

## Model and work identity

Write $\vartheta=k_BT>0$, $D=\mu\vartheta$ with $\mu>0$, and $f=U(\cdot,\lambda_f)$. Let $\tau>0$ and let $a:[0,\tau]\to A$ be deterministic and measurable, with $A\subset\mathbb R^m$ compact and $\lambda_i,\lambda_f\in A$. At the two endpoints one may jump from $\lambda_i$ to the starting control and from the last control to $\lambda_f$. The diffusion and the generators are

$$
dX_t=b_{a(t)}(X_t)\,dt+\sqrt{2D}\,dB_t,\qquad
b_u=-\mu\nabla U(\cdot,u),\qquad L_u=b_u\cdot\nabla+D\Delta .
$$

The initial law $\rho_i$ is Gibbs at $\lambda_i$. Put $c_u=-L_u U(\cdot,u)=(|b_u|^2+D\,\mathrm{div}\,b_u)/\mu$. For a piecewise smooth protocol with finitely many jumps, applying Itô's formula on its smooth segments and including the changes of $U$ at fixed $X$ at the jumps gives

$$
W(a)=\mathbb E\left[f(X_\tau)+\int_0^\tau c_{a(t)}(X_t)\,dt\right]
     -\mathbb E[U(X_0,\lambda_i)] . \tag{1}
$$

Along a smooth segment the drift of $U(X_t,a(t))$ is $L_{a(t)}U(X_t,a(t))+\partial_a U(X_t,a(t))\dot a(t)$. For the physical work identity, assume $U$ is jointly smooth on a neighborhood of the allowed values, and $U$, $\nabla_x U$ and $\partial_a U$ grow at most as $C_U w_m$, uniformly on the allowed set, for an order $m$ with a uniform finite $2m$-th moment of $X_t$. The moment bound makes the martingale mean zero and the smooth work integrable. The finite-variation chain rule gives the energy balance pathwise for a bounded-variation protocol, with exact energy differences at its jumps. If jumps accumulate, form the total pathwise work before taking its expectation. The endpoint energies, integrated $c$, and square-integrable martingale make this total integrable. We use the right side of (1) to extend the cost to measurable controls. The theorem shows that the resulting infimum equals the infimum over piecewise-constant protocols with finitely many jumps. The terminal law is free. The potential is fixed during subsequent equilibration, when there is no further work.

## Uniform estimates and the theorem

Let $w_p(x)=(1+|x|^2)^{p/2}$. For a scalar function $g$ use the seminorm
$$
[g]_{4,2}=\max_{1\le j\le4}\sup_x \frac{\|D_x^j g(x)\|}{w_2(x)},
$$
with Euclidean multilinear operator norms. For the proof it suffices to assume the following bounds for the drift and the Bolza objective in (1). The coefficients are continuous in the controls, and the indicated spatial derivatives are continuous in position.

- $|b_u(x)|\le B w_1(x)$ and $\|D_x^j b_u(x)\|\le B$ for $1\le j\le4$, uniformly in $u$. Take $B>0$.
- $[f]_{4,2}\le F$, $\sup_{u\in A}[c_u]_{4,2}\le G$, and $|f|+\sup_{u\in A}|c_u|\le C w_2$ for some finite $C$.
- $|b_u(x)-b_v(x)|\le H_b |u-v| w_1(x)$ and $|c_u(x)-c_v(x)|\le H_c |u-v| w_2(x)$.
- The initial law satisfies $\mathbb E w_4(X_0)<\infty$, and the initial energy in (1) is integrable.

For the Langevin model, these assumptions on $c,f$ follow, for example, if the bound on the derivatives of $b$ extends to order five, the drift satisfies the stated control Lipschitz bound, and $\|D_x b_u-D_x b_v\|\le H_b |u-v|$. One can take $F=B/\mu$, $G=(16B^2+DdB)/\mu$, and $H_c=(2BH_b+DdH_b)/\mu$, where $d$ is the position dimension. The formula for $c$, the spatial product rule, and the control difference of a squared norm give these choices.

Define $\kappa_p=p B+Ddp(p-1)$ for $p=2,4$. Then $L_u w_p\le\kappa_p w_p$, and $\mathbb E[w_p(X_{s+t})\mid X_s=x]\le e^{\kappa_p t}w_p(x)$ for any given continuation of the protocol. These inequalities follow by differentiating $w_p$ and applying Itô's formula with stopping and Grönwall's inequality. Define the flow derivative bounds
$$
R_1=e^{B\tau},\qquad
R_j=B\tau e^{B\tau}
 \sum_{\substack{\pi\in\mathcal P_j\\|\pi|\ge2}}\prod_{I\in\pi}R_{|I|},\quad j=2,3,4,
$$
where $\mathcal P_j$ is the set of partitions of $\{1,\ldots,j\}$. Set
$$
S=\max_{1\le j\le4}\sum_{\pi\in\mathcal P_j}\prod_{I\in\pi}R_{|I|},\quad
V=e^{\kappa_2\tau}S(F+\tau G),\quad M=e^{\kappa_4\tau}\mathbb E w_4(X_0).
$$
The two constants in the theorem can be taken as
$$
C_t=M\tau\left[(2B^2+5DdB+D^2d^2)V+(B+Dd)G\right],\qquad
C_a=M\tau(H_b V+H_c). \tag{2}
$$

### Proof

**Continuation derivatives.** Fix any future deterministic measurable protocol on an interval of length at most $\tau$. Its continuation payoff $v(x)$ is the expected terminal $f$ plus the expected integrated $c$, conditional on starting at $x$. In the random integral equation for $X$, the additive noise has zero spatial derivative. Differentiating with respect to the initial $x$ gives the first variation bound $R_1$ by Grönwall. At order $j\ge2$ the term for the one-block partition is $D_x b\,D_x^j X$. All other forcing terms are bounded by $B\sum_{|\pi|\ge 2}\prod_{I\in\pi}R_{|I|}$. Integration with the same Grönwall factor gives the displayed $R_j$. Differentiation is valid by difference quotients in the integral equation with bounded spatial derivatives, even when the time dependence is measurable. Differentiating the expected payoff is justified by these uniform bounds and the moment estimate, locally uniformly in $x$. The partition formula for derivatives of compositions now gives $[v]_{4,2}\le V$.

**One interval.** Start at $x$ and consider an interval of length $h=\tau/N$, with control $a(t)$ on that interval. Let $P^a_{0,t}$ denote expectation at time $t$ for this start. Itô's formula twice gives the following local payoff expansion with continuation $v$:
$$
\begin{aligned}
P^a_{0,h}v(x)+\int_0^h P^a_{0,t}c_{a(t)}(x)\,dt
 &= v(x)+\int_0^h (L_{a(t)}v+c_{a(t)})(x)\,dt + R_a(x),\\
|R_a(x)|&\le \frac{h^2}{2}\,e^{\kappa_4 h}w_4(x)E,\quad
E=(2B^2+5DdB+D^2d^2)V+(B+Dd)G .
\end{aligned}
$$
For the first part, the remainder is the integral over $0\le s\le t\le h$ of $P^a_{0,s} L_{a(s)} L_{a(t)}v(x)$. For the running cost, it is the integral on the same triangle of $P^a_{0,s}L_{a(s)}c_{a(t)}(x)$. The inner function $L_{a(t)}v$ or $c_{a(t)}$ is evaluated at a fixed $t$ when applying the second formula, so no time derivative of $a$ occurs. The product rule and $|\Delta g|\le d\|D_x^2g\|$ show that
$$
|L_uL_v g|\le (2B^2+5DdB+D^2d^2)[g]_{4,2}w_4,\qquad
|L_u c_v|\le (B+Dd)G w_4,
$$
where the subscripts $u,v$ in these two operator bounds are control values. Spatial localization justifies both Itô applications. Conditional on the fixed start $x$, all finite moments of the path supremum follow from the linear growth of $b$ and the moments of the Brownian supremum. The $w_4$ bound gives integrability on the triangle and is sufficient after averaging the local bound over the random start.

Take a finite $\delta$-net $A_\delta\subset A$ and a measurable nearest-grid map $q:A\to A_\delta$, breaking ties by index. For comparison, draw one time $S_h$ uniformly on the interval, independently of the initial state, Brownian motion, and all other draws, and hold $q(a(S_h))$ during the whole interval. Averaged over the draw, the difference between the two first-order terms is bounded by $h\delta\,w_4(x)(H_b V+H_c)$. This follows by integrating the difference $L_{q(a(t))}v+c_{q(a(t))}-L_{a(t)}v-c_{a(t)}$ over $t$. The original control and the random constant each have a remainder bounded by the preceding estimate.

**All intervals.** Replace the intervals from left to right, retaining the original deterministic future after the interval being replaced. The prefix is a mixture of deterministic controls independent of the noise. At interval $j$, its starting moment is bounded by $e^{\kappa_4 jh}\mathbb E w_4(X_0)$, for $0\le j<N$. Consequently the sum of the $N$ errors is at most $M\tau[hE+\delta(H_bV+H_c)]$. The fully replaced protocol is a mixture of finitely many deterministic grid sequences. At least one of the sequences has mean work at most the mixture mean. Since this works for each $a$, taking the infimum and using feasibility of every grid protocol proves (2).

### Using the bounds

For a fixed grid, start the particle from $\rho_i$ for each candidate control sequence. Evaluate (1) using the exact frozen-control semigroups or enclosures thereof and minimize over the sequences. This is a finite search and may be exponential in $N$. If its cost evaluations have absolute error at most $\epsilon$, the smallest reported value $w$ satisfies $W^\star\in[w-\epsilon-C_th-C_a\delta,\,w+\epsilon]$. A sequence selected by the reported costs attains work at most $W^\star+C_th+C_a\delta+2\epsilon$. Nested dyadic time grids and nested control nets give decreasing exact upper bounds and a sequence of protocols with work converging to the infimum. The claim concerns a minimizing sequence and its work. Convergence of the controls to a single admissible minimizer is unnecessary for this claim.

### A finite evaluator with a separate error bound

The cost evaluations can themselves be reduced to finite sums. Use substeps of length $\ell=\tau/(N n_s)$ for a positive integer $n_s$, holding each grid control $u$ over its $n_s$ substeps. Use
$$
Y_{k+1}=Y_k+\ell b_u(Y_k)+\sqrt{2D\ell}\,\xi_k,\qquad
\text{running cost } \ell c_u(Y_k).
$$
The components of $\xi_k$ are independent uniform signs, and the vectors are independent across substeps and of $Y_0$. These vectors have zero mean, identity covariance and vanishing third moments. Start with a finite initial law $\widehat\rho_i$, and take the finite expectation over the $2^d$ outcomes per substep and the initial law. This is a deterministic quadrature formula, with the probability notation used for the proof.

For a proof of its error, put
$$
Q=(1+B\tau+\sqrt{2D\tau d})^2,\quad
K_4=4B+4D(d+2)+4D^2d^2\tau,\quad
E_{\rm q}=VQ(B^2/2+DdB+D^2d^2/6).
$$
For a fixed starting point $x$, all positions used in expanding the drift and noise steps have $w_2$ at most $Qw_2(x)$. Write $z=x+\ell b_u(x)$. A second-order Taylor bound from $x$ to $z$ gives the term $B^2/2$ in $E_{\rm q}$. Taylor expansion at $z$ through degree three and averaging over $\xi$ gives $v(z)+D\ell\Delta v(z)$ with fourth-order remainder bounded by $VQ D^2d^2\ell^2 w_4(x)/6$. Moving $\Delta v(z)$ back to $x$ adds the $DdB$ term. Thus the absolute error between the quadrature step with running cost and $v(x)+\ell(L_uv+c_u)(x)$ is at most $\ell^2 E_{\rm q} w_4(x)$. The exact diffusion step differs from the same first-order expansion by at most $\ell^2 e^{\kappa_4\ell}Ew_4(x)/2$, from the one-interval proof.

For moment propagation, with $\sigma=\sqrt{2D\ell}$,
$$
\mathbb E w_4(z+\sigma\xi)
 = w_4(z)+2\sigma^2d\,w_2(z)+4\sigma^2|z|^2+\sigma^4d^2 .
$$
Since $w_1(z)\le(1+B\ell)w_1(x)$, the right side is at most $e^{K_4\ell}w_4(x)$. Replacing exact substeps by quadrature substeps from left to right, using the exact future protocol for $v$, bounds the difference in work, with the same initial law $\widehat\rho_i$, by
$$
\epsilon_{\rm q}
=\tau\ell e^{K_4\tau}\mathbb E_{\widehat\rho_i} w_4
 \left[E_{\rm q}+\tfrac12 e^{\kappa_4\ell}E\right].
$$
The bound is uniform over the finite grid search.

To quantify initial-law quadrature separately, couple $X_0\sim\rho_i$ and $Z_0\sim\widehat\rho_i$ with known
$$
\epsilon_{\rm i}=\mathbb E\big[|X_0-Z_0|\,(w_2(X_0)+w_2(Z_0))\big].
$$
The exact continuation bound and the mean-value theorem give error at most $V\epsilon_{\rm i}$ from replacing the initial law while keeping the initial energy fixed. If the initial energy is also computed on $\widehat\rho_i$, its additional error is at most $F_i\epsilon_{\rm i}$ provided $F_i=\sup_x \|\nabla U(x,\lambda_i)\|/w_2(x)$ is finite. Otherwise, compute the original initial energy separately with an enclosure or estimate the error with a higher weighted moment. The initial energy is a common additive constant in the search.

To construct the coupling, map points inside a ball of radius $R$ to representatives inside their cells of diameter at most $\Delta$, and the tail to zero. On the ball the weighted displacement is at most $2(1+R^2)\Delta$. In the tail it is at most $2w_3(X_0)$, so $\epsilon_{\rm i}\le 2(1+R^2)\Delta+2\mathbb E w_4(X_0)/\sqrt{1+R^2}$. The finite law uses normalized Gibbs cell masses and the tail mass. A certified fourth-moment upper bound also gives a tail mass bound $\mathbb E w_4(X_0)/(1+R^2)^2$.

An evaluation with certified finite arithmetic must propagate state errors along the quadrature branches. On one branch, if the state enclosure has radius $e_k$ around a computed state, the drift there has evaluation error at most $\epsilon_{b,k}$, and the rest of the computed update has error at most $\epsilon_{{\rm step},k}$, a valid next radius is
$$
e_{k+1}=(1+B\ell)e_k+\ell\epsilon_{b,k}+\epsilon_{{\rm step},k}.
$$
On a state ball of radius $e_k$ centered at the computed position $\widetilde Y_k$, the running cost varies by at most $G[1+(|\widetilde Y_k|+e_k)^2]\,e_k$ from its center value. The terminal estimate uses $F$ in place of $G$. Add any direct evaluation error to these radii and use interval weights for the finite initial law. The resulting finite-arithmetic error can be added to the quadrature and initial-law errors. The numerical certificate requires an effective input supplying finite control grids with certified cover radii, computable coefficients, and accessible bounds for the initial law and arithmetic. For arbitrary compact $A$, the grid bound is a mathematical statement about any supplied $\delta$-net. The accompanying script verifies the worked examples.

### A relaxed minimizing control

The optimal work is also attained in the space of measures $\nu(dt,du)$ on $[0,\tau]\times A$ whose first marginal is Lebesgue measure. Use disintegration to average $b_u,c_u$ under $\nu(du\mid t)$ in (1). In particular the running cost averages $c_u$ itself. The set of these measures is weakly compact.

For continuity of the cost, drive the processes for $\nu_n$ and $\nu$ with the same Brownian path and initial state, and suppose $\nu_n$ tends weakly to $\nu$. Along the limiting continuous path $X^\nu_s$, the integrals of $b_u(X^\nu_s)$ against $\nu_n-\nu$ over $[0,t]\times A$ converge to zero for each $t$, because the time marginal has no atoms. The integrals are uniformly Lipschitz in $t$ for each fixed path, since that path is bounded over the horizon. Thus the convergence is uniform in $t$. Spatial Lipschitz continuity and Grönwall give uniform convergence of the driven paths. An identical weak-measure comparison for the integral of $c_u$, together with path convergence and continuity of $f$, gives pathwise convergence of the costs. The fourth-moment estimates give uniform integrability, so their expectations converge. The compact measure space therefore has a minimizer. The continuation and generator bounds carry over to the averaged coefficients by the same uniform derivative bounds and by integrating $L_uL_v$ against the two control measures in the second-order term. The time-grid proof then extends by drawing $(t,u)$ from the normalized restriction of $\nu$ to each cell and holding $q(u)$. The same error bound applies, so this relaxed minimum equals the ordinary infimum.

## Localization for dissipative potentials

Suppose instead $b,c,f$ are smooth locally in position, with the regularity used above uniform on each compact spatial set, locally Lipschitz in the controls as above, and $\langle x,b_u(x)\rangle\le K w_2(x)$ uniformly in $u$. Assume $K\ge 0$, $|f(x)|+\sup_u|c_u(x)|\le C_0 w_m(x)$ for some integer $m\ge1$, and $\mathbb E w_p(X_0)<\infty$ for an integer $p\ge\max(4,2m)$. Keep the integrable initial energy. The radial bound gives $L_u w_p\le \gamma_p w_p$ with $\gamma_p=pK+Ddp(p-1)$, and likewise for any order $q\ge2$ for which the initial moment exists. The stopped supermartingale $e^{-\gamma_p t}w_p(X_t)$ bounds the probability of reaching radius $R$ by
$$
q_R=\min\{1,e^{\gamma_p\tau}\mathbb E w_p(X_0)/w_p(R)\}.
$$
In particular there is no explosion. For $R\ge1$, choose a smooth cutoff $\chi_R\in[0,1]$ equal to one on the radius-$R$ ball and vanishing outside radius $2R$. Apply the theorem to $b^R=\chi_R b,\ c^R=\chi_R c,\ f^R=\chi_R f$ with the original initial law and energy constant. These are auxiliary coefficients for (1) and need not arise from a common potential. They satisfy the uniform hypotheses with constants depending on $R$, and the same radial and moment bounds as the originals.

Couple the two processes by using the same initial value and Brownian motion. They agree until the first exit from the radius-$R$ ball. On the event of no exit they have the same integrated and terminal costs. By Cauchy–Schwarz at each time, the uniform difference between the two costs satisfies
$$
|W(a)-W^R(a)|
\le 2 C_0(1+\tau)(e^{\gamma_{2m}\tau}\mathbb E w_{2m}(X_0))^{1/2}\sqrt{q_R}
=:\eta_R .
$$
It follows that the original-cost grid minimizer obeys $0\le W_{N,\delta}-W^\star\le 2\eta_R+C_{t,R}h+C_{a,R}\delta$. Alternatively, the truncated grid minimum provides an enclosure $[W^R_{N,\delta}-C_{t,R}h-C_{a,R}\delta-\eta_R,\,W^R_{N,\delta}+\eta_R]$ for the original infimum. First choose $R$ to make $\eta_R$ small, then refine the time and control grids. These assumptions include, for example, $U(x,u)=\alpha|x|^4+\ell(x,u)$ with $\alpha>0$ fixed, $u$ compact, and $\ell$ a smoothly parameterized polynomial of degree at most three. In that case the cubic restoring drift gives the radial bound, $f,c$ have polynomial growth, and the initial Gibbs law has all polynomial moments.

With truncated evaluation error at most $\epsilon$ uniformly on the grid, a protocol selected by minimizing the reported truncated costs has original work at most $W^\star+2\eta_R+C_{t,R}h+C_{a,R}\delta+2\epsilon$.

The localization bounds are uniform over relaxed controls as well, since averaging preserves the radial and growth bounds. The original relaxed cost is therefore a uniform limit of continuous truncated costs on the compact measure space. The relaxed minimizer and equality of the ordinary and relaxed infima extend to this setting.

## Worked anharmonic example

Take $\mu=D=1$, $A=[0,1]$, $a_i=0,\ a_f=1$ and $U(x,u)=x^2/2+u\psi(x)$, where $\psi(x)=1-\cos x$. Let $W_{\rm jump}=1-e^{-1/2}$ be the work of the direct jump, since $X_0$ is standard normal. For this example the first-order work expansion gives a tighter bound than using the uniform constants in (2). Apply Itô's formula to the terminal potential $f$ in (1) to obtain the equivalent representation
$$
W(a)=W_{\rm jump}+\int_0^\tau \mathbb E[(1-a(t))L_{a(t)}\psi(X_t)]\,dt.
$$
At time zero, stationarity for $L_0$, $b_u=-x-u\sin x$, and the Gaussian characteristic function give
$$
\mathbb E[(1-u)L_u\psi(X_0)]=-u(1-u)m_\psi,\qquad
m_\psi=\mathbb E[\sin^2 X_0]=(1-e^{-2})/2 .
$$
The integrand at time $t$ differs from its initial-law expectation by at most $22t$ for any protocol and $0\le t\le 1/100$. Indeed, $L_v x^2=-2x^2-2v x\sin x+2\le 5/2$, so $\mathbb E X_t^2\le1+(5/2)t\le2$. The one-dimensional product rule, $|b_v|\le |x|+1,\ |b'_v|\le2,\ |b''_v|\le1$ and $|\psi^{(j)}|\le1$ for $1\le j\le4$ give $|L_v L_u\psi|\le x^2+6|x|+11$. Its expectation is at most $22$, using $\mathbb E|X_t|\le3/2$. Applying Itô to the spatial function $(1-u)L_u\psi$ for fixed $u=a(t)$ yields the difference bound.

The constant interior control $u=1/2$ uses two endpoint jumps and attains the best first-order coefficient. For this control, $|L_{1/2}^2\psi|\le x^2+(9/2)|x|+13/2$, so $\mathbb E |L_{1/2}^2\psi|\le16$. The factor $1-u=1/2$ then bounds the time-integrated error for this particular protocol by $4\tau^2$. In consequence,
$$
W_{\rm jump}-\tfrac14 m_\psi\tau-11\tau^2
\ \le\ W^\star\
\le\ W(1/2)\
\le\ W_{\rm jump}-\tfrac14 m_\psi\tau+4\tau^2 .
$$
Here $W(1/2)$ denotes the work of holding the intermediate control throughout the interior of the interval. At $\tau=1/100$ these inequalities place the infimum over the deterministic protocols of the model in $[0.3912885093,\,0.3927885094]$, with endpoints rounded outward. In the same example the two-jump protocol improves on the direct jump by more than $47/70000$, using $e^2>7$. The example verification script bounds both exponential terms with rational arithmetic. The midpoint as a first-order short-time protocol is already known for control-affine potentials. The example gives explicit finite-time bounds, including one that holds uniformly over every competing protocol. [Zhong and DeWeese, Supplement §II.1.3, Eq. (18)](https://arxiv.org/html/2205.08662)

## Relation to the literature

The energy balance (1) and the formulation as control of a probability distribution are established. Zhong and DeWeese use the Fokker–Planck and costate equations and a forward–backward numerical iteration for limited control. We use their convention of a free terminal distribution with a prescribed terminal potential. The result here is the explicit finite-grid error bound against all predetermined admissible protocols under the stated hypotheses, irrespective of switching rate. The averaging in the one-interval proof serves as a comparison argument. The finite-grid search selects deterministic protocols and includes instantaneous jumps. A finite actuator speed or a prescribed terminal state law would change the optimization problem.

First-order time discretization under smoothness assumptions and the quadrature rule based on independent signs also have precedent in stochastic control with progressively measurable policies. The estimates here use derivatives of the continuation payoff for each fixed future schedule, with explicit constants for the model's predetermined controls. [Jakobsen, Picarelli and Reisinger, §§2.3 and 3.2](https://arxiv.org/html/1901.01193)

An earlier Physics Commons submission gives an exact result for a one-dimensional harmonic trap with fixed stiffness and a restricted center. The finite-grid argument above covers broader potential families and complements exact solutions for particular families.

- [Physics Commons problem PC-676](https://openrsi.foundation/openrsi-physics/#commons/p/PC-676) and [official catalog source](https://raw.githubusercontent.com/OpenRSI-Foundation/openrsi-physics/main/data/commons_founding.json).
- A. Zhong and M. R. DeWeese, [Limited-control optimal protocols arbitrarily far from equilibrium](https://arxiv.org/html/2205.08662), Phys. Rev. E **106**, 044135 (2022), especially main-text Section III and Supplement §§II.1.3 and III.
- A. Zhong and M. R. DeWeese, [Beyond Linear Response: Equivalence between Thermodynamic Geometry and Optimal Transport](https://redwood.berkeley.edu/wp-content/uploads/2025/06/zhong2024beyond.pdf), Phys. Rev. Lett. **133**, 057102 (2024).
- P. Muratore-Ginanneschi and J. Sanders, [What is a minimum work transition in stochastic thermodynamics?](https://arxiv.org/html/2603.11995v2), arXiv:2603.11995v2 (2026), for the formulation with finite actuator speed.
- [Physics Commons issue #7](https://github.com/OpenRSI-Foundation/physics-commons/issues/7), a partial submission on restricted trap translation.

# Exact minimum work for a compact set of harmonic trap stiffnesses

This is a special case of the finite-time minimum-work question in Physics Commons PC-676. The center of a one-dimensional harmonic trap is fixed. The stiffness must belong to a prescribed nonempty compact set $K\subset(0,\infty)$, which can have gaps or infinitely many points. The stiffness starts at one extremum of $K$ and ends at the other. The particle starts in equilibrium with the initial trap. The final trap is prescribed, with the particle free to relax afterward. This is the endpoint convention in [Zhong and DeWeese, Phys. Rev. Lett. 133, 057102 (2024)](https://redwood.berkeley.edu/wp-content/uploads/2025/06/zhong2024beyond.pdf). The [related Physics Commons submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/7) varies the trap center at fixed stiffness.

For every duration $T>0$, the global minimum over deterministic bounded-variation protocols is attained. One optimal protocol moves monotonically through the allowed stiffnesses and is specified by one scalar parameter and a quadrature. Every allowed protocol, including repetitions, waits away from the initial stiffness, and reversals, obeys the same lower bound on work.

## Work and variance

Write $a=k_i$, $b=k_f$, $\theta=k_\mathrm{B}T_\mathrm{bath}>0$, and $\mu>0$ for the mobility. The potential is $U_k(z)=kz^2/2$, with the fixed center at the origin. Take the control values at $0^-$ and $T^+$ to be $a$ and $b$, respectively. The inclusive mean work is the Stieltjes integral
$$
W=\tfrac12\int_{[0,T]}v(t)\,dk(t),
\qquad \dot v=2\mu(\theta-kv),
\qquad v(0)=v_0=\theta/a.
$$
Here $v(t)=\mathbb E[Z_t^2]$ is continuous through stiffness jumps. The scalar evolution follows from Itô's formula, and the work integral accounts for jumps at both endpoints. Integration by parts gives
$$
W=W_0+\tfrac12\int_0^T (b-k(t))\dot v(t)\,dt,
\qquad W_0=\tfrac12(b-a)v_0.
$$
$W_0$ is the work of a direct jump between the endpoint stiffnesses.

If $a=b$, the trap is constant and $W=0$. Otherwise set $\sigma=\operatorname{sign}(b-a)$ and $x=\sigma(v_0-v)$. For every allowed protocol, comparison in the variance equation keeps $v$ between $\theta/a$ and $\theta/b$. Thus $0\le x\le L=|v_0-\theta/b|$. At state $x$, write $v=v_0-\sigma x$ and define
$$
s_k(x)=2\mu\sigma(kv-\theta),\qquad
A_k=\tfrac12 |b-k|,\qquad
r_k(x)=A_k s_k(x).
$$
The progress equation is $\dot x=s_k(x)$, and the work is $W_0-R$, where $R=\int_0^T r_{k(t)}(x(t))\,dt$. For all allowed $k$, $A_k=\sigma(b-k)/2$. The same definitions therefore cover compression and decompression.

## Global comparison bound

For any $\lambda>0$ define the nonnegative function
$$
F_\lambda(x)=\max\left(0,\sup_{k\in K:s_k(x)>0}\bigl[A_k-\lambda/s_k(x)\bigr]\right).
$$
The empty supremum contributes zero. The supremum is attained wherever $F_\lambda(x)>0$. In fact, the positive part of the score extends continuously as zero when $s_k\le 0$, and then the maximum is over the compact set $K$.

At a given variance the stiffness $k_e=\theta/v$ would keep it fixed. For $s_k>0$, $k$ lies on the side of $k_e$ toward $b$, so $A_k\le |b-k_e|/2$. For $s_k<0$, $A_k\ge |b-k_e|/2\ge F_\lambda(x)$. This yields, for every $k$ and $x$, the comparison
$$
r_k(x)\le \lambda+F_\lambda(x)s_k(x).
$$
For $s_k>0$ this follows directly from the definition of $F_\lambda$, and for $s_k=0$ it follows because $r_k=0$. The inequality for negative $s_k$ follows by multiplying $A_k\ge F_\lambda$ by that negative number.

Integration and the chain rule for the primitive of $F_\lambda$ give the bound
$$
R\le \lambda T+\int_0^{x(T)} F_\lambda(x)\,dx
\le \lambda T+\int_0^L F_\lambda(x)\,dx. \tag{1}
$$
The state $x(t)$ is absolutely continuous, so (1) applies even to trajectories that reverse or cycle.

## Exact optimizer

If $K=\{a,b\}$, then $s_a=-2\mu a x\le0$ and $A_b=0$, so $R\le0$. Any single jump from $a$ to $b$ attains $R=0$, since the state stays at its initial equilibrium variance until the jump. Otherwise there is a strictly intermediate stiffness. Define
$$
M(x)=\max_{k\in K} r_k(x),\qquad \lambda_{\max}=M(0)>0.
$$
Each $r_k(x)$ is affine with slope $-2\mu k A_k\le0$. The target stiffness gives zero reward at every state, and $M(L)=0$. The maximum $M$ is continuous and strictly decreasing while positive. Indeed, maximizing at the later of two points where $M>0$ supplies a strictly negative slope. For $0<\lambda<\lambda_{\max}$ there is a unique $x_\lambda\in(0,L)$ with $M(x_\lambda)=\lambda$, and $F_\lambda(x)>0$ exactly on $0\le x<x_\lambda$.

For each $x<x_\lambda$, choose an allowed stiffness $k_\lambda(x)$ maximizing the score $A_k-\lambda/s_k(x)$ over positive-speed stiffnesses. An optimizer advances through the active interval using these stiffnesses, then jumps to $b$ at its endpoint. Its time as a function of distance is
$$
t_\lambda(x)=\int_0^x \frac{dy}{s_{k_\lambda(y)}(y)},\qquad
\mathcal T(\lambda)=t_\lambda(x_\lambda). \tag{2}
$$
The active speeds are bounded below by $\lambda/A_\mathrm{max}>0$, where $A_\mathrm{max}=|b-a|/2$, because the score is positive. They are also bounded above on the compact state-control domain. Thus $t_\lambda$ and its inverse are Lipschitz. The inverse satisfies $\dot x=s_{k_\lambda(x)}(x)$ almost everywhere.

To check monotonicity, index two stiffnesses by which is nearer the target, with $k_2$ nearer than $k_1$. Whenever both speeds are positive, the score of $k_2$ minus the score of $k_1$ is
$$
A_{k_2}-A_{k_1} + \lambda\frac{s_{k_2}-s_{k_1}}{s_{k_1}s_{k_2}}.
$$
The speed ratio in this expression is $|k_2-k_1|v/[2\mu(k_1v-\theta)(k_2v-\theta)]$. Its derivative with respect to $v$ has the sign of $\theta^2-k_1k_2v^2$. For compression both $k_jv>\theta$ and $v$ decreases with $x$; for decompression both $k_jv<\theta$ and $v$ increases with $x$. In both cases the score difference strictly increases with $x$. A stiffness with positive speed at a later point has positive speed at every earlier point. Thus no maximizing choice can move away from $b$ as $x$ increases. The choice is measurable and monotone, so its composition with the inverse of $t_\lambda(x)$ gives a bounded-variation time protocol.

For a fixed $x$, the score is strictly concave as a function of $k$ on the positive-speed interval, with second derivative $-2\lambda(2\mu v)^2/s_k^3$. Any two distinct maximizing stiffnesses must therefore be endpoints of a gap in $K$, since a point of $K$ in between would score strictly higher. There are countably many gaps, and each pair ties at at most one state by strict score crossing. Thus the optimizer is unique for almost every active state at each fixed $\lambda$.

The duration $\mathcal T(\lambda)$ is continuous. For a fixed $\lambda$, the active interval endpoint $x_\lambda$ is continuous in $\lambda$ by strict monotonicity of $M$. At every interior active state with a unique maximizer, compactness and continuity of the positive-part score give convergence of the maximizing stiffness as $\lambda$ changes to this value. The reciprocal speeds in (2), extended as zero outside the active interval, are bounded by $A_\mathrm{max}/\lambda$. Dominated convergence applies locally for every $\lambda>0$. Increasing $\lambda$ shortens the active interval and, at any state that stays active, can only increase the optimizing speed. The latter follows by adding the two maximizing inequalities for different $\lambda$ and rearranging. Consequently $\mathcal T$ is strictly decreasing.

As $\lambda\uparrow\lambda_\mathrm{max}$, $x_\lambda\to0$ and $\mathcal T(\lambda)\to0$. For the other limit, choose any intermediate $k_0\in K$ and let $x_0=\sigma(v_0-\theta/k_0)\in(0,L)$. At each fixed $x<x_0$, the speed $s_0=s_{k_0}(x)=2\mu k_0(x_0-x)$ is positive, and the state is active for small enough $\lambda$. Comparing the maximizing score with the score of $k_0$ yields $A_{k_\lambda(x)}\ge A_{k_0}-\lambda/s_0$. Since $s_k-s_0=4\mu v(A_{k_0}-A_k)$, it follows that $\limsup_{\lambda\downarrow0}s_{k_\lambda(x)}(x)\le s_0$. By Fatou's lemma
$$
\liminf_{\lambda\downarrow0}\mathcal T(\lambda)
\ge \int_0^{x_0}\frac{dx}{2\mu k_0(x_0-x)}=\infty.
$$
There is therefore a unique $\lambda$ with $\mathcal T(\lambda)=T$.

For this $\lambda$ the constructed protocol travels from $0$ to $x_\lambda$ in time $T$. The pointwise inequality is an equality through the active interval by construction of the maximizing score, and the rest of the state interval contributes zero to the bound (1). The global optimum is
$$
W_{\min}=W_0-\lambda T-\int_0^{x_\lambda}F_\lambda(x)\,dx.
$$
For any minimizing protocol, the pointwise comparison must be an equality almost everywhere in time. The comparison is strict at nonpositive speeds. Equality at a positive speed entails $A_k s_k=\lambda+F_\lambda s_k\ge\lambda$, so the speed is bounded away from zero by $\lambda/A_\mathrm{max}$. Equality in the final bound of (1) requires $x(T)\ge x_\lambda$. At any state $x>x_\lambda$, we have $F_\lambda(x)=0$ and $M(x)<\lambda$, so the pointwise inequality is strict. Continuity of $x$ then gives $x(T)=x_\lambda$. The trajectory crosses each tie state at just one time. The maximizing stiffness is unique outside those countably many times, which determines the optimizer up to changes on time-null sets and excludes waiting, reversals, and cycles.

For a finite set $K$, the protocol visits each plateau at most once, the switch states are roots of the pairwise score equalities, and the time quadratures reduce to logarithms because each $s_k$ is affine. For a general compact $K$, the formula is an exact characterization. Numerical evaluation also requires a representation of $K$ that permits bounding the maxima and quadratures. The same optimum holds over measurable protocols with the extended work functional in [the general proof](proof.md). The integration-by-parts expression in terms of $\dot v$ follows directly from that functional and the comparison bound needs only an absolutely continuous variance.

For the full interval $K=[\min(a,b),\max(a,b)]$, a positive-score maximizer is interior. The $a$ endpoint has nonpositive speed and the $b$ endpoint has zero reward. Setting the derivative of the score to zero gives $s_k=2\sqrt{\lambda\mu v}$ and hence $d\sqrt v/dt=-\sigma\sqrt{\lambda\mu}$. This recovers the classical affine square-root variance. [Schmiedl and Seifert, Sec. II.B](https://arxiv.org/pdf/cond-mat/0701554)

## Residual work for arbitrarily slow protocols

Even with arbitrarily long duration, gaps in the stiffness set have a cost. Let
$\Delta F=(\theta/2)\log(b/a)$ be the equilibrium free-energy difference, calculated from the Gaussian partition function. For each gap $(u,w)$ of $K$ within its extremal interval, define $\rho=w/u>1$. The optimum satisfies
$$
\lim_{T\to\infty} W_{\min}(T)=\Delta F+\frac{\theta}{2}
\begin{cases}
\displaystyle\sum_{(u,w)}\bigl[\rho-1-\log\rho\bigr],&a<b,\\[4pt]
\displaystyle\sum_{(u,w)}\bigl[\log\rho+\rho^{-1}-1\bigr],&a>b .
\end{cases}
$$
In particular, a gap creates strictly positive excess work even in the slow limit. Each term is the excess work of an equilibrium Gaussian quench across that gap, given by the known relative-entropy identity. The comparison proof establishes that the sum of those quench costs is a sharp limit over all admissible schedules. [Blaber, Louwerse and Sivak](https://arxiv.org/pdf/2105.04691)

To see this, put $F_0(x)=\sup_{k:s_k(x)>0}A_k$ with value zero for an empty set. As $\lambda\downarrow0$, $F_\lambda$ increases pointwise to $F_0$. On an active state, $0\le \lambda/s_{k_\lambda}\le F_0-F_\lambda$. Extend the left side as zero outside the active interval and integrate. Dominated convergence gives $\lambda\mathcal T(\lambda)\to0$. The exact optimum therefore tends to $W_0-\int_0^L F_0\,dx$ for a set with an intermediate stiffness. For the two-endpoint set this expression gives the direct-jump optimum as well, since $F_0=0$.

For the full continuous stiffness interval, $F_0=|b-k_e|/2$ apart from the terminal point, where $k_e=\theta/v$. Integrating gives $W_0-\int_0^L |b-k_e|/2\,dx=\Delta F$. For a compact set $K$, the integrand loses nothing wherever $k_e$ can be approached arbitrarily closely by points of $K$ on the forward side. Within $K$, the exceptions are among the countably many gap endpoints and the terminal point. When $k_e$ is inside a gap $(u,w)$, the least stiffness change into the forward side is to $w$ in compression and to $u$ in decompression. The loss of integrand is $(w-k_e)/2$ or $(k_e-u)/2$, respectively. Since $|dx|=\theta\,|dk_e|/k_e^2$, integrating these nonnegative losses on each disjoint gap gives the sums above.

## Four-stiffness example

Choose $K=\{1,2,3,4\}$, $a=1$, $b=4$, $\theta=\mu=1$. The variance starts at 1. Take $\lambda=1/2$. The maximizing stiffness is $2$ until the variance reaches $2/3$, then $3$ until the variance reaches $1/2$. At the final variance $M=1/2$. The duration and optimal expected work are
$$
T=\tfrac14\log 3+\tfrac16\log 2,\qquad
W_{\min}=\tfrac12\left(1+\tfrac23+\tfrac12\right)=\tfrac{13}{12}.
$$
Each switch increases the stiffness by 1. Its mean work is half the variance at that switch, giving the three terms shown. The direct jump has work $3/2$.

For decompression with the same four stiffnesses, start at $4$ and end at $1$. Set $\lambda=2/15$, which switches the control from $3$ to $2$ at variance $3/10$ and sets the terminal variance to $13/30$. This gives
$$
T=\tfrac16\log(5/2)+\tfrac14\log 3,\qquad
W_{\min}=-\tfrac12\left(\tfrac14+\tfrac3{10}+\tfrac{13}{30}\right)=-\tfrac{59}{120}.
$$
The direct jump has work $-3/8$. The slow limits for this set are $11/12$ for compression and $-13/24$ for decompression.

The same four normalized stiffness levels have been used with equal hold times in work-distribution calculations for prescribed step protocols. Here the exact hold times follow from minimizing the mean work. [Chvosta et al., Figs. 1 and 4](https://arxiv.org/pdf/2003.07875)

The compact-set result covers one harmonic special case of PC-676. Plata et al. studied an interval of bounded stiffness with prescribed final equilibrium. The problem here fixes the final stiffness and admits subsequent equilibration. [Plata et al., Phys. Rev. E 99, 012140 (2019)](https://arxiv.org/abs/1812.09557)

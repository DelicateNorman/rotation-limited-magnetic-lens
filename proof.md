# One saturated magnetic lens?

**Small image rotation at a peak field limit**  
Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)  
New question and partial results for review

In a round magnetic electron lens the rotation samples the field linearly, focusing samples its square, and the spherical aberration also sees its gradient. We ask how to arrange the field when rotation is scarce. The image must be real, the first one, and the same size as the object.

We obtain two sharp terms for the least spherical aberration as rotation goes to zero. We also identify the limiting distribution of the field and the leading length of the column for every asymptotically optimal family. The result allows arbitrarily many coils in the sense of separate field regions, and arbitrary intervening drifts.

\begin{center}
\includegraphics[width=\linewidth]{profile.png}
\end{center}

The limit in two coordinates. Green shows the axial field on the left, its product with scaled ray height on the right. The dashed curve is the ray slope. One fifth of the rotation is accrued at the field limit.

**Open:** must the exact optimum at every sufficiently small positive rotation exist and be a unique symmetric pulse with one nontrivial saturated interval and strictly monotone sides? Even our two-term sharp trial can be strictly improved.

\newpage

# 1. The optimization

Use the positive axial Larmor rate $|e|B_z/(2p_0)$ for one choice of polarity. Write $A>0$ for its permitted peak. Use length unit $1/A$ for both axial position $z$ and ray height $h$, and write $b$ for the rate divided by $A$. Write $C$ for the spherical coefficient in this same length unit.

Choose a finite $L>0$ and $b\in H^1_0(0,L)$ with
$$
 0\le b\le 1,\qquad \int_0^L b\,dz=\theta>0.
$$
Use continuous representatives. The fundamental paraxial ray must satisfy
$$
 h''=-b^2 h,\quad (h,h')(0)=(0,1),\quad
 (h,h')(L)=(0,-1),\quad h>0\ \text{on }(0,L).
 \tag{1}
$$
Use the positive Scherzer form of the third-order coefficient:
$$
 C=\frac12\int_0^L
 \left[2 b^4 h^4+h^2((bh)')^2+b^2h^2(h')^2\right]dz.
 \tag{2}
$$
Let $I(\theta)$ be the infimum of (2) over all such pairs $(L,b)$. No symmetry or restriction on the number, shape or separation of field regions is imposed. In particular $b$ need not be a single magnetic bump.

This is a one-dimensional axial field design problem. The admissible fields need not extend to harmonic data in a specified vacuum bore. There is no pole geometry, field slew limit, energy spread or higher-order correction in the model.

\newpage

## The exact question

Does there exist $\theta_0>0$ such that for every $0<\theta<\theta_0$, $I(\theta)$ is achieved by exactly one pair $(L,b)$, with the following form?

* $b(z)=b(L-z)$.
* For some $0\le a<c<L/2$, the field vanishes on $[0,a]$, increases strictly on $[a,c]$, and equals one on $[c,L/2]$.

Here $L$ is measured from object to image, including both end drifts. No translation freedom is factored out. The option $a=0$ allows a field that starts rising immediately. Reflection is an exact symmetry by (1)–(2); uniqueness would force symmetry.

A negative answer needs failure at arbitrarily small angles. Nonexistence, distinct global minimizers, or incompatibility of every minimizer with the proposed shape would each suffice. Beating a guessed profile or finding another stationary field would not by itself suffice.

## Why these constraints?

In the Larmor frame the determinant of the paraxial transfer matrix is one. Its second column at the image is $(0,-1)^T$ by (1); the upper left entry is therefore $-1$. This is inverted imaging of unit absolute magnification, in addition to the Larmor rotation. The total unsigned Larmor angle equals $\theta$ because we disallow reversal. It is not reduced modulo a period.

With the same beam momentum and the same allowed peak, the field integral can be small only if strong regions are short. Focusing close to the object to reduce the ray height costs rotation. Focusing far from it magnifies the cost of field gradients. It is not initially clear that one field region should be preferred.

\newpage

# 2. Partial results

Put $\delta=\theta^2$. Our first result is
$$
 \theta^5 I(\theta)=K+J\delta+o(\delta),\qquad
 K=\frac{3125\pi^2}{512},\qquad
 J=\frac{47375}{2048}-\frac{3125\pi^2}{6144}.
 \tag{3}
$$
Thus $K\simeq60.239285$ and $J\simeq18.112384$. In physical units divide by $A$ as well as by $\theta^5$. Neither constant is a fit.

Define scaled axial position $s=z/\theta$ up to an additive constant, and $t=\int_0^z b\,dz/\theta$. In the $s$ coordinate let
$$
 b_*(s)=
 \begin{cases}
 1,& |s|\le1/10,\\
 \cos^2\!\left(\dfrac{\pi(|s|-1/10)}{2(4/5)}\right),
       &1/10<|s|<9/10,\\
 0,& |s|\ge9/10 .
 \end{cases}
 \tag{4}
$$
This field admits exact end drifts for all small positive $\theta$. It attains both terms of (3), with error $O(\delta^2)$ in the scaled cost. It is nevertheless **not** optimal for any sufficiently small positive $\theta$.

Our second result concerns **any** family with $\theta^5 C\to K$. In the angle coordinate the weighted field $q=\theta h b$ converges uniformly to $Q(t)$ given by
$$
 Q(t)=m b_*(s),\quad m=5/2,\quad
 t=\int_{-9/10}^s b_*(x)\,dx,\quad |s|\le 9/10.
$$

\newpage

## What convergence says about the column

For the same families, $\theta L\to5$. Center $s$ at the point of half rotation. On compact subintervals of $0<t<1$ the scaled position and field converge uniformly to $s(t)$ and $b_*(s(t))$ of (4).

In particular no pair of separated pulses, each carrying a fixed share of the angle with a zero of the field between them, is asymptotically optimal. This follows from positivity of $Q$ in the open interval. The result does not rule out tiny satellites, arbitrarily narrow dips within the top of a nearly saturated pulse, or deviations from reflection symmetry that vanish in the limit.

## A first exact constraint

Every minimizer, if one exists, uses the full peak. Indeed if $\max b=\mu<1$, take $z_{\rm new}=\mu z$ and put
$$
 h_{\rm new}(\mu z)=\mu h(z),\qquad
 b_{\rm new}(\mu z)=b(z)/\mu.
$$
All imaging conditions and the angle persist. In (2) the integrand is unchanged at corresponding points, so the cost is multiplied by $\mu$. The angle ensures $\mu>0$, and positivity of the first term on a set of positive measure gives $C>0$.

This does not prove that the full peak is used on any interval. Even convergence to a limit with a flat top does not imply that property.

**Proof plan.** A change of independent variable turns the focusing condition into a mass constraint. Crossing estimates and compactness give the leading constant and rigidity. At the next order, loss of ray height on the sides is favorable but the local field cap on the flat part acts in the opposite direction. Keeping both effects gives (3).

\newpage

# 3. Angle and ray variables

Use the same letter for a quantity in different coordinates, with subscripts indicating differentiation. With $r=\theta h$ and $v=h'(z)$ we have
$$
 t_s=b,\qquad r_s=\delta v,\qquad v_s=-r b^2,
 \qquad q=r b,\qquad |v|\le1.
 \tag{5}
$$
Concavity gave the last bound. In the axial coordinate the cost $F=\theta^5 C$ becomes
$$
 F=\int\left(\frac12 r^2 q_s^2+\delta q^4+
                   \frac{\delta^2}{2} q^2 v^2\right)ds.
 \tag{6}
$$
In angle coordinates
$$
 q(0)=q(1)=0,\quad 0\le q\le r,\quad
 v(t)=1-\int_0^t q,\quad \int_0^1 q\,dt=2.
 \tag{7}
$$
On intervals with $q>0$,
$$
 (\log r)_t=\delta\,v/q,\qquad s_t=r/q.
 \tag{8}
$$
Finally
$$
 F=D+\delta E+\delta^2 H,\quad
 \begin{cases}
 D=\frac12\int_0^1 r q q_t^2\,dt,\\
 E=\int_0^1 r q^3\,dt,\\
 H=\frac12\int_0^1 r q v^2\,dt.
 \end{cases}
 \tag{9}
$$
In (8) it would be wrong to ignore the jump of the inverse position across a field-free region. We never integrate (8) across such a gap.

\newpage

## Validity with gaps and irregular zeros

For a fixed admissible pair, $q$ in (5) is absolutely continuous in $s$, as is $v$. Both are constant on each fiber of the map $s\mapsto t$; $q=0$ on every nontrivial fiber. They therefore define continuous functions on $[0,1]$.

The open set $b>0$ is a countable union of intervals with $C^1$ local inverses for the angle map. The image of $\{b=0\}$ has measure zero by the absolutely continuous change of variables formula. Both $q_s$ and $v_s$ vanish almost everywhere on that set in axial coordinates (the derivative vanishes almost everywhere on a level set). Integrate their derivatives between any two axial positions by summing on the positive intervals. Substitution on each interval gives integrable densities $q_s/b$ and $v_s/b$ in $t$; the sums of the absolute integrals are finite for the fixed pair.

This proves absolute continuity in $t$, as well as (7) and the cost transformation. In (9) any choice of inverse for $r$ at a collapsed drift gives the same integral. In a positive interval $r$ is unambiguously defined.

The cap gives a useful coercive estimate independent of how far the object and image are from the field:
$$
 \int_0^1 |(q^2)_t|^2\,dt
 =4\int_0^1 q^2 q_t^2\,dt\le 8D.
 \tag{10}
$$
Consequently bounded $F$ gives uniform boundedness and equicontinuity of $q^2$ and hence of $q$. This does not automatically bound an unweighted field derivative in the original coordinate.

\newpage

# 4. A bound without compactness

Write $M=\max q>2$ by (7) and continuity. Introduce
$$
 I_0(M)=2\sqrt M\int_0^M\sqrt{y(M-y)}\,dy
       =\frac{\pi M^{5/2}}4,\quad
 G(M)=\frac{I_0(M)^2}{2(M-2)}.
$$
Cauchy–Schwarz yields
$$
 2D(M-2)\ \ge\
 \left(\int_0^1\sqrt{r q(M-q)}\,|q_t|\,dt\right)^2.
$$
Fix a peak time $\tau$. At each $0<y<M$ take the last hit of $y$ before $\tau$ and the first after. Between either hit and $\tau$ we have $q\ge y$. Hence (8) implies $r\ge M\exp(-\delta/y)$ at those hits.

By one-dimensional change of variables with multiplicity the integral in parentheses is at least
$$
 2\sqrt M\int_0^M \sqrt{y(M-y)}\,e^{-\delta/(2y)}dy.
$$
Indeed for an absolutely continuous scalar function the integral of a nonnegative weight times its absolute derivative is the level integral of the sum of the weights over preimages. Our selected hits are monotone, thus measurable, functions of the level. The other hits can only add.

Using $e^{-x}\ge1-x$ in this last integral gives
$$
 F\ge G(M)\left(1-\frac{2\delta}{M}\right)_+^2,
 \qquad G(M)=\frac{\pi^2 M^5}{32(M-2)} .
 \tag{11}
$$
The unique minimum of $G$ occurs at $m=5/2$, with value $K$.

\newpage

## An admissible family

Consider a symmetric profile in $s$ with a central unit interval of length $1-w$ (unit **height**), and a transition of width $w$ on each side. More explicitly put $u=(1-w)/2$, $S=u+w$,
$$
 b_w(s)=\begin{cases}
 1,& |s|\le u,\\
 B((|s|-u)/w),&u<|s|<S,\\
 0,&|s|\ge S,
 \end{cases}\qquad B(x)=\frac{1+\cos\pi x}{2}.
 \tag{12}
$$
Here $0<w<1$. It has $\int b_w ds=1$ and $\int b_w^2 ds=1-w/4$.

Start at the center with $v=0$ and $r=1$ and integrate (5) to $S$. At $\delta=0$ this gives $v(S)=-(1-w/4)/2$. For all small $\delta>0$ the height stays positive on $[0,S]$ and $v(S)<0$. Multiply both components by $-1/v(S)$ and reflect, $r$ evenly and $v$ oddly. Attach zero-field drifts of length $r(S)/\delta$ in $s$ on either side of the rescaled solution. Then (1) holds exactly.

The rescaled core solution is analytic in $(w,\delta)$ near $(4/5,0)$ in the coordinates of each piece. This follows by mapping each piece to a unit interval and using the uniformly convergent iterated integral series for the bounded linear system on a small complex parameter neighborhood. Its normalization denominator stays nonzero. The end drifts contribute zero to (6).

\newpage

## Leading order of the trial

At $\delta=0$ the normalized core height is $m_w=2/(1-w/4)$. Thus its limiting cost is
$$
 L_0(w)=\frac{m_w^4}2\int_{-S}^S (b_w)_s^2 ds
       =\frac{m_w^4\pi^2}{8w}.
 \tag{13}
$$
This gives $K$ at $w=4/5$, so by (11) the leading term is sharp. Analyticity even gives an upper estimate $K+O(\delta)$. The lower estimate from (11) is $K(1-\delta)^2$ for $\delta\le1$.

# 5. Rigidity at leading order

Take any sequence $\theta\downarrow0$ with $F\to K$. By (10) pass to a subsequence with $q\to Q_0$ uniformly, and choose peaks $\tau$ converging to $\tau_0$. By (11), $M\to m$, so $Q_0(\tau_0)=m$.

Let $U$ be the component of $Q_0>0$ containing $\tau_0$. On every compact subinterval in $U$ extending to $\tau_0$ in its interior, (8) makes $r/r(\tau)\to1$ uniformly and $q$ is bounded in $H^1$. The value $r(\tau)$ cannot tend to infinity: some such subinterval has two distinct values of $Q_0$ (the component ends at zeros). The integral of $q_t^2$ there is bounded away from zero by Cauchy–Schwarz, which would contradict bounded $D$.

Pass to a further subsequence with $r(\tau)\to R_0\ge m$. On compact subintervals in $U$, $r\to R_0$ and $q$ converges weakly in $H^1$ to $Q_0$.

\newpage

## No missing rotation

Weak lower semicontinuity, followed by exhaustion of $U$, gives
$$
 K\ge\frac{R_0}{2}\int_U Q_0(Q_0')^2dt .
$$
With $d_U=\int_U(m-Q_0)\,dt\le m-2$, the right side is at least
$$
 \frac{R_0}{2d_U}\left(\int_U\sqrt{Q_0(m-Q_0)}\,|Q_0'|\,dt\right)^2
 \ \ge\ \frac{R_0}{m}\frac{I_0(m)^2}{2d_U}\ \ge\ K .
$$
Here $d_U>0$ by continuity. The middle estimate follows by integrating the derivative of a primitive of $\sqrt{y(m-y)}$ to the peak and back. Local absolute continuity suffices by taking limits to the endpoints.

Every estimate must be exact. Thus $R_0=m$, $d_U=m-2$. If an endpoint of $U$ were interior, its zero and continuity would leave strictly positive deficit outside $U$. Hence $U=(0,1)$.

Equality in the two traversals says that $Q_0$ is nondecreasing and then nonincreasing: the primitive is strictly increasing on $[0,m]$, and any reversal would cost extra total variation. Equality in Cauchy–Schwarz gives
$$
 \sqrt{m Q_0}\,|Q_0'|=\lambda\sqrt{m-Q_0},\qquad
 \lambda=\frac{I_0(m)}{m-2}.
 \tag{14}
$$
In particular no extra waiting at intermediate positive levels is possible.

\newpage

## Identifying the limit

Set $k=\lambda/\sqrt m=5\pi m/4$. Equation (14) on either side integrates to a traversal of duration
$$
 \frac1k\int_0^m \sqrt{y/(m-y)}\,dy=\frac25.
$$
Indeed on each compact band of intermediate values separation is legitimate and the durations add by taking limits. This determines the entire profile including the central waiting interval
$$
 P=[2/5,3/5].
$$
The function $Q$ in Section 2 satisfies this equation by substitution of (4). It has exactly these durations and hence $Q_0=Q$. Write $V(t)=1-\int_0^t Q$. Its unique zero is $1/2$, by reflection symmetry and strict positivity of $Q$ inside.

The compactness proof works along every subsequence, so the full sequence has $q\to Q$ and $v\to V$ uniformly, $r\to m$ locally uniformly inside $(0,1)$. The zero $t_c$ of $v$ is unique for all sufficiently late members: it lies near $1/2$, where $q$ is bounded below. Thus $R=\max r=r(t_c)\to m$ by concavity and the local convergence. With $s(1/2)=0$, (8) shows $s(t)\to \int_{1/2}^t m/Q$ locally uniformly. This is the inverse coordinate of (4).

To recover the total length, take fixed small $\eta>0$. The part up to $t=\eta$ has length $\ell$ in $z$ satisfying
$$
 r(\eta)\le\theta\ell\le r(\eta)/v(\eta),
$$
since $h'$ decreases. Use the same bound from the right, with reversed slope. The central part has length $O_\eta(\theta)$. Sending $\eta$ to zero gives $\theta L\to2m$.

\newpage

# 6. Correction from ray height

Now take any sequence with $F\le K+O(\delta)$, in particular a sequence approximating the infimum to $o(\delta)$. The previous results apply. From (8),
$$
 \frac{r(t)-R}{\delta}\ \longrightarrow\
 \rho(t)=m\int_{1/2}^t V(x)/Q(x)\,dx
 \tag{15}
$$
locally uniformly. This also follows directly by integrating $r_t=\delta r v/q$ from $t_c$. We have $\rho\le0$, bounded because $Q$ vanishes like distance to the endpoint to the power $2/3$ by (14). Also $E\to m\int Q^3$ by bounded convergence since $r\le R$.

**Control of the peak mismatch.** In the selected crossings of Section 4, we can compare to $R$ instead of $M$. All peak times accumulate in $P$, and $q$ is uniformly bounded below by $m/2$ between $\tau$ and $t_c$ for late members. Consequently at either chosen hit of level $y$,
$$
 r\ \ge\ R\,e^{-\delta/\min(y,m/2)} .
 \tag{16}
$$
Repeating the estimate of (11) gives
$$
 D\ \ge\ (R/M) G(M)(1-O(\delta)).
$$
Indeed the relative integral error is $O(\delta)$ by integration against $\sqrt{y(M-y)}/\min(y,m/2)$ with $M\to m$.

Since $G(M)\ge K$ and $R\ge M$, it follows that $R-M=O(\delta)$. For a lower limit we can pass to a subsequence with $(R-M)/\delta\to\beta\ge0$.

\newpage

## Using the cap on the plateau

Define a comparison ceiling
$$
 p(t)=\begin{cases}
 \min(r(t),M),&t\in P,\\
 M,&t\notin P .
 \end{cases}
$$
It satisfies $q\le p\le M$ and $0\le M-p=O(\delta)$ uniformly by (15). Moreover
$$
 \frac1\delta\int_0^1 (M-p)\,dt
 \ \to\ \int_P(-\beta-\rho)_+\,dt .
 \tag{17}
$$
Only the limiting plateau is used; no plateau is assumed for the fields in the sequence.

Put $\lambda_M=I_0(M)/(M-2)$ and
$$
 T=\int_0^1\sqrt{r q(p-q)}\,|q_t|\,dt .
$$
Expand the integral of the square of $\sqrt{rq}|q_t|-\lambda_M\sqrt{p-q}$. The resulting inequality is
$$
 D\ge G(M)+\lambda_M(T-I_0(M))
                  +\frac{\lambda_M^2}{2}\int_0^1(M-p)\,dt .
 \tag{18}
$$
The last term keeps track of a change in the available height right where the limiting field is constrained.

We next estimate $T$ to first order using just the two selected hits again. Although the ceiling change on $P$ is of first order in (17), its negative effect on this **crossing integral** will be of smaller order. This distinction is needed for a matching lower bound.

\newpage

## Expanding at the selected hits

Use levels $y=Mx$, $0<x<1$. Write $t_\pm(x)$ for the selected left and right hits and $T_\pm(x)$ for the two times where $Q=mx$, in increasing order. For every such fixed $x$, $t_\pm\to T_\pm$ by uniform convergence, strict monotonicity off $P$, and accumulation of peaks in $P$. In particular both hits eventually lie outside $P$.

Write $r_\pm,p_\pm$ for the values at those hits. By change of variables with multiplicity,
$$
 T-I_0(M)\ge\sum_\pm M\int_0^1\sqrt{y}
  \left(\sqrt{r_\pm}\sqrt{p_\pm-y}
       -\sqrt M\sqrt{M-y}\right)dx .
$$
At fixed $x$, divide the difference in parentheses by $\delta$. From (15) the limit is
$$
 \frac{\beta+\rho(T_\pm(x))}{2\sqrt m}\sqrt{m-mx}.
$$
For domination, (16) and $R-M=O(\delta)$ give
$|\sqrt{r_\pm}-\sqrt M|\le C_1\delta/x$. Also
$$
 0\le\sqrt{M-y}-\sqrt{p_\pm-y}
 \le \frac{C_2\delta}{\sqrt{M-y}}.
$$
After the remaining factors are included an integrable bound is a constant times $x^{-1/2}+(1-x)^{-1/2}$. Thus no rate of convergence of the peak time is needed. This argument also controls very low field levels, for which the axial distance need not be small.

\newpage

## The two effects balance

Using the preceding limit, changing back to $t$ on the two shoulders and applying (14) there gives
$$
 \liminf\frac{\lambda_M(T-I_0(M))}{\delta}
 \ \ge\ \frac12\int_0^1 (\beta+\rho) Q(Q')^2\,dt .
$$
Indeed each shoulder contributes the level integral with factor $\lambda\sqrt{y(m-y)}/(2\sqrt m)$ and measure $dy=|Q'|dt$. There is no contribution on $P$.

In (18) drop $G(M)-K\ge0$ and use (17). Since
$$
 \frac12\int Q(Q')^2=K/m
     =\frac{\lambda^2}{2}\frac{m-2}{m}
     =\frac{\lambda^2}{2}|P|,
$$
the coefficient multiplying $\beta$ in the crossing estimate is balanced by using $(-\beta-\rho)_+\ge-\beta-\rho$ in (17).

Adding $E$ and using $H\ge0$ yields
$$
 \liminf\frac{F-K}{\delta}\ \ge\
 \underbrace{\frac12\int_0^1\rho Q(Q')^2\,dt
 -\frac{\lambda^2}{2}\int_P\rho\,dt
 +m\int_0^1 Q^3\,dt}_{J_*}.
 \tag{19}
$$
This holds for every sequence with bounded-above first correction. For the infimum we can take competitors with cost within $\delta^2$ in scaled units at the angles of any putative violating subsequence. None of the compactness arguments invoke existence of an optimizer.

\newpage

# 7. Matching the correction

Use the trial (12) at $w=4/5$. Its angle coordinate on the core is independent of $\delta$. On that fixed core, (5) and symmetry give
$$
 r=m+\delta(c+\rho)+O(\delta^2),\quad
 q=Q+\delta g+O(\delta^2),\qquad
 g=(c+\rho)b_* ,
$$
where $c$ is the derivative of the center height at zero and $\rho$ is (15) evaluated using the limiting coordinate. Since $\int q=2$, $\int g=0$.

The derivative of $D$ at zero is
$$
 \tfrac12\int_0^1(c+\rho)Q(Q')^2\,dt
 +\tfrac m2\int_0^1\left[g(Q')^2+2QQ'g'\right]dt .
 \tag{20}
$$
Differentiation is justified first in the fixed axial coordinate by (6) and analyticity. Changing to angle in its derivative gives exactly (20). At the endpoints $Q,g=O(t^{2/3})$ and $Q',g'=O(t^{-1/3})$ on the left, and likewise with $1-t$ on the right. These estimates follow from the quadratic turn-on in (12) and $dt=b_*ds$.

On both shoulders,
$$
 (Q')^2=k^2(m/Q-1),\quad
 (Q')^2+2Q Q''=-k^2 .
$$
The boundary term $QQ'g$ vanishes at the outer endpoints, and $Q'=0$ at contact with $P$. On the plateau the second integrand in (20) is zero.

\newpage

## Cancellation and evaluation

By parts the second term of (20) is
$$
 \frac{\lambda^2}{2}\int_{[0,1]\setminus P}g\,dt
 =-\frac{\lambda^2}{2}\int_P(c+\rho)\,dt,
$$
since $m k^2=\lambda^2$ and $b_*=1$ on $P$. The same balance as in (19) cancels $c$. The derivative of (9) at zero is exactly $J_*$.

For a direct evaluation, write $\rho$ as a function of axial distance from the center. On the central part $\rho=-ms^2/2$ and on a shoulder $x=(|s|-u)/w$,
$$
 \rho=-m\left[\frac{u^2}2+uwx+
 w^2\left(\frac{3x^2}{16}
 +\frac{1-\cos\pi x}{2\pi^2}
 +\frac{1-\cos 2\pi x}{32\pi^2}\right)\right].
 \tag{21}
$$
In fact $\rho_s=V$ and $\rho_{ss}=-m b_*^2$; the values and derivatives match. With $w=4/5$, $u=1/10$, the three terms in (19) are
$$
 \begin{aligned}
 \frac{m^3}w\int_0^1\rho B_x^2dx
   &=-\frac{2125\pi^2}{4096}-\frac{3625}{2048},\\
 \lambda^2 m u^3/6&=125\pi^2/12288,\\
 2m^4\left(u+w\int_0^1 B^4dx\right)&=6375/256 .
 \end{aligned}
$$
Adding gives $J_*=J$, proving (3). The elementary integrals also appear in the symbolic check.

\newpage

# 8. A strict improvement

For a separate check, vary $w$ near $w_0=4/5$ and use only the axial formula (6). Write the scaled trial cost as
$$
 F_w=L_0(w)+\delta A_1(w)+O(\delta^2).
$$
Use $\rho_w$ given by (21) and its central formula with $m$ replaced by $m_w$. The derivative of the central height is
$$
 c_w=-m_w\int_0^S \rho_w b_w^2\,ds
$$
by differentiating $\int_0^S r b_w^2 ds=1$. Substitution into (6) yields
$$
 \begin{aligned}
 A_1(w)={}&2m_w^3\int_{-S}^S(c_w+\rho_w)(b_w)_s^2 ds\\
          &+\tfrac32m_w^4\int_{-S}^S b_w^4 ds.
 \end{aligned}
 \tag{22}
$$
Indeed the mixed term in the derivative of $r^2 q_s^2/2$ integrates to $m_w^3\int b_w (b_w)_s(\rho_w)_s ds$, equal to $m_w^4\int b_w^4 ds/2$ by parts.

At $w_0$, direct elementary integration in (22) gives $A_1(w_0)=J$ independently of the angle calculation. More particularly,
$$
 L_0'(w_0)=0,\quad L_0''(w_0)=\frac{390625\pi^2}{32768},
 \quad A_1'(w_0)=\frac{284375\pi^2-211875}{98304}>0.
$$
The script **coefficients.py** performs both evaluations with exact expressions.

\newpage

## Why the limiting field is not optimal

For fixed $d$ and $w=w_0-d\delta$ the joint analyticity of the trial cost gives
$$
 F_{w}-F_{w_0}=
 \left(\tfrac12 L_0''(w_0)d^2-A_1'(w_0)d\right)\delta^2
 +O(\delta^3).
$$
In particular $d=1/5$ gives a strictly negative coefficient. This verifies the strict improvement for all sufficiently small angles. The best shift to this order **within this family** takes $d=A_1'(w_0)/L_0''(w_0)\simeq0.224348$.

The plateaus grow slightly as the shoulders shorten. Even if one could prove that every optimizer has the qualitative shape proposed on page 3, no cosine law for its exact shoulders is suggested by that question.

## A finite check

At $\theta=1/10$ the two fields with $d=0$ and $1/5$ have widths $4/5$ and $399/500$. Direct propagation with interval arithmetic gives, respectively,
$$
 \begin{aligned}
 60.42081150&< F_{4/5} <60.42081151,\\
 60.42051828&< F_{399/500} <60.42051829.
 \end{aligned}
$$
The following pages detail an upper-bound checker for these examples and a wider family including separated and asymmetric fields. It can test trial improvements on either example. The finite-angle computations are separate from the proofs of (3), convergence and strict improvement as $\theta\downarrow0$.

\newpage

# 9. Checking trial certificates

**pulse.py** takes rational $\theta\in(0,1]$ and a sequence of segments in $s$, each described by rational width $w>0$ and left and right values $a,d\in[0,1]$. On a segment use fractional position $x\in[0,1]$ and field
$$
 b=\frac{a+d}2+\frac{a-d}2\cos\pi x.
$$
Adjacent values must match, both outer values must be zero and the exact sum of $w(a+d)/2$ must be one. Constant pieces and drifts are allowed. A claimed strict upper bound is on $F$, not on $C$.

Propagate (5) over these segments with data $(1,0)$ and $(0,1)$ to enclose the matrix
$$
 \begin{pmatrix} a_{11}&a_{12}\\a_{21}&a_{22}\end{pmatrix}.
$$
If $a_{21}<0$ the unique initial height producing final slope $-1$ from initial slope one is $r_l=(-1-a_{22})/a_{21}$. Propagate again with that initial height enclosed and check positivity through the entire core. The equality of the final slope follows algebraically, not from an interval containing $-1$.

If the final height is $r_r$, add drifts $r_l/\delta$ and $r_r/\delta$ in $s$ before and after. These make the ray vanish at precisely the desired planes and add no cost to (6). In particular, choosing the two drifts equal without checking the ray would be incorrect for general asymmetric examples. Inconclusive tests may reject good candidates.

\newpage

## Taylor enclosures

The coordinate on each segment is divided into 16 panels of length $h_0=1/16$. Expand at the left endpoint. On the complex disk of radius $1/4$ there,
$$
 |b|\le2,\qquad |b_s|\le 4/w .
$$
These follow from $|\cos(\pi x)|,|\sin(\pi x)|\le\cosh(\pi/4)$ on the disk, using the analytic continuation of this piece alone.

The matrix of the system in $x$ has maximum row sum at most $4w$ in absolute values. Integration along a radius therefore bounds both solution components by
$$
 U=(1+|r_{\rm in}|+|v_{\rm in}|)e^w .
$$
In particular $r_{\rm in}>\delta w h_0 U$ suffices for positivity on the real panel. The absolute value of the integrand of (6) on the disk is at most
$$
 W=U^4\left[18+\tfrac12(4/w+2)^2\right]
$$
by $q_s=r b_s+\delta v b$.

Compute coefficients through degree $n-1$ by (5) using ball arithmetic. In the $x$ coordinate multiply the derivatives by $w$. Obtain the cost series by multiplication. Cauchy's estimate bounds each tail throughout the real panel by
$$
 \{U\ \text{or}\ W\}\ \frac{(4h_0)^n}{1-4h_0}.
$$
For the integral, integrate the polynomial exactly in balls and add an error of $w h_0$ times the cost tail bound. Use endpoint enclosures as input to the next step. No continuation of the same field formula across a joint is assumed.

\newpage

## Independent numerical check

For smooth fields the original aberration expression in the normalization of (2) is
$$
 \frac12\int_0^L\left[
 b^4 h^4+2b^2h^2(h')^2-bb'' h^4+(h')^4
 \right]dz .
 \tag{23}
$$
For the trial fields it is equal to (2) by parts. Indeed
$\int (h')^4=3\int b^2h^2(h')^2$ by integrating the derivative of $h(h')^3$. Integrate the $bb''$ term once. On subtracting the expanded (2) the remaining difference of integrands inside the factor $1/2$ is the derivative of $b^2h^3h'$. All exterior boundary terms vanish and the segments have matching first derivatives.

**audit.py** uses numerical shooting from two trial heights, solving for the initial height by linear interpolation or extrapolation of the end slope. It integrates (23) instead of (2). In scaled units the core integrand is
$$
 \tfrac12\left[\delta q^4+2\delta^2 q^2v^2
                 -r^4 b b_{ss}+\delta^3 v^4\right].
$$
The external drifts now contribute $\delta^2(r_l+r_r)/2$.

For two angles and four designs the discrepancy between this computation and the ball midpoints is below $3\cdot10^{-12}$ in the two heights and scaled cost. We also reversed the asymmetric example and checked exchange of end heights and agreement of costs. This is a diagnostic of signs, normalization and drift terms, not a numerical proof of optimality.

\newpage

# 10. Context and remaining gap

The physical formulas used here are classical. In [Khan and Jagannathan, arXiv:2009.13943v2](https://arxiv.org/abs/2009.13943v2), see the rotation near (71), fundamental paraxial equation (79), imaging conditions on p. 28 and spherical aberration expressions (140) and (146). We use the classical coefficient only. Equation (2) defines its extension for the present field class.

The weak and short lens literature goes back at least to [Rebsch and Schneider (1937)](https://doi.org/10.1007/BF01330233) and [Glaser (1938)](https://doi.org/10.1007/BF01340434). We verified bibliographic records for these two references, not their full texts. We claim no priority for a particular thin lens shape or for seeking the minimum spherical aberration.

[Sugiura and Suzuki (1943)](https://doi.org/10.2183/pjab1912.19.293) study field saturation and variational conditions. Their p. 294 uses a high magnification approximation; on p. 302 they explain a residual in the minimum condition. Their [subsequent note](https://doi.org/10.2183/pjab1912.19.544) discusses smoothness and the danger of treating an abrupt change by formal integrations. We use a continuous field and the positive first-derivative functional throughout, with (23) only for the smoother examples.

Our question concerns the full paraxial ray constraint at each small but nonzero angle, unit magnification, a peak cap, one polarity, vanishing field at the conjugate planes and free length. The thin limit by itself cannot answer this question.

\newpage

## Related optimization work

We checked the following indexed abstracts:

* [Liebmann (1951)](https://doi.org/10.1088/0370-1301/64/11/305) discusses optimal excitation and design for investigated symmetric lenses, taking account of obtainable field strength.
* [Kato and Tsuno (1990)](https://doi.org/10.1109/20.106494) optimize finite-dimensional lens geometry by a simplex method and finite element evaluation.
* [Al-Obaidi (2026)](https://doi.org/10.1016/j.ultramic.2026.114382) describes variational synthesis using a cosine field approximation, with the paraxial equation as constraint.

We did not find a statement or resolution of the exact structural question here. This is a newly posed question. Source access limitations and computational details are recorded in the accompanying log.

## What remains

Compactness in angle controls the interior weighted field. The cost has a vanishing coefficient near the conjugate planes, so it does not directly supply uniform $H^1$ control of the axial field over a minimizing sequence. An existence argument would have to return an admissible field, including the endpoint conditions.

Even given existence and limiting symmetry, a proof of the proposed structure must control the positivity and contact sets at each small angle, exclude symmetry breaking and distinguish minimizers with the same limiting profile. The sharp correction in (3) still allows tradeoffs at smaller scales. The strict improvement on page 20 is one concrete example of why solving the limit problem alone does not suffice.

# A strict improvement to the previous ceiling at every nonunit modulus

Use [the main proof](PROOF.md) and put
$$
 \kappa=\sqrt{\max(|z|,1/|z|)},\qquad
 \gamma=\frac4\pi\arctan(1/\kappa),\qquad
 c=\cos\alpha,\qquad \alpha=\arg z/2 .
$$
For $\kappa>1$ and $0<\alpha<\pi/2$ I obtain
$$
                R<e^{-c\gamma},\qquad
                t_*<1-c\gamma .                                     \tag{1}
$$
In particular the ceiling of [Titov, #356](https://github.com/OpenRSI-Foundation/physics-commons/issues/356) is never the exact supremum away from the unit circle in the lossy regime. This strengthens the upper bound for both interpretations of the requested power. The [joint estimate](GAP.md) quantifies the vanishing margin near the phase and modulus endpoints. The [computable enclosure](COMPUTABILITY.md) can in principle certify a positive margin for each fixed input. The proof turns equality of an angular inequality into an incompatible demand on radial evolution.

## 1. A relaxed angular estimate and its equality case

All angular integrals use measure $d\theta/(2\pi)$. Let $w,n$ be positive measurable functions with
$$
     1/\kappa\le w\le\kappa,\qquad n=\kappa+1/\kappa-w .
$$
For every periodic $H^1$ function $f$ with $\int wf=0$,
$$
              \int |f'|^2/n\ge\gamma^2\int w|f|^2 .                  \tag{2}
$$
For equality with $f\ne0$, $w$ must alternate between $\kappa$ and $1/\kappa$ on successive quadrants. Moreover up to translation and a complex scalar the only equality profile is the following real function $h$. It is even, $h(\theta+\pi)=-h(\theta)$, and
$$
 h(\theta)=\begin{cases}
       \cos(\gamma\theta),&0\le\theta\le\pi/4,\\
       \kappa\sin(\gamma(\pi/2-\theta)),&\pi/4\le\theta\le\pi/2.
       \end{cases}                                                    \tag{3}
$$
The high weight lies on the quadrant centered at zero and the opposite quadrant.

Indeed the least positive eigenvalue $\lambda^2$ is attained by real compactness and the periodic mean-zero constraint. Write $v=f'/(\lambda n)$. The weak eigen-equation gives $v'=-\lambda wf$ and $v$ continuous and periodic. The pair $(f,v)$ never vanishes by uniqueness for this first-order system. With $f=\rho\cos\psi,\ v=-\rho\sin\psi$,
$$
 \psi'=\lambda(w\cos^2\psi+n\sin^2\psi)
       \le \lambda\left(\kappa\max(\cos^2\psi,\sin^2\psi)
                           +\kappa^{-1}\min(\cos^2\psi,\sin^2\psi)\right).
$$
The angle increases strictly through at least one full turn. Integrating the reciprocal of the parenthesis through a turn costs $8\arctan(1/\kappa)$ by substituting $\tan\psi$ on the first eighth. Thus $2\pi\lambda\ge 8\arctan(1/\kappa)$. Equality forces exactly one turn and pointwise equality almost everywhere. The maximizer for $w$ is unique except at the finitely many switch angles and the time in each eighth is $\pi/4$. Starting at positive maximum gives (3) by the two constant-coefficient equations and continuity of $f,v$. For given equality weight any two real eigenfunctions are proportional, since the centers of the high quadrants fix the maxima up to sign. This proves the complex assertion by real and imaginary parts. In particular $h$ has zero ordinary mean and both first Fourier coefficients are equal and strictly positive since $h(\theta)\cos\theta$ is nonnegative and nonzero.

A compactness consequence will be useful. Suppose $w_j$ are binary taking only the two endpoints, $u_j\to u$ in $L^2$ with bounded angular gradient norm, and $f_j=u_j-\int w_j u_j/\int w_j$. Suppose further
$$
       \int w_j(|u'_j|^2-\gamma^2|f_j|^2)\longrightarrow0,\qquad
                       \liminf\|f_j\|_2>0 .                            \tag{4}
$$
Extract any weak-* limit $w$ along a subsequence. Then $1/w_j\rightharpoonup^* n$, the weighted means converge and $f_j\to f$. The lower limit of $\int w_j|u_j'|^2$ is at least $\int |u'|^2/n$ by testing against smooth $q$ in $2\Re\int\bar q u_j'-\int |q|^2/w_j$. Equality follows in (2), so $w$ is binary and $u=a+Ah(\theta-\sigma)$ with $A\ne0$. The two first Fourier coefficients of $u$ determine $\sigma$ modulo $\pi$ by their ratio, fixing $w$. Every weak-* limit is thus the same. The whole weight sequence converges in $L^2$ because its values are endpoints and the limit is endpoint-valued. This last step follows by integrating the nonnegative differences separately on the two limit phases.


## 2. A fixed drop on a unit strip

Use $s=-\log r$ on the disk. Normalize the coefficient to
$$
             b=e^{-i\alpha}a/\sqrt{|z|}=w e^{i\vartheta}
$$
with $w\in\{\kappa,1/\kappa\}$. The angle $\vartheta$ equals one of $\alpha,-\alpha$ on each phase, with opposite choices on the two phases. For a static disk solution set
$$
 C(s)=\int w(|u_s|^2+|u_\theta|^2),\qquad
 H(s)=c\int_s^\infty C(t)\,dt,\qquad
 f(s,\cdot)=u(s,\cdot)-\frac{\int wu}{\int w}.
$$
As in the energy flux identity in [REALIZATION §4](REALIZATION.md), $H=-\Re\int\bar f b u_s$ a.e. Thus
$$
 \begin{split}
 D(s)&=C(s)-2\gamma H(s)\\
     &=\int w|u_s+\gamma e^{-i\vartheta} f|^2+
                 \int w(|u_\theta|^2-\gamma^2|f|^2)\ \ge0 .            \end{split}\tag{5}
$$
The angular inequality applies since $1/w=\kappa+1/\kappa-w$. In particular $(e^{2c\gamma s}H)'=-c e^{2c\gamma s}D$.

I claim $\sup H(1)/H(0)<e^{-2c\gamma}$ over nonconstant static solutions in arbitrary binary disks. Suppose otherwise. Normalize $H_j(0)=1$ along a sequence approaching equality. By (5), $D_j\to0$ in $L^1(0,1)$ and $H_j(s)\to e^{-2c\gamma s}$ uniformly. Consequently $C_j(s)\to2\gamma e^{-2c\gamma s}$ in $L^1$. Subtract a constant to have mean zero on this strip. The solutions are bounded in $H^1$ there, so a subsequence converges weakly in $H^1$ and strongly in $L^2$. Passing to a further subsequence we have, at almost every $s$, $u_j(s)\to u(s)$ in angular $L^2$, $D_j(s)\to0$ and $C_j(s)\to2\gamma e^{-2c\gamma s}>0$.

At every such $s$ the two terms on the right of (5) tend separately to zero. The angular gradients are bounded. If a subsequence had $f_j(s)\to0$ in angular $L^2$, both gradient components would tend to zero by (5), contradicting the limit of $C_j(s)$. Thus (4) applies. It follows that at almost all $s$
$$
             u(s,\theta)=a(s)+A(s)h(\theta-\sigma(s)).
$$
The weights converge strongly in angular $L^2$ there to the translated pair of quadrants. Bounded convergence gives convergence on the full strip as well. The first defect in (5) and the convergence of the weighted means imply
$$
           u_s=-\gamma e^{-i\vartheta(s,\theta)}
                            A(s)h(\theta-\sigma(s))                     \tag{6}
$$
in the weak derivative sense and almost everywhere, using the limiting quadrant phases. For instance the means converge in $L^2(ds)$ by strong convergence of $u_j$ and then dominated convergence against $u$. The bounded phase factors converge in measure and can be multiplied into strongly converging $L^2$ functions.

The ordinary mean and first two signed Fourier coefficients are $H^1$ in $s$. On a nonempty interval where both first coefficients are nonzero, their ratio gives a local $H^1$ lift of $e^{-2i\sigma}$, and then one first coefficient gives $A\in H^1$ on a smaller interval. This works since both coefficients are nonzero almost everywhere and have continuous representatives. Translation of $h$ is continuously differentiable in angular $L^2$ since $h\in H^1$. Thus for almost every $s$ there,
$$
           u_s=a'+A'h(\theta-\sigma)-A\sigma' h'(\theta-\sigma).
$$
Comparing with (6) on a high quadrant, linear independence of $1,h,h'$ on its interior gives $a'=0,\ \sigma'=0,\ A'=-\gamma e^{-i\vartheta_{\rm high}}A$. Comparing on a low quadrant requires $A'=-\gamma e^{-i\vartheta_{\rm low}}A$. The two phases differ, a contradiction.

The strict factor holds at every depth by zooming the disk. Iteration and the uniform bounds of trace by energy and energy by input trace give (1). The argument isolates the obstruction in approaching the angular ceiling, even if the binary layouts change along the maximizing sequence.


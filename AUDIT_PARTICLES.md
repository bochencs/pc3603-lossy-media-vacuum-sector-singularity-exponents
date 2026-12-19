# PC-3603. Independent audit and sharp order of the strict gap

I checked [STRICT](STRICT.md) and [SECTORS](SECTORS.md) against the notation and supporting transfer estimates of [PROOF](PROOF.md) and [REALIZATION](REALIZATION.md). I found no remaining gap in those two arguments under the stated illumination, geometry, finite-energy and sector conventions. I had no role in the earlier construction. Section 1 strengthens the strict inequality with a two-sided rate uniform even near unit modulus. Section 2 records the separate checks.

## 1. A joint estimate in the loss angle and modulus

Write $\kappa=\sqrt{\max(|z|,1/|z|)}$, $\alpha=\arg z/2$, $c=\cos\alpha$, $s_\alpha=\sin\alpha$, and $\gamma=4\arctan(1/\kappa)/\pi$. Fix any finite $K>1$. There are constants $0<d_K\le D_K<\infty$ such that whenever $1<\kappa\le K$ and $0<\alpha<\pi/2$,
$$
 \boxed{\quad d_K\,c\min\{\kappa-1,s_\alpha^2\}
 \ \le\ 1-c\gamma-t_*
 \ \le\ 1-c\gamma-t_{\rm eq}
 \ \le\ D_K\,c\min\{\kappa-1,s_\alpha^2\}.\quad}                      \tag{1}
$$
Here $t_*$ is the supremum for two-sided powers, and $t_{\rm eq}$ uses a positive limiting coefficient on a sector. The constants need not be effective. The possible gap between the two suprema is not resolved. For instance at any fixed nonunit modulus the correction to the old ceiling is quadratic in $\alpha$ as $\alpha\downarrow0$. At any fixed interior angle it is linear in the departure from unit modulus. The estimates are simultaneous, including at their crossover.

**Attainability side.** [SECTORS, (1)](SECTORS.md) with $x=1/2$ bounds the last gap above by $c[(\kappa+\kappa^{-1})/2-\gamma]\le C_K c(\kappa-1)$. With $x=0$ it instead gives
$$
 g(c)-c g(1),\qquad
 g(u)=\frac2\pi\arctan\frac{u}{\sinh(\log\kappa)},\qquad g(1)=\gamma .
$$
For $c\ge1/2$ this is at most $1-c\le s_\alpha^2$ by monotonicity and $g(1)\le1$. For $c<1/2$ use the first estimate and $s_\alpha^2>3/4$. This proves the upper side.

### 1.1 Angular compactness at a disappearing contrast

Use normalized angular measure throughout. Put $\varepsilon=\kappa-1$ and write $\tau=1$ on $w=\kappa$, $\tau=-1$ on $w=1/\kappa$. For a complex angular function $u$ write $f=u-\int wu/\int w$ and
$$
       B=\int w(|u'|^2-\gamma^2|f|^2)\ge0,\qquad
       \mathscr E=\int w|u'|^2.
$$
Consider any sequence with $\varepsilon\to0^+$, bounded $\mathscr E$, $u\to u_0$ in $L^2$, $B=o(\varepsilon)$ and $\liminf\|f\|_2>0$. Write $v=u-\int u$. Uniformly in binary $w$,
$$
 B=\int(|v'|^2-|v|^2)+
 \varepsilon\left\{\int\tau(|v'|^2-|v|^2)+\frac4\pi\int|v|^2\right\}
                  +O_K(\varepsilon^2\mathscr E).                        \tag{2}
$$
This uses $w=1+\varepsilon\tau+O(\varepsilon^2)$, $\gamma^2=1-4\varepsilon/\pi+O(\varepsilon^2)$ and that subtracting the weighted mean of $v$ changes its weighted squared norm by $O(\varepsilon^2\|v\|_2^2)$. The leading term is nonnegative and controls the squared $H^1$ norm beyond the first harmonics by Fourier expansion. Thus $v\to g=p\cos\theta+q\sin\theta$ strongly in $H^1$ with $g\ne0$. For any weak-star limit $\tau_0$,
$$
 \int \tau_0(|g'|^2-|g|^2)\ \ge\
 -\frac2\pi \sqrt{(|p|^2-|q|^2)^2+4(\operatorname{Re}\bar p q)^2}
 \ \ge\ -\frac4\pi\int |g|^2 .
$$
The first bound integrates the absolute value of a second harmonic. In (2) both bounds must be sharp because the leading term is nonnegative and $B/\varepsilon\to0$. Thus $g=A\cos(\theta-\sigma)$ for complex $A\ne0$ and $\tau_0=\operatorname{sgn}\cos(2\theta-2\sigma)$ a.e. The latter is unique and endpoint-valued, so $\tau\to\tau_0$ strongly in $L^2$. This identifies the two phases even though $w\to1$ loses that information.

### 1.2 Imaginary products of two angular moments

Let $0<\lambda_1^2\le\lambda_2^2\le\cdots$ be the positive eigenvalues of the real periodic weighted form $\int w|v'|^2$ relative to $\int w|v|^2$. Choose a real orthonormal basis in weighted $L^2$, including the constant mode. There is $b_K>0$ with
$$
              \lambda_2^2-\gamma^2\ge b_K\,\varepsilon.                \tag{3}
$$
Otherwise take a sequence with this ratio tending to zero and a convergent subsequence of $\kappa$. Apply compactness to the first two real normalized eigenfunctions, both with $B=o(\varepsilon)$. For limiting $\kappa>1$ use [STRICT, §1](STRICT.md), which works unchanged along a convergent sequence of endpoints by the same weak-star proof. For limit one use §1.1. Both eigenfunctions would have to approach real multiples of a single translated profile, since the limiting sign of the same two phases fixes the translation modulo $\pi$. This contradicts preserved weighted orthogonality. At limit one the weight converges uniformly to one.

Fix real mean-zero bounded tests $g,h$, and use $h$ orthogonal also to both first harmonics. Define $U_g=\int gu$ and similarly $U_h$. Then
$$
         |\operatorname{Im}(\overline{U_g}U_h)|
                    \le C_{K,g,h}\sqrt{\mathscr E B}.                  \tag{4}
$$
Away from unit modulus the extra orthogonality on $h$ can be dropped. Indeed in that regime (3) bounds the $L^2$ norm after subtracting the weighted mean and first eigenmode by $O_K(\sqrt B)$. The contribution of just that single real eigenmode to the imaginary product vanishes. Both full mean-zero moments are $O_K(\sqrt{\mathscr E})$.

Near unit modulus the min-max principle including the constant mode gives $\lambda_1^2,\lambda_2^2=1+O(\varepsilon)$ and $\lambda_3^2=4+O(\varepsilon)$ by comparison with the ordinary form. Each of the first two normalized real eigenfunctions has higher-harmonic part of $H^1$ norm $O(\varepsilon)$. In fact test its eigen-equation with that part $p_{\rm hi}$. Moving the terms containing $w-1$ to the right leaves
$$
  \int(|p_{\rm hi}'|^2-\lambda_i^2|p_{\rm hi}|^2)
                \le C\varepsilon\|p_{\rm hi}\|_{H^1}.
$$
The left side controls the full squared norm. Expand $f$ in the weighted basis. The remainder beyond the first two modes has norm $O(\sqrt B)$, the first coefficient is $O(\sqrt{\mathscr E})$, and the second is $O_K(\sqrt{B/\varepsilon})$ by (3). The imaginary product of the first two modes alone involves only their mixed terms, each containing the $h$-moment of one of these modes. It therefore gains a factor $O(\varepsilon)$, sufficient for (4). The remainder terms satisfy (4) directly.

### 1.3 A uniform drop on each strip

Use $C,H,D$ and the static cylinder equation of [STRICT, §2](STRICT.md). Set $m=\min\{\varepsilon,s_\alpha^2\}$. I claim
$$
                    \int_0^1 D(s)\,ds\ \ge\ a_K m H(0)              \tag{5}
$$
for some $0<a_K\le1/2$. Suppose otherwise. Normalize $H_j(0)=1$, take $\int_0^1 D_j=o(m_j)$ and let $\kappa_j\to\kappa_0\in[1,K]$, $\alpha_j\to\alpha_0\in[0,\pi/2]$ with $\zeta=\operatorname{sgn}(\log|z_j|)$ fixed. Then $\vartheta_j=\zeta \alpha_j\tau_j$. The identity $(e^{2c\gamma s}H)'=-c e^{2c\gamma s}D$ gives $H_j\to e^{-2c_0\gamma_0s}$ uniformly, hence $C_j\to2\gamma_0 e^{-2c_0\gamma_0s}$ in $L^1$, even if $c_0=0$.

Subtracting the strip mean, extract a subsequence converging strongly in $L^2$ by the uniform $H^1$ bound. At almost every $s$ one may assume convergence in angular $L^2$, convergence of $C_j(s)$ to the strictly positive displayed limit and $D_j(s)/m_j\to0$. A vanishing subsequence of $f_j(s)$ in angular $L^2$ would imply $C_j(s)\to0$ along it by the two nonnegative defects in [STRICT, (5)](STRICT.md). Thus the same compactness as for (3) gives, on almost all slices, the limits
$$
      f=A(s)p(\theta-\sigma(s)),\quad A(s)\ne0,\qquad
      \tau=\operatorname{sgn}\cos(2\theta-2\sigma(s)).
$$
Here $p$ is [STRICT, (3)](STRICT.md) for limiting $\kappa_0>1$, and $\cos$ otherwise. These limits are unique on each such slice since the first Fourier coefficients determine $\sigma\bmod\pi$. We have $f_j\to f$ and $\tau_j f_j\to\tau f$ in strip $L^2$. Indeed weighted averaging has uniformly bounded $L^2$ norm and converges on the fixed limiting function by bounded convergence of the weights on slices. Multiplication by the bounded signs similarly converges strongly.

Suppress the sequence index. For real mean-zero tests $g,h$ as in (4), set $X=\int gu$, $Y=\int hu$, $X_\tau=\int g\tau f$, $Y_\tau=\int h\tau f$. The radial square gives in $L^2(0,1)$
$$
 X'=-\gamma c X+i\gamma\zeta s_\alpha X_\tau+O_{K,g}(\sqrt D)
$$
and similarly for $Y$. Thus $W=\operatorname{Im}(\bar X Y)$ satisfies
$$
 W'+2\gamma c W
   =\gamma\zeta s_\alpha\operatorname{Re}
              (\bar X Y_\tau-\overline{X_\tau}Y)
                       +O_{K,g,h}(\sqrt{C D}).
$$
By (4) both $W$ and this error are $o(s_\alpha)$ in strip $L^1$, by Cauchy–Schwarz and $\int D=o(s_\alpha^2)$. Divide by $s_\alpha$ and pass in distributions. The limiting expression
$\operatorname{Re}(\bar X Y_\tau-\overline{X_\tau}Y)$ vanishes a.e. Take a countable dense set of real tests so this holds on a common full-measure set for all admissible $g,h$ by continuity.

On a limiting slice all four moments have the same nonzero complex scalar $A$ times real moments. If $\kappa_0>1$, all mean-zero tests are admissible. Thus $p(\cdot-\sigma)$ and $\tau p(\cdot-\sigma)$ are linearly dependent since both have ordinary mean zero by antiperiodicity. This is impossible since $p$ is nonzero a.e. and $\tau$ takes both signs. For $\kappa_0=1$ choose $g=\cos(\cdot-\sigma)$ and let $h$ range over the higher harmonics. Then $\tau\cos(\cdot-\sigma)$ has no higher harmonics. It has jump discontinuities across the switch angles, excluding agreement a.e. with a first harmonic. This proves (5).

Finally $H(1)/H(0)\le e^{-2c\gamma}(1-ca_Km)$ by the same identity. Iteration and the energy-trace comparisons at fixed parameters yield $\log R\le-c\gamma+\tfrac12\log(1-ca_Km)\le -c\gamma-\tfrac{a_K}2cm$. This proves (1) using the upper-bound part of [PROOF](PROOF.md). Even if the precise two-sided transfer formula were replaced by only its upper direction, the joint estimate would still follow.


## 2. Independent checks

* **STRICT §1.** The weak eigen-equation has no constant multiplier because the weighted mean is zero. Writing the reciprocal comparison in the first eighth gives $\int_0^1 dt/(\kappa+t^2/\kappa)=\arctan(1/\kappa)$. At a switch $\tan(\gamma\pi/4)=1/\kappa$ matches both $h$ and $w h'$. The relaxed denominator is correct for a weak-star limit of reciprocal binary weights. A bound for the arithmetic mean alone would not justify passage to equality. Uniqueness of the translating quadrants depends on nonvanishing of both signed first harmonics, which follows by the stated symmetry and sign.
* **STRICT §2.** The normal flux on a disk points toward decreasing $s$. Expanding the square gives the cross-term $2\gamma\Re\int\bar f b u_s=-2\gamma H$. Subtraction of a weighted mean at each slice requires only the vanishing total radial flux. No differentiability of the layout or the mean is used. On each quadrant the two real angular functions $h,h'$ have nonzero Wronskian and satisfy the same nonzero-frequency equation. Thus adding the constant gives three independent functions. The local lift in that proof is legitimate. Section 1.3 above supplies an alternative proof free of a lift.
* **SECTORS §§1–2.** Put $w=\log\kappa+i\alpha$, $d=1-2x$ and $h=d\tanh w$. Direct simplification gives
$$
 k_x=\cosh w\sqrt{1-h^2},\qquad
 \nu_x=k_x(1-2\arcsin(h)/\pi),\qquad
 (u_x+1/u_x)^2=4/(1-h^2).
$$
These branches agree by continuation from $d=0$ since $\tanh w$ has strictly positive imaginary part and $k_x^2$ has positive imaginary part for $0<x\le1/2$. In particular $\nu'_{1/2}=4\sinh w/\pi$. For $\phi=\pi\nu/(2k_x)$ set $S=4\sin^2\phi/(1-h^2)$. The four-quadrant determinant is $4-(2-S)^2=S(4-S)$. Its derivative at $\nu_x$ is nonzero for $x<1/2$, since $\cos\phi=h\ne0$. The other checker endpoint has real exponent $2-g(c)>1$. The complementary normalizations preserve real exponents after undoing conjugation.
* **SECTORS §§3–4.** On the finite-dimensional spectral subspace the continuous semigroup excludes a leading Jordan block through differentiation of the periodic boundary matrix. Aliasing after a unit log step could only affect a leading exponent with the same real part, excluded by strict separation. The angular perturbation uses convergence in the strip metric, which controls the disk transfer through the main proof. An operator-norm claim for the full same-end conormals is unnecessary. The weighted error series converges because $\rho>e^{-1}$ and the wave error has $e^{-2j}$ decay. Homogenization after shifting by $j$ works on every fixed finite set of strips. For pointwise convergence of gradients, differentiate the homogeneous vacuum equation inside the wedge and work one strip earlier to put both seams in its interior. Even the inserted vacuum interval has nonzero angular gradient norm, by uniqueness of the separated ODE with zero data.
* **SECTORS §5.** [audit_particles.py](audit_particles.py) and its [log](audit_particles.log) check each strict displayed rounding using the arcsine parameterization and 256-bit balls, including the determinant derivative. The last real separation is $5.09295563246\ldots\times10^{-15}$, strictly positive. This numerical check covers the finite example table. It does not compute an infinite-layout supremum or audit the full enclosure algorithm.


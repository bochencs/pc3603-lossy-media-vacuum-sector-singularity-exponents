# Explicit new powers with a true leading coefficient

The [sharp formula](PROOF.md) treats uniform two-sided powers. Here we prove a complementary result that gives explicit exponents even under the stronger requirement
$$
                 |E(r,\theta)|\,r^t\longrightarrow F(\theta)>0
$$
uniformly on a vacuum sector. Write $t_{\rm eq}$ for the supremum with this requirement. The upper bound of [STRICT.md](STRICT.md) applies also to $t_{\rm eq}$. At modulus one, the complete earlier construction is [Damböck, #418](https://github.com/OpenRSI-Foundation/physics-commons/issues/418). The following applies at **every other modulus** in the lossy regime.

## 1. A scalar family of powers

Take $q$ equal to $z$ if $|z|>1$, and $1/\bar z$ otherwise. In either case write $\sqrt q=\kappa e^{i\alpha}$ with $\kappa>1$, $0<\alpha<\pi/2$ and put $c=\cos\alpha$. For $0\le x\le1/2$ use principal branches to define
$$
 \begin{split}
 a_x&=1-x+xq,\qquad b_x=x+(1-x)q,\\
 k_x&=\sqrt{a_x b_x/q},\qquad u_x=\sqrt{a_x/b_x},\\
 \nu_x&=\frac4\pi k_x\arctan u_x,\qquad
 \tilde\nu_x=2k_x-\nu_x .
 \end{split}
$$
Then
$$
 \boxed{\displaystyle
 t_{\rm eq}\ \ge\ 1-\min_{0\le x\le1/2}\min(\Re\nu_x,\Re\tilde\nu_x).}   \tag{1}
$$
At zero this reproduces the checkerboard power of [Titov, #356](https://github.com/OpenRSI-Foundation/physics-commons/issues/356). At $1/2$ the inner minimum is $c(\kappa+\kappa^{-1})/2$. Moreover
$$
         \Re\nu'_{1/2}=\frac2\pi c(\kappa-\kappa^{-1})>0
$$
since $k'_{1/2}=0$ and $u'_{1/2}=2(q-1)/(q+1)$. Thus there is a strict gain over that latter endpoint. In particular
$$
          c\le\frac1{\kappa+\kappa^{-1}}
                    \quad\Longrightarrow\quad t_{\rm eq}>1/2 .         \tag{2}
$$
Here and below a claim about an attainable power can use any sufficiently close lower approach to a displayed bound, without requiring an optimizer among actual binary geometries. The quartic divergence for (2) holds for the specified local sector at any of these attained powers above $1/2$.

## 2. Ideal angular tensors

Consider four alternating quadrants filled by circular layers of material fractions $x$ and $1-x$, first in the phase normalization $1,q$. For $|z|<1$ this normalization exchanges the two phases and conjugates and multiplies the static equation by a scalar. Transform the ideal tensor back before matching to vacuum and driving the physical field. This only conjugates static powers and retains real parts. After radial homogenization the principal coefficients in radial and angular order are
$$
            (q/b_x,a_x)\quad\text{and}\quad(q/a_x,b_x).
$$
These are harmonic and arithmetic means, respectively. Relative to the log cylinder the coefficient matrix remains diagonal. The two layer parameters $k=\sqrt{a_\theta/a_r}$ coincide and equal $k_x$. Both $a_x,b_x$ have arguments in $[0,2\alpha]$, so $k_x$ and $u_x$ have positive real parts, with $a_x/k_x=\sqrt q\,u_x$ and $b_x/k_x=\sqrt q/u_x$.

A field $r^\nu h(\theta)$ has angular equation $(a_\theta h')'+\nu^2 a_r h=0$. On each quadrant transfer of $(h,a_\theta h'/\nu)$ takes the form
$$
       \begin{pmatrix}
       \cos d & \sin d/C \\
       -C\sin d &\cos d
       \end{pmatrix},
       \qquad d=\frac{\pi\nu}{2k_x},\quad C=a_\theta/k_x .
$$
The two-quadrant transfer $M$ has determinant one and trace $2-(u_x+1/u_x)^2\sin^2 d$. Periodicity is $\det(M^2-I)=0$, so the nonzero roots are exactly
$$
                   2j k_x,\qquad 2j k_x\pm\nu_x,\quad j\in\mathbb Z,
$$
omitting zero. Neither $\nu_x$ nor $\tilde\nu_x$ can have zero real part. They are nonzero by the positive real part of $u_x$. For a nonzero purely imaginary root, multiplying the angular equation by $\bar h$, integrating and rotating by $e^{-i\alpha}$ gives two strictly incompatible signs by coercivity. At $x=1/2$ both roots equal $k_x$ with positive real part, and continuity proves positivity for all $x$. Thus the least positive real part is the inner minimum of (1). Wherever the two real parts differ, the selected root is simple. Indeed $\sin d\ne0$ there and $\cos d=0$ would force $u_x=1$, i.e. $x=1/2$. The two real parts coincide only on a set without interior by real analyticity and the unequal values at zero.


## 3. Isolating a simple mode with a fixed vacuum sector

Here are details relating the angular calculation to the compact disk transfer. For a tensor depending only on angle in polar coordinates, restriction to depth $s$ gives a strongly continuous semigroup $T_s$ on the trace space, compact for $s>0$. The energy comparison gives uniform boundedness, and strong continuity at zero follows from continuity of $H^1$ slice traces into $H^{1/2}$. For example extend across a finite strip, approximate by smooth functions and use the uniform trace inequality for every parallel slice. Compactness follows by the interior argument of §3 of the main proof, which works unchanged for tensors with uniformly positive rotated real part.

Each nonzero generalized eigenspace of $T_1$ is finite-dimensional and invariant under every $T_s$. On it the continuous semigroup is a matrix exponential $e^{-sG}$. The eigenvectors of $G$ therefore give exactly separated solutions, modulo a single additive constant. To verify the last assertion, the trace classes of an eigenvector at depth $s$ have the form $e^{-s\nu}h$ modulo constants. The missing mean function of $s$ is determined up to one constant by $\int a_r u_s\,d\theta=0$. Choose the representative of $h$ of zero $a_r$-weighted mean. The angular equation follows by the weak PDE, and conversely every root with positive real part supplies a finite-energy mode. The energy decay gives $\Re\nu>0$ for eigenvalues of $G$.

If an isolated first eigenvalue has a generalized vector, there is a length-two chain for $G$ at one of its exponents. Its field has the form $e^{-s\nu}(g-sh)$ after the same weighted mean adjustment. Substitution gives the derivative equation
$$
         (a_\theta g')'+\nu^2 a_r g+2\nu a_r h=0 .
$$
This is incompatible with a simple zero of the angular determinant. In detail use the unscaled state $(h,a_\theta h')$, which has the same determinant test. The transfer over the full circle is an analytic matrix $F(\nu)$. With initial states $p\ne0,p'$ of $h,g$ the two periodic equations would give $(F-I)p=0$, $(F-I)p'+F'p=0$, by variation of the angular equation. This forces the derivative of $\det(F-I)$ to vanish, either by rank zero or by applying the left nullvector at rank one. Hence a unique simple least-real-part root gives a simple strictly dominant multiplier.

Choose $x$ with this property and the least real part less than one. These choices suffice to approach the minimum in (1) since the checkerboard value is strictly below one. After restoring the actual phase normalization, insert a narrow angular sector of vacuum through the disk. Keep the tensor elsewhere. The resulting angular transfer on $s=1$ tends in norm to the original as the width tends to zero. To see this, use the argument on the strip alphabet of §§3–4 of the main proof with these uniformly bounded rotated-coercive tensors included. For end regularity in log coordinates they are diagonal, so the same reflection works. The strong convergence by changing coefficients on small sets, and hence convergence in the alphabet metric, follows by comparison with the limiting solution for each prescribed trace. Consequently the perturbed dominant multiplier stays simple and separated with power arbitrarily close to the original. The semigroup argument gives a separated dominant mode $r^\nu h$ for this new layout.

This mode cannot have vanishing gradient throughout the vacuum sector. Otherwise its nonzero exponent and the angular ordinary differential equation would force zero data on an interval and then zero everywhere. On a closed narrower sector both angular components of its gradient have a strictly positive combined norm. Indeed they are $\nu h$ and $h'$ up to the common radial factor, and cannot vanish simultaneously by uniqueness.

## 4. Binary realization without a logarithmically periodic remainder

Fix this angular tensor and write $T=T_1$ for its dominant-mode transfer, $\lambda=e^{-\nu}$, $\rho=|\lambda|>e^{-1}$ and $\Pi$ for its one-dimensional Riesz projection. Take a nonzero linear incident field. The exterior reciprocity argument of [REALIZATION §5](REALIZATION.md) needs no disk inclusions for this step. It gives an exterior binary adjustment, if needed, with $\Pi f\ne0$ on the static trace of the ideal angular disk. Keep this exterior fixed.

Approximate each unit strip $j\ge0$ by circular binary layers in log radius, at the two specified fractions in their respective angular sectors, leaving the inserted sector in exact vacuum. There are finitely many layers per strip. For each fixed strip the Dirichlet-to-Neumann operator converges in the alphabet metric to the tensor operator as pitch vanishes. In fact the elementary laminate argument of REALIZATION §1 gives weak convergence of potentials and fluxes on the strip. Independent constants on the ends cause no difficulty because their choice is a closed variational condition. Conormals converge weakly on all test traces by the weak flux convergence. Then the collective compactness of the identified conormals for fixed inputs proved in §3 of the main proof gives strong convergence, and norm convergence on off-diagonals.

Choose each pitch so the distance in this metric is at most $\varepsilon e^{-3j}$. Denote the one-step static transfers through successive remaining disks by $A_j$. Then by the estimate of §4 of the main proof
$$
              \|A_j-T\|\le C\varepsilon e^{-3j} .                      \tag{3}
$$
The initial static trace tends to $f$ in norm as $\varepsilon\to0$, taking all pitches also at most $\varepsilon$. One proof is to use the same weak laminate limit locally in all strips and the fixed exterior, obtaining weak convergence in the energy space of the correction to the incident field. Interior higher integrability and compactness of traces across the circle give norm convergence of trace classes. The circle here is an interior surface in the full planar problem.


Place the binary layout at small physical scale $\delta$ as in REALIZATION §6 at a point of nonzero incident gradient. For the normalized wave traces one has now
$$
 y_{j+1}=T y_j+(A_j-T)y_j+r_j,\qquad
       \|r_j\|\le C\delta(1+j)e^{-2j}.
$$
The whole-disk scaled energy estimate there implies $\sup_j\|y_j\|\le C$ by tracing on the inner disks. All constants can be chosen uniformly over these binary layouts because the coercivity, support and coefficient bounds are fixed. First take $\varepsilon$ small and then $\delta$ small. Thus $\Pi y_0$ is close to $\Pi f\ne0$. The sum of the two remainder norms weighted by $\rho^{-j-1}$ is $O(\varepsilon+\delta)$. As in REALIZATION §6 this gives
$$
                      y_j=\lambda^j y_*+o(\rho^j)
               \quad\text{with}\quad
                       \Pi y_*=y_*\ne0.
$$
Finally take the field in the $j$th zoomed disk divided by $\delta\lambda^j$, subtracting a constant for compactness. Its gradient norm is bounded by the static comparison with the above trace bound and the smaller wave forcing. The coefficients at each fixed interior strip homogenize to the same angular tensor as $j\to\infty$ since the pitches tend to zero. The scaled forcing tends to zero in $L^2$. The mixed-product argument still applies with this vanishing divergence. Every weak limit is therefore the unique ideal static disk solution with trace $y_*$ modulo constants. Interior estimates on the vacuum sector give uniform convergence of gradients on closed subsectors over a complete next strip by differentiating the vacuum Helmholtz equation and using interior $H^2$ compactness into continuous functions in two dimensions. Starting the comparison one strip earlier takes care of both seams.

The limiting gradient comes from a **single separated mode**, homogeneous of complex degree $\nu-1$. Restoring physical scale cancels its real radial power exactly in $r^{1-\Re\nu}|E|$. The imaginary power has unit modulus. Thus the limit is a continuous strictly positive angular coefficient on the smaller sector with no oscillation in log radius. Letting the width of the inserted wedge and the distance of $x$ from the minimizing set tend to zero across designs proves (1).


## 5. Certified examples

For $M=\max(|1+\chi|,1/|1+\chi|)$ and $c$ as above the following inequalities hold, with outward rounding. The checker column bounds the old checkerboard example from above. The two final columns bound the stronger supremum $t_{\rm eq}$ from below and the two-sided supremum $t_*$ from above, respectively.
$$
 \begin{array}{c c c c c c}
 M & c & x & \text{checker}< & t_{\rm eq}> & t_*< \\
 6/5 & 2/5 & 0.49 & 0.142842 & 0.598408 & 0.623182 \\
 2 & 2/5 & 0.45 & 0.460811 & 0.580052 & 0.686539 \\
 5/4 & 12/25 & 0.49 & 0.145687 & 0.517394 & 0.554024 \\
 3/2 & 19/50 & 0.48 & 0.313815 & 0.612838 & 0.668712 \\
 1.000001 & 2/5 & 0.49999999 & 0.0000008 & 0.5999999999 & 0.6000001274
 \end{array}
$$
The five checks in check.py use 180-bit complex ball arithmetic. They evaluate the displayed simple formula and verify that the chosen root has smaller real part than its companion. The last near-unit row has a strictly positive but very small spectral separation, below $6\times 10^{-15}$ in real exponent. The existence argument uses no lower bound on the achievable feature scale. These evaluations do not execute the much more expensive general enclosure in COMPUTABILITY.md.

# Realizing the sharp rate at prescribed illumination

This is the lower bound in [the exponent formula](PROOF.md). Static fields and fluxes are understood modulo constants and by their gradients. On the trace space we use the bilinear real-form pairing of that proof. Denote the quarter-turn in the plane by $J$.

## 1. Warm-up and spectral perturbations available in actual layouts

For $|z|\ne1$ one has $R>e^{-1}$ already by the alternating quadrants used in [Titov, #356](https://github.com/OpenRSI-Foundation/physics-commons/issues/356). To check, put $w=z^{-1/2}$ for $|z|>1$ and $w=z^{1/2}$ otherwise, using the principal root. For $u=r^\gamma h(\theta)$ transfer of $(h,a h'/\gamma)$ across one quadrant has matrix
$$
   \begin{pmatrix}
   \cos b & \sin b/a\\
   -a\sin b & \cos b
   \end{pmatrix},\qquad b=\pi\gamma/2 .
$$
With $\gamma=(4/\pi)\arctan w$ the two-quadrant product has determinant one and trace $2-(2+z+1/z)\sin^2 b=-2$. An eigenvector for $-1$ gives a periodic angular field. Here $0<\Re\gamma<1$ since $2\Re\arctan w=\arctan(2\Re w/(1-|w|^2))$. The finite-energy mode gives $b_n\ge e^{-n\Re\gamma}$. The unit-modulus case is treated in §4.

We use effective coefficients only to produce nearby binary cells. Here are sufficient approximation facts. Laminating two diagonal coefficients with a common system of axes and normal parallel to one axis gives the harmonic mean along the normal and the arithmetic mean across it. This follows directly from having a constant normal flux and constant tangential field for each imposed mean field. The same formula in the rotated basis holds after joint rotation.

To recall why a patch with this tensor may be used, take periodic layers in its interior with the indicated volume fractions and vanishing pitch, cutting them off at the patch boundary. Uniform coercivity after rotation gives weak compactness of the solution gradients and fluxes. Against either imposed mean basis field use the layer solution, with potential equal to the linear function plus a uniformly vanishing periodic correction, and divergence-free flux of known weak limit. On every interior test function the two mixed products of the solution and this layer solution agree by symmetry. They converge in distributions by integration by parts and strong local $L^2$ convergence of potentials, so the desired effective law holds a.e. in the patch. The unchanged media have their old law. Interfaces of area zero can be discarded. Every effective law retains rotated coercivity and uniform bounds, by testing the average field against the average flux in a period and using the energy estimate. In fact
$$
 \Re(e^{-i\alpha}\overline E\cdot Q)\ge c_0(|E|^2+|Q|^2),
         \qquad c_0=m/(1+M^2),
$$
passes through every stage by averaging, since the mean product is the product of the means and the two squared norms are convex. Nested laminations follow by successive limits and diagonal selection. In a cell repeated inward, the same layering inside the reference cell is repeated at each scale. The argument identifies limits on the interiors at every scale and a countable union of boundaries and the origin has area zero. Prescribed boundaries and weak flux balance pass in the variational formulation. These arguments also apply to any fixed smooth-domain Dirichlet problem or to an exterior problem with finite energy correction to a linear field, by weak compactness in the homogeneous energy space modulo constants.

In particular, for a cell with vacuum collars kept fixed at both seams, the corresponding operators $T$ converge **in norm**. Weak convergence for each input implies strong convergence at the output seam by interior harmonicity on its fixed collar. To see uniformity on the unit ball, split off a vacuum strip of length $d>0$ at the input. A trace with frequencies $|\ell|>L$ drives the remainder through the off-diagonal multiplier $-\operatorname{csch}(d|\ell|)$, since the seam equation adds a coercive inner load to the diagonal $\coth(d|\ell|)$. Its response is $O_d(e^{-dL})$. This also proves norm convergence when coefficients are changed by a vanishing amount in measure inside the cell, preserving collars. Binary approximations can therefore be returned to finite separated rational pieces as in §4 of the main proof.

For $|z|\ne1$ we have all the following directional derivatives in a vacuum patch. Laminate $z$ at fraction $t$ in vacuum normal to axis one. Dilute this tensor at fraction $s$ in vacuum normal to axis two. At $s=0$ the derivative in the coefficient is
$$
 H_t=\operatorname{diag}\left(
  \frac{t(z-1)}{z-t(z-1)},\ \frac{t(z-1)}{1+t(z-1)}
                               \right).
$$
The sums and differences of the diagonal entries are respectively
$$
       \frac{t(z-1)(z+1)}{z+t(1-t)(z-1)^2},\qquad
       \frac{t(2t-1)(z-1)^2}{z+t(1-t)(z-1)^2}.
$$
Since $(z-1)^2/z$ is nonreal, two distinct $t$ in $(0,1/2)$ suffice for each expression to span $\mathbb C$ over $\mathbb R$. Rotating by $0,\pi/2,\pi/4,3\pi/4$ therefore gives the whole real span of complex symmetric matrices. Only nonnegative fractions are used. A nonzero linear functional on this span cannot vanish on every individual derivative. On finitely many disjoint patches the fractions vary independently. Variational inverses depend analytically on the parameters close to zero by the Neumann series. The fractions can be taken strictly positive and arbitrarily small to use ordinary two-sided derivatives at interior points.

## 2. Removing multiplicities for $|z|\ne1$

Take a reference cell of length $N$ as in the main proof with some spectral modulus above $e^{-N}$. Write $D$ for the operator on this **entire** strip, $F$ for the static disk load at its input, and $T$ for the transfer of one period including the periodic tail. With $L=D_{11}+F$ one has
$$
       LT=-D_{10},\qquad F=D_{00}+D_{01}T,\qquad L^\top=L .
$$
Hence the pencil
$$
 P(\lambda)=D_{00}+D_{11}+\lambda D_{01}+\lambda^{-1}D_{10}
       =\lambda^{-1}(I-\lambda T^\top)L(\lambda I-T)                   \tag{2}
$$
has the same right nullvectors as $\lambda I-T$ for $0<|\lambda|<1$, since $\rho(T)<1$. This spectral-radius inequality also holds for the analytic small perturbations in §1 by upper semicontinuity. The left nullvectors $q$ for $P$ correspond bijectively to left eigenfunctionals $w$ of $T$ by
$$
       w(\cdot)=\lambda^{-1}[q,(I-\lambda T^\top)L\,\cdot].
$$
Take a right nullvector $p$. Let $u$ and $v$ be strip solutions with trace pairs $(p,\lambda p)$ and $(q,\lambda^{-1}q)$ respectively. Indeed $P(\lambda)^\top=P(\lambda^{-1})$. Their normal fluxes match for extension with the indicated multipliers, and traces modulo constants suffice since fields are used through gradients. Differentiating at fixed $\lambda$ gives
$$
  -w(\delta T\,p)=[q,\delta P(\lambda)p]
       =\int_{\rm cell}\nabla v\cdot(\delta a)\nabla u\,\frac{dx}{2\pi}.    \tag{3}
$$
The first identity follows from (2). The second is the stationary variation of the bilinear Dirichlet integral with the prescribed trace pairs. Terms involving the variation of either field vanish by the weak equations, including the constant-trace tests.

Neither $u$ nor $v$ is constant on the connected vacuum since each has a nonzero input trace modulo constants. Their gradients are real analytic there. For any nonzero pair the symmetric tensor $\nabla u\odot\nabla v$ is nonzero somewhere in the vacuum. Indeed two nonzero vectors always have nonzero symmetric product over $\mathbb C$, by multiplication of linear polynomials. By (3) a patch and a derivative in §1 detect that pair. **Finitely many disjoint patches suffice simultaneously** for all unit pairs of right and left eigenvectors at the given nonzero eigenvalue. To see this, first use point evaluations and compactness of the finite-dimensional unit spheres to choose finitely many tests so the maximum absolute response has positive minimum. Move their points slightly apart and then take small disjoint patch averages, preserving this property by uniform continuity. Choose patches away from fixed thin seam collars and a thinner open vacuum sector, by choosing those collars and that sector after the finite points.

Suppose an isolated eigenvalue of algebraic multiplicity $m_0>1$ cannot be split into at least two distinct eigenvalues by arbitrarily small positive changes in these patch parameters. Then in a positive open cube adjacent to zero there is just one eigenvalue in its isolating circle. A Riesz projection of rank $m_0$ varies analytically, and its restricted normalized trace of $T$ gives the eigenvalue differentiably. In every sufficiently small positive cube choose a point of maximal rank of $\lambda I-T$ on this subspace. The rank is constant on a neighborhood of that point, by a nonzero minor. A differentiable kernel frame exists there by finite-dimensional elimination. At the chosen point one can take unit right and left eigenvectors $p,w$ with $w(p)=0$. This follows either from geometric multiplicity at least two or from a Jordan chain when the geometric multiplicity is one. Extend $p$ differentiably. Differentiating the eigen-equation and applying $w$ gives $w(\partial_j T\,p)=0$ for every patch parameter $j$. Send the chosen points to zero along a subsequence. The vectors have convergent subsequences by convergence of both finite-rank spectral projections, and the derivatives of $T$ converge in norm. The result contradicts simultaneous detection.

Following a split, approximate again by actual binary cells of the stated type, preserving the number of separated clusters and the total multiplicity in each. Keep a fixed cutoff radius between $e^{-N}$ and the initial spectral radius, avoiding all spectral moduli. The spectrum above the cutoff is finite. One can repeat until all eigenvalues above it are simple, keeping the largest modulus arbitrarily close to its initial value. The total initial multiplicity above the cutoff bounds the number of required strict increases in the number of distinct eigenvalues.


## 3. Separating spectral moduli for $|z|\ne1$

No eigenmode in §2 can be holomorphic or antiholomorphic throughout the connected vacuum. For a disk bounded away from the other inclusions, center coordinates at its center. A holomorphic field in an exterior collar has Laurent coefficients proportional to $r^j$ at angular frequency $j$, $j\in\mathbb Z$. A regular harmonic field on the inside has powers $r^{|j|}$. Matching the conormal derivative would require $j=z|j|$ on every nonzero coefficient, impossible for $j\ne0$. For an antiholomorphic field the relation is $-j=z|j|$. This also applies to reciprocal modes. In particular $\nabla u\cdot\nabla u$ is nonzero on a dense open subset of the vacuum. Otherwise one of the two complex derivatives of the harmonic function would vanish identically by analyticity.

For each of two distinct simple eigenvalues $\lambda,\mu$ of equal modulus, normalize $w(p)=1$ and take the associated pair $u,v$ in (3). If all infinitesimal changes of $\log|\lambda|-\log|\mu|$ by the patch perturbations vanished, then
$$
       \lambda^{-1}\nabla u_\lambda\odot\nabla v_\lambda
          =\mu^{-1}\nabla u_\mu\odot\nabla v_\mu
$$
pointwise throughout the vacuum. Indeed the differential of $\log|\lambda|$ is $\Re(\delta\lambda/\lambda)$, and the real span in §1 tests both parts of each entry. Factoring the corresponding quadratic polynomial implies that $\nabla u_\mu$ is parallel to one of $\nabla u_\lambda,\nabla v_\lambda$ on an open set. The union of the two closed parallelism sets covers the open region where the factors are nonzero, so one has interior. Write $\nabla u_\mu=h\nabla U$ for the selected factor there. The curl and the divergence identities give $\det(\nabla h,\nabla U)=0$ and $\nabla h\cdot\nabla U=0$. Since $\nabla U\cdot\nabla U\ne0$ on a smaller open set, $h$ is a nonzero constant there. The gradient relation continues throughout the connected vacuum, and through both vacuum collars across a seam of the extended cell. Comparing gradients one period apart gives $\mu=\lambda$ or $\mu=\lambda^{-1}$, both excluded. In Cartesian coordinates both gradients acquire the same additional factor $e^N$ at inward scaling, which cancels.

Thus some positive perturbation separates the two moduli. Retain any previously established separations and approximate again by binary. Iterating over the finite set gives a simple strictly dominant mode. Every step permits arbitrarily small spectral changes, so the starting rate can be approached arbitrarily closely. No claim of a uniformly large gap is used.

On the extended vacuum sector the dominant gradient has at most isolated zeros. At least one of the two complex derivatives is a nonzero holomorphic or antiholomorphic function there. A closed subsector over one period, with both seams included, therefore has only finitely many zeros. Shrinking to avoid their angular directions gives uniform positive lower and finite upper bounds on this closed part of the period. Extension by periodic scaling preserves those bounds after the power has been divided out.

## 4. Unit modulus

This case is already sharp by [Damböck, #418](https://github.com/OpenRSI-Foundation/physics-commons/issues/418) and [#356](https://github.com/OpenRSI-Foundation/physics-commons/issues/356). Here is a separate verification for the periodic formula. Put $c=\cos\alpha$ and let $E(r)$ be the static gradient energy in radius $r$. After rotation the boundary flux identity, $|a|=1$, and the ordinary mean-zero Wirtinger inequality give
$$
 cE(r)=\Re\left(e^{-i\alpha}\int_{\partial B_r}
               (\bar u-\text{average of }\bar u)\,a u_r\,
                         \frac{dS}{2\pi}\right)
           \le rE'(r)/2 .
$$
For measurable coefficients the identity holds a.e. by radial cutoff testing, the constant term dropping by zero flux. Integration and the trace bound give $R\le e^{-c}$.

Use the equal-fraction circular layers of the earlier construction in the interior of a unit log strip. Their homogenized coefficients in the radial and angular directions are
$$
            a_r=e^{i\alpha}/c,\qquad a_\theta=e^{i\alpha}c .
$$
First leave vacuum collars of fixed small length $d$ on each side and repeat this cell. The tensor is realizable by concentric layers in log coordinates by the same flat lamination proof as in §1. Equivalently in those coordinates the scalar energy is exactly the flat energy. The effective operator is diagonal in Fourier modes. For angular order $j\ne0$, propagate the pair $(h,a_r h'/|j|)$ in $s$ by the matrix exponential on each constant layer, whose generator is
$$
               |j|\begin{pmatrix}0&1/a_r\\ a_\theta&0\end{pmatrix}.
$$
At $d=0$ the inward decaying multiplier is $e^{-c|j|}$, the growing one $e^{c|j|}$. Each fixed-order transfer eigenvalue therefore approaches $e^{-c|j|}$ as $d\downarrow0$, by continuity and the finite-energy condition. The multipliers of high orders are small uniformly in $d$. Indeed the proof of (2)–(3) of the main text can use strips of length $1/|j|$ in that single frequency with the same bounds after normalizing by $|j|$. Thus for small $d$ the leading two-dimensional cluster is isolated and tends to $e^{-c}$. The same reasoning or the flux-to-trace ratio of the decaying eigenvector gives convergence of the disk load on order one to $e^{i\alpha}$.

Use binary layer approximations preserving these collars, then insert a thin through sector and approximate in measure by the specified cells. For fixed $d$ the transfers converge in norm by §1. The cluster is still two-dimensional, counted with algebraic multiplicity. In the binary disk there is an antilinear map $\mathcal J$ of trace classes defined on the corresponding harmonic fields by
$$
                    \nabla(\mathcal J u)=J\overline{a\nabla u}.
$$
The right-hand side is curl-free. The potential solves the same equation because $a\bar a=1$. This map is bounded in the trace norm by the energy estimate, satisfies $\mathcal J^2=-I$, and commutes with transfer by periodicity. The cluster, enclosed by a circle centered on the real axis, is invariant. For one eigenvector $p$ its partner $\mathcal Jp$ is independent and has conjugate eigenvalue. This gives a basis even if the eigenvalue is real. In vacuum the two gradients are pointwise Hermitian orthogonal with the same length. Any nonzero combination has a magnitude equal to a positive constant times the first length. Thus no cancellation between their powers can occur, and the narrower sector argument in §3 applies. We obtain $R=e^{-c}>e^{-1}$.


## 5. Excitation by a fixed linear incident field

Take a nonzero complex linear harmonic field $h(x)=g\cdot x$ in the plane. Outside the unit disk start with vacuum. Solve for the static total field $U=h+\phi$ with $\phi$ of finite energy modulo constants. The variational equation for $\phi$ tests against all finite-energy functions, with source $-(a-I)g$ in the gradient pairing. By rotated coercivity this is well posed, including for the compactly supported changes below. Write $f$ for the trace of $U$ on the unit circle modulo constants.

In the unit-modulus case the rotationally invariant effective examples before binary approximation have disk load $F$ diagonal on order one with a multiplier approaching $e^{i\alpha}$ as $d\downarrow0$. Boundary matching to the exterior field gives $(I+F)f=2h|_{\partial B_1}$. This uses the exterior decaying Dirichlet-to-Neumann map $|D_\theta|$. Thus the leading cluster is excited. For fixed small $d$ this persists under close binary approximation by convergence of both the cluster projection and the static trace. The latter follows from weak convergence and harmonicity on the fixed collar.

For $|z|\ne1$ let $w$ be a nonzero left eigenfunctional for the simple dominant mode. If $w(f)=0$ introduce an exterior perturbation in $1<|x|<2$. The reciprocity field $V$ is given by
$$
       \int_{\mathbb R^2}\nabla V\cdot a\nabla\psi\,
                     \frac{dx}{2\pi} = w(\psi|_{\partial B_1})
$$
on the homogeneous energy space. This functional is bounded by the interior trace estimate, and is nonzero since all traces are attained. The gradient of $V$ cannot vanish throughout the exterior. Otherwise the trace is constant and the interior solution is constant too, a contradiction. The gradient of $U$ cannot vanish throughout the exterior either, by its behavior at infinity. Both gradients are analytic in this vacuum. The derivative of $w(f)$ in a patch is
$$
           -\int\nabla V\cdot(\delta a)\nabla U\,\frac{dx}{2\pi}.
$$
This is nonzero for some patch and direction by §1. A sufficiently small positive fraction followed by binary approximation therefore gives $w(f)\ne0$. The through sector at the tip and all transfer data of the periodic disk are unchanged. One may keep a vacuum collar around its boundary. Thus in both cases the spectral projection $\mathcal P$ onto the dominant cluster satisfies $\mathcal P f\ne0$ for an actual compact binary device in radius two.

## 6. Insertion into the wave problem

Choose a point in the available design disk where the conjugated incident magnetic field has nonzero gradient $g$. Such a point exists by analyticity and $k>0$. Use the layout of §5 for this $g$, placing a copy of scale $\delta>0$ at this point and repeating by the prescribed grating period. All changes lie inside the design region for small $\delta$. We recall the local Green-function argument in detail because an imposed near-field boundary value would give a different problem.

In the scaled coordinates $x$ put $u_\delta(x)=u_{\rm physical}(x_0+\delta x)$ for the conjugated magnetic field. Let $G$ be the corresponding conjugated quasi-periodic free Green function for $-\Delta-k^2$ with the prescribed radiation condition. It exists away from thresholds by taking the one-dimensional radiating Green function in each transverse Fourier mode. Explicitly before conjugation a mode at frequency $\kappa_m=\kappa+2\pi m/P$ has kernel $i e^{i\kappa_m X+i\beta_m|Y|}/(2P\beta_m)$, $\beta_m=\sqrt{k^2-\kappa_m^2}$ with nonnegative real and imaginary parts. This series defines a distribution solving the equation with the phased lattice of unit masses. The homogeneous outgoing solution without sources is zero, since at each frequency the outgoing solutions from the two sides cannot be matched in value and derivative when $\beta_m\ne0$. Near zero the difference from the conjugated free-space fundamental solution is smooth by interior elliptic regularity. The latter has logarithmic singularity $G_0(x)=-(2\pi)^{-1}\log|x|$ with a constant, then $O(|x|^2(1+|\log|x||))$ and corresponding differentiated bounds by the Bessel series. Consequently on $|x|\le4$
$$
 \left|\nabla_x^2\big(G(\delta x)-G_0(x)\big)\right|
      \le C\delta^2(1+|\log\delta|+|\log |x||)
$$
with cancellation of the identical singular distributions. The analogous first derivative difference has an additional $O(\delta)$ smooth term.

On the ball of radius two let $K_\delta$ be convolution with $\nabla_x^2 G(\delta x)$ after zero extension, differentiating the composition, and $K_0$ the corresponding static operator. The difference has $L^2$ operator norm $O(\delta^2(1+|\log\delta|))$ by the integrable kernel estimate. On this ball
$$
    X_\delta=\delta^{-1}\nabla_x u_\delta
         =g_\delta+K_\delta((a-1)X_\delta),
       \qquad g_\delta=\nabla u_{\rm inc}(x_0+\delta x).
$$
The static inverse of $I-K_0(a-1)$ on **all** vector inputs $b$ is bounded. Write the answer as $b+\nabla\phi$, solving for the global finite-energy correction with gradient-form source $-(a-1)b$ and coefficient $a$. Indeed the full-plane Hessian of $G_0$ is minus the gradient projection, and the variational equation gives precisely this formula. Conversely a homogeneous solution of the integral equation extends by that projection to a variational homogeneous solution and is zero. This proves invertibility for small $\delta$ by the norm perturbation and $X_\delta\to\nabla U$ in $L^2$ of the ball. The Green representation with one derivative reconstructs the radiating scattered field and is equivalent to the equation by the free uniqueness just noted. Its scaled local $L^2$ value is $O(\delta)$ by the integrability of the first-derivative kernel and boundedness of $X_\delta$. In particular $\|u_\delta\|_{L^2(B_2)}=O(1)$.

Set $y_j=\delta^{-1}u_\delta(e^{-jN},\cdot)$ modulo constants. The convergence of gradients gives $y_0\to f$ in $H$. Static comparison in each scaled disk as in §2 of the main proof gives
$$
       y_{j+1}=T y_j+r_j,\qquad
               \|r_j\|\le C\delta(1+j)e^{-2jN}.                    \tag{4}
$$
Indeed the scaled source for $\delta^{-1}u_\delta(e^{-jN}\cdot)$ is $-k^2\delta e^{-2jN}u_\delta(e^{-jN}\cdot)$ in the divergence equation, and the disk means cost at most $C(1+j)$. Constants may depend on the chosen device, which is fixed before taking $\delta$ small.

Write $\rho=\rho(T)>e^{-N}$ and $T_0$ for the restriction to the dominant cluster. This restriction is diagonalizable, all its multipliers have modulus $\rho$, and all remaining spectral moduli are strictly smaller. Consequently
$$
        y_j=T_0^j y_*+o(\rho^j),\quad
        y_*=\mathcal P y_0+\sum_{d\ge0}T_0^{-d-1}\mathcal P r_d
                 =\mathcal P f+o_{\delta\downarrow0}(1).
$$
The first estimate is for fixed sufficiently small $\delta$ and $j\to\infty$. It follows by summing the geometric remainder on the cluster and using the spectral radius formula on its complement. In particular $y_*\ne0$.

The error estimate also holds for the scaled gradients uniformly on a closed narrower vacuum sector over one period. To see this even at the seams, start the disk comparison one period earlier. On its interior containing the target closed annular subsector the gradient discrepancy from the leading static combination is $o(\rho^j)$ in $L^2$ by (4), the energy estimate and bounded trace extension. In the vacuum, differentiate the wave equation. The gradient discrepancy solves a Poisson equation with $L^2$ source bounded by $C\delta^2 e^{-2(j-1)N}$ times the scaled gradient norm there. Interior $H^2$ estimates and two-dimensional embedding give the required uniform estimate. Scaling back multiplies the normalized gradient by $e^{jN}$. The estimates in §§3–4 now give
$$
                    |E|\asymp r^{-t},\qquad
                         t=1+\log(\rho)/N .
$$
The leading magnitude after division by the power is periodic in log radius, allowing a fixed shift and scale. It has no zeros in the chosen sector. Integration against $r\,dr\,d\theta$ gives the three quartic regimes in the problem, with two-sided comparisons in the divergent case. No claim about other features or the integral outside the sector is required.


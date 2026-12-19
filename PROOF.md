# A sharp exponent formula for two lossy phases

19 December 2026 UTC. Research draft for [PC-3603](problem.json). The formula is variational and spectral, without an elementary closed form in general.

## 1. Statement and conventions

Take $\Im\chi>0$ and put $z=\overline{(1+\chi)^{-1}}$. The conjugation lets us use a coefficient in the upper half-plane by working with the conjugated magnetic field. The scalar field $u$ satisfies
$$
                  \operatorname{div}(a\nabla u)+k^2u=0,
              \qquad a\in\{1,z\},\qquad k>0 .
$$
The electric-field magnitude in vacuum is a fixed positive multiple of $|\nabla u|$. As in [Titov, #356](https://github.com/OpenRSI-Foundation/physics-commons/issues/356), take finite local energy, an available open design disk in the suspended geometry, fixed real Bloch parameter and period off diffraction thresholds, and fixed nonzero incoming propagating illumination. Arbitrarily fine structure is allowed. Use a leading algebraic power in the sense of two-sided bounds $|E|\asymp r^{-t}$ uniformly on a vacuum sector of nonzero opening. The layouts below have a leading coefficient bounded above and away from zero there, possibly periodic in $\log r$. We do not require the normalized magnitude to have a limit independent of $\log r$. As explained in the [independent audit](AUDIT_FOUNDATIONS.md), a limit along every ray would be strictly stronger and the periodic construction with vacuum seam collars cannot meet that stricter condition for a nontrivial power. The sharp result here concerns the uniform two-sided definition. The upper bound even covers a power detected by positive angular mass on each small annulus.

Here is a formula involving just static boundary problems and one scalar input $z$. Write $H=\dot H^{1/2}(\mathbb T;\mathbb C)$ modulo constants, $\mathbb T=\mathbb R/2\pi\mathbb Z$, with norm squared $\sum_{\ell\ne0}|\ell||f_\ell|^2$. Normalize planar energies by dividing by $2\pi$. The norm squared is then the Dirichlet energy of the harmonic extension to the unit disk. For any binary coefficient $a$ there, define
$$
     B_n(a)f=u_a(e^{-n},\cdot)\pmod{\text{constants}},
     \qquad
     \operatorname{div}(a\nabla u_a)=0,\qquad u_a|_{\partial B_1}=f .
$$
Use the finite-energy solution, unique modulo one constant. Put
$$
 b_n(z)=\sup_{a}\|B_n(a)\|_{H\to H}.
$$
For the second side of the formula take any integer $N\ge1$ and a cell in $e^{-N}<r<1$. The cell consists of finitely many disjoint closed disks and rectangles of phase $z$ strictly in this annulus, separated by vacuum, leaving open a radial sector from one circle to the other. Require at least one disk. Rational coordinates and radii suffice. Extend the cell inward by successive copies scaled by $e^{-N}$. Denote by $T$ the operator $B_N$ of this extended layout. Write $\rho(T)$ for its spectral radius.

**Theorem.** The sharp supremum at the prescribed susceptibility is
$$
 \boxed{\displaystyle
 t_*(\chi)=1+\log R(z),\qquad
 R(z)=\inf_{n\ge1} b_n(z)^{1/n}
     =\sup_{N,\ \mathrm{cells}}\rho(T)^{1/N}.}                       \tag{1}
$$
Here $e^{-1}<R(z)<1$. The right side uses only a countable family of specified cells, all independent of the illumination and frequency. The left side bounds completely arbitrary measurable layouts. The companion [realization proof](REALIZATION.md) shows how to approach the same endpoint at the fixed illumination. [Computable bounds](COMPUTABILITY.md) describes convergent enclosures using finite problems. No claim that the supremum is attained is needed. No optimization of the full-device Raman integral is asserted.

For $|1+\chi|=1$ the formula reduces to the known $1-\cos(\arg(1+\chi)/2)$ of [Damböck, #418](https://github.com/OpenRSI-Foundation/physics-commons/issues/418), using the ceiling of [#356](https://github.com/OpenRSI-Foundation/physics-commons/issues/356). In this case a two-dimensional symmetry of the dominant spectral subspace will replace a simple-eigenvalue perturbation argument. For general loss three additional results distinguish this formula from the earlier numerical brackets. [A strict ceiling](STRICT.md) proves that the upper exponent of #356 cannot even be approached at **any** lossy nonunit modulus. [A circular layer construction](SECTORS.md) gives explicit bounds with the stronger raywise limit, including local quartic divergence at nonunit moduli where the earlier checkerboard falls below threshold. For instance with $|1+\chi|=6/5$ and $\cos(\arg(1+\chi)/2)=2/5$, the old lower bound is about $0.14284$, while the new one exceeds $0.59840$. [A joint estimate](GAP.md) determines the order of the gap below the prior ceiling for both powers, uniformly up to modulus one and both loss-angle endpoints. The stronger raywise-limit supremum may still differ from (1). See [Chao, Hammond and Johnson, §4.3](https://arxiv.org/pdf/2502.09821#page=8) for the scaling question motivating this distinction.


## 2. Transfer estimates

Set $s=-\log r$. The static Dirichlet energy is unchanged on the cylinder $(0,\infty)\times\mathbb T$ with coordinates $(s,\theta)$. Let
$$
      \alpha=\arg(z)/2,\quad m=\min(1,|z|)\cos\alpha,
                     \qquad M=\max(1,|z|).
$$
After rotation by $e^{-i\alpha}$ the form has real part bounded below by $m$ times the energy, and its norm is bounded by $M$. These estimates will be used even for complex fields.

On a unit strip take any binary coefficient. Prescribe two traces $f,g\in H$, allowing independent constants at the two ends. Solve the static problem by testing with all functions whose traces are constant at each end. This determines the relative constant by zero total flux. Lax–Milgram applies modulo a common constant. Write $D$ for the resulting two-by-two Dirichlet-to-Neumann operator with outward conormals, identifying mean-zero $H^{-1/2}$ with $H$ via $|D_\theta|^{-1}$. Take transposes using the complex **bilinear** extension of the real trace inner product, denoted $[\, ,\, ]$. Green's identity gives $D^\top=D$. The least ordinary energy for the trace pair has, relative to these norms, eigenvalues $\tanh(|\ell|/2),\coth(|\ell|/2)$ on each positive frequency pair. In particular $D$ has uniform bounds
$$
 \Re\,e^{-i\alpha}\langle x,Dx\rangle\ge c\|x\|^2,\qquad
 \|D\|\le C,\quad x=(f,g),\quad c=m\tanh(1/2),\quad C=M^2\coth(1/2)/m.
$$
The second estimate follows by comparing the solution with the least-energy extension in the rotated inequality, then testing against the least-energy extension of arbitrary data. The same estimates hold on strips of integer length at least one.

Glue unit strips $j=0,1,\ldots$ using the trace sequence $x=(x_j)$, $x_0=f$. The interface system is
$$
 (Lx)_j=D^{j-1}_{10}x_{j-1}
     +(D^{j-1}_{11}+D^j_{00})x_j+D^j_{01}x_{j+1}=0,\qquad j\ge1. \tag{2}
$$
Hereafter $L$ on the unknowns $j\ge1$ omits the term involving $x_0$. It has norm at most $2C$ and rotated coercivity $2c$ on $\ell^2(H)$. A Neumann series in $I-\varepsilon e^{-i\alpha}L$, with $\varepsilon>0$ small depending just on $c,C$, has geometric norm decay. Each power has bandwidth at most its degree. Hence
$$
           \|(L^{-1})_{ij}\|\le C_1\eta^{|i-j|},
           \qquad \|x_j\|\le C_2\eta^j\|f\| \qquad (0<\eta<1).          \tag{3}
$$
The strip solutions glue upon successive choices of constants. Each relative mean difference is bounded by the square root of its strip energy, so the means converge. The field is the disk solution by finite energy, zero flux and the zero capacity of the origin. Conversely the disk solution has zero integrated flux on each cross section by testing with radial functions constant near the center, so gives (2). Thus $x_n=B_n(a)f$. Static evolution restarts at every circle. In particular $b_{p+q}\le b_p b_q$ and $b_n\ge e^{-n}$ by vacuum. This proves the infimum formula for the limit and $e^{-1}\le R<1$.

The wave equation has the same exponential ceiling. For the exact wave trace $y_j$ modulo constants, subtract in the zoomed disk at level $j$ the static solution with its own boundary value. The source in the unit disk has norm
$$
    k^2 e^{-2j}\|u(e^{-j}\cdot)\|_{L^2(B_1)}
                        \le C_u(1+j)e^{-2j}.
$$
Indeed each difference of neighboring disk averages is bounded by a constant times the full gradient norm by Poincaré and scaling. Consequently $y_{j+1}=A_j y_j+r_j$, with $A_j$ the actual static one-step operator of the remaining disk, and $\|r_j\|\le C'_u(1+j)e^{-2j}$ by coercivity and trace. Every product of length $d$ is bounded by $b_d$. For any $R<q<1$, $b_d\le C_q q^d$, so $\|y_j\|\le C''_u q^j$. The same comparison bounds the square root of the whole gradient energy in the disk by $O(q^j)$. A sector with the stipulated power gives a lower bound of order $e^{(t-1)j}$ in the unit strip there. Send $q\downarrow R$ to get $t\le1+\log R$.

## 3. Compactness needed for a periodic formula

There are two distinct compactness assertions. All constants below may depend on $z$.

* For the strip operators, the images of any fixed pair of traces form a precompact set as the material varies. Moreover the two off-diagonal blocks each range over a precompact set in **operator norm**.
* The traces of disk solutions with $\|f\|\le1$ on every section at integer depth at least one, over all layouts and all depths together, have compact closure $K$ in $H$.

Here are details including a proof of the small gain in integrability used in these assertions. On any fixed torus let $P$ be the $L^2$ projection onto periodic gradients. This projection is bounded on $L^4$ by the Riesz transform theorem, so its $L^p$ norm approaches one as $p\downarrow2$ by interpolation. For small $\delta>0$ multiplication by $I-\delta e^{-i\alpha}a$ contracts pointwise, since its norm is bounded by $(1-2\delta m+\delta^2 M^2)^{1/2}$. Thus solving $\operatorname{div}(a\nabla w)=\operatorname{div}h$ on the torus gives
$$
       \nabla w=P((I-\delta e^{-i\alpha}a)\nabla w+\delta e^{-i\alpha}h)
$$
and $\|\nabla w\|_p\le C\|h\|_p$ for fixed $p>2$ near two. This holds for the energy solution by uniqueness of the $L^2$ fixed point. For an interior estimate multiply the local solution minus a local mean by a smooth cutoff supported in a slightly larger slab. The extra flux from the differentiated cutoff times the field is bounded in $L^p$ by the two-dimensional Sobolev embedding. The remaining scalar error is $L^2$, of mean zero, hence the divergence of an $H^1$ field by the periodic Poisson equation. This proves a uniform interior $W^{1,p}$ estimate in terms of the local energy, modulo constants. It applies up to an end carrying a fixed smooth trace by subtracting the trace extended constantly in $s$, then reflecting the zero-trace solution oddly, the scalar coefficient evenly, and the resulting flux source with normal part even and tangential part odd. The extension of the field has a bounded local $L^2$ norm by zero trace. Unknown additive trace constants do not affect that argument.

The interior estimate and the compact inclusion $W^{1-1/p,p}(\mathbb T)\subset H^{1/2}(\mathbb T)$ prove the assertion on $K$. To control output fluxes observe that the divergence-free flux has a periodic stream potential on a collar because its total normal flux is zero. The end conormal is the signed tangential derivative of this potential's trace. Thus, at an end with fixed smooth input, even allowing arbitrary bounded opposite input, the identified conormals form a precompact family by the boundary estimate. Density and the uniform bounds on $D$ allow fixed rough input as well. For the off-diagonal blocks we may take zero input at the output end. Both the blocks and their transposes therefore have collectively precompact images of the unit ball. Orthogonal Fourier truncation in both slots approximates all of them uniformly, proving the operator norm assertion.


## 4. Closing long products

Complete the unit-strip alphabet by taking the closure of the operators $D$ in strong topology on the diagonal blocks and norm on the off-diagonals. This is a compact metric space by §3 and a diagonal subsequence on a countable dense family of traces. Use any bounded compatible metric augmented by the two off-diagonal norms of differences and
$$
   \sum_{i=0,1}\max_{u\in K}\|(D_{ii}-\widetilde D_{ii})u\|.
$$
This is still compatible by uniform boundedness. Call the resulting metric $d$.

Use the compact full two-sided shift, $S\omega=(\omega_{j+1})_j$, with metric
$$
           d_X(\omega,\omega')=\sum_{j\in\mathbb Z}\xi^{|j|}
                                d(\omega_j,\omega'_j),\qquad \eta<\xi<1 .
$$
The one-step operator $A(\omega)$ takes $f$ to $x_1$ using (2) on nonnegative indices. It extends in operator norm from actual strips to this shift and is Lipschitz. To see this, compare two actual solutions on a unit input, subtract the equations, and apply the first row of the second inverse. For strip zero the forcing involves the off-diagonal difference on $f$ and the diagonal difference on $x_1$. Every subsequent strip contributes differences on two members of $K$ of uniformly bounded norm. Hence
$$
       \|A(\omega)-A(\omega')\|
           \le C_3\sum_{j\ge0}\eta^j d(\omega_j,\omega'_j).
$$
Each resulting operator is compact by §3. By density and the restart property, the maximum norm of a product of length $n$ on the completed shift is still $b_n$.

For clarity the closing property used here holds even for this nondiscrete alphabet. Repeat coordinates $0,\ldots,n-1$ of $\omega$ to get $p$. For $0\le i\le n$,
$$
       d_X(S^i\omega,S^i p)
             \le \frac{\xi^i+\xi^{n-i}}{1-\xi}\,d_X(\omega,S^n\omega).
$$
Indeed telescope on the right towards the given block in steps of $n$. The link $d(\omega_j,\omega_{j+n})$ for $j\ge0$ occurs at weights $\xi^{j+hn-i}$ for integers $h\ge1$. For $j<0$ the weights are $\xi^{i-j+hn}$ for $h\ge0$.

There is an ergodic invariant probability attaining top Lyapunov exponent $\log R$. Here are details for possible zero products. Write $g_n$ for the log norm, allowing $-\infty$, and $C_4\ge0$ for an upper bound for $g_1$. Take empirical measures along maximizing length-$n$ strings and a weak limit. For each fixed $k$, partition the string into length-$k$ blocks starting in each of the $k$ residue classes and use subadditivity, bounding initial and final remainders by $kC_4$ each. Replace block values from above by $\max(g_k,-L)$ and include the last $k-1$ starts at cost at most $(k-1)L$. Division by $kn$ and passage to the limit yield
$$
           \log R\le k^{-1}\int\max(g_k,-L)\,d\mu .
$$
The limit measure is invariant. Send $L\to\infty$. Subadditive ergodic convergence, or its integral version followed by ergodic decomposition, gives exponent $\log R$ on almost every ergodic component since every exponent is at most $\log R$. For the latter argument the integral on the components of $k^{-1}\int g_k$ has limit $\log R$ and reverse Fatou applies using the bound $C_4$.

Compactness of the cocycle operators gives essential exponential rate $-\infty$ and $R\ge e^{-1}$ gives a finite top exponent. Thus the hypotheses of [Backes and Dragičević, Theorem 2.5](https://arxiv.org/pdf/1708.00487#page=5) hold on this separable Hilbert space (one may regard it as real). Periodic top exponents approximate $\log R$. On an orbit of period $N$ the top exponent is $N^{-1}\log\rho(T)$ by the spectral radius formula. Approximate the finitely many letters by actual strips, then approximate their union in measure by the specified rational cells. For the latter remove thin collars, a thin sector and a small open disk with its collar before filling the remaining material up to arbitrarily small measure error by separated rational rectangles, finally inserting a smaller material disk. Strong convergence of $D$ follows from the energy estimate for the solution difference bounded in gradient norm by $m^{-1}\|(a'-a)\nabla u\|_2$. The off-diagonal convergence is in norm by §3. Thus the products converge in norm. The spectral radius is continuous here because the operators are compact and every isolated nonzero eigenvalue persists with algebraic multiplicity in a sufficiently small surrounding circle. This proves the periodic formula for $R$, the opposite inequality following also from $\|T^k\|\le b_{kN}$.

No assumption concerning simple, real or excited eigenvalues has entered this part. These issues are addressed in [REALIZATION.md](REALIZATION.md).


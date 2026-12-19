# Possible angular coefficients of a strict power

A rigidity fact in the vacuum gives an additional check on the interpretation of the exponent. The following applies even if the material outside the sector is arbitrary. Use the vacuum equation $\Delta u+k^2u=0$ with $u$ of finite local $H^1$ norm, suppress the fixed factor between $|E|$ and $|\nabla u|$, and let $I$ be a connected open angular interval of length less than $2\pi$. Suppose $0<t<1$ and $r^t|\nabla u(r,\theta)|$ is locally uniformly bounded for $\theta\in I$ at small $r$. Assume that its pointwise limit exists and is strictly positive on some subset of $I$ with a limit point in $I$.

Then the limit exists locally uniformly on all of $I$. Its square must have the form
$$
              F(\theta)^2=2\sum_{j=1}^m A_j e^{-2\beta_j\theta},
          \qquad 1\le m\le2,\quad A_j>0,\quad \beta_j\in\mathbb R .
 \tag{1}
$$
In each harmonic tangent field the two complex derivatives, the second conjugated, form a vector
$$
      \big(\partial_z U,\overline{\partial_{\bar z}U}\big)^T
        =\sum_{j=1}^m z^{-t+i\beta_j} b_j ,
 \qquad b_j\in\mathbb C^2,\qquad b_i^*b_j=\delta_{ij}A_j .
 \tag{2}
$$
Here equal frequencies are combined. The frequencies and masses are independent of the blow-up sequence. If the limit is required to be one common constant throughout the sector then only $\beta_1=0$ is possible. In particular there can be no residual radial oscillation of any harmonic tangent gradient in that case.

**Proof.** For any $r_i\downarrow0$ consider the real Cartesian gradient vectors $V_i(z)=r_i^t(\nabla u)(r_i z)$ on compact subregions of the infinite sector, with complex components. They obey $(\Delta+r_i^2 k^2)V_i=0$ there, with uniform bounds, and are curl-free. Their divergence $-r_i^{1+t} k^2 u(r_i z)$ tends to zero locally in $L^2$ because its norm on any fixed compact region is at most $C r_i^t\|u\|_{L^2}$. Interior estimates give a subsequence converging smoothly on compacts to the gradient of a complex harmonic function $U$. For each test angle where the limit is given,
$$
               |\nabla U(R e^{i\theta})|=R^{-t} F(\theta),\qquad R>0 .
$$
With $G=(\partial_z U,\overline{\partial_{\bar z}U})^T$ and $w=\log z$ on this sector, the holomorphic vector $B(w)=e^{tw}G(e^w)$ therefore has squared length independent of $\Re w$ on all the specified angles, using $|\nabla U|^2=2|G|^2$. For any real $x_1,x_2$ the difference $|B(x_1+i\theta)|^2-|B(x_2+i\theta)|^2$ is real analytic in $\theta$. The limit-point hypothesis shows it vanishes everywhere.

For any real $a$, inner products $B(w)^*B(v)$ are invariant under simultaneous translation of both arguments by $a$. Indeed the difference is antiholomorphic in $w$, holomorphic in $v$, and zero on the diagonal. Differentiating its diagonal in $\bar w$ and $w$ gives the whole double Taylor series there. It follows that the prescription $B(w)\mapsto B(w+a)$ extends linearly to a well-defined unitary on the span of the vectors. These unitaries form a continuous group by testing a basis drawn from the vectors themselves. In dimension at most two one can simultaneously diagonalize the group. Each scalar diagonal entry is a continuous character $e^{i\beta a}$ for real $\beta$. In each joint eigenspace holomorphy now forces the vector function to be $e^{i\beta w}$ times a constant vector, since division by $e^{i\beta w}$ makes it constant on horizontal lines. This proves (2) and then (1).

Any two subsequences give the same real analytic function in (1) by agreement on the given angles. Ordered frequencies and masses are unique by the Vandermonde determinant of the derivatives of real exponentials. Every sequence admits such a subsequence, so the original normalized magnitudes converge uniformly on compact angular intervals. If the limiting function is constant, taking two derivatives of (1) forces every $\beta_j=0$.

As a consequence $\log F$ is convex, and strictly convex if two distinct frequencies occur. This is a necessary condition. It does not answer whether every sequence of nearly optimal two-sided examples can be replaced by examples with a limiting angular coefficient.

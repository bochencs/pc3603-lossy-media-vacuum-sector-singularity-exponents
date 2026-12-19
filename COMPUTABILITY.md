# Certified bounds with arbitrary target precision

We prove computability of the sharp [periodic formula](PROOF.md). This is a converging algorithm with no efficiency assertion. The input is a tolerance and a complex $z$, available to arbitrary precision with $\Im z>0$. Positive coercivity constants may be replaced by certified smaller positive rationals.

## 1. Compact upper bounds

Let $\mathcal A=\{e^{-1}<|x|<1\}$. For arbitrary measurable binary media and all inputs of $H$ norm at most one on the unit disk take the static solution $u$ and put
$$
       d_n=\sup\inf_{c\in\mathbb C}
                        \|u(e^{-n}\cdot)-c\|_{L^2(\mathcal A)}
$$
with area normalized by $2\pi$. Then
$$
              b_{n+1}\le (4M/m)d_n,\qquad
              d_n\le C b_n.                                         \tag{1}
$$
For the first inequality apply Caccioppoli on the zoomed disk with a radial cutoff equal to one on $|x|\le e^{-1}$ and linear to zero at one. The square root energy in the smaller disk is bounded by $2M/(m(1-e^{-1}))$ times the annular norm after subtracting any constant. It controls the interior trace norm. The second inequality follows from Poincaré and the energy estimate at level $n$. Thus upper semicomputability of each $d_n$ suffices, since $\inf_n ((4M/m)d_n)^{1/(n+1)}=R$.

## 2. Weak constraints at simultaneous contrasts

Use a countable dense sample $Y$ in the upper half-plane containing $z$ and closed under $y\mapsto1/\bar y$, for example all Gaussian rationals there and the two named values. Allow repetitions as separately indexed samples. Put $\theta_y=\arg(y)/2$, $m_y=\min(1,|y|)\cos\theta_y$, $M_y=\max(1,|y|)$ and $c_y=m_y/(1+M_y^2)$. Include the following pairs $(E,Q)$ on the unit disk.

* At the physical contrast take $E=\nabla u$, $Q=J\nabla w$ with $J$ the quarter-turn, $u,w\in H^1$ of disk mean zero, and the trace norm of $u$ at most one.
* At every $y$ include one pair per vector polynomial $h$ with complex rational coefficients. Require
$$
              E=h+\nabla v,\qquad e^{-i\theta_y} Q=h+J\nabla w ,
                    \qquad v\in H^1_0,\quad w\in H^1,\quad \int w=0 .       \tag{2}
$$
For an actual binary layout use the **same indicator** at every contrast and solve $Q=a_y E$ with $a_y=1$ or $y$. This is a coercive Dirichlet equation for $v$. The stream potential exists by simple connectivity.

For each sample, including the physical pair at $z$, impose a.e. constraints on all rational complex linear combinations within it and any two such combinations:
$$
\begin{split}
 P_y&=\Re(e^{-i\theta_y}\bar E\cdot Q)
                    \ge c_y(|E|^2+|Q|^2),\\
 |Q-E|^2&\le |y-1|^2 P_y/m_y,\\
 \Im(\bar E\cdot Q)&\ge0,\qquad \Im(\bar E\cdot Q/y)\le0,\\
                  E_i\cdot Q_j&=E_j\cdot Q_i .
\end{split}                                                          \tag{3}
$$
For explicitly paired $y'=1/\bar y$ impose
$$
        \det(\bar Q_y,Q_{y'})=\det(\bar E_y,E_{y'})                    \tag{4}
$$
for every choice of data. For all finite lists at any contrasts impose Hermitian positivity
$$
       \left[\frac{\bar E_i\cdot Q_j-\bar Q_i\cdot E_j}
                         {y_j-\bar y_i}\right]_{ij}\succeq0 .          \tag{5}
$$
Actual binary phases satisfy (3) directly. In (4) the two scalar conductivity factors multiply to one. In (5) the matrix vanishes in vacuum and is the Gram matrix of local fields in material.

Impose computable upper bounds on the $L^2$ norms of the unknowns large enough to include all actual solutions. For (2), testing against $v$ gives $\|\nabla v\|\le(1+M_y)\|h\|/m_y$, which bounds $E$, then $Q$, then $\nabla w$. For physical data use $\|\nabla u\|\le M/m$ and $\|Q\|\le M^2/m$. Function norms can use twice the gradient norms by the convex domain diameter bound for mean zero, and by zero extension into a square and integration along lines for zero trace.


## 3. Reading a local law from feasible fields

Remove a common null set for all countably many tests. At each remaining point and each $y$, the span of the pairs is the graph of a bounded operator on a subspace of $\mathbb C^2$, since (3) forces $E=0$ to imply $Q=0$. In fact the subspace is full. Work first with (2) at fixed $y$. Uniqueness for given $h$ follows from the integrated first inequality of (3) on differences, since the two correction fields in (2) are orthogonal. This proves linearity over the rational complex data. More explicitly, writing $Q'=e^{-i\theta_y}Q$,
$$
 \Re\langle h,E+Q'\rangle
     =\|h\|^2+\Re\langle E,Q'\rangle
     \ge\|h\|^2+c_y(\|E\|^2+\|Q'\|^2).
$$
This gives bounded extensions by density to complex $L^2$, and $h\mapsto E+Q'$ is coercive, hence onto. The countable image of the polynomial inputs is therefore dense. At almost every point it spans $\mathbb C^2$, by taking subsequences converging pointwise to each of the two constant basis fields. This gives the same conclusion for the $E$ span by the graph property.

Consequently $Q=A_y(x)E$ pointwise with a complex symmetric matrix measurable by choosing the first independent pair. This includes the physical field. Extending the tests to complex combinations by continuity shows that (5) gives the matrix Pick kernel
$$
             [(A_{y_j}-A_{y_i}^*)/(y_j-\bar y_i)]_{ij}\succeq0 .
$$
For two coincident sample indices the compression by each fixed real vector has a $2\times2$ determinant equal to minus the squared difference of their scalar values divided by $4(\Im y)^2$. Thus duplicate samples agree.

Pointwise, suppressing $x$, the matrices are the samples of an analytic matrix function $A(y)$ on the upper half-plane with $\Im A\succeq0$. For each real test vector, scalar Nevanlinna–Pick interpolation applied to finite subsets gives a scalar upper half-plane function, allowing real constants. Passing to a subsequence after mapping the range to the closed unit disk gives interpolation on all of $Y$ by normal families. A constant infinite limit is excluded by one fixed sample. Polarize the two basis vectors and their sum to get a symmetric analytic matrix. The remaining real tests agree by uniqueness on the dense set. Symmetry lets real tests detect the full imaginary part. The inequalities of (3) persist by continuity on the upper half-plane.

Near a compact interval of positive reals the norm is bounded by (3). Its two imaginary-part tests put every quadratic value in the sector between $1$ and $y$, so $\Im A=O(\Im y)$ there. Scalar Herglotz inversion for real compressions shows the representing measures vanish on the positive ray, giving analytic continuation and real values there. The real positive values are positive definite by (3), and the second bound there gives $A(1)=I$. Extend to the lower half-plane by reflection. For every paired argument (4) gives $\overline{A(y)}^{\,T}J A(1/\bar y)=J$. Thus on the slit plane
$$
                        A(1/y)=J A(y)^{-1}J^T .                      \tag{6}
$$
Invertibility follows from the coercivity test and its reflection.

## 4. Rational approximation with duality

We supply the realization argument, including the rational step of [Milton's laminate characterization, item 8](https://gwmilton.com/Milton-50mostsignificant.pdf#page=3). Write $k=(y-1)/(y+1)$ and
$$
                 B(k)=(A(y)-I)(A(y)+I)^{-1}.
$$
This is symmetric Herglotz by taking the imaginary part of $I-2(A+I)^{-1}$, analytic and real on $(-1,1)$, $B(0)=0$, $-I\prec B(k)\prec I$ there, and $B(-k)=-JB(k)J^T$. Its Herglotz representation is
$$
                 B(k)=\int_{[-1,1]}\frac{k}{1-ks}\,dM(s).
$$
Indeed the Herglotz measure is supported outside $(-1,1)$. Subtracting the value at zero and replacing its argument $t$ by $s=1/t$ transfers the measure with factor $1/t^2$, placing the linear part at zero. The finite measure $M$ is real symmetric positive semidefinite. Uniqueness gives $M(-S)=JM(S)J^T$. By monotone convergence $\int(1\pm s)^{-1}dM(s)\preceq I$, with no endpoint atoms.

First restrict the measure symmetrically away from the endpoints, then group the masses into small reflected intervals and place each at a representative point, preserving reflection. The two endpoint inequalities hold up to errors tending to zero, since on each restricted interval the kernels are continuous, and restriction only removes positive mass. Multiply by a factor tending to one from below to restore them. The resulting rational functions converge locally uniformly off the two real cuts. The inverse Cayley transform gives rational symmetric Herglotz functions $A_j(y)$ positive definite on $y>0$, normalized at one and satisfying (6). Indeed the strict bounds at $|k|<1$ follow from the endpoint inequalities, and one may enforce strict endpoint bounds by a further arbitrarily small shrinkage. In the upper half-plane an eigenvalue one of $B$ would make the corresponding scalar compression constant by the maximum principle, contradicting its value at zero.


## 5. Finite realization

We prove by induction that every rational $A$ just obtained is the effective tensor of a hierarchical laminate of $I$ and $yI$. The same holds throughout the class of rational symmetric Herglotz functions real positive definite on the positive ray, normalized at one and satisfying (6).

The rational Herglotz expansion has the form
$$
                 A(y)=C+yD+\sum_i\frac{y}{y+t_i}H_i                 \tag{7}
$$
with distinct $t_i>0$ and all coefficient matrices real positive semidefinite. The possible pole at zero is excluded by positivity to its right. This follows directly by grouping the simple negative-axis poles, and $C=A(0)$ is positive semidefinite. Define $d=\operatorname{rank}D+\sum_i\operatorname{rank}H_i$. At $d=0$ the answer is $I$. Otherwise (6) differentiated at one gives $A'(1)=JA'(1)J^T$, a positive scalar multiple of $I$ by (7). Hence $A'(x)\succ0$ throughout $x\ge0$, $C\prec I$, and $\Im A(y)\succ0$ in the upper half-plane.

Put $W=(I-A)^{-1}$. This is Herglotz, $W(0)\succeq I$, and
$$
                  W(1/y)=I-JW(y)J^T .
$$
If $W(0)\ne I$ choose a unit eigenvector $e$ of $W(0)-I$ with eigenvalue $b>0$, the unit normal $n=Je$, and $p=b/(1+b)$. Define
$$
             \widetilde W=(1-p)W+pnn^T,\qquad
             \widetilde A=I-\widetilde W^{-1}.                       \tag{8}
$$
At zero this replaces the positive eigenvalue $b$ of $W(0)-I$ by zero and scales the other eigenvalue by $1-p$. The duality relation persists since $nn^T+Jnn^TJ^T=I$. On $0<x<1$ the new $\widetilde W$ is strictly above $I$ by monotonicity, and by duality negative definite on $x>1$. At one it has a full-rank simple pole. It has positive definite imaginary part in the upper half-plane. Thus $\widetilde A$ again lies in our rational class. Conversely laminating $\widetilde A$ at fraction $1-p$ with vacuum at fraction $p$, normal $n$, gives $A$. In fact, if $E'$ is the mean field in the tensor layer, the field in vacuum is $E'+nn^T(\widetilde A-I)E'$ by normal flux and tangential field continuity. The mean field is $E=E'+pnn^T(\widetilde A-I)E'$, and the mean flux minus $E$ is $(1-p)(\widetilde A-I)E'$. These two identities are exactly (8).

Each update leaves the complexity at most $d$. To check, factor the matrices in (7) into real rectangular factors and use the normalization to write
$$
 A(y)-I=(y-1)V^T[I+(y-1)L]^{-1}V
$$
where $L$ is diagonal of size $d$ with entries $0$ for $D$ and $1/(1+t_i)$ for $H_i$. The Gram matrices of the corresponding row blocks of $V$ are $D$ and $t_i H_i/(1+t_i)^2$. By the rank-one resolvent identity (8) gives the same representation for $\widetilde A-I$ with
$$
 V\longmapsto V/\sqrt{1-p},\qquad
 L\longmapsto L-\frac{p}{1-p}Vnn^TV^T.
$$
Diagonalize the new real symmetric matrix. Each eigenspace contributes to at most one distinct pole or the linear part, with rank bounded by its dimension. Invisible terms do not increase $d$.

At most two such updates give a tensor $A_0$ with $A_0(0)=0$. Its derivative at zero is positive definite and (6) makes its linear term at infinity full rank. Now $A_1(y)=y A_0(1/y)$ has expansion (7) with the linear term absent and the same sum of ranks of finite pole masses, by direct substitution. Its complexity has dropped by two, and it retains (6) and normalization. Realize $A_1$ by induction, interchange the two phases in that laminate to obtain $A_0$ by homogeneity, and undo the updates by adding the vacuum layers. This proves the claim.

In particular almost everywhere the physical $A_z(x)$ belongs to the closure of the finite laminate tensors at contrast $z$. This compact set has a uniform rotated coercivity and norm bound, as follows from the inequality in [REALIZATION §1](REALIZATION.md) preserved by each lamination. Approximate the measurable matrix field in measure by finite pixel layouts with values in this set of laminate tensors. One may first quantize the bounded range using a finite net of attainable tensors and then approximate their measurable sets by unions of squares. At fixed boundary trace, the energy estimate with right side $(A_z-A_{\rm pixel})\nabla u$ gives strong convergence of gradients, and hence of potentials after mean adjustment. In each pixel realize the finite laminate by successive limits of binary layers as in REALIZATION §1. For arbitrary anisotropic layers the constant normal flux and common tangential field calculation in (8) gives the same periodic correctors, so the mixed-product proof there applies verbatim. Weak $H^1$ convergence suffices for strong $L^2$ convergence at fixed $n$. Consequently the supremum in (1) over all feasible fields is exactly $d_n$.


## 6. Effective finite tests for the upper side

Use weak $L^2$ balls for vectors and gradients, and strong $L^2$ compact sets for scalar potentials. These spaces have finite nets with known accuracies.

* For a weak ball use coefficients in an orthonormal basis of piecewise constants and successive dyadic refinements on square intersections with the unit disk. In a weighted product metric with weights $2^{-j}$ the tail cost is explicit. Each finite projection is a Euclidean ball and extends with zero tail. Pairing against a known $L^2$ test can be approximated uniformly by truncating that test.
* For a scalar with gradient bound $B$ the $L^2$ error of averages on squares of side $2^{-j}$ intersected with the disk is at most $2B\,2^{-j}$ by convexity and Poincaré. Use the compact image of a product of finite-dimensional balls under summation. The coarse means have the given norm bound, then successive differences at scale $j\ge1$ have norm at most $6B\,2^{-j}$. The tail is explicitly bounded. Cell areas and polynomial integrals are computable by subdivision. Discard zero-area cells by a rational squared-distance test.

Use the countable product of all these spaces, with metrics bounded by one and geometric weights. Impose the weak differential identities by integration against smooth compact tests, for instance smooth cutoffs times rational polynomials on a disk exhaustion. The zero boundary condition for $v$ is imposed by the derivative identity for its zero extension to a larger disk. Trace Fourier coefficients for $u$ follow by integration by parts against $r^{|j|}e^{ij\theta}/|j|$ for $j\ne0$. The trace norm uses every partial squared sum.

For (3)–(5) integrate against nonnegative smooth compact tests, e.g. squared real polynomials times squared cutoffs on an increasing exhaustion. Use rational vector compressions for positivity. Every signed mixed product is computably continuous on the differential constraints by integration by parts. For example
$$
       \int\phi\,\overline{\nabla v_i}\cdot Q_j
              =-\int\bar v_i(\nabla\phi\cdot Q_j+\phi\,\operatorname{div}Q_j).
$$
The divergence is prescribed smooth data. The determinants in (4) are treated the same way since one rotated gradient is divergence-free, after subtracting the known backgrounds. Use these integrated expressions as continuous tests on the whole product. The scalar potentials can be truncated in norm first with uniform error and then finitely many known tests applied to weak fields. Squared terms on the smaller side of (3) need only lower approximations. Use
$$
        \int\phi |X|^2
              =\sup_p\int\phi (2\Re(\bar p\cdot X)-|p|^2)
$$
for rational polynomial vectors $p$, imposing every such inequality. Thus feasibility is given by countably many computable continuous non-strict inequalities. The observable in $d_n$ is computably continuous since rescaling from disk $L^2$ to that fixed annulus costs at most $e^n$.

To certify a strict rational upper bound $a$ on $d_n$, add the constraint that the observable be at least $a$. Search for a finite initial list whose maximum violation has strictly positive minimum. Dovetail list lengths and precisions. Use finite nets with the preceding explicit truncations and elementary polynomial bounds on the remaining finite-dimensional balls. Whenever $a>d_n$ compactness guarantees a finite inconsistent list with a strictly positive minimum. Conversely every such certificate is valid.


## 7. Effective lower bounds

Enumerate the rational binary cells of the main proof with certified strict clearances, including a positive rational lower bound $d$ on the vacuum collars in log coordinates and an empty sub-sector. The associated transfer is computably compact in norm. For unit input on $|\ell|>L$ the trace at depth $d$ has norm at most $\operatorname{csch}((L+1)d)/\cos\alpha$ by the rotated interface equation of [REALIZATION §1](REALIZATION.md). The remaining disk costs at most $M/m$ by the energy estimate.

For each retained normalized Fourier input search over polynomial trials $U$ with the prescribed boundary value by adding $(1-|x|^2)$ times a polynomial to the harmonic extension, and over polynomial streams $V$. Compute
$$
                 m^{-1}\|a\nabla U-J\nabla V\|_{L^2(B_1)} .
$$
Integrate over finitely many scaled cells with an absolute tail estimate from supremum bounds on the polynomial gradients and area of the remaining disk. This quantity bounds the gradient error by testing against the zero-boundary potential difference, hence bounds the target trace error as well. Arbitrary accuracy is possible by density. For the zero-trace trial approximate first by smooth compact functions and divide by $1-|x|^2$ before polynomial approximation in $C^1$. The true divergence-free flux has an $H^1$ stream. A polynomial on the target circle is a finite Fourier sum. Use the square root of the sum of squared column errors plus the input tail to get a norm enclosure around a finite matrix extended by zero.

Certify $\rho(T)>b>0$ using a closed rectangle, including its interior, wholly outside $|\lambda|\le b$ on whose boundary the finite-matrix resolvent norm, including the zero complement, times the norm error is strictly below one and the matrix has a nonzero eigenvalue count inside. Use rational matrices after further outward rounding and rational rectangles, with finite resolvent estimates by subdivision and eigenvalue count by the argument principle. A straight-line homotopy preserves the Riesz rank. If the strict bound is true there is an isolated nonzero eigenvalue outside the disk and this search eventually succeeds. Dovetail over all cells and the upper tests of (1) over all $n$. Since the endpoints are equal, any positive width for $R$ and then $1+\log R$ is achieved after finitely many steps.


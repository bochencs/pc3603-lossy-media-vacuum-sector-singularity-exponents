# PC-3603 | Vacuum-sector singularity exponents for lossy media

19 December 2026 UTC. [Original problem](problem.json) · [24-page paper](PAPER.pdf) · [Validation](VALIDATION.md) · [Review of parts 1–3](AUDIT_FOUNDATIONS.md) · [Review of parts 4–5](AUDIT_PARTICLES.md)

## Result

For a leading algebraic power interpreted as $c_0r^{-t}\le |E|\le C_0r^{-t}$ on a fixed open sector, the proposed exact answer is
$$
 t_*=1+\log R,\qquad
 R=\inf_{n\ge1}b_n^{1/n}=\sup_{N,\;\mathrm{cells}}\rho(T)^{1/N}.
$$
The quantity $b_n$ measures the largest possible static transfer between circular traces $n$ logarithmic radii apart over arbitrary binary measurable media. The second side needs only rational finite cells periodically copied toward the center. The two forms admit converging certified upper and lower computations, with no claim on speed. This is a variational formula depending only on the susceptibility. The physical lower construction uses prescribed nonzero illumination, positive frequency off grating thresholds and arbitrarily fine features inside an open design disk.

1. [Transfer and periodic approximation](PROOF.md) use a compact operator whose coefficients are successive annuli. Periodic approximation of a maximal Lyapunov exponent shows that repeated finite cells are enough for the supremum.
2. [Realization](REALIZATION.md) separates multiple modes by effective layer perturbations, returns to ordinary binary layouts, and excites the resulting leading field at fixed illumination.
3. [Computability](COMPUTABILITY.md) gives a matching upper procedure from countably many simultaneous conductivity tests. A direct rank reduction realizes rational effective tensors by finite laminates.
4. [Strict ceiling](STRICT.md) shows that the earlier angular upper bound is **strict at every lossy nonunit modulus**, even with arbitrary arrangements and in the limit over all designs. Saturation would force the same angular profile to evolve at two different complex speeds.
5. [Leading coefficients and numerical bounds](SECTORS.md) gives a new family of scalar lower estimates even if the power is required to have an actual angular coefficient limit along every ray. At $|1+\chi|=6/5$ and $\cos(\arg(1+\chi)/2)=2/5$, for example, the checkerboard estimate was $0.14284157$. Now $0.598408<t_{\rm eq}\le t_*<0.623182$. Uniform two-sided powers and the stricter limit therefore both allow quartic divergence. Five nonunit examples cross the threshold $1/2$, checked with complex balls and independently with integers.
6. [Sharp gap estimate](GAP.md) shows that for both powers the gap below the prior angular ceiling has order $c\min\{\kappa-1,\sin^2\alpha\}$ uniformly on every interval $1<\kappa\le K$, $0<\alpha<\pi/2$. Here $\kappa=\sqrt{\max(|1+\chi|,|1+\chi|^{-1})}$, $\alpha=\arg(1+\chi)/2$ and $c=\cos\alpha$. The two suprema may nevertheless differ by a smaller amount or in their leading constants.

The distinction in part 5 matters. Repeating a finite cell leaves a bounded periodic factor in log radius in general. The full formula in parts 1–3 concerns two-sided scaling. Part 5 instead refines the layers toward the origin to get genuine limiting coefficients. Equality of the two suprema at nonunit modulus remains unresolved. No finite feature size, uniform spectral gap, device-wide Raman optimum or efficient numerical cost is asserted.

[A supplementary note](TANGENTS.md) proves that a true angular ratio limit, if positive on a set with an interior accumulation point and locally uniformly bounded before passage to the limit, must have square equal to a positive combination of at most two real exponentials in the angle. The note is separate from the 24-page paper.

## Prior work and public status

[Chao, Hammond and Johnson, §4.3](https://arxiv.org/pdf/2502.09821#page=8) ask for the susceptibility-dependent maximum scaling, including the possibility of composite geometries. The source uses proportionality notation without specifying a radial ratio limit. The answer therefore treats the two meanings separately.

[Denis Titov, #356](https://github.com/OpenRSI-Foundation/physics-commons/issues/356) supplied the general ceiling, checkerboard construction, and fixed illumination correction. [Jacob Damböck, #418](https://github.com/OpenRSI-Foundation/physics-commons/issues/418) settled the whole unit-modulus locus using an effective radial tip and an increasingly fine binary realization with a vacuum wedge. Both were marked B in the formal snapshot. On 19 December at 15:38 UTC the repository searches by both problem numbers and title terms found these same two contributions. Both discussions ended with an AI-checked acceptance. See the [decision for #356](https://github.com/OpenRSI-Foundation/physics-commons/issues/356#issuecomment-7528392583) and [decision for #418](https://github.com/OpenRSI-Foundation/physics-commons/issues/418#issuecomment-7566401049).

The argument uses [Backes and Dragičević's periodic approximation theorem](https://arxiv.org/pdf/1708.00487#page=5) and supplies its own version of [Milton's two-dimensional rational laminate construction](https://gwmilton.com/Milton-50mostsignificant.pdf#page=3). The older [real-conductivity checkerboard](https://arxiv.org/abs/cond-mat/0206434) and [Milton's earlier composite models](https://www.researchgate.net/publication/275652207_MODELLING_THE_PROPERTIES_OF_COMPOSITES_BY_LAMINATES_WITH_A_COMPLETE_APPENDIX) are precedents for special geometries.


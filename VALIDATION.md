# What was checked

The mathematics has a written proof and finite checks. No full formalization or independent expert review is claimed. The main compactness and realization arguments in the first three parts are subject to the [independent local review](AUDIT_FOUNDATIONS.md). The explicit rectangle separation in COMPUTABILITY §7 now requires the entire closed rectangle to avoid the forbidden disk. The review's strict-ratio obstruction explains why part 5 uses successively finer layers instead of periodic repetition.

* [check.py](check.py) and [CHECK.log](CHECK.log) verify the dilute tensor sums and differences, the reciprocal identity, the inverse lamination formula and the angular trace polynomial by exact symbolic algebra. They test 90 instances of the transfer pencil and 63 inverse lamination updates with rational matrices. Five rows of sector powers use 180-bit complex ball arithmetic via python-flint 0.9.0 and include the positive gap to the companion mode.
* [dyadic.py](dyadic.py) and [DYADIC.log](DYADIC.log) give an independent computation of all five table rows with integer endpoints on the $2^{-220}$ grid. Integer square roots enclose the positive real component of a complex square root and the imaginary part is then obtained by division. The argument is reduced before each arctangent expansion. The degree-221 polynomial at modulus below one half leaves a remainder below $2^{-220}$ by geometric summation. The reference for $\pi$ here is Machin's identity. The script asserts outward decimal bounds and spectral separation. It requires only Python's standard library.
* [Sectors.lean](Sectors.lean) and [LEAN.log](LEAN.log) check nine scalar identities and implications in Lean and Mathlib 4.35.0. The first local compilation needed one final commutativity rewrite in the phase swap identity. The current version passes with only the standard axioms listed. These lemmas concern parts of the angular inequality, equality cases, a phase exchange, decay factors and threshold comparisons.
* [The second review](AUDIT_PARTICLES.md) checks STRICT and SECTORS and develops the joint gap estimate now in GAP. Its [independent script](audit_particles.py) and [log](audit_particles.log) verify all five table rows by a different arcsine parameterization using 256-bit balls. A fresh rerun reproduced the log byte for byte. The proof of the joint rate was checked by following the weighted eigenspace expansion, the rank-one moment condition and the strip limit both at fixed contrast and at unit contrast.
* [PAPER.pdf](PAPER.pdf) combines the six proof modules. The local LaTeX source is [paper.tex](paper.tex). The final compiler log had no overfull box or error and each page was rendered. The calculation gives certified scalar expressions, and does not run the general unbounded enclosure hierarchy in part 3.

The [angular rigidity note](TANGENTS.md) is an additional analytical result. Its argument uses local compactness of the rescaled gradients, polarization of the holomorphic tangent pair and simultaneous diagonalization. It has no independent formal or numerical checks.

To repeat the finite tests in this directory with SymPy and python-flint installed, then use a Mathlib environment for Lean and a LaTeX installation for the manuscript, run

~~~sh
python3 check.py
python3 dyadic.py
python3 audit_particles.py
lake env lean Sectors.lean
python3 typeset.py
pdflatex -halt-on-error paper.tex
pdflatex -halt-on-error paper.tex
~~~



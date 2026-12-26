# Audit of the two-time calculation

26 December 2026

## Prior work and status

Haslegrave, Sidoravicius and Tournier proved the critical transition and gave the transform for the first arrival index. Haslegrave and Tournier gave the first arrival distance transform for renewal gaps. Section 1 starts from this input. The one-time nearest-neighbor kinetics in Droz, Rey, Frachebourg and Piasecki are another related observable. Searches for three-speed ballistic annihilation, aging, correlations, persistence, universality and renewal gaps did not identify a formula for the stated two-time limit. Catalog and issue searches also found no equivalent item. A differently worded prior result could still exist.

## Analytic checks

1. Endpoint conditioning uses a random initial velocity for the particle at zero. Both endpoint marks contribute. The index sum starts at one. Empty interior segments require one gap.
2. The first escaping particle has maximal speed. It separates its consumed prefix from the unexamined suffix on the same side. First exits at opposite ends use disjoint index intervals. This justifies the convolution despite dependence of collisions on gap lengths.
3. With two unequal observation times, survival still requires absence of an isolated right exit. An external right mover from the left cannot catch such an escaping particle. The lower event postpones outside influence until it is too late to reach the right endpoint.
4. At distance at most T all interior movers are gone by T conditional on both targets being present then. The arrival index for the right target is k+2, with k interior absorbers. The left waiting time is conditioned to exceed T. Subsequent increments are ordinary independent first-arrival times.
5. The joint transform of separation and absorber count uses marking of permanent particles. The marking argument for strict bounds uses the count only in pieces guaranteed free of internal movers by T. The weight assigned to a successful marking keeps their sum at most one per original configuration.
6. Atomless independent gaps exclude all simultaneous three-particle meetings. The transform limits use mean one with no higher gap moment. The comparison limits have densities, which excludes boundary atoms when adjoining the two known regions. The strict inequalities concern open intervals and positive continuous weights. No pointwise strict density assertion is needed.

## Numerical checks and limits

The rational polynomial enclosure and the 65-digit numerical quadrature agree for both comparison integrals. A first version of the independent quadrature used the wrong power of separation in the untruncated term. The discrepancy was caught before release. Inverting the Laplace power λ to the exponent 2α−1 gives a spatial power −2α. The corrected quadrature uses that exponent.

Two finite site sets and two exact collision algorithms agreed on 88,562 weighted interior velocity assignments. A further 196,830 endpoint tests compared direct survival to the two deterministic bounds and checked the short-distance rule where applicable. One interior world line was varied between two finite examples with no final isolated survivors. The later target survival changes. This is evidence against a finite reduction using only the final absorber count.

The checks do not verify an infinite limit automatically. Proof review is needed for Sections 1–9, including the marking normalization. Convergence inside the unresolved range and universality over gap laws remain open in this proposal.

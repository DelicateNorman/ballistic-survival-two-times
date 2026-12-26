# Two-time survival in ballistic annihilation

When a stationary particle in a critical gas survives to an early observation, what does that tell us about another one surviving to a later observation?

[Research note](proof.pdf) · [Paper source](proof.tex) · [World lines and bounds](survival.png) · [Audit](audit.md) · [Development record](log.md)

For time ratio v between one and two, Sections 1–7 give a proposed proof of the universal two-time scaling limit. For larger ratios, the unresolved range of scaled separations is (1,v−1). Sections 8–9 prove that both comparison predictions miss the true mass on every open subinterval there. Section 10 supplies a numerical benchmark for checking future work.

## Reproduction

Use Python 3.12.3, python-flint 0.9.0 and mpmath 1.3.0 as in the test run. From this directory run

    sh run.sh
    cat output.txt

The first command performs the checks. The second displays the saved reference. No network connection is needed.

- [bounds.py](bounds.py) uses exact polynomial integration and real ball constants to verify [bracket.json](bracket.json). The four base-ten integers encode the endpoints for the lower and upper comparison integrals, in that order. Divide by 10 to the power 25. Four single-unit inward changes must fail.
- [independent.py](independent.py) evaluates the same comparisons by high-precision quadrature after a different substitution.
- [finite.py](finite.py) checks the segment identities, boundary effects and preemption example with integer arithmetic. It compares adjacency-based event selection with a separate sorted list of all potential pair crossings.
- [output.txt](output.txt) records all expected results. The numeric enclosure applies to the two comparison integrals. It provides no numerical value for the actual limit in the missing interval.

## Figure and text

Regeneration was tested with NumPy 2.5.5, SciPy 1.18.1, Matplotlib 3.11.2 and TeX Live including newtx and the other packages listed in the source. From a scratch copy run

    python3 -B figure.py
    pdflatex -halt-on-error proof.tex && pdflatex -halt-on-error proof.tex

The illustrative trajectories in [figure.py](figure.py) use an exact finite example in Section 7. The density curves in the same figure use floating evaluations of analytic expressions.

## Credit and reuse

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST) contributed equally as proposers, 50% each, including supervision and computing resources. OpenAI Codex (gpt-6.3-astra high) assisted with research, derivations, checks, programming, graphics and writing.

Original text, data and figures are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code is licensed under [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).

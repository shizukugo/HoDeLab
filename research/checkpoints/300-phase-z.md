# 300 · Phase Z — rational classes versus effective representatives

**HEURISTIC — handoff.** Follow [299](299-phase-y.md). The manuscript remains in external-review status, unchanged. K3 mixed cycles and nonscalar correspondences remain outside scope. Next free checkpoint: **301**. Labels refer to the exact claims, not to publication or formal verification.

## Frontier table

**CITED — source register.** [Full table and obstruction column](../literature/z-frontier.md); theorem keys below refer to the linked Phase Z dossiers, including authors, titles and primary URLs. All varieties are smooth complex projective and coefficients rational unless specified.

| Status | Scope | Exact range and evidence |
|---|---|---|
| CITED | Lefschetz | Divisors in degree two; hard Lefschetz for degrees $k\le n$. Voisin, [*Hodge structures and the topology of algebraic varieties*, Thm 2.19, Cor. 2.13](https://cmsa.fas.harvard.edu/media/Voisin_HSTAVharvardrevision.pdf). |
| PROVED | All threefolds | All codimensions by [complementary-degree argument](../literature/z-classical.md). |
| CITED | Uniruled (including rationally connected) threefolds and smooth cubic fourfolds | Even integral degree four, [Voisin Thm 6.5; Mongardi–Ottem Thm 5.1](../literature/z-classical.md). |
| CITED | Abelian | Divisors on all powers in dimension $\le3$; Hazama's product hypotheses matter. Individual varieties through dimension five: all degrees. Weil fourfolds: all discriminants for the plane; split sixfolds: degree-six plane. [MZ (0.1), (3.2); Markman Thm 1.2 and Cor. 1.3](../literature/z-frontier.md). |
| CONDITIONAL | CM and Fermat | All degrees and finite products assuming the October CM Thm 1.1 and Fermat supply proposition. [Independent ranges and preprint qualifications](../literature/z-cm.md). |
| CITED | K3 and hyperkähler | K3 rational isometries; CM endomorphism field gives all self-powers. Restricted RM squares, algebraic Kuga–Satake cases and generalized Kummer preprint ranges: [Buskin 1.1, Varesco 2.2 and 2.3, Floccari 5.11, Wen–Wen 1.3](../literature/z-k3.md). |
| UNVERIFIED | Remaining cases in this search | No general conclusion for arbitrary sextic fourfolds, arbitrary nonsplit Weil sixfolds, unrestricted RM squares or universal Kuga–Satake algebraicity. [Exact examples and heuristic obstructions](../literature/z-frontier.md#what-these-results-do-not-supply). |

## Exceptional classes

**CONDITIONAL.** Under Theorem C's individual type-I hypotheses the mixed products have no exceptional quotient. At a matching CM fibre the degree-four dimension on $A^m\times F^n$ is $2m^3n$ for the threefold and matched elliptic type. Additional CM surface dependencies require separate tests. [Tower analysis](../notes/z-tower.md), §§1–5. **UNVERIFIED:** the endpoint geometry and any ordinary matched value of the discriminant-148 family.

**PROVED — separate example.** The [explicit pencil](../notes/z-exceptional.md) on $H:y^3=x^4-x$ gives a genus-four curve with Jacobian isogenous to $JH\times E$, $E:y^2=x^3+1$. The Hodge group is the graph of inverse norm to the Eisenstein torus. Two rational dimensions in degree four lie beyond divisors. This computation has not received the pilot's blind review. **CITED:** J. Laga–A. Shnidman, [*Vanishing criteria for Ceresa cycles*, Thm 4.8 and Cor. 4.9](https://arxiv.org/html/2406.03891v2#S4.SS4), give algebraicity on the product. This is a test of representatives, not a new fourfold case.

## Decision and pilot

**HEURISTIC — one proposal, rank 1.** [Bounded Picard determinant representative](../proposals/z-picard.md). Seek an effective integral surface on this product with general fibre class $3\theta^2/2$ and mixed square six, or exclude it. This asks more than rational algebraicity. No second target selected: the nearby rational test is already known, whereas no comparably concrete route to the larger nonsplit problem was identified. No K3 proposal.

**PROVED — pilot, informal.** [Low fibre coefficients](../proofs/z-low-fibre.md): on any simple principally polarized complex threefold times an elliptic curve, effective integral surface cycles with general fibre class $m\theta^2/2$, $m=1,2$, have zero mixed $H^3\otimes H^1$ component. The proof uses an integral polarized reflection, both Torelli signs, and trace after splitting components. The [single blind review](../reviews/z-low-fibre.md) verified the statement and found one erroneous preliminary sentence. **Marked correction:** a vertical prime surface is a surface in a three-dimensional fibre, with class in $H^2\otimes H^2$, not a multiple of that fibre. The reviewed correction is in §1. The lower bound excludes neither coefficient three nor a higher minimum.

## Unverified / pending

**UNVERIFIED.** The exact minimum, existence with this integral normalization, and novelty of the lower bound remain unconfirmed. No use of the unreviewed degree-36 construction as an upper bound for square six. No general algebraicity claim inferred from a numerical test or from a withdrawn preprint.

## Next objective

**HEURISTIC — questions for specialists before further work.**

1. Does the twice-minimal curve literature already imply mixed vanishing for arbitrary effective families, including the translation and trace step after finite base change?
2. Is the explicit order-nine pencil's normalized pair model known, and is there a simpler geometric description of its six marks? Can the independent discriminant-148 endpoint identification be checked?
3. Can a Schoen-type surface be descended or modified to attain mixed square six while retaining scalar fibre coefficient three? Is there a congruence obstruction for effective representatives even when the rational plane is algebraic?
4. For CM surface triples, is there a source avoiding both the pairwise reduction and the recent general CM theorem? Which of the recent preprints in the source register have independent proof checks?

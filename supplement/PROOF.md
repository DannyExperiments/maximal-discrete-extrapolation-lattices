# Cubic and quartic extrapolation polynomials

## Statement and scope

Fenner, Green and Homer, *Fixed-Parameter Extrapolation and Aperiodic Order*,
[version of record, p. 62, Open Question 11.8](https://link.springer.com/content/pdf/10.1007/s00454-025-00816-4.pdf#page=62), ask:

> How many polynomials of degree 3 are there in Q[x]? What are they?

Here Q[x] is the closure of 0 and 1 under (p,q) ↦ (1−x)p+xq, not the rational polynomial ring.
There are exactly **144** members of degree 3. The complete list is in
`degree-3.csv`; `degree-4.csv` gives all **6,714** members of degree 4.
The maximal minimal realization depths for degrees 3 and 4 are **46** and
**5,284**. At each maximum there are exactly four extremizers, one orbit under
input reflection and output complement. This is a proof by exhaustive exact
enumeration, with standalone Python replay. Open Question 11.8 is not an
indexed question in the pinned catalog. This packet does not change the tally
or replace Q3971's original packet.

## Exhausting all candidates

By Theorem 3.6 of the source, a nonconstant integer polynomial belongs to
Q[x] precisely when 0 < p(x) < 1 for 0 < x < 1. Continuity and integer
coefficients give p(0),p(1) ∈ {0,1}. It suffices to enumerate p(0)=0
because p ↦ 1−p is an involution exchanging endpoint values at zero.

For degree m, put y_i=m^m p(i/m). For 0<i<m, the reduced denominator of i/m
is m/gcd(i,m), so y_i must be a multiple of gcd(i,m)^m strictly between
0 and m^m. The endpoints y_0=0 and y_m ∈ {0,m^m} complete a finite grid.
Lagrange interpolation gives exactly one rational polynomial per grid tuple:

    p(x) = (1/m^m) sum_{i=0}^m y_i product_{j != i} (m x - j)/(i-j).

Keep integral coefficients only and require degree exactly m. This discards
nothing in Q[x], and polynomials from distinct tuples cannot coincide.
Including complements gives 212 candidate cubics and 13,392 candidate
quartics. The script uses the interpolation formula directly, with a common
integer denominator for all weights.

## Exact membership and lists

Test both h=p and h=1−p. Strip all factors x and (x−1), which do not affect
interior roots. Sturm's theorem says the difference of endpoint sign
variations of the stripped polynomial's signed remainder sequence equals
the number of its distinct roots in (0,1); zero entries in a sign list are
ignored. The exact rational implementation also counts repeated roots as
one. An unstripped positive value at 1/2 together with zero interior roots
is equivalent to strict interior positivity. This handles boundary roots
without accepting a tangency to 0 or 1 in the interior.

| Degree | (0,0) | (0,1) | (1,0) | (1,1) | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3 | 30 | 42 | 42 | 30 | 144 |
| 4 | 1935 | 1422 | 1422 | 1935 | 6714 |

For a compact cubic list, write p=ax³+bx²+cx+d with e=p(1) and
b=e−d−a−c. Start with d=0. For e=0 take the following pairs
(a : allowed c) and their input reflections:

    1:1,2,3,4   2:2,3,4   3:3,4,5   4:4,5   5:5,6   6:6

For e=1 take exactly these pairs:

    −2:0   −1:0,1   1:0,1,2,3   2:1,2,3   3:1,2,3,4   4:2,3,4
    5:2,3,4,5   6:3,4,5   7:3,4,5,6   8:4,5,6   9:5,6
    10:5,6,7   11:6,7   12:7   13:7,8   14:8

Take output complements of all 72 polynomials with d=0 to get the 72 with
d=1. The CSV lists the coefficient tuples in ascending degree.

## Least and maximal depth

For p(x)=sum_i a_i x^i and n≥m, its degree-n normalized Bernstein
coefficient at index k is b_k=sum_i a_i binom(k,i)/binom(n,i).
The identity follows by multiplying x^i by (x+(1−x))^(n−i) and collecting
like terms. The unnormalized coefficient binom(n,k)b_k is an integer,
as the same expansion expresses it as sum_i a_i binom(n−i,k−i).
Thus 0≤b_k≤1 exactly means one can choose that many depth-n binary
words of weight k to output 1, with the other words outputting 0.
Conversely any depth-n binary realization, padding shallow leaves if
needed, gives such integer counts. These are equivalent definitions of
feasibility at n. Feasibility persists at n+1 by adding an ignored flip.

The script tests every accepted cubic at depth 3 and every accepted
quartic at 256. Of the latter, 6,564 already pass. For each remaining
polynomial (94 cubics and 150 quartics), exact coefficient tests at N and
N−1 with N=46 and N=5284 respectively certify the upper bounds, lower
bounds, and complete extremizers. Specifically the only failures at N−1
are the four distinct reflections/complements of the representatives
1−8x+20x²−13x³ and −43x⁴+81x³−47x²+9x, respectively.

## Related Question 11.9: alternative proof, not a novelty claim

For h=p and h=1−p, write h=x^u(1−x)^v g, where g>0 on [0,1].
Homogenize g as (X+Y)^deg(g) g(X/(X+Y)), positive on the closed simplex
X+Y=1, X,Y≥0. By [Pólya's theorem, as stated by Powers–Reznick](https://reznick.web.illinois.edu/11200.pdf),
a sufficiently high power of X+Y makes all its coefficients positive.
Restoring X^uY^v and elevating both forms to a common degree n yields
two nonnegative coefficient lists summing to the coefficients of
(X+Y)^n. Integrality follows from the same homogenization of the original
integer polynomials. The binary-word construction above gives p∈Q[x].
The converse holds by induction under the binary operation (or from the
binary-word realization); nonconstant functions have at least one terminal
word of each output, both having positive probability for x∈(0,1).
Constants 0 and 1 are immediate.

## Priority and verification limits

- [Johan Wästlund, *Functions arising by coin flipping*, §4](https://www.math.chalmers.se/~wastlund/coinFlip.pdf#page=17) already gives the equivalent class characterization and the cubic witness of depth 46 (Example 4.4). The characterization is not a contribution of this packet.
- [Peter Occil's supplementary notes, “How Many Coin Flips Are Needed to Simulate a Polynomial?”](https://peteroupc.github.io/bernsupp.html), version dated 2026-11-28, explicitly report an exhaustive cubic upper bound of 46, and give the quartic example at depth 5,284. Neither example nor the cubic maximum value is claimed new. The note's example is not asserted there to be a quartic upper bound.
- Potential additions: the exhaustive coefficient lists/counts, the quartic upper bound, and the complete extremizer orbits. The scoped search found no matching published enumeration or quartic upper bound. This does not certify priority.
- Checked the Springer version of record; scoped searches did not identify
  a later source revision. The results here are finite, machine-replayed
  exact arithmetic, not Lean or peer review.

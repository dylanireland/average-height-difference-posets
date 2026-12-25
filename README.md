# The bound 1/e for pairs of equal average height in a partial order persists for height differences up to 0.495

By Dylan Ireland, December 2026. Not peer reviewed. Corrections are welcome: please open an issue.

The paper is on Hexagon: [hexagon:2612.07614](https://hexagonmath.org/2612.07614).

Put a list of tasks into a random order that obeys some rules. If the rules leave the order of two tasks open and both
have the same average position, then each of them comes first with a chance of more than 1/e, which is about 36.8
percent. The paper in this repository, [paper.tex](paper.tex), shows that this bound stays true, and stays the best
possible one, as long as the two average positions differ by at most 0.495. It is false as soon as they may differ by
more than 1/2. This answers a part of a question that Graham Brightwell asked in 1999 [1].

## The question

Take a list of tasks and some rules of the form "a has to be done before b". Mathematicians call such a set of
rules a partial order, and an order of the tasks that obeys all rules a linear extension. Choose one of these
orders at random, all with the same chance. Then every task has an average position.

With three tasks x, y, z and the single rule "z before y" there are three allowed orders.

| Allowed order | Position of x | Position of y |
| --- | --- | --- |
| x z y | 1 | 3 |
| z x y | 2 | 3 |
| z y x | 3 | 2 |
| average | 2 | 8/3 |

The average position of y is 2/3 larger than that of x, and y comes before x in one of the three orders.

Now fix a number h. Let x and y be two tasks whose order is not decided by the rules, and let the average position of
y be at most h larger than that of x. How small can the share of the orders be in which y comes before x? The best
lower bound for this share is called G(h). The example shows that G(2/3) is at most 1/3, and it is known that
G(2/3) = 1/3.

## The answer for small h

The exact values of G(h) were known for h = 0, where G(0) = 1/e, and for h from about 0.527 to 1.4. The paper proves:

- G(h) = 1/e for all h from 0 to 0.495.
- G(h) is smaller than 1/e for all h larger than 1/2.

One might expect that the bound becomes weaker as soon as the two average positions may differ at all, but this is not
so. Where between 0.495 and 1/2 it begins to become weaker is open.

Two lists of tasks show that the bound cannot be better than 1/e. In each list the order is fixed, and there are no
rules between the lists. Let x be the first task of a list with a tasks, and let y be task number m of a list with
m(a+1)-1 tasks. Then x and y have the same average position.

| a | tasks in the second list | m | share of the orders with y before x |
| --- | --- | --- | --- |
| 3 | 7 | 2 | 0.46667 |
| 20 | 104 | 5 | 0.40845 |
| 100 | 1009 | 10 | 0.38711 |
| 1000 | 30029 | 30 | 0.37410 |
| 10000 | 1000099 | 100 | 0.36973 |

The shares come as close to 1/e = 0.36787... as one likes. If the second list is a little shorter, the average
position of y becomes a little larger than that of x. With 799 and 23579 tasks and m = 30 the difference is 0.54279, and
the share is 0.36775, which is less than 1/e.

## The idea of the proof

For a random allowed order let D be the position of y minus the position of x. Kahn and Saks [2] proved in 1984 that
the chances of D = 1, 2, 3, ... and of D = -1, -2, -3, ... obey certain inequalities. If y comes before x with a chance
of at most 1/e, then these inequalities force the average of D to be large.

How large depends on one more number, which is called t in the paper. For every t there are infinitely many lower
bounds. Each one is good in a certain range of t, and the weakest places are those where two neighboring bounds agree.
There the bound is a value of one of two explicit functions. A calculation by hand shows that both functions are never
smaller than 0.495.

Henriksson [5] used the same bounds in December 2026 for chances up to 0.36486. Then only finitely many of the weakest places
matter. For 1/e = 0.36787... all of them do.

## Check it

    python3 verify.py

This needs Python 3.8 or later and no other packages, and it takes about 20 seconds on a desktop computer. The last line
has to be CONFIRMED. The program goes through all partial orders with 2 to 6 elements, writes down all allowed orders,
and tests the inequalities and the theorem for all pairs with fractions, without rounding. Then it computes the numbers
in the proof, and at the end it tests the lists of tasks from the paper.

    python3 second_check.py

This takes about one second. It shares no code with the first program, uses random partial orders with 7 and 8 elements,
and builds the extreme cases of the proof step by step. Both programs run on GitHub after every change.

That the theorem holds for all partial orders rests on the proof, not on the programs. The proof does not use a
computer.

## Earlier work

- The question, and the values of G(h) for h from 2/3 to 7/5, are in Brightwell's survey [1]. The method for these
  values and G(1) = 3/11 come from Kahn and Saks [2].
- That G(0) is at least 1/e follows from a theorem of Gruenbaum and Hammer on planes through the center of mass of a
  solid. Kahn and Linial [3] noticed this.
- For planes that pass near the center of mass D. Bertsimas and S. Vempala [6] have a general bound that is a little smaller
  than 1/e. It becomes smaller at once when the distance grows, so it does not give the theorem of the paper.
- That G(0) is not larger than 1/e follows from an example of Aires and Kahn [4].
- Henriksson [5] found the values of G(h) for h from about 0.527 to 2/3. The two families of lower bounds and the way to
  use them between their crossing points are taken from there.

How the work was made is stated in the Acknowledgments of the paper.

1. G. Brightwell, [Balanced pairs in partial orders](https://doi.org/10.1016/S0012-365X(98)00311-2), *Discrete
   Mathematics* 201 (1999), 25-52.
2. J. Kahn and M. Saks, [Balancing poset extensions](https://doi.org/10.1007/BF00565647), *Order* 1 (1984), 113-126.
3. J. Kahn and N. Linial, [Balancing extensions via Brunn-Minkowski](https://doi.org/10.1007/BF01275670),
   *Combinatorica* 11 (1991), 363-368.
4. M. Aires and J. Kahn, [Balancing extensions in posets of large width](https://arxiv.org/abs/2509.11549), preprint,
   2025.
5. A. Henriksson, [Ordinal sums and the equality case of the 1/3-2/3 conjecture](https://hexagonmath.org/abs/2612.05828v1),
   preprint, 2026.
6. D. Bertsimas and S. Vempala, [Solving convex programs by random walks](https://doi.org/10.1145/1008731.1008733),
   *Journal of the ACM* 51 (2004), 540-556, Theorem 3.

The paper has the full list of references.

## License and citation

Programs: MIT License. Paper and text: CC BY 4.0. See [LICENSE](LICENSE) and [LICENSE-TEXT.md](LICENSE-TEXT.md). To cite
this work, use [CITATION.cff](CITATION.cff) or the "Cite this repository" button on GitHub.

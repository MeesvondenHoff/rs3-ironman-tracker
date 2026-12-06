# Crystal Shield (perk)/Proof of the simplification

Bron: https://runescape.wiki/w/Crystal_Shield_(perk)/Proof_of_the_simplification (runescape.wiki, CC BY-NC-SA 3.0) · revisie 36430166 · 2024-06-05
Categorieën: Mathematical templates

Regarding Crystal Shield

We start from the main equation:

<math>
r_{avg} = 
    \frac{
            \sum\limits_{n=0}^{\infty}
                \left(1-p\right)^{n}p
                \left[
                    \sum\limits_{i=1}^{n}
                        d^{(0)}_{i,n}
                    +
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil}
                        \left(d^{(1)}_{i,n} - \left\lfloor{.05 \times R \times d^{(1)}_{i,n}}\right\rfloor\right)
                    +
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{cd}-t_{abs}}{t_{AS}}}\right\rceil}
                        d^{(2)}_{i,n} 
                \right]
        }{
            \sum\limits_{n=0}^{\infty}
                \left(1-p\right)^{n}p
                \left[
                    \sum\limits_{i=1}^{n}
                        d^{(0)}_{i,n}
                    +
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil}
                        d^{(1)}_{i,n}
                    +
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{cd}-t_{abs}}{t_{AS}}}\right\rceil}
                        d^{(2)}_{i,n}
                \right]
        }
</math>

The second summation within the brackets in the numerator can be split up.

<math>
r_{avg} = 
    \frac{
            \sum\limits_{n=0}^{\infty}
                \left(1-p\right)^{n}p
                \left[
                    \sum\limits_{i=1}^{n}
                        d^{(0)}_{i,n}
                    +
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil}
                        d^{(1)}_{i,n}
                    -
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil}
                        \left\lfloor{.05 \times R \times d^{(1)}_{i,n}}\right\rfloor
                    +
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{cd}-t_{abs}}{t_{AS}}}\right\rceil}
                        d^{(2)}_{i,n}
                \right]
        }{
            \sum\limits_{n=0}^{\infty}
                \left(1-p\right)^{n}p
                \left[
                    \sum\limits_{i=1}^{n}
                        d^{(0)}_{i,n}
                    +
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil}
                        d^{(1)}_{i,n}
                    +
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{cd}-t_{abs}}{t_{AS}}}\right\rceil}
                        d^{(2)}_{i,n}
                \right]
        }
</math>

Split up the damage reduction component.

<math>
r_{avg} = 
    \frac{
            \sum\limits_{n=0}^{\infty}
                \left(1-p\right)^{n}p
                \left[
                    \sum\limits_{i=1}^{n}
                        d^{(0)}_{i,n}
                    +
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil}
                        d^{(1)}_{i,n}
                    +
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{cd}-t_{abs}}{t_{AS}}}\right\rceil}
                        d^{(2)}_{i,n}
                \right]
            -
            \sum\limits_{n=0}^{\infty}
                \left(1-p\right)^{n}p
                \left[
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil}
                        \left\lfloor{.05 \times R \times d^{(1)}_{i,n}}\right\rfloor
                \right]
        }{
            \sum\limits_{n=0}^{\infty}
                \left(1-p\right)^{n}p
                \left[
                    \sum\limits_{i=1}^{n}
                        d^{(0)}_{i,n}
                    +
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil}
                        d^{(1)}_{i,n}
                    +
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{cd}-t_{abs}}{t_{AS}}}\right\rceil}
                        d^{(2)}_{i,n}
                \right]
        }
</math>

The first term of the numerator is equal to the denominator.

<math>
r_{avg} = 
    1 -
    \frac{
            \sum\limits_{n=0}^{\infty}
                \left(1-p\right)^{n}p
                \left[
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil}
                        \left\lfloor{.05 \times R \times d^{(1)}_{i,n}}\right\rfloor
                \right]
        }{
            \sum\limits_{n=0}^{\infty}
                \left(1-p\right)^{n}p
                \left[
                    \sum\limits_{i=1}^{n}
                        d^{(0)}_{i,n}
                    +
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil}
                        d^{(1)}_{i,n}
                    +
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{cd}-t_{abs}}{t_{AS}}}\right\rceil}
                        d^{(2)}_{i,n}
                \right]
        }
</math>

If we want to know the damage reduction over a large number of hits, we could use the statistical average of the received damage, this means <math>d^{(j)}_{i,n}</math> becomes a constant value <math>\bar{d}</math>. We also drop the floor function in the numerator and add a value <math>\phi \in [0,1)</math> to correct for the error.

<math>
d^{(j)}_{i,n} \Rightarrow \bar{d}
</math>

<math>
\Rightarrow
r_{avg} = 
    1 -
    \frac{
            \sum\limits_{n=0}^{\infty}
                \left(1-p\right)^{n}p
                \left[
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil}
                        (.05 \times R \times \bar{d} - \phi)
                \right]
        }{
            \sum\limits_{n=0}^{\infty}
                \left(1-p\right)^{n}p
                \left[
                    \sum\limits_{i=1}^{n}
                        \bar{d}
                    +
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil}
                        \bar{d}
                    +
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{cd}-t_{abs}}{t_{AS}}}\right\rceil}
                        \bar{d}
                \right]
        }
</math>

The second summation in the numerator has no terms that change on increasing <math>i</math>, the summation can thus be simplified to a product of the range of the index and the summands.

<math>
r_{avg} = 
    1 -
    \frac{
            \sum\limits_{n=0}^{\infty}
                \left(1-p\right)^{n}p
                \left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil
                \left(.05 \times R \times \bar{d} - \phi\right)
        }{
            \sum\limits_{n=0}^{\infty}
                \left(1-p\right)^{n}p
                \left[
                    \sum\limits_{i=1}^{n}
                        \bar{d}
                    +
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil}
                        \bar{d}
                    +
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{cd}-t_{abs}}{t_{AS}}}\right\rceil}
                        \bar{d}
                \right]
        }
</math>

Place terms not dependent on <math>n</math> outside of the summations.

<math>
\begin{aligned}
r_{avg} &= 
    1 -
    \frac{
            p \left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil \left(.05 \times R \times \bar{d} - \phi\right)
            \sum\limits_{n=0}^{\infty}
                \left(1-p\right)^{n}
        }{
            p \; \bar{d}
            \sum\limits_{n=0}^{\infty}
                \left(1-p\right)^{n}
                \left[
                    \sum\limits_{i=1}^{n}
                        1
                    +
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil}
                        1
                    +
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{cd}-t_{abs}}{t_{AS}}}\right\rceil}
                        1
                \right]
        } \\
& = 
    1 -
    \frac{
            p \; \bar{d} \left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil \left(.05 \times R - \frac{\phi}{\bar{d}}\right)
            \sum\limits_{n=0}^{\infty}
                \left(1-p\right)^{n}
        }{
            p \; \bar{d}
            \sum\limits_{n=0}^{\infty}
                \left(1-p\right)^{n}
                \left[
                    \sum\limits_{i=1}^{n}
                        1
                    +
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil}
                        1
                    +
                    \sum\limits_{i=1}^{\left\lceil{\frac{t_{cd}-t_{abs}}{t_{AS}}}\right\rceil}
                        1
                \right]
        }\end{aligned}
</math>

Drop common term in numerator and denominator.

<math>
r_{avg} = 
    1 -
    \frac{
            \left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil \left(.05 \times R - \frac{\phi}{\bar{d}}\right)
            \sum\limits_{n=0}^{\infty}
                \left(1-p\right)^{n}
        }{
            \sum\limits_{n=0}^{\infty}
                \left(1-p\right)^{n}
                \left[
                    n + \left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil + 
                    \left\lceil{\frac{t_{cd}-t_{abs}}{t_{AS}}}\right\rceil
                \right]
        }
\qquad\qquad (1)
</math>

To simplify even further we need to find the infinite sum equivalents of the remaining summations. Since <math>(1-p)=x<1</math> (p = perk proc chance), the following is true{{CiteGeneral|url=https://mathworld.wolfram.com/GeometricSeries.html|title=Geometric Series|publisher=Wolfram MathWorld|archivedate=30 June 2012|archiveurl=https://archive.ph/IEvk|group=math}}

<math>
\sum\limits_{n=0}^{\infty}
    ax^{n}
 = \frac{a}{1-x}
\qquad\qquad (2)
</math>

Take the derivative of (2):

<math>
\begin{aligned}
\sum\limits_{n=0}^{\infty}
    anx^{n-1}
 &= \frac{a}{(1-x)^2} \\
\sum\limits_{n=0}^{\infty}
    a(n+1)x^{n}
 &= \frac{a}{(1-x)^2} \\
\sum\limits_{n=0}^{\infty}
    anx^{n} +
 \sum\limits_{n=0}^{\infty}
    ax^{n}
 &= \frac{a}{(1-x)^2} \end{aligned}
\qquad\qquad (3)
</math>

The second term in (3) is equal to (2):

<math>
\begin{aligned}
\sum\limits_{n=0}^{\infty}
    anx^{n}
 &= \frac{a}{(1-x)^2} - \frac{a}{1-x} \\
 &= \frac{ax}{(1-x)^2}\end{aligned}
</math>

Combine (2) and (3) with different constants:

<math>
\begin{aligned}
\sum\limits_{n=0}^{\infty}
    anx^{n} +
\sum\limits_{n=0}^{\infty}
    bx^{n}
 &= \frac{ax}{(1-x)^2} + \frac{b}{1-x}\\
\sum\limits_{n=0}^{\infty}
    x^{n}(an+b)
 &= \frac{ax + b(1-x)}{(1-x)^2} \end{aligned}
\qquad\qquad (4)
</math>

If we take <math>
x=(1-p)
</math> and <math>
a=1
</math> in (2) we get:

<math>
\sum\limits_{n=0}^{\infty}
    (1-p)^{n}
 = \frac{1}{p} 
\qquad\qquad (5)
</math>

For <math>x=(1-p)</math>, <math>a=1</math> and <math>b=\left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil + \left\lceil{\frac{t_{cd}-t_{abs}}{t_{AS}}}\right\rceil</math> in (4), we get:

<math>
\sum\limits_{n=0}^{\infty}
    (1-p)^{n}
    \left[
        n + \left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil + 
        \left\lceil{\frac{t_{cd}-t_{abs}}{t_{AS}}}\right\rceil
    \right]
 = \frac{(1-p) +  \left(\left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil + \left\lceil{\frac{t_{cd}-t_{abs}}{t_{AS}}}\right\rceil\right)p}{p^2}
\qquad\qquad (6)
</math>

The summations (5) and (6) occur in (1) and can be substituted:

<math>
\begin{aligned}
\Rightarrow
r_{avg} &= 
    1 -
    \frac{
            \left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil \left(.05 \times R - \frac{\phi}{\bar{d}}\right)
            \frac{1}{p}
        }{
            \frac{
                    p \left(\left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil + 
                    \left\lceil{\frac{t_{cd}-t_{abs}}{t_{AS}}}\right\rceil\right) - p + 1
                }{
                    p^2
                }
        } \\
& = 
    1 -
    \frac{
            \left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil \left(.05 \times R - \frac{\phi}{\bar{d}}\right)
        }{
            \left\lceil{\frac{t_{abs}}{t_{AS}}}\right\rceil + 
            \left\lceil{\frac{t_{cd}-t_{abs}}{t_{AS}}}\right\rceil - 1 + \frac{1}{p}
        }\end{aligned}
</math>

Where <math>\phi = .05 \times R \times \bar{d} - \left\lfloor{.05 \times R \times \bar{d}}\right\rfloor</math>. This represents the rounding error introduced by dropping the floor function. <math>\phi \in [0,1)</math>, so for <math>\bar{d} > 500</math> we have <4% error for ignoring <math>\phi</math> and can therefor safely be ignored for most practical situations.

<noinclude>==References==
{{Reflist|group=math}}</noinclude>

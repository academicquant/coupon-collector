# Coupon collector in Python: exact expected draws, variance and chances

You keep rolling a die until you've seen all six faces. I'd guess most people say ten or eleven rolls, and it's actually 14.7 on average. This gives you that number as an exact fraction for any number of types, along with the chance that you've finished by a given draw.

```python
from fractions import Fraction
from coupon import expected_draws, chance_complete, draws_needed, expected_draws_unequal

expected_draws(6)                      # Fraction(147, 10)
expected_draws(6, have=5)              # 6, just waiting for the last face
float(chance_complete(6, 13))          # 0.5138...
draws_needed(6, Fraction(9, 10))       # 23
expected_draws_unequal([Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)])   # Fraction(73, 10)
```

## How it works

If you're still missing m faces out of six, each roll is new with chance m/6, so you wait 6/m rolls on average. Add those up from m = 6 down to m = 1 and you get 14.7. The last face alone costs you six rolls, which I think is why people guess too low.

The chance of finishing within a given number of rolls is inclusion and exclusion over the faces you might have missed. By roll 13 you're a little more likely than not to be done (51.4%), although the average is 14.7, because a few very long runs pull the average up. If you want to be 99% sure, you'll need 36 rolls.

When the types aren't equally likely, the adding up trick doesn't work any more, so there's a separate function that goes over every group of types. It gets slow past about twenty types, as the number of groups doubles each time you add one.

## Tests

Run `python3 -m unittest test_coupon` (you'll only need the standard library). I've checked the chances against a draw by draw chain for up to seven types and 24 draws, and against listing every sequence for three types. The unequal case is compared with a second method that solves for the average from each set of types you could be holding.

I've written the problem out by hand at https://academicquant.co.uk/blog-coupon-collector-problem-explained?utm_source=github&utm_medium=post&utm_campaign=github-coupon-collector

MIT licence.

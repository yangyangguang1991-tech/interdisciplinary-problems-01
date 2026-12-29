# Integer coefficient replay

Use Node.js 24 on a 64-bit machine with room for large integer arrays. Run in this directory. The calculations require no network access.

~~~sh
node --max-old-space-size=4096 verify.js bags
node --max-old-space-size=4096 verify.js transfer
~~~

The bags output follows the order in the Python bag program. The columns are case, faces, test, output size, nonzero outputs, nonzero coefficients, minimum, maximum, outputs with a negative digit and first obstruction. Case 85 and the final H control must have their displayed negative entries. The six restricted versions of case 85 have no such entries. The expected controls are checked in the code. They refute the corresponding unrestricted algebraic tests, without furnishing a counterexample for actual graph evaluations.

Transfer rows give the case number, the ordered axes, the number inspected at each stage and the number still containing a negative coefficient. Each output on an upgraded axis is a sum of old entries with polynomial multipliers in the set 1, 2, t and 1+t. If no contributing entry has a negative coefficient the output can be discarded. Every candidate is recomputed from the full tensor, including positive terms. The last zero in every row certifies elimination on that instance. Counts of inspected entries include intermediate tensors.

The integer base is 2 to the power 40. A four-bag contraction involves at most 25 ordered state pairs per bag. For the initial bag matrix with both off-diagonal orientations counted, bound each transformed slice by its sum of absolute row weights at t equal to one. In transfer mode each free matrix has weight at most 8, and each additional small cover is bounded by 4 plus three times 8. An upgrade multiplies the latter bound by at most 5. Thus 140 is a bound for each upgraded slice. The three-terminal exponent is the sum of two rank differences after restricting to three terminals, at most 2(n-3) and hence at most 6. The oriented score before multiplication by this power of 1+t has coefficient norm at most 4, by the five terminal states. The full absolute coefficient sum is at most 256 times 140 to the fourth power, strictly below 2 to the power 39. The ordinary bag transform has row bound 32, since each cover has at most three multipliers of norm at most 2 applied to rows of norm at most 4, and its additional row has norm at most 8. The four-terminal score has exponent at most 8 when nonzero and unscaled norm at most 12. This gives at most 3072 times 32 to the fourth power, also below the signed limit. The degree is at most 8 plus 1 plus four times 3, below 24. These bounds apply to partial sums as well by the triangle inequality. The most significant nonzero digit determines the sign, and a first negative coefficient sets its digit sign bit without a borrow from any lower position.

The supplied results use the V8 JavaScript engine with identical mathematical functions to the command-line entry point. Compare the transfer rows with the supplied output and the original Python reference, allowing for brackets and whitespace.

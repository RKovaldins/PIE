# One example: enough to answer, then something changes

Suppose the source is a polynomial from this family:

$$f(z)=3+2z+5z^2+(a+bz)z^2(z-1).$$

Every member agrees on the observations $f(0)=3$, $f'(0)=2$ and $f(1)=10$. Every member also has the same remainder modulo $z^2(z-1)$:

$$r(z)=3+2z+5z^2.$$

Ask for that remainder at $2$, and the answer is exactly $27$. The two unknown source coordinates $a,b$ remain unresolved.

Now admit differentiation. Define $q$ as evaluation at $2$ of the remainder after division by $z^2(z-1)$. The continued query becomes

$$q(Df)=22+8a+4b.$$

The previously adequate observations leave this new consequence ambiguous. An additional operation has changed what the investigation needs to distinguish.

The [typeset example starts on page 19](../../dichotomy_of_a_multifaceted_holonomy_v0_14.pdf#page=19).

## File chain

1. **Check the calculation.** Open [§10.3: finite jets](../../manuscript_source/dichotomy_of_a_multifaceted_holonomy.tex#L819-L881). It develops the family, the quotient query and the resulting observation ranks.

2. **See the general finite construction.** Open [§6](../../manuscript_source/dichotomy_of_a_multifaceted_holonomy.tex#L565-L647). It derives a sufficient representation by closing the required queries under the operations the task admits.

3. **See an executable result.** Open [the generated quotient program](../../manuscript_source/generated_quotient_display.py). This separate finite example exposes its retained coordinates, transition matrix and readout interface.

4. **Ask whether it can continue when conditions change.** Open [the certification route](../Certification_entry-point/README.md), then [the recorded experimental outcome](../../certification/whole_manuscript/RESULT.json). A generated artifact and the constructor that can revise it behave differently under the fixed demands.

At this point you have the central problem, a mathematical construction and an experiment to inspect. Continue through [mathematics](../Mathematics_entry-point/README.md), [software](../Software_entry-point/README.md), [physics](../Physics_entry-point/README.md) or [the philosophy of the inquiry](../Philosophy_of_science_entry-point/README.md), according to what caught your attention.

[All routes](../README.md) · [Repository home](../../README.md)

Readers have written down how the curator of a project steers its thinking. You check a sample of their lines against the talk itself. The coordinator is the AI session that the curator talks with.

For each numbered place you get the talk, cut where it was long: what the coordinator had said or done before, the curator's message, and what followed. Below it stands what the reader wrote:
- `before`: the situation before the message; `saw`: what made the curator ask just then, with "(inferred)" where the reader said so
- `asks`: what the words quoted ask for in general terms
- `yield`: 3, it turned the matter or brought a fault to light that nobody had seen; 2, it brought something new to light that was used; 1, answered, and nothing changed; 0, it led nowhere; and `found`, what that was. Yields often show only later than the talk that you see: then call them "not to tell".

{{text}}

Answer with one line for each place and nothing else, a JSON list: [number, before and saw, asks, yield, "what is wrong, in at most 20 words and without quotation marks, or empty"]. The three verdicts are "right", "half" or "wrong", and for the yield also "not to tell". Write END as the last line.

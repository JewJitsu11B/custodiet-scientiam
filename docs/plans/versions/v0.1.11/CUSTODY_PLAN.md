# Chain of epistemic custody (v0.1.11)

Planned. Draft of 2 January 2027.

Every result carries a record of where it came from, link by link, back to the definitions and axioms of the signed theory that it claims as its foundation. The program checks the record. A result whose starting point already contains what it is said to recover is not reported as recovered.

Principle: preserve the downstream proofs, discharge their upstream premises.

## The case that led here

A solver for a field theory reproduced a black hole. Its equations came from the action of the theory, and the curvature term of Einstein's equation stands in that action. The proofs were signed and correct. Nothing in the reports said that the runs started at the action and not at the law of the theory. No gate looked at where the chain began.

The results below the field equations stay valid. What was missing is the upper part of the chain and a word in the report on where it starts.

## The record

Each link names its two ends by content hash and has one kind:

| Kind | What it is | What it must carry |
|---|---|---|
| foundation | definition or axiom of the signed theory | label, edition, hash of the statement |
| addition | assumption beside the foundation | its statement, and that it is an addition |
| derivation | theorem with a Lean proof | declaration, type hash, its premises |
| citation | result taken from the literature | source, statement used, its hypotheses |
| translation | equation to program text | hash of both, and the proof or audit that they agree |
| run | output of a program | hashes of program, input and output |
| benchmark | known result or measurement used for comparison | source; it may end a chain and never start one |

## The checks

1. **Origin.** Followed backward, every path ends at a foundation, an addition or a citation. Anything else is an open end.
2. **No contraband.** If a claim says that it recovers B, neither B nor a statement with a certified equivalence to B is among its ancestors. Hypotheses, structure fields and definitions count as ancestors.
3. **No gap.** The conclusion of each link is the hypothesis of the next, as the same typed statement. Equal numbers or similar wording do not join two links.
4. **Seal.** A changed hash at any link opens that link and nothing above it.
5. **Starting point printed.** Every report says at which statement the chain starts and lists the additions.
6. **Negative results kept.** A known result that is not recovered is entered as an outcome. Adding an assumption afterwards makes a new claim with that addition in its list.

## Verdicts

| Verdict | Meaning |
|---|---|
| UNBROKEN | all six checks pass |
| CONDITIONAL | links below an open one hold if that link holds; the open links are listed |
| CONTRABAND | the recovered statement is among the ancestors; the claim may be restated as a consistency check |

CONDITIONAL is the reason for the design. Work below an open link is kept, signed for what it shows, and becomes unbroken when that one link is closed. Only the closed link and its two joints are checked again. If an upstream premise turns out false, the theorem "premise implies result" stays true; what falls is the claim that the result belongs to the theory.

## Where it goes in the program

- The registry and the library already hold typed premise links. The record adds kind, origin and the two hashes.
- G2 and G3 supply the derivations; G4 supplies the match between statement and source; G7 compares what the text claims with the starting point of its chain.
- The decision is a small Lean function over the graph. To be proved: a chain with an open end never returns UNBROKEN; a chain with the recovered statement among its ancestors never returns UNBROKEN; closing one link changes no verdict that does not depend on it.
- The semantic statement check of this version comes first, since check 3 uses it.

## What it cannot see

- A premise equivalent to the recovered statement when nobody has certified the equivalence. Two aids, neither a proof of absence: remove each addition in turn and see whether the result survives, and search the library for a derivation of B from the additions alone.
- Whether an axiom is true. Axioms of the theory are accepted as given.
- A source that was copied without being named.

## Tests

- At least 59 planted faults drawn at random, every kind among them: recovered statement as a hypothesis, as a structure field, inside a definition; an undeclared addition; a broken joint; a changed hash; a benchmark used as a premise; a report naming a false starting point.
- Honest chains, among them those of the signed papers, have to pass or come out CONDITIONAL with the right open links.
- The case above is the first example. Expected: chain from the action downward CONDITIONAL with its open links named; the claim "gravity recovered from the law of J alone" refused.

## Alternatives considered

| Way | For | Against |
|---|---|---|
| A paragraph on assumptions in each paper | quick | nobody notices when it is wrong |
| Lean's list of axioms per theorem | exists today | sees axioms only, not hypotheses, program text or runs |
| **A typed record checked over the whole graph** | covers paper, proof, program and run | needs the statement check and a record for older work |

Recommended: the third, with the second as one of its sources.

## Steps

| # | Step | Needs |
|---|---|---|
| 1 | Research: provenance standards, software supply chain attestation, assurance cases, tracing of hypotheses in proof assistants | nothing |
| 2 | Record format, and an import of the links already in the library | 1 |
| 3 | Lean decision function with its three theorems | 2 |
| 4 | Origin, seal and starting point checks | 3 |
| 5 | Contraband and gap checks | 4, semantic statement check |
| 6 | Planted faults, then the signed papers and the solver chain | 5 |
| 7 | Independent audit, then the gate counts toward a signature | 6 |

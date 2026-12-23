# Manual evaluations

Automated tests in [`tests/`](../tests) check code paths: the classifier, hooks,
anchor, checkers, and worked examples. Skills, agents, and the kernel are
prompts; whether a model follows them can only be judged by running a scenario
and reading the result. These files define those scenarios.

Each scenario lists the synthetic input, the behavior expected, and **betrayal
signals**: behavior that would betray the purpose even if every automated test
stayed green.

| Scenario | Witnesses | Status |
|---|---|---|
| [stress-test](stress-test.md) | S-STRESS-TEST | not yet run |
| [type-map](type-map.md) | S-TYPE-MAP | not yet run |
| [untangle](untangle.md) | S-UNTANGLE | not yet run |
| [spec-gates](spec-gates.md) | S-SPEC-GATES | not yet run |
| [stack-plan](stack-plan.md) | S-STACK-PLAN | not yet run |
| [seam-tdd](seam-tdd.md) | S-SEAM-TDD | not yet run |
| [diff-vet](diff-vet.md) | S-DIFF-VET | not yet run |
| [witness-crew](witness-crew.md) | S-WITNESS-CREW | not yet run |
| [backpass](backpass.md) | S-BACKPASS | not yet run |
| [agents](agents.md) | A-EVIDENCE-PATHFINDER, A-DESIGN-CHALLENGER, A-INDEPENDENT-VERIFIER | not yet run |
| [learning-hints](learning-hints.md) | D-LEARN | not yet run |
| [runtime-checklist](runtime-checklist.md) | D-APPROVAL, D-ANCHOR, D-ADVISORY, D-KERNEL | not yet run |

## Recording a result

Append a dated entry to the scenario file: Antigravity version, model, the
exact prompt, a short excerpt of the response, pass or fail per expectation,
and any betrayal signal observed. A scenario marked "not yet run" is an
unverified claim, not evidence.

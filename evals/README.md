# Manual evaluations

Automated tests in [`tests/`](../tests) check code paths: the classifier, hooks,
anchor, checkers, and worked examples. Skills, agents, and the kernel are
prompts; whether a model follows them can only be judged by running a scenario
and reading the result. These files define those scenarios.

Each scenario lists the synthetic input, the behavior expected, and **betrayal
signals**: behavior that would betray the purpose even if every automated test
stayed green.

| Scenario | Witnesses |
|---|---|
| [stress-test](stress-test.md) | S-STRESS-TEST |
| [type-map](type-map.md) | S-TYPE-MAP |
| [untangle](untangle.md) | S-UNTANGLE |
| [spec-gates](spec-gates.md) | S-SPEC-GATES |
| [stack-plan](stack-plan.md) | S-STACK-PLAN |
| [seam-tdd](seam-tdd.md) | S-SEAM-TDD |
| [diff-vet](diff-vet.md) | S-DIFF-VET |
| [witness-crew](witness-crew.md) | S-WITNESS-CREW |
| [backpass](backpass.md) | S-BACKPASS |
| [agents](agents.md) | A-EVIDENCE-PATHFINDER, A-DESIGN-CHALLENGER, A-INDEPENDENT-VERIFIER |
| [learning-hints](learning-hints.md) | D-LEARN |
| [runtime-checklist](runtime-checklist.md) | D-APPROVAL, D-ANCHOR, D-ADVISORY, D-KERNEL |

## Recording a result

Append a dated entry to the scenario file: Antigravity version, model, the
exact prompt, a short excerpt of the response, pass or fail per expectation,
and any betrayal signal observed.

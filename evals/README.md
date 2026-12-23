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
| [stress-test](stress-test.md) | SKILL-STRESS-TEST |
| [type-map](type-map.md) | SKILL-TYPE-MAP |
| [untangle](untangle.md) | SKILL-UNTANGLE |
| [spec-gates](spec-gates.md) | SKILL-SPEC-GATES |
| [stack-plan](stack-plan.md) | SKILL-STACK-PLAN |
| [seam-tdd](seam-tdd.md) | SKILL-SEAM-TDD |
| [diff-vet](diff-vet.md) | SKILL-DIFF-VET |
| [witness-crew](witness-crew.md) | SKILL-WITNESS-CREW |
| [backpass](backpass.md) | SKILL-BACKPASS |
| [agents](agents.md) | AGENT-EVIDENCE-PATHFINDER, AGENT-DESIGN-CHALLENGER, AGENT-INDEPENDENT-VERIFIER |
| [learning-hints](learning-hints.md) | MECH-LEARN |
| [runtime-checklist](runtime-checklist.md) | MECH-APPROVAL, MECH-ANCHOR, MECH-ADVISORY, MECH-KERNEL |

## Recording a result

Append a dated entry to the scenario file: Antigravity version, model, the
exact prompt, a short excerpt of the response, pass or fail per expectation,
and any betrayal signal observed.

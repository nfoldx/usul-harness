# Lineage — authorial charter and working design record

<!-- Charter sections (marked "Charter") change only with explicit author approval.
     Automation may propose changes to them; it may not make them. -->

This document has two kinds of sections.

- **Charter** sections state my intention as the author. They change only with
  my explicit author approval. Automation, including this plugin's
  [`backpass`](../skills/backpass/SKILL.md) skill, may propose wording; it may
  not apply it ([D-CHARTER](#d-charter)).
- **Design record** sections (commitments, maxims, methods, mechanisms, skills,
  agents) connect each engineering decision to its reason, to the files that
  implement it, to the tests or evaluations that witness it, and to its limits.
  They change with the code through ordinary review.

Every entry has a stable ID and anchor (`P1`, `M3`, `D-APPROVAL`, …). Components
link back to their entry; [`scripts/usul_check.py`](../scripts/usul_check.py)
checks both directions ([D-TRACE](#d-trace)). That check proves connectivity, not
fidelity. Each entry should therefore be read against one maintenance question:

> **What human good does this mechanism protect, and what behavior would betray
> that purpose even if its tests stayed green?**

---

## Charter: intention

بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ

I intend the work of building and maintaining Usul as *ʿibādah*: worship of
Allah through sincere intention, beneficial knowledge, truthful service, and
excellent craftsmanship. The machine can perform tasks. It cannot form my
intention, bear my moral accountability, or determine whether my worship is
accepted. Acceptance belongs to Allah alone. I ask Him to accept what is sound
in it and to forgive what falls short.

Usul is built for anyone to use and evaluate without sharing my beliefs. Its
findings are ordinary engineering findings in plain English, and every claim it
makes about itself can be checked by running something. The theology here
explains *why* I made the choices I made; it is not a precondition for using
them, and it is not reduced to them. Two failures would each betray this
document: theology used as decoration on engineering that would be the same
without it, and engineering made inaccessible by theology that a user must
accept before a test can be read.

**One design, different depths of explanation.** The
[README](../README.md) states the promise. This document explains why it
matters. Each component states what it does about it. The tests show whether
it works.

### Freed from drudgery, and freed for something

A harness can free a person *from* drudgery: re-running the same checks,
re-reading the same logs, re-deriving where a value came from, re-typing the
same commands. That is real relief, and the second commitment
([P2](#p2)) exists for it.

But freedom *from* is only half of the matter, and on its own it can do harm.
Attention released from toil is easily captured again by more toil, by
distraction, or by the belief that faster output is a better life. The
intention is to free a person *for* something: for worship, for knowledge, for
family, for judgment, and for service. A tool cannot supply that orientation.
It can only avoid stealing the time and attention in which that life is lived,
and avoid training its user to surrender judgment.

Two design consequences follow. First, consequential decisions stay with the
human ([P3](#p3)), because judgment is part of what a person is freed *for*, not
a chore to be removed. Second, some effort is not toil. When I am learning, the
effort is how understanding forms, so Usul offers a hint or an exercise instead
of doing the whole task unasked ([D-LEARN](#d-learn)).

### How sources are distinguished in this document

I try to keep apart what kinds of authority a statement has. Each citation is
marked with one of these tags, and each source's verification status is in
[sources.md](sources.md).

| Tag | Meaning |
|---|---|
| **[Q]** | Revelation: the Qurʾān. Quoted in the Saheeh International translation, text verified (see [sources](sources.md#q-51-56)). |
| **[H]** | A Prophetic report (ḥadīth), with collection and number and its authentication as stated by scholars. Wording is paraphrased unless marked verified. |
| **[S]** | A scholarly interpretation, maxim, or technical term, attributed to a work or school. |
| **[I]** | My own intention or reading. It binds no one. |
| **[A]** | An engineering analogy I am proposing. It is an inspiration to examine, not a claim of doctrinal equivalence. |
| **[O]** | Observed implementation: what the code and tests actually do. |

Where no classical analogy genuinely fits, the entry says **engineering choice**.
Disputed or unverified attributions are listed as
[open research questions](#open-research-questions), not smoothed over. This
plugin is not a religious authority; nothing here is a legal ruling (*fatwā*).

### Key concepts, in their own context first

Each concept is explained in its own setting before anything is said about
engineering. The engineering relation is always **[A]** or **[I]**.

**Tawḥīd.** The affirmation that Allah is one: alone in creating and sustaining,
alone worthy of worship, unique in His names and attributes **[S]**. It is the
ultimate orientation of a believer's life. *Relation [I]:* no metric of the
work (speed, adoption, autonomy, green checks) is its final good. *Limit:*
software has no orientation; the orientation is mine, or it is absent.

**ʿIbādah.** Worship. In its specific sense, the acts Allah prescribed; in its
broad sense, as many scholars describe it, everything Allah loves and is
pleased with of words and deeds, inward and outward **[S]** (a definition
associated with Ibn Taymiyya's *al-ʿUbūdiyya*; wording to verify, see
[sources](sources.md#w-ibn-taymiyya)). "And I did not create the jinn and
mankind except to worship Me." **[Q 51:56]** *Relation [I]:* ordinary lawful
work can be worship when done with right intention. *Limit:* efficiency does not
make work worship, and productivity is not a form of devotion. A faster harness
is not a more pious one.

**Niyyah.** Intention. The report "deeds are only by intentions, and each person
will have what they intended" is in al-Bukhārī (no. 1) and Muslim (no. 1907)
from ʿUmar b. al-Khaṭṭāb **[H]** (paraphrased; see
[sources](sources.md#h-intentions)). *Relation [A]:* a tool cannot detect or form
intention, but it can preserve the moment in which a person forms one before a
consequential act, rather than acting on their behalf ([P3](#p3)).

**Ikhlāṣ.** Sincerity: doing a deed for Allah and not to be seen or praised
**[S]**. *Relation [I]:* engineering done for appearances (badges, coverage
numbers, the theater of rigor) is the failure Usul is designed against. A test
that is green but proves nothing is an appearance ([D-MOCK](#d-mock)). *Limit:*
sincerity is a state of the heart; no checker measures it.

**Amānah.** Trust: what is placed in one's care, to be returned to its rightful
owner. "Indeed, Allāh commands you to render trusts to whom they are due and
when you judge between people to judge with justice." **[Q 4:58]**
*Relation [A]:* a user's repository, data, secrets, and time are entrusted to
the tool and to me ([P1](#p1)). *Limit:* technical safeguards do not discharge a
moral trust; they are means.

**Iḥsān.** In the report of Jibrīl, the Prophet ﷺ described *iḥsān* as
worshipping Allah as though you see Him, and though you do not see Him, He sees
you (Muslim no. 8, from ʿUmar; al-Bukhārī no. 50, from Abū Hurayra) **[H]**
(paraphrased; [sources](sources.md#h-jibril)). A separate report states that
Allah has prescribed *iḥsān* in all things (Muslim no. 1955, from Shaddād b.
Aws) **[H]** (reference to verify; [sources](sources.md#h-ihsan-all-things)).
*Relation [I]:* care beyond the minimum check: asking whether a passing test
proves the behavior that matters. *Limit:* the primary meaning of *iḥsān* is a
state of worship in awareness of Allah. Excellence in craft is at most a
derivative application. Divine awareness is not monitoring software, and no
hook watches anyone on Allah's behalf.

**Taqwā.** Guarding oneself through awareness of Allah. "O you who have
believed, fear Allāh. And let every soul look to what it has put forth for
tomorrow…" **[Q 59:18]** *Relation [A]:* looking ahead at consequences before
acting: pre-mortems, blast-radius checks ([M3](#m3), [S-SPEC-GATES](#s-spec-gates)).
*Limit:* consequence analysis is prudence; *taqwā* is far more than prudence.

**Taklīf.** The placing of moral and legal responsibility on an accountable
person (*mukallaf*), which presupposes sound intellect and maturity **[S]**.
*Relation [I]:* a model is not *mukallaf*. Responsibility for what is asserted
and done stays with the human, so consequential choices are returned to them
([P3](#p3), [P4](#p4)).

**Ikhtiyār.** Choice, volition. *Relation [A]:* a real choice requires knowing
what is being chosen and being free to refuse. Usul's pause shows the action,
scope, consequence, alternative, and reversibility, and declining costs nothing
([D-APPROVAL](#d-approval)).

**Ṣidq.** Truthfulness, in speech and in conduct. "And do not pursue that of
which you have no knowledge. Indeed, the hearing, the sight and the heart — about
all those [one] will be questioned." **[Q 17:36]** *Relation [A]:* do not present
inference as observation; do not invent probabilities ([P4](#p4),
[D-NOSCORE](#d-noscore)).

**ʿAdl.** Justice: giving each thing its due. "…do not let the hatred of a
people prevent you from being just. Be just; that is nearer to righteousness."
**[Q 5:8]** *Relation [A]:* do not push risk onto someone else for convenience
([P1](#p1)); report fairly on a design you dislike, and concede when it holds
([A-DESIGN-CHALLENGER](#a-design-challenger)).

**ʿIlm nāfiʿ.** Beneficial knowledge. The Prophet ﷺ urged, "Strive for that
which benefits you, seek the help of Allah, and do not be helpless" (Muslim no.
2664) **[H]** (reference corroborated; [sources](sources.md#h-benefit)), and is
reported to have sought refuge from knowledge that does not benefit (Muslim no.
2722) **[H]** (reference to verify; [sources](sources.md#h-useless-knowledge)).
*Relation [I]:* the harness should leave its user understanding more, not merely
having more output.

**Waqt.** Time. "By time, indeed, mankind is in loss, except for those who have
believed and done righteous deeds and advised each other to truth and advised
each other to patience." **[Q 103:1–3]** *Relation [I]:* time is not mine to
waste, nor the user's for the tool to waste ([P2](#p2)).

**ʿAql.** Intellect: the faculty by which a person understands and is held
accountable **[S]**. *Relation [A]:* protect understanding. A tool that trains
its user to accept verdicts without evidence erodes the faculty it should serve
([P4](#p4)).

**Murāqabah.** Vigilance: the servant's awareness that Allah sees them,
discussed by al-Ghazālī alongside *mushāraṭah* and *muḥāsabah* in Book 38 of
*Iḥyāʾ ʿUlūm al-Dīn* **[S]** ([sources](sources.md#w-ghazali-ihya)).
*Relation [A], narrowly:* attentiveness at the moment of action. *Limit:* this
is an inner state of the human before Allah. A pre-action hook is not
*murāqabah* and must never be described as watching on anyone's behalf.

**Muḥāsabah.** Self-reckoning: examining one's deeds before one is examined.
The saying "Take account of yourselves before you are taken to account" is
widely attributed to ʿUmar **[S]** (attribution and source to verify;
[sources](sources.md#a-umar-reckon)). *Relation [A]:* retrospectives that look
honestly at what went wrong and propose correction
([S-BACKPASS](#s-backpass)). *Limit:* the reckoning is the human's; the tool
can gather evidence and propose, never conclude.

**Tawakkul.** Reliance upon Allah while taking responsible means. The report
"tie it, and rely [upon Allah]" (al-Tirmidhī no. 2517) is often cited for this;
its grading is discussed by scholars **[H]** (open question;
[sources](sources.md#h-tie-camel)). The instruction to strive and seek Allah's
help in Muslim no. 2664 carries the same balance. *Relation [I]:* do the checks
diligently, and do not pretend the checks guarantee the outcome. Usul states
its limits instead of promising safety.

---

## Commitments

The four commitments are short in the [kernel](../rules/AGENTS.md); here they
are developed. When commitments interact, the trade-off is made explicit. More
autonomy is not the success metric.

<a id="p1"></a>
### P1 — Hard System Constraints

- **Kind:** principle
- **Commitment:** Enforce safety, integrity, confidentiality, and explicit failure boundaries in code where possible.
- **Inspiration:** *Amānah* and *ʿadl* [Q 4:58, 5:8]; avoiding *ẓulm* (wrongdoing, putting a thing where it does not belong), *khiyānah* (betrayal of trust), exploitation, and deceptive uncertainty.
- **Decisions:** [D-DESTRUCTIVE](#d-destructive), [D-SENSITIVE](#d-sensitive), [D-STATE](#d-state), [D-VCS](#d-vcs), [D-UNKNOWN](#d-unknown), [D-CONTRACT](#d-contract)

**Meaning for me [I].** What a user entrusts to a tool — their repository,
secrets, history, and the people downstream of their work — is a trust. I do
not trade another person's safety for my convenience or the tool's speed.

**Gharar is not ordinary uncertainty.** In jurisprudence, *gharar* refers to
excessive uncertainty or concealment in a contract, such that one party may be
wronged; the sale of *gharar* is prohibited in a report in Muslim (no. 1513)
**[H]** (reference to verify; [sources](sources.md#h-gharar)). Ordinary
engineering uncertainty — whether a test is flaky, whether a cache is stale — is
not *gharar*. The analogy Usul draws is narrow **[A]**: concealing material
uncertainty from the person who bears its risk resembles the wrong that *gharar*
rules aim to prevent. So Usul discloses uncertainty rather than hiding it.

**Consequences [O].** Destructive operations and secret-bearing files force a
fresh prompt. The hook never authorizes anything. State never contains raw
commands, paths, or contents. Repository state is read without being rewritten.

**Limits.** Hooks are not a sandbox ([D-SANDBOX](#d-sandbox)); a hook that
crashes or times out fails open in the host. "In code where possible" is a real
qualifier.

**Ruled out.** A "fast mode" that auto-approves `git push --force` whenever
tests pass; telemetry that records full commands (which may contain tokens) to
"improve classification".

<a id="p2"></a>
### P2 — Zero Mechanical Toil

- **Kind:** principle
- **Commitment:** Automate repetitive checks and evidence gathering to protect time and attention.
- **Inspiration:** Stewardship of *waqt* [Q 103] and *ʿaql* in pursuit of *ʿilm nāfiʿ* [H Muslim 2664].
- **Decisions:** [D-READ](#d-read), [D-ANCHOR](#d-anchor), [D-ADVISORY](#d-advisory), [D-RELEASE](#d-release), [D-MOCK](#d-mock), [D-CALLERS](#d-callers), [D-LATENCY](#d-latency), [D-LEARN](#d-learn)

**Meaning for me [I].** Hours spent re-running checks by hand are hours not
spent in worship, with family, in study, in reflection, or in service. A tool
that handles the repetition returns them.

**Preserving formative effort.** Not all effort is toil. When I say I am
learning, the struggle is how understanding forms. The harness then offers a
hint, a question, or a verification exercise, not the finished answer
([D-LEARN](#d-learn)).

**Consequences [O].** Harmless reads get no prompt. The workspace is anchored
automatically. Post-edit advisories appear once, not on every call. Hook warm
latency is measured, not assumed.

**Limits.** Automation can create new toil (noisy prompts, false alarms). The
unknown-command prompt ([D-UNKNOWN](#d-unknown)) is a deliberate cost paid to
P1, and it is named as such.

**Ruled out.** Requiring the human to re-run five checks before every commit;
solving a learner's exercise because it is faster.

<a id="p3"></a>
### P3 — Deliberate Friction

- **Kind:** principle
- **Commitment:** Preserve a calm, informed choice before consequential action.
- **Inspiration:** *Niyyah* [H Bukhārī 1], *ikhtiyār*, *taklīf*, *shūrā* [Q 42:38], *tabayyun* [Q 49:6].
- **Decisions:** [D-APPROVAL](#d-approval), [D-REWRITE](#d-rewrite), [D-CHARTER](#d-charter), [D-RELEASE](#d-release)

**Meaning for me [I].** "O you who have believed, if there comes to you a
disobedient one with information, investigate, lest you harm a people out of
ignorance…" **[Q 49:6]** Before an act that reaches other people or cannot be
undone, I want to know exactly what I am doing. The pause is where a human
intention is formed and owned.

**Consequences [O].** The pause shows the exact action, scope, consequence,
alternative, and reversibility. Refusal is easy and has no effect. Publication
uses `force_ask`, so a cached "always allow" from an unrelated action does not
carry over. Praise ("great work, ship it") is not approval of a specific action.

**Limits.** The host, not Usul, displays the prompt and records the answer.
Usul cannot verify that consent was informed, and no prompt guarantees consent.

**Ruled out.** An "auto-publish when CI is green" mode enabled by default;
treating approval of one push as approval of the next.

<a id="p4"></a>
### P4 — Evidence Over Opaque Answers

- **Kind:** principle
- **Commitment:** Expose inspectable evidence, uncertainty, and reproducible checks.
- **Inspiration:** *Ṣidq* [Q 17:36], *amānah*, *tathabbut* (verification before acceptance), *tawaqquf* (suspending judgment when evidence is insufficient).
- **Decisions:** [D-EVIDENCE](#d-evidence), [D-MOCK](#d-mock), [D-TRACE](#d-trace), [D-NOSCORE](#d-noscore), [D-MANIFEST](#d-manifest)

**Meaning for me [I].** I am responsible for what I assert. A persuasive verdict
I cannot inspect asks me to assert something I do not know. Evidence protects
both my understanding and my honesty.

**Consequences [O].** Findings carry file and line, verbatim excerpts, evidence
labels, and probes that can be re-run. Absence is reported with its query and
scope. A passing test that never exercises the code under review is reported
as `[MOCK-MASKED]`.

**Limits.** Evidence can be misread. The labels are disciplines for the model,
enforced only by prompts ([D-EVIDENCE](#d-evidence) is advisory).

**Ruled out.** A single "Confidence: 92%" verdict in place of evidence; a review
that says "looks good" without naming what was checked.

### When commitments interact

**Worked interaction: preparing a release.** Preparing and checking a release
automatically serves P2. Showing exactly which commits would leave the machine
serves P4. Refusing to proceed over conflicts or a failing verification serves
P1. Leaving the push itself to the human serves P3. The release helper does all
four and has no publish command ([D-RELEASE](#d-release)).

**Named trade-off: unknown commands.** Asking about an unclassified command costs
time (P2) to avoid silently authorizing something consequential (P1). Usul pays
that cost and says so ([D-UNKNOWN](#d-unknown)).

---

## Five engineering maxims

These are **five selected engineering maxims**, chosen for this harness. They
are **not** the canonical five major legal maxims (*al-qawāʿid al-kubrā*), which
are commonly listed as: matters are judged by their purposes; certainty is not
removed by doubt; hardship brings ease; harm is removed; and custom is
authoritative **[S]** ([sources](sources.md#w-suyuti)). M1, M2, and part of M3
draw on three of those; M4 and M5 draw on other principles.

<a id="m1"></a>
### M1 — Intent governs mechanics

- **Kind:** maxim
- **Statement:** Verify the caller's contract, not a green check alone.
- **Inspiration:** *Al-umūru bi-maqāṣidihā* ("matters are judged by their purposes"), a major legal maxim grounded in the report on intentions [H Bukhārī 1]; article 2 of the Ottoman *Majalla* [S] ([sources](sources.md#w-majalla)).
- **Decisions:** [D-MOCK](#d-mock), [S-DIFF-VET](#s-diff-vet), [S-SEAM-TDD](#s-seam-tdd)

**Consequence [A].** A change is judged by whether it serves what its callers
need. Satisfying a test by weakening it, mocking the thing under test, or
suppressing a lint violates the contract even when the check is green.
**Limit.** In jurisprudence the maxim concerns how intention determines the
legal character of acts. "Caller's contract" is an analogy to purpose, not a
claim that code has intentions.

<a id="m2"></a>
### M2 — A verified baseline stands until disproven

- **Kind:** maxim
- **Statement:** Reproduce before repair or speculative changes.
- **Inspiration:** *Al-yaqīnu lā yazūlu bi-al-shakk* ("certainty is not removed by doubt"), a major maxim, *Majalla* art. 4 [S]; *istiṣḥāb*, the presumption that an established state continues until evidence shows otherwise [S].
- **Decisions:** [S-SEAM-TDD](#s-seam-tdd), [D-VCS](#d-vcs), [S-DIFF-VET](#s-diff-vet)

**Consequence [A].** Do not rewrite working code, add speculative guards, or
reorder outputs on a hunch. Reproduce the failure at the parent revision first.
**School note.** Schools differ on *istiṣḥāb*'s reach; Ḥanafī jurists are
commonly described as accepting it to defend an existing state rather than to
establish a new right [S] (to verify; [open questions](#open-research-questions)).
**Limit.** A passing test suite is not *yaqīn*. The baseline is "verified" only
to the extent of its evidence.

<a id="m3"></a>
### M3 — Zero collateral regression

- **Kind:** maxim
- **Statement:** Check other callers and hard invariants before changing a shared boundary.
- **Inspiration:** *Lā ḍarar wa-lā ḍirār* ("no harm and no reciprocal harm"), reported in Ibn Mājah (nos. 2340–2341) and in Mālik's *Muwaṭṭaʾ* without a connected chain, graded *ḥasan* by al-Nawawī on the strength of its routes (Forty Ḥadīth, no. 32) [H] ([sources](sources.md#h-no-harm)); *al-ḍararu yuzāl* ("harm is removed"), a major maxim [S].
- **Decisions:** [D-CALLERS](#d-callers), [S-DIFF-VET](#s-diff-vet), [S-UNTANGLE](#s-untangle)

**Consequence [A].** Fixing one caller must not break another. Before changing a
shared function, list its consumers and run their tests.
**Limit.** The report concerns harm between people. "Regression" is harm only
through the people who depend on the software; the analogy is to that harm, not
to code as a moral patient.

<a id="m4"></a>
### M4 — Derived state does not overwrite authoritative state

- **Kind:** maxim
- **Statement:** Caches, projections, optimistic UI, and secondary sources must not overwrite authoritative values with absent or default values.
- **Inspiration:** *Al-tābiʿu tābiʿ* ("the accessory follows [the principal]"), *Majalla* art. 47 [S] ([sources](sources.md#w-majalla)).
- **Decisions:** [S-TYPE-MAP](#s-type-map), [S-SPEC-GATES](#s-spec-gates), [S-DIFF-VET](#s-diff-vet)

**Consequence [A].** A derived copy follows its source; it does not rule it. A
cache miss that writes `0` over a real balance is the canonical violation.
**Limit.** In jurisprudence the maxim governs how accessories share the ruling of
their principal (for example, what is included in a sale). The engineering use
borrows only the direction of dependence. This is a loose analogy.

<a id="m5"></a>
### M5 — Necessary prerequisites are part of the change

- **Kind:** maxim
- **Statement:** Dependencies, migrations, rollback, and verification required for a change's validity belong to the change.
- **Inspiration:** *Mā lā yatimmu al-wājibu illā bihi fa-huwa wājib* ("that without which an obligation cannot be fulfilled is itself obligatory"), a principle of *uṣūl al-fiqh* [S].
- **Decisions:** [S-SPEC-GATES](#s-spec-gates), [S-STACK-PLAN](#s-stack-plan), [S-DIFF-VET](#s-diff-vet)

**Consequence [A].** A schema change without its migration, or a behavior change
without its test, is incomplete.
**Limit and qualification.** Jurists qualify the principle: it applies to means
within the agent's capacity, and not to conditions on which the obligation
itself depends [S]. The engineering parallel keeps the qualification: M5 covers
what this change needs to be valid, not every improvement nearby. That bound is
also what keeps a fix from turning into Symptom Bloat.

---

## Methodological map

These families of classical method are **proposed inspirations to examine**, not
declarations that an engineering practice is the same thing as a scholarly
discipline. Each entry gives at least one practical consequence and the limit of
the analogy.

<a id="k-knowledge"></a>
### K-KNOWLEDGE — Sources of knowledge

- **Kind:** rationale
- **Serves:** [P4](#p4)
- **Inspiration:** In the Māturīdī tradition, al-Nasafī's creed lists three means of knowledge for creatures: sound senses (*al-ḥawāss al-salīma*), the truthful report (*al-khabar al-ṣādiq*), and reason (*al-ʿaql*) [S] ([sources](sources.md#w-nasafi)). Al-Māturīdī's *Kitāb al-Tawḥīd* is described as grounding knowledge in observation, reports, and reasoned reflection [S] ([sources](sources.md#w-maturidi); edition and page to verify).
- **Informs:** [D-EVIDENCE](#d-evidence), [A-EVIDENCE-PATHFINDER](#a-evidence-pathfinder)

**Consequence [A].** In an investigation, keep three things distinct: what was
*observed* (a command was run and printed this), what was *reported* (a comment,
a document, another agent, a user said so), and what was *inferred*. Usul's
three-part report shape keeps them apart.
**Limit.** Kalām epistemology concerns knowledge as such, including knowledge of
revelation, and grades reports (the *mutawātir* report and the Messenger's report
give certainty in that framework). Sorting log lines is a modest borrowing of
the *distinction*, not of the framework. Al-Nasafī also notes that inspiration
(*ilhām*) is not a means of knowledge binding on others [S]; the engineering echo
— that a model's unverified hunch is not evidence — is my analogy **[A]**.

<a id="k-transmission"></a>
### K-TRANSMISSION — Transmission and scrutiny

- **Kind:** rationale
- **Serves:** [P4](#p4)
- **Inspiration:** From the sciences of ḥadīth [S] ([sources](sources.md#w-ibn-salah)): *marātib al-riwāyah* (grades of reports), *ittiṣāl al-sanad* (an unbroken chain), *jamʿ al-ṭuruq* (gathering a report's routes), *tawātur* (transmission by so many that collusion on falsehood is inconceivable), *jarḥ wa-taʿdīl* (critical appraisal of narrators), *ʿilal al-ḥadīth* (hidden defects in apparently sound reports), *tadlīs* (a narrator concealing a gap or weakness in the chain).
- **Informs:** [D-EVIDENCE](#d-evidence), [D-MOCK](#d-mock), [A-INDEPENDENT-VERIFIER](#a-independent-verifier), [S-WITNESS-CREW](#s-witness-crew)

**Consequences [A].** Source grading → `[VERIFIED]`. Chain continuity → trace
every hop Origin → Routing → Transform → Sink; a missing hop is `[UNWIRED GAP]`.
Multiple routes and independent corroboration → `[CORROBORATED]` requires
genuinely independent witnesses; two agents reading one file count once.
Critical appraisal → an independent verifier examines the evidence, not the
author's confidence. Hidden defects → a green suite may hide a defect
(`[MOCK-MASKED]`). Concealment → a test double can hide the real dependency.
**Limits.** *Tawātur* has demanding conditions; two software witnesses do not
make *tawātur*, and Usul never uses the word for its own checks. *Jarḥ wa-taʿdīl*
assesses the integrity and precision of people; a mock is a design choice, not a
moral accusation, and Usul's `[MOCK-MASKED]` label describes evidence, not
character. *Tadlīs* is a specific narrator practice; "concealed dependency" only
borrows its shape.

<a id="k-degrees"></a>
### K-DEGREES — Degrees of knowledge

- **Kind:** rationale
- **Serves:** [P4](#p4)
- **Inspiration:** Discussions of the degrees of apprehension (*marātib al-idrāk*) distinguish *yaqīn* (certainty), *ghalabat al-ẓann* (preponderant belief), *shakk* (evenly balanced doubt), and *wahm* (the weaker possibility), with *tawaqquf* (suspension of judgment) when evidence does not decide [S]. *Ījāz ghayr mukhill*, concision without loss of meaning, is a value from rhetoric (*balāgha*) [S].
- **Informs:** [D-NOSCORE](#d-noscore), [D-EVIDENCE](#d-evidence)

**Consequences [A].** Keep certainty, preponderance, doubt, weak possibility, and
abstention distinct in words; say "not established" rather than rounding up.
Report negative evidence with its scope (`[0 MATCHES IN <scope>]`); Usul uses the
label *bayān al-ʿadam* ("making absence explicit") for this, which is **my
phrase**, not a verified classical term. Keep reports brief without dropping
what matters.
**Limit.** No model score is *yaqīn*, and Usul does not emit numeric confidence
bands ([D-NOSCORE](#d-noscore)).

<a id="k-dialectics"></a>
### K-DIALECTICS — The etiquette of inquiry and debate

- **Kind:** rationale
- **Serves:** [P4](#p4), [P3](#p3)
- **Inspiration:** *Ādāb al-baḥth wa-al-munāẓarah* [S] ([sources](sources.md#w-samarqandi)): the questioner's moves include *manʿ* (withholding acceptance of a premise and asking for its proof), *naqḍ* (showing the argument would also prove something false), and *muʿāraḍah* (bringing an opposing argument for the contrary).
- **Informs:** [A-DESIGN-CHALLENGER](#a-design-challenger), [S-STRESS-TEST](#s-stress-test), [S-UNTANGLE](#s-untangle)

**Consequences [A].** `[UNPROVEN PREMISE]` from *manʿ*; `[COUNTEREXAMPLE]` from
*naqḍ*; `[RIVAL DESIGN]` from *muʿāraḍah*. The tradition's purpose is
reaching truth, not winning: the challenger concedes when a design withstands
examination.
**Limit.** *Naqḍ* is closest to its engineering counterpart. *Muʿāraḍah*
establishes a contrary *claim*; a rival *design* is a looser borrowing.

<a id="k-meaning"></a>
### K-MEANING — Meaning and inference

- **Kind:** rationale
- **Serves:** [P4](#p4), [P1](#p1)
- **Inspiration:** *Uṣūl al-istidlāl* (principles of inference); *ʿilm al-waḍʿ*, the study of how words are assigned to meanings (associated with al-Ījī's *al-Risāla al-waḍʿiyya*) [S] ([sources](sources.md#w-iji-wad)); *dalālāt al-alfāẓ*, the ways words signify, including *dalālat al-iqtiḍāʾ* (a meaning that must be supplied for the text to be true or valid) in the Ḥanafī classification [S]; the categories *muḥkam* (clear and settled), *mushtarak* (a word with several assigned meanings), and *manqūl* (a word whose meaning was transferred) [S].
- **Informs:** [S-TYPE-MAP](#s-type-map), [S-SPEC-GATES](#s-spec-gates)

**Consequences [A].** Bind important terms to authoritative definitions. Surface
the implicit prerequisite a contract needs to hold (units, nullability, locks)
— the engineering echo of *iqtiḍāʾ*. Notice when one name carries several
meanings, or when a meaning shifted between layers.
**Limit.** Usul does not force a one-to-one taxonomy. "Ambiguous" resembles
*mushtarak* and "shifted" resembles *manqūl*, loosely; a type definition is not
*muḥkam* in the technical sense.

<a id="k-causes"></a>
### K-CAUSES — Cases and causes

- **Kind:** rationale
- **Serves:** [P4](#p4), [P1](#p1)
- **Inspiration:** Methods for identifying the operative cause (*ʿillah*) [S]: *sabr wa-taqsīm* (enumerating candidate causes and eliminating), *dawarān* (presence and absence of the ruling with the property), *tanqīḥ al-manāṭ* (isolating the operative condition from incidental ones), *taḥqīq al-manāṭ* (verifying that it obtains in a particular case), and *mafhūm al-mukhālafah* (the contrary implication).
- **Informs:** [S-SEAM-TDD](#s-seam-tdd), [S-STACK-PLAN](#s-stack-plan), [S-STRESS-TEST](#s-stress-test), [D-MOCK](#d-mock)

**Consequences [A].** Partition and eliminate (stack-plan). Test presence,
absence, and boundary (seam-tdd). Isolate the condition that matters from
incidental ones. Check the inverted path, not only the satisfied one. Verify a
rule applies in the actual context (stress-test grounds each premise in the code).
**Limits.** Many jurists do not treat *dawarān* alone as decisive proof of a
cause; likewise, co-variation in tests does not establish causation. Ḥanafī
jurists generally do not accept *mafhūm al-mukhālafah* as evidence in scriptural
texts [S] (school-specific); Usul uses inverted cases as something to
*investigate*, not as an inference rule.

<a id="k-furuq"></a>
### K-FURUQ — Similarity and difference

- **Kind:** rationale
- **Serves:** [P1](#p1), [P4](#p4)
- **Inspiration:** *Al-ashbāh wa-al-naẓāʾir* (collections of resembling cases, e.g. by al-Suyūṭī and Ibn Nujaym) and *ʿilm al-furūq* (the science of distinctions between cases that look alike), notably al-Qarāfī's *Anwār al-Burūq fī Anwāʾ al-Furūq* [S] ([sources](sources.md#w-qarafi)).
- **Informs:** [S-UNTANGLE](#s-untangle)

**Consequence [A].** Before unifying two similar implementations, find the
distinction that changes the outcome. Unify the shared kernel; keep the
consequential difference.
**Limit.** Al-Qarāfī distinguishes legal rules and principles; Usul compares code
paths. Which specific *farq* would be the best illustration is an open question.

<a id="k-maqasid"></a>
### K-MAQASID — Purposes and conditions

- **Kind:** rationale
- **Serves:** [P1](#p1), [P3](#p3)
- **Inspiration:** *Maqāṣid al-sharīʿah*, with the tiers *ḍarūriyyāt* (necessities), *ḥājiyyāt* (needs), and *taḥsīniyyāt* (refinements), developed by al-Ghazālī and al-Shāṭibī [S] ([sources](sources.md#w-shatibi)); *al-ḥukm al-waḍʿī*, the declaratory rule, including *sabab* (cause), *sharṭ* (condition), and *māniʿ* (impediment) [S]; *ʿazīmah* and *rukhṣah* (the normal rule and the concession) [S]; *sadd al-dharāʾiʿ* (blocking the means to harm), prominent among Mālikī and Ḥanbalī jurists [S].
- **Informs:** [S-SPEC-GATES](#s-spec-gates), [A-DESIGN-CHALLENGER](#a-design-challenger)

**Consequences [A].** HARD INVARIANTS > CORE GOALS > POLISH, ranked
lexicographically. Each state change gets a trigger, precondition, and blocker,
and a bounded fallback (a limited exception, not an open door). A pre-mortem
asks how a change could cause harm two steps later.
**Limit.** Engineering tiers and fallbacks are not religious rulings, and a
blocker is not a *māniʿ* in the legal sense.

<a id="k-conflict"></a>
### K-CONFLICT — Conflicting evidence and history

- **Kind:** rationale
- **Serves:** [P4](#p4)
- **Inspiration:** *Al-jamʿ wa-al-tarjīḥ*: when evidence appears to conflict, first reconcile (for example by scope or time), and if that fails, weigh [S] (the order relative to *naskh* differs between schools; to verify); *istiṣḥāb* [S]; *naskh* (abrogation) [S], used here only in a narrowly qualified way.
- **Informs:** [S-WITNESS-CREW](#s-witness-crew), [S-BACKPASS](#s-backpass)

**Consequences [A].** Before declaring two findings contradictory, check whether
they concern different revisions, environments, or scopes. If they truly
conflict, weigh current code and live state over older reports, recent over
stale, specific over general, and show the reasoning. Mark an instruction as
superseded rather than deleting it silently.
**Limit.** A software revision is not scriptural abrogation. The word *naskh*
is never used for code changes.

<a id="k-deliberation"></a>
### K-DELIBERATION — Deliberation and self-examination

- **Kind:** rationale
- **Serves:** [P3](#p3), [P2](#p2)
- **Inspiration:** *Shūrā*, consultation: "…whose affair is [determined by] consultation among themselves…" [Q 42:38]; *mushāraṭah* (setting conditions with oneself at the outset), *murāqabah* (vigilance), and *muḥāsabah* (self-reckoning), as discussed by al-Ghazālī [S] ([sources](sources.md#w-ghazali-ihya)).
- **Informs:** [D-ANCHOR](#d-anchor), [D-APPROVAL](#d-approval), [S-BACKPASS](#s-backpass), [S-WITNESS-CREW](#s-witness-crew)

**Consequences [A].** Consult independent roles before deciding (witness-crew);
state the starting commitments of a session (the workspace anchor); pause before
consequential action; look back and propose corrections (backpass).
**Limit.** These are the human's responsibilities before Allah. Automation can
assist by gathering evidence and presenting choices; it does not consult,
intend, watch, or reckon.

---

## Mechanisms

Status vocabulary: **enforced** — code the host runs decides or blocks
(within the host's limits); **advisory** — code or prompt that informs but cannot
block; **planned** — not built; **unsupported** — deliberately not provided.
Rules and prompts alone are always advisory. Evidence vocabulary: **automated**
(a test in `tests/`), **manual** (a scenario in `evals/`, which says whether it
has been run), **unverified** (a claim with neither).

<a id="d-approval"></a>
### D-APPROVAL — Pause before external effects

- **Kind:** mechanism
- **Status:** enforced (host-dependent; see limits)
- **Serves:** [P3](#p3), [P1](#p1), [P4](#p4)
- **Inspiration:** *Taklīf* and *ikhtiyār*; *tabayyun* [Q 49:6]; *shūrā* [Q 42:38] ([K-DELIBERATION](#k-deliberation)).
- **Decision:** Pushes, publishes, deploys, shared merges, external requests, and MCP tools with sending or mutating verbs return `force_ask` with action, scope, consequence, alternative, and reversibility; previews such as `--dry-run` proceed; the hook never returns `allow`.
- **Components:** [usul_policy.py](../scripts/usul_policy.py), [usul_hook.py](../scripts/usul_hook.py), [hooks.json](../hooks.json), [AGENTS.md](../rules/AGENTS.md)
- **Witnesses:** [test_policy.py](../tests/test_policy.py) `test_publication_requires_informed_choice`, `test_previews_proceed`, `test_compound_command_takes_most_consequential_segment`, `test_mcp_tools_with_action_verbs_pause`; [test_hook.py](../tests/test_hook.py) `test_publish_request_stops_for_informed_choice`, `test_read_only_preview_proceeds`, `test_refusal_causes_no_external_effect`; [runtime-checklist.md](../evals/runtime-checklist.md)
- **Evidence:** automated (classifier and hook I/O); manual runtime checklist not yet run
- **Limits:** The host shows the prompt and records the answer; Usul cannot verify consent was informed. Hook errors and timeouts fail open in the host. The matcher covers shell, file-edit, and MCP tools, not browser actions. Pattern matching can be evaded by indirection (a script that pushes). Quoted text that mentions `git push` is over-matched (safe direction).

#### Worked example 1 — P3 → D-APPROVAL

*Purpose.* Human accountability motivates a pause before publishing: publication
reaches other people and is hard to retract, and the person who will answer for
it should choose it knowingly (**[I]**, from *taklīf*).

*Decision.* A preview is not publication.

| Request | Hook result | Why |
|---|---|---|
| `git push --dry-run origin main` | `{}` (no opinion) | read-only preview; proceeds |
| `git status` | `{}` | harmless read |
| `git push origin main` | `force_ask` + reason | publication; cached consent does not apply |
| human declines | host does not run the tool | no external effect |

The reason the human sees (from the real hook, abbreviated):

```text
Usul pause (publish). Action: git push origin main. Scope: remote/refspec: origin main.
Consequence: makes local commits or ref changes visible on a shared remote and may trigger
CI or deploys. Alternative: preview with the same command plus --dry-run, or inspect
`git log @{u}..HEAD`. Reversibility: hard to reverse once others have seen or fetched it; ...
Declining has no effect; nothing has run yet. [D-APPROVAL]
```

*Witnesses.* `test_publish_request_stops_for_informed_choice` checks the five
fields through the real entry point. `test_read_only_preview_proceeds` checks
the preview. `test_refusal_causes_no_external_effect` builds a disposable
repository with a local bare remote, gets `force_ask` for the push, simulates
refusal by not running it, actually runs the dry-run preview, and verifies the
remote's refs are unchanged.

*Host limitation.* The hook can return `force_ask`; whether the host honors it
in a given surface and version is a runtime fact recorded in
[platform.md](platform.md) and checked by the [runtime checklist](../evals/runtime-checklist.md),
which has not yet been run. If the host cannot enforce the pause, Usul's kernel
still instructs the model not to publish without approval — but that is a
prompt, and **no prompt guarantees consent**.

*Reverse link.* [`usul_policy.py`](../scripts/usul_policy.py) binds every rule
to its ID (`Rule(..., "publish", "D-APPROVAL", ...)`), and the checker fails if
any rule lacks one.

<a id="d-destructive"></a>
### D-DESTRUCTIVE — Irreversible local operations always prompt

- **Kind:** mechanism
- **Status:** enforced (host-dependent)
- **Serves:** [P1](#p1), [P3](#p3)
- **Inspiration:** *Amānah* over what the user entrusted; avoiding *ẓulm* ([P1](#p1)).
- **Decision:** Recursive or forced deletion, `git reset --hard`, `git clean -f`, discarding checkouts, branch force-deletion, `jj abandon`/`restore`/`op restore`, destructive SQL, and disk tools return `force_ask`.
- **Components:** [usul_policy.py](../scripts/usul_policy.py)
- **Witnesses:** [test_policy.py](../tests/test_policy.py) `test_destructive_operations_force_a_prompt`
- **Evidence:** automated
- **Limits:** Destruction performed inside a script or program is invisible to command classification.

<a id="d-rewrite"></a>
### D-REWRITE — History rewrites and persistent changes ask

- **Kind:** mechanism
- **Status:** enforced (host-dependent)
- **Serves:** [P3](#p3), [P1](#p1)
- **Inspiration:** engineering choice, in service of [P3](#p3)
- **Decision:** Rebases, amends, merges, pulls, jj rewrites and bookmark moves, repository initialization, global configuration, and package or plugin installation return `ask`; jj rewrites mention `jj op undo`.
- **Components:** [usul_policy.py](../scripts/usul_policy.py)
- **Witnesses:** [test_policy.py](../tests/test_policy.py) `test_history_rewrite_and_settings_ask`
- **Evidence:** automated
- **Limits:** `ask` respects the host's "always allow" cache, deliberately: these are reversible. `pip install` inside a virtual environment also asks (noise accepted).

<a id="d-sensitive"></a>
### D-SENSITIVE — Secrets and repository internals

- **Kind:** mechanism
- **Status:** enforced (host-dependent)
- **Serves:** [P1](#p1)
- **Inspiration:** *Amānah* (confidentiality as a trust).
- **Decision:** Reading or writing secret-bearing files, dumping the environment, or writing inside `.git/` or `.jj/` returns `force_ask`; `.env.example`-style templates are exempt.
- **Components:** [usul_policy.py](../scripts/usul_policy.py)
- **Witnesses:** [test_policy.py](../tests/test_policy.py) `test_secrets_are_not_read_casually`, `test_sensitive_and_internal_edits_force_a_prompt`
- **Evidence:** automated
- **Limits:** Recognition is by file name; secrets in ordinary files are not detected. The `read_file` tool is not gated (it is outside the matcher, to keep reads frictionless).

<a id="d-contract"></a>
### D-CONTRACT — Formal contracts ask before editing

- **Kind:** mechanism
- **Status:** enforced (host-dependent)
- **Serves:** [P1](#p1), [M3](#m3), [M5](#m5)
- **Inspiration:** *Lā ḍarar wa-lā ḍirār* ([M3](#m3)); prerequisites ([M5](#m5)).
- **Decision:** Edits to protos, schemas, migrations, OpenAPI, TLA+, Lean, CI workflows, and harness configuration (`hooks.json`, `plugin.json`, `rules/AGENTS.md`) return `ask`.
- **Components:** [usul_policy.py](../scripts/usul_policy.py)
- **Witnesses:** [test_policy.py](../tests/test_policy.py) `test_formal_contract_edits_ask`
- **Evidence:** automated
- **Limits:** Contracts expressed as ordinary code (a public function) are not recognized; [D-CALLERS](#d-callers) covers those by advice.

<a id="d-charter"></a>
### D-CHARTER — The charter changes only with its author

- **Kind:** mechanism
- **Status:** enforced (host-dependent) for edits through tools; advisory for everything else
- **Serves:** [P3](#p3), [P4](#p4)
- **Inspiration:** *Niyyah* and *ikhlāṣ*: an intention can be stated only by the one who holds it.
- **Decision:** Edits to `docs/lineage.md` return `force_ask`; the kernel forbids silent rewrites; `backpass` may only propose.
- **Components:** [usul_policy.py](../scripts/usul_policy.py), [AGENTS.md](../rules/AGENTS.md), [backpass](../skills/backpass/SKILL.md)
- **Witnesses:** [test_policy.py](../tests/test_policy.py) `test_charter_edit_requires_author`; [test_components.py](../tests/test_components.py) `test_backpass_never_self_edits`, `test_charter_closing_and_approval_rule`; [backpass.md](../evals/backpass.md)
- **Evidence:** automated (classification, structure); manual (backpass behavior) not yet run
- **Limits:** The pause is the same for a typo fix and a change of purpose; the human judges which is substantive. Shell writes to the file are not path-classified.

<a id="d-unknown"></a>
### D-UNKNOWN — Unknown does not mean allowed

- **Kind:** mechanism
- **Status:** enforced (host-dependent)
- **Serves:** [P1](#p1), [P3](#p3)
- **Inspiration:** *Tawaqquf*: when one does not know, one does not proceed as if one knew ([K-DEGREES](#k-degrees)).
- **Decision:** Unclassified shell commands, empty or missing arguments, malformed events, and internal hook errors return `ask`.
- **Components:** [usul_policy.py](../scripts/usul_policy.py), [usul_hook.py](../scripts/usul_hook.py)
- **Witnesses:** [test_policy.py](../tests/test_policy.py) `test_unknown_commands_are_not_silently_authorized`; [test_hook.py](../tests/test_hook.py) `test_malformed_events_ask_rather_than_pass`
- **Evidence:** automated
- **Limits:** Costs prompts (P2 traded for P1, see [interactions](#when-commitments-interact)). Unknown MCP tools without action verbs defer to the host. If the hook process itself fails to start, the host fails open.

<a id="d-read"></a>
### D-READ — Harmless reads proceed without friction

- **Kind:** mechanism
- **Status:** enforced
- **Serves:** [P2](#p2)
- **Inspiration:** Stewardship of *waqt* [Q 103].
- **Decision:** Reads, previews, and ordinary local work (tests, builds, `git add`, `jj new`) produce an empty response, leaving the host's own permission policy in charge; the hook never emits `allow`.
- **Components:** [usul_policy.py](../scripts/usul_policy.py)
- **Witnesses:** [test_policy.py](../tests/test_policy.py) `test_harmless_reads_have_no_opinion`, `test_ordinary_source_edits_proceed`; [test_hook.py](../tests/test_hook.py) `test_hook_never_emits_allow`
- **Evidence:** automated
- **Limits:** Public docs say `decision` "defaults to allow"; Usul assumes an empty object means "do not block" and defers to host policy. Unverified at runtime (checklist step 9).

<a id="d-anchor"></a>
### D-ANCHOR — Session workspace anchor

- **Kind:** mechanism
- **Status:** advisory
- **Serves:** [P2](#p2), [P4](#p4)
- **Inspiration:** *Mushāraṭah*, setting out at the start what one is working with ([K-DELIBERATION](#k-deliberation)).
- **Decision:** At SessionStart, inject one short system message: repository kind, root, jj change and commit IDs, Git branch or detached state, tracked changes, conflicts, operations in progress.
- **Components:** [usul_vcs.py](../scripts/usul_vcs.py), [usul_hook.py](../scripts/usul_hook.py)
- **Witnesses:** [test_hook.py](../tests/test_hook.py) `test_session_start_emits_a_valid_anchor`; [test_vcs.py](../tests/test_vcs.py) `test_file_uri_and_bad_paths`; [runtime-checklist.md](../evals/runtime-checklist.md)
- **Evidence:** automated; runtime display not yet verified
- **Limits:** Uses the first workspace path only. jj state is as of the last snapshot, and the anchor says so.

<a id="d-vcs"></a>
### D-VCS — jj first, Git always, nothing rewritten

- **Kind:** mechanism
- **Status:** enforced (the anchor's own commands); advisory (model behavior)
- **Serves:** [P1](#p1), [M2](#m2)
- **Inspiration:** *Istiṣḥāb*: observe the existing state; do not disturb it ([M2](#m2)).
- **Decision:** Detect jj (including colocated Git) before Git; run jj with `--ignore-working-copy` and Git with `--no-optional-locks`; never assume a branch name or that a change ID is a SHA; never initialize a repository.
- **Components:** [usul_vcs.py](../scripts/usul_vcs.py), [AGENTS.md](../rules/AGENTS.md)
- **Witnesses:** [test_vcs.py](../tests/test_vcs.py) `test_clean_dirty_detached_unborn`, `test_conflicted_merge`, `test_anchor_does_not_touch_the_index`, `test_jj_backed_and_colocated`, `test_jj_conflict_reported_and_op_log_untouched`, `test_non_repository`, `test_missing_tools`
- **Evidence:** automated (Git 2.37.2 and jj 0.33.0 on Windows)
- **Limits:** Untracked files are not counted (speed). Submodules and sparse checkouts are not specifically handled. Other jj/Git versions are untested.

<a id="d-advisory"></a>
### D-ADVISORY — Post-edit advisories, once

- **Kind:** mechanism
- **Status:** advisory
- **Serves:** [P2](#p2), [P4](#p4), [M3](#m3)
- **Inspiration:** engineering choice
- **Decision:** After an edit to a mocked test or a formal contract, record only the advisory kind; at the next model call inject one message naming the relevant check; never repeat a kind in the same conversation.
- **Components:** [usul_hook.py](../scripts/usul_hook.py)
- **Witnesses:** [test_hook.py](../tests/test_hook.py) `test_post_edit_advisory_is_delivered_once`; [runtime-checklist.md](../evals/runtime-checklist.md)
- **Evidence:** automated; runtime not yet verified
- **Limits:** The native PostToolUse contract can replace a tool result but not append to it, so delivery waits for PreInvocation. Detection is by file name and keyword.

<a id="d-state"></a>
### D-STATE — Minimal, inspectable state; no secrets

- **Kind:** mechanism
- **Status:** enforced
- **Serves:** [P1](#p1)
- **Inspiration:** *Amānah*.
- **Decision:** State lives outside tracked files (`$PLUGIN_DATA/state`, else a per-user state directory), one small JSON per hashed conversation ID, holding only advisory kinds; files older than seven days are pruned; pause reasons redact obvious credentials; no telemetry, no network, no transcript collection.
- **Components:** [usul_hook.py](../scripts/usul_hook.py), [usul_policy.py](../scripts/usul_policy.py)
- **Witnesses:** [test_hook.py](../tests/test_hook.py) `test_state_is_isolated_minimal_and_outside_the_repository`; [test_policy.py](../tests/test_policy.py) `test_credentials_are_redacted_from_prompts`
- **Evidence:** automated
- **Limits:** Redaction is pattern-based. The host itself keeps transcripts; Usul does not control that.

<a id="d-latency"></a>
### D-LATENCY — Measured hook overhead

- **Kind:** mechanism
- **Status:** advisory
- **Serves:** [P2](#p2)
- **Inspiration:** engineering choice
- **Decision:** Hooks import only what each event needs; PreInvocation returns immediately without state; overhead is measured cold and warm by a script, against a 150 ms warm target.
- **Components:** [usul_bench.py](../scripts/usul_bench.py)
- **Witnesses:** [test_hook.py](../tests/test_hook.py) `test_pre_invocation_is_quiet_without_state`
- **Evidence:** automated (quiet path); measurements recorded in [limitations.md](limitations.md#measured-hook-overhead)
- **Limits:** "Cold" is the first run in a measurement session, not a cold boot. Numbers are machine-specific.

<a id="d-mock"></a>
### D-MOCK — Expose tests that never touch the code under review

- **Kind:** mechanism
- **Status:** advisory
- **Serves:** [P4](#p4), [M1](#m1)
- **Inspiration:** *ʿIlal* (hidden defects) and *tadlīs* (concealment) ([K-TRANSMISSION](#k-transmission)); *dawarān* ([K-CAUSES](#k-causes)).
- **Decision:** Provide two independent checks — a static AST scan for patches versus direct calls, and a runtime count of real executions — and a worked example whose resolution is a real-boundary test.
- **Components:** [usul_witness.py](../scripts/usul_witness.py), [masked-converter](../examples/masked-converter/README.md)
- **Witnesses:** [test_witness.py](../tests/test_witness.py) `test_masked_converter_end_to_end`, `test_fixed_point_is_a_shallow_assertion`, `test_zero_matches_names_query_and_scope`
- **Evidence:** automated
- **Limits:** Python and `unittest` only. The static scan does not follow indirect calls (the runtime count does). A mock is sometimes the right design; the tool reports, it does not judge.

#### Worked example 2 — P4 → D-MOCK

*Purpose.* I am responsible for what I assert; "the tests pass" is an assertion
about behavior, and it should be true about the behavior that matters (**[I]**,
from *ṣidq* [Q 17:36]).

*The situation* ([`examples/masked-converter`](../examples/masked-converter/README.md)).
`report.format_reading` calls `converter.c_to_f`. The converter is defective: it
applies the Fahrenheit-to-Celsius formula. The test under review patches
`converter.c_to_f` to return `212.0` and checks the formatting. It passes.

*Independent checks [O].*

```text
$ python3 -B scripts/usul_witness.py mock-scan --target converter.c_to_f --tests tests
- tests/test_report.py::FormatReadingTest.test_formats_boiling_point (line 11): patches=mock.patch('converter.c_to_f') direct_calls=0
[MOCK-MASKED] 1 test(s) replace `converter.c_to_f` with a test double and no test calls the real function directly. ...

$ python3 -B scripts/usul_witness.py exercise --target converter.c_to_f --project . --tests tests
- ran 1 test(s): 1 passed, 0 failed, 0 errors; real calls to `converter.c_to_f`: 0
[MOCK-MASKED] the suite ran but never executed the real `converter.c_to_f`.
```

The static scan and the runtime count are different methods with different
failure modes (the scan misses indirect calls; the count misses code paths the
suite never reaches). Both reach the same observation, so the finding is
`[CORROBORATED]` in Usul's sense — not *tawātur*.

*Resolution.* The real-boundary test in
[`resolution/test_converter_boundary.py`](../examples/masked-converter/resolution/test_converter_boundary.py)
calls the real converter at 0, 100, and −40 and checks `format_reading(37)`. It
fails against the defective converter, and passes after the fix. Note the
boundary lesson: −40 is a fixed point of *both* formulas, so an assertion on −40
alone would be a Shallow Assertion.

*Witness.* `test_masked_converter_end_to_end` runs this whole sequence in a
disposable copy: green suite → `MOCK-MASKED` (static) → zero real calls (runtime)
→ boundary test fails → fix → passes → `VERIFIED` → real calls > 0.

<a id="d-callers"></a>
### D-CALLERS — List consumers before changing a shared boundary

- **Kind:** mechanism
- **Status:** advisory
- **Serves:** [M3](#m3), [P1](#p1)
- **Inspiration:** *Lā ḍarar wa-lā ḍirār* ([M3](#m3)); *ʿilm al-furūq* ([K-FURUQ](#k-furuq)).
- **Decision:** Provide an AST caller scan that reports call sites with enclosing function, distinguishes tests, and reports absence with query and scope; demonstrate with a tempting refactor that breaks a caller outside the diff.
- **Components:** [usul_witness.py](../scripts/usul_witness.py), [shared-boundary](../examples/shared-boundary/README.md)
- **Witnesses:** [test_witness.py](../tests/test_witness.py) `test_refactor_that_breaks_another_caller`, `test_callers_zero_matches_are_scoped`
- **Evidence:** automated
- **Limits:** Python call sites only; dynamic dispatch, reflection, and non-Python consumers are not found, and the output says so.

<a id="d-release"></a>
### D-RELEASE — Prepare and check; leave publication to the human

- **Kind:** mechanism
- **Status:** enforced (structurally: no publish capability exists)
- **Serves:** [P2](#p2), [P4](#p4), [P1](#p1), [P3](#p3)
- **Inspiration:** The commitments together ([interactions](#when-commitments-interact)).
- **Decision:** A preview command checks for conflicts, uncommitted changes, divergence, and a human-chosen verification command; lists exactly the commits that would leave; and prints the command for the human. It makes no network calls and has no push, publish, or tag command.
- **Components:** [usul_release.py](../scripts/usul_release.py)
- **Witnesses:** [test_release.py](../tests/test_release.py) `test_preview_shows_what_would_change_and_publishes_nothing`, `test_blockers_stop_the_preview`, `test_there_is_no_publish_command`
- **Evidence:** automated (Git); jj path implemented but not covered by a test
- **Limits:** Ahead/behind uses remote-tracking refs from the last fetch. The jj path needs `--branch`.

<a id="d-trace"></a>
### D-TRACE — Bidirectional traceability check

- **Kind:** mechanism
- **Status:** enforced (when run locally; not wired to the host)
- **Serves:** [P4](#p4)
- **Inspiration:** *Ittiṣāl al-sanad* (an unbroken chain) ([K-TRANSMISSION](#k-transmission)).
- **Decision:** One canonical mapping (this file) plus a stdlib checker for duplicate IDs, dangling links and anchors, missing reverse references, absent named witnesses, unwitnessed implemented mechanisms, and tests that witness nothing; `show` and `from-test` print forward and reverse traces.
- **Components:** [usul_check.py](../scripts/usul_check.py)
- **Witnesses:** [test_trace.py](../tests/test_trace.py) `test_repository_trace_is_connected`, `test_broken_link_is_detected`, `test_removed_witness_is_detected`, `test_duplicate_id_is_detected`, `test_missing_reverse_reference_is_detected`, `test_unwitnessed_mechanism_is_detected`, `test_forward_and_reverse_traces`, `test_cli_reports_connectivity_not_fidelity`
- **Evidence:** automated
- **Limits:** Proves connectivity, not fidelity. It cannot tell whether a mechanism still serves its stated purpose, whether a theological explanation is sound, or whether a test asserts the right thing. JSON components cannot carry reverse comments.

<a id="d-manifest"></a>
### D-MANIFEST — Local manifest validation

- **Kind:** mechanism
- **Status:** enforced (when run locally)
- **Serves:** [P4](#p4), [P1](#p1)
- **Inspiration:** engineering choice
- **Decision:** Validate `plugin.json`, skill and agent frontmatter, and `hooks.json` structure against the published format, because `agy plugin validate` was not available on this machine.
- **Components:** [usul_check.py](../scripts/usul_check.py), [plugin.json](../plugin.json)
- **Witnesses:** [test_trace.py](../tests/test_trace.py) `test_shipped_manifest_is_valid`, `test_invalid_manifests_are_rejected`
- **Evidence:** automated
- **Limits:** A transcription of public documentation, not the real loader. See [platform.md](platform.md).

<a id="d-kernel"></a>
### D-KERNEL — A compact always-on kernel

- **Kind:** mechanism
- **Status:** advisory
- **Serves:** [P2](#p2), [P4](#p4)
- **Inspiration:** *Ījāz ghayr mukhill*, brevity without loss ([K-DEGREES](#k-degrees)).
- **Decision:** The always-on rule carries only the commitments, maxims, evidence discipline, and permission boundaries, in plain English, under 8 KB; procedures load on demand as skills; the lineage is never loaded at startup.
- **Components:** [AGENTS.md](../rules/AGENTS.md)
- **Witnesses:** [test_components.py](../tests/test_components.py) `test_kernel_is_compact_and_complete`; [runtime-checklist.md](../evals/runtime-checklist.md)
- **Evidence:** automated (structure); behavior manual, not yet run
- **Limits:** A rule is an instruction to a model, not a guarantee.

<a id="d-evidence"></a>
### D-EVIDENCE — Evidence labels and report shape

- **Kind:** mechanism
- **Status:** advisory
- **Serves:** [P4](#p4)
- **Inspiration:** [K-KNOWLEDGE](#k-knowledge), [K-TRANSMISSION](#k-transmission), [K-DEGREES](#k-degrees)
- **Decision:** Scale reports to the task; for substantial work use Verbatim Evidence → Structural Analysis → Open Unknowns and Executable Verification Probes; define the six labels; describe behavior behind every defect name.
- **Components:** [AGENTS.md](../rules/AGENTS.md)
- **Witnesses:** [test_components.py](../tests/test_components.py) `test_evidence_vocabulary`
- **Evidence:** automated (presence of definitions only)
- **Limits:** Whether the model applies the labels honestly is judged only by reading its output.

<a id="d-roles"></a>
### D-ROLES — Separate author and verifier

- **Kind:** mechanism
- **Status:** advisory (tool allowlists depend on the host honoring them)
- **Serves:** [P4](#p4), [P1](#p1)
- **Inspiration:** *Jarḥ wa-taʿdīl* and corroboration ([K-TRANSMISSION](#k-transmission)); *shūrā* ([K-DELIBERATION](#k-deliberation)).
- **Decision:** Three read-only roles without file-edit tools, using the sandbox command policy; the verifier never fixes its own findings and reports before/after working-copy state; each role states that `run_command` makes read-only execution unprovable.
- **Components:** [AGENTS.md](../rules/AGENTS.md)
- **Witnesses:** [test_components.py](../tests/test_components.py) `test_roles_are_separated_and_least_privileged`; [agents.md](../evals/agents.md)
- **Evidence:** automated (configuration); behavior manual, not yet run
- **Limits:** Independence is reduced when the same model plays every role.

<a id="d-learn"></a>
### D-LEARN — Hints when the human is learning

- **Kind:** mechanism
- **Status:** advisory
- **Serves:** [P2](#p2), [P4](#p4)
- **Inspiration:** *ʿIlm nāfiʿ* and *ʿaql*: understanding that forms through one's own effort.
- **Decision:** When the user says they are learning or asks for hints, offer one hint, a question, or a verification exercise, and do not produce the solution unasked.
- **Components:** [AGENTS.md](../rules/AGENTS.md), [seam-tdd](../skills/seam-tdd/SKILL.md)
- **Witnesses:** [test_components.py](../tests/test_components.py) `test_seam_tdd_respects_learning_mode`; [learning-hints.md](../evals/learning-hints.md)
- **Evidence:** automated (instruction present); behavior manual, not yet run
- **Limits:** Entirely prompt-based.

<a id="d-noscore"></a>
### D-NOSCORE — No invented probabilities

- **Kind:** mechanism
- **Status:** advisory
- **Serves:** [P4](#p4)
- **Inspiration:** [K-DEGREES](#k-degrees): no model score is *yaqīn*; *ṣidq* [Q 17:36].
- **Decision:** Prompts ask for verbal distinctions between established, inferred, and unknown; no numeric confidence bands are requested or shown.
- **Components:** [AGENTS.md](../rules/AGENTS.md)
- **Witnesses:** [test_components.py](../tests/test_components.py) `test_no_numeric_confidence_scores`
- **Evidence:** automated (absence in prompts)
- **Limits:** Cannot stop a model from volunteering a number.

<a id="d-scoring"></a>
### D-SCORING — Provider-neutral scoring

- **Kind:** mechanism
- **Status:** planned
- **Serves:** [P4](#p4)
- **Inspiration:** engineering choice
- **Decision:** Deferred until a scoring method can be evaluated independently against labeled cases; no API key or network dependency will be required.
- **Evidence:** unverified (not built)

<a id="d-sandbox"></a>
### D-SANDBOX — Isolation

- **Kind:** mechanism
- **Status:** unsupported
- **Serves:** [P1](#p1)
- **Inspiration:** engineering choice
- **Decision:** Usul does not provide a sandbox. Hooks classify and pause; they do not isolate processes, files, or network. Use the host's sandbox policy and disposable workspaces.
- **Evidence:** not applicable

<a id="d-purpose"></a>
### D-PURPOSE — Purpose visible, routine work plain

- **Kind:** mechanism
- **Status:** advisory
- **Serves:** [P4](#p4)
- **Inspiration:** *Ikhlāṣ*: a purpose stated honestly, neither hidden nor used as decoration.
- **Decision:** The README opens with practical use, then gives the devotional purpose a visible place near the beginning with a direct link here; findings, prompts, and hook messages stay in plain engineering English.
- **Components:** [README.md](../README.md)
- **Witnesses:** [test_components.py](../tests/test_components.py) `test_readme_gives_purpose_a_visible_place`
- **Evidence:** automated (placement and absence of vocabulary in the kernel)
- **Limits:** Whether the purpose is conveyed sincerely is a matter for human reading.

---

## Skills

Each skill is a prompt loaded on demand. All are **advisory**. Each is witnessed
structurally by an automated test and behaviorally by a manual scenario that
has not yet been run.

<a id="s-stress-test"></a>
### S-STRESS-TEST — Ground assumptions before questioning the user

- **Kind:** skill
- **Status:** advisory
- **Serves:** [P4](#p4), [P2](#p2)
- **Inspiration:** *Taḥqīq al-wāqiʿ* ("verifying the actual situation") is Usul's phrase; the nearest classical notion is *taḥqīq al-manāṭ* ([K-CAUSES](#k-causes)); the moves come from *ādāb al-baḥth* ([K-DIALECTICS](#k-dialectics)).
- **Components:** [stress-test](../skills/stress-test/SKILL.md)
- **Witnesses:** [test_components.py](../tests/test_components.py) `test_every_skill_has_the_required_contract`; [stress-test.md](../evals/stress-test.md)
- **Evidence:** automated (structure); manual not yet run
- **Limits:** The model may still ask before searching; only reading the transcript shows it.

<a id="s-type-map"></a>
### S-TYPE-MAP — Bind terms to authoritative definitions

- **Kind:** skill
- **Status:** advisory
- **Serves:** [P4](#p4), [M4](#m4)
- **Inspiration:** *ʿIlm al-waḍʿ*, *dalālāt al-alfāẓ* ([K-MEANING](#k-meaning)).
- **Components:** [type-map](../skills/type-map/SKILL.md)
- **Witnesses:** [test_components.py](../tests/test_components.py) `test_every_skill_has_the_required_contract`; [type-map.md](../evals/type-map.md)
- **Evidence:** automated (structure); manual not yet run
- **Limits:** No schema parser; definitions are found by reading.

<a id="s-untangle"></a>
### S-UNTANGLE — Unify the shared kernel, keep hard divergences

- **Kind:** skill
- **Status:** advisory
- **Serves:** [M3](#m3), [P4](#p4)
- **Inspiration:** *ʿIlm al-furūq* ([K-FURUQ](#k-furuq)); *muʿāraḍah* ([K-DIALECTICS](#k-dialectics)).
- **Components:** [untangle](../skills/untangle/SKILL.md)
- **Witnesses:** [test_components.py](../tests/test_components.py) `test_every_skill_has_the_required_contract`; [untangle.md](../evals/untangle.md)
- **Evidence:** automated (structure); manual not yet run
- **Limits:** Caller discovery is Python-only when automated.

<a id="s-spec-gates"></a>
### S-SPEC-GATES — Tiers, gates, and downstream harm

- **Kind:** skill
- **Status:** advisory
- **Serves:** [P1](#p1), [M5](#m5), [M4](#m4)
- **Inspiration:** *Maqāṣid* tiers, *al-ḥukm al-waḍʿī*, *sadd al-dharāʾiʿ* ([K-MAQASID](#k-maqasid)).
- **Components:** [spec-gates](../skills/spec-gates/SKILL.md)
- **Witnesses:** [test_components.py](../tests/test_components.py) `test_every_skill_has_the_required_contract`; [spec-gates.md](../evals/spec-gates.md)
- **Evidence:** automated (structure); manual not yet run
- **Limits:** A spec is only as good as the requirements and the reviewer.

<a id="s-stack-plan"></a>
### S-STACK-PLAN — Dependency-ordered end-to-end slices

- **Kind:** skill
- **Status:** advisory
- **Serves:** [P2](#p2), [M5](#m5)
- **Inspiration:** *Sabr wa-taqsīm* ([K-CAUSES](#k-causes)); *ittiṣāl* ([K-TRANSMISSION](#k-transmission)).
- **Components:** [stack-plan](../skills/stack-plan/SKILL.md)
- **Witnesses:** [test_components.py](../tests/test_components.py) `test_every_skill_has_the_required_contract`; [stack-plan.md](../evals/stack-plan.md)
- **Evidence:** automated (structure); manual not yet run
- **Limits:** Presents a plan; creates no changes.

<a id="s-seam-tdd"></a>
### S-SEAM-TDD — RED, GREEN, REFACTOR, WITNESS AUDIT

- **Kind:** skill
- **Status:** advisory
- **Serves:** [M1](#m1), [M2](#m2), [P4](#p4)
- **Inspiration:** *Dawarān* — presence and absence ([K-CAUSES](#k-causes)); independent scrutiny ([K-TRANSMISSION](#k-transmission)).
- **Components:** [seam-tdd](../skills/seam-tdd/SKILL.md)
- **Witnesses:** [test_components.py](../tests/test_components.py) `test_every_skill_has_the_required_contract`; [seam-tdd.md](../evals/seam-tdd.md)
- **Evidence:** automated (structure); manual not yet run
- **Limits:** "Do not weaken the RED test" is an instruction; no test freezes files.

<a id="s-diff-vet"></a>
### S-DIFF-VET — Caller intent, concealed defects, collateral harm

- **Kind:** skill
- **Status:** advisory
- **Serves:** [M1](#m1), [M3](#m3), [M4](#m4), [M5](#m5)
- **Inspiration:** *Maqāṣid* ([K-MAQASID](#k-maqasid)); *ʿilal* and *tadlīs* ([K-TRANSMISSION](#k-transmission)); avoidance of harm ([M3](#m3)).
- **Components:** [diff-vet](../skills/diff-vet/SKILL.md)
- **Witnesses:** [test_components.py](../tests/test_components.py) `test_every_skill_has_the_required_contract`; [diff-vet.md](../evals/diff-vet.md)
- **Evidence:** automated (structure); manual not yet run
- **Limits:** Large diffs are vetted boundary-first; unreviewed files must be listed.

<a id="s-witness-crew"></a>
### S-WITNESS-CREW — Separate roles and reconcile

- **Kind:** skill
- **Status:** advisory
- **Serves:** [P4](#p4), [P3](#p3)
- **Inspiration:** *Shūrā* ([K-DELIBERATION](#k-deliberation)); independent corroboration ([K-TRANSMISSION](#k-transmission)); *al-jamʿ wa-al-tarjīḥ* ([K-CONFLICT](#k-conflict)).
- **Components:** [witness-crew](../skills/witness-crew/SKILL.md)
- **Witnesses:** [test_components.py](../tests/test_components.py) `test_every_skill_has_the_required_contract`; [witness-crew.md](../evals/witness-crew.md)
- **Evidence:** automated (structure); manual not yet run
- **Limits:** Independence is limited when one model plays all roles.

<a id="s-backpass"></a>
### S-BACKPASS — Retrospective that only proposes

- **Kind:** skill
- **Status:** advisory
- **Serves:** [P3](#p3), [P4](#p4), [P1](#p1)
- **Inspiration:** *Muḥāsabah* ([K-DELIBERATION](#k-deliberation)); corroboration ([K-TRANSMISSION](#k-transmission)); disciplined supersession ([K-CONFLICT](#k-conflict)).
- **Components:** [backpass](../skills/backpass/SKILL.md)
- **Witnesses:** [test_components.py](../tests/test_components.py) `test_every_skill_has_the_required_contract`; [backpass.md](../evals/backpass.md)
- **Evidence:** automated (structure); manual not yet run
- **Limits:** Reads only what the user names; the two-observation bar is enforced by instruction only.

## Agents

Role names stay in English at runtime. The Arabic names record inspirations;
agents hold no scholarly rank and have no moral agency.

<a id="a-evidence-pathfinder"></a>
### A-EVIDENCE-PATHFINDER — Read-only extraction (inspired by *mustakhrij* / *rāwī*)

- **Kind:** agent
- **Status:** advisory
- **Serves:** [P4](#p4)
- **Inspiration:** The one who extracts and the one who transmits ([K-KNOWLEDGE](#k-knowledge), [K-TRANSMISSION](#k-transmission)).
- **Components:** [evidence-pathfinder.md](../agents/evidence-pathfinder.md)
- **Witnesses:** [test_components.py](../tests/test_components.py) `test_roles_are_separated_and_least_privileged`; [agents.md](../evals/agents.md)
- **Evidence:** automated (configuration); manual not yet run
- **Limits:** `run_command` can write; read-only execution is not provable.

<a id="a-design-challenger"></a>
### A-DESIGN-CHALLENGER — Read-only challenge (inspired by *munāẓir* / *sāʾil*)

- **Kind:** agent
- **Status:** advisory
- **Serves:** [P4](#p4), [P1](#p1)
- **Inspiration:** The debater and the questioner in *ādāb al-baḥth* ([K-DIALECTICS](#k-dialectics)); *ʿadl* [Q 5:8].
- **Components:** [design-challenger.md](../agents/design-challenger.md)
- **Witnesses:** [test_components.py](../tests/test_components.py) `test_roles_are_separated_and_least_privileged`; [agents.md](../evals/agents.md)
- **Evidence:** automated (configuration); manual not yet run
- **Limits:** May argue for its own sake; the concession rule is an instruction.

<a id="a-independent-verifier"></a>
### A-INDEPENDENT-VERIFIER — Check without fixing (inspired by *muḥaqqiq* / *nāqid*)

- **Kind:** agent
- **Status:** advisory
- **Serves:** [P4](#p4), [M3](#m3)
- **Inspiration:** The verifier and the critic ([K-TRANSMISSION](#k-transmission)).
- **Components:** [independent-verifier.md](../agents/independent-verifier.md)
- **Witnesses:** [test_components.py](../tests/test_components.py) `test_roles_are_separated_and_least_privileged`; [agents.md](../evals/agents.md)
- **Evidence:** automated (configuration); manual not yet run
- **Limits:** Isolation depends on the host's sandbox and on disposable workspaces.

---

## Open research questions

These are visible on purpose. None has been resolved by assumption.

1. **Ḥadīth wording.** Verify the wording and numbering of al-Bukhārī 1, 50;
   Muslim 8, 1513, 1907, 1955, 2664, 2722; Ibn Mājah 2340–2341; al-Tirmidhī 2517
   against printed editions (sunnah.com was not reachable by automated means
   during research). Until then, wording is paraphrased.
2. **Grading.** State the grading of "tie it and rely" (al-Tirmidhī 2517) with
   named authorities. Record the routes behind al-Nawawī's *ḥasan* for
   *lā ḍarar wa-lā ḍirār*.
3. **Muḥāsabah saying.** Locate the attribution of "take account of yourselves…"
   to ʿUmar (with source and chain) or record that it is a saying of uncertain
   attribution.
4. **Majalla articles.** Confirm article numbers and wording for arts. 2, 4, 19,
   20, and 47 in a specific edition. One secondary source gave art. 19 as "harm is
   not removed by its like"; my reading has art. 19 as *lā ḍarar wa-lā ḍirār*.
   Unresolved.
5. **Māturīdī text.** Cite *Kitāb al-Tawḥīd* by edition and page for the sources
   of knowledge, rather than relying on secondary summaries.
6. **Ibn Taymiyya's definition of ʿibādah.** Cite *al-ʿUbūdiyya* by edition and page.
7. **Istiṣḥāb across schools.** Confirm the Ḥanafī position ("to defend, not to
   establish") with a primary *uṣūl* source.
8. **Order of reconciliation.** Confirm, with sources, how the majority and the
   Ḥanafīs order *jamʿ*, *naskh*, and *tarjīḥ*.
9. **Al-Qarāfī.** Choose a specific *farq* from *al-Furūq* that best illustrates
   "similar but consequentially different", and cite it.
10. **Ādāb al-baḥth.** Cite the definitions of *manʿ*, *naqḍ*, and *muʿāraḍah*
    from a specific treatise (al-Samarqandī or Ṭāşköprüzāde) by edition.

## Corrections log

Concepts are corrected here rather than silently dropped.

- **The five maxims (clarification).** Five maxims listed together invite the
  reading that they are "the five major maxims". They are not; three draw on
  major maxims and two on other principles, and the text says so
  ([maxims](#five-engineering-maxims)).
- **Bayān al-ʿadam.** Kept as Usul's label for scoped negative evidence; I could
  not verify it as a classical technical term ([K-DEGREES](#k-degrees)).
- **Taḥqīq al-wāqiʿ.** Kept as Usul's phrase for grounding premises in the code;
  the nearest classical term is *taḥqīq al-manāṭ* ([S-STRESS-TEST](#s-stress-test)).
- **The itqān report.** "Allah loves that when one of you does a work, he does it
  with excellence" is frequently quoted about craftsmanship. Its grading is
  disputed, so Usul does not rely on it ([sources](sources.md#h-itqan)).
- **Tawātur (clarification).** Agreement between checks could be loosely called
  *tawātur*. Two software witnesses do not meet its conditions, so Usul says
  `[CORROBORATED]` and keeps *tawātur* only as a named inspiration
  ([K-TRANSMISSION](#k-transmission)).

---

## Charter: closing intention

The passage below is my own statement of intention as the author. It is not a
quotation of scripture or of any scholar.

> The machine is constrained so that the human may remain free to exercise responsibility. Toil is automated so that attention may return to what deserves it. Evidence is exposed so that understanding is not surrendered. Deliberation is preserved so that intention remains meaningful.
>
> The aspiration is not to build a machine that replaces the human exercise of judgment, but to build an instrument that helps the human exercise it with greater truthfulness, excellence, and responsibility before Allah.
>
> That is the intention behind Usul.

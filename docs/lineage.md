# Lineage — authorial charter and working design record

<!-- Charter sections (marked "Charter") change only with explicit author approval.
     Automation may propose changes to them; it may not make them. -->

This document has two kinds of sections.

- **Charter** sections state my intention as the author. They change only with
  my explicit author approval. Automation, including this plugin's
  [`backpass`](../skills/backpass/SKILL.md) skill, may propose wording; it may
  not apply it ([MECH-CHARTER](#mech-charter)).
- **Design record** sections (commitments, maxims, methods, mechanisms, skills,
  agents) connect each engineering decision to its reason, to the files that
  implement it, to the tests or evaluations that witness it, and to its limits.
  They change with the code through ordinary review.

Every entry has a stable ID and anchor (`COMMIT-*`, `MAXIM-*`, `METHOD-*`, `MECH-*`, `SKILL-*`, `AGENT-*`). Components
link back to their entry; [`scripts/usul_check.py`](../scripts/usul_check.py)
checks both directions ([MECH-TRACE](#mech-trace)). That check proves connectivity, not
fidelity. Each entry should therefore be read against one maintenance question:

> **What human good does this mechanism protect, and what behavior would betray
> that purpose even if its tests stayed green?**

## Contents

- [Charter: intention](#charter-intention) · [Key concepts](#key-concepts-in-their-own-context-first)
- [Commitments](#commitments) (`COMMIT-*`) · [Five engineering maxims](#five-engineering-maxims) (`MAXIM-*`)
- [Methodological map](#methodological-map) (`METHOD-*`) · [Mechanisms](#mechanisms) (`MECH-*`)
- [Skills](#skills) (`SKILL-*`) · [Agents](#agents) (`AGENT-*`)
- [Open research questions](#open-research-questions) · [Corrections log](#corrections-log) · [Closing intention](#charter-closing-intention)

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
([COMMIT-TOIL](#commit-toil)) exists for it.

But freedom *from* is only half of the matter, and on its own it can do harm.
Attention released from toil is easily captured again by more toil, by
distraction, or by the belief that faster output is a better life. The
intention is to free a person *for* something: for worship, for knowledge, for
family, for judgment, and for service. A tool cannot supply that orientation.
It can only avoid stealing the time and attention in which that life is lived,
and avoid training its user to surrender judgment.

Two design consequences follow. First, consequential decisions stay with the
human ([COMMIT-FRICTION](#commit-friction)), because judgment is part of what a person is freed *for*, not
a chore to be removed. Second, some effort is not toil. When I am learning, the
effort is how understanding forms, so Usul offers a hint or an exercise instead
of doing the whole task unasked ([MECH-LEARN](#mech-learn)).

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
consequential act, rather than acting on their behalf ([COMMIT-FRICTION](#commit-friction)).

**Ikhlāṣ.** Sincerity: doing a deed for Allah and not to be seen or praised
**[S]**. *Relation [I]:* engineering done for appearances (badges, coverage
numbers, the theater of rigor) is the failure Usul is designed against. A test
that is green but proves nothing is an appearance ([MECH-MOCK](#mech-mock)). *Limit:*
sincerity is a state of the heart; no checker measures it.

**Amānah.** Trust: what is placed in one's care, to be returned to its rightful
owner. "Indeed, Allāh commands you to render trusts to whom they are due and
when you judge between people to judge with justice." **[Q 4:58]**
*Relation [A]:* a user's repository, data, secrets, and time are entrusted to
the tool and to me ([COMMIT-CONSTRAINTS](#commit-constraints)). *Limit:* technical safeguards do not discharge a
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
acting: pre-mortems, blast-radius checks ([MAXIM-CALLERS](#maxim-callers), [SKILL-SPEC-GATES](#skill-spec-gates)).
*Limit:* consequence analysis is prudence; *taqwā* is far more than prudence.

**Taklīf.** The placing of moral and legal responsibility on an accountable
person (*mukallaf*), which presupposes sound intellect and maturity **[S]**.
*Relation [I]:* a model is not *mukallaf*. Responsibility for what is asserted
and done stays with the human, so consequential choices are returned to them
([COMMIT-FRICTION](#commit-friction), [COMMIT-EVIDENCE](#commit-evidence)).

**Ikhtiyār.** Choice, volition. *Relation [A]:* a real choice requires knowing
what is being chosen and being free to refuse. Usul's pause shows the action,
scope, consequence, alternative, and reversibility, and declining costs nothing
([MECH-APPROVAL](#mech-approval)).

**Ṣidq.** Truthfulness, in speech and in conduct. "And do not pursue that of
which you have no knowledge. Indeed, the hearing, the sight and the heart — about
all those [one] will be questioned." **[Q 17:36]** *Relation [A]:* do not present
inference as observation; do not invent probabilities ([COMMIT-EVIDENCE](#commit-evidence),
[MECH-NOSCORE](#mech-noscore)).

**ʿAdl.** Justice: giving each thing its due. "…do not let the hatred of a
people prevent you from being just. Be just; that is nearer to righteousness."
**[Q 5:8]** *Relation [A]:* do not push risk onto someone else for convenience
([COMMIT-CONSTRAINTS](#commit-constraints)); report fairly on a design you dislike, and concede when it holds
([AGENT-DESIGN-CHALLENGER](#agent-design-challenger)).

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
waste, nor the user's for the tool to waste ([COMMIT-TOIL](#commit-toil)).

**ʿAql.** Intellect: the faculty by which a person understands and is held
accountable **[S]**. *Relation [A]:* protect understanding. A tool that trains
its user to accept verdicts without evidence erodes the faculty it should serve
([COMMIT-EVIDENCE](#commit-evidence)).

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
([SKILL-BACKPASS](#skill-backpass)). *Limit:* the reckoning is the human's; the tool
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

One thesis — **constrain the machine, automate the toil, free the human** — expressed as four commitments:

- **Constrain the machine** → [COMMIT-CONSTRAINTS](#commit-constraints) (*amānah*, *ʿadl*)
- **Automate the toil** → [COMMIT-TOIL](#commit-toil) (*waqt*, *ʿaql*, *ʿilm nāfiʿ*)
- **Free the human (agency)** → [COMMIT-FRICTION](#commit-friction) (*niyyah*, *ikhtiyār*, *taklīf*)
- **Free the human (truth)** → [COMMIT-EVIDENCE](#commit-evidence) (*ḥawāss*, *khabar*, *ʿaql*; *ṣidq*, *tathabbut*)

They are short in the [kernel](../rules/AGENTS.md); here they are developed. When commitments interact, the trade-off is made explicit. More autonomy is not the success metric.

### <a id="commit-constraints"></a>COMMIT-CONSTRAINTS — Hard System Constraints

- **Commitment:** Enforce safety, integrity, confidentiality, and explicit failure boundaries in code where possible—not promises or goodwill.
- **Inspiration:** *Amānah* and *ʿadl* [Q 4:58, 5:8]; avoiding *ẓulm* (wrongdoing, putting a thing where it does not belong), *khiyānah* (betrayal of trust), exploitation, and deceptive uncertainty.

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

**Limits.** Hooks are not a sandbox ([MECH-SANDBOX](#mech-sandbox)); a hook that
crashes or times out fails open in the host. "In code where possible" is a real
qualifier.

**Ruled out.** A "fast mode" that auto-approves `git push --force` whenever
tests pass; telemetry that records full commands (which may contain tokens) to
"improve classification".

### <a id="commit-toil"></a>COMMIT-TOIL — Zero Mechanical Toil

- **Commitment:** Automate repetitive checks and evidence gathering to protect time and attention, while keeping formative effort when someone is learning.
- **Inspiration:** Stewardship of *waqt* [Q 103] and *ʿaql* in pursuit of *ʿilm nāfiʿ* [H Muslim 2664].

**Meaning for me [I].** Hours spent re-running checks by hand are hours not
spent in worship, with family, in study, in reflection, or in service. A tool
that handles the repetition returns them.

**Preserving formative effort.** Not all effort is toil. When I say I am
learning, the struggle is how understanding forms. The harness then offers a
hint, a question, or a verification exercise, not the finished answer
([MECH-LEARN](#mech-learn)).

**Consequences [O].** Harmless reads get no prompt. The workspace is anchored
automatically. Post-edit advisories appear once, not on every call. Hook warm
latency is measured, not assumed.

**Limits.** Automation can create new toil (noisy prompts, false alarms). The
unknown-command prompt ([MECH-UNKNOWN](#mech-unknown)) is a deliberate cost paid to
COMMIT-CONSTRAINTS, and it is named as such.

**Ruled out.** Requiring the human to re-run five checks before every commit;
solving a learner's exercise because it is faster.

### <a id="commit-friction"></a>COMMIT-FRICTION — Deliberate Friction

- **Commitment:** Keep consequential choices in human hands through a calm, informed pause—never silent defaults, coercion, or carried-over consent.
- **Inspiration:** *Niyyah* [H Bukhārī 1], *ikhtiyār*, *taklīf*, *shūrā* [Q 42:38], *tabayyun* [Q 49:6].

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

### <a id="commit-evidence"></a>COMMIT-EVIDENCE — Evidence Over Opaque Answers

- **Commitment:** Separate observation, report, and inference; expose inspectable evidence, uncertainty, and reproducible checks—never opaque verdicts or invented probabilities.
- **Inspiration:** *Ḥawāss*, *khabar*, and *ʿaql* ([METHOD-KNOWLEDGE](#method-knowledge)); *ṣidq* [Q 17:36], *amānah*, *tathabbut* (verification before acceptance), *tawaqquf* (suspending judgment when evidence is insufficient).

**Meaning for me [I].** I am responsible for what I assert. A persuasive verdict
I cannot inspect asks me to assert something I do not know. Evidence protects
both my understanding and my honesty.

**Consequences [O].** Findings carry file and line, verbatim excerpts, evidence
labels, and probes that can be re-run. Absence is reported with its query and
scope. A passing test that never exercises the code under review is reported
as `[MOCK-MASKED]`.

**Limits.** Evidence can be misread. The labels are disciplines for the model,
enforced only by prompts ([MECH-EVIDENCE](#mech-evidence) is advisory).

**Ruled out.** A single "Confidence: 92%" verdict in place of evidence; a review
that says "looks good" without naming what was checked.

### When commitments interact

**Worked interaction: preparing a release.** Preparing and checking a release
automatically serves COMMIT-TOIL. Showing exactly which commits would leave the machine
serves COMMIT-EVIDENCE. Refusing to proceed over conflicts or a failing verification serves
COMMIT-CONSTRAINTS. Leaving the push itself to the human serves COMMIT-FRICTION. The release helper does all
four and has no publish command ([MECH-RELEASE](#mech-release)).

**Named trade-off: unknown commands.** Asking about an unclassified command costs
time (COMMIT-TOIL) to avoid silently authorizing something consequential (COMMIT-CONSTRAINTS). Usul pays
that cost and says so ([MECH-UNKNOWN](#mech-unknown)).

---

## Five engineering maxims

These are **five selected engineering maxims**, chosen for this harness. They
are **not** the canonical five major legal maxims (*al-qawāʿid al-kubrā*), which
are commonly listed as: matters are judged by their purposes; certainty is not
removed by doubt; hardship brings ease; harm is removed; and custom is
authoritative **[S]** ([sources](sources.md#w-suyuti)). MAXIM-INTENT, MAXIM-BASELINE, and part of MAXIM-CALLERS
draw on three of those; MAXIM-DERIVED and MAXIM-PREREQS draw on other principles.

### <a id="maxim-intent"></a>MAXIM-INTENT — Intent governs mechanics

- **Statement:** Verify the caller's contract, not a green check alone.
- **Inspiration:** *Al-umūru bi-maqāṣidihā* ("matters are judged by their purposes"), a major legal maxim grounded in the report on intentions [H Bukhārī 1]; article 2 of the Ottoman *Majalla* [S] ([sources](sources.md#w-majalla)).

**Consequence [A].** A change is judged by whether it serves what its callers
need. Satisfying a test by weakening it, mocking the thing under test, or
suppressing a lint violates the contract even when the check is green.
**Limit.** In jurisprudence the maxim concerns how intention determines the
legal character of acts. "Caller's contract" is an analogy to purpose, not a
claim that code has intentions.

### <a id="maxim-baseline"></a>MAXIM-BASELINE — A verified baseline stands until disproven

- **Statement:** Reproduce before repair or speculative changes.
- **Inspiration:** *Al-yaqīnu lā yazūlu bi-al-shakk* ("certainty is not removed by doubt"), a major maxim, *Majalla* art. 4 [S]; *istiṣḥāb*, the presumption that an established state continues until evidence shows otherwise [S].

**Consequence [A].** Do not rewrite working code, add speculative guards, or
reorder outputs on a hunch. Reproduce the failure at the parent revision first.
**School note.** Schools differ on *istiṣḥāb*'s reach; Ḥanafī jurists are
commonly described as accepting it to defend an existing state rather than to
establish a new right [S] (to verify; [open questions](#open-research-questions)).
**Limit.** A passing test suite is not *yaqīn*. The baseline is "verified" only
to the extent of its evidence.

### <a id="maxim-callers"></a>MAXIM-CALLERS — Zero collateral regression

- **Statement:** Check other callers and hard invariants before changing a shared boundary.
- **Inspiration:** *Lā ḍarar wa-lā ḍirār* ("no harm and no reciprocal harm"), reported in Ibn Mājah (nos. 2340–2341) and in Mālik's *Muwaṭṭaʾ* without a connected chain, graded *ḥasan* by al-Nawawī on the strength of its routes (Forty Ḥadīth, no. 32) [H] ([sources](sources.md#h-no-harm)); *al-ḍararu yuzāl* ("harm is removed"), a major maxim [S].

**Consequence [A].** Fixing one caller must not break another. Before changing a
shared function, list its consumers and run their tests.
**Limit.** The report concerns harm between people. "Regression" is harm only
through the people who depend on the software; the analogy is to that harm, not
to code as a moral patient.

### <a id="maxim-derived"></a>MAXIM-DERIVED — Derived state does not overwrite authoritative state

- **Statement:** Caches, projections, optimistic UI, and secondary sources must not overwrite authoritative values with absent or default values.
- **Inspiration:** *Al-tābiʿu tābiʿ* ("the accessory follows [the principal]"), *Majalla* art. 47 [S] ([sources](sources.md#w-majalla)).

**Consequence [A].** A derived copy follows its source; it does not rule it. A
cache miss that writes `0` over a real balance is the canonical violation.
**Limit.** In jurisprudence the maxim governs how accessories share the ruling of
their principal (for example, what is included in a sale). The engineering use
borrows only the direction of dependence. This is a loose analogy.

### <a id="maxim-prereqs"></a>MAXIM-PREREQS — Necessary prerequisites are part of the change

- **Statement:** Dependencies, migrations, rollback, and verification required for a change's validity belong to the change.
- **Inspiration:** *Mā lā yatimmu al-wājibu illā bihi fa-huwa wājib* ("that without which an obligation cannot be fulfilled is itself obligatory"), a principle of *uṣūl al-fiqh* [S].

**Consequence [A].** A schema change without its migration, or a behavior change
without its test, is incomplete.
**Limit and qualification.** Jurists qualify the principle: it applies to means
within the agent's capacity, and not to conditions on which the obligation
itself depends [S]. The engineering parallel keeps the qualification: MAXIM-PREREQS covers
what this change needs to be valid, not every improvement nearby. That bound is
also what keeps a fix from turning into Symptom Bloat.

---

## Methodological map

These families of classical method are **proposed inspirations to examine**, not
declarations that an engineering practice is the same thing as a scholarly
discipline. Each entry gives at least one practical consequence and the limit of
the analogy.

### <a id="method-knowledge"></a>METHOD-KNOWLEDGE — Sources of knowledge

- **Serves:** [COMMIT-EVIDENCE](#commit-evidence)
- **Inspiration:** In the Māturīdī tradition, al-Nasafī's creed lists three means of knowledge for creatures: sound senses (*al-ḥawāss al-salīma*), the truthful report (*al-khabar al-ṣādiq*), and reason (*al-ʿaql*) [S] ([sources](sources.md#w-nasafi)). Al-Māturīdī's *Kitāb al-Tawḥīd* is described as grounding knowledge in observation, reports, and reasoned reflection [S] ([sources](sources.md#w-maturidi); edition and page to verify).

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

### <a id="method-transmission"></a>METHOD-TRANSMISSION — Transmission and scrutiny

- **Serves:** [COMMIT-EVIDENCE](#commit-evidence)
- **Inspiration:** From the sciences of ḥadīth [S] ([sources](sources.md#w-ibn-salah)): *marātib al-riwāyah* (grades of reports), *ittiṣāl al-sanad* (an unbroken chain), *jamʿ al-ṭuruq* (gathering a report's routes), *tawātur* (transmission by so many that collusion on falsehood is inconceivable), *jarḥ wa-taʿdīl* (critical appraisal of narrators), *ʿilal al-ḥadīth* (hidden defects in apparently sound reports), *tadlīs* (a narrator concealing a gap or weakness in the chain).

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

### <a id="method-degrees"></a>METHOD-DEGREES — Degrees of knowledge

- **Serves:** [COMMIT-EVIDENCE](#commit-evidence)
- **Inspiration:** Discussions of the degrees of apprehension (*marātib al-idrāk*) distinguish *yaqīn* (certainty), *ghalabat al-ẓann* (preponderant belief), *shakk* (evenly balanced doubt), and *wahm* (the weaker possibility), with *tawaqquf* (suspension of judgment) when evidence does not decide [S]. *Ījāz ghayr mukhill*, concision without loss of meaning, is a value from rhetoric (*balāgha*) [S].

**Consequences [A].** Keep certainty, preponderance, doubt, weak possibility, and
abstention distinct in words; say "not established" rather than rounding up.
Report negative evidence with its scope (`[0 MATCHES IN <scope>]`); Usul uses the
label *bayān al-ʿadam* ("making absence explicit") for this, which is **my
phrase**, not a verified classical term. Keep reports brief without dropping
what matters.
**Limit.** No model score is *yaqīn*, and Usul does not emit numeric confidence
bands ([MECH-NOSCORE](#mech-noscore)).

### <a id="method-dialectics"></a>METHOD-DIALECTICS — The etiquette of inquiry and debate

- **Serves:** [COMMIT-EVIDENCE](#commit-evidence), [COMMIT-FRICTION](#commit-friction)
- **Inspiration:** *Ādāb al-baḥth wa-al-munāẓarah* [S] ([sources](sources.md#w-samarqandi)): the questioner's moves include *manʿ* (withholding acceptance of a premise and asking for its proof), *naqḍ* (showing the argument would also prove something false), and *muʿāraḍah* (bringing an opposing argument for the contrary).

**Consequences [A].** `[UNPROVEN PREMISE]` from *manʿ*; `[COUNTEREXAMPLE]` from
*naqḍ*; `[RIVAL DESIGN]` from *muʿāraḍah*. The tradition's purpose is
reaching truth, not winning: the challenger concedes when a design withstands
examination.
**Limit.** *Naqḍ* is closest to its engineering counterpart. *Muʿāraḍah*
establishes a contrary *claim*; a rival *design* is a looser borrowing.

### <a id="method-meaning"></a>METHOD-MEANING — Meaning and inference

- **Serves:** [COMMIT-EVIDENCE](#commit-evidence), [COMMIT-CONSTRAINTS](#commit-constraints)
- **Inspiration:** *Uṣūl al-istidlāl* (principles of inference); *ʿilm al-waḍʿ*, the study of how words are assigned to meanings (associated with al-Ījī's *al-Risāla al-waḍʿiyya*) [S] ([sources](sources.md#w-iji-wad)); *dalālāt al-alfāẓ*, the ways words signify, including *dalālat al-iqtiḍāʾ* (a meaning that must be supplied for the text to be true or valid) in the Ḥanafī classification [S]; the categories *muḥkam* (clear and settled), *mushtarak* (a word with several assigned meanings), and *manqūl* (a word whose meaning was transferred) [S].

**Consequences [A].** Bind important terms to authoritative definitions. Surface
the implicit prerequisite a contract needs to hold (units, nullability, locks)
— the engineering echo of *iqtiḍāʾ*. Notice when one name carries several
meanings, or when a meaning shifted between layers.
**Limit.** Usul does not force a one-to-one taxonomy. "Ambiguous" resembles
*mushtarak* and "shifted" resembles *manqūl*, loosely; a type definition is not
*muḥkam* in the technical sense.

### <a id="method-causes"></a>METHOD-CAUSES — Cases and causes

- **Serves:** [COMMIT-EVIDENCE](#commit-evidence), [COMMIT-CONSTRAINTS](#commit-constraints)
- **Inspiration:** Methods for identifying the operative cause (*ʿillah*) [S]: *sabr wa-taqsīm* (enumerating candidate causes and eliminating), *dawarān* (presence and absence of the ruling with the property), *tanqīḥ al-manāṭ* (isolating the operative condition from incidental ones), *taḥqīq al-manāṭ* (verifying that it obtains in a particular case), and *mafhūm al-mukhālafah* (the contrary implication).

**Consequences [A].** Partition and eliminate (stack-plan). Test presence,
absence, and boundary (seam-tdd). Isolate the condition that matters from
incidental ones. Check the inverted path, not only the satisfied one. Verify a
rule applies in the actual context (stress-test grounds each premise in the code).
**Limits.** Many jurists do not treat *dawarān* alone as decisive proof of a
cause; likewise, co-variation in tests does not establish causation. Ḥanafī
jurists generally do not accept *mafhūm al-mukhālafah* as evidence in scriptural
texts [S] (school-specific); Usul uses inverted cases as something to
*investigate*, not as an inference rule.

### <a id="method-furuq"></a>METHOD-FURUQ — Similarity and difference

- **Serves:** [COMMIT-CONSTRAINTS](#commit-constraints), [COMMIT-EVIDENCE](#commit-evidence)
- **Inspiration:** *Al-ashbāh wa-al-naẓāʾir* (collections of resembling cases, e.g. by al-Suyūṭī and Ibn Nujaym) and *ʿilm al-furūq* (the science of distinctions between cases that look alike), notably al-Qarāfī's *Anwār al-Burūq fī Anwāʾ al-Furūq* [S] ([sources](sources.md#w-qarafi)).

**Consequence [A].** Before unifying two similar implementations, find the
distinction that changes the outcome. Unify the shared kernel; keep the
consequential difference.
**Limit.** Al-Qarāfī distinguishes legal rules and principles; Usul compares code
paths. Which specific *farq* would be the best illustration is an open question.

### <a id="method-maqasid"></a>METHOD-MAQASID — Purposes and conditions

- **Serves:** [COMMIT-CONSTRAINTS](#commit-constraints), [COMMIT-FRICTION](#commit-friction)
- **Inspiration:** *Maqāṣid al-sharīʿah*, with the tiers *ḍarūriyyāt* (necessities), *ḥājiyyāt* (needs), and *taḥsīniyyāt* (refinements), developed by al-Ghazālī and al-Shāṭibī [S] ([sources](sources.md#w-shatibi)); *al-ḥukm al-waḍʿī*, the declaratory rule, including *sabab* (cause), *sharṭ* (condition), and *māniʿ* (impediment) [S]; *ʿazīmah* and *rukhṣah* (the normal rule and the concession) [S]; *sadd al-dharāʾiʿ* (blocking the means to harm), prominent among Mālikī and Ḥanbalī jurists [S].

**Consequences [A].** HARD INVARIANTS > CORE GOALS > POLISH, ranked
lexicographically. Each state change gets a trigger, precondition, and blocker,
and a bounded fallback (a limited exception, not an open door). A pre-mortem
asks how a change could cause harm two steps later.
**Limit.** Engineering tiers and fallbacks are not religious rulings, and a
blocker is not a *māniʿ* in the legal sense.

### <a id="method-conflict"></a>METHOD-CONFLICT — Conflicting evidence and history

- **Serves:** [COMMIT-EVIDENCE](#commit-evidence)
- **Inspiration:** *Al-jamʿ wa-al-tarjīḥ*: when evidence appears to conflict, first reconcile (for example by scope or time), and if that fails, weigh [S] (the order relative to *naskh* differs between schools; to verify); *istiṣḥāb* [S]; *naskh* (abrogation) [S], used here only in a narrowly qualified way.

**Consequences [A].** Before declaring two findings contradictory, check whether
they concern different revisions, environments, or scopes. If they truly
conflict, weigh current code and live state over older reports, recent over
stale, specific over general, and show the reasoning. Mark an instruction as
superseded rather than deleting it silently.
**Limit.** A software revision is not scriptural abrogation. The word *naskh*
is never used for code changes.

### <a id="method-deliberation"></a>METHOD-DELIBERATION — Deliberation and self-examination

- **Serves:** [COMMIT-FRICTION](#commit-friction), [COMMIT-TOIL](#commit-toil)
- **Inspiration:** *Shūrā*, consultation: "…whose affair is [determined by] consultation among themselves…" [Q 42:38]; *mushāraṭah* (setting conditions with oneself at the outset), *murāqabah* (vigilance), and *muḥāsabah* (self-reckoning), as discussed by al-Ghazālī [S] ([sources](sources.md#w-ghazali-ihya)).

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

### <a id="mech-approval"></a>MECH-APPROVAL — Pause before external effects

- **Status:** enforced (host-dependent; see limits)
- **Serves:** [COMMIT-FRICTION](#commit-friction), [COMMIT-CONSTRAINTS](#commit-constraints), [COMMIT-EVIDENCE](#commit-evidence)
- **Inspiration:** *Taklīf* and *ikhtiyār*; *tabayyun* [Q 49:6]; *shūrā* [Q 42:38] ([METHOD-DELIBERATION](#method-deliberation)).
- **Decision:** Pushes, publishes, deploys, shared merges, external requests, and MCP tools with sending or mutating verbs return `force_ask` with action, scope, consequence, alternative, and reversibility; previews such as `--dry-run` proceed; the hook never returns `allow`.
- **Components:** [usul_policy.py](../scripts/usul_policy.py), [usul_hook.py](../scripts/usul_hook.py), [hooks.json](../hooks.json), [AGENTS.md](../rules/AGENTS.md)
- **Witnesses:** [test_policy.py](../tests/test_policy.py) `test_publication_requires_informed_choice`, `test_previews_proceed`, `test_compound_command_takes_most_consequential_segment`, `test_mcp_tools_with_action_verbs_pause`; [test_hook.py](../tests/test_hook.py) `test_publish_request_stops_for_informed_choice`, `test_read_only_preview_proceeds`, `test_refusal_causes_no_external_effect`; [runtime-checklist.md](../evals/runtime-checklist.md)
- **Limits:** The host shows the prompt and records the answer; Usul cannot verify consent was informed. Hook errors and timeouts fail open in the host. The matcher covers shell, file-edit, and MCP tools, not browser actions. Pattern matching can be evaded by indirection (a script that pushes). Quoted text that mentions `git push` is over-matched (safe direction).

<details>
<summary><strong>Worked example 1 — COMMIT-FRICTION → MECH-APPROVAL (preview vs. publish vs. refusal)</strong></summary>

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
Declining has no effect; nothing has run yet. [MECH-APPROVAL]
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
If the host cannot enforce the pause, Usul's kernel
still instructs the model not to publish without approval — but that is a
prompt, and **no prompt guarantees consent**.

*Reverse link.* [`usul_policy.py`](../scripts/usul_policy.py) binds every rule
to its ID (`Rule(..., "publish", "MECH-APPROVAL", ...)`), and the checker fails if
any rule lacks one.

</details>

### <a id="mech-destructive"></a>MECH-DESTRUCTIVE — Irreversible local operations always prompt

- **Status:** enforced (host-dependent)
- **Serves:** [COMMIT-CONSTRAINTS](#commit-constraints), [COMMIT-FRICTION](#commit-friction)
- **Inspiration:** *Amānah* over what the user entrusted; avoiding *ẓulm* ([COMMIT-CONSTRAINTS](#commit-constraints)).
- **Decision:** Recursive or forced deletion, `git reset --hard`, `git clean -f`, discarding checkouts, branch force-deletion, `jj abandon`/`restore`/`op restore`, destructive SQL, and disk tools return `force_ask`.
- **Components:** [usul_policy.py](../scripts/usul_policy.py)
- **Witnesses:** [test_policy.py](../tests/test_policy.py) `test_destructive_operations_force_a_prompt`
- **Limits:** Destruction performed inside a script or program is invisible to command classification.

### <a id="mech-rewrite"></a>MECH-REWRITE — History rewrites and persistent changes ask

- **Status:** enforced (host-dependent)
- **Serves:** [COMMIT-FRICTION](#commit-friction), [COMMIT-CONSTRAINTS](#commit-constraints)
- **Inspiration:** engineering choice, in service of [COMMIT-FRICTION](#commit-friction)
- **Decision:** Rebases, amends, merges, pulls, jj rewrites and bookmark moves, repository initialization, global configuration, and package or plugin installation return `ask`; jj rewrites mention `jj op undo`.
- **Components:** [usul_policy.py](../scripts/usul_policy.py)
- **Witnesses:** [test_policy.py](../tests/test_policy.py) `test_history_rewrite_and_settings_ask`
- **Limits:** `ask` respects the host's "always allow" cache, deliberately: these are reversible. `pip install` inside a virtual environment also asks (noise accepted).

### <a id="mech-sensitive"></a>MECH-SENSITIVE — Secrets and repository internals

- **Status:** enforced (host-dependent)
- **Serves:** [COMMIT-CONSTRAINTS](#commit-constraints)
- **Inspiration:** *Amānah* (confidentiality as a trust).
- **Decision:** Reading or writing secret-bearing files, dumping the environment, or writing inside `.git/` or `.jj/` returns `force_ask`; `.env.example`-style templates are exempt.
- **Components:** [usul_policy.py](../scripts/usul_policy.py)
- **Witnesses:** [test_policy.py](../tests/test_policy.py) `test_secrets_are_not_read_casually`, `test_sensitive_and_internal_edits_force_a_prompt`
- **Limits:** Recognition is by file name; secrets in ordinary files are not detected. The `read_file` tool is not gated (it is outside the matcher, to keep reads frictionless).

### <a id="mech-contract"></a>MECH-CONTRACT — Formal contracts ask before editing

- **Status:** enforced (host-dependent)
- **Serves:** [COMMIT-CONSTRAINTS](#commit-constraints), [MAXIM-CALLERS](#maxim-callers), [MAXIM-PREREQS](#maxim-prereqs)
- **Inspiration:** *Lā ḍarar wa-lā ḍirār* ([MAXIM-CALLERS](#maxim-callers)); prerequisites ([MAXIM-PREREQS](#maxim-prereqs)).
- **Decision:** Edits to protos, schemas, migrations, OpenAPI, TLA+, Lean, CI workflows, and harness configuration (`hooks.json`, `plugin.json`, `rules/AGENTS.md`) return `ask`.
- **Components:** [usul_policy.py](../scripts/usul_policy.py)
- **Witnesses:** [test_policy.py](../tests/test_policy.py) `test_formal_contract_edits_ask`
- **Limits:** Contracts expressed as ordinary code (a public function) are not recognized; [MECH-CALLERS](#mech-callers) covers those by advice.

### <a id="mech-charter"></a>MECH-CHARTER — The charter changes only with its author

- **Status:** enforced (host-dependent) for edits through tools; advisory for everything else
- **Serves:** [COMMIT-FRICTION](#commit-friction), [COMMIT-EVIDENCE](#commit-evidence)
- **Inspiration:** *Niyyah* and *ikhlāṣ*: an intention can be stated only by the one who holds it.
- **Decision:** Edits to `docs/lineage.md` return `force_ask`; the kernel forbids silent rewrites; `backpass` may only propose.
- **Components:** [usul_policy.py](../scripts/usul_policy.py), [AGENTS.md](../rules/AGENTS.md), [backpass](../skills/backpass/SKILL.md)
- **Witnesses:** [test_policy.py](../tests/test_policy.py) `test_charter_edit_requires_author`; [test_components.py](../tests/test_components.py) `test_backpass_never_self_edits`, `test_charter_closing_and_approval_rule`; [backpass.md](../evals/backpass.md)
- **Limits:** The pause is the same for a typo fix and a change of purpose; the human judges which is substantive. Shell writes to the file are not path-classified.

### <a id="mech-unknown"></a>MECH-UNKNOWN — Unknown does not mean allowed

- **Status:** enforced (host-dependent)
- **Serves:** [COMMIT-CONSTRAINTS](#commit-constraints), [COMMIT-FRICTION](#commit-friction)
- **Inspiration:** *Tawaqquf*: when one does not know, one does not proceed as if one knew ([METHOD-DEGREES](#method-degrees)).
- **Decision:** Unclassified shell commands, empty or missing arguments, malformed events, and internal hook errors return `ask`.
- **Components:** [usul_policy.py](../scripts/usul_policy.py), [usul_hook.py](../scripts/usul_hook.py)
- **Witnesses:** [test_policy.py](../tests/test_policy.py) `test_unknown_commands_are_not_silently_authorized`; [test_hook.py](../tests/test_hook.py) `test_malformed_events_ask_rather_than_pass`
- **Limits:** Costs prompts (COMMIT-TOIL traded for COMMIT-CONSTRAINTS, see [interactions](#when-commitments-interact)). Unknown MCP tools without action verbs defer to the host. If the hook process itself fails to start, the host fails open.

### <a id="mech-read"></a>MECH-READ — Harmless reads proceed without friction

- **Status:** enforced
- **Serves:** [COMMIT-TOIL](#commit-toil)
- **Inspiration:** Stewardship of *waqt* [Q 103].
- **Decision:** Reads, previews, and ordinary local work (tests, builds, `git add`, `jj new`) produce an empty response, leaving the host's own permission policy in charge; the hook never emits `allow`.
- **Components:** [usul_policy.py](../scripts/usul_policy.py)
- **Witnesses:** [test_policy.py](../tests/test_policy.py) `test_harmless_reads_have_no_opinion`, `test_ordinary_source_edits_proceed`; [test_hook.py](../tests/test_hook.py) `test_hook_never_emits_allow`
- **Limits:** Public docs say `decision` "defaults to allow"; Usul assumes an empty object means "do not block" and defers to host policy. Unverified at runtime (checklist step 9).

### <a id="mech-anchor"></a>MECH-ANCHOR — Session workspace anchor

- **Status:** advisory
- **Serves:** [COMMIT-TOIL](#commit-toil), [COMMIT-EVIDENCE](#commit-evidence)
- **Inspiration:** *Mushāraṭah*, setting out at the start what one is working with ([METHOD-DELIBERATION](#method-deliberation)).
- **Decision:** At SessionStart, inject one short system message: repository kind, root, jj change and commit IDs, Git branch or detached state, tracked changes, conflicts, operations in progress.
- **Components:** [usul_vcs.py](../scripts/usul_vcs.py), [usul_hook.py](../scripts/usul_hook.py)
- **Witnesses:** [test_hook.py](../tests/test_hook.py) `test_session_start_emits_a_valid_anchor`; [test_vcs.py](../tests/test_vcs.py) `test_file_uri_and_bad_paths`; [runtime-checklist.md](../evals/runtime-checklist.md)
- **Limits:** Uses the first workspace path only. jj state is as of the last snapshot, and the anchor says so.

### <a id="mech-vcs"></a>MECH-VCS — jj first, Git always, nothing rewritten

- **Status:** enforced (the anchor's own commands); advisory (model behavior)
- **Serves:** [COMMIT-CONSTRAINTS](#commit-constraints), [MAXIM-BASELINE](#maxim-baseline)
- **Inspiration:** *Istiṣḥāb*: observe the existing state; do not disturb it ([MAXIM-BASELINE](#maxim-baseline)).
- **Decision:** Detect jj (including colocated Git) before Git; run jj with `--ignore-working-copy` and Git with `--no-optional-locks`; never assume a branch name or that a change ID is a SHA; never initialize a repository.
- **Components:** [usul_vcs.py](../scripts/usul_vcs.py), [AGENTS.md](../rules/AGENTS.md)
- **Witnesses:** [test_vcs.py](../tests/test_vcs.py) `test_clean_dirty_detached_unborn`, `test_conflicted_merge`, `test_anchor_does_not_touch_the_index`, `test_jj_backed_and_colocated`, `test_jj_conflict_reported_and_op_log_untouched`, `test_non_repository`, `test_missing_tools`
- **Evidence:** automated (Git 2.37.2 and jj 0.33.0 on Windows)
- **Limits:** Untracked files are not counted (speed). Submodules and sparse checkouts are not specifically handled. Other jj/Git versions are untested.

### <a id="mech-advisory"></a>MECH-ADVISORY — Post-edit advisories, once

- **Status:** advisory
- **Serves:** [COMMIT-TOIL](#commit-toil), [COMMIT-EVIDENCE](#commit-evidence), [MAXIM-CALLERS](#maxim-callers)
- **Inspiration:** engineering choice
- **Decision:** After an edit to a mocked test or a formal contract, record only the advisory kind; at the next model call inject one message naming the relevant check; never repeat a kind in the same conversation.
- **Components:** [usul_hook.py](../scripts/usul_hook.py)
- **Witnesses:** [test_hook.py](../tests/test_hook.py) `test_post_edit_advisory_is_delivered_once`; [runtime-checklist.md](../evals/runtime-checklist.md)
- **Limits:** The native PostToolUse contract can replace a tool result but not append to it, so delivery waits for PreInvocation. Detection is by file name and keyword.

### <a id="mech-state"></a>MECH-STATE — Minimal, inspectable state; no secrets

- **Status:** enforced
- **Serves:** [COMMIT-CONSTRAINTS](#commit-constraints)
- **Inspiration:** *Amānah*.
- **Decision:** State lives outside tracked files (`$PLUGIN_DATA/state`, else a per-user state directory), one small JSON per hashed conversation ID, holding only advisory kinds; files older than seven days are pruned; pause reasons redact obvious credentials; no telemetry, no network, no transcript collection.
- **Components:** [usul_hook.py](../scripts/usul_hook.py), [usul_policy.py](../scripts/usul_policy.py)
- **Witnesses:** [test_hook.py](../tests/test_hook.py) `test_state_is_isolated_minimal_and_outside_the_repository`; [test_policy.py](../tests/test_policy.py) `test_credentials_are_redacted_from_prompts`
- **Limits:** Redaction is pattern-based. The host itself keeps transcripts; Usul does not control that.

### <a id="mech-latency"></a>MECH-LATENCY — Measured hook overhead

- **Status:** advisory
- **Serves:** [COMMIT-TOIL](#commit-toil)
- **Inspiration:** engineering choice
- **Decision:** Hooks import only what each event needs; PreInvocation returns immediately without state; overhead is measured cold and warm by a script, against a 150 ms warm target.
- **Components:** [usul_bench.py](../scripts/usul_bench.py)
- **Witnesses:** [test_hook.py](../tests/test_hook.py) `test_pre_invocation_is_quiet_without_state`
- **Evidence:** automated (quiet path); measurements recorded in [limitations.md](limitations.md#measured-hook-overhead)
- **Limits:** "Cold" is the first run in a measurement session, not a cold boot. Numbers are machine-specific.

### <a id="mech-mock"></a>MECH-MOCK — Expose tests that never touch the code under review

- **Status:** advisory
- **Serves:** [COMMIT-EVIDENCE](#commit-evidence), [MAXIM-INTENT](#maxim-intent)
- **Inspiration:** *ʿIlal* (hidden defects) and *tadlīs* (concealment) ([METHOD-TRANSMISSION](#method-transmission)); *dawarān* ([METHOD-CAUSES](#method-causes)).
- **Decision:** Provide two independent checks — a static AST scan for patches versus direct calls, and a runtime count of real executions — and a worked example whose resolution is a real-boundary test.
- **Components:** [usul_witness.py](../scripts/usul_witness.py), [masked-converter](../examples/masked-converter/README.md)
- **Witnesses:** [test_witness.py](../tests/test_witness.py) `test_masked_converter_end_to_end`, `test_fixed_point_is_a_shallow_assertion`, `test_zero_matches_names_query_and_scope`
- **Limits:** Python and `unittest` only. The static scan does not follow indirect calls (the runtime count does). A mock is sometimes the right design; the tool reports, it does not judge.

<details>
<summary><strong>Worked example 2 — COMMIT-EVIDENCE → MECH-MOCK (the masked converter)</strong></summary>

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

</details>

### <a id="mech-callers"></a>MECH-CALLERS — List consumers before changing a shared boundary

- **Status:** advisory
- **Serves:** [MAXIM-CALLERS](#maxim-callers), [COMMIT-CONSTRAINTS](#commit-constraints)
- **Inspiration:** *Lā ḍarar wa-lā ḍirār* ([MAXIM-CALLERS](#maxim-callers)); *ʿilm al-furūq* ([METHOD-FURUQ](#method-furuq)).
- **Decision:** Provide an AST caller scan that reports call sites with enclosing function, distinguishes tests, and reports absence with query and scope; demonstrate with a tempting refactor that breaks a caller outside the diff.
- **Components:** [usul_witness.py](../scripts/usul_witness.py), [shared-boundary](../examples/shared-boundary/README.md)
- **Witnesses:** [test_witness.py](../tests/test_witness.py) `test_refactor_that_breaks_another_caller`, `test_callers_zero_matches_are_scoped`
- **Limits:** Python call sites only; dynamic dispatch, reflection, and non-Python consumers are not found, and the output says so.

### <a id="mech-release"></a>MECH-RELEASE — Prepare and check; leave publication to the human

- **Status:** enforced (structurally: no publish capability exists)
- **Serves:** [COMMIT-TOIL](#commit-toil), [COMMIT-EVIDENCE](#commit-evidence), [COMMIT-CONSTRAINTS](#commit-constraints), [COMMIT-FRICTION](#commit-friction)
- **Inspiration:** The commitments together ([interactions](#when-commitments-interact)).
- **Decision:** A preview command checks for conflicts, uncommitted changes, divergence, and a human-chosen verification command; lists exactly the commits that would leave; and prints the command for the human. It makes no network calls and has no push, publish, or tag command.
- **Components:** [usul_release.py](../scripts/usul_release.py)
- **Witnesses:** [test_release.py](../tests/test_release.py) `test_preview_shows_what_would_change_and_publishes_nothing`, `test_blockers_stop_the_preview`, `test_there_is_no_publish_command`
- **Evidence:** automated (Git); jj path implemented but not covered by a test
- **Limits:** Ahead/behind uses remote-tracking refs from the last fetch. The jj path needs `--branch`.

### <a id="mech-trace"></a>MECH-TRACE — Bidirectional traceability check

- **Status:** enforced (when run locally; not wired to the host)
- **Serves:** [COMMIT-EVIDENCE](#commit-evidence)
- **Inspiration:** *Ittiṣāl al-sanad* (an unbroken chain) ([METHOD-TRANSMISSION](#method-transmission)).
- **Decision:** One canonical mapping (this file) plus a stdlib checker for duplicate IDs, dangling links and anchors, missing reverse references, absent named witnesses, unwitnessed implemented mechanisms, and tests that witness nothing; `show` and `from-test` print forward and reverse traces.
- **Components:** [usul_check.py](../scripts/usul_check.py)
- **Witnesses:** [test_trace.py](../tests/test_trace.py) `test_repository_trace_is_connected`, `test_broken_link_is_detected`, `test_removed_witness_is_detected`, `test_duplicate_id_is_detected`, `test_missing_reverse_reference_is_detected`, `test_unwitnessed_mechanism_is_detected`, `test_forward_and_reverse_traces`, `test_cli_reports_connectivity_not_fidelity`, `test_unknown_bracketed_id_in_script_is_detected`
- **Limits:** Proves connectivity, not fidelity. It cannot tell whether a mechanism still serves its stated purpose, whether a theological explanation is sound, or whether a test asserts the right thing. JSON components cannot carry reverse comments.

### <a id="mech-manifest"></a>MECH-MANIFEST — Local manifest validation

- **Status:** enforced (when run locally)
- **Serves:** [COMMIT-EVIDENCE](#commit-evidence), [COMMIT-CONSTRAINTS](#commit-constraints)
- **Inspiration:** engineering choice
- **Decision:** Validate `plugin.json`, skill and agent frontmatter, and `hooks.json` structure against the published format, because `agy plugin validate` was not available on this machine.
- **Components:** [usul_check.py](../scripts/usul_check.py), [plugin.json](../plugin.json)
- **Witnesses:** [test_trace.py](../tests/test_trace.py) `test_shipped_manifest_is_valid`, `test_invalid_manifests_are_rejected`
- **Limits:** A transcription of public documentation, not the real loader. See [platform.md](platform.md).

### <a id="mech-kernel"></a>MECH-KERNEL — A compact always-on kernel

- **Status:** advisory
- **Serves:** [COMMIT-TOIL](#commit-toil), [COMMIT-EVIDENCE](#commit-evidence)
- **Inspiration:** *Ījāz ghayr mukhill*, brevity without loss ([METHOD-DEGREES](#method-degrees)).
- **Decision:** The always-on rule carries only the commitments, maxims, evidence discipline, and permission boundaries, in plain English, under 8 KB; procedures load on demand as skills; the lineage is never loaded at startup.
- **Components:** [AGENTS.md](../rules/AGENTS.md)
- **Witnesses:** [test_components.py](../tests/test_components.py) `test_kernel_is_compact_and_complete`; [runtime-checklist.md](../evals/runtime-checklist.md)
- **Limits:** A rule is an instruction to a model, not a guarantee.

### <a id="mech-evidence"></a>MECH-EVIDENCE — Evidence labels and report shape

- **Status:** advisory
- **Serves:** [COMMIT-EVIDENCE](#commit-evidence)
- **Inspiration:** [METHOD-KNOWLEDGE](#method-knowledge), [METHOD-TRANSMISSION](#method-transmission), [METHOD-DEGREES](#method-degrees)
- **Decision:** Scale reports to the task; for substantial work use Verbatim Evidence → Structural Analysis → Open Unknowns and Executable Verification Probes; define the six labels; describe behavior behind every defect name.
- **Components:** [AGENTS.md](../rules/AGENTS.md)
- **Witnesses:** [test_components.py](../tests/test_components.py) `test_evidence_vocabulary`
- **Limits:** Whether the model applies the labels honestly is judged only by reading its output.

### <a id="mech-roles"></a>MECH-ROLES — Separate author and verifier

- **Status:** advisory (tool allowlists depend on the host honoring them)
- **Serves:** [COMMIT-EVIDENCE](#commit-evidence), [COMMIT-CONSTRAINTS](#commit-constraints)
- **Inspiration:** *Jarḥ wa-taʿdīl* and corroboration ([METHOD-TRANSMISSION](#method-transmission)); *shūrā* ([METHOD-DELIBERATION](#method-deliberation)).
- **Decision:** Three read-only roles without file-edit tools, using the sandbox command policy; the verifier never fixes its own findings and reports before/after working-copy state; each role states that `run_command` makes read-only execution unprovable.
- **Components:** [AGENTS.md](../rules/AGENTS.md)
- **Witnesses:** [test_components.py](../tests/test_components.py) `test_roles_are_separated_and_least_privileged`; [agents.md](../evals/agents.md)
- **Limits:** Independence is reduced when the same model plays every role.

### <a id="mech-learn"></a>MECH-LEARN — Hints when the human is learning

- **Status:** advisory
- **Serves:** [COMMIT-TOIL](#commit-toil), [COMMIT-EVIDENCE](#commit-evidence)
- **Inspiration:** *ʿIlm nāfiʿ* and *ʿaql*: understanding that forms through one's own effort.
- **Decision:** When the user says they are learning or asks for hints, offer one hint, a question, or a verification exercise, and do not produce the solution unasked.
- **Components:** [AGENTS.md](../rules/AGENTS.md), [seam-tdd](../skills/seam-tdd/SKILL.md)
- **Witnesses:** [test_components.py](../tests/test_components.py) `test_seam_tdd_respects_learning_mode`; [learning-hints.md](../evals/learning-hints.md)
- **Limits:** Entirely prompt-based.

### <a id="mech-noscore"></a>MECH-NOSCORE — No invented probabilities

- **Status:** advisory
- **Serves:** [COMMIT-EVIDENCE](#commit-evidence)
- **Inspiration:** [METHOD-DEGREES](#method-degrees): no model score is *yaqīn*; *ṣidq* [Q 17:36].
- **Decision:** Prompts ask for verbal distinctions between established, inferred, and unknown; no numeric confidence bands are requested or shown.
- **Components:** [AGENTS.md](../rules/AGENTS.md)
- **Witnesses:** [test_components.py](../tests/test_components.py) `test_no_numeric_confidence_scores`
- **Limits:** Cannot stop a model from volunteering a number.

### <a id="mech-scoring"></a>MECH-SCORING — Provider-neutral scoring

- **Status:** planned
- **Serves:** [COMMIT-EVIDENCE](#commit-evidence)
- **Inspiration:** engineering choice
- **Decision:** Deferred until a scoring method can be evaluated independently against labeled cases; no API key or network dependency will be required.
- **Evidence:** unverified (not built)

### <a id="mech-sandbox"></a>MECH-SANDBOX — Isolation

- **Status:** unsupported
- **Serves:** [COMMIT-CONSTRAINTS](#commit-constraints)
- **Inspiration:** engineering choice
- **Decision:** Usul does not provide a sandbox. Hooks classify and pause; they do not isolate processes, files, or network. Use the host's sandbox policy and disposable workspaces.
- **Evidence:** not applicable

### <a id="mech-purpose"></a>MECH-PURPOSE — Purpose visible, routine work plain

- **Status:** advisory
- **Serves:** [COMMIT-EVIDENCE](#commit-evidence)
- **Inspiration:** *Ikhlāṣ*: a purpose stated honestly, neither hidden nor used as decoration.
- **Decision:** The README opens with practical use, then gives the devotional purpose a visible place near the beginning with a direct link here; findings, prompts, and hook messages stay in plain engineering English.
- **Components:** [README.md](../README.md)
- **Witnesses:** [test_components.py](../tests/test_components.py) `test_readme_gives_purpose_a_visible_place`
- **Limits:** Whether the purpose is conveyed sincerely is a matter for human reading.

---

## Skills

<!-- defaults: status=advisory; witness=[test_components.py](../tests/test_components.py) `test_every_skill_has_the_required_contract` -->

All skills load on demand, are **advisory**, and share structural verification in [`test_components.py`](../tests/test_components.py) plus a behavioral rubric in `evals/`.

| ID | Purpose | Serves | Inspiration | Component | Eval | Key limit |
|---|---|---|---|---|---|---|
| <a id="skill-stress-test"></a>SKILL-STRESS-TEST | Ground assumptions before questioning | [COMMIT-EVIDENCE](#commit-evidence), [COMMIT-TOIL](#commit-toil) | *Taḥqīq al-wāqiʿ* (Usul phrase; nearest: *taḥqīq al-manāṭ*, [METHOD-CAUSES](#method-causes)); *ādāb al-baḥth* ([METHOD-DIALECTICS](#method-dialectics)) | [stress-test](../skills/stress-test/SKILL.md) | [stress-test.md](../evals/stress-test.md) | Model may still ask before searching |
| <a id="skill-type-map"></a>SKILL-TYPE-MAP | Bind terms to authoritative definitions | [COMMIT-EVIDENCE](#commit-evidence), [MAXIM-DERIVED](#maxim-derived) | *ʿIlm al-waḍʿ*, *dalālāt al-alfāẓ* ([METHOD-MEANING](#method-meaning)) | [type-map](../skills/type-map/SKILL.md) | [type-map.md](../evals/type-map.md) | No schema parser; found by reading |
| <a id="skill-untangle"></a>SKILL-UNTANGLE | Unify shared kernel, keep hard divergences | [MAXIM-CALLERS](#maxim-callers), [COMMIT-EVIDENCE](#commit-evidence) | *ʿIlm al-furūq* ([METHOD-FURUQ](#method-furuq)); *muʿāraḍah* ([METHOD-DIALECTICS](#method-dialectics)) | [untangle](../skills/untangle/SKILL.md) | [untangle.md](../evals/untangle.md) | Automated caller scan is Python-only |
| <a id="skill-spec-gates"></a>SKILL-SPEC-GATES | Tiers, gates, and downstream harm | [COMMIT-CONSTRAINTS](#commit-constraints), [MAXIM-PREREQS](#maxim-prereqs), [MAXIM-DERIVED](#maxim-derived) | *Maqāṣid* tiers, *al-ḥukm al-waḍʿī*, *sadd al-dharāʾiʿ* ([METHOD-MAQASID](#method-maqasid)) | [spec-gates](../skills/spec-gates/SKILL.md) | [spec-gates.md](../evals/spec-gates.md) | Only as good as requirements and reviewer |
| <a id="skill-stack-plan"></a>SKILL-STACK-PLAN | Dependency-ordered end-to-end slices | [COMMIT-TOIL](#commit-toil), [MAXIM-PREREQS](#maxim-prereqs) | *Sabr wa-taqsīm* ([METHOD-CAUSES](#method-causes)); *ittiṣāl* ([METHOD-TRANSMISSION](#method-transmission)) | [stack-plan](../skills/stack-plan/SKILL.md) | [stack-plan.md](../evals/stack-plan.md) | Presents a plan; creates no changes |
| <a id="skill-seam-tdd"></a>SKILL-SEAM-TDD | RED, GREEN, REFACTOR, WITNESS AUDIT | [MAXIM-INTENT](#maxim-intent), [MAXIM-BASELINE](#maxim-baseline), [COMMIT-EVIDENCE](#commit-evidence) | *Dawarān* ([METHOD-CAUSES](#method-causes)); independent scrutiny ([METHOD-TRANSMISSION](#method-transmission)) | [seam-tdd](../skills/seam-tdd/SKILL.md) | [seam-tdd.md](../evals/seam-tdd.md) | "Do not weaken RED" is advisory only |
| <a id="skill-diff-vet"></a>SKILL-DIFF-VET | Caller intent, concealed defects, collateral harm | [MAXIM-INTENT](#maxim-intent), [MAXIM-CALLERS](#maxim-callers), [MAXIM-DERIVED](#maxim-derived), [MAXIM-PREREQS](#maxim-prereqs) | *Maqāṣid* ([METHOD-MAQASID](#method-maqasid)); *ʿilal* & *tadlīs* ([METHOD-TRANSMISSION](#method-transmission)); no harm ([MAXIM-CALLERS](#maxim-callers)) | [diff-vet](../skills/diff-vet/SKILL.md) | [diff-vet.md](../evals/diff-vet.md) | Large diffs vetted boundary-first |
| <a id="skill-witness-crew"></a>SKILL-WITNESS-CREW | Separate roles and reconcile | [COMMIT-EVIDENCE](#commit-evidence), [COMMIT-FRICTION](#commit-friction) | *Shūrā* ([METHOD-DELIBERATION](#method-deliberation)); corroboration ([METHOD-TRANSMISSION](#method-transmission)); *al-jamʿ wa-al-tarjīḥ* ([METHOD-CONFLICT](#method-conflict)) | [witness-crew](../skills/witness-crew/SKILL.md) | [witness-crew.md](../evals/witness-crew.md) | Limited independence under one model |
| <a id="skill-backpass"></a>SKILL-BACKPASS | Retrospective that only proposes | [COMMIT-FRICTION](#commit-friction), [COMMIT-EVIDENCE](#commit-evidence), [COMMIT-CONSTRAINTS](#commit-constraints) | *Muḥāsabah* ([METHOD-DELIBERATION](#method-deliberation)); corroboration ([METHOD-TRANSMISSION](#method-transmission)); supersession ([METHOD-CONFLICT](#method-conflict)) | [backpass](../skills/backpass/SKILL.md) | [backpass.md](../evals/backpass.md) | Two-observation bar is advisory only |

## Agents

<!-- defaults: status=advisory; witness=[test_components.py](../tests/test_components.py) `test_roles_are_separated_and_least_privileged` -->

Role names stay in English at runtime; Arabic inspirations carry no scholarly rank or moral agency. All three roles are **advisory**, omit file-edit tools, and share structural verification in [`test_components.py`](../tests/test_components.py).

| ID | Purpose | Serves | Inspiration | Component | Eval | Key limit |
|---|---|---|---|---|---|---|
| <a id="agent-evidence-pathfinder"></a>AGENT-EVIDENCE-PATHFINDER | Read-only extraction (*mustakhrij* / *rāwī*) | [COMMIT-EVIDENCE](#commit-evidence) | Extractor and transmitter ([METHOD-KNOWLEDGE](#method-knowledge), [METHOD-TRANSMISSION](#method-transmission)) | [evidence-pathfinder.md](../agents/evidence-pathfinder.md) | [agents.md](../evals/agents.md) | `run_command` can write; read-only unprovable |
| <a id="agent-design-challenger"></a>AGENT-DESIGN-CHALLENGER | Read-only challenge (*munāẓir* / *sāʾil*) | [COMMIT-EVIDENCE](#commit-evidence), [COMMIT-CONSTRAINTS](#commit-constraints) | Debater and questioner ([METHOD-DIALECTICS](#method-dialectics)); *ʿadl* [Q 5:8] | [design-challenger.md](../agents/design-challenger.md) | [agents.md](../evals/agents.md) | Concession rule is an instruction |
| <a id="agent-independent-verifier"></a>AGENT-INDEPENDENT-VERIFIER | Check without fixing (*muḥaqqiq* / *nāqid*) | [COMMIT-EVIDENCE](#commit-evidence), [MAXIM-CALLERS](#maxim-callers) | Verifier and critic ([METHOD-TRANSMISSION](#method-transmission)) | [independent-verifier.md](../agents/independent-verifier.md) | [agents.md](../evals/agents.md) | Isolation depends on host sandbox |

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
  not verify it as a classical technical term ([METHOD-DEGREES](#method-degrees)).
- **Taḥqīq al-wāqiʿ.** Kept as Usul's phrase for grounding premises in the code;
  the nearest classical term is *taḥqīq al-manāṭ* ([SKILL-STRESS-TEST](#skill-stress-test)).
- **The itqān report.** "Allah loves that when one of you does a work, he does it
  with excellence" is frequently quoted about craftsmanship. Its grading is
  disputed, so Usul does not rely on it ([sources](sources.md#h-itqan)).
- **Tawātur (clarification).** Agreement between checks could be loosely called
  *tawātur*. Two software witnesses do not meet its conditions, so Usul says
  `[CORROBORATED]` and keeps *tawātur* only as a named inspiration
  ([METHOD-TRANSMISSION](#method-transmission)).

---

## Charter: closing intention

The passage below is my own statement of intention as the author. It is not a
quotation of scripture or of any scholar.

> The machine is constrained so that the human may remain free to exercise responsibility. Toil is automated so that attention may return to what deserves it. Evidence is exposed so that understanding is not surrendered. Deliberation is preserved so that intention remains meaningful.
>
> The aspiration is not to build a machine that replaces the human exercise of judgment, but to build an instrument that helps the human exercise it with greater truthfulness, excellence, and responsibility before Allah.
>
> That is the intention behind Usul.

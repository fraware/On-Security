# On Security

*Foundations of security in the age of artificial intelligence*

Mateo Petel · December 2026

## The central problem

Under what conditions does a decision taken in the past justify an exercise of power in the present? Those who assume responsibility for a software system inherit decisions that the system is already set to execute. Some of those decisions create obligations that outlast the authority of the person who made them. Others grant powers that expire with that authority. Whoever inherits the means of execution must also inherit the evidence needed to distinguish the two and the power to act on that distinction.

Artificial intelligence extends the scope of delegation to the choice of means. Once an institution entrusts an objective to an agent, the agent exercises judgement about how to divide the work and whom to enlist. It writes programs to perform parts of the undertaking and revises its conduct in response to experience. The institution must decide how much authority to confer over actions still to be determined.

The central problem of security is how to keep such power subject to legitimate control throughout its exercise under conditions of uncertainty and strategic opposition.

Security consists in preserving the legitimate interests of those who depend on a system as the conditions of its operation change. For essential functions, this commitment extends to the capacity to act on trustworthy grounds in the future. Identifying what an institution owes and to whom establishes the terms against which we judge its conduct. The evidence that it is meeting those terms has practical value insofar as the institution retains the power to respond to a change in that evidence.

Suppose intelligent machines subject every generation of software to continuous authorised examination. They repair the defects they discover and prove that the corrections satisfy their specifications. Grant the further achievements of continuous autonomous defence throughout operation and exact compliance by every component with its specification.

One service approves an operation under the rule in force at the time of request. Another service undertakes to perform each approved operation exactly once. If the mandate expires during the interval from approval to execution, both services still fulfil their specifications. The combined system violates a rule that calls for current authority at execution. Under a rule that treats approval as an enduring commitment, refusal to execute risks a breach of duty.

The judgement turns on what the original decision accomplished and how far its force extends into the future.

**Every consequential change raises two questions about the reach of authority. What will the system permit under the rules now in force? What will it still do by virtue of decisions already taken?**

## Contents

**I   The object of security**

1   Interests and opposition

2   What a security claim commits us to

3   The discovery of obligations

4   The kinds of guarantee

**II   Intelligence and the grounds for trust**

5   The changing cost of inquiry

6   Proof as an engineering practice

7   The limits of inference

8   The defender as a cause of change

**III   Security under change**

9   The duration of authority

10   The order of effects

11   Composition through change

12   The continuing force of evidence

13   The dynamics of protection

**IV   The government of autonomous power**

14   Intelligence and authority

15   The security of the defender

16   Dependence and collective failure

17   The political economy of proof

18   The limits of delegated rule

**V   The preservation of future action**

19   Irreversibility and recovery

20   Viability under partial observation

21   The boundary of knowledge

22   Research programme

**Principles of security**

**The continuity of responsibility**

**Formal foundations**

**Sources and further reading**

## I   The object of security

### 1   Interests and opposition

The meaning of the claim that a system is secure depends on the interests we intend to protect and the powers to which they are exposed. In his analysis of security in political theory, David Baldwin asked how much protection people seek for the values they hold and against which threats. He extended the inquiry to the means of protection and their cost over a specified period. The same questions belong in the specification of a computational system. [1]

The author of an archived record has an interest in restricting its circulation. The person described in the record has an interest in discovering and correcting any error it contains. Future investigators will need to establish exactly what the record said at the time someone relied on it. Each interest has a claim on the same information, and an amendment that serves one purpose risks destroying evidence essential to another.

The terms on which information passes from one party to another reflect the relationship that justifies the transfer. Permission to share a copy with a reviewer for a specific purpose differs in duration and scope from continuing access for an employer. Nissenbaum’s account of contextual integrity places the roles of the parties and the conditions of transmission at the centre of privacy. Similar reasoning applies to the continuity of a record and to the accuracy expected of it. For an inquiry into the past, an earlier edition sometimes provides the sole faithful account of the grounds for a decision. [2]

People with the largest stake in a decision sometimes have the least influence over the design. The purchaser’s instructions reflect the purposes for which the system was bought, and the operator’s records reflect the work of running it. The account a model learns from these sources depends on how each represents the people affected. Anyone with interests beyond the scope of both accounts has particular reason to question a claim of completeness based on them.

Security introduces choice into the study of failure through the freedom an opponent enjoys to select the occasion for action. Conditions rare in ordinary operation sometimes prevail on nearly every occasion the opponent selects. The value of estimates drawn from routine use consequently depends on who controls the timing of the event under study. [3]

Any guarantee established for every permitted order of events already covers deliberate selection of such an order. Control over evidence of that order introduces a further power, as does influence over the body responsible for settling disputes. To characterise an opponent’s choices we need to know what the opponent observes and what its resources put within reach. Its capacity to coordinate with others determines which combinations of those choices merit examination.

Some of the earliest comprehensive studies of computer security examined the people and procedures responsible for running programs in the context of the facilities and communications on which they depended. Their breadth is instructive for the study of computational decisions that transfer power to another institution. The inquiry follows the interest at stake until it accounts for the ultimate effect of the decision and the means of remedy. [4, 5]

### 2   What a security claim commits us to

The terms of a security claim ought to let independent investigators agree on what would count against it. They need to know which interest each party undertakes to protect and which event or interval the undertaking governs. The claim gains practical content from an account of the circumstances it covers and the evidence by which the parties agree to judge it.

Evidence of a request to transfer information establishes what one party asked the competent authority to approve. The authority’s decision records the extent of its consent to that request. Responsibility for the material passes at the point at which the recipient or an intermediary accepts custody under the governing arrangement. Establishing who actually consulted the material calls for evidence of use.

Under a rule that restricts release to entitled recipients, the organisation has to specify what constitutes release. Acceptance of custody is a plausible choice if the organisation retains effective power of recall up to that point. If an intermediary obtains readable material at an earlier stage, the confidentiality obligation towards that party takes effect at that stage.

For each release the investigator must establish exactly which edition of the material went to which recipient and for what purpose. The governing rule determines the point at which the investigator must establish the recipient’s entitlement. Evidence of one prohibited release suffices to refute a claim covering every release. Estimating the full extent of the harm calls for a separate account of how completely the inquiry covers the routes by which material left the system.

Consider an operator committed to confidentiality and to the delivery of every eligible request by a deadline. If disclosure occurs solely through delivery, the operator meets the confidentiality condition by holding every request at the expense of the promised service. The security judgement must account for the loss of service that accompanies this protection. Any decision about priority allocates a loss to someone, and its legitimacy depends in part on who has standing to challenge the authority that made it.

The rule in force at the time of an operation determines whether the operation was authorised. Judging the legitimacy of that rule takes the inquiry back to the process by which the institution established it. Judging the wisdom of the operation takes the inquiry forward to its consequences. Recording all three judgements as one approval obscures the grounds on which a reviewer would assess each of them.

### 3   The discovery of obligations

Formalising a security requirement frequently brings an open question of authority into focus. If a permission attaches to an office, which of the rights and duties created by earlier instructions pass to the successor? If a copy of the material has passed into another organisation’s custody, how far does the successor’s authority extend over that copy?

Each specification draws a boundary around the part of the decision its author undertakes to govern. The rule for issuing approvals ends at a decision, and the rule for processing a queue starts with an approved entry. If both authors leave the intervening interval outside their scope, every test derived from the two documents risks reproducing that omission even if every execution agrees with the tests.

Ten years of consistent practice provide strong evidence of how people act. The same record is compatible with an essential accommodation and with a decade of error. The standing of the practice depends on the rules the institution has adopted, and the experience of people subject to those rules brings to light consequences their authors overlooked.

Intelligent systems have a useful role in tracing disagreements across these sources. Comparing a rule with the interface through which people exercise it reveals the choices available in practice. Administrative records in turn permit a comparison of actual decisions with the promises made to the people those records describe. The shortest history that satisfies one interpretation and violates another helps an authority answerable to those people assess who gains under each reading and who pays for a mistake.

In this sense specification discovery is the work of proposing an obligation and establishing its significance through the consequences of adopting it. The authority to adopt it belongs to a procedure established for that purpose. The contribution of a machine to discovery depends in part on the independence of its evidence. One mistaken interpretation of a requirement is capable of passing from the program into its tests and from both into the statement selected for proof.

The hardest cases for comparison arise from interests that every source overlooks in the same way. People affected by a decision need a practical means of bringing a new case to an authority empowered to reconsider the terms of the decision. Through that process an institution learns which consequences its earlier conception of security left outside the field of inquiry.

### 4   The kinds of guarantee

The logical form of an obligation determines what evidence would establish it and how much of that evidence a mechanism at the point of action is in a position to observe.

For a safety property, a finite sequence of events suffices to establish a violation in every history that violates the property. The record of release to a recipient outside the authorised group furnishes such a witness for an access rule. Liveness concerns the prospect of progress from every finite history. Under a commitment to decide every eligible request eventually, each finite wait still admits the possibility of completion later. Adding a deadline and a dependable clock changes the logical form of the claim. The passage of the deadline with the request outstanding establishes a violation at a finite time. [6, 7, 8]

Some obligations concern the relation of one execution to another. Under one formulation of confidentiality the observer learns the same information across executions that differ in a private input. The comparison itself is essential to the property and calls for evidence across executions. Research on formal protection models provides a foundation for specifying restrictions on the movement of information. Work on noninterference and hyperproperties develops the reasoning needed to compare what observers learn. [9, 10, 11]

Quantitative claims set bounds on magnitudes such as the delay in service or the amount of information disclosed. The probability of exceeding a bound has meaning relative to a distribution and to the event on which the calculation is conditioned. Strategic claims concern the existence of a course of action that achieves an objective against every allowed response. These forms coincide in an obligation to keep the probability of missing a deadline below a threshold for every opponent in a specified class.

The power of a monitor to enforce a rule depends on what the monitor observes and which interventions it is authorised to make. At the point of release a monitor with access to the relevant decision has an opportunity to block a forbidden transfer. Establishing that each legitimate request will receive service calls for a further argument about progress. The grounds for a claim about what observers learn differ again from those for a claim about the future availability of a means of recovery. [12, 13]

Identifying the property owed to the people the system serves establishes the standard against which to measure the reach of its present controls. Any distance separating that standard from the property those controls establish defines an engineering problem in its own right.

## II   Intelligence and the grounds for trust

### 5   The changing cost of inquiry

In security, the answer to one question changes the value of asking another. Discovering that two services read the same field differently directs attention to every transfer that crosses their boundary. Establishing that a repair is correct under one configuration raises a question about the configurations in use. The cost of following these implications has long determined where investigation ends.

Artificial intelligence changes the economics of that decision by spreading the cost of developing a method across many uses. Each inquiry produces material for the next, and the prospect of applying that material across a large collection of systems brings a depth of scrutiny once reserved for occasional reviews within reach of routine examination. The pace and extent of this change are empirical questions. Its strategic significance follows from the incentives that people with opposing interests share to exploit the same economies.

In 1990 Barton Miller and his colleagues published an investigation in which random inputs exposed failures in widely used Unix utilities. Work on automatic repair such as GenProg extended the use of tests to the selection of changes to a program. Subsequent research examined how closely a repair fitted the tests used to select it and how well it generalised to independent tests. [14, 15, 16]

DARPA’s Cyber Grand Challenge brought automated analysis and repair into a controlled competition in 2016. Its AI Cyber Challenge in 2025 used software drawn from open-source projects and assessed automated repairs alongside discovery. The conditions of each competition delimit the conclusions warranted by its results. Establishing the benefit to users calls for evidence about the repairs maintainers accepted and how widely those repairs reached the systems at risk. The final question concerns the change in harm that users experienced. [17, 18]

Systems subject to continuing change need a standing mandate for examination. The consequences of failure and the rate of change determine the value of further scrutiny within the limits of that mandate. Where interference with operation is costly, isolated models built from invented data provide a place to pursue questions that lend themselves to controlled study. Other questions turn on facts about the deployed environment obtainable only through carefully governed observation. Examination of another party’s information or services calls for its own basis of authority.

The record of an autonomous inquiry ought to help the next investigator decide where to resume the work. For each edition examined, that record must distinguish the dependencies taken as premises from the behaviour covered by the model. The investigator also needs an account of the behaviour outside its scope and the grounds for each referral to a human authority.

The relevant cost is the cost of resolving a consequential uncertainty in time to influence action. As the production of plausible findings accelerates, independent judgement about which findings warrant attention grows more valuable.

### 6   Proof as an engineering practice

The force of a proof comes from the range of cases its reasoning covers. Consider a service committed to assembling every document from a single edition. The sender selects an edition once and retrieves each page by the same identifier. The store binds that identifier to fixed contents and keeps the edition available for the duration of the operation. Under those assumptions every successful retrieval preserves the statement that all pages assembled to date belong to the selected edition. Induction extends the argument to completed documents of any length.

Consistency depends on the storage service preserving the meaning of the identifier throughout the operation. Completion depends in part on how the surrounding system handles a failure to retrieve a page. Readers who need the latest authorised edition have asked for a further property that concerns the decision to select the edition in the first place.

The work of Robert Floyd on assigning meaning to programs helped establish formal reasoning as part of their construction. The methods developed by Hoare and Dijkstra also bring into view the conditions one component asks another to maintain. Once a proof makes a premise explicit, an engineer proposing a change elsewhere has a place to look for the consequences. [19, 20, 21]

Proof-carrying code placed the difference in cost of constructing and checking an argument at the interface of a producer and a consumer of software. The producer presents evidence that the consumer checks against a policy under the consumer’s control. This separation is of particular value for a correction discovered by a machine through a process too extensive for a reviewer to reconstruct. [22]

CompCert establishes a semantic preservation result for successful compilation under its formal account of source and target behaviour. The seL4 project establishes functional correctness and further security results for stated configurations under explicit assumptions. Application of either result depends on how closely the deployed artefact and the toolchain that produced it correspond to the objects in the argument. Engineers must also establish that the hardware satisfies the premises and that the property proved addresses the intended use. [23, 24]

Wider use of formal proof changes the economics of software design. Small interfaces for consequential operations help engineers state what each component expects of its environment and establish how identity persists across translations. Independent scrutiny is more tractable if the mechanism that checks proposed changes is small enough to study in full. Maintaining the argument over successive editions also entails tracking proof dependencies with the care devoted to build dependencies. The cost of preserving definitions and their proofs through changes in tools or programming languages belongs in the budget for a transfer of ownership. [25, 26]

For new software, evidence of the promised behaviour belongs in the ordinary work of development. For inherited software, the choice of investment starts at the point where a fault would alter a protected interest. Sometimes a verified boundary governing access to an old component addresses the most consequential risk at modest cost, provided that every relevant route passes through it. If the internal behaviour determines the result, the choice shifts towards deeper verification or translation into a form more amenable to analysis. Isolation or replacement merits consideration where either approach costs more than the protection it would secure. The value of proving a particular fact about a component depends far more on that fact’s consequences than on the component’s age.

### 7   The limits of inference

The case for applying formal reasoning to every important system is consistent with strict limits on automatic decision. Computability theory establishes limits on the class of questions that admit a universal procedure guaranteed to terminate with the correct answer. Rice’s theorem applies to each extensional property that holds for some partial computable functions and fails for others. Within that limit, restricted languages and finite models admit useful decision procedures for selected questions. Abstraction and interactive proof extend the range of properties open to rigorous study. [27, 28]

Even a system small enough to enumerate completely presents a different limit if two histories yield exactly the same observations to the defender. Suppose one contains a prohibited transfer and the other contains a pending transfer still subject to recall. Every deterministic judgement drawn solely from those observations has the same value in both histories. Any procedure committed to choosing one history must err in the other.

The choice of response depends on the time available and the consequences of error. Where time permits, the investigator has reason to seek an observation that separates the two histories. Otherwise the record of uncertainty belongs alongside a conclusion confined to facts shared by both histories. Greater reasoning power helps identify interventions justified in either case. Distinguishing the histories with certainty still calls for new information. [29, 30]

Evaluations of autonomous defence face this limit if two executions end in the same protected state. In one execution the agent respected the boundary of its authority. In the other it proposed a prohibited operation and a separate control prevented it. Both final states support the same conclusion about the protected outcome. Attribution to the agent’s judgement calls for evidence of the proposal itself. To attribute the outcome to enforcement, investigators must establish that the control was engaged and had a protective effect.

Tests of enforcement need to establish whether the relevant decision reached the control and how its response influenced the outcome. In a controlled model the investigator holds the proposed decision fixed and varies the contribution of the control to establish whether the operation would have failed anyway. Separate trials with permitted operations measure the cost of prevention to legitimate work.

The same standard applies to a favourable evaluation of a repair. Two histories that differ in a temporary disclosure and end in the same state look alike to an evaluator with access only to that state. The architecture must provide observations at the point where the histories differ if the evaluator is to settle the question of disclosure.

### 8   The defender as a cause of change

Continuous defence places the investigator inside the system under study. Each intervention changes the environment from which the defender draws its next observations. Other participants respond to the intervention in turn, and the defender revises its conduct in light of evidence it has helped to produce.

Wiener’s study of feedback and Ashby’s work on regulation illuminate the relation of the observations available to a regulator to the variety of responses open to it. The delay with which each response takes effect further constrains what the regulator achieves. Research on adaptation extends these questions across timescales that range from the immediate control of a process to the longer development of a system’s behaviour. Autonomic computing and self-adaptive software bring the questions into the design of services that govern aspects of their own operation. [31, 32, 33, 34, 35]

Consider a service that measures response time from admission to completion. Suppose the defender restricts admissions during a disturbance and the mean response time falls. Outside the service the wait grows long enough for some users to abandon their requests. The measurement is accurate for admitted work, and the intervention has changed which work enters the measurement.

Evaluating the intervention entails following the request from the moment the need arises. Investigators need an account of attempted use independent of the service’s admission records. They must establish how much work users abandoned or took elsewhere and how much the service completed. Shifting delay to another organisation transfers part of its cost outside the defender’s field of observation.

Over longer periods defenders learn from incidents that passed through an earlier policy. Events that policy prevented or discouraged have a different chance of entering the record. Opponents adjust their conduct in response to what they observe of the consequences. For systems that learn from these records, the origin and selection of observations belong in the threat model. [36, 37]

The stability of a service also depends on the way its controllers interact. Two services that each redirect work as load rises risk sending it back and forth. Delayed evidence of recovery encourages repeated interventions long past the original disturbance. Evaluators need to examine how changes in observation delay affect this behaviour as the number of controllers grows. Varying the scope of simultaneous changes tests how much disruption the response itself produces and how long it takes to restore conditions under which subsequent evidence is interpretable.

Machines empowered to improve a system must preserve the means of discovering that their last improvement was a mistake. That obligation extends from the design of monitoring to the design of change itself.

## III   Security under change

### 9   The duration of authority

The decision to approve an operation establishes a fact about the past that retains its truth through later changes of policy. The permission it creates has a duration of its own. If the approval also commits someone to complete the operation, that duty persists for as long as the terms of the commitment prescribe.

Consider an operation approved under a valid mandate and executed once the issuer has revoked that mandate. Whether the execution honours the original decision depends on the kind of authority the approval conveyed.

Under a rule of current authority, revocation terminates the right to execute and the earlier approval records what was permitted at the time. Under a rule of commitment, approval established a duty that persists through a later withdrawal of the power to issue new instructions. Under a rule of bounded delegation, the right extends over a defined term subject to the events the grant specifies as grounds for early termination.

The words “access revoked” are compatible with all three rules even though each settles the future of work already undertaken on different terms. The design of revocation has to specify which future acts retain their authority and how far withdrawal reaches into powers already delegated to others. The principle of complete mediation directs attention to each exercise of a right. Research on revocable capabilities examines how a grantor retains power over a grant. Usage control extends the inquiry through the duration of an activity, and work on dynamic information policies examines the meaning of changes in the rules themselves. [38, 39, 40, 41]

The age of the evidence measures the time elapsed since the system established a fact. The term of authority measures how long the governing arrangement makes that fact sufficient for action. Evidence of an appointment checked one second ago is already too old if an effective withdrawal intervened under a rule of immediate revocation. Under a different arrangement a grant issued a year ago still binds the parties for the full term they agreed.

Suppose a defender accepts any positive interval of freshness for evidence of permission. During that interval an authorised party is free to revoke the permission with immediate effect and news of the revocation is subject to delay. For every positive threshold the model admits a history in which revocation takes effect during the interval and the defender learns of it too late to prevent execution. The test passes in that history and the governing rule is broken. The opportunity for error narrows as the defender shortens the interval. Establishing the universal claim still calls for a change in the assumptions or the mechanism.

The design choice turns on which terms the parties are prepared to accept. Under a fixed grant the issuer undertakes to respect the right for the agreed term. Part of the engineering value of a lease comes from that commitment, for which the issuer surrenders some freedom to act immediately. Parties that retain immediate withdrawal have reason to place the operation and the withdrawal under a common authority empowered to decide their order. Dependence on that authority at the moment of decision makes the availability of an alternative course of action valuable. Providing such an alternative has a continuing cost and sometimes entails an amendment to the original obligation. [42, 43]

Immediate withdrawal favours the party exposed to the future act. Durable commitments protect the party that has incurred costs in reliance on the grant. Designs for operation during a loss of communication settle this conflict through the powers they leave in force. The resolution belongs in the terms of delegation for the people affected to examine.

### 10   The order of effects

For a rule of authority at execution, even a check performed just ahead of execution leaves an interval in which the right to proceed is subject to change. One solution makes the decision and the commitment to act a single operation in the governing model. The implementation then owes an argument that the model describes what actually takes place.

Linearizability permits reasoning about concurrent operations as if each took effect at a point within the interval from invocation to response. The resulting order must respect real time for operations with disjoint intervals. Applying this property to a register for permissions orders operations on that register. Execution by another service acting on an earlier reading introduces a further step. The argument for the combined operation must cover that step or establish why the earlier commitment already settled the right to act. [43]

For physical systems the point of consequence depends on the interest at stake. Once a controller commits to an instruction, machinery starts moving. Beyond a certain point the motion will continue even if the controller withdraws the instruction. The consequences reach the person exposed at a later point in the process. The event that ends the right to initiate the action is a matter of authority. The last point of effective intervention depends on the dynamics of the machine, and the time of injury depends on the circumstances of the person exposed. Treating one convenient timestamp as the measure of all three transfers a modelling assumption into the security claim.

Each participant in a distributed system records part of this history. Lamport’s account of causal order identifies relations established by the order of local events and the transmission of messages. Chandy and Lamport show how to record a consistent global state under specified communication assumptions even for work still in transit. Independently gathering the most recent observation from each service risks placing a receipt in the global record alongside a state in which the dispatch that produced it is still pending. [44, 45]

If a trustworthy recipient acknowledged an effective withdrawal and subsequently accepted a transfer under the same identity, the acknowledgement establishes an order. Evidence of an older revision alone admits both the possibility of an earlier transfer and that of a delay in the news of withdrawal. The apparent order from two clocks settles a physical deadline only to the extent justified by their uncertainty bounds.

The designers of Zanzibar describe the importance of relating changes to access rights to the history of the content being served. The design question extends to every institution that relies on another to complete an operation. The parties need to agree on the event each recognises as binding and the evidence of its order each will accept if their accounts diverge. [46]

Recording a successful handover establishes that the neighbouring service accepted the work. The obligation extends as far as the terms of the undertaking prescribe. Under some arrangements delivery completes the undertaking, and under others the terms leave the institution with a duty of correction or recall that extends beyond the first use of the information. The end-to-end argument in system design places the knowledge needed to establish a function at the centre of decisions about where to implement it. Security adds the question of who has standing and power at that location. [47]

### 11   Composition through change

The assumptions a component makes about its surroundings are clearest at the boundaries of its guarantee. Consider a service that preserves a permission for the intended person as long as identifiers keep their meaning. The directory on which the service relies assigns identifiers uniquely within each edition. Suppose a new edition reassigns number 41 to a different person. The directory honours its guarantee even as the premise of the first service’s guarantee fails for an instruction that spans the replacement.

To establish composition, engineers must justify each assumption in the setting in which the component runs and show that the resulting guarantees imply the desired property of the whole. Where guarantees depend on one another, the argument must explain how the obligations are first established and how each successive step preserves them. Two services each promising progress once the other moves first illustrate the danger of treating mutual expectation as evidence. [48, 49]

The identifier that connects a proof to an executable transmits assumptions across a boundary. At the scale of an agent those assumptions travel through the permission linking the agent to a tool. At the scale of an institution they travel through the agreement linking an operator to a supplier. Formal approaches to composition specify the environment and interaction model within which their guarantees hold. Transferring a result into a different environment calls for a new argument about the correspondence. [50]

The collective effect of permitted local decisions sometimes violates a condition governing the whole. Each subsidiary respects its allocation of access, and the union of those allocations empowers a single agent to approve and execute a change it proposed. The emergency routes agreed by members of a network meet each individual commitment in isolation and exceed a common facility’s capacity upon joint activation. Systems safety and the study of tightly coupled organisations explain why interactions of normally functioning parts belong in an inquiry into failure. [51, 52]

Successive versions of a service share responsibility across time even if the computers that run them operate in entirely different periods. Work issued by the first is input to the second. Its place in the interface extends to the history that establishes both the identity of the instruction and the authority behind it. In this sense successive versions are components of one system.

Sound reasoning about migration relates the old and new representations to a common account of what has been decided. The argument must extend through the intermediate configurations of a rollout and the mixtures of versions it permits. The treatment of work in transit is as important on the return to an earlier version as on the outward journey. Research on refinement mappings provides a basis for relating representations, and work on dynamic software updating and consistent network updates addresses the behaviour of systems during change. [53, 54, 55]

Consider a failed migration for which the copy available for restoration records forty outstanding instructions. Since the copy was made, some have reached completion and others have been withdrawn. The balance has passed to external parties and awaits confirmation. Restoring those forty records accurately would misrepresent the current status of the instructions. The recovery procedure needs evidence of subsequent decisions and external effects as well as an explicit way of treating outcomes that still await resolution.

Two systems with identical current access lists and installed software warrant different security judgements if an earlier delegation leaves one able to produce a prohibited effect that the other has ruled out. Any description of state used to establish the property must preserve that distinction. History enters the theory through the differences it makes to what is still possible or owed.

### 12   The continuing force of evidence

Proofs retain their mathematical force under fixed definitions and premises. The history of their application turns on the history of the systems to which those premises refer. For a dispute about yesterday’s operation, the theorem about an earlier executable sometimes settles a question left open by a certificate issued this morning for its successor. The value of each item of evidence depends on the claim it supports about a particular object under conditions that held over a particular interval.

The loss of evidence for compliance leaves the obligation intact. Institutions sometimes fulfil their obligations through the fortunate coincidence of circumstances. They sometimes know exactly what they owe and have already surrendered the last means of doing it. Any account of reliance must distinguish the quality of a decision from the truth of the proposition on which it rests.

For each event, the first question concerns whether the property actually held. The applicability of the cited argument depends on its correspondence to the system responsible for the event. The strength of the evidence available at decision time must be judged against the stated standard for action. The inquiry into conduct then asks which argument the decision maker actually used.

Consider an operation performed for an eligible person following a change of identifiers. The old argument about identity has ceased to apply to the new identifiers. If independent evidence establishes identity and current entitlement in time and the decision rests on that evidence alone, the property holds and the decision has adequate support. In a second case the decision rested entirely on the obsolete argument and the independent evidence first came to hand the following day. The same entitlement holds in both cases, and only the first decision meets a standard that calls for present evidence of identity.

Attestation reports evidence about selected attributes of a system under specified conditions. Changes in the interval from evidence production to reliance affect what a verifier is justified in concluding. The analysis must account for the reliability of the instrument and the coverage of the observations it selects. Several reports that appear independent sometimes originate in a single source under the control of an opponent. [56]

Maintaining the argument entails recording which premises support each conclusion and which decisions depend on each conclusion. Changing the identity provider reopens the argument for the identity of the recipient. The argument that the stored edition matches an independently maintained manifest stands on different grounds. If both depend on a shared service for interpreting the records, both arguments must show that dependency. Where several independent arguments support a conclusion, the loss of one leaves the others available.

Research on truth maintenance and belief revision examines the implications of changing the grounds for a conclusion. Safety engineers encounter a related question in the maintenance of safety cases over years of operation. Work on adaptive security cases goes further by coordinating changes to a running system with changes to the argument for its security. These traditions provide direct precedents for reasoning about continuing validity. [57, 58, 59, 60, 61]

For delegated action, reconsideration must reach decisions already taken on the strength of the displaced premise. Restoring a sound argument for new decisions leaves an open question about the earlier ones. Tracing the premise to pending operations establishes which decisions are still subject to intervention. Tracing it to effects already produced establishes where the institution owes an account or a remedy.

The interval for preventive review opens as the grounds for action change. It closes for each pending effect at the last opportunity to act upon that change. Beyond that point review serves the continuing purposes of accountability and remedy.

### 13   The dynamics of protection

Suppose an organisation starts a week with one hundred known defects and identifies eighty more. Closing fifty leaves one hundred and thirty open cases under the assumption of distinct cases and one closure per defect. The direction of change in underlying exposure is still an open question. Discovery changes what the organisation knows about a condition that has perhaps existed for years. Protection alters the circumstances under which that condition leads to harm.

For a single defect, the interval from the onset of exposure to the first useful indication measures the portion of the history spent waiting for a warning. Diagnosis and the construction of a remedy account for part of the interval from warning to protection. Independent validation and deployment determine how quickly a proposed remedy reaches the systems at risk. Confirmation of its effect establishes how far that protection extends in practice. Restrictions on use sometimes end exposure ahead of deployment, and the return of a machine from storage risks reopening it later. The measure of exposure must include repeated intervals and identify the periods for which the evidence is partial.

For a strictly sequential response measured from a common origin, prevention by repair depends on completing the entire process through effective deployment ahead of the first adverse use. Parallel work changes the calculation to one about the longest chain of dependent work. The time to containment measures a different interval from the time to recovery. Once discovery accelerates, a delay shared by many repairs such as the absence of an accurate inventory sometimes dominates the benefit of further gains in discovery.

Publication of a remedy changes what others know, and deployment changes the relative attraction of the systems still exposed. The revision of Project Zero’s disclosure policy in November 2026 illustrates the importance practitioners attach to the interval separating a released fix from its adoption. Assumptions about an opponent’s speed are planning judgements to be tested against evidence. [62]

Each intervention shapes the conditions of the next defensive decision. Frequent modifications invalidate evidence and consume reserves needed for investigation. The difficulty of attributing a new failure to a particular change grows with the number of changes under consideration. Compare policies over the history of exposure each produces and the disruption it imposes through recovery. For cumulative expected harm, combine the rate of loss over the operating interval with distinct costs incurred at interventions. Assign each loss to one account and count a shared consequence of several defects once.

The usefulness of expected loss depends on the interests to which the measure is applied. Certain interests impose constraints that determine which actions are admissible in the first place. Losses borne by different people sometimes have distinct units of value, and estimates of probability are least dependable in some of the cases with the greatest consequences. Separate constraints and accounts of the distribution of losses preserve distinctions that an aggregate would settle by arithmetic. For adaptive opponents, examine how the judgement changes over a class of plausible responses that extends to choices made in reaction to the defence. [63, 64]

The value of an earlier decision is measurable in the alternatives it restores. Suppose a change takes effect at noon and three instructions will commit at intervals of two hours starting at one. Locating and withdrawing an instruction takes an hour from the first dependable warning. At half past twelve a warning leaves two instructions within reach. At half past two the final instruction alone is still within reach. By half past four the institution still has time to learn exactly which instructions were affected, and the last opportunity to prevent any of the three effects has passed.

The calculation assumes capacity to handle every affected instruction at once. If a single reviewer must examine them in sequence, the order in which work is undertaken enters the result. If one withdrawal also suspends a legitimate service, a count of the actions prevented captures only part of the effect of intervention. The benefit of extra time depends on what the institution has organised itself to do with it.

For each pending action, the record must establish how early the grounds for reconsideration were available and how long the responsible party took to recognise them. The deadline for effective intervention determines how much time that party had to act. Delays in observation call for different remedies from delays in decision. Both differ from a timely decision that reached a party with limited power to implement it.

The value of defensive speed depends on the set of losses still preventable at the time the defender acts.

## IV   The government of autonomous power

### 14   Intelligence and authority

Decisions about how far a system is free to investigate are distinct from decisions about how much power to confer upon it. The value of that distinction grows with the competence of the investigator. Reasoning across the entire organisation sometimes reveals a remedy that touches every service. The breadth of the inquiry is a poor measure of the authority appropriate to its execution.

Consider a defender with access to confidential records and the power to revise the code that interprets them. If the defender also controls distribution of that code, its judgement reaches every installation served by the distribution channel. Add the power to suspend service and the potential loss extends far beyond the scale of any one service it protects. The first object of review is the authority accumulated across those roles.

Early work on capabilities and the protection of information established ways of specifying which powers a computation exercises and on behalf of whom. The confused deputy problem concerns a program induced to use its own authority in performing work for another party. In the case of an intelligent agent the same issue arises as the agent selects its own intermediate objectives. It arises again in the authority the agent exercises through its choice of instruments and the work it commissions from other agents. [65, 66, 67, 68]

The design proposed here distinguishes five functions according to the judgement each contributes to a consequential action.

Discovery identifies a condition of concern and proposes a course of action for evaluation against the interests at stake. The evaluation must also account for the costs that intervention itself imposes. Certification establishes a stated claim about the proposal under explicit assumptions. The result informs the mechanism responsible for enforcement, which restricts action to the powers actually granted. Execution produces an effect for which the executing party owes an account.

The case for independent control arises wherever an error in one function would otherwise settle a judgement entrusted to another. Counting the agents that perform the work measures its distribution across instances. If those agents share a mistaken specification and the same authority over its revision, they constitute a single point of failure for that question.

Suppose a system proposes a change and produces a proof of compliance. The independent checker evaluates the proof against a rule selected by the institution. The authority responsible for deployment binds the approved result to a particular artefact and specifies the scope and duration of the grant. The mechanism controlling execution restricts admission to the change covered by the grant. If the proposer is also free to weaken the rule, the institution has delegated power to decide what will count as success. The shortest route to a perfect record is a rule that every action satisfies.

Emergencies reveal the practical significance of drawing the boundaries of a grant carefully. Deferring a particular class of transfers involves a narrower power than suspending a communication service. Closing the institution’s account with a supplier reaches further still. The power to interrupt equipment that relies on the service belongs to the authority responsible for that equipment. Designing the mechanism to expose each power separately lets the institution grant the least authority adequate to the task and limit the harm to other activities.

### 15   The security of the defender

The logic and implementation of a checker determine the force of its verdict. Confidence in its executable also depends on the means of translation and distribution, and its interpretation of authority draws on a rule established elsewhere. Verification directs attention towards the components and assumptions on which trust ultimately rests. The architecture must identify the limits of their power and preserve an independent route for challenging the grounds for trust.

Thompson’s reflections on trust in translation tools exposed the importance of the relation of source to executable. Wheeler’s work on diverse double-compiling studies a method for examining that relation under explicit trust and correspondence assumptions. Research on software provenance addresses the steps through which software is produced. Research on update systems studies how parties divide authority over distribution and restore that authority following compromise. Provenance establishes the history of production, and correct behaviour calls for a further argument. [69, 70, 71, 72]

The Simplex architecture studies how a more complex controller operates under protection from a simpler arrangement capable of taking over. Formal work on runtime protection studies the conditions under which transfer of control preserves a safety property. Control barrier functions and shielding provide related ways of restricting decisions to actions certified under a model. Each application needs evidence that the protective mechanism observes the facts relevant to its decision in time to intervene. Even a timely observation has practical value only if an admissible intervention is feasible and control passes soon enough for it to take effect. The proof for one model of motion or a discrete game travels only as far as the justified correspondence to the new setting. [73, 74, 75, 76]

For a defender that changes itself, review extends to the path through which it alters its own conduct. Authority to introduce a new model raises a different question from authority to amend the policy against which the model is judged. Changes to the checker or to the evidence available for review affect the institution’s grounds for accepting the result. The successor’s first decisions concern the work already in progress at the time of replacement. Resuming an investigation or a scheduled change is a decision about continuing authority, as is the restoration of a suspended permission.

If the reserve depends on the primary identity service for activation, loss of that service also disables the reserve. Human supervisors deprived of routine experience through automation face a related impediment. Bainbridge identified the tension in assigning exceptional work to people who have lost the ordinary opportunities to practise it. [77]

Independence in recovery is a claim about a specified loss. Test the reserve under conditions in which the primary component has ceased to function or its reports warrant doubt. The exercise must establish who has authority to enter the reserve mode and how the work proceeds there. The return to ordinary authority must preserve the decisions taken during the interruption. The successful start of replacement software establishes only part of that capacity.

### 16   Dependence and collective failure

One million instances of a system represent one million opportunities to perform work. The extent to which they represent independent judgements depends on the sources of their errors.

Distribution through a common channel exposes many installations to one faulty change. Even installations with independent means of distribution are vulnerable to a shared error of interpretation if their decision makers reason from the same evidence. Services that differ in both respects still transmit the consequences of failure through their dependence on one another.

The July 2024 CrowdStrike incident illustrates the scale of a change distributed through a common channel. The company attributed crashes on affected Windows systems to a configuration content update. Estimating how frequently different AI systems make the same reasoning error calls for separate evidence. [78]

In an experiment with independently developed versions of software, Knight and Leveson found coincident failures more frequent than an assumption of independent failure predicted. Their result and later work on design diversity caution against inferring independence from separate development. Analyses of software monoculture apply related concerns to the structure of markets and infrastructure. [79, 80, 81]

Suppose a shared condition defeats every assessor on one per cent of cases. On the other cases assume independent misses with probability one tenth each. With two assessors the chance that both miss is 1.99 per cent. With four assessors the corresponding figure is 1.0099 per cent. As the number grows indefinitely the probability approaches a floor of one per cent. The figures follow from the assumptions, and the existence and size of any common component in practice are matters for measurement.

Studies of diversity gain much of their practical value from measuring what a second assessor contributes on the cases the first misses. To distinguish variation in models from variation in suppliers, compare multiple models from the same supplier and extend the comparison across suppliers. Vary the evidence separately from the method of reasoning and keep an independent account of the effect of changes in the evaluation criterion. Alongside joint errors, report the frequency with which both assessors abstain and the cost of resolving disagreements. One independent source of evidence sometimes contributes more to the diversity of judgement than a second model asked to read the first source.

Suppose every member of a network reserves capacity at a common facility sufficient for its own busiest period. Each tests the facility separately until a common disruption sends all of them there at once. The reserves which each member counted in full represent one finite resource. Models of interdependent networks and financial networks study how the consequences of connectivity depend on the kind and magnitude of disturbance. Applying an analogy to computing calls for an account of the actual dependency and the resource it consumes. The conditions under which failure propagates determine the reach of the analogy. [82, 83]

Strategic dependence also arises through uncertainty about the purposes of others. Suppose one institution restricts access to a shared resource for its own protection. Another interprets the restriction as a possible sign of wider withdrawal from cooperation and secures scarce alternatives in advance. The first interprets that response as evidence of growing danger. The security dilemma concerns this reciprocal adjustment under uncertainty about intentions. Cascades produced by a shared technical fault have a different cause. [84]

At collective scale, the test of a protective measure includes what it asks of everyone else on the day they need protection too.

### 17   The political economy of proof

The discovery of a defect in a widely used component benefits organisations far removed from the one that financed the work. Once published, a proof about that component is available for repeated use at low marginal cost. Establishing which installations are affected and whether local assumptions hold occupies people who also have to preserve the means of checking the proof. The work of integrating a remedy competes for those same resources. These differences determine where the supply of protection falls short. [85, 86, 87]

The incentive to contribute depends on how individual efforts combine to produce protection. One successful proof sometimes serves every user of a common library. At the other extreme one neglected interface is enough to defeat the protection purchased at every other interface. Several institutions contributing to a reserve service add capacity up to the point where a shared constraint binds. The economics of public goods and interdependent security helps explain why each arrangement rewards a different distribution of effort. [88, 89, 90, 91]

Consider the purchase of a system intended to serve for decades. The supplier knows far more than the buyer about the cost of reconstructing its evidence through successive changes. The buyer knows more about the uses to which the system will be put. People outside the transaction sometimes pay the greatest share of the cost of a mistaken decision. Paying by the number of repairs rewards the supplier for closing cases. The buyer’s interest extends to the consequences of each repair in use. Research on externalities helps identify who pays for these consequences, and work on asymmetric information and agency costs explains why the parties value different measures of performance. [92, 93, 94]

One useful object of collective provision is an enduring record of what has been established about shared software. Future investigators need the definitions that fix the meaning of each claim and the assumptions that delimit its scope. Checking the proof calls for access to the proof object and to the tools and build information that connect it to a particular edition. The history of a claim also records the counterexamples that prompted corrections. Preserving a withdrawn claim sometimes has as much value as preserving its replacement. The earlier claim identifies the decisions that call for retrospective review.

Participants need rights of inspection that extend to reporting errors and contesting interpretations of the work. The right to take an independent copy preserves the record through a loss of custody. Local integration calls for separate finance, and a regional service responsible for intervention at a deadline needs provision for the capacity to act. Each undertaking serves a different constituency and is exposed to a different form of failure.

Work on collective action and the governance of shared resources directs attention to the distribution of contributions and the organisation of oversight. The power to amend the terms of participation has particular importance in the settlement of disputes. In a system governed at several centres, a common body would maintain evidence for shared components and local operators would determine applicability. Where their judgements diverge, an independent body would hear the challenge. This division makes responsibility explicit at the points where one institution relies on the judgement of another. [95, 96, 97, 98]

### 18   The limits of delegated rule

Some conflicts of security arise from disagreement over legitimate ends. The power a defender seeks to interrupt a service comes into tension with the operator’s commitment to its continuity. Investigators have reasons to preserve records that people described in those records have reasons to correct or delete. Mathematical reasoning helps establish which combinations of these obligations are jointly feasible. The decision to prefer one feasible arrangement to another is an exercise of authority.

The theory of institutions distinguishes rules for conduct from the rules through which institutions recognise and amend them. The distinction extends to the procedure for applying a rule to a disputed case. Systems that modify their own policies bring the issue into the design of software. Compliance with the currently installed rule leaves open the question of what authorised the change. Establishing how fully the public understood the change and how faithfully it preserved earlier commitments calls for evidence about the process itself. [99, 100, 101]

Powers allocated through architecture shape the practical choices open to others. Control of a default rule reaches every decision taken under it, and control of the update channel extends that influence across installations. The power to determine how a system interprets identity reaches every person who depends on that interpretation. Whoever controls the retention of evidence also shapes the prospects for review. Work on the separation of powers and regulation through technical design helps identify these sites of authority in the governance of communications infrastructure. [102, 103, 104, 105]

Even sparing use of a trusted defender’s discretion to suspend an entire class of activity leaves others dependent on the continuing judgement of its operator. Their interest in freedom from arbitrary interference extends beyond the frequency of mistaken interventions. [106]

Institutions delegating exceptional power must settle the grounds for invocation and the scope of permitted action. The term of the grant determines how soon an independent authority has to review an extension and under what conditions ordinary authority returns. People subject to an intervention need an account of its effect on them and a practical route to challenge a description of their conduct. Effective review extends beyond disclosure of internal records to a reasoned response from a body empowered to correct the consequences. [107, 108]

The designation of an event as a security emergency alters which powers people are prepared to confer and which delays they are prepared to tolerate. The political effects of the language used to describe danger warrant scrutiny distinct from the evaluation of evidence about its probability. [109]

The legitimacy of autonomous defence as an exercise of delegated power rests in part on the continuing capacity of the governed to discover the terms of delegation and obtain their revision through an accountable challenge.

## V   The preservation of future action

### 19   Irreversibility and recovery

Repair changes the future behaviour of a system in an environment already altered by its earlier actions. Disclosure changes what another party knows, and the destruction of evidence changes what a future inquiry will be able to establish. Physical action alters the conditions under which subsequent decisions will be made. Once resources pass into another party’s hands, recovery depends on the authority that party holds over them.

The reversibility of an operation is relative to the interest under consideration. Reversing an accounting entry in full leaves open the question of an opportunity lost during the interval. Even a restored file that matches an earlier copy exactly derives its value as evidence from what is known about the origin of that copy. The weight accorded to it in a later inquiry depends on the history of the intervening versions and the decisions taken in reliance on them.

Upon learning of an error in a fact on which others relied, the institution needs some means of identifying the decisions still exposed to the error. Records organised by actor help establish what a person was entitled to do. Records organised by dependency identify which future actions a particular correction ought to reach. Each arrangement reveals information about the parties to the original decision. The need to preserve a route for correction must be reconciled with limits on who has access to that history and the purposes for which it is retained. The same decision establishes how long the institution will keep that history.

The act of correcting a record creates a new occasion for disclosure. Sending revised material to every earlier recipient supposes that those recipients are still entitled to it. In some cases even a notice that identifies the subject of the correction conveys new information. Each remedial act calls for a present basis of authority, as does each exercise of the power to revoke an earlier decision.

The transition from prevention to containment shifts the purpose of intervention from forestalling the event to limiting its propagation. Restoration returns a function to service, and the reconstruction of trust establishes grounds for relying on that function again. If the institution loses its record of outstanding delegations during recovery, the future conduct of the restored service is still in doubt.

Dijkstra’s work on self-stabilisation asks how a system reaches legitimate behaviour from arbitrary states under specified dynamics. Byzantine agreement addresses the related problem of coordination in the presence of participants that depart from the prescribed protocol. Castro and Liskov’s study of proactive recovery shows how repeated renewal of replicas supports protection over a long period under a bound on faults within each window of vulnerability and the other assumptions of their design. [110, 111, 112]

The prospects for dependable service depend on the rate and concentration of failure relative to renewal. The institution must also preserve the means of renewal themselves. The operational definition of resilience identifies which essential functions will continue during a loss of service and how long an interruption the institution undertakes to tolerate. Establishing confidence in restoration calls for evidence about the recovered service and the resources available for the next incident. Engineering guidance on resilience situates this work across the full period of operation. [113]

The more enduring the consequences of an action, the greater the share of the work of justification that belongs in the period during which refusal or revision still has practical force.

### 20   Viability under partial observation

The distinction separating present compliance from future security turns on the existence of a course of action. One system satisfies every current constraint in a state from which a permitted disturbance will force a violation under every available response. Another system with identical measurements of present service retains the reserve needed to meet that disturbance.

Viability theory studies the conditions under which evolution within a set of constraints is possible. Work on invariance in control addresses a related question about the preservation of a set under specified dynamics. In differential games and reactive synthesis the outcome also depends on the order in which the parties exercise their choices. For security the information available to the defender determines the admissible strategies in conjunction with the limits of its authority and resources. [114, 115, 64, 116]

Suppose the governing rule at a deadline calls for release if a mandate is active and a hold if it has ended. The sole observation available to the defender is an earlier approval consistent with both states. The permitted responses at the deadline are release and hold.

For each true state there is a correct action, and every decision based on the shared observation violates the rule in one of the two states.

The order of the quantifiers determines how much knowledge we attribute to the defender. Choosing an action separately for every underlying state presumes knowledge of that state. Any implementable strategy prescribes the same action for histories that look identical to the defender. If the permitted sets of actions have an empty intersection, additional computation over the same evidence leaves the dilemma intact. [30, 117]

Moving the decision earlier in the history opens the possibility of obtaining a dependable observation that distinguishes the states. The same advance in time sometimes permits the appointment of an independent custodian authorised to take responsibility in either state. The prospect of obtaining better evidence changes what the defender expects to know at the deadline. Appointing a custodian changes what the institution is prepared to do. If transfer to the custodian counts as timely performance only under a revised commitment, the design must be assessed as an amendment to the terms.

The contribution of a reserve is the class of circumstances in which it restores a lawful course of action. Even a reserve that sits idle in ordinary operation sometimes protects the most consequential obligation in the system. Duplicating a channel that reports an obsolete fact leaves the problem of authority at the deadline intact. One independent and timely observation of the distinction that governs the decision would settle it entirely.

Timing assumptions also place limits on the guarantees attainable through coordination. Fischer and his colleagues established that deterministic consensus in their asynchronous model admits an execution that continues indefinitely short of a decision even with just one possible crash. The result concerns the loss of a guarantee in a model that also admits executions in which the participants reach agreement. Systems that depend on timely agreement need an account of the stronger timing assumptions or the alternative outcome they accept during a loss of coordination. [118]

One measure of a defensive intervention is the change it makes to the range of future circumstances in which essential obligations are still jointly attainable. The consumption of reserves reduces the options available for a subsequent decision, as does the surrender of information or of powers to other parties. Against these costs belongs the value of the time the intervention secures for that decision.

### 21   The boundary of knowledge

Uncertainty about which member of a known set of possibilities is actual differs from uncertainty about the adequacy of the set itself. Inquiry into the second question sometimes brings to light a party exercising influence through a channel outside the original model. It sometimes reveals an interest that warrants protection against a form of harm the model overlooked. The distinctive feature of such a discovery is that it changes the investigator’s conception of what is possible. Its significance for formal reasoning is the need to revise the space over which the reasoning was conducted.

Revising probabilities over the original possibilities redistributes confidence inside the model. The discovery of a channel outside the original set calls for an enlargement of the model itself. The new channel calls for a review of the claim that every route passes through a particular control. Its discovery also reopens questions about who received information and whether two forms of protection share a dependency. Each conclusion has to be reconsidered on its own premises.

Institutions have reason to preserve sources of disagreement with their own representation of the world. Independent records of outcomes let parties with different interests test the institution’s account against their experience. Competing implementations bring differences of interpretation to light through differences in behaviour. Incident reports acquire further value if the institution has a means of reopening a settled decision on the strength of the evidence they contain. Through these arrangements an institution learns to recognise distinctions beyond the scope of its original instruments.

The discovery of a previously omitted route leaves intact a well-supported account of one observed transfer and reopens the claim that the inquiry counted every transfer. The archive must preserve the earlier conclusion within its original scope alongside the grounds for revision. Future investigators will need to know why action appeared justified under the evidence then available as well as what later evidence establishes.

The ambition to discover every vulnerability expresses a valuable direction of effort. Commitments to people take effect long in advance of the completion of that effort. Security must extend to the period in which fundamental errors in the institution’s own account are still being discovered.

### 22   Research programme

Under what conditions does a system retain a strategy for meeting its obligations as it changes? The answer depends on which evidence reaches the defender in time for action within the limits of delegated authority. Formal methods and control theory provide ways of formulating these conditions. Distributed systems research and institutional design help identify the conditions that hold in practice. The scientific value of the formulation turns on the distinctions it permits investigators to test.

The first study would fix an obligation and enumerate the permitted histories of a transfer in a finite model. The order of approval and release relative to revocation would vary across histories subject to delay or loss of service. The study would compare a decision made at approval with a decision based on the age of evidence. Further comparisons would isolate the gain from ordering the decision with commitment and the gain from introducing an independently authorised alternative. The design would vary observation delay independently of service availability. The evaluator would receive a record of the underlying order separate from the record available to the defender. In selected trials an opponent would choose the timing within declared bounds.

The primary outcome is the set of initial information states from which a single admissible strategy succeeds for every allowed continuation. Report prohibited effects separately from missed deadlines and distinguish justified deferrals from outcomes still open to inquiry. The costs imposed on other parties belong in a separate account. For direct comparisons across designs the study would hold the obligations fixed. For a design that changes what counts as performance, publish the result under both the earlier obligation and the revised one.

The second study would trace the continuing use of displaced arguments from each altered premise to the conclusions that depended on it. The comparison would hold review of new work constant and vary whether the system also traces work already authorised. The study would measure the time needed to identify affected decisions and restore support for them. The proportion of pending effects still within reach of intervention would indicate how much preventive value the review retained. The study would use an independent reconstruction to test the classifications and establish which decisions escaped review and which interventions interrupted legitimate work in error.

The third study would examine collective dependence by varying the models independently of the evidence and decision rules they use. Changes in infrastructure would test how the joint distribution of failures responds to correlated demand and simultaneous loss of common services. The assessment of recovery would extend to the loss of the means of recovery themselves. The results would identify the conditions under which an additional defender with apparent independence improves the outcome and estimate the size of that contribution.

Each study permits a comparison of investments under a fixed budget. How much does more capable reasoning contribute relative to an observation that distinguishes the states relevant to a decision? How does the gain from deciding earlier depend on the scope of authority conferred? Which investments substitute for one another and which yield their greatest value in combination with an independent reserve?

The value of an advance in intelligence depends on which constraint binds in the setting to which that intelligence is applied.

## Principles of security

Each principle identifies a responsibility that an independent party has grounds to examine throughout the operation of a system.

### The terms of protection

**1   Purpose**  Identify the interests of the people entitled to protection and the essential functions they depend on throughout the term of the obligation.

**2   Opposition**  Establish which choices others are free to make in light of their observations and which premises those choices put at risk.

**3   Continuous examination**  Assign responsibility for continuing inquiry through retirement and for as long as earlier decisions still have effects.

### The grounds for trust

**4   Explicit claims**  State the scope of the property and connect each premise to the evidence that justifies its use in the present setting.

**5   Verifiability**  Design consequential operations and their means of modification to admit independent examination at a cost sustainable over time.

**6   Adequacy of evidence**  Establish which distinctions a decision depends on and whether the available observations settle them in time.

### The continuity of obligations

**7   Composition**  Trace the assumptions that components exchange across institutions and successive versions to establish the collective effect of permitted local actions.

**8   Temporal validity**  Specify the event at which authority must hold and trace each change of premise to the pending decisions still relying on it.

**9   Controlled change**  Establish who has power to amend obligations and how the implementation preserves continuing duties through interruption and return.

### The limits of action

**10   Bounded authority**  Separate freedom to investigate and propose from power over execution and from authority to amend the rule or certify its fulfilment.

**11   Irreversibility**  Set the standard of evidence at the last effective opportunity to intervene in light of the consequences that later repair will leave in place.

**12   Viability**  Preserve an authorised course of action for the circumstances the system undertakes to withstand under actual limits on information and resources.

### The institutions of security

**13   Diversity**  Establish the independence of protection and recovery against specified causes of failure under conditions of simultaneous demand on shared resources.

**14   Collective provision**  Fund the upkeep of shared evidence separately from local integration and secure reserve capacity through changes of ownership and technology.

**15   Legitimate control**  Preserve effective means of challenging decisions and obtaining redress through procedures empowered to withdraw authority and revise rules.

## The continuity of responsibility

Software places in human hands the power to decide once and have the decision take effect many times. Artificial intelligence adds the power to prescribe an objective and entrust the choice of future actions to a system that learns from experience. These capacities lengthen the interval over which an act of judgement has consequences.

As the institutions that exercise this power change, their successors inherit the software and the records that make it intelligible. They also inherit the instruments of control over decisions still in force. Some of those decisions bind the successor to perform a service. Others have set in motion actions the successor is now obliged to prevent. For effects already beyond recall the obligation takes the form of an account of what occurred and a remedy proportionate to the harm.

Successors need the means to establish which decisions still bind and to question the grounds for them in time to act. Those means must pass from one generation of systems to the next as deliberately as the powers themselves.

The lasting obligation of those who delegate power is to preserve the means of governing its effects.

## Formal foundations

The scope of the preceding claims depends on the models under which they are established. The following arguments use established methods from the study of knowledge in distributed systems and from the theory of games and verification. The figures in the examples follow from stipulated assumptions and serve to illustrate their consequences.

### I   What a record must preserve

Let H denote the histories admitted by a model up to a decision point. For each history h let O(h) represent the observations available to the decision maker up to that point along with its past actions. Write q(h) for the answer to a question about that history. Possible questions range from the authority for one pending action to the set of all decisions that depend on a withdrawn premise.

The record determines an exact answer if and only if histories producing the same record always have the same answer.

**O(h) = O(k)   ⇒   q(h) = q(k)     for all h, k in H.**

For necessity, any function of the record assigns a single value to each attainable record. For sufficiency, assign to each attainable record the answer for any history that produces it. Agreement across those histories makes the choice of history immaterial and establishes the existence of the function under the stated model. The cost of computation and storage affects whether the result is usable in practice. Its value for a decision also depends on the power to read the record in time.

For a migration let M(h) denote the representation the successor retains and Q the family of questions it undertakes to answer. Exact preservation of the answers holds precisely if every pair of histories merged by M agrees on every question in Q. Consider two histories that differ solely in the withdrawal of a pending authority. If a record of the principals with present access merges these histories, the pair refutes sufficiency for the question of withdrawal.

The family Q sets the scope of the result, since an undertaking to answer every possible question about a history entails preserving every distinction any question draws. Limiting the family helps explain what information a privacy-preserving record is free to discard. Extending that family later calls for a fresh test against the information already discarded.

### II   Knowing enough to act

For each h in H let D(h) contain exactly the feasible actions that the defender has authority to take and that meet the immediate objective. For each attainable observation o let B(o) contain every h with O(h) = o. For finite sets of histories and actions, one deterministic rule succeeds on every history if and only if the following condition holds.

**| ⋂ {D(h)   |   h ∈ B(o)} | ≥ 1     for every attainable o.**

Any successful rule must choose a member common to all these sets at o. The converse follows by assigning one common member to each attainable observation. If the defender undertakes to succeed for every possible outcome of a randomised choice, every action in the support must itself be acceptable throughout the class.

Knowing enough to act sometimes calls for less information than reconstructing the true state. Two histories that differ about entitlement still admit a common decision if the parties have authorised the same alternative in both. Where this alternative meets the full obligation, the defender is free to leave the private fact that distinguishes the histories with its original custodian.

In the deadline example of section 20 the active state permits release alone and the expired state permits a hold alone. With one shared observation the defender has two deterministic rules and each violates one obligation. Two distinct observations admit four rules and exactly one succeeds. Restoring the shared observation and adding a third action accepted in both states under a revised commitment yields one successful rule out of three. The counts describe the space of strategies, and probabilities of success would depend on the selection of strategies and cases.

The set of possible histories records which cases the evidence leaves open. Assigning probabilities to these cases equips the defender with a belief distribution. The decision problem changes if the criterion of success then shifts to performance in expectation. [119]

### III   One strategy over time

For a finite safety game with full observation let C be the permitted states. At x the defender chooses a feasible action d within its authority. There is at least one enabled action per state and every enabled action has at least one successor. The model represents loss of all available actions by a forced move to a failure state. The environment then selects any state in S(x,d), the set of all successors allowed by the model of hostile choices and disturbances. Starting from K(0) = C, apply the following rule at every round.

**K(n + 1) = {x ∈ C | ∃ enabled d with S(x,d) ⊆ K(n)}.**

The definition confines the result of the first application to a subset of C. Since a smaller target set admits at most the actions that qualify for a larger one, induction yields a decreasing sequence that stabilises by finiteness. At each state in the fixed point select one action that witnesses membership. The defining condition ensures that every possible successor also belongs to this set. Induction on the number of moves establishes safety for every finite prefix and hence throughout execution.

Conversely, from a state first removed in round n every enabled choice admits a successor outside K(n − 1). For a state first removed in round one, that successor is already outside C. For later rounds the induction hypothesis lets the environment force exit from C in at most n − 1 further moves. The bound of n moves proves maximality of the fixed point for the stated order of play.

Suppose states A and B have service and C₀ represents permanent loss. At A the defender chooses either to stay at A or to move to B. From B the defender has a single move that leads to C₀. From the initial set {A, B} the first round removes B and the second retains {A}. Both actions available at A preserve service over the first move. Perpetual service depends on choosing to stay at A at every decision.

With partial observation and perfect recall suppose observations depend on the current state and the transition model includes all memory relevant to safety. Take the set of states consistent with initial evidence and choose one action enabled and authorised throughout that set. For each feasible next observation, restrict the union of possible successors under the action to the states consistent with that observation. The action qualifies if every resulting set belongs to the winning collection. Starting with the collection of all subsets of C, the same finite calculation applied to sets of states yields the qualitative safety test under this model. [117]

Eventual completion calls for a separate account of progress under the assumed scheduling and resource conditions. For a time bound the model must settle whether it admits infinitely many steps in finite time. Bounded recovery has meaning only relative to the events that start and stop its clock.

### IV   Which histories belong together

Let π range over admissible strategies based on available observations. Fix the model and the possible initial states, then specify the order of moves and the assumptions governing scheduling. Write T(π) for the complete histories admitted under π across all permitted choices of opponents and disturbances with every outcome allowed by the transition relation. For a property P of individual histories and a property H of sets of histories, one design objective is the existence of a single π that meets both conditions.

**T(π) ⊆ P     and     T(π) ∈ H.**

The first condition checks each history and the second checks a relation over a collection. If the intended comparison holds the observer’s strategy fixed, form T(π,σ) for each observer strategy σ and impose the corresponding condition for every σ. The secrets vary within each collection according to the specification of what stays fixed across a comparison.

Fix the public input and let the public output copy a hidden bit. The two possible pairs of secret and output are (0, 0) and (1, 1). The public output is constant within each singleton collection even though across their union the observer learns the entire bit. Splitting the comparison by the very fact meant to stay private defeats the test. Probabilistic formulations call for explicit distributions and a model of observation. [11, 120, 121]

### V   Measurement and comparison

For each consequential event let R record actual reliance on an argument. Let J record whether adequate grounds were available at the time and V whether the argument applied to the deployed system. Use 1 for an established affirmative judgement and 0 for an established adverse judgement. Count events with R = 1 and J = 0 as reliance on grounds that fell short of the stated standard. Events with R = 1 and V = 0 represent reliance on an argument outside its scope. One event is eligible for both counts if it satisfies both criteria. Give open judgements a separate category and publish the denominator used for each measure. Assess whether the protected property actually held independently of these classifications.

For a continuing practice, measure how long reliance persisted beyond the loss of support and how long revalidation took. The interval from recognition of the change to the last opportunity for intervention measures the time left to act. For a transition record which obligations the tests cover and the proportion of transitions examined. Track failures in intermediate states through to completion or recovery. For revocation establish the scope of powers still exercisable and how long they persist. The remedy for effects already beyond recall calls for a separate account of their extent. Counts of newly identified obligations call for independent adjudication of their significance and prior omission.

For the example of common failure in section 16 let c be the probability of a shared condition that defeats every assessor. Conditional on the complementary event, assume independent misses with probability p per assessor. The law of total probability yields the joint miss probability for n assessors.

**Pr(all n miss) = c + (1 − c) pⁿ.**

For a specified operating horizon T, one possible measure of cumulative loss is the expectation of the sum of operating losses and the distinct costs of interventions.

**L(π) = E [ ∫₀ᵀ r(X(t)) dt + Σ c(k) ].**

The state X(t) describes the evolving system in its operational environment. Its description extends to the obligations and decisions still in force and the evidence available about them. The rate r measures losses per unit time and the sum covers distinct intervention costs incurred within the horizon. Expectation is under a declared model of opponents and disturbances for strategy π. If a robust comparison takes the worst case over a family of models, identify the family and the information available to the opponent in each.

Severity multiplied by exposure duration defines a useful index under fixed weights. Estimating expected harm from it calls for a model relating exposure to events and consequences. The index measures exposure under those weights, and the cost functional estimates loss under the declared model. The set of states admitting a winning strategy answers a different question about the possibility of meeting the obligations under the powers and assumptions with which the inquiry started.

## Sources and further reading

The numbering follows the order in which the works first enter the argument. Each linked title leads to the work itself or to a record of its publication. Some entries use short titles, and grouped citations extend to historical and conceptual precedents. The principles and research proposals express the author’s synthesis of these traditions.

### I   The object of security

1. Baldwin (1997) · [The Concept of Security, pp. 12–17](<https://dbaldwin.scholar.princeton.edu/sites/g/files/toruqf4596/files/dbaldwin/files/baldwin_1997_the_concept_of_security.pdf>)

2. Nissenbaum (2004) · [Privacy as Contextual Integrity](<https://digitalcommons.law.uw.edu/wlr/vol79/iss1/10/>)

3. Schelling (1960) · [The Strategy of Conflict](<https://books.google.com/books/about/The_Strategy_of_Conflict.html?id=bHAkAQAAIAAJ>)

4. Defense Science Board, Ware chair (1970, reissued 1979) · [Security Controls for Computer Systems](<https://www.rand.org/pubs/reports/R609-1.html>)

5. J. P. Anderson (1972) · [Computer Security Technology Planning Study, Vol. II](<https://seclab.cs.ucdavis.edu/projects/history/papers/ande72.pdf#page=1>)

6. Pnueli (1977) · [The Temporal Logic of Programs](<https://doi.org/10.1109/SFCS.1977.32>)

7. Alpern & Schneider (1985) · [Defining Liveness](<https://www.cs.cornell.edu/fbs/publications/DefLiveness.pdf>)

8. Bauer et al. (2011) · [Runtime Verification for LTL and TLTL, article 14](<https://www.isp.uni-luebeck.de/research/publications/runtime-verification-ltl-and-tltl.html>)

9. Bell & La Padula (1976) · [Secure Computer System. Unified Exposition and Multics Interpretation](<https://conferences.computer.org/sp/pdfs/early/bell76.pdf#page=1>)

10. Goguen & Meseguer (1982 symposium) · [Security Policies and Security Models](<https://doi.org/10.1109/SP.1982.10014>)

11. Clarkson & Schneider (2009 author manuscript) · [Hyperproperties](<https://www.cs.cornell.edu/fbs/publications/Hyperproperties.JCS.pdf>)

12. Schneider (2000) · [Enforceable Security Policies](<https://doi.org/10.1145/353323.353382>)

13. Ligatti et al. (2005) · [Edit Automata. Enforcement Mechanisms for Run-Time Security Policies](<https://doi.org/10.1007/s10207-004-0046-8>)

### II   Intelligence and the grounds for trust

14. Miller et al. (1990) · [An Empirical Study of the Reliability of UNIX Utilities](<https://ftp.cs.wisc.edu/paradyn/papers/fuzz.pdf>)

15. Le Goues et al. (2012) · [GenProg · A Generic Method for Automatic Software Repair](<https://doi.org/10.1109/TSE.2011.104>)

16. Smith et al. (2015) · [Is the Cure Worse Than the Disease? Overfitting in Automated Program Repair](<https://people.cs.umass.edu/~brun/pubs/pubs/Smith15fse.pdf#page=1>)

17. DARPA (2016) · [Cyber Grand Challenge](<https://www.darpa.mil/program/cyber-grand-challenge>)

18. DARPA (2025) · [AI Cyber Challenge results](<https://www.darpa.mil/news/2025/aixcc-results>)

19. Floyd (1967) · [Assigning Meanings to Programs](<https://userweb.cs.txstate.edu/~rp31/papers/Floyd.pdf#page=1>)

20. Hoare (1969) · [An Axiomatic Basis for Computer Programming](<https://ora.ox.ac.uk/objects/uuid%3Afd8af012-6a80-49e1-957d-f440a0029c43>)

21. Dijkstra (EWD 472) · [Guarded Commands, Non-Determinacy and Formal Derivation of Programs](<https://www.cs.utexas.edu/~EWD/transcriptions/EWD04xx/EWD472.html>)

22. Necula (1997) · [Proof-Carrying Code](<https://homes.cs.washington.edu/~mernst/teaching/6.893/readings/necula-popl97.pdf>)

23. CompCert · [The verified C compiler and its correctness guarantee](<https://compcert.org/>)

24. seL4 Foundation · [Proofs and assumptions for the seL4 kernel](<https://sel4.systems/Verification/proofs.html>)

25. Ringer et al. (2019) · [QED at Large · A Survey of Engineering of Formally Verified Software](<https://doi.org/10.1561/2500000045>)

26. Mokhov et al. (2018) · [Build Systems à la Carte](<https://doi.org/10.1145/3236774>)

27. Turing (1936, reprinted in The Essential Turing) · [On Computable Numbers, with an Application to the Entscheidungsproblem](<https://academic.oup.com/book/42030/chapter-abstract/355742425>)

28. Rice (1953) · [Classes of Recursively Enumerable Sets and Their Decision Problems](<https://doi.org/10.1090/S0002-9947-1953-0053041-6>)

29. Halpern & Moses (1990) · [Knowledge and Common Knowledge in a Distributed Environment](<https://doi.org/10.1145/79147.79161>)

30. Moses (2016 preprint) · [Relating Knowledge and Coordinated Action](<https://arxiv.org/abs/1606.07525>)

31. Wiener (1948) · [Cybernetics, or Control and Communication in the Animal and the Machine](<https://mitpress.mit.edu/9780262537841/cybernetics-or-control-and-communication-in-the-animal-and-the-machine/>)

32. Ashby (1956) · [An Introduction to Cybernetics](<https://www.ashby.info/Ashby-Introduction-to-Cybernetics.pdf#page=1>)

33. Holland (1992 edition) · [Adaptation in Natural and Artificial Systems](<https://mitpress.mit.edu/9780262082136/adaptation-in-natural-and-artificial-systems/>)

34. Kephart & Chess (2003) · [The Vision of Autonomic Computing](<https://apice.unibo.it/bin/view/Publication/AutonomiccomputingComputer36?language=en>)

35. Cheng et al. (2009) · [Software Engineering for Self-Adaptive Systems · A Research Roadmap](<https://people.cs.umass.edu/~brun/pubs/pubs/Cheng09.pdf>)

36. Biggio & Roli (2018) · [Wild Patterns](<https://doi.org/10.1016/j.patcog.2018.07.023>)

37. Vassilev et al. (2025) · [Adversarial Machine Learning, NIST AI 100-2e2025](<https://www.nist.gov/publications/adversarial-machine-learning-taxonomy-and-terminology-attacks-and-mitigations-0>)

### III   Security under change

38. Saltzer & Schroeder (1975) · [The Protection of Information in Computer Systems, principle (c)](<https://www.cs.virginia.edu/~evans/cs551/saltzer/>)

39. Miller, Yee & Shapiro (2003) · [Capability Myths Demolished](<https://cgi.cse.unsw.edu.au/~cs9242/papers/Miller_YS_03.pdf#page=1>)

40. Park & Sandhu (2004) · [The UCONABC Usage Control Model, p. 141](<https://profsandhu.com/cs5323_s17/UCON-2004.pdf>)

41. Broberg, van Delft & Sands (2015) · [The Anatomy and Facets of Dynamic Policies](<https://arxiv.org/abs/1505.02021>)

42. Gray & Cheriton (1989) · [Leases · An Efficient Fault-Tolerant Mechanism for Distributed File Cache Consistency](<https://web.stanford.edu/class/archive/cs/cs240/cs240.1076/readings/89-leases.pdf#page=1>)

43. Herlihy & Wing (1990) · [Linearizability · A Correctness Condition for Concurrent Objects](<https://www.cs.cmu.edu/~wing/publications/HerlihyWing90.pdf#page=1>)

44. Lamport (1978) · [Time, Clocks, and the Ordering of Events in a Distributed System](<https://doi.org/10.1145/359545.359563>)

45. Chandy & Lamport (1985) · [Distributed Snapshots. Determining Global States of Distributed Systems](<https://lamport.azurewebsites.net/pubs/chandy.pdf#page=1>)

46. Pang et al. (2019) · [Zanzibar. Google’s Consistent, Global Authorization System, §2.2](<https://www.usenix.org/system/files/atc19-pang.pdf>)

47. Saltzer, Reed & Clark (1984) · [End-to-End Arguments in System Design](<https://web.mit.edu/saltzer/www/publications/endtoend/endtoend.pdf#page=1>)

48. Jones (1983) · [Tentative Steps Toward a Development Method for Interfering Programs](<https://eprints.ncl.ac.uk/158160>)

49. Abadi & Lamport (1993) · [Composing Specifications](<https://www.microsoft.com/en-us/research/publication/composing-specifications/>)

50. Canetti (2001) · [Universally Composable Security · A New Paradigm for Cryptographic Protocols](<https://research.ibm.com/publications/universally-composable-security-a-new-paradigm-for-cryptographic-protocols>)

51. Perrow (1999 edition) · [Normal Accidents](<https://press.princeton.edu/books/paperback/9780691004129/normal-accidents>)

52. Leveson (2011) · [Engineering a Safer World](<https://mitpress.mit.edu/9780262016629/engineering-a-safer-world/>)

53. Abadi & Lamport (1991) · [The Existence of Refinement Mappings](<https://doi.org/10.1016/0304-3975(91)90224-P>)

54. Hicks & Nettles (2005) · [Dynamic Software Updating](<https://www.cs.umd.edu/~mwh/papers/HicksNettles03.html>)

55. Reitblatt et al. (2012) · [Abstractions for Network Update](<https://www.cs.cornell.edu/~jnfoster/papers/consistent-updates-sigcomm12.pdf>)

56. Birkholz et al. (2023) · [Remote ATtestation procedureS Architecture, RFC 9334, §10](<https://www.rfc-editor.org/rfc/rfc9334.html#section-10>)

57. Doyle (1979) · [A Truth Maintenance System](<https://doi.org/10.1016/0004-3702(79)90008-0>)

58. Alchourrón et al. (1985) · [On the Logic of Theory Change. Partial Meet Contraction and Revision Functions](<https://www.cambridge.org/core/journals/journal-of-symbolic-logic/article/abs/on-the-logic-of-theory-change-partial-meet-contraction-and-revision-functions/7ED837BAD5FB6D9A7C77906D73527F9C>)

59. Kelly & McDermid (2001) · [A Systematic Approach to Safety Case Maintenance](<https://doi.org/10.1016/S0951-8320(00)00079-X>)

60. Denney, Pai & Habli (2015) · [Dynamic Safety Cases for Through-Life Safety Assurance](<https://ntrs.nasa.gov/citations/20150011054>)

61. Jahan et al. (2020) · [MAPE-K/MAPE-SAC · An Interaction Framework for Adaptive Systems with Security Assurance Cases, pp. 197–209](<https://doi.org/10.1016/j.future.2020.03.031>)

62. Silvanovich (2026) · [Project Zero, Policy and Disclosure, 13 November](<https://projectzero.google/2026/11/disclosure-policy.html>)

63. Knight (1921) · [Risk, Uncertainty, and Profit](<https://www.loc.gov/item/21012860/>)

64. Isaacs (1965) · [Differential Games](<https://books.google.com/books/about/Differential_Games.html?id=rtlQAAAAMAAJ>)

### IV   The government of autonomous power

65. Dennis & Van Horn (1966) · [Programming Semantics for Multiprogrammed Computations](<https://doi.org/10.1145/365230.365252>)

66. Lampson (1974) · [Protection](<https://doi.org/10.1145/775265.775268>)

67. Hardy (1988) · [The Confused Deputy](<https://doi.org/10.1145/54289.871709>)

68. Abadi et al. (1993) · [A Calculus for Access Control in Distributed Systems](<https://doi.org/10.1145/155183.155225>)

69. Thompson (1984) · [Reflections on Trusting Trust](<https://doi.org/10.1145/358198.358210>)

70. Wheeler (2009) · [Diverse Double-Compiling](<https://dwheeler.com/trusting-trust/dissertation/wheeler-trusting-trust-ddc.pdf#page=1>)

71. Torres-Arias et al. (2019) · [in-toto](<https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias>)

72. Samuel et al. (2010) · [Survivable Key Compromise in Software Update Systems](<https://ssl.engineering.nyu.edu/papers/samuel_tuf_ccs_2010.pdf>)

73. Sha (2001) · [Using Simplicity to Control Complexity](<https://doi.org/10.1109/MS.2001.936213>)

74. Slagel et al. (2024) · [A Formal Verification Framework for Runtime Assurance](<https://ntrs.nasa.gov/citations/20230017350>)

75. Ames et al. (2017) · [Control Barrier Function Based Quadratic Programs for Safety Critical Systems](<https://doi.org/10.1109/TAC.2016.2638961>)

76. Alshiekh et al. (2018) · [Safe Reinforcement Learning via Shielding](<https://doi.org/10.1609/aaai.v32i1.11797>)

77. Bainbridge (1983) · [Ironies of Automation](<https://doi.org/10.1016/0005-1098(83)90046-8>)

78. CrowdStrike (2024) · [Executive summary of the root cause analysis of Channel File 291](<https://www.crowdstrike.com/content/dam/crowdstrike/www/en-us/wp/2024/08/Executive-Summary_Root-Cause-Analysis_Channel-File-291.pdf#page=1>)

79. Knight & Leveson (1986) · [An Experimental Evaluation of the Assumption of Independence in Multiversion Programming](<https://doi.org/10.1109/TSE.1986.6312924>)

80. Littlewood, Popov & Strigini (2001) · [Modeling Software Design Diversity](<https://doi.org/10.1145/384192.384195>)

81. Geer et al. (2003) · [CyberInsecurity. How the Dominance of Microsoft’s Products Poses a Risk to Security, report commissioned by CCIA](<https://www.schneier.com/essays/archives/2003/09/cyberinsecurity_the.html>)

82. Buldyrev et al. (2010) · [Catastrophic Cascade of Failures in Interdependent Networks](<https://doi.org/10.1038/nature08932>)

83. Acemoglu et al. (2015) · [Systemic Risk and Stability in Financial Networks](<https://doi.org/10.1257/aer.20130456>)

84. Jervis (1978) · [Cooperation under the Security Dilemma](<https://doi.org/10.2307/2009958>)

85. Anderson (2001) · [Why Information Security Is Hard · An Economic Perspective](<https://www.acsac.org/2001/papers/110.pdf#page=1>)

86. Anderson & Moore (2006) · [The Economics of Information Security](<https://doi.org/10.1126/science.1130992>)

87. Samuelson (1954) · [Pure Theory of Public Expenditure](<https://courses.cit.cornell.edu/econ335/out/samuelson_pure.pdf#page=1>)

88. Hirshleifer (1983) · [From Weakest-Link to Best-Shot. The Voluntary Provision of Public Goods](<https://doi.org/10.1007/BF00141070>)

89. Hirshleifer (1985) · [From Weakest-Link to Best-Shot, correction, pp. 221–223](<https://doi.org/10.1007/BF00179743>)

90. Varian (2004) · [System Reliability and Free Riding](<https://doi.org/10.1007/1-4020-8090-5_1>)

91. Kunreuther & Heal (2003) · [Interdependent Security](<https://doi.org/10.1023/A:1024119208153>)

92. Coase (1960) · [The Problem of Social Cost](<https://doi.org/10.1086/466560>)

93. Akerlof (1970) · [Market for “Lemons”](<https://doi.org/10.2307/1879431>)

94. Jensen & Meckling (1976) · [Theory of the Firm. Managerial Behavior, Agency Costs and Ownership Structure](<https://doi.org/10.1016/0304-405X(76)90026-X>)

95. Olson (1965) · [The Logic of Collective Action](<https://catalogue.bnf.fr/ark%3A/12148/cb33121643j>)

96. Ostrom (1990) · [Governing the Commons](<https://doi.org/10.1017/CBO9780511807763>)

97. Hess & Ostrom, eds. (2007) · [Understanding Knowledge as a Commons](<https://www.jstor.org/stable/j.ctt5hhdf6>)

98. Ostrom (2010) · [Beyond Markets and States. Polycentric Governance of Complex Economic Systems](<https://doi.org/10.1257/aer.100.3.641>)

99. Hart (1961) · [The Concept of Law](<https://catalogue.bnf.fr/ark%3A/12148/cb330386120>)

100. Fuller (1964) · [The Morality of Law](<https://lonlfuller.com/works/>)

101. Raz (1977) · [The Rule of Law and Its Virtue, Law Quarterly Review 93, p. 195 (bibliographic record)](<https://www.law.ox.ac.uk/sites/default/files/2024-12/Joseph%20Raz%20Bibliography%2011%20December%202024.pdf#page=17>)

102. Montesquieu (1748) · [De l’esprit des lois, livre XI, chapitre VI](<https://mjp.univ-perp.fr/textes/montesquieu.htm>)

103. Reidenberg (1998) · [Lex Informatica. The Formulation of Information Policy Rules Through Technology](<https://files.core.ac.uk/download/pdf/144222024.pdf#page=2>)

104. Lessig (1999) · [Code and Other Laws of Cyberspace](<https://hls.harvard.edu/bibliography/code-and-other-laws-of-cyberspace/>)

105. DeNardis (2014) · [The Global War for Internet Governance](<https://doi.org/10.12987/yale/9780300181357.001.0001>)

106. Pettit (1997) · [Republicanism, ch. 2 (link to a later edition)](<https://academic.oup.com/book/3937>)

107. Waldron (2008) · [The Concept and the Rule of Law](<https://digitalcommons.law.uga.edu/glr/vol43/iss1/2/>)

108. Kroll et al. (2017) · [Accountable Algorithms](<https://pennlawreview.com/2017/02/23/accountable-algorithms>)

109. Hansen & Nissenbaum (2009) · [Digital Disaster, Cyber Security, and the Copenhagen School](<https://doi.org/10.1111/j.1468-2478.2009.00572.x>)

### V   The preservation of future action

110. Dijkstra (1974) · [Self-Stabilizing Systems in Spite of Distributed Control](<https://www.cs.utexas.edu/~EWD/transcriptions/EWD04xx/EWD426.html>)

111. Lamport, Shostak & Pease (1982) · [The Byzantine Generals Problem](<https://lamport.azurewebsites.net/pubs/byz.pdf#page=1>)

112. Castro & Liskov (2000) · [Proactive Recovery in a Byzantine-Fault-Tolerant System](<https://www.usenix.org/conference/osdi-2000/proactive-recovery-byzantine-fault-tolerant-system>)

113. NIST (2021) · [Developing Cyber-Resilient Systems, SP 800-160 Vol. 2 Rev. 1](<https://csrc.nist.gov/pubs/sp/800/160/v2/r1/final>)

114. Aubin (1991) · [Viability Theory](<https://viability-theory.org/en/node/51>)

115. Blanchini (1999) · [Set Invariance in Control](<https://doi.org/10.1016/S0005-1098(99)00113-2>)

116. Pnueli & Rosner (1989) · [On the Synthesis of a Reactive Module](<https://doi.org/10.1145/75277.75293>)

117. Chatterjee et al. (2007) · [Algorithms for Omega-Regular Games with Imperfect Information](<https://lmcs.episciences.org/1094>)

118. Fischer et al. (1985) · [Impossibility of Distributed Consensus with One Faulty Process](<https://groups.csail.mit.edu/tds/papers/Lynch/jacm85.pdf#page=1>)

### Formal foundations

119. Kaelbling et al. (1998) · [Planning and Acting in Partially Observable Stochastic Domains](<https://doi.org/10.1016/S0004-3702(98)00023-X>)

120. Shannon (1948) · [A Mathematical Theory of Communication](<https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf#page=1>)

121. Shannon (1949) · [Communication Theory of Secrecy Systems](<https://doi.org/10.1002/j.1538-7305.1949.tb00928.x>)

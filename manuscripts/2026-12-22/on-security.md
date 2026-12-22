<p id="front-p1" class="credit">MATEO PETEL     /     CRITICAL SYSTEMS</p>

<h1 id="front-p2" class="book-title">On Security</h1>

<p id="front-p3" class="subtitle">Foundations of security in the age of artificial intelligence</p>

<p id="front-p4" class="credit">THE FIVE ESSAYS     /     DECEMBER 2026</p>

<h3 id="book-contents" class="section">Contents</h3>

<p id="book-contents-p1" class="entry"><a href="#part-1">I     On Security</a></p>

<p id="book-contents-p2" class="summary">What does security mean if every program fulfils its specification?</p>

<p id="book-contents-p3" class="entry"><a href="#part-2">II     What a Proof Establishes</a></p>

<p id="book-contents-p4" class="summary">How long does a proof justify reliance on a changing system?</p>

<p id="book-contents-p5" class="entry"><a href="#part-3">III     The Duration of Authority</a></p>

<p id="book-contents-p6" class="summary">Which decisions still bind an institution once a mandate ends?</p>

<p id="book-contents-p7" class="entry"><a href="#part-4">IV     Who Governs the Defender?</a></p>

<p id="book-contents-p8" class="summary">How institutions share the powers of defence and the costs of failure</p>

<p id="book-contents-p9" class="entry"><a href="#part-5">V     The Preservation of Future Action</a></p>

<p id="book-contents-p10" class="summary">What we owe to those who inherit the systems we build</p>

<h3 id="guide" class="section">Guide to the text</h3>

<p id="guide-p1" class="guide">The chapter numbers follow the <a href="https://fraware.github.io/On-Security/editions/2026-12-20/">edition of 20 December 2026</a>. Chapter 12 joins the discussion of proof in Part II. Each formal argument appears beside the decision it illuminates. The fifteen principles close Part V alongside the account of responsibility across generations.</p>

<p id="guide-p2" class="credit">CRITICAL SYSTEMS     /     I OF V</p>

<h2 id="part-1" class="essay">On Security</h2>

<p id="part-1-p1" class="subtitle">What does security mean if every program fulfils its specification?</p>

<img src="../../docs/assets/2026-12-22/1.jpg" width="2400" height="1797" loading="lazy" alt="Passengers and cattle share a shallow ferry near a wooded bank. Small boats cross the open water to the right." />

<p id="part-1-p2" class="caption">Salomon van Ruysdael   ·   <a href="https://www.nga.gov/artworks/139458-river-landscape-ferry">River Landscape with Ferry</a>   ·   1649<br />National Gallery of Art, Washington   ·   2007.116.1</p>

<p id="part-1-p3" class="bodytext">By noon in Washington on 14 December 2020, departmental chief information officers owed the US Cybersecurity and Infrastructure Security Agency an attestation. They had to certify that the affected SolarWinds Orion devices on their networks had been disconnected or powered down. The <a href="https://github.com/cisagov/cyber.dhs.gov/blob/master/pages/ed-21-01.md" title="CISA (13 December 2020) · Emergency Directive 21-01, required actions 1, 2 and 5">emergency directive</a> had gone out the previous day.</p>

<p id="part-1-p4" class="bodytext">The most revealing provision came just ahead of the order to disconnect. Agencies with the expertise to act immediately had to <a href="https://github.com/cisagov/cyber.dhs.gov/blob/master/pages/ed-21-01.md" title="CISA (13 December 2020) · Emergency Directive 21-01, required actions 1, 2 and 5">preserve forensic images</a> and examine the evidence of intrusion. The directive sent everyone else straight to disconnection. The order in which an agency was to defend itself depended on what its people knew how to do in the time available.</p>

<p id="part-1-p5" class="bodytext">What the agencies were taking out of service was software used to manage their networks. Microsoft’s investigation identified malicious code in a <a href="https://www.microsoft.com/en-us/security/blog/2020/12/18/analyzing-solorigate-the-compromised-dll-file-that-started-a-sophisticated-cyberattack-and-how-microsoft-defender-helps-protect/" title="Microsoft (18 December 2020) · Analysis of the signed Orion component">digitally signed component</a>. In a filing on the day the attestations fell due, SolarWinds put the number of customers it believed had potentially installed affected products at <a href="https://www.sec.gov/Archives/edgar/data/1739942/000162828020017451/swi-20201214.htm" title="SolarWinds (14 December 2020) · Form 8-K, Item 8.01">fewer than 18,000</a>. Establishing which organisations had suffered <a href="https://www.gao.gov/products/gao-22-104746" title="US Government Accountability Office · GAO-22-104746, federal response to SolarWinds">further intrusion</a> was a separate investigation.</p>

<p id="part-1-p6" class="bodytext">Consider the distance from the signature on the software to the signature due at noon. The first attested to the origin of a release to which its recipients would entrust considerable power. Through the second an officer assumed responsibility for a claim about the reach of that power across an entire department. Every installation the department had lost track of would call the second signature into question.</p>

<h3 id="opening" class="section">The central problem</h3>

<p id="opening-p1" class="bodytext">Under what conditions does a decision taken in the past justify an exercise of power in the present? Whoever assumes responsibility for a software system inherits decisions that the system is already set to execute. Some create obligations that outlast the authority of the person who made them. Others confer powers that expire with the mandate. The successor needs evidence that distinguishes the two and the means to act on that distinction.</p>

<p id="opening-p2" class="bodytext">Artificial intelligence changes what passes from one signature to the next. In March 2026 <a href="https://blog.mozilla.org/en/firefox/hardening-firefox-anthropic-red-team/" title="Mozilla (March 2026) · Hardening Firefox with Anthropic’s Red Team">Mozilla</a> described how its engineers had validated security findings from an AI system and incorporated fixes ahead of a Firefox release. Extend that delegation to the decision to deploy a repair and the machine gains a say in the conditions under which every subsequent decision on the affected systems will take effect.</p>

<p id="opening-p3" class="bodytext">The central problem of security is how to keep that power subject to legitimate control throughout its exercise under conditions of uncertainty and strategic opposition.</p>

<p id="opening-p4" class="bodytext">I take security to consist in preserving the legitimate interests of those who depend on a system as the conditions of its operation change. For an essential service the undertaking extends to the capacity to act on trustworthy grounds in the future. The institution’s obligations to each party set the standard by which we judge its conduct. Evidence that the institution meets that standard helps prevent harm for as long as someone retains the power to act on a change in the evidence.</p>

<p id="opening-p5" class="bodytext">Imagine that intelligent machines continuously examine every generation of software under the authority of its owners. They repair each defect they discover and prove that the corrections satisfy their specifications. Grant them the further achievement of continuous autonomous defence throughout operation. Suppose every component behaves exactly as specified.</p>

<p id="opening-p6" class="bodytext">Grant the same success to the software that inventories a department’s machines. Suppose its specification covers every machine enrolled in the management service. The officer owes an answer about every affected machine. Who has undertaken to establish that every affected machine is enrolled?</p>

<p id="opening-p7" class="bodytext">The difficulty reaches into the design of the response itself. One service certifies an image for restoration and a second restores each certified image exactly once. If certification binds the institution at issue, the second service discharges its duty by proceeding. If the authority to restore depends on the evidence at execution, a fresh finding during the interval calls for a fresh decision. Both services satisfy the same local specifications under either reading.</p>

<p id="opening-p8" class="bodytext">Every consequential change raises two questions about the reach of authority. What will the system permit under the rules now in force? What will it still do by virtue of decisions already taken?</p>

<p id="opening-p9" class="bodytext">I want to follow this power from the first decision to trust a piece of software to the point at which an institution has to recover through means it still trusts. At each stage the machine acting on our behalf inherits part of the authority at issue. Its conduct changes what the next person in charge will know and what that person will be free to do.</p>

<h3 id="section-36" class="section">I   The object of security</h3>

<h3 id="s1" class="section">1   Interests and opposition</h3>

<p id="s1-p1" class="bodytext">In his analysis of security in political theory, <a href="https://dbaldwin.scholar.princeton.edu/sites/g/files/toruqf4596/files/dbaldwin/files/baldwin_1997_the_concept_of_security.pdf" title="Baldwin (1997) · The Concept of Security, pp. 12–17">David Baldwin</a> asks us to identify the people seeking protection and the values they wish to protect. How much protection do they seek against a given threat? The choice of means depends in part on the cost they are willing to incur over the period in question.</p>

<p id="s1-p2" class="bodytext">For the agency directing a disconnection the immediate gain is containment. For an investigator the cost of powering down a machine includes the evidence held in volatile memory. The people who rely on the network have a further interest in the agency’s ability to detect a second incident during the interruption. The directive’s provision for expertise puts a limit on the time one interest takes from another.</p>

<p id="s1-p3" class="bodytext">Forensic preservation itself creates a duty of protection. The investigator needs the record as it stood at the time of the decision. Anyone implicated by an erroneous entry has an interest in correcting the account on which future decisions rest. Preserving both versions calls for a judgement about who is entitled to consult each version and for how long.</p>

<p id="s1-p4" class="bodytext">In her account of contextual integrity, <a href="https://digitalcommons.law.uw.edu/wlr/vol79/iss1/10/" title="Nissenbaum (2004) · Privacy as Contextual Integrity">Helen Nissenbaum</a> relates the appropriateness of a flow of information to the roles people occupy and the norms of transmission in that setting. Permission to examine an earlier record for an investigation differs in purpose and duration from continuing access for an employer. The earlier version sometimes provides the sole faithful account of the grounds for a past decision.</p>

<p id="s1-p5" class="bodytext">The purchaser of a system expresses its interests through the specification. The operator’s records reflect the work of running the service. People with the greatest stake in a decision sometimes have the least influence over either account.</p>

<p id="s1-p6" class="bodytext">If a defender learns the cost of an interruption from the operator’s records, its account reaches as far as the operator’s instruments. Work that a dependent agency abandoned during the interruption leaves a trace at that agency. The operator’s record of service restoration tells us how long the interruption lasted. To learn which decisions came too late we have to follow the work beyond the network.</p>

<h3 id="section-44" class="section">The choice of occasion</h3>

<p id="section-44-p1" class="bodytext">Thomas Schelling’s <a href="https://books.google.com/books/about/The_Strategy_of_Conflict.html?id=bHAkAQAAIAAJ" title="Schelling (1960) · The Strategy of Conflict">The Strategy of Conflict</a> examines decisions in which the value of one party’s choice depends on what another party chooses to do. The distinction enters security engineering as soon as we estimate the risk attached to a release from the frequency of defects in ordinary updates.</p>

<p id="section-44-p2" class="bodytext">For staffing a review team the historical fraction of releases that coincide with a change of authority is useful evidence. For an opponent able to select the occasion, the relevant fraction concerns the releases within its control. Under perfect observation and full discretion over timing, every selected release coincides with that change. The chance of a favourable outcome for the opponent still depends on the defender’s response.</p>

<p id="section-44-p3" class="bodytext">If a proof covers every order of events the model permits, its conclusion extends to deliberate selection of any such order. Influence over the evidence of that order introduces a further power. Influence over the body that settles disputes introduces another. To specify which combinations of these powers an opponent is free to exercise, we need to establish what the opponent observes and which resources it commands through its own efforts or in concert with others.</p>

<p id="section-44-p4" class="bodytext">The <a href="https://www.rand.org/pubs/reports/R609-1.html" title="Defense Science Board, Ware chair (1970, reissued 1979) · Security Controls for Computer Systems">Defense Science Board task force</a> chaired by Willis Ware examined the procedures for admitting personnel to computing facilities and the controls that govern maintenance work. Its account of protection extended to the people operating a shared system and the communications on which they depended.</p>

<p id="section-44-p5" class="bodytext">In his <a href="https://seclab.cs.ucdavis.edu/projects/history/papers/ande72.pdf#page=1" title="J. P. Anderson (1972) · Computer Security Technology Planning Study, Vol. II">Computer Security Technology Planning Study</a>, James Anderson described a reference monitor that checks each attempted access against the operations authorised for the subject on the object in question. Read in succession, the two reports direct attention to the place at which the defender possesses both the evidence to judge an operation and the power to govern it. Once custody passes to another institution the inquiry follows the effect into its hands.</p>

<h3 id="s2" class="section">2   What a security claim commits us to</h3>

<p id="s2-p1" class="bodytext">Consider the images preserved under an emergency order. For an undertaking to release forensic evidence exclusively to entitled investigators, two independent reviewers need to agree on the event that constitutes release. The answer fixes the interval for which each custodian is responsible.</p>

<p id="s2-p2" class="bodytext">Approval identifies the material an investigator is entitled to receive. Acceptance of custody fixes the transfer of responsibility under an agreement that adopts that boundary. Actual consultation calls for evidence of use. If an intermediary obtains a readable copy earlier, its access enters the inquiry from that earlier instant even if the sender retains the power to recall the delivery.</p>

<p id="s2-p3" class="bodytext">For each disclosure the reviewer needs the version that reached the recipient and the purpose for which the custodian sent it. The rule fixes the instant at which entitlement counts. One established disclosure beyond the permitted group refutes a promise that covers every release. Estimating the harm takes a wider inquiry into the routes the evidence travelled and the uses to which others put it.</p>

<p id="s2-p4" class="bodytext">Where delivery is the sole route of disclosure an indefinite hold on every image satisfies the restriction on disclosure at the expense of the investigation. The choice of priority allocates a loss to someone. Its legitimacy depends in part on who has standing to challenge the authority that made it.</p>

<p id="s2-p5" class="bodytext">The rule in force at the time of an operation determines whether the operation was authorised. Judging the legitimacy of that rule takes the inquiry back to the process by which the institution established it. Judging the wisdom of the operation takes the inquiry forward to its consequences. Recording all three judgements as one approval obscures the grounds on which a reviewer would assess each of them.</p>

<h3 id="s3" class="section">3   The discovery of obligations</h3>

<p id="s3-p1" class="bodytext">The terms of an emergency delegation have their sharpest consequences at succession. Which decisions bind the incoming officer and which powers over copies held elsewhere pass to that officer? I would ask the designer of each service to identify the test that changes if an order to restore loses force at the end of the issuer’s term.</p>

<p id="s3-p2" class="bodytext">The designer of the approval service follows the order up to certification. The designer of the restoration service takes a certified order as the starting point. If each assigns responsibility for the interval to the other, every test derived from their specifications risks reproducing the same omission. Even decades of consistent practice are compatible with an essential accommodation and with a persistent error.</p>

<p id="s3-p3" class="bodytext">I would put an intelligent system to work at the point where we choose the theorem to prove. Compare the written delegation with the discretion the interface confers on the operator. Then compare the orders already accepted for execution with the commitments made to the people who depend on the service.</p>

<p id="s3-p4" class="bodytext">For each pair of plausible readings, ask for the shortest history on which they prescribe different actions, if one exists. Here an officer approves restoration during a term of office and execution falls to a successor. The authority responsible for the rule now has a case on which to establish who gains under each interpretation and who pays for a mistake.</p>

<p id="s3-p5" class="bodytext">I use the term specification discovery for the work of proposing an obligation and establishing its significance through the consequences of adopting it. The power to adopt the obligation belongs to a procedure answerable to the people it binds. The value of the machine’s contribution depends in part on the independence of its evidence.</p>

<p id="s3-p6" class="bodytext">If the same interpretation guides the programmer and determines both the tests and the theorem, agreement across all three has a common origin. Training an assistant on the resulting decisions extends the reach of the original judgement. Evidence from an institution that had to suspend its work enters the inquiry on independent grounds.</p>

<p id="s3-p7" class="bodytext">The hardest cases arise from interests that every source available to the institution overlooks in the same way. People affected by a decision need a practical means of bringing a new case to an authority empowered to revise the terms of protection. The institution learns from such a challenge how far its earlier conception of security reached.</p>

<h3 id="section-64" class="section">What intelligence changes</h3>

<p id="section-64-p1" class="bodytext">Delegation to an AI agent introduces a question for the successor that extends beyond the orders already issued. Suppose the agent has commissioned a second service to restore connectivity and written a program to renew the request each time the service defers it. The successor inherits a means of issuing fresh orders devised during the earlier mandate.</p>

<p id="section-64-p2" class="bodytext">Where the successor inherits discretion over the means of restoration, effective succession depends on control of that program. The officer needs to establish which requests the service has accepted and under what authority the program will issue another. The time available to exercise that discretion ends at the last point at which intervention changes the outcome.</p>

<h3 id="s4" class="section">4   The kinds of guarantee</h3>

<p id="s4-p1" class="bodytext">Consider the promise of confidentiality alongside the undertaking to deliver each eligible request. The two promises concern the same service. Their logical form determines how much an investigator learns from a finite record and what a mechanism at the point of release has the power to enforce.</p>

<p id="s4-p2" class="bodytext">The reporting deadline in the SolarWinds directive helps distinguish two promises that sound very close in ordinary language. What would count as evidence that an agency had broken a promise to report eventually? What would count against its undertaking to report by noon?</p>

<p id="s4-p3" class="bodytext"><a href="https://faculty.sist.shanghaitech.edu.cn/faculty/songfu/cav/FOCS77.pdf" title="Pnueli (1977) · The Temporal Logic of Programs">Amir Pnueli</a>’s temporal logic of programs provides a way to express how the truth of a claim depends on the order of events in an execution. In the account developed by <a href="https://www.cs.cornell.edu/fbs/publications/DefLiveness.pdf" title="Alpern &amp; Schneider (1985) · Defining Liveness">Bowen Alpern and Fred Schneider</a>, every execution that violates a safety property has a finite initial segment for which every possible continuation also violates the property. Once an intermediary has obtained the protected text in breach of the rule, every subsequent history contains that disclosure.</p>

<p id="s4-p4" class="bodytext">For a <a href="https://www.cs.cornell.edu/fbs/publications/DefLiveness.pdf" title="Alpern &amp; Schneider (1985) · Defining Liveness">liveness property</a>, every finite initial segment admits a continuation that satisfies the property. Consider a promise to decide every eligible request eventually. At the end of any finite wait the next step still affords an opportunity to decide the pending request. In a continuation that settles each request in turn, the service fulfils the promise.</p>

<p id="s4-p5" class="bodytext">The addition of a deadline changes the logical form of the undertaking. Given a dependable clock and a complete account of every permitted means of reporting, a report still outstanding at the deadline establishes a breach. The evidence needed to establish that every affected machine was actually disconnected reaches much further.</p>

<p id="s4-p6" class="bodytext"><a href="https://www.isp.uni-luebeck.de/research/publications/runtime-verification-ltl-and-tltl.html" title="Bauer et al. (2011) · Runtime Verification for LTL and TLTL, article 14">Andreas Bauer and his colleagues</a> examine the judgements available to a monitor from a finite observation. Minutes ahead of noon the evidence already establishes the disconnection of a particular machine. Timely reporting and a missed deadline are both compatible with that observation.</p>

<p id="s4-p7" class="bodytext">The <a href="https://conferences.computer.org/sp/pdfs/early/bell76.pdf#page=1" title="Bell &amp; La Padula (1976) · Secure Computer System. Unified Exposition and Multics Interpretation">Bell and La Padula</a> model relates access to the security levels assigned to subjects and objects. Consider a separate question about a protected investigation. Suppose a public receipt records the size of the material transferred. If a confidential annex changes that size predictably, someone who knows the two possible lengths learns of the annex from the receipt.</p>

<p id="s4-p8" class="bodytext">To state one form of confidentiality, fix the public inputs and compare two executions that differ in their inputs solely through the presence of the annex. Suppose the service is deterministic and the receipt is the observer’s sole source of information. The requirement is that the observer receive the same receipt in both executions.</p>

<p id="s4-p9" class="bodytext">This formulation draws on the study of noninterference by <a href="https://www.cs.purdue.edu/homes/ninghui/readings/AccessControl/goguen_meseguer_82.pdf" title="Goguen &amp; Meseguer (1982 symposium) · Security Policies and Security Models">Joseph Goguen and José Meseguer</a>. <a href="https://www.cs.cornell.edu/fbs/publications/Hyperproperties.JCS.pdf" title="Clarkson &amp; Schneider (2009 author manuscript) · Hyperproperties">Michael Clarkson and Fred Schneider</a> develop the wider theory of hyperproperties, which express conditions on sets of executions. In the case of the annex the comparison itself belongs to the claim. The investigator who inspects only receipts for files with an annex has set aside the very executions needed to test it.</p>

<p id="s4-p10" class="bodytext">Quantitative claims set bounds on magnitudes such as a delay in service or the amount of information disclosed. The probability of exceeding a bound takes its meaning from the distribution under consideration and the event on which the calculation is conditioned. In a strategic claim the task is to find a course of action that achieves the objective against every response open to an opponent.</p>

<p id="s4-p11" class="bodytext">The two forms meet in a promise to keep the probability of missing a deadline below a stated threshold against every opponent in a specified class. The undertaking must identify the sources of randomness and what the opponent knows at each choice. Its scope extends to every pattern the opponent is free to choose.</p>

<p id="s4-p12" class="bodytext">The power of a monitor to enforce a rule depends on what the monitor observes and which interventions it is authorised to make. <a href="https://www.cs.cornell.edu/fbs/publications/EnfSecPols.pdf" title="Schneider (2000) · Enforceable Security Policies">Fred Schneider</a> examines policies enforceable through observation of an execution and the power to halt it. <a href="https://doi.org/10.1007/s10207-004-0046-8" title="Ligatti et al. (2005) · Edit Automata. Enforcement Mechanisms for Run-Time Security Policies">Jay Ligatti and his colleagues</a> study edit automata with the additional powers of suppressing individual actions and inserting others.</p>

<p id="s4-p13" class="bodytext">At the point of release a monitor empowered to halt delivery has an opportunity to block a forbidden transfer if it sees the governing decision. Authority to seek fresh approval also provides a means of pursuing timely delivery. The proof of timeliness still depends on the successor’s ability to respond within the interval.</p>

<p id="s4-p14" class="bodytext">Evidence of a blocked transfer settles a question about that execution. The claim about the annex calls for a comparison across executions. To establish that the institution will retain the means of recovery we must examine the choices still open to it under future conditions.</p>

<h3 id="section-82" class="section">What the successor inherits</h3>

<p id="section-82-p1" class="bodytext">Consider a limit on the judgement of even an ideal defender. This is a model of the restoration decision. At the final instant for action the record preserves the order and the term of office. The clause that settles the force of the order at succession has been lost. One rule commands immediate restoration and the other commands continued isolation pending fresh approval. Every observation available to the defender is identical under the two rules.</p>

<p id="section-82-p2" class="bodytext">Any deterministic procedure prescribes the same response in both cases. Restrict the defender to the two specified actions and let it restore with probability p and maintain isolation with probability 1 − p.</p>

<p id="section-82-p3" class="bodytext">Under the first rule the probability of error is 1 − p. Under the second it is p. Since these probabilities sum to one, at least one of them equals or exceeds one half. Equal probabilities attain that bound under both rules. One half is thus the smallest worst-case probability of choosing the wrong action on the evidence available.</p>

<p id="section-82-p4" class="bodytext">The calculation concerns the choice at that instant. The cost of the two errors depends on the systems exposed and the time needed to obtain a fresh decision. The institution had the power to change the calculation on the day it drafted the delegation.</p>

<p id="section-82-p5" class="bodytext">Return to the officer due to attest at noon. Even a perfect proof that every machine on a list has been disconnected leaves the officer with a question about the list. In the next essay I take up that question at the point where AI is already changing the work of security engineers. What exactly has an institution learned by the time a machine proposes a repair and the repair passes every test?</p>

<p id="section-82-p6" class="bodytext">The lasting obligation of those who delegate power is to preserve the means of governing its effects.</p>

<p id="section-82-p7" class="credit">CRITICAL SYSTEMS     /     II OF V</p>

<h2 id="part-2" class="essay">What a Proof Establishes</h2>

<p id="part-2-p1" class="subtitle">How long does a proof justify reliance on a changing system?</p>

<img src="../../docs/assets/2026-12-22/2.jpg" width="2400" height="2055" loading="lazy" alt="Sunlight falls on brick houses behind trees beside a canal. The water mirrors the façades and a low bridge closes the view on the right." />

<p id="part-2-p2" class="caption">Jan van der Heyden   ·   <a href="https://www.nga.gov/artworks/135093-view-down-dutch-canal">View Down a Dutch Canal</a>   ·   c. 1670<br />National Gallery of Art, Washington   ·   2012.73.2</p>

<p id="part-2-p3" class="bodytext">In its account of a collaboration with Anthropic in March 2026, Mozilla singled out a feature of the security reports its engineers received. Each came with a <a href="https://blog.mozilla.org/en/firefox/hardening-firefox-anthropic-red-team/" title="Mozilla (March 2026) · Hardening Firefox with Anthropic’s Red Team">minimal test case</a>. Engineers responsible for Firefox were able to reproduce the behaviour on their own terms and landed fixes ahead of Firefox 148.</p>

<p id="part-2-p4" class="bodytext"><a href="https://www.anthropic.com/news/mozilla-firefox-security" title="Anthropic (March 2026) · Firefox security research with Mozilla">Anthropic</a> reported that Claude Opus 4.6 had identified 22 vulnerabilities over two weeks. Mozilla rated 14 of them high severity. In the account of one report the model also wrote a proposed patch that the reporting team checked and sent to the maintainers.</p>

<p id="part-2-p5" class="bodytext">For an engineer responsible for releasing a browser, the most valuable property of a reproducible failure is the freedom it confers to disagree with its discoverer. The engineer is now in a position to accept the observation and dispute the diagnosis. Even agreement on the diagnosis leaves room for a different repair.</p>

<p id="part-2-p6" class="bodytext">For an institution responsible for the browsers its staff use, the inquiry extends to the machine on which someone is about to open a document. In Part I of On Security the reach of a federal officer’s attestation depended on the completeness of an inventory. Here the officer also needs a reason to believe that the behaviour examined by the engineer belongs to the software running on that machine.</p>

<h3 id="section-98" class="section">II   Intelligence and the grounds for trust</h3>

<h3 id="s5" class="section">5   The changing cost of inquiry</h3>

<p id="s5-p1" class="bodytext">The date of a repair illustrates the distance involved. For a maintainer it records the acceptance of a change. For an operator it marks the installation of a release. For someone using a process started under an earlier version, protection depends on the code actually in execution. Two records that look like conflicting dates for the same event sometimes describe different events in the history of the same repair.</p>

<p id="s5-p2" class="bodytext">How far an inquiry proceeds depends in part on the cost of following each implication. If an artificial intelligence system develops a way to recognise the same disagreement across many services, the expense of developing the method is spread across its uses. Each inquiry leaves material for the next. Scrutiny once reserved for an occasional review then comes within reach of routine examination.</p>

<p id="s5-p3" class="bodytext">The extent of that economy and the rate at which it develops are empirical questions. Its strategic significance follows from an incentive shared by people with opposing interests. Whoever learns to recognise a consequential error in one system has reason to ask how far the same reasoning extends.</p>

<p id="s5-p4" class="bodytext">In 1990 <a href="https://ftp.cs.wisc.edu/paradyn/papers/fuzz.pdf" title="Miller et al. (1990) · An Empirical Study of the Reliability of UNIX Utilities">Barton Miller and his colleagues</a> reported that random input caused a range of widely used UNIX utilities to crash. The value of a test changes once it helps select a repair. <a href="https://web.eecs.umich.edu/~weimerw/p/weimer-tse2012-genprog.pdf#page=1" title="Le Goues et al. (2012) · GenProg · A Generic Method for Automatic Software Repair">GenProg</a> used the results of tests to guide a search through proposed changes to a program.</p>

<p id="s5-p5" class="bodytext">If a repair owes its selection to the tests it passes, how much confidence does success on those tests justify? <a href="https://people.cs.umass.edu/~brun/pubs/pubs/Smith15fse.pdf#page=1" title="Smith et al. (2015) · Is the Cure Worse Than the Disease? Overfitting in Automated Program Repair">Edward K. Smith and his colleagues</a> examined that question for GenProg and TrpAutoRepair. On their benchmark the repairs were unlikely to improve the proportion of tests passed on an independent suite. The authors also found that the quality of the patches varied with the coverage of the suite used during repair.</p>

<p id="s5-p6" class="bodytext">In 2016 DARPA’s <a href="https://www.darpa.mil/research/programs/cyber-grand-challenge" title="DARPA (2016) · Cyber Grand Challenge">Cyber Grand Challenge</a> brought automated analysis and repair into a controlled competition. In the scored round of its 2025 <a href="https://www.darpa.mil/news/2025/aixcc-results" title="DARPA (2025) · AI Cyber Challenge results">AI Cyber Challenge</a> final, teams worked on software drawn from open-source projects. The organisers introduced faults for the competition and assessed the ability of the systems to produce patches as well as to identify defects.</p>

<p id="s5-p7" class="bodytext">The competition establishes what the participating systems achieved under its rules. To follow a repair into use, an investigator needs to know whether the maintainer accepted it and which installations received it. Even a complete account of deployment leaves a question for the people who depended on those installations. How much harm did the change prevent?</p>

<p id="s5-p8" class="bodytext">Mozilla reported that its engineers started landing fixes within hours and that the collaboration extended from the JavaScript engine across the browser. By the time of publication the latest browser version incorporated <a href="https://blog.mozilla.org/en/firefox/hardening-firefox-anthropic-red-team/" title="Mozilla (March 2026) · Hardening Firefox with Anthropic’s Red Team">fixes for all the reported bugs</a>. The version in which the maintainer reports success is the version against which the operator of a fleet of browsers starts checking each installation.</p>

<p id="s5-p9" class="bodytext">For software under continuous revision I would give the investigator a standing mandate to examine each version. The consequences of failure and the pace of change determine the scope of each inquiry. Working in an isolated model suffices to study the logical consequences of different definitions of deployment. Establishing which version governed a particular operation calls for authorised observation of the service in use.</p>

<p id="s5-p10" class="bodytext">Authority to examine one service extends as far as the terms of the mandate prescribe. If the inquiry reaches records held by a second institution, access to its information or services needs a basis of its own.</p>

<p id="s5-p11" class="bodytext">The next investigator needs a record of what the model established and what the inquiry assumed of each dependency. If the inventory counted as authoritative, which questions about its coverage fell outside the inquiry? On what grounds did the investigator refer a dispute to a human authority?</p>

<p id="s5-p12" class="bodytext">I would measure the cost of settling a consequential uncertainty in time to influence action. As soon as machines produce plausible findings faster than maintainers review them, the order of review helps determine who gains protection in time.</p>

<h3 id="s6" class="section">6   Proof as an engineering practice</h3>

<p id="s6-p1" class="bodytext">Follow a repair through a proof of one claim a release engineer has reason to care about. The argument here describes a model of software distribution. Its scope is deliberately narrower than the question a user asks about the safety of a browser.</p>

<p id="s6-p2" class="bodytext">Suppose the distributor undertakes to assemble every component of a package from a single approved release even as a new release enters distribution. The assembler selects a manifest once. Each subsequent request identifies that manifest and the component sought. The store promises that every successful response returns the component specified there and that the identifier retains its meaning throughout assembly.</p>

<p id="s6-p3" class="bodytext">At each step we want to establish that every component assembled thus far belongs to the selected release. The empty package satisfies the assertion. If the assertion holds at the start of a step, the store’s promise extends it to the new component and the assembler preserves the earlier entries. Induction establishes the assertion at every finite stage.</p>

<p id="s6-p4" class="bodytext">Even a distribution interrupted halfway fulfils this condition. Completion depends on eventual responses and progress through the manifest. Completeness depends on the manifest itself. If one component enforces a policy and another defines the subjects to whom it applies, a mixture of releases risks enforcing a rule its authors approved for a different population.</p>

<p id="s6-p5" class="bodytext"><a href="https://userweb.cs.txstate.edu/~rp31/papers/Floyd.pdf#page=1" title="Floyd (1967) · Assigning Meanings to Programs">Robert Floyd</a>’s method of assigning meanings to programs attaches assertions to points in the course of a computation. In the assembly proof the assertion at the entrance to each round describes the components already assembled. <a href="https://www.cs.toronto.edu/~chechik/courses06/csc2125/hoare_axiomatic.pdf#page=1" title="Hoare (1969) · An Axiomatic Basis for Computer Programming">Tony Hoare</a> relates the conditions under which a program starts to the conditions it establishes upon termination. Edsger Dijkstra’s treatment of <a href="https://www.cs.utexas.edu/~EWD/transcriptions/EWD04xx/EWD472.html" title="Dijkstra (EWD 472) · Guarded Commands, Non-Determinacy and Formal Derivation of Programs">weakest preconditions</a> invites the designer to work backwards from the desired result. What must the store promise for the next step of the argument to hold?</p>

<p id="s6-p6" class="bodytext">Now let the store reuse the identifier for a revised manifest during assembly. The induction step depended on the next response referring to the original selection. We know exactly which line of the argument to reopen and which promise to seek from the store.</p>

<p id="s6-p7" class="bodytext">In <a href="https://homes.cs.washington.edu/~mernst/teaching/6.893/readings/necula-popl97.pdf#page=1" title="Necula (1997) · Proof-Carrying Code">George Necula</a>’s account of proof-carrying code the consumer specifies a safety policy. The producer submits the program with a proof that the consumer checks against that policy. For a correction selected by a machine through an extensive search, a reviewer equipped with a trusted checker has a way to judge the resulting argument independently of the cost of reconstructing the search.</p>

<p id="s6-p8" class="bodytext">The <a href="https://compcert.org/man/manual001.html" title="CompCert · The verified C compiler and its correctness guarantee">CompCert compiler</a> illustrates how much depends on the endpoints of such an argument. For a successful compilation the semantic preservation theorem relates the observable behaviour of the generated assembly program to behaviour permitted by the source semantics. The theorem concerns formal representations of CompCert C and assembly code. To apply it to a running executable an engineer also has to account for the steps that turn source files into the first representation and assembly code into a linked binary.</p>

<p id="s6-p9" class="bodytext">In the <a href="https://www.sel4.systems/Verification/proofs.html" title="seL4 Foundation · Proofs and assumptions for the seL4 kernel">seL4</a> project the functional correctness proof relates the kernel’s C implementation to its specification for verified configurations. For configurations covered by the integrity proof, the project also establishes limits on how one application affects data belonging to another. The project identifies the configurations covered by the separate proof that relates binary code to C. The engineer responsible for a deployment needs to establish which results cover the artefact produced by the chosen tools and whether the hardware meets the premises of those results. The intended use determines which property needs proof in the first place.</p>

<p id="s6-p10" class="bodytext">The economics of proof enter the design of the interface. Restricting the interface to a small operation for selecting an edition lets an engineer state exactly how the identifier retains its meaning as it passes from one representation to another. Keeping the mechanism that checks proposed changes small enough for independent study reduces the amount of software on which the reviewer must rely.</p>

<p id="s6-p11" class="bodytext"><a href="https://ilyasergey.net/papers/qed-at-large.pdf#page=1" title="Ringer et al. (2019) · QED at Large · A Survey of Engineering of Formally Verified Software">Talia Ringer and her colleagues</a> examine the work involved in maintaining large developments of machine-checked proof. Research on <a href="https://www.microsoft.com/en-us/research/publication/build-systems-la-carte/" title="Mokhov et al. (2018) · Build Systems à la Carte">build systems</a> studies how a change to one input determines which results need rebuilding. I would apply the same care to the dependencies of a proof. The budget for a transfer of ownership ought to cover the work of preserving the definitions on which the proofs depend through changes in tools and programming languages.</p>

<p id="s6-p12" class="bodytext">For new software I would develop the evidence for a promised behaviour alongside the program. For inherited software I would start at the point where a fault alters a protected interest. If a single verified boundary governs every route to a stored document, that boundary is a candidate for the first investment in access control.</p>

<p id="s6-p13" class="bodytext">If the older component decides which edition a reader receives, its internal behaviour enters the claim. Deeper verification of the component or translation into a form more amenable to analysis then merits the investment. If the cost of those approaches exceeds the value of the protection they would secure, the institution has reason to consider isolation or replacement. The value of a proof turns on the consequences of the fact it establishes, whatever the age of the code.</p>

<h3 id="s7" class="section">7   The limits of inference</h3>

<p id="s7-p1" class="bodytext">How far does a commitment to formal reasoning extend across the software an institution inherits? <a href="https://www.cs.virginia.edu/~robins/Turing_Paper_1936.pdf" title="Turing (1936, reprinted in The Essential Turing) · On Computable Numbers, with an Application to the Entscheidungsproblem">Turing</a>’s work on computability sets a limit on the questions for which a single procedure always terminates with the correct answer. <a href="https://doi.org/10.1090/S0002-9947-1953-0053041-6" title="Rice (1953) · Classes of Recursively Enumerable Sets and Their Decision Problems">Rice</a> established a result about classes of recursively enumerable sets. In the familiar formulation for programs computing partial functions, every property determined solely by the function computed and true of some such functions and false of others is undecidable in general.</p>

<p id="s7-p2" class="bodytext">The qualification about the function computed is important. Two programs that compute the same function agree on every property of this kind even if they take different amounts of time. For selected questions a restricted language or a finite model admits a decision procedure. Abstraction and interactive proof extend the range of cases open to rigorous study.</p>

<p id="s7-p3" class="bodytext">Even for two possible histories an investigator faces a separate limit. Suppose a distributor records acceptance of a request to deliver a corrected package. In one history the machine receives the package and in the other the transfer stops at the distributor. The acceptance record is identical in both.</p>

<p id="s7-p4" class="bodytext"><a href="https://arxiv.org/abs/cs/0006009" title="Halpern &amp; Moses (1990) · Knowledge and Common Knowledge in a Distributed Environment">Halpern and Moses</a> study knowledge in distributed systems through the alternatives consistent with a participant’s local information. Moses relates the <a href="https://arxiv.org/abs/1606.07525" title="Moses (2016 preprint) · Relating Knowledge and Coordinated Action">knowledge needed for action</a> to the conditions necessary for that action. For the investigator the immediate question is whether evidence of delivery is obtainable in time to affect the decision. If time runs short, the record of uncertainty belongs alongside conclusions confined to facts common to both histories. Further reasoning sometimes identifies a response justified in either case. To distinguish the two histories with certainty the investigator needs a new observation.</p>

<p id="s7-p5" class="bodytext">Attribution presents the same difficulty in the evaluation of AI systems. Suppose a protected release stays within the approved group. In one execution the agent respects its authority. In another the agent proposes a wider release and a separate control intervenes. Identical final permissions conceal a difference central to the decision to grant the agent greater autonomy.</p>

<p id="s7-p6" class="bodytext">I would test that attribution in a controlled model. Hold the proposal and the surrounding conditions fixed across two trials. Vary the contribution of the control and check whether another mechanism would have stopped the transfer anyway. Separate trials with permitted requests measure how much legitimate work the control interrupts.</p>

<p id="s7-p7" class="bodytext">Restoring earlier permissions following a disclosure produces the same final configuration as continuous protection. Evaluating a repair against the final configuration alone discards the interval in which the harm occurred.</p>

<h3 id="formal" class="section">Formal foundations</h3>

<p id="formal-p1" class="bodytext">Suppose we had to specify the record of a release in advance. Which distinctions must an engineer preserve for the investigator who will later use it? The argument draws on the study of <a href="https://arxiv.org/abs/cs/0006009" title="Halpern &amp; Moses (1990) · Knowledge and Common Knowledge in a Distributed Environment">knowledge in distributed systems</a>. The argument about disclosure draws on the study of strategies in games and the verification of properties across executions. The results depend on the histories the model admits. The numerical examples below illustrate stipulated conditions.</p>

<h3 id="section-136" class="section">I   What a record must preserve</h3>

<p id="section-136-p1" class="bodytext">Let H be the set of histories admitted by the model up to a decision point. For a history h in H let O(h) denote the decision maker’s observations up to that point and its own past actions. Write q(h) for the answer to a question about h. The question concerns, for example, the authority for a pending action or the set of decisions that depend on a withdrawn premise.</p>

<p id="section-136-p2" class="bodytext">Think of laying two complete accounts of a release side by side and covering everything the archive will discard. If the exposed entries agree, must the answers to the investigator’s question also agree? The notation below lets us put that test to every pair of histories at once.</p>

<p id="section-136-p3" class="bodytext">The record determines the answer exactly if and only if the following implication holds.</p>

<p id="section-136-p4" class="equation">O(h) = O(k)   ⇒   q(h) = q(k)     for all h, k in H.</p>

<p id="section-136-p5" class="bodytext">To see necessity, suppose a function of the record returns the right answer on every history. Equal records give that function the same input and hence the same answer. For sufficiency, take any attainable record and assign it the answer shared by all histories that produce it. The implication ensures that this assignment defines a function on attainable records.</p>

<p id="section-136-p6" class="bodytext">The argument establishes the existence of the function. Its practical value depends on the cost of computing it and storing the record. The person responsible for a decision also needs authority to read the record in time.</p>

<p id="section-136-p7" class="bodytext">Even a record that determines the answer uniquely leaves the question of computability open for an infinite family of histories. For a finite table the remaining questions concern access and the time needed to find the entry.</p>

<p id="section-136-p8" class="bodytext">Two reviewers retrieve the same evidence about a build. One relies on a certificate that the other treats as superseded. Access logs preserve the retrieval in both histories. To learn which premise governed release the institution needs a record of the grounds actually adopted.</p>

<p id="section-136-p9" class="bodytext">If the grounds include a confidential security finding under coordinated disclosure, the investigator faces a second problem. How much does the public record of a release reveal about the investigation?</p>

<p id="section-136-p10" class="credit">FORMAL FOUNDATIONS</p>

<h3 id="section-147" class="section">IV   Which histories belong together</h3>

<p id="section-147-p1" class="bodytext">Fix the public facts of a release and vary a protected fact about the investigation. The observer sees the public output in each history. Our question concerns the relation of those outputs across histories the same policy permits.</p>

<p id="section-147-p2" class="bodytext">Fix a model with a specified set of possible initial states. Specify the order in which the parties act and the assumptions governing the scheduling of their work. Let π range over defensive strategies that respect the defender’s authority and resources and depend only on the information available at each choice.</p>

<p id="section-147-p3" class="bodytext">Write T(π) for the set of complete histories admitted under π. It covers every permitted choice of the opponent and every disturbance allowed by the model. For each such choice it includes every outcome the transition relation permits. Let P be a set of acceptable individual histories and ℋ a set of acceptable collections of histories. Following the distinction drawn by <a href="https://www.cs.cornell.edu/fbs/publications/Hyperproperties.JCS.pdf" title="Clarkson &amp; Schneider (2009 author manuscript) · Hyperproperties">Clarkson and Schneider</a>, we seek a single strategy π that satisfies both conditions.</p>

<p id="section-147-p4" class="equation">T(π) ⊆ P     and     T(π) ∈ ℋ.</p>

<p id="section-147-p5" class="bodytext">The first condition asks whether each history is acceptable. The second asks whether the histories considered as a collection satisfy a further requirement. If the comparison holds the observer’s strategy fixed, form T(π, σ) for each permitted observer strategy σ and impose the second condition on every such collection. Within each collection the private inputs vary as the specification prescribes.</p>

<p id="section-147-p6" class="bodytext">Suppose the public input is fixed and the public output copies a private bit. The possible pairs of private input and public output are (0, 0) and (1, 1). If we group histories by the value of the private bit, the output is constant within each group. Across the two groups the output reveals the entire bit. The investigator who groups cases by the secret at issue has discarded the comparison needed to judge disclosure.</p>

<p id="section-147-p7" class="bodytext">For a probabilistic claim we also need the distribution of the inputs and a model of what the observer learns. In Shannon’s terms, if each value of the bit has probability one half, the observer starts with <a href="https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf#page=1" title="Shannon (1948) · A Mathematical Theory of Communication">one bit of uncertainty</a>. Once the observer sees the copy, the <a href="https://pages.cs.wisc.edu/~rist/642-spring-2014/shannon-secrecy.pdf" title="Shannon (1949) · Communication Theory of Secrecy Systems">conditional uncertainty</a> falls to zero.</p>

<p id="section-147-p8" class="bodytext">For a public receipt that reports the size of a confidential transfer, the private bit represents the presence of a restricted annex. If the two lengths are known and distinct, the receipt identifies the bit. The same evidence that helps a reviewer check delivery tells an outsider something about the investigation. The choice of what to preserve and the choice of who sees it belong to one design.</p>

<h3 id="s8" class="section">8   The defender as a cause of change</h3>

<p id="s8-p1" class="bodytext">Return to the first decision a maintainer faces on receiving a report. Which findings warrant an engineer’s time? Suppose a model ranks reports for review and its designers measure the interval from acceptance to repair.</p>

<p id="s8-p2" class="bodytext">Tightening the threshold for acceptance favours cases the team expects to resolve quickly. The mean interval for accepted cases falls if the new selection removes the longest waits. The people exposed to a defect in a report still awaiting acceptance experience the entire delay.</p>

<p id="s8-p3" class="bodytext">I would start the clock at the earliest independently recorded indication and reconcile the intake record with the review queue. The distribution of waits for reports still open belongs alongside the times recorded for completed repairs. The system under evaluation has a hand in choosing the cases on which we evaluate it.</p>

<p id="s8-p4" class="bodytext"><a href="https://mitpress.mit.edu/9780262537841/cybernetics-or-control-and-communication-in-the-animal-and-the-machine/" title="Wiener (1948) · Cybernetics, or Control and Communication in the Animal and the Machine">Norbert Wiener</a> studied how the consequences of an action feed back into the choice of the next action. <a href="https://www.ashby.info/Ashby-Introduction-to-Cybernetics.pdf#page=1" title="Ashby (1956) · An Introduction to Cybernetics">Ross Ashby</a> related the disturbances a regulator faces to the variety of responses at its disposal. In triage an observation about admitted work reaches a controller with the power to restrict admission. For the controller to judge the full wait it needs evidence of the time reports spend awaiting admission. The delay with which that evidence reaches the controller further limits the responses still available.</p>

<p id="s8-p5" class="bodytext">The interval over which behaviour changes also enters the design. <a href="https://mitpress.mit.edu/9780262082136/adaptation-in-natural-and-artificial-systems/" title="Holland (1992 edition) · Adaptation in Natural and Artificial Systems">Holland</a>’s work on adaptation considers how patterns of behaviour develop over successive encounters with an environment. In <a href="https://apice.unibo.it/bin/view/Publication/AutonomiccomputingComputer36?language=en" title="Kephart &amp; Chess (2003) · The Vision of Autonomic Computing">autonomic computing</a> and in research on <a href="https://people.cs.umass.edu/~brun/pubs/pubs/Cheng09.pdf" title="Cheng et al. (2009) · Software Engineering for Self-Adaptive Systems · A Research Roadmap">self-adaptive software</a>, the designer assigns part of the work of observing a service and revising its operation to the service itself.</p>

<p id="s8-p6" class="bodytext">Over a longer period the model learns from the reports that passed through an earlier policy. For a finding declined at intake the time an investigation would have taken is missing. <a href="https://proceedings.mlr.press/v139/wei21a.html" title="Wei (2021) · Decision-Making Under Selective Labels. Optimal Finite-Domain Policies and Beyond · PMLR 139, pp. 11035–11046">Dennis Wei</a> studies the related problem of selective labels, in which the decision itself determines whether the outcome enters the data.</p>

<p id="s8-p7" class="bodytext">Events that an earlier policy prevented or discouraged also have a different chance of entering an incident record. The opponent responds to the consequences it observes. Research on <a href="https://arxiv.org/abs/1712.03141" title="Biggio &amp; Roli (2018) · Wild Patterns">adversarial machine learning</a> examines how the knowledge and capabilities of an opponent shape the risks at <a href="https://www.nist.gov/publications/adversarial-machine-learning-taxonomy-and-terminology-attacks-and-mitigations-0" title="Vassilev et al. (2025) · Adversarial Machine Learning, NIST AI 100-2e2025">different stages of learning</a>. I would include the origin of the defender’s observations and the procedure that selected them in the threat model.</p>

<p id="s8-p8" class="bodytext">Even with a fixed policy, two offices that redirect work as their queues grow risk sending the same request back and forth. The delayed report of congestion prompts a further transfer just as the first office recovers. I would vary the reporting delay as the number of controllers grows and measure how long the transfers persist. The second experiment would vary how many controllers change policy at once and record the disruption caused by the change itself. How soon does the service settle sufficiently for an investigator to interpret the next observation?</p>

<p id="s8-p9" class="bodytext">Machines empowered to improve a system must preserve the means of discovering that their last improvement was a mistake. Here that obligation reaches back to the decision about where to start the clock. It also extends to the program that chooses which evidence reaches an engineer.</p>

<h3 id="s12" class="section">12   The continuing force of evidence</h3>

<p id="s12-p1" class="bodytext">The age of a certificate is a poor guide to the force of the argument behind it. Yesterday’s change to the identity service puts this morning’s release in question if the certificate assumes the earlier rule for recognising a maintainer. The year-old proof of consistency for the manifest still applies if its premises hold throughout the change.</p>

<p id="s12-p2" class="bodytext">Under fixed definitions and premises a proof retains its mathematical force. The history of its application follows the history of the system to which those premises refer. In a dispute over yesterday’s release the proof about yesterday’s executable sometimes settles a question left open by this morning’s certificate for its successor.</p>

<p id="s12-p3" class="bodytext">The loss of evidence for compliance leaves the obligation intact. The institution sometimes fulfils an obligation through a fortunate coincidence. It sometimes knows exactly what it owes and has already surrendered the last means of doing it. The distinction comes into focus if we follow a single decision through a change of identity provider.</p>

<p id="s12-p4" class="bodytext">Suppose the maintainer was entitled to approve the release under both identity rules. In one history independent evidence establishes that entitlement in time for the decision. In another the same evidence reaches the officer the following day. In both histories the officer relies exclusively on the obsolete certificate.</p>

<p id="s12-p5" class="bodytext">Establishing the maintainer’s entitlement settles a question about the outcome. Judging the officer’s conduct calls for a distinction even within the first history. Which grounds were available and which actually informed the decision?</p>

<p id="s12-p6" class="bodytext">Attestation illustrates the importance of the interval from observation to use. The architecture described in <a href="https://www.rfc-editor.org/rfc/rfc9334.html#section-10" title="Birkholz et al. (2023) · Remote ATtestation procedureS Architecture, RFC 9334, §10">RFC 9334</a> treats the freshness of evidence and of attestation results explicitly. Suppose an instrument reports the version of the identity service at eight. The scope of the observation and the reliability of the instrument govern what the report establishes about eight. Its force at ten depends on the changes possible in the intervening hours.</p>

<p id="s12-p7" class="bodytext">Even three reports that agree on a version need an account of their origin. If all three reproduce one reading from an instrument under an opponent’s control, the investigator has one observation and three copies of it.</p>

<p id="s12-p8" class="bodytext">To maintain the argument I would record which premises support each conclusion and which decisions depend on that conclusion. The change of identity provider reopens the question of the recipient’s identity. The claim that the stored edition matches an independently maintained manifest rests on different grounds. If both arguments depend on a shared service for interpreting the records, both must identify that dependency. Where several independent arguments support a conclusion, the loss of one leaves the others available.</p>

<p id="s12-p9" class="bodytext"><a href="https://doi.org/10.1016/0004-3702(79)90008-0" title="Doyle (1979) · A Truth Maintenance System">Jon Doyle</a>’s truth maintenance system records reasons for beliefs and uses them in revising those beliefs. The work of <a href="https://www.cambridge.org/core/journals/journal-of-symbolic-logic/article/abs/on-the-logic-of-theory-change-partial-meet-contraction-and-revision-functions/7ED837BAD5FB6D9A7C77906D73527F9C" title="Alchourrón et al. (1985) · On the Logic of Theory Change. Partial Meet Contraction and Revision Functions">Alchourrón and his colleagues</a> on theory change studies how to withdraw a belief or revise a theory in light of new information. For a service that releases documents, the related engineering question is which conclusions still have support once a premise changes.</p>

<p id="s12-p10" class="bodytext"><a href="https://www.sciencedirect.com/science/article/abs/pii/S095183200000079X" title="Kelly &amp; McDermid (2001) · A Systematic Approach to Safety Case Maintenance">Kelly and McDermid</a> examine the maintenance of safety cases as systems change. <a href="https://ntrs.nasa.gov/citations/20150011054" title="Denney, Pai &amp; Habli (2015) · Dynamic Safety Cases for Through-Life Safety Assurance">Denney and his colleagues</a> develop the idea of a dynamic safety case across the life of a system. <a href="https://www.sciencedirect.com/science/article/pii/S0167739X19320527" title="Jahan et al. (2020) · MAPE-K/MAPE-SAC · An Interaction Framework for Adaptive Systems with Security Assurance Cases, pp. 197–209">Jahan and coauthors</a> describe how the process that adapts a system interacts with a second process responsible for its security argument. These approaches provide precedents for coordinating a change in operation with a review of the grounds for continuing it.</p>

<p id="s12-p11" class="bodytext">Once the institution delegates action, that review extends to decisions already taken. Suppose the officer authorised a batch of releases under the earlier rule. Even if the revised service handles every fresh request correctly, the institution still needs to trace the displaced premise to pending releases and establish which transfers it has the power to interrupt.</p>

<p id="s12-p12" class="bodytext">The interval for preventive review opens as the grounds for action change. It closes for each pending effect at the last effective opportunity to intervene. For a file already delivered, the institution traces the decision to its consequences to establish where it owes an account or a remedy.</p>

<h3 id="section-179" class="section">How to measure reliance</h3>

<p id="section-179-p1" class="bodytext">I propose to record reliance for each consequential event in relation to a specified argument. Let R equal 1 if the decision maker actually relied on that argument. Let J equal 1 if adequate grounds for the decision were available at the time. Let V equal 1 if the argument applied to the deployed system. For each variable use 0 for an established adverse finding and keep open judgements in a separate category.</p>

<p id="section-179-p2" class="bodytext">Count R = 1 and J = 0 as reliance in circumstances where the available grounds fell short of the agreed standard. Count R = 1 and V = 0 as reliance on an argument outside its scope. The first count concerns the grounds available to the officer. The second concerns the argument the officer used. The distinction turns on what the officer did with the evidence at hand.</p>

<p id="section-179-p3" class="bodytext">To see how a single release enters both measures, take a model audit of one hundred releases authorised in reliance on the same certificate. The counts here are stipulated for the calculation.</p>

<p id="section-179-p4" class="bodytext">In twelve cases the deployed service used a new identity rule outside the certificate’s scope. In nine of those twelve the available evidence also fell short of the standard for release. In the other three the officer had adequate independent evidence available and relied on the obsolete certificate alone.</p>

<p id="section-179-p5" class="bodytext">Suppose the investigator establishes that the certificate applied and adequate grounds were available for the other eighty-eight releases. The review records twelve cases of reliance outside the certificate’s scope and nine cases of reliance on grounds that fell short of the standard. Adding the counts would produce twenty-one entries for twelve distinct releases. Whether each file reached an entitled recipient calls for independent evidence.</p>

<p id="section-179-p6" class="bodytext">In this example each measure has a denominator of one hundred releases. In a review with open findings I would publish the denominator for each measure and report how many judgements the evidence left open. If a single decision rests on several arguments, an investigator counting distinct decisions must account for the overlap across arguments as well.</p>

<h3 id="section-186" class="section">The last premise of a release</h3>

<p id="section-186-p1" class="bodytext">GitHub documents an instructive allocation of authority for <a href="https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/review-copilot-output" title="GitHub Docs · Reviewing Copilot output and pull request approvals">Copilot pull requests</a>. In repositories that call for approval, the approval of the person who commissioned the work counts for zero towards the required number. Another reviewer must approve the change.</p>

<p id="section-186-p2" class="bodytext">Follow that independent judgement into the installed software. The reviewer approved a particular change on particular grounds. Through the manifest we traced the identity of the change across a release. Through the record of reliance we traced the premises of the decision back to the evidence available at review.</p>

<p id="section-186-p3" class="bodytext">The two histories come apart as soon as the evidence changes in the course of distribution. The very same software reaches the next machine under circumstances that would have led the reviewer to withhold approval. Which decision now governs the transfer? In Part III I follow the withdrawal of authority through a system in which the answer depended on the service receiving the request.</p>

<p id="section-186-p4" class="credit">CRITICAL SYSTEMS     /     III OF V</p>

<h2 id="part-3" class="essay">The Duration of Authority</h2>

<p id="part-3-p1" class="subtitle">Which decisions still bind an institution once a mandate ends?</p>

<img src="../../docs/assets/2026-12-22/3.jpg" width="2400" height="1854" loading="lazy" alt="Skaters and horse-drawn sledges cross a frozen river beside a village. Bare trees rise along the left bank." />

<p id="part-3-p2" class="caption">Aert van der Neer   ·   <a href="https://www.nga.gov/artworks/195072-winter-holland-skating-scene">Winter in Holland: Skating Scene</a>   ·   1645<br />National Gallery of Art, Washington   ·   2014.136.37</p>

<p id="part-3-p3" class="bodytext">On 16 June 2023 a customer alerted Microsoft to anomalous access to Exchange Online data. In its investigation Microsoft found that <a href="https://www.microsoft.com/en-us/msrc/blog/2023/07/microsoft-mitigates-china-based-threat-actor-storm-0558-targeting-of-customer-email/" title="Microsoft Security Response Center (July 2023) · Storm-0558 and customer email">Storm-0558</a> had obtained access to enterprise mail using tokens signed with an <a href="https://www.microsoft.com/en-us/security/blog/2023/07/14/analysis-of-storm-0558-techniques-for-unauthorized-email-access/" title="Microsoft (14 July 2023) · Analysis of Storm-0558, incident timeline and mitigation">inactive key</a> intended for Microsoft consumer accounts.</p>

<p id="part-3-p4" class="bodytext"><a href="https://www.microsoft.com/en-us/security/blog/2023/07/14/analysis-of-storm-0558-techniques-for-unauthorized-email-access/" title="Microsoft (14 July 2023) · Analysis of Storm-0558, incident timeline and mitigation">Microsoft’s account of the response</a> records three dates. On 26 June Outlook Web Access stopped accepting a class of tokens for renewal. On 27 June the service blocked tokens signed with the compromised key. Microsoft reports that this ended the actor’s enterprise mail activity. On 29 June it completed replacement of the key.</p>

<p id="part-3-p5" class="bodytext">If an inquiry into the incident asked on what day the authority of the key ended, which date belongs in the report? The word inactive describes the key in one capacity. The events of 27 June describe the power that a service still accorded its signature in another.</p>

<p id="part-3-p6" class="bodytext">Part II of On Security traced the grounds for a decision from the evidence available at review to the software in use. For an AI agent authorised to act across services the same inquiry runs in the opposite direction. Once the institution withdraws its authority, which services will still act on decisions the agent has already taken?</p>

<h3 id="section-199" class="section">III   Security under change</h3>

<h3 id="s9" class="section">9   The duration of authority</h3>

<p id="s9-p1" class="bodytext">The dates in Microsoft’s account distinguish the power to renew access from the power to use an existing grant. To examine what revocation promises in a wider setting, consider the terms on which an institution delegates the release of a security update. The distinctions that follow concern the design of that delegation.</p>

<p id="s9-p2" class="bodytext">Under a rule of current authority the agent acts on behalf of the release officer for as long as that officer holds the mandate. Withdrawal during distribution calls for a fresh decision on every pending act covered by the rule.</p>

<p id="s9-p3" class="bodytext">Under a rule of commitment the institution binds itself at approval. If approval settled the exact release and its recipients, the agent discharges an existing obligation by completing distribution. The outgoing officer’s successor inherits responsibility for that commitment.</p>

<p id="s9-p4" class="bodytext">The institution also has the option of conferring a separate mandate on the agent to negotiate the terms of deployment with operators until a specified date. The agent then retains discretion beyond the term of the officer who commissioned it. The same entry recording withdrawal of the officer’s access fits all three arrangements.</p>

<p id="s9-p5" class="bodytext">Saltzer and Schroeder’s principle of <a href="https://www.cs.virginia.edu/~evans/cs551/saltzer/" title="Saltzer &amp; Schroeder (1975) · The Protection of Information in Computer Systems, principle (c)">complete mediation</a> directs attention to every exercise of a right. In the example of revocation developed by <a href="https://cgi.cse.unsw.edu.au/~cs9242/papers/Miller_YS_03.pdf#page=1" title="Miller, Yee &amp; Shapiro (2003) · Capability Myths Demolished">Miller and his colleagues</a>, a grantor interposes an object that forwards requests and retains the power to stop the forwarding. For the institution, the value of such an arrangement depends on which routes to the receiving service still pass through that object.</p>

<p id="s9-p6" class="bodytext">The duration of the activity itself also enters the decision. <a href="https://profsandhu.com/cs5323_s17/UCON-2004.pdf" title="Park &amp; Sandhu (2004) · The UCONABC Usage Control Model, p. 141">Park and Sandhu</a>’s model of usage control distinguishes a check at admission from control exercised throughout use. <a href="https://arxiv.org/abs/1505.02021" title="Broberg, van Delft &amp; Sands (2015) · The Anatomy and Facets of Dynamic Policies">Broberg and his colleagues</a> ask how to interpret changes in the policy governing information flow. The corresponding question for a deployment concerns the terms that govern its continuation once the original grant changes.</p>

<p id="s9-p7" class="bodytext">The age of the evidence measures how much time has passed since the system established a fact. The term of authority measures how long the governing arrangement makes that fact sufficient for action. Evidence of an appointment checked one second ago is already out of date if an effective withdrawal intervened under a rule of immediate revocation. Under a two-year commitment a grant issued a year ago still binds the parties today.</p>

<p id="s9-p8" class="bodytext">The distinction has an engineering consequence for any service that accepts evidence of permission for a short interval following each check. Under a rule of immediate withdrawal, how short an interval would establish that authority still holds at execution?</p>

<p id="s9-p9" class="bodytext">Let Δ be any positive interval the agent accepts. Measure time from a check that establishes permission at time zero. Suppose the model permits withdrawal at Δ/3 and execution at 2Δ/3, with notice reaching the agent at Δ. At execution the evidence meets the age test and the authority has expired.</p>

<p id="s9-p10" class="bodytext">The same construction works for every positive Δ under the stated freedom to place events and delay notice. Shortening the interval narrows the opportunity for error. To establish a guarantee for every permitted history, the designer must change the mechanism or justify a restriction on the histories the system admits.</p>

<p id="s9-p11" class="bodytext"><a href="https://web.stanford.edu/class/archive/cs/cs240/cs240.1076/readings/89-leases.pdf#page=1" title="Gray &amp; Cheriton (1989) · Leases · An Efficient Fault-Tolerant Mechanism for Distributed File Cache Consistency">Gray and Cheriton</a>’s work on leases illustrates the value of a commitment for a fixed term. In their file cache design a server that wishes to write during the lease must obtain the leaseholder’s approval or wait for expiry. The server surrenders some freedom to act immediately in exchange for the terms on which the holder relies.</p>

<p id="s9-p12" class="bodytext">To retain immediate withdrawal the institution has reason to place withdrawal and commitment under a common authority empowered to <a href="https://www.cs.columbia.edu/~wing/publications/HerlihyWing90.pdf#page=1" title="Herlihy &amp; Wing (1990) · Linearizability · A Correctness Condition for Concurrent Objects">settle their order</a>. If contact with that authority breaks down, the receiving organisation has the option to agree to reserve capacity for a later deployment. Maintaining that option has a cost. Counting the reservation as fulfilment of the undertaking to deploy changes the undertaking itself.</p>

<p id="s9-p13" class="bodytext">Immediate withdrawal protects the party exposed to the future act. Durable commitment protects the party that has incurred costs in reliance on it. The choice of a technical mechanism fixes how much of each interest the institution is in a position to honour.</p>

<h3 id="s10" class="section">10   The order of effects</h3>

<p id="s10-p1" class="bodytext">The proposal to put both decisions under one authority leaves a question for the engineer. Which event counts as the exercise of the right? Even a check immediately ahead of execution leaves time for withdrawal if the two events take effect separately.</p>

<p id="s10-p2" class="bodytext">Herlihy and Wing give a condition for reasoning about concurrent operations on a shared object. Under <a href="https://www.cs.columbia.edu/~wing/publications/HerlihyWing90.pdf#page=1" title="Herlihy &amp; Wing (1990) · Linearizability · A Correctness Condition for Concurrent Objects">linearizability</a> each completed operation takes effect in the abstract account at a point from invocation to response. The resulting order must satisfy the object’s sequential specification and respect real time for operations with disjoint intervals.</p>

<p id="s10-p3" class="bodytext">Suppose a register satisfies this condition. The agent reads a valid permission. The institution withdraws it and receives confirmation. The agent then commits the release through another service on the strength of the earlier reading. The register has answered every call correctly.</p>

<p id="s10-p4" class="bodytext">Under a rule of current authority the argument must cover the act that binds the institution. One design brings the decision to commit into the same ordered object as withdrawal. The agreement with the recipient must then settle whether commitment at that object also settles permission to perform the external act.</p>

<p id="s10-p5" class="bodytext">For a physical system the interest at stake determines which event merits attention. Suppose a controller instructs a machine to move. The rule governing the operator’s authority fixes the last instant at which the operator is entitled to initiate motion. The dynamics of the machine determine the last instant at which a stop command will prevent contact. The position of the person exposed determines whether and at what instant injury occurs. Using the controller’s timestamp for all three judgements builds a physical assumption into a claim about authority.</p>

<p id="s10-p6" class="bodytext">Each participant in a distributed system records part of the history. In <a href="https://lamport.azurewebsites.net/pubs/time-clocks.pdf#page=1" title="Lamport (1978) · Time, Clocks, and the Ordering of Events in a Distributed System">Lamport</a>’s account the order of events within a process and the passage of a message from sender to recipient establish causal relations. Their transitive closure lets us follow a chain of events across services.</p>

<p id="s10-p7" class="bodytext">The work already in transit has a place in this account. If the sender’s snapshot precedes dispatch and the receiver’s follows receipt, their combined records contain a receipt detached from its cause. Reverse the order of the snapshots and a message that has left the sender is still on its way.</p>

<p id="s10-p8" class="bodytext"><a href="https://lamport.azurewebsites.net/pubs/chandy.pdf#page=1" title="Chandy &amp; Lamport (1985) · Distributed Snapshots. Determining Global States of Distributed Systems">Chandy and Lamport</a> show how to record a consistent global state under specified assumptions about communication. Their algorithm uses channels that deliver messages reliably in the order sent. If the sender’s record includes dispatch and the recipient’s record ends prior to receipt, the message belongs in the state of the channel. The distribution service needs a place in its account for work in transit.</p>

<p id="s10-p9" class="bodytext">Suppose a service acknowledges that withdrawal has taken effect and then accepts an instruction under the withdrawn grant. If the second operation depends on receipt of the acknowledgement, causal evidence alone settles the order even across machines with different clock readings.</p>

<p id="s10-p10" class="bodytext">For a deadline stated in physical time the investigator needs bounds on clock error. The designers of <a href="https://www.usenix.org/system/files/conference/osdi12/osdi12-final-16.pdf" title="Corbett et al. (2012) · Spanner. Google’s Globally-Distributed Database · §3">Spanner</a> expose uncertainty about time as an interval. Suppose one clock places acceptance within two seconds of noon and another places withdrawal within one second of noon. The readings alone admit either order. If the latest possible instant of withdrawal precedes the earliest possible instant of acceptance, the bounds settle the question.</p>

<p id="s10-p11" class="bodytext">The designers of <a href="https://www.usenix.org/system/files/atc19-pang.pdf" title="Pang et al. (2019) · Zanzibar. Google’s Consistent, Global Authorization System, §2.2">Zanzibar</a> describe a related problem for access to documents. Suppose an owner removes a reader’s access to a folder and then places a new document in it. Applying the earlier access list to the new contents risks disclosing the document to that reader. The access decision must respect the causal order of the changes to rights and content.</p>

<p id="s10-p12" class="bodytext">For the distributor and its customer the corresponding task is to agree on the event each recognises as binding. Successful handover establishes that the neighbouring service accepted the work. If the promise concerns protection of the final installation, evidence of that handover establishes only part of the promised result.</p>

<p id="s10-p13" class="bodytext">Saltzer, Reed and Clark ask where the knowledge needed to establish a function resides in a system. Their <a href="https://web.mit.edu/saltzer/www/publications/endtoend/endtoend.pdf#page=1" title="Saltzer, Reed &amp; Clark (1984) · End-to-End Arguments in System Design">end-to-end argument</a> guides the choice of where to implement that function. For security I would add a question about standing. If the receiving service alone knows whether a release has taken effect, who has the power to secure that evidence and act on it?</p>

<p id="s10-p14" class="bodytext">Even an agreement to report every acceptance depends on the two institutions continuing to recognise the same release and the same principal across changes to their respective systems.</p>

<h3 id="s11" class="section">11   Composition through change</h3>

<p id="s11-p1" class="bodytext">Suppose the directory promises a unique identifier for each release officer within a version of the directory. One instruction persists across a migration that reassigns an identifier to a new holder. The directory fulfils its promise in both versions. The instruction now refers to a different person.</p>

<p id="s11-p2" class="bodytext">Microsoft’s account records a change in the investigators’ own understanding of the breach. They first examined the possibility that an enterprise signing key was involved. Their analysis traced acceptance of tokens signed with a consumer key to a <a href="https://www.microsoft.com/en-us/security/blog/2023/07/14/analysis-of-storm-0558-techniques-for-unauthorized-email-access/" title="Microsoft (14 July 2023) · Analysis of Storm-0558, incident timeline and mitigation">validation error</a>. In the history of the incident the identity of the key and the class of systems that recognised it had to be established separately.</p>

<p id="s11-p3" class="bodytext"><a href="https://eprints.ncl.ac.uk/158160" title="Jones (1983) · Tentative Steps Toward a Development Method for Interfering Programs">Jones</a>’s work on interference examines how a program’s correctness depends on what its environment does during execution. <a href="https://lamport.azurewebsites.net/pubs/abadi-composing.pdf#page=1" title="Abadi &amp; Lamport (1993) · Composing Specifications">Abadi and Lamport</a> examine the conditions under which specifications of components support a conclusion about their composition. For each component the engineer must justify the assumptions it makes in its actual surroundings and establish that the resulting guarantees imply the property owed by the whole system.</p>

<p id="s11-p4" class="bodytext">Where each guarantee depends on the other, the argument needs a starting point and a reason why each successive step preserves the obligations. Suppose the directory promises to confirm an identity once the release service accepts an instruction. The service promises to accept once the directory confirms the identity. Both promises are compatible with an indefinite wait.</p>

<p id="s11-p5" class="bodytext">The identifier connecting a proof to an executable also conveys an assumption about identity. For an autonomous agent the corresponding assumption concerns the tool its permission designates. For an institution it concerns the supplier bound by the agreement. In each case a change of environment calls for an argument that the reference still designates the intended party or object.</p>

<p id="s11-p6" class="bodytext"><a href="https://research.ibm.com/publications/universally-composable-security-a-new-paradigm-for-cryptographic-protocols" title="Canetti (2001) · Universally Composable Security · A New Paradigm for Cryptographic Protocols">Canetti</a>’s work on universal composition illustrates how explicitly a formal result specifies the environment in which other processes interact with a protocol. To apply a result about composition elsewhere the engineer must show how the new interactions correspond to the ones the argument covers.</p>

<p id="s11-p7" class="bodytext">Even the joint exercise of valid permissions sometimes violates a rule governing the whole. Suppose one subsidiary permits an agent to propose a change. The second allows it to approve changes and a third entrusts it with execution. Each respects its allocation of access. The same agent now has power to execute a change it proposed and approved.</p>

<p id="s11-p8" class="bodytext">Shared resources expose a second way in which a collection of local guarantees falls short. Each member of a network tests its agreed emergency route in isolation. If all the routes draw on the same facility, joint activation risks exceeding its capacity. <a href="https://press.princeton.edu/books/paperback/9780691004129/normal-accidents" title="Perrow (1999 edition) · Normal Accidents">Perrow</a> examines how complex interactions and tight coupling shape organisational risk. <a href="https://mitpress.mit.edu/9780262016629/engineering-a-safer-world/" title="Leveson (2012) · Engineering a Safer World. Systems Thinking Applied to Safety">Leveson</a>’s systems approach to safety directs attention to the constraints that must hold across the interactions of components even as each performs its assigned function.</p>

<p id="s11-p9" class="bodytext">Successive versions of the release service are components of one system even if the machines that run them operate in entirely different periods. The work in progress at migration is a channel through which one version acts upon the next.</p>

<p id="s11-p10" class="bodytext">The migration needs a common account of what the institution has decided. The old and new representations each have to express that account. <a href="https://lamport.azurewebsites.net/pubs/abadi-existence.pdf#page=1" title="Abadi &amp; Lamport (1991) · The Existence of Refinement Mappings">Refinement mappings</a> provide a way to relate states at different levels of description and to reason about the steps that connect them.</p>

<p id="s11-p11" class="bodytext">The argument must also cover the intermediate configurations the rollout permits. <a href="https://www.cs.umd.edu/~mwh/papers/HicksNettles03.html" title="Hicks &amp; Nettles (2005) · Dynamic Software Updating">Hicks and Nettles</a> study changes to a program during execution. In network updates <a href="https://www.cs.cornell.edu/~jnfoster/papers/consistent-updates-sigcomm12.pdf" title="Reitblatt et al. (2012) · Abstractions for Network Update">Reitblatt and colleagues</a> give a consistency condition for an individual packet. Its processing throughout the network must be consistent with a single configuration, either the old one or the new one.</p>

<p id="s11-p12" class="bodytext">For a release the unit of work extends from approval to the event that settles it. Which combinations of old and new services will each instruction encounter? What argument establishes that an instruction retains its meaning through each combination?</p>

<p id="s11-p13" class="bodytext">Rollback puts the question in its sharpest form. The last usable copy of the queue records outstanding instructions. Since the copy was taken some have been withdrawn and others have already taken effect elsewhere. Restoring the queue creates the prospect of reviving an expired grant or repeating an external act.</p>

<p id="s11-p14" class="bodytext">For each entry the recovery team needs evidence of subsequent decisions and external effects. Where the recipient has accepted the work and its acknowledgement is missing, reconciliation depends on evidence from the recipient or a mechanism that makes repetition harmless. Identical software and identical current permissions are compatible with different obligations under earlier grants.</p>

<h3 id="section-244" class="section">What a successor must know</h3>

<p id="section-244-p1" class="bodytext">Consider two histories in which the officer’s mandate has ended. In one the agent still holds a separate mandate and in the other its discretion ended with the officer’s. The list of current officers is identical. The new operator needs to decide which outstanding instructions the agent is entitled to complete.</p>

<p id="section-244-p2" class="bodytext">Part II asked which question an investigator would be able to answer from a record. Migration makes the choice of question a decision about the future. By the time the successor first asks about the mandate, the engineers who chose what to retain have already settled whether the record will answer.</p>

<p id="section-244-p3" class="bodytext">Let h describe a possible history of the grant up to the migration. Write M(h) for the record the successor retains. Let Q be the family of questions the successor undertakes to answer about that history. Each question q assigns an answer q(h) to every history in the model.</p>

<p id="section-244-p4" class="bodytext">The successor is able to recover every answer exactly from the retained record if and only if the following implication holds for all admissible histories h and k.</p>

<p id="section-244-p5" class="equation">M(h) = M(k)   ⇒   q(h) = q(k) for every q ∈ Q.</p>

<p id="section-244-p6" class="bodytext">To see necessity, consider a procedure that reads the record and answers one of the questions. Identical records present identical inputs. If the correct answers differ, the procedure must give a wrong answer in at least one history. The two histories of the agent’s mandate furnish just such a pair for the proposed migration.</p>

<p id="section-244-p7" class="bodytext">For sufficiency, take any attainable record and any question in Q. Assign the record the answer for a history that produces it. The implication ensures that every history producing that record yields the same answer. Repeating the construction for each question establishes the existence of an answer function for the whole family. How much work it takes to obtain an answer in time is a further question.</p>

<p id="section-244-p8" class="bodytext">The choice of Q sets the terms of preservation. The undertaking to answer every possible question about a history entails preserving every distinction any question draws. By limiting Q the institution identifies distinctions it is free to discard in the interest of privacy, subject to its other obligations. If the institution later enlarges Q, it must ask whether any new question depends on a distinction the migration erased.</p>

<p id="section-244-p9" class="bodytext">Evidence that settles the question has practical value for prevention up to the last point at which the successor is able to intervene. I would test the handover by asking the successor to identify every affected release from the new record and demonstrate the power to suspend it in time.</p>

<h3 id="s13" class="section">13   The dynamics of protection</h3>

<p id="s13-p1" class="bodytext">Growth in the number of open findings is compatible with a fall in the number of exposed installations. In a register of distinct defects, the closing balance equals the opening balance plus new discoveries less cases retired. The discovery of a long-standing defect changes the register on the day of discovery. Its contribution to exposure reaches back to the first affected deployment.</p>

<p id="s13-p2" class="bodytext">This distinction changes how I read the Firefox results in Part II. Mozilla’s count of <a href="https://blog.mozilla.org/en/firefox/hardening-firefox-anthropic-red-team/" title="Mozilla (March 2026) · Hardening Firefox with Anthropic’s Red Team">22 CVEs</a> describes a successful inquiry. Estimating the effect on users calls for a history of the affected installations on both sides of the release.</p>

<p id="s13-p3" class="bodytext">For a single installation the interval from the onset of exposure to the first useful indication measures the wait for a warning. Once the warning reaches the defender, diagnosis and the construction of a remedy take time. Independent validation determines whether the remedy is fit for use. Deployment brings it to the installation. Confirmation of its effect establishes how far protection extends in practice.</p>

<p id="s13-p4" class="bodytext">Restricting use sometimes closes the interval of exposure ahead of deployment. If an operator brings a machine out of storage with the earlier software still installed, exposure resumes as soon as the same conditions recur. The account of exposure must include each recurrence and identify the periods for which the evidence is partial.</p>

<p id="s13-p5" class="bodytext">If repair is the sole means of prevention and the work proceeds in sequence, the time from the onset of exposure to effective deployment must be shorter than the time from that same origin to the first adverse use. For work in parallel the longest chain of dependent tasks determines the earliest finish under the assumed availability of resources.</p>

<p id="s13-p6" class="bodytext">One common delay across many repairs sometimes absorbs much of the benefit of faster discovery. Consider a team that has a validated correction and still has to establish which installations use the affected component. Keeping an accurate inventory in advance changes the time to protection for every repair that depends on it. The time to containment measures the interval from a specified starting event to effective limitation of the incident. The time to recovery measures how long it took to restore trusted service. Restricting access today sometimes brings the first interval to a close and leaves the second open for days.</p>

<p id="s13-p7" class="bodytext">The opponent’s choices also change during deployment. Publication of a remedy changes what others know about the defect. As installations receive protection, those still exposed grow more attractive to an opponent able to choose a target.</p>

<p id="s13-p8" class="bodytext">On 13 November 2026 Natalie Silvanovich announced a revision of <a href="https://projectzero.google/2026/11/disclosure-policy.html" title="Silvanovich (2026) · Project Zero, Policy and Disclosure, 13 November">Project Zero’s disclosure policy</a>. She drew attention to the interval from the release of a correction to its installation by users. For planning purposes she considered the possibility that an opponent would put a published correction to adverse use immediately. The assumption concerns how much time a defender is prepared to count on. The actual distribution of delays calls for evidence.</p>

<p id="s13-p9" class="bodytext">Each intervention changes the conditions of the next defensive decision. Frequent revisions reopen questions that earlier evidence had settled and consume reserves needed for investigation. If a service deteriorates during a succession of changes, the investigator must establish which change contributed to the failure. I would compare policies over the entire history of exposure each produces and the disruption it imposes through recovery.</p>

<p id="s13-p10" class="credit">FORMAL FOUNDATIONS</p>

<h3 id="section-265" class="section">V   Measurement and comparison</h3>

<p id="section-265-p1" class="bodytext">For a decision that rests on an earlier argument, record how long reliance continued once the argument lost its support. Measure the time taken to establish fresh support separately. The reviewer who recognises the change at noon and restores the argument at three also needs to know which instructions became binding during the interval.</p>

<p id="section-265-p2" class="bodytext">For a rollout I would report the proportion of transitions examined and identify the obligations tested in each. Any failure confined to an intermediate configuration belongs in the record through completion or recovery. For a withdrawal I would establish which powers others still exercised or retained the means to exercise and for how long. Effects already beyond recall call for a separate account of their extent and of the remedy available.</p>

<p id="section-265-p3" class="bodytext">If the review uncovers an obligation the institution claims to have discovered for the first time, an independent reviewer needs to establish both its significance and its omission from the earlier terms. Otherwise a change of wording risks entering the count as a discovery.</p>

<p id="section-265-p4" class="bodytext">For a defensive strategy π over a horizon of length T, one possible measure of cumulative loss is the expected sum of operating losses and the distinct costs incurred at interventions. I would use this measure for consequences expressed in a common unit.</p>

<p id="section-265-p5" class="equation">L(π) = E [ ∫₀ᵀ r(X(t)) dt + Σ c(k) ].</p>

<p id="section-265-p6" class="bodytext">Here X(t) describes the system in its operational environment at time t. Its state includes the decisions still in force and the obligations they create, along with the evidence available about them. The rate r measures loss per unit time. The sum ranges over interventions k within the horizon and c(k) records the distinct cost of each.</p>

<p id="section-265-p7" class="bodytext">Suppose a suspension delays a deployment. If the rate of loss already accounts for the cost of that delay, the intervention account covers only additional costs. The same principle applies to a single loss that several defects jointly produced. Each consequence enters the calculation once.</p>

<p id="section-265-p8" class="bodytext">The expectation refers to a declared model of opponents and disturbances under strategy π. For a comparison based on the worst expected loss across several models, specify the family of models and the information available to the opponent in each. In a strategic setting the opponent is free to adjust its response to the policy under review. Work on <a href="https://books.google.com/books/about/Differential_Games.html?id=rtlQAAAAMAAJ" title="Isaacs (1965) · Differential Games">differential games</a> provides a formal account of such interdependent choices over time.</p>

<p id="section-265-p9" class="bodytext">Multiplying the duration of exposure by a fixed weight for severity yields an index of exposure. To estimate expected harm we also need a model relating exposure to events and their consequences. The set of states admitting a winning strategy answers a further question. From which circumstances does the defender have a way to meet its obligations against every response permitted by the model?</p>

<p id="section-265-p10" class="bodytext"><a href="https://www.econlib.org/library/Knight/knRUP.html?chapter_num=9" title="Knight (1921) · Risk, Uncertainty, and Profit">Knight</a>’s distinction of measurable risk from uncertainty bears directly on the decision to assign probabilities. For some of the gravest consequences the evidence for an estimate is at its weakest. I would examine how the judgement varies across plausible responses to the defence and state explicitly which probabilities rest on planning assumptions.</p>

<p id="section-265-p11" class="bodytext">Some interests set conditions on the actions admissible in the first place. Even within those limits the delay a supplier incurs and the opportunity a service user loses sometimes call for different units of account. Reporting how losses fall on each party preserves a distinction that a single aggregate would settle by arithmetic.</p>

<h3 id="section-277" class="section">The value of earlier warning</h3>

<p id="section-277-p1" class="bodytext">The practical measure of an hour saved by AI review is the change it makes to the set of losses still preventable. Write d for the last instant at which a withdrawal takes effect in time and τ for the work needed to complete it. With immediate access to a reviewer, a warning at t preserves the option exactly if t + τ ≤ d.</p>

<p id="section-277-p2" class="bodytext">For several pending releases with deadlines dᵢ and review times τᵢ, simultaneous review places each release under its own test. With one reviewer working in sequence the test for the release in position j uses the sum of the first j review times. Earlier discovery and a different order of review have distinct effects even with perfectly accurate warnings.</p>

<p id="section-277-p3" class="bodytext">Take two releases with equal review times τ. Let their deadlines satisfy t + τ ≤ d₁ &lt; t + 2τ ≤ d₂. Taking the earlier deadline first preserves both options. Reversing the sequence preserves only the later one. Moving the warning earlier by τ restores both options in the reversed sequence.</p>

<p id="section-277-p4" class="bodytext">For each pending action the investigator needs to establish the earliest instant at which grounds for reconsideration were available. How long did the responsible party take to recognise them? The interval from recognition to the last effective opportunity for intervention measures the time left to act. Delayed observation calls for a different remedy from a delay in decision. Both differ from a timely decision that reaches someone with limited power to implement it.</p>

<p id="section-277-p5" class="bodytext">The value of defensive speed depends on the losses still preventable at the time the defender acts and on what the institution has organised itself to do with the time secured.</p>

<h3 id="section-283" class="section">The last opportunity to act</h3>

<p id="section-283-p1" class="bodytext"><a href="https://www.microsoft.com/en-us/security/blog/2023/07/14/analysis-of-storm-0558-techniques-for-unauthorized-email-access/" title="Microsoft (14 July 2023) · Analysis of Storm-0558, incident timeline and mitigation">Microsoft’s June chronology</a> tells us which intervention ended the reported enterprise mail activity and how much longer key replacement took. The calculation above asks a different question of those designing the next response. Which options will still be open to the person who receives the first dependable warning?</p>

<p id="section-283-p2" class="bodytext">Internal withdrawal and an external commitment sometimes bind the same institution at once. If a recipient is entitled to rely on acceptance even where the agent exceeded its instructions, the institution owes performance or a remedy. Another instruction in the same queue still calls for suspension. Both appear as pending in a register that omits the distinction the successor needs.</p>

<p id="section-283-p3" class="bodytext">The institution has a means of buying more time. It delegates to a defender the power to suspend an entire class of activity at the first indication of danger. Everyone relying on that activity now depends on the defender’s judgement. Part IV examines the authority we confer on a system installed for our protection.</p>

<p id="section-283-p4" class="credit">CRITICAL SYSTEMS     /     IV OF V</p>

<h2 id="part-4" class="essay">Who Governs the Defender?</h2>

<p id="part-4-p1" class="subtitle">How institutions share the powers of defence and the costs of failure</p>

<img src="../../docs/assets/2026-12-22/4.jpg" width="2400" height="1772" loading="lazy" alt="Under a bank of grey clouds a small boat passes near the high stern of a moored warship. Masts rise above the harbour." />

<p id="part-4-p2" class="caption">Reinier Nooms, called Zeeman   ·   <a href="https://www.nga.gov/artworks/154215-amsterdam-harbor-scene">Amsterdam Harbor Scene</a>   ·   c. 1654/1655<br />National Gallery of Art, Washington   ·   2011.3.1</p>

<p id="part-4-p3" class="bodytext">At 04.09 UTC on 19 July 2024 CrowdStrike released a <a href="https://www.crowdstrike.com/en-us/blog/falcon-update-for-windows-hosts-technical-details/" title="CrowdStrike (July 2024) · Falcon configuration update for Windows hosts">configuration update</a> for its Falcon sensor on Windows. The update triggered a <a href="https://www.crowdstrike.com/content/dam/crowdstrike/www/en-us/wp/2024/08/Executive-Summary_Root-Cause-Analysis_Channel-File-291.pdf#page=1" title="CrowdStrike (2024) · Executive summary of the root cause analysis of Channel File 291">logic error</a> that caused systems to crash. By 05.27 UTC CrowdStrike had remediated the change. The interval during which susceptible machines received the faulty configuration lasted 78 minutes.</p>

<p id="part-4-p4" class="bodytext">Microsoft estimated that the update affected <a href="https://blogs.microsoft.com/blog/2024/07/20/helping-our-customers-through-the-crowdstrike-outage/" title="Microsoft (20 July 2024) · Helping our customers through the CrowdStrike outage">8.5 million Windows devices</a>. Its account the following day described work with other cloud providers and the deployment of hundreds of engineers to help customers restore services.</p>

<p id="part-4-p5" class="bodytext">The two accounts use different clocks. At the point of distribution the interval ends as soon as the supplier corrects the change. At the receiving end a machine disabled by the first update has to regain the means of receiving assistance. The service that depends on a fleet of such machines has a recovery time of its own.</p>

<p id="part-4-p6" class="bodytext">In Part III of On Security the institution bought time for review by delegating the power to suspend work. Here the very means of protection has interrupted the work. How much power over recovery has passed to the party responsible for the interruption?</p>

<p id="part-4-p7" class="bodytext">The question precedes artificial intelligence. It takes on a new urgency as we consider giving the system entrusted with diagnosis the discretion to design a remedy and decide how widely to apply it. The authority to distribute a decision on that scale is already built into the infrastructure.</p>

<h3 id="section-297" class="section">IV   The government of autonomous power</h3>

<h3 id="s14" class="section">14   Intelligence and authority</h3>

<p id="s14-p1" class="bodytext">The more capable the investigator, the further its inquiry is likely to reach. It takes a view across the institution to discover that an error in a single entry has travelled into the decisions of several services. The same breadth of vision sometimes reveals a remedy that touches every installation. How much authority the investigator needs to put that remedy into effect calls for a judgement of its own.</p>

<p id="s14-p2" class="bodytext">Suppose the defender reads confidential records and writes a correction to the program that interprets them. With control of the update channel it determines which installations receive the correction. With the further power to suspend service it determines who will wait for the work to finish. I would start a review of the defender by asking what the institution has entrusted to it through the combination of these roles.</p>

<p id="s14-p3" class="bodytext"><a href="https://dspace.mit.edu/entities/publication/4f4d9ee2-671a-4dfd-a679-7b24fae5812a" title="Dennis &amp; Van Horn (1966) · Programming Semantics for Multiprogrammed Computations">Dennis and Van Horn</a> described how capabilities specify the objects available to a computation and the operations it is entitled to perform on them. <a href="https://web.eecs.umich.edu/~ryanph/jhu/cs318/fall18/readings/lampson.pdf#page=1" title="Lampson (1971, reprinted 1974) · Protection">Lampson</a>’s account of protection relates rights over objects to the domains in which programs execute. In a service acting for several parties the exercise of a right raises a question about the party the program represents.</p>

<p id="s14-p4" class="bodytext">In <a href="https://www.scs.stanford.edu/nyu/04fa/sched/readings/confused.pdf#page=1" title="Hardy (1988) · The Confused Deputy">Norm Hardy</a>’s account of the confused deputy, a compiler had permission to write in its home directory for the purpose of recording statistics. The billing file occupied the same directory. The compiler accepted the user’s choice of that file for diagnostic output and overwrote the billing information. The user chose the destination and the compiler supplied the power to write there.</p>

<p id="s14-p5" class="bodytext">The institution’s defender faces a question of representation each time it selects an intermediate objective of its own. Suppose it decides that resolving a disputed entry calls for a comparison of records held by two offices. Whom does it represent in asking the second office to release its records? <a href="https://homepages.inf.ed.ac.uk/gdp/publications/Calculus_for_Access_Control.pdf#page=1" title="Abadi et al. (1993) · A Calculus for Access Control in Distributed Systems">Abadi and his colleagues</a> developed a calculus for reasoning about claims that one principal speaks for another. The institution needs an answer at the point where the defender chooses a tool and again if it commissions another agent to act.</p>

<p id="s14-p6" class="bodytext">Consider the decision to interrupt distribution of a protective update. The investigator identifies the installations exposed to a suspected fault. Its recommendation to suspend distribution also leaves some machines exposed to the danger the update was intended to address. Who has authority to accept that exposure on their behalf?</p>

<p id="s14-p7" class="bodytext">I would ask the evaluator to identify the essential work that must continue during the suspension and test the proposed alternative under the conditions that prompted it. If the alternative depends on the very service at issue, the proposal goes back for revision. The institution responsible for accepting the residual risk needs that finding at the point of authorisation.</p>

<p id="s14-p8" class="bodytext">Enforcement has a narrower task. Where a grant permits a pause in one deployment, the mechanism that enforces it must confine the pause to that deployment and honour the agreed expiry. Review of the action calls for a record held beyond the discretion of the agent that proposed it.</p>

<p id="s14-p9" class="bodytext">Where an error in one function would settle a judgement entrusted to another, the institution has grounds to provide independent control. Five agents that share a mistaken definition of an available route and share the power to revise it constitute a single point of failure on that question. Their number tells us how the work was distributed.</p>

<p id="s14-p10" class="bodytext">Consider a defender that proposes a software change and produces a proof of compliance. In <a href="https://homes.cs.washington.edu/~mernst/teaching/6.893/readings/necula-popl97.pdf#page=1" title="Necula (1997) · Proof-Carrying Code">proof-carrying code</a> the consumer of a program specifies the policy against which it checks the producer’s proof. I would give the institution the corresponding responsibility for choosing the rule and entrust examination of the proof to an independent checker.</p>

<p id="s14-p11" class="bodytext">The deployment authority must then bind its approval to the exact artefact examined and specify where and for how long the grant applies. The mechanism controlling execution admits the artefact covered by the grant within those limits. If the proposer is also free to weaken the rule, the institution has delegated the choice of what will count as success. The proposer would achieve a perfect record of compliance by choosing a rule that every action satisfies.</p>

<p id="s14-p12" class="bodytext">Emergency action makes the practical significance of those boundaries clear. Deferring a class of transfers calls for less authority than suspending the communication service that transports them. Closing the institution’s account with the supplier reaches further still. The decision to interrupt equipment that depends on the service belongs to the authority responsible for that equipment.</p>

<p id="s14-p13" class="bodytext">Saltzer and Schroeder’s <a href="https://www.cs.virginia.edu/~evans/cs551/saltzer/" title="Saltzer &amp; Schroeder (1975) · The Protection of Information in Computer Systems, principle (c)">principle of least privilege</a> directs the designer to limit each grant to the power needed for the task. To make that choice available in an emergency, the designer has to expose the powers separately in advance. If the sole control available to an operator suspends the entire service, the designer has already determined how far the interruption will reach.</p>

<p id="s14-p14" class="bodytext">Imagine a reviewer who has examined the proposed correction line by line and signed off on it. The correction reaches a dependent institution. What connects the program that runs there to the one the reviewer examined?</p>

<h3 id="s15" class="section">15   The security of the defender</h3>

<p id="s15-p1" class="bodytext">Suppose the checker accepts the proposed correction. To judge the force of that verdict the institution must establish which rule the checker read and how its logic interprets that rule. Another question concerns the executable that returned the verdict. How does the institution know that it runs the implementation its reviewers examined?</p>

<p id="s15-p2" class="bodytext"><a href="https://www.cs.umass.edu/~emery/classes/cmpsci691st/readings/Sec/Reflections-on-Trusting-Trust.pdf#page=1" title="Thompson (1984) · Reflections on Trusting Trust">Ken Thompson</a>’s reflections on trust in compilers explain why an inspection of the source leaves a question about the program produced from it. <a href="https://dwheeler.com/trusting-trust/dissertation/wheeler-trusting-trust-ddc.pdf#page=1" title="Wheeler (2009) · Fully Countering Trusting Trust through Diverse Double-Compiling">David Wheeler</a>’s work on diverse double-compiling studies how to examine the correspondence of a compiler executable to its purported source under explicit assumptions about the trusted tools and the conditions of compilation.</p>

<p id="s15-p3" class="bodytext">The <a href="https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias" title="Torres-Arias et al. (2019) · in-toto. Providing Farm-to-Table Guarantees for Bits and Bytes">in-toto framework</a> lets a recipient check evidence of the steps through which software was produced against a specified plan. <a href="https://ssl.engineering.nyu.edu/papers/samuel_tuf_ccs_2010.pdf" title="Samuel et al. (2010) · Survivable Key Compromise in Software Update Systems">Samuel and his colleagues</a> examine how an update system divides authority over distribution and recovers from the compromise of signing keys. The record of production tells the institution how it came by the checker. The claim that the checker judges proofs correctly still calls for an argument about its behaviour.</p>

<p id="s15-p4" class="bodytext">Verification brings into focus the components on which the institution ultimately relies. For each of them I would record the limits of its authority and preserve an independent way to challenge the evidence that warrants reliance on it. If the disputed component controls access to the sole copy of that evidence, a challenge depends on the cooperation of the very component under review.</p>

<p id="s15-p5" class="bodytext">Consider a controller that directs the motion of a vehicle. In the <a href="https://doi.org/10.1109/MS.2001.936213" title="Sha (2001) · Using Simplicity to Control Complexity">Simplex architecture</a> a simpler trusted controller stands ready to take over from a more complex one. <a href="https://mitras.ece.illinois.edu/research/2010/rtas_2010_simplex.pdf#page=1" title="Bak, Greer &amp; Mitra (2010) · Hybrid Cyberphysical System Verification With Simplex Using Discrete Abstractions">Bak and colleagues</a> studied the design of the switching decision for an off-road vehicle. <a href="https://ntrs.nasa.gov/citations/20230017350" title="Slagel et al. (2024) · A Formal Verification Framework for Runtime Assurance">Slagel and colleagues</a> formalise the conditions for such protection and illustrate their framework with automatic braking. The proof of safe transfer has to account for how far the vehicle travels during the interval from observation to effective braking.</p>

<p id="s15-p6" class="bodytext"><a href="https://arxiv.org/abs/1609.06408" title="Ames et al. (2017) · Control Barrier Function Based Quadratic Programs for Safety Critical Systems">Control barrier functions</a> provide a way to express conditions under which a system starting in a safe set stays in that set. Ames and colleagues use those conditions to constrain the choice of control in an optimisation problem. In a discrete setting <a href="https://arxiv.org/abs/1708.08611" title="Alshiekh et al. (2018) · Safe Reinforcement Learning via Shielding">Alshiekh and colleagues</a> synthesise a shield from a temporal specification. The shield restricts the actions available to a learning agent or corrects its choice at execution.</p>

<p id="s15-p7" class="bodytext">For the vehicle the controller must still have a braking command available that will prevent contact once the delay in actuation enters the calculation. For a service under suspension the reserve must still have time to assume the work. Applying a proof about motion or a discrete game to a different setting calls for an argument that the model captures the relevant choices and delays.</p>

<p id="s15-p8" class="bodytext">The defender that revises its own conduct presents a further problem of succession. The power to introduce a new model differs from the power to amend the rule against which the institution judges it. Replacing the checker alters the grounds for accepting a verdict. Changing the evidence retained for review alters the grounds on which someone will later challenge it.</p>

<p id="s15-p9" class="bodytext">The successor inherits the investigation in progress and the correction already scheduled for distribution. Resuming either is a decision about continuing authority. Restoring a suspended permission is another. The defender that takes over during an incident needs to establish which holds have expired and which an officer has expressly renewed.</p>

<p id="s15-p10" class="bodytext">Suppose the institution keeps a reserve service for occasions on which the primary identity service fails. If the officer who activates the reserve must first sign in through the primary service, the very event that calls for the reserve also disables it.</p>

<p id="s15-p11" class="bodytext">The same question reaches the people asked to take over. <a href="https://doi.org/10.1016/0005-1098(83)90046-8" title="Bainbridge (1983) · Ironies of Automation">Lisanne Bainbridge</a> identified a tension in the design of automation. The operator called upon to exercise exceptional skill during a disturbance has lost many of the ordinary occasions on which that skill was acquired and practised.</p>

<p id="s15-p12" class="bodytext">Any claim of independence in recovery needs to specify the loss against which the reserve protects. I would run one exercise with the primary service out of operation and another with the service issuing reports the officer has grounds to doubt. In each exercise the institution must establish who is entitled to take control and how work proceeds under that authority.</p>

<p id="s15-p13" class="bodytext">I would follow one recovery through the point at which the primary service resumes. Work accepted under emergency authority now passes back into ordinary operation. Does the returning service recognise every commitment made on its behalf during the interruption? Who settles a conflict if both services have acted on the same request?</p>

<p id="s15-p14" class="bodytext">Extend the exercise to every organisation that relies on the same infrastructure. Even independent decisions about how to recover leave open a question about the supply of recovery capacity on the day all those organisations need it.</p>

<h3 id="section-328" class="section">Who has a claim on the reserve?</h3>

<p id="section-328-p1" class="bodytext">Suppose two institutions each contract with a supplier for enough capacity to restore essential service within a day. Each tests the arrangement annually and each meets its deadline. The supplier uses the same reserve in both exercises.</p>

<p id="section-328-p2" class="bodytext">The exercises tell each institution how its service performs during a disturbance confined to its own operations. Now suppose the disturbance reaches both at once and the reserve is sufficient for one. Which claim has priority on the day of common need?</p>

<p id="section-328-p3" class="bodytext">Both institutions had counted the same reserve as their own. The same error of judgement arises in a less familiar form if each buys a separate assessment and both assessments depend on the same evidence.</p>

<h3 id="s16" class="section">16   Dependence and collective failure</h3>

<p id="s16-p1" class="bodytext">One million instances of a system represent a million opportunities to perform work. How many independent judgements they represent depends on the causes of their errors.</p>

<p id="s16-p2" class="bodytext">One faulty change distributed through a common channel reaches many installations. Even institutions with separate channels risk the same error of interpretation if their assessors draw on a common source of evidence. Institutions with different evidence and different means of distribution still transmit the consequences of failure through the services they provide to one another.</p>

<p id="s16-p3" class="bodytext">The <a href="https://www.crowdstrike.com/content/dam/crowdstrike/www/en-us/wp/2024/08/Executive-Summary_Root-Cause-Analysis_Channel-File-291.pdf#page=1" title="CrowdStrike (2024) · Executive summary of the root cause analysis of Channel File 291">CrowdStrike incident</a> establishes the reach of one distribution channel. To estimate how frequently different AI systems reach the same mistaken judgement we need evidence about their decisions on the same cases. The distinction matters for procurement. Separate contracts for separate models still leave the institution with the task of identifying the causes of error those models share.</p>

<p id="s16-p4" class="bodytext"><a href="https://doi.org/10.1109/TSE.1986.6312924" title="Knight &amp; Leveson (1986) · An Experimental Evaluation of the Assumption of Independence in Multiversion Programming">John Knight and Nancy Leveson</a> studied twenty-seven versions of a program prepared independently from a common specification at two universities. They subjected the versions to a million tests. The number of tests on which several versions failed exceeded the prediction under an assumption of independent failures.</p>

<p id="s16-p5" class="bodytext"><a href="https://doi.org/10.1145/384192.384195" title="Littlewood, Popov &amp; Strigini (2001) · Modeling Software Design Diversity. A Review">Littlewood and colleagues</a> review the problem of estimating the dependence that persists across diverse designs. At the scale of a market, the 2003 report by <a href="https://www.schneier.com/essays/archives/2003/09/cyberinsecurity_the.html" title="Geer et al. (2003) · CyberInsecurity. The Cost of Monopoly. How the Dominance of Microsoft’s Products Poses a Risk to Security, report commissioned by CCIA">Geer and colleagues</a> for the Computer and Communications Industry Association argued that widespread dependence on a single software supplier poses a collective security risk. The experiment and the report raise a question for an institution purchasing a second assessment. Which errors of the first assessor will the second detect?</p>

<p id="s16-p6" class="bodytext">To understand what the second assessment buys, put aside every case the first assessor got right. Look at the cases it missed and ask how the second assessor fared on those very cases. The answer depends on how much the two have in common.</p>

<p id="s16-p7" class="bodytext">Consider a model in which a shared condition defeats every assessor with probability c. In all other cases assume that each of the n assessors misses with probability p and that their errors are independent. If the shared condition occurs, a joint miss is certain. In the complementary case independence makes the probability of a joint miss the product of n factors equal to p. The law of total probability combines the two cases.</p>

<p id="s16-p8" class="equation">Pr(all n miss) = c + (1 − c) pⁿ.</p>

<p id="s16-p9" class="bodytext">Suppose for illustration that the shared condition occurs in one per cent of cases and that p equals one tenth. With two assessors the probability that both miss is 1.99 per cent. With four it is 1.0099 per cent. As the number grows the probability approaches one per cent. In this model even an indefinitely large panel encounters the same one per cent of cases on which every assessor misses. Whether a common cause of that kind exists in practice and how frequently it operates are questions for measurement.</p>

<p id="s16-p10" class="bodytext">Even a panel that sometimes succeeds for different reasons faces a further test if a single provider distributes every correction. Independence of judgement and independence of delivery belong to separate claims.</p>

<p id="s16-p11" class="bodytext">For an evaluation I would ask an independent reviewer to establish the right decision in each case and then examine the cases the first assessor missed. Of those cases, what fraction did the second assessor resolve correctly? To distinguish differences across models from differences across suppliers, compare several models from each supplier and extend the comparison across suppliers on the same cases.</p>

<p id="s16-p12" class="bodytext">Hold the evidence fixed during one comparison. In a second comparison keep the method of reasoning fixed and vary the source of evidence. The reviewer ought to record separately how a change in the criterion for judging the answers affects the comparison. Alongside joint errors I would report how frequently both assessors abstain and what it costs to resolve their disagreements. In some cases an independent source of evidence contributes more than a second model asked to read the first source.</p>

<p id="s16-p13" class="bodytext">Return to the reserve that each institution counted in full. At the scale of a network each member has booked enough capacity for its own busiest period. On the day they all activate their agreements the supplier has one finite resource to allocate.</p>

<p id="s16-p14" class="bodytext"><a href="https://doi.org/10.1038/nature08932" title="Buldyrev et al. (2010) · Catastrophic Cascade of Failures in Interdependent Networks">Buldyrev and colleagues</a> model how failures propagate through dependencies across networks. In the financial networks studied by <a href="https://web.mit.edu/asuman/Desktop/asuman/www/documents/SysRisk.pdf#page=1" title="Acemoglu et al. (2015) · Systemic Risk and Stability in Financial Networks">Acemoglu and colleagues</a>, greater connectivity helps absorb small shocks and under other conditions provides routes for larger disturbances to spread. To judge the reach of either analogy in computing we need to identify the resource each service consumes and establish how a loss at one service changes the conditions of operation at the next.</p>

<p id="s16-p15" class="bodytext">Another kind of dependence arises through uncertainty about intentions. Suppose one institution restricts access to the common facility to protect its own reserve. Another reads the restriction as a sign of a wider withdrawal from cooperation and books scarce alternatives in advance. The first takes that response as evidence of growing danger.</p>

<p id="s16-p16" class="bodytext"><a href="https://doi.org/10.2307/2009958" title="Jervis (1978) · Cooperation under the Security Dilemma">Jervis</a> examines how measures taken for one party’s security affect the security of others and their willingness to cooperate. In the example each institution acts on its interpretation of the other’s purpose. The cascade set off by a shared technical fault calls for a different explanation.</p>

<p id="s16-p17" class="bodytext">At collective scale, the test of a protective measure includes what it asks of everyone else on the day they need protection too.</p>

<p id="s16-p18" class="bodytext">Each institution has bought a claim on the same scarce reserve. Consider their claims on a copy of the same mathematical proof. Each receives the whole of it. Follow the proof into the work of the engineer responsible for applying it and the two institutions find themselves competing for the same afternoon.</p>

<h3 id="s17" class="section">17   The political economy of proof</h3>

<p id="s17-p1" class="bodytext">Imagine that the two institutions use the same library to check a person’s identity. One finances an investigation that discovers a defect. The other benefits as soon as the finding reaches its engineers and they put it to use. <a href="https://www.acsac.org/2001/papers/110.pdf#page=1" title="Anderson (2001) · Why Information Security Is Hard · An Economic Perspective">Ross Anderson</a> asks how the incentives of those able to improve protection relate to the losses that follow a failure. His work with <a href="https://doi.org/10.1126/science.1130992" title="Anderson &amp; Moore (2006) · The Economics of Information Security">Tyler Moore</a> examines the effects of those incentives on the provision of security.</p>

<p id="s17-p2" class="bodytext">Once published, a proof about the corrected library is available for repeated use at low marginal cost. One institution’s use leaves the proof available to the other. In that respect it has the property of joint consumption that <a href="https://courses.cit.cornell.edu/econ335/out/samuelson_pure.pdf#page=1" title="Samuelson (1954) · The Pure Theory of Public Expenditure">Samuelson</a> identified in his account of public expenditure.</p>

<p id="s17-p3" class="bodytext">The engineer who establishes which installations use the library must still determine whether the premises of the proof hold locally. That work competes for time with preserving the means of checking the proof and integrating the correction. The second institution that hires the same engineer for the same afternoon has a rival claim on a scarce resource.</p>

<p id="s17-p4" class="bodytext">The incentive to contribute depends on how effort turns into protection. <a href="https://doi.org/10.1007/BF00141070" title="Hirshleifer (1983) · From Weakest-Link to Best-Shot. The Voluntary Provision of Public Goods">Hirshleifer</a> examined two limiting cases of collective provision. In one the largest individual contribution determines the result. In the other the smallest contribution sets the limit. His <a href="https://link.springer.com/content/pdf/10.1007%2FBF00179743.pdf#page=1" title="Hirshleifer (1985) · From Weakest-Link to Best-Shot. Correction, pp. 221–223">subsequent correction</a> concerns the diagram for the weakest-link case.</p>

<p id="s17-p5" class="bodytext">Consider a claim about a fixed edition of the library. One successful proof sometimes serves every user of that edition. Now consider a promise that every route to a protected file enforces the same restriction. One neglected interface is enough to defeat the promise. In the first case an institution has reason to wait for someone else to produce the proof. In the second it has reason to direct its next investment towards the weakest interface.</p>

<p id="s17-p6" class="bodytext">Contributions to a reserve follow a third pattern. Each additional unit of capacity adds to the total until a shared constraint binds. Suppose the supplier has machines enough for both institutions and a single operator qualified to bring them into service. If each activation takes a full day of the operator’s time, the supplier needs a second trained operator to promise both institutions service within the same day.</p>

<p id="s17-p7" class="bodytext"><a href="https://people.ischool.berkeley.edu/~hal/Papers/2004/reliability.pdf#page=1" title="Varian (2004) · System Reliability and Free Riding">Varian</a> studies how the relation of individual effort to system reliability shapes incentives to contribute. In the account of interdependent security developed by <a href="https://link.springer.com/article/10.1023/A:1024119208153" title="Kunreuther &amp; Heal (2003) · Interdependent Security">Kunreuther and Heal</a>, the return on one party’s precaution depends in part on the precautions taken by others. At the shared facility the value of an institution’s investment in recovery depends on the capacity its supplier has already promised elsewhere.</p>

<p id="s17-p8" class="bodytext">Consider the purchase of a service intended to operate for decades. The supplier knows far more than the buyer about the cost of reconstructing its evidence through successive changes of software. The buyer knows more about the uses to which the service will be put. The operator who loses a chance to meet a deadline stands outside the transaction and sometimes pays the largest share of its cost.</p>

<p id="s17-p9" class="bodytext"><a href="https://doi.org/10.1086/466560" title="Coase (1960) · The Problem of Social Cost">Coase</a>’s analysis of social cost directs attention to how alternative arrangements distribute the consequences of a decision. <a href="https://academic.oup.com/qje/article-abstract/84/3/488/1896241" title="Akerlof (1970) · The Market for “Lemons”. Quality Uncertainty and the Market Mechanism">Akerlof</a> examines how a market responds if sellers know more about quality than buyers do. In the purchase of a long-lived service the buyer has to judge today how well a supplier will preserve evidence that a successor will need years from now.</p>

<p id="s17-p10" class="bodytext"><a href="https://doi.org/10.1016/0304-405X(76)90026-X" title="Jensen &amp; Meckling (1976) · Theory of the Firm. Managerial Behavior, Agency Costs and Ownership Structure">Jensen and Meckling</a>’s analysis of agency costs helps explain the importance of the measure chosen for payment. The contract that pays for each case closed rewards the supplier for recording a repair. The buyer needs to know what the repair achieved in use. For the operator the question is whether the service resumed in time to protect the work at risk.</p>

<p id="s17-p11" class="bodytext">I would ask the institutions that depend on the same component to maintain a common record of what has been established about it. The next investigator needs the definitions that fixed the meaning of the claim and the assumptions that limited its scope. To check the argument the investigator needs the proof object and a working checker. To identify the edition to which the result applied, the investigator also needs the build record that connects them to the software in use.</p>

<p id="s17-p12" class="bodytext">Suppose a counterexample leads the authors to withdraw a claim about identity. The corrected claim guides future decisions. The earlier claim identifies the decisions that call for retrospective review. Preserving the counterexample alongside both versions tells a successor which distinction the earlier argument missed.</p>

<p id="s17-p13" class="bodytext">Those who rely on the record need the right to inspect it and to report errors. They also need a procedure for contesting its interpretation. The right to retain an independent copy protects continuity through a loss of custody. Here the shared record concerns the software and its proofs. Access to an individual’s personal record rests on a separate grant.</p>

<p id="s17-p14" class="bodytext">The upkeep of the common record serves everyone who reuses the result. Local integration calls for a budget controlled by those responsible for a particular installation. The regional service that promises intervention by a deadline has to finance the capacity to act at the moment of common need. Each undertaking serves a different constituency and each is exposed to a different form of failure.</p>

<p id="s17-p15" class="bodytext"><a href="https://catalogue.bnf.fr/ark%3A/12148/cb33121643j" title="Olson (1965) · The Logic of Collective Action">Olson</a>’s work on collective action asks how far a common interest motivates individual contributions. Ostrom’s studies of <a href="https://www.cambridge.org/core/books/abs/governing-the-commons/an-institutional-approach-to-the-study-of-selforganization-and-selfgovernance-in-cpr-situations/815061479E831FC11B3482789300BB65" title="Ostrom (1990) · Governing the Commons">shared resources</a> examine how participants make and monitor rules for their use. <a href="https://www.jstor.org/stable/j.ctt5hhdf6" title="Hess &amp; Ostrom, eds. (2007) · Understanding Knowledge as a Commons">Hess and Ostrom</a> extend the inquiry into the institutions through which people produce and maintain shared knowledge.</p>

<p id="s17-p16" class="bodytext">My proposal for a system with several centres of authority draws on the tradition of <a href="https://www.aeaweb.org/articles?id=10.1257%2Faer.100.3.641" title="Ostrom (2010) · Beyond Markets and States. Polycentric Governance of Complex Economic Systems">polycentric governance</a>. I would entrust a common body with maintaining the evidence for shared components. Local operators would determine whether the argument applies to their installations. Where the two disagree, I would ask an independent body to hear the challenge.</p>

<p id="s17-p17" class="bodytext">Suppose a local operator challenges the common body’s account of the conditions under which a proof holds. The participants need to know who will investigate and who has power to revise the terms of participation if the dispute exposes a defect in the rules. The division of responsibilities matters most at the points where one institution relies on the judgement of another.</p>

<h3 id="s18" class="section">18   The limits of delegated rule</h3>

<p id="s18-p1" class="bodytext">The institutions that finance a reserve have to settle who is entitled to claim it during a common emergency. The rule that settles priority is itself an exercise of power over the people waiting for service.</p>

<p id="s18-p2" class="bodytext">The defender seeks power to suspend a service that the operator has promised to keep available. Investigators seek to preserve an earlier record that the person it describes has grounds to correct or delete. Formal reasoning sometimes establishes which combinations of these obligations are jointly feasible. Choosing one feasible arrangement over another is an exercise of authority.</p>

<p id="s18-p3" class="bodytext"><a href="https://catalogue.bnf.fr/ark%3A/12148/cb330386120" title="Hart (1961) · The Concept of Law">Hart</a> distinguishes the rules that govern conduct from the rules through which an institution recognises valid rules and changes them. He assigns adjudication a distinct place in that account. For an operator awaiting restoration the first rule settles priority. The procedure for deciding a dispute determines who hears the operator’s challenge to that priority.</p>

<p id="s18-p4" class="bodytext">Suppose the defender revises the rule during an incident and applies it to every request already awaiting restoration. The proof of compliance establishes how faithfully the system applies the revised rule. The people displaced by the change have grounds to ask who conferred the power to reorder existing claims.</p>

<p id="s18-p5" class="bodytext"><a href="https://yalebooks.yale.edu/book/9780300010701/the-morality-of-law/" title="Fuller (1964) · The Morality of Law">Fuller</a>’s account of legality draws attention to the publication of rules and the correspondence of official action to the rules declared. <a href="https://www.philosophyandlaw.org/Syllabi/Philosophers/Raz/Rule%20of%20Law%20and%20its%20Virtue_%20%20Joseph%20Raz.pdf" title="Raz (1977) · The Rule of Law and Its Virtue, Law Quarterly Review 93, p. 195 (bibliographic record)">Raz</a> examines the conditions under which law guides conduct. For a change made through software, I would ask what information reached the operator in time to guide a decision. Evidence that an update reached every installation leaves open how fully the people affected understood its terms and how faithfully it preserved earlier commitments.</p>

<p id="s18-p6" class="bodytext"><a href="https://mjp.univ-perp.fr/textes/montesquieu.htm" title="Montesquieu (1748) · De l’esprit des lois, livre XI, chapitre VI">Montesquieu</a>’s account of the separation of powers invites an inquiry into the offices that exercise authority. In a computational system that inquiry reaches the people who set the defaults. Whoever selects the default rule governs decisions taken under it. Whoever controls the update channel extends that influence across installations.</p>

<p id="s18-p7" class="bodytext"><a href="https://ir.lawnet.fordham.edu/faculty_scholarship/42/" title="Reidenberg (1998) · Lex Informatica. The Formulation of Information Policy Rules Through Technology">Reidenberg</a> examines how technical design sets rules for the handling of information. <a href="https://hls.harvard.edu/bibliography/code-and-other-laws-of-cyberspace/" title="Lessig (1999) · Code and Other Laws of Cyberspace">Lessig</a> develops the argument that code regulates conduct. <a href="https://academic.oup.com/yale-scholarship-online/book/21683" title="DeNardis (2014) · The Global War for Internet Governance">DeNardis</a> traces the exercise of power through the infrastructure of internet governance. At the institution, control of the identity service determines whom the system recognises. Control of evidence retention determines how far back a reviewer is able to reconstruct what the institution did.</p>

<p id="s18-p8" class="bodytext">Suppose the operator exercises its discretion to suspend an entire class of activity once in ten years. Throughout those years the people who depend on the service have had to reckon with the operator’s continuing power to intervene. <a href="https://academic.oup.com/book/3937/chapter-abstract/145530399" title="Pettit (1997, linked edition 1999) · Republicanism. A Theory of Freedom and Government">Pettit</a>’s account of freedom as protection against domination directs attention to that dependence. Even an accurate count of mistaken suspensions leaves open the question of what constrains the operator’s power and how those subject to it obtain review.</p>

<p id="s18-p9" class="bodytext">In delegating emergency power the institution must settle what justifies its invocation and how far the intervention reaches. The term of the grant fixes the point at which continuation needs a fresh decision. I would place review of an extension with an independent authority and specify in advance the conditions for the return of ordinary powers.</p>

<p id="s18-p10" class="bodytext"><a href="https://digitalcommons.law.uga.edu/glr/vol43/iss1/2/" title="Waldron (2008) · The Concept and the Rule of Law">Waldron</a> argues for the place of procedure and argument in an account of the rule of law. <a href="https://pennlawreview.com/2017/02/23/accountable-algorithms" title="Kroll et al. (2017) · Accountable Algorithms">Kroll and colleagues</a> examine technical means of verifying claims about automated decisions. For the operator I would join these concerns in a procedure that starts with an account of how the suspension affected the service. The operator needs a practical way to challenge the description of their conduct and a reasoned response from a body empowered to correct the consequences.</p>

<p id="s18-p11" class="bodytext">Even the description of an event as a security emergency alters the powers people are prepared to confer and the delays they are prepared to accept. <a href="https://nissenbaum.tech.cornell.edu/papers/Digital%20Disaster.pdf#page=1" title="Hansen &amp; Nissenbaum (2009) · Digital Disaster, Cyber Security, and the Copenhagen School">Hansen and Nissenbaum</a> examine the political significance of presenting dangers in this language. I would distinguish the inquiry into the probability of harm from the inquiry into what the institution asks people to accept in its name.</p>

<p id="s18-p12" class="bodytext">The legitimacy of autonomous defence as an exercise of delegated power rests in part on the continuing capacity of the governed to discover the terms of delegation and obtain their revision through an accountable challenge.</p>

<h3 id="section-382" class="section">The right to resume</h3>

<p id="section-382-p1" class="bodytext">Return to the interval of 78 minutes. At the supplier the correction closed one route by which further machines were exposed. For someone responsible for a disabled service, the next decision concerned the allocation of scarce people with the access and knowledge to bring it back. The two decisions rest with different authorities even if the same firm assists with both.</p>

<p id="section-382-p2" class="bodytext">Suppose the review of a suspension concludes that a service has a right to resume immediately. If every place on the reserve is already committed, the practical force of that judgement depends on who has power to change the order of recovery. In granting emergency powers an institution decides who will wait for access to a scarce resource and who has standing to contest the wait.</p>

<p id="section-382-p3" class="bodytext">I would ask for evidence of recovery at the point where a person is able to use the service again. Even that test settles only one part of the obligation. What if the institution has recovered the record its users depend on and lost the means of putting it to use? The <a href="https://www.bl.uk/files/v5dwkion/production/99206a2d1e9f07b35712b78f7d75fbb09560c08d.pdf/british-library-cyber-incident-review-8-march-2024.pdf" title="British Library (8 March 2024) · Cyber incident review, pp. 2–3 and 8–10">British Library</a> faced this question on the scale of a national collection.</p>

<p id="section-382-p4" class="credit">CRITICAL SYSTEMS     /     V OF V</p>

<h2 id="part-5" class="essay">The Preservation of Future Action</h2>

<p id="part-5-p1" class="subtitle">What we owe to those who inherit the systems we build</p>

<img src="../../docs/assets/2026-12-22/5.jpg" width="2400" height="1619" loading="lazy" alt="Warm light catches the sails of boats gathered on a broad river. At the right a small boat draws alongside a larger vessel." />

<p id="part-5-p2" class="caption">Aelbert Cuyp   ·   <a href="https://www.nga.gov/artworks/576-maas-dordrecht">The Maas at Dordrecht</a>   ·   c. 1650<br />National Gallery of Art, Washington   ·   1940.2.1</p>

<p id="part-5-p3" class="bodytext">In its <a href="https://www.bl.uk/files/v5dwkion/production/99206a2d1e9f07b35712b78f7d75fbb09560c08d.pdf/british-library-cyber-incident-review-8-march-2024.pdf" title="British Library (8 March 2024) · Cyber incident review, pp. 2–3 and 8–10">review of the cyberattack</a> of October 2023 the British Library reported that it held secure copies of all its digital collections and the metadata that described them. The attackers had destroyed some of its servers. The Library identified the loss of viable infrastructure on which to restore the collections as the most damaging consequence of the attack.</p>

<p id="part-5-p4" class="bodytext">On 15 January 2024 a <a href="https://www.bl.uk/files/v5dwkion/production/99206a2d1e9f07b35712b78f7d75fbb09560c08d.pdf/british-library-cyber-incident-review-8-march-2024.pdf" title="British Library (8 March 2024) · Cyber incident review, pp. 2–3 and 8–10">searchable version of the main catalogue</a> went online. It covered material readers were able to order on site through manual procedures. At the time of the March review researchers still faced the loss of access to resources that included electronic journals and the Library’s service for doctoral theses.</p>

<p id="part-5-p5" class="bodytext">For a reader the catalogue is a means of turning a question into a request for a particular work. The description of the work had endured. The ability to act on that description had to be reconstructed. In the case of <a href="https://www.bl.uk/files/v5dwkion/production/99206a2d1e9f07b35712b78f7d75fbb09560c08d.pdf/british-library-cyber-incident-review-8-march-2024.pdf" title="British Library (8 March 2024) · Cyber incident review, pp. 2–3 and 8–10">personal data stolen from the Library</a> and subsequently published, the effect of the attack endured in the opposite direction. Others had gained a power over the information that restoration of the servers would leave intact.</p>

<p id="part-5-p6" class="bodytext">Part IV of On Security asked who has the right to resume a suspended service. The Library’s account brings us to the question on which that right depends. What must an institution preserve today to retain the practical freedom to honour its obligations tomorrow?</p>

<h3 id="section-395" class="section">V   The preservation of future action</h3>

<h3 id="s19" class="section">19   Irreversibility and recovery</h3>

<p id="s19-p1" class="bodytext">The Library’s review explains why rebuilding on a secure foundation complicated the return of earlier services. Some <a href="https://www.bl.uk/files/v5dwkion/production/99206a2d1e9f07b35712b78f7d75fbb09560c08d.pdf/british-library-cyber-incident-review-8-march-2024.pdf" title="British Library (8 March 2024) · Cyber incident review, pp. 2–3 and 8–10">older applications</a> had outlasted support from their suppliers. Others were incompatible with the new environment. The institution faced a conflict that reaches far beyond libraries. Recreating the conditions under which an old system worked risks recreating the conditions that exposed it to harm.</p>

<p id="s19-p2" class="bodytext">Repair changes the future behaviour of a system in a world its earlier actions have already altered. The knowledge another party gained through disclosure persists even if the custodian retrieves the document. At the other extreme, the destruction of the sole copy puts a limit on what a future inquiry will be able to establish. The same question extends to physical action and the conditions it leaves for the next decision. Once resources pass into another party’s hands, the prospects for recovery depend in part on the authority that party holds over them.</p>

<p id="s19-p3" class="bodytext">Whether an operation counts as reversible depends on the interest at stake. Reversing an accounting entry in full leaves open the question of an opportunity lost during the interval. Even a file restored byte for byte derives its value as evidence from what is known about the origin of the copy. The weight accorded to it in a later inquiry depends on the history of the intervening versions and the decisions taken in reliance on them.</p>

<p id="s19-p4" class="bodytext">Consider the obligation to correct a record on which another institution has relied. The distinction here is analytical. It applies as much to a security finding used to justify emergency action as to a record concerning an individual.</p>

<p id="s19-p5" class="bodytext">To find the decisions still exposed to an error, the custodian must follow the record in the direction in which it travelled. Indexing records by official helps an investigator establish what a person was entitled to do. Indexing records by dependency lets the investigator start from the disputed entry and trace the work that relied on it.</p>

<p id="s19-p6" class="bodytext">Both arrangements disclose something about the parties to the original decision. Preserving a route for correction entails a choice about how long to retain that history. The institution must also settle who is entitled to consult it and for what purpose.</p>

<p id="s19-p7" class="bodytext">Even the act of correction creates a fresh occasion for disclosure. Sending the revised record to every earlier recipient presumes that each still holds authority to receive it. In some circumstances a notice identifying the subject of the correction already conveys new information. The custodian needs present authority to send that notice just as an official needs present authority to revoke an earlier decision.</p>

<p id="s19-p8" class="bodytext">Once the error has reached another office, the immediate purpose of intervention shifts from prevention to containment. The custodian seeks to limit its further spread. Restoring a service raises a different question about what grounds people have for trusting it again. Suppose the service resumes work and the register of outstanding delegations has perished in the interruption. On what grounds will the restored service recognise the next official who asks it to act?</p>

<p id="s19-p9" class="bodytext">The people responsible for recovery now face a problem familiar to anyone who has tried to reconstruct a decision from damaged records. Which features of the starting state are they entitled to take for granted? We get a first answer by asking how much order a system restores through its own ordinary rules of operation.</p>

<p id="s19-p10" class="bodytext"><a href="https://www.cs.utexas.edu/~EWD/transcriptions/EWD04xx/EWD426.html" title="Dijkstra (1974) · Self-Stabilizing Systems in Spite of Distributed Control">Dijkstra</a> studied a related problem in a setting small enough to describe the possible moves. In his model of self-stabilisation at least one move is always available and a central scheduler selects one enabled move at a time. Self-stabilisation means that from every initial state the system reaches a legitimate state in finitely many moves under every permitted sequence of selections. Every permitted move from a legitimate state preserves legitimacy.</p>

<p id="s19-p11" class="bodytext">Recovery takes on a further dimension if the participants in a distributed service receive conflicting accounts of what to do. Byzantine agreement specifies what the participants who follow the protocol must decide under such conditions. In the formulation of <a href="https://lamport.azurewebsites.net/pubs/byz.pdf#page=1" title="Lamport, Shostak &amp; Pease (1982) · The Byzantine Generals Problem">Lamport, Shostak and Pease</a>, the loyal lieutenants must agree on an order. If the commander is loyal they must agree on the order the commander sent.</p>

<p id="s19-p12" class="bodytext">In a service that operates for years, the interval over which faults accumulate becomes decisive. <a href="https://www.usenix.org/conference/osdi-2000/proactive-recovery-byzantine-fault-tolerant-system" title="Castro &amp; Liskov (2000) · Proactive Recovery in a Byzantine-Fault-Tolerant System">Castro and Liskov</a> studied a design that periodically renews replicas. Under the assumptions of their design the total number of faults over the lifetime of the service is unrestricted provided that fewer than one third of the replicas suffer faults within each window of vulnerability. Any attack that delays renewal lengthens the window over which that bound must hold.</p>

<p id="s19-p13" class="bodytext">The institution depends on the means of renewal as surely as it depends on the service. In defining resilience I would ask which essential functions will continue through disruption and how long an interruption the institution undertakes to tolerate for each of the others. Evidence that the restored service works answers one part of the inquiry. The other part concerns the resources left for the next incident. The engineering guidance from <a href="https://csrc.nist.gov/pubs/sp/800/160/v2/r1/final" title="NIST (2021) · Developing Cyber-Resilient Systems, SP 800-160 Vol. 2 Rev. 1">NIST</a> places these questions across the full period of operation.</p>

<p id="s19-p14" class="bodytext">The more enduring the consequences of an action, the greater the share of the work of justification that belongs in the period during which refusal or revision still has practical force.</p>

<h3 id="s20" class="section">20   Viability under partial observation</h3>

<p id="s20-p1" class="bodytext">Consider two services that meet every current obligation and report identical performance. One has spent its reserve on the recovery just completed. In the model we shall examine, the next permitted disturbance forces that service to break a commitment whatever its operator does. The other service retains enough capacity to honour the same commitment through the disturbance.</p>

<p id="s20-p2" class="bodytext"><a href="https://viability-theory.org/en/node/51" title="Aubin (1991) · Viability Theory">Viability theory</a> asks from which initial conditions at least one evolution respects a given set of constraints. In control theory a related question concerns the conditions under which <a href="https://www.sciencedirect.com/science/article/pii/S0005109899001132" title="Blanchini (1999) · Set Invariance in Control">trajectories stay inside a set</a>. For a defender facing an opponent, the order in which the parties choose their moves helps determine the answer. <a href="https://books.google.com/books/about/Differential_Games.html?id=rtlQAAAAMAAJ" title="Isaacs (1965) · Differential Games">Isaacs</a> studied strategic interaction in differential games. In <a href="https://openalex.org/works/W2016206563" title="Pnueli &amp; Rosner (1989) · On the Synthesis of a Reactive Module">reactive synthesis</a> the problem is to construct a program that meets its specification as inputs unfold.</p>

<p id="s20-p3" class="bodytext">The defender must choose on the evidence available at the time and within the powers and resources it has been granted. Return to the model of restoration in Part I. The institution now knows the rule. Restoration at the deadline is mandatory under a current mandate and continued isolation is mandatory under an expired one.</p>

<p id="s20-p4" class="bodytext">The defender sees only the earlier approval. In one history the mandate still holds and in another it has expired. For each state an officer who knows the truth has a correct action available. Every definite choice based on the approval alone violates the rule in one of the two states.</p>

<p id="s20-p5" class="bodytext">The instruction to restore under a current mandate expresses the rule faithfully. To execute it an agent needs evidence or a mechanism that makes the distinction effective at the point of action. Greater intelligence changes how well the agent uses evidence. The two histories place a limit on the work that reasoning over the same evidence will do.</p>

<p id="s20-p6" class="bodytext">The order of the quantifiers determines how much knowledge we attribute to the defender. Choosing separately for each state presumes access to the distinction on which the rule turns. Every deterministic strategy must choose alike on histories the defender sees as identical. If the sets of permitted actions have an empty intersection, additional computation over the same evidence leaves the dilemma intact.</p>

<p id="s20-p7" class="bodytext"><a href="https://arxiv.org/abs/1606.07525" title="Moses (2016 preprint) · Relating Knowledge and Coordinated Action">Moses</a> examines the knowledge an agent needs to satisfy a precondition for action. The theory of <a href="https://arxiv.org/pdf/0706.2619" title="Chatterjee, Doyen, Henzinger &amp; Raskin (2007) · Algorithms for Omega-Regular Games with Imperfect Information">games with imperfect information</a> lets us ask which strategies succeed on every play compatible with the agent’s observations. The arguments that follow apply these methods to finite models. Each numerical example follows from the assumptions stipulated for it.</p>

<p id="s20-p8" class="credit">FORMAL FOUNDATIONS</p>

<h3 id="section-420" class="section">II   Knowing enough to act</h3>

<p id="section-420-p1" class="bodytext">For a proposed delegation I would ask an engineer to identify every history consistent with the evidence the agent receives. Within each such group, which actions meet the obligation in every history? The answer establishes exactly how much the agent needs to know for this decision.</p>

<p id="section-420-p2" class="bodytext">Let H be the finite set of histories the model admits up to the deadline. For each history h let O(h) record the evidence available to the defender and its own earlier actions. For each attainable observation o write B(o) for the set of histories h with O(h) = o.</p>

<p id="section-420-p3" class="bodytext">From a finite menu of actions let D(h) contain exactly those actions within the defender’s power and authority that meet the immediate objective in history h. One deterministic rule based on observation succeeds on every history if and only if the following condition holds.</p>

<p id="section-420-p4" class="equation">| ⋂ {D(h)   |   h ∈ B(o)} | ≥ 1     for every attainable o.</p>

<p id="section-420-p5" class="bodytext">To prove necessity, fix an observation o and consider the action the rule prescribes there. Every history in B(o) produces that same observation. Success on each history puts the prescribed action in every corresponding D(h).</p>

<p id="section-420-p6" class="bodytext">For sufficiency, choose one member of the intersection for each attainable o and prescribe it whenever the defender sees o. The actual history belongs to B(o) by definition. The prescribed action thus belongs to D(h) for that history. If the undertaking extends to every possible outcome of a randomised choice, each action in its support must pass the same test.</p>

<p id="section-420-p7" class="bodytext">Knowing enough to act sometimes calls for less information than reconstructing the true state. Two histories that differ about entitlement still admit a common decision if the parties have authorised the same alternative in both. Where this alternative meets the full obligation, the original custodian is free to retain the private fact locally. Whether an observer learns that fact from the decision itself calls for a separate test across histories.</p>

<p id="section-420-p8" class="bodytext">In the restoration model the active mandate permits restoration alone and the expired mandate permits isolation alone. The shared observation admits two deterministic rules and each violates one obligation. If the defender learns whether the mandate is active, it has two choices for each of two observations. Exactly one of the four rules succeeds in both states.</p>

<p id="section-420-p9" class="bodytext">In Part I the missing fact was the clause governing the order. Here the missing fact concerns the status of the mandate. Either loss leaves the defender with the same problem of choice.</p>

<p id="section-420-p10" class="bodytext">Return to the shared observation and add a third action accepted in both states under a revised commitment. Exactly one of the three rules now succeeds. These counts describe the space of strategies. To infer a probability of success we would need to specify how cases arise and how the defender selects its rule.</p>

<p id="section-420-p11" class="bodytext">Assigning probabilities to the possible histories specifies a <a href="https://people.csail.mit.edu/lpk/papers/aij98-pomdp.pdf" title="Kaelbling, Littman &amp; Cassandra (1998) · Planning and Acting in Partially Observable Stochastic Domains">distribution of belief</a> over them. Under a criterion of expected performance the defender weights the consequences of a choice by those probabilities. The policy with the best average outcome under that distribution still warrants a separate test against the obligation owed in each individual case.</p>

<p id="section-420-p12" class="bodytext">With sufficient lead time the institution has two distinct uses for an investment in recovery. One investment secures dependable evidence of the mandate’s status at the deadline. The other secures an independently authorised service capable of meeting the obligation in either state.</p>

<p id="section-420-p13" class="bodytext">The first arrangement changes what the defender will know. The second changes what the institution is prepared to do. If transfer to the reserve counts as fulfilment under a new agreement, the parties have revised the original obligation. If the reserve performs the full task under existing terms, they have enlarged the means of meeting it.</p>

<p id="section-420-p14" class="bodytext">The value of a reserve depends on the circumstances in which it restores a lawful course of action. Even a reserve idle throughout ordinary operation sometimes protects the most consequential obligation in the system. Duplicating the channel that reports the morning’s approval preserves the ambiguity at the deadline. One timely independent observation of the mandate’s status would settle the question entirely.</p>

<p id="section-420-p15" class="bodytext">The operator who accepts a transfer today takes responsibility for the choices open tomorrow. To judge the value of the transfer we need to follow those choices beyond the present deadline.</p>

<p id="section-420-p16" class="credit">FORMAL FOUNDATIONS</p>

<h3 id="section-437" class="section">III   One strategy over time</h3>

<p id="section-437-p1" class="bodytext">Suppose two courses of action restore the same essential function today. One exhausts the last independent reserve and the other preserves it. What would justify calling the second course secure over a succession of disturbances?</p>

<p id="section-437-p2" class="bodytext">Consider a finite game in which the defender observes the current state in full. Let C contain the states that satisfy the safety condition. At state x the defender chooses an enabled action d within its authority and resources. The environment sees that choice and selects any member of S(x,d), the set of successors the model permits under hostile action and external disturbance.</p>

<p id="section-437-p3" class="bodytext">Each state has at least one enabled action and each enabled action has at least one successor. We represent exhaustion of all practical options by a forced move to a failure state outside C. Starting with K(0) = C, apply the following rule at each round.</p>

<p id="section-437-p4" class="equation">K(n + 1) = {x ∈ C | ∃ enabled d with S(x,d) ⊆ K(n)}.</p>

<p id="section-437-p5" class="bodytext">Read K(1) as the set of safe states from which the defender has a move that keeps every possible successor safe. To enter K(2) a state must admit a move that puts every successor in K(1). The extra round asks what means of defence the first decision leaves in the hands of the next decision maker.</p>

<p id="section-437-p6" class="bodytext">The first round yields a subset of C. Every choice that keeps all successors inside a smaller target also keeps them inside a larger target containing it. By induction the sets decrease under inclusion until two successive rounds agree. Finiteness guarantees that the sequence stabilises in at most as many strict reductions as there are states in C.</p>

<p id="section-437-p7" class="bodytext">Call the resulting fixed point K. At each state in K choose one action that witnesses membership. Every possible successor under that action belongs to K. Induction on the number of moves puts every finite prefix of play inside K and establishes safety throughout execution.</p>

<p id="section-437-p8" class="bodytext">To prove maximality, take a state first removed in round n. For every enabled choice the environment has a successor outside K(n − 1). In round one that successor is already outside C. In later rounds it either falls outside C or belongs to a class removed in an earlier round. By induction the environment has a way to force exit in at most n − 1 further moves. The bound of n moves proves maximality for the stated order of play.</p>

<p id="section-437-p9" class="bodytext">To see the distinction in the smallest useful model, let A denote service with an independent reserve and B service sustained by the final reserve until the next disturbance. In C₀ the service is permanently lost. From A the defender chooses to preserve the reserve or spend it. From B its sole move leads to C₀. Starting with {A, B}, the first round removes B and the second retains {A}. Both moves from A preserve service for one step. The strategy that preserves service indefinitely chooses to stay at A each time.</p>

<p id="section-437-p10" class="bodytext">Imagine reporting the result of that first move to someone responsible for the service. In either state the report reads “service available”. The report leaves open whether the service is already committed to failure. How much of the argument goes through if the defender must rely on the report and its memory of earlier moves?</p>

<p id="section-437-p11" class="bodytext">Now suppose the defender sees only an observation determined by the current state and remembers every observation and action of its own. The state description includes all the memory relevant to transitions and safety. The defender starts with the set of states consistent with its initial evidence. Its first choice must be enabled and authorised in every state in that set.</p>

<p id="section-437-p12" class="bodytext">To update the set, take the union of the possible successors under the chosen action. For each attainable next observation retain just the successors that produce it. Each resulting set describes what the defender will know on receiving that observation.</p>

<p id="section-437-p13" class="bodytext">Start the calculation with the collection of all subsets of C that contain at least one state. Retain a set if at least one common choice sends every attainable next observation to a set in the preceding collection. Repetition yields a fixed point by the same finite argument. Under these assumptions membership of the initial set in that fixed point is equivalent to the existence of a <a href="https://arxiv.org/pdf/0706.2619" title="Chatterjee, Doyen, Henzinger &amp; Raskin (2007) · Algorithms for Omega-Regular Games with Imperfect Information">strategy that guarantees safety</a>.</p>

<p id="section-437-p14" class="bodytext">The prospect of a service held indefinitely in isolation illustrates the distance from safety to completion. To establish eventual completion we need an argument for progress under stated assumptions about scheduling and resources. For a time bound the model must settle whether it admits infinitely many steps in finite time. To interpret a promise of bounded recovery we also need the events that start and stop its clock.</p>

<p id="section-437-p15" class="bodytext"><a href="https://groups.csail.mit.edu/tds/papers/Lynch/jacm85.pdf#page=1" title="Fischer, Lynch &amp; Paterson (1985) · Impossibility of Distributed Consensus with One Faulty Process">Fischer, Lynch and Paterson</a> established a limit on the progress one is entitled to expect from coordination. Consider a deterministic protocol in their fully asynchronous model that guarantees agreement on any decisions reached and admits each of the two decision values in some execution. Even with at most one process crash there is an admissible execution in which a decision stays pending indefinitely. The same protocol admits executions in which the participants reach agreement. Every service that depends on timely agreement owes its users an account of the stronger timing assumptions it relies on or the alternative outcome it accepts during a loss of coordination.</p>

<p id="section-437-p16" class="bodytext">I would judge an intervention in part by how it changes the range of future circumstances in which essential obligations are jointly attainable. Spending a reserve narrows the choices at the next decision. Entrusting information or powers to another party also changes the choices left to the institution. The time the intervention secures for that decision belongs on the other side of the account.</p>

<h3 id="s21" class="section">21   The boundary of knowledge</h3>

<p id="s21-p1" class="bodytext">The <a href="https://www.bl.uk/files/v5dwkion/production/99206a2d1e9f07b35712b78f7d75fbb09560c08d.pdf/british-library-cyber-incident-review-8-march-2024.pdf" title="British Library (8 March 2024) · Cyber incident review, pp. 2–3 and 8–10">British Library’s account</a> of secure copies awaiting usable infrastructure points to a limit of the calculation. The model that represents recovery solely by the existence of a copy has already decided the question that experience at the Library brings into dispute.</p>

<p id="s21-p2" class="bodytext">The Library also identified a reason to reopen the model of disclosure. Older applications depended on <a href="https://www.bl.uk/files/v5dwkion/production/99206a2d1e9f07b35712b78f7d75fbb09560c08d.pdf/british-library-cyber-incident-review-8-march-2024.pdf" title="British Library (8 March 2024) · Cyber incident review, pp. 2–3 and 8–10">manual transfers</a> that increased the number of copies of personal data held across the network. Each copy represented a place an investigator tracing the consequences of the attack had reason to examine.</p>

<p id="s21-p3" class="bodytext">The calculation takes for granted that the actual course of events belongs to the histories the model admits. Suppose a custodian tracing a correction discovers that another office has been receiving copies through a channel outside the model. Which earlier conclusions still stand?</p>

<p id="s21-p4" class="bodytext">Revising the probabilities assigned to familiar routes redistributes confidence inside the old model. The discovery of a new route changes the space over which the argument ran. The investigator must reopen the claim that every route passes through a given control and establish who received the copies. Two protections previously judged independent now warrant a fresh inquiry into shared dependencies.</p>

<p id="s21-p5" class="bodytext">Inquiry sometimes reveals an interest in need of protection against a form of harm the institution had overlooked. In that case the discovery changes the question to be answered as well as the histories over which to answer it.</p>

<p id="s21-p6" class="bodytext">Institutions have reason to preserve sources of disagreement with their own account. Independent records of outcomes let people test that account against their experience. Differences in the behaviour of competing implementations expose differences of interpretation. Each incident report gains force if the institution empowers someone to reopen a settled decision on the strength of the evidence it contains. Each arrangement helps investigators recognise distinctions beyond the reach of their original instruments.</p>

<p id="s21-p7" class="bodytext">The new route leaves intact a well-supported account of one observed transfer and reopens the claim that the inquiry counted every transfer. Future investigators need the earlier conclusion within its original scope. They also need the grounds for revision to distinguish what justified action at the time from what the later evidence establishes.</p>

<p id="s21-p8" class="bodytext">The ambition to discover every vulnerability sets a direction for inquiry. The person seeking a correction already has a claim on the institution during the years that inquiry takes. The design of the service must protect that claim even as fundamental errors in the institution’s account come to light.</p>

<h3 id="section-463" class="section">From a record to a strategy</h3>

<p id="section-463-p1" class="bodytext">Return to the institution that relied on a disputed security finding. Knowing the identity of the recipient settles a question that the original finding and its correction leave open. To act on that knowledge the custodian needs authority to issue a notice and a route by which it will reach someone empowered to reconsider the decision.</p>

<p id="section-463-p2" class="bodytext">Suppose the custodian knows every office that received the record and has present authority to notify each of them. Each office is able to identify its own decisions. The custodian knows enough to start a review even if the identities of the people affected stay with the offices responsible. The value of that arrangement depends on whether each office retains the means to act by the next deadline.</p>

<p id="section-463-p3" class="bodytext">Recall the release in Part II. Evidence that an officer retrieved a certificate settled one question. Establishing reliance took a different record. Here the first record identifies a possible recipient of a correction and the second identifies a decision for review.</p>

<p id="section-463-p4" class="bodytext">To test timeliness, follow each admissible history to its deadline. To test confidentiality, compare what the observer learns from notices across histories that agree on public information and differ in a protected fact. The same strategy must pass both tests. Any notice that secures time for review by disclosing the very fact under appeal defeats the undertaking to the person who sought the correction.</p>

<p id="section-463-p5" class="bodytext">Follow the notice to the office that received it. The custodian has discharged one duty in sending it. The opportunity to secure a different outcome depends on the authority that office retains over the decision. The inquiry into the design of autonomous defence must extend to that final opportunity.</p>

<h3 id="s22" class="section">22   Research programme</h3>

<p id="s22-p1" class="bodytext">Under what conditions does a system retain a strategy for meeting its obligations as it changes? Formal methods and control theory help us specify what the defender needs to know in time to act within delegated powers. Distributed systems research and institutional design help us establish which conditions hold in practice. I propose three studies to separate the contributions of better judgement and better conditions for its exercise.</p>

<p id="s22-p2" class="bodytext">In the first study I would fix the obligation attached to a transfer and enumerate the permitted histories in a finite model. Revocation would occur at different points relative to approval and release. I would vary the delay in observing those events independently of interruptions to service. In selected trials an opponent would choose the timing within declared bounds.</p>

<p id="s22-p3" class="bodytext">One rule would settle the matter at approval. Another would take account of the age of the evidence at release. To isolate the value of ordering, I would then order the decision and the commitment to distribute as a single event relative to revocation. The final comparison would introduce an independently authorised alternative. The evaluator would receive a record of the underlying order separate from the record available to the defender.</p>

<p id="s22-p4" class="bodytext">The primary result for each design would be the set of initial information states from which one admissible strategy succeeds for every permitted continuation. Direct comparisons would hold the obligation fixed. For a design that changes what counts as performance I would publish the result under both the original and the revised terms.</p>

<p id="s22-p5" class="bodytext">The account of prohibited effects would stand apart from the account of missed deadlines. Each justified deferral calls for evidence of the authority to defer. Where the evidence leaves the outcome open to inquiry I would preserve that classification. Costs imposed on other parties warrant a separate account.</p>

<p id="s22-p6" class="bodytext">The second study asks how long a displaced argument continues to govern action. I would trace each altered premise to the conclusions that depended on it and hold the review of new work constant. The change under study is whether the institution also traces work it has already authorised.</p>

<p id="s22-p7" class="bodytext">The elapsed time to identify the decisions at issue differs from the time to restore grounds for relying on them. I would measure both and record the proportion of pending effects still within reach of intervention at review. Independent reconstruction would test those classifications against the decisions that escaped review and the legitimate work interrupted in error.</p>

<p id="s22-p8" class="bodytext">The third study asks how much an additional defender contributes to a service that several institutions need at once. I would vary the models independently of the evidence they receive and the rules they apply. Changes to the infrastructure would reveal how the joint distribution of failures responds to correlated demand and simultaneous loss of shared services. The trials would extend to loss of the very means of recovery. The aim is to identify the circumstances in which apparent independence improves the outcome and estimate the size of that gain.</p>

<p id="s22-p9" class="bodytext">Each study admits a comparison under a fixed budget. How much does stronger reasoning contribute relative to an observation that distinguishes the states relevant to a decision? How does the gain from deciding earlier depend on the authority conferred? Which investments substitute for one another and which yield their greatest value in combination with an independent reserve?</p>

<p id="s22-p10" class="bodytext">The value of an advance in intelligence depends on which constraint binds in the setting to which that intelligence is applied.</p>

<p id="s22-p11" class="bodytext">The studies ask how much a change in design contributes to the fulfilment of an obligation. The choice of obligation belongs to the people who confer authority and to those entitled to question its exercise. I would put the following principles in their hands as a basis for that inquiry.</p>

<h3 id="principles" class="section">Principles of security</h3>

<p id="principles-p1" class="bodytext">Each of the fifteen principles identifies a responsibility that an independent party has grounds to examine throughout the operation of a system.</p>

<h3 id="section-483" class="section">The terms of protection</h3>

<p id="principle-1" class="principle"><strong>1   Purpose</strong>   Identify the interests of the people entitled to protection and the essential functions they depend on throughout the term of the obligation.</p>

<p id="principle-2" class="principle"><strong>2   Opposition</strong>   Establish which choices others are free to make in light of their observations and which premises those choices put at risk.</p>

<p id="principle-3" class="principle"><strong>3   Continuous examination</strong>   Assign responsibility for continuing inquiry through retirement and for as long as earlier decisions still have effects.</p>

<h3 id="section-487" class="section">The grounds for trust</h3>

<p id="principle-4" class="principle"><strong>4   Explicit claims</strong>   State the scope of the property and connect each premise to the evidence that justifies its use in the present setting.</p>

<p id="principle-5" class="principle"><strong>5   Verifiability</strong>   Design consequential operations and their means of modification to admit independent examination at a cost sustainable over time.</p>

<p id="principle-6" class="principle"><strong>6   Adequacy of evidence</strong>   Establish which distinctions a decision depends on and whether the available observations settle them in time.</p>

<h3 id="section-491" class="section">The continuity of obligations</h3>

<p id="principle-7" class="principle"><strong>7   Composition</strong>   Trace the assumptions that components exchange across institutions and successive versions to establish the collective effect of permitted local actions.</p>

<p id="principle-8" class="principle"><strong>8   Temporal validity</strong>   Specify the event at which authority must hold and trace each change of premise to the pending decisions still relying on it.</p>

<p id="principle-9" class="principle"><strong>9   Controlled change</strong>   Establish who has power to amend obligations and how the implementation preserves continuing duties through interruption and return.</p>

<h3 id="section-495" class="section">The limits of action</h3>

<p id="principle-10" class="principle"><strong>10   Bounded authority</strong>   Separate freedom to investigate and propose from power over execution and from authority to amend the rule or certify its fulfilment.</p>

<p id="principle-11" class="principle"><strong>11   Irreversibility</strong>   Set the standard of evidence at the last effective opportunity to intervene in light of the consequences that later repair will leave in place.</p>

<p id="principle-12" class="principle"><strong>12   Viability</strong>   Preserve an authorised course of action for the circumstances the system undertakes to withstand under actual limits on information and resources.</p>

<h3 id="section-499" class="section">The institutions of security</h3>

<p id="principle-13" class="principle"><strong>13   Diversity</strong>   Establish the independence of protection and recovery against specified causes of failure under conditions of simultaneous demand on shared resources.</p>

<p id="principle-14" class="principle"><strong>14   Collective provision</strong>   Fund the upkeep of shared evidence separately from local integration and secure reserve capacity through changes of ownership and technology.</p>

<p id="principle-15" class="principle"><strong>15   Legitimate control</strong>   Preserve effective means of challenging decisions and obtaining redress through procedures empowered to withdraw authority and revise rules.</p>

<p id="section-499-p1" class="bodytext">For the custodian of a corrected finding the principles converge on a duty to preserve a route to every decision that still depends on the error. The earlier the institution delegates action to an agent, the more of that route the agent itself will choose.</p>

<h3 id="continuity" class="section">The continuity of responsibility</h3>

<p id="continuity-p1" class="bodytext">Software places in human hands the power to decide once and have the decision take effect many times. Artificial intelligence adds the power to prescribe an objective and entrust the choice of future actions to a system that learns from experience. These capacities lengthen the interval over which an act of judgement has consequences.</p>

<p id="continuity-p2" class="bodytext">Return to Washington at noon on 14 December 2020. The official attesting to disconnection was answering a question about the state of a network. The <a href="https://github.com/cisagov/cyber.dhs.gov/blob/master/pages/ed-21-01.md" title="CISA (13 December 2020) · Emergency Directive 21-01, required actions 1, 2 and 5">directive</a> also reserved to CISA the decision to authorise rebuilding and reinstallation. In <a href="https://github.com/cisagov/cyber.dhs.gov/blob/master/pages/ed-21-01-supplemental-guidance.md" title="CISA · Supplemental guidance to ED 21-01, conditions for reconnection">subsequent guidance</a> CISA distinguished the systems that had to stay disconnected from the versions eligible for reconnection under stated conditions.</p>

<p id="continuity-p3" class="bodytext">The order to disconnect made the later decision possible on different terms. Investigators had time to distinguish the systems at risk. For agencies equipped to preserve evidence immediately, the sequence prescribed at the outset protected part of the very knowledge on which the decision to reconnect would depend.</p>

<p id="continuity-p4" class="bodytext">Institutions pass on the software through which earlier decisions take effect and the records that make those decisions intelligible. Their successors also inherit the instruments of control. Some decisions bind the successor to perform a service. Others have set in motion actions the successor is now obliged to prevent. For effects already beyond recall the obligation takes the form of an account of what occurred and a remedy proportionate to the harm.</p>

<p id="continuity-p5" class="bodytext">If we entrust both decisions to an intelligent system, its first act of protection will help determine what anyone knows at the time of the second. Its choice of what to preserve will shape the account a successor receives. Its choice of what to interrupt will shape the means that successor has to act.</p>

<p id="continuity-p6" class="bodytext">For the reader at the British Library the test of preservation came on the day a work was needed. For the officer in Washington the test of an earlier delegation came on the day it had to end. The engineers who design an autonomous defender today are deciding how much freedom their successors will have on such a day.</p>

<p id="continuity-p7" class="bodytext">The lasting obligation of those who delegate power is to preserve the means of governing its effects.</p>

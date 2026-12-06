# IS595 Presentation Script

**A Decision Support System for Business Continuity and Critical Service Recovery Prioritization**  
Presenter: Gharam Bati Alshahrani · Supervisor: Dr. Hussein Ali Hazazi

Deck: `Masar-IS595-Presentation.pptx` (25 slides). The same wording is stored in each slide's speaker notes.

## Timing overview

| # | Slide | Time | Words |
|---|---|---|---|
| 1 | Title | 0:30 | 73 |
| 2 | Outline | 0:30 | 85 |
| 3 | Why recovery priorities matter | 1:00 | 118 |
| 4 | Key concepts: BIA, MTPD and RTO | 1:15 | 111 |
| 5 | The problem: from assessments to priorities | 1:15 | 113 |
| 6 | Scope and significance for Information Systems | 1:00 | 112 |
| 7 | Objectives | 1:00 | 84 |
| 8 | Literature review: scope and approach | 0:45 | 79 |
| 9 | What standards and guidance say | 1:15 | 131 |
| 10 | Impact assessment over time | 1:15 | 115 |
| 11 | Prioritization, dependencies, and decision support | 1:15 | 126 |
| 12 | Comparison and research gap | 1:15 | 114 |
| 13 | TDRP: Time-Dependent Recovery Prioritization | 1:15 | 99 |
| 14 | TDRP rules in action (illustrative) | 1:30 | 150 |
| 15 | Service-first criticality for dependencies | 1:00 | 120 |
| 16 | Masar: roles and data flow | 1:00 | 99 |
| 17 | Where the data come from | 1:15 | 154 |
| 18 | Anticipated interface: the dashboard | 1:00 | 91 |
| 19 | Anticipated interface: the risk matrix | 0:45 | 72 |
| 20 | Anticipated applications | 0:45 | 101 |
| 21 | Evaluation plan | 1:30 | 145 |
| 22 | Discussion: benefits and design decisions | 1:15 | 153 |
| 23 | Limitations and assumptions | 0:45 | 128 |
| 24 | Conclusion and next stage | 1:00 | 105 |
| 25 | Questions | Q&A | 53 |

The script is 2,731 words, about 21 minutes at roughly 130 words per minute. Pauses, slide changes and gestures bring it to the planned 25 minutes, leaving about 5 minutes for questions in a 30-minute slot.

## Delivery notes

- Example numbers on slides 3, 14 and 18–20 are illustrative; say so when you present them.
- The shared-system rule (slide 15) is a cautious default to be tested, not a requirement of the frameworks.
- If you run short on time, shorten slides 8, 11 and 20 first.

---

## Slide 1: Title

*Time: 0:30*

> Hello everyone, and thank you, Dr. Hazazi and the committee, for being here.

> My name is Gharam Alshahrani, and today I will present my IS595 research seminar: a decision support system for business continuity and critical service recovery prioritization.

> Over the next twenty-five minutes I will take you from the problem, through what the literature says, to the method I propose, called TDRP, and the system that implements it, which I call Masar.

---

## Slide 2: Outline

*Time: 0:30*

> The talk has four parts, and it follows the structure of the IS595 report.

> First, the problem and the objectives. Second, what the literature says and where the gap is. Third, the proposal itself: the TDRP methodology and the Masar system, including its data and screens. And fourth, how I plan to evaluate it, what I make of it, and the conclusion.

> I will keep the first three parts moving so that we have time for the proposal and for your questions at the end.

---

## Slide 3: Why recovery priorities matter

*Time: 1:00*

> Let me start with why this matters. Organizations are expected to keep delivering their essential services even when something disrupts them.

> But how serious a disruption is depends on two things: how important the affected service is, and how long it stays unavailable. A disruption that can be absorbed in the first hour may become unacceptable after a day, once its effects on service users, finances, regulations, and reputation start to accumulate.

> That is the staircase on the right. It is a conceptual illustration, not real data. Because impact grows with time, organizations need to decide in advance which services to recover first, and they need to be able to defend that decision before any disruption takes place.

---

## Slide 4: Key concepts: BIA, MTPD and RTO

*Time: 1:15*

> Three concepts will appear throughout the talk.

> Business impact analysis, or BIA, is the study of what an interruption does to services over time. It establishes how important services are relative to one another and feeds recovery planning.

> The maximum tolerable period of disruption, MTPD, is the point after which the consequences become unacceptable. The recovery time objective, RTO, is the target time to resume the service. The timeline at the bottom shows how they relate: the RTO sits before the MTPD boundary, so recovery is completed while the impact is still tolerable.

> Two related parameters, RPO and MBCO, answer different questions, so I do not combine them with these two.

---

## Slide 5: The problem: from assessments to priorities

*Time: 1:15*

> So what is the problem? National guidance, such as the Saudi National Framework and the Digital Government Authority guidance, names BIA, recovery requirements, and dependencies as important components.

> But it does not lay down one mandatory procedure for turning successive impact assessments into an MTPD, an RTO, and recovery priorities. And the thresholds and intervals of one organization cannot simply be assumed to suit another.

> So the research problem is the need for a method with four qualities: it is clear and reproducible; it is configurable by each organization; its results are traceable to the assessments behind them; and it distinguishes the priority of a service from the importance of a supporting dependency.

---

## Slide 6: Scope and significance for Information Systems

*Time: 1:00*

> The scope is deliberately bounded. The project covers the service-level assessment and prioritization process, the rules that derive criticality, MTPD, and RTO, the association of supporting dependencies, and a dashboard that presents the results.

> What it does not do is just as important. It does not simulate incidents, it does not recommend recovery procedures or schedule restoration, it does not replace a complete business continuity management system, and at this stage it does not collect data automatically from other systems.

> For Information Systems, the problem is about turning organizational assessments into consistent, explainable decision-support outputs. That fits design science research, which builds and evaluates an artifact that addresses an identified organizational problem.

---

## Slide 7: Objectives

*Time: 1:00*

> The project has five objectives.

> One: derive service criticality, MTPD, and RTO from time-dependent impact assessments through configurable rules. Two: establish relative recovery priorities from criticality and recovery time requirements.

> Three: associate services with their supporting dependencies and assign dependency criticality by a documented rule. Four: implement the methodology in Masar, with an operational dashboard. And five: evaluate correctness, consistency, and traceability.

> The first three are the methodology, TDRP, which is the main research contribution. The last two are about Masar and its evaluation.

---

## Slide 8: Literature review: scope and approach

*Time: 0:45*

> The literature review moves from the general to the specific, through five themes: continuity management and guidance; business impact analysis and recovery requirements; criticality and prioritization; dependency modeling; and decision support systems and comparable applications. It ends with a synthesis that positions the contribution.

> It is a focused thematic synthesis, not an exhaustive systematic review. It draws on research articles, government guidance, public descriptions of standards, and product documentation, and I keep findings, guidance, and advertised capabilities clearly separate.

---

## Slide 9: What standards and guidance say

*Time: 1:15*

> Starting with the standards and guidance. ISO 22301 sets requirements for a continuity management system, ISO 22313 gives guidance on applying it, and ISO/TS 22317 covers business impact analysis and explicitly allows different BIA processes.

> NIST SP 800-34 is more operational. It separates the maximum tolerable downtime from the RTO and notes that the RTO should normally be shorter, because resuming a business process may need work after technical restoration.

> The Saudi National Framework and the DGA guidance are service-oriented. They allow interviews, workshops, and questionnaires, assess impact over time, and offer example recovery classes, which are illustrations and not mandatory cutoffs.

> The shared conclusion at the bottom is narrow but important: the guidance supports organization-specific BIA, while the detailed computation inside a decision support system still needs its own specification.

---

## Slide 10: Impact assessment over time

*Time: 1:15*

> On the left is the BIA sequence that the national framework describes: from impact criteria and essential services, through impact over time and recovery needs, to dependencies, validation, and approval. It is iterative, because material changes trigger reassessment.

> Three points matter for this project. First, impact is assessed at successive periods rather than as one timeless score. Second, the periods and the rule for combining several impact dimensions must be declared and visible; a system should never hide the rule behind an unexplained total. And third, these results are organizational judgments, so service owners validate them and managers approve them.

> That governance point is why Masar includes an approval step, as you will see later.

---

## Slide 11: Prioritization, dependencies, and decision support

*Time: 1:15*

> Three further themes. On prioritization, criticality should follow approved impact evidence, not technical size or visibility. A relative priority is useful for planning, but it is not a recovery schedule; research on restoration scheduling shows how much more information that would need. Rule-based logic has the advantage that it can be inspected and tested.

> On dependencies, services rely on people, systems, facilities, and suppliers, and a shared dependency can affect several services. Rinaldi and colleagues describe how failures propagate, and Raptaki and colleagues discover dependencies from event logs. Masar does not assume such logs exist; it records relationships that users supply and validate.

> On decision support, research prototypes mine continuity data, estimate recovery effort, or analyze impact propagation, while commercial platforms provide workflow, dashboards, and plans.

---

## Slide 12: Comparison and research gap

*Time: 1:15*

> This table compares the main approaches. Commercial platforms set the functional expectations, but their calculation details are not public. A mining-based system discovers patterns, and a process-mining approach discovers dependencies from logs. Business continuity testing points estimate recovery effort. Each is valuable, and none of them is trying to do what TDRP does.

> That gives us the gap, in the box at the bottom. What remains less explicit is the transparent rule path from successive impact assessments to MTPD, RTO, relative priority, and dependency criticality.

> TDRP addresses that gap, and only that gap. It is intentionally narrower than an enterprise continuity system: Masar is the delivery mechanism, and TDRP is the method being studied.

---

## Slide 13: TDRP: Time-Dependent Recovery Prioritization

*Time: 1:15*

> Here is the proposal. TDRP is a configurable rule-based methodology with five stages.

> One, the organization configures its impact criteria, time intervals, and thresholds. Two, service owners record time-dependent impact assessments across successive periods. Three, declared rules derive each service's criticality, MTPD, and RTO. Four, services are ordered into relative priorities by criticality and recovery urgency. And five, the results are shown together with the evidence and the rules that produced them.

> The band at the bottom states the boundary. The method supports professional judgment. It does not execute recovery actions and it does not produce a restoration schedule.

---

## Slide 14: TDRP rules in action (illustrative)

*Time: 1:30*

> Let me make the rules concrete with an illustration. These values come from the sample data in the Masar mock-up; they are not real, and the thresholds are organizational settings.

> The chart shows impact levels over five assessment periods for two services, on a scale from one, very low, to five, very high. The dashed line is the organization's threshold for unacceptable impact, here level four, High.

> Digital identity verification reaches the threshold in the first period, so its MTPD is four hours. Document management first reaches it after one day, so its MTPD is twenty-four hours.

> Then the RTO comes from an approved mapping that places the recovery target before the MTPD: one hour for identity verification, eight hours for document management. Criticality and priority follow from declared rules, and ties stay visible instead of being forced.

> Every step is a visible rule, so any result can be checked.

---

## Slide 15: Service-first criticality for dependencies

*Time: 1:00*

> The second half of the methodology concerns supporting technical systems. The principle is service first: a system matters because of the services it enables, so it inherits criticality from them.

> In this example, the identity database and the payment gateway each support one critical service, so they are critical. The document store supports a high-criticality service, so it is high.

> The network infrastructure is shared by all three services. The proposed rule gives a shared system the highest criticality among the services it supports, so here it is critical.

> I want to be clear that this is a cautious default proposed for examination. It is not a requirement of the reference frameworks, and my evaluation will test it with practitioners.

---

## Slide 16: Masar: roles and data flow

*Time: 1:00*

> Masar is the web-based decision support system that puts TDRP into practice. It is organized around five roles.

> An administrator maintains the settings: impact criteria, assessment periods, thresholds, and recovery rules. Service owners record impact assessments and the technical systems that support their services. Continuity managers review and approve those assessments. Masar then applies the declared rules and derives criticality, MTPD, RTO, and priority. Finally, decision makers consult the dashboard.

> Because the settings are data and not code, the same system can serve organizations with different criteria. And every result is shown with the rule path that produced it.

---

## Slide 17: Where the data come from

*Time: 1:15*

> A supervisor's question was how the system will obtain its data, so this slide answers it directly. All operational data come from the organization that uses Masar, and authorized users enter them. At this stage, the system does not collect data automatically from other systems.

> The table shows four categories. The settings come from the organization's approved risk and BIA criteria. The business services come from its service catalogue or BIA register. The impact assessments come from BIA workshops, interviews, or questionnaires with service owners, which is exactly how the national guidance says to collect them. And the technical systems and their links to services come from the application inventory and the technical teams.

> Three controls protect data quality: only approved assessments are used; an incomplete assessment is shown as incomplete and never replaced by a default; and every result keeps a link to the assessments and settings in force when it was derived.

---

## Slide 18: Anticipated interface: the dashboard

*Time: 1:00*

> This is the anticipated operational dashboard, shown as a mock-up with sample data.

> At the top, summary cards show how many services are assessed, how they fall across the criticality classes, and how many assessments are waiting for approval. The central table lists services in recovery-priority order, with criticality, MTPD, RTO, and the number of supporting technical systems. It can be filtered by organizational unit or criticality.

> The design goal is that a decision maker sees the outputs together with their context, without having to open the rules to understand them.

---

## Slide 19: Anticipated interface: the risk matrix

*Time: 0:45*

> Service owners rate impact against a risk matrix like this one.

> The matrix defines impact categories, such as service delivery, financial, legal and regulatory, and reputation, and describes what each of five levels means in each category. The organization defines these descriptions, and the thresholds and recovery mappings, in the system settings.

> Results that cannot be determined yet, for example because an assessment is incomplete, are shown as such, not filled in.

---

## Slide 20: Anticipated applications

*Time: 0:45*

> Masar is expected to support four activities, in the order an organization would normally use it: preparing impact assessments, understanding technical systems, supporting decisions during a disruption, and reviewing and reporting.

> The scenario at the bottom shows them together. With identity verification, electronic payment, and document management, Masar lists identity verification first, because its impact becomes unacceptable within four hours. When a disruption hits the shared network, the continuity manager sees that this system inherits the highest criticality among the three.

> Masar is meant to complement the platforms organizations already use, by adding an explicit and inspectable way to derive priorities.

---

## Slide 21: Evaluation plan

*Time: 1:30*

> The second supervisor question was what data will be used to evaluate the system. The evaluation should not depend on confidential data about a real organization's continuity weaknesses, so I plan three kinds of data.

> First, constructed test cases. Each has assessments and settings together with the expected criticality, MTPD, RTO, and priority, worked out independently before Masar runs. They cover thresholds that are exactly reached or never reached, incomplete assessments, equal priorities, shared systems, and settings changes.

> Second, a scenario dataset: a fictional organization with a few services and systems, with settings modeled on the illustrative examples in national guidance. It is not real organizational data.

> Third, input from people: practitioners review the rules and the scenario outputs, and intended users carry out typical tasks. Participation is voluntary.

> The table links these to five aspects: correctness, consistency, traceability, appropriateness of the rules, and usability.

---

## Slide 22: Discussion: benefits and design decisions

*Time: 1:15*

> Now the discussion. Four benefits are anticipated. The same rules applied to every service should give consistent priorities that can be examined, not just trusted. A shared view of services, priorities, and systems lets managers, owners, and decision makers work from the same information. Configurable settings suit organizations with different criteria. And linking systems to the criticality of their services helps technical teams see why a system matters to the business.

> Four design decisions shape the proposal, each with a reason and a cost. Service first, at the cost that a system supporting no assessed service has no criticality. The highest criticality for shared systems, which is cautious and may overstate urgency, so it will be tested. Configurable settings, whose quality Masar can make visible but cannot judge. And human responsibility: managers approve assessments, and the system does not recommend recovery actions.

> The contribution is one of method and transparency, not of coverage.

---

## Slide 23: Limitations and assumptions

*Time: 0:45*

> I want to be honest about the limits. Results depend on the quality of assessments and settings. Impact ratings are judgments that different owners may make differently, and because impact is assessed at discrete time points, the MTPD is an estimate.

> The priority list is decision support, not a recovery schedule. A missing link between a service and a system leads to that system being underestimated. Continuity assessments are sensitive, so the system will need role-based access. And using Masar does not by itself show conformity to a standard.

> The proposal assumes the organization carries out, or is willing to carry out, a BIA and can define approved impact criteria. Its usefulness in real incidents has not yet been tested; that is what the next stage is for.

---

## Slide 24: Conclusion and next stage

*Time: 1:00*

> To conclude. Organizations must decide which services to recover first, and they need to justify that decision with evidence. This project proposes TDRP, an explicit, configurable rule path from time-dependent impact assessments to criticality, MTPD, RTO, and relative priority, together with a service-first rule for supporting systems.

> Masar is the delivery mechanism, with explainable results, while people remain responsible for recovery decisions.

> The next stage, IS597, is to build the Masar prototype with its dashboard, risk matrix, and settings, test it on the constructed cases, have practitioners review the rules and scenario results, and observe representative users completing typical tasks.

> Thank you for your attention.

---

## Slide 25: Questions

*Time: Q&A*

> Thank you. I would be happy to take your questions.

> Backup points if asked: the shared-system rule is a cautious default, proposed for testing and not required by the frameworks; the scenario data are fictional, because real continuity data are confidential; and Masar does not recommend recovery actions or build a restoration schedule.

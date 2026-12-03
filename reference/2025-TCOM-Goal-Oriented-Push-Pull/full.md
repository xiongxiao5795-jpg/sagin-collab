# Integrated Push-and-Pull Update Model for Goal-Oriented Effective Communication

Pouya Agheli , Member, IEEE, Nikolaos Pappas , Senior Member, IEEE, Petar Popovski , Fellow, IEEE, and Marios Kountouris , Fellow, IEEE

Abstract—This paper studies decision-making for goal-oriented effective communication. We consider an end-to-end status update system where a sensing agent (SA) observes a source, generates and transmits updates to an actuation agent (AA), while the AA takes actions to accomplish a goal at the endpoint. We integrate the push- and pull-based update communication models to obtain a push-and-pull model, which allows the transmission controller at the SA to decide whether to push an update to the AA and the query controller at the AA to pull updates by initiating queries at specific time instants. To gauge effectiveness, we utilize a grade of effectiveness (GoE) metric incorporating the updates’ freshness, usefulness, and the timeliness of actions as qualitative attributes. We then derive effect-aware policies to maximize the expected discounted sum of the updates’ effectiveness subject to induced costs. The effectaware policy at the SA considers the potential effectiveness of communicated updates at the endpoint, while at the AA, it accounts for the probabilistic evolution of the source and importance of the generated updates. Our results show the proposed push-and-pull model outperforms models solely based on push- or pull-based updates both in terms of efficiency and effectiveness. Additionally, using effect-aware policies at both agents enhances effectiveness compared to periodic and/or probabilistic, effect-agnostic policies at either or both agents.

Index Terms—Goal-oriented effective communication, status update systems, push-and-pull model, decision-making.

Received 18 July 2024; revised 15 January 2025 and 27 May 2025; accepted 25 June 2025. Date of publication 8 July 2025; date of current version 14 November 2025. This work has been supported in part by the European Research Council (ERC) under the European Union’s Horizon 2020 research and innovation programme (Grant agreement No. 101003431), the Velux Foundation, Denmark, through the Villum Investigator Grant WATER, nr. 37793, the Swedish Research Council (VR), ELLIIT, and the SNS JU projects under the EU’s Horizon program Grant Agreement No 101139232(6G-GOALS), No. 101096526 (ETHER), and No. 101192080 (6G-LEADER), and the European Union’s Horizon Europe Research and Innovation Programme under the Marie Skłodowska-Curie Grant Projects SOVEREIGN under Agreement 101131481and ELIXIRION under Grant 101120135. An earlier version of this paper was presented in part at the IEEE International Conference on Communications, 2024 [1]. The associate editor coordinating the review of this article and approving it for publication was L. Dai. (Corresponding author: Pouya Agheli.)

## I. INTRODUCTION

tion/monitoring agents has caused a shift in focus from extreme to sustainable performance. Emerging networks aim to enhance effectiveness within the system while substantially improving resource utilization, energy consumption, and computational efficiency. The key is to strive for a minimalist design, frugal in resources, which can scale effectively rather than causing network over-provisioning. This design philosophy has crystallized into the goal-oriented and/or semantic communication paradigm, holding the potential to enhance the efficiency of diverse network processes through a parsimonious use of communication and computation resources [2], [3]. From an effectiveness perspective, a message is generated and conveyed by a sender if it has the potential to have the desirable effect or the right impact at the destination, e.g., executing a critical action, for accomplishing a specific goal. This promotes system scalability and efficient resource usage by avoiding the acquisition, processing, and transportation of information that turns out to be ineffective, irrelevant, or useless.

Messages, e.g., in the form of status update packets, are communicated over existing networked intelligent systems mostly using a push-based communication model. Therein, packets arriving at the source are sent to the destination based on decisions made by the source, regardless of whether the endpoint has requested or plans to utilize these updates to accomplish a goal. In contrast, in a pull-based model, the endpoint decides to trigger and request packet transmissions from the source and controls the time and the type of generated updates [4], [5], [6], [7], [8], [9], [10]. Nevertheless, this model does not consider the availability of the source to generate updates or the usefulness of those updates. To overcome these limitations, we propose an integrated push-and-pull model that involves both agents/sides in the decision-making process, thereby combining push- and pull-based paradigms in a way that mitigates their drawbacks. In either model, decisions at the source or endpoint could influence the effectiveness of communicated updates. Therefore, we can categorize decision policies into effect-aware and effect-agnostic. Under an effect-aware policy, the source adapts its decisions by taking into account the effects of its communicated packets at the endpoint. Likewise, the endpoint initiates queries based on the evolution of the source and the expected importance of the pulled updates. Under the effect-agnostic policy, however, decisions are made regardless of their consequent effect on the performance.

We illustrate the motivation behind the integrated pushand-pull model under effect-aware policies with a real-world example: Consider an autonomous mobile robot (AMR) platform, such as Amazon’s Proteus. In addition to communicating with a central control system, robotic agents might engage in peer-to-peer interactions to support dynamic obstacle detection, collision avoidance, and cooperative task execution. In this context, timely and effective information exchange becomes critical, particularly in dense environments, such as warehouses. Each robot may serve as a sensing agent, an actuation agent, or both, depending on its current state, assigned tasks, and proximity to other robots. A purely pushbased communication model risks overwhelming actuation agents with irrelevant or redundant data, or miss critical updates amid competing transmissions. Conversely, a purely pull-based model requires actuation agents to query sensing agents for updates, which can delay the detection or response to urgent events, such as unexpected obstacles. The push-andpull model offers a balanced alternative by integrating both strategies. Actuation agents retain the flexibility to pull information as needed, while sensing agents can proactively push updates deemed highly relevant to current goals. With effectaware decision-making, information exchange and robotic actions are prioritized based on contextual relevance and the actuator’s readiness to respond. This fosters efficient multiplexing of shared computational resources, and thus energy, across concurrent tasks of a robot, including sensing, actuation, and communication. Furthermore, by continuously monitoring environmental dynamics, actuation agents can adapt the timing of their queries to align with the evolving urgency and impact of the incoming information.

In this work, we investigate a time-slotted end-to-end status update system in which a sensing agent observes an information source and communicates updates/observations in the form of packets with an actuation agent. The actuation agent then takes action based on the updates successfully received as a means of accomplishing a subscribed goal at the endpoint. We develop an integrated push-and-pull model, which allows both agents to make decisions based on their local policies or objectives. In particular, a transmission controller at the sensing agent decides to either send or drop update packets according to their potential usefulness at the endpoint. On the other side, a query controller at the actuation agent also determines the time instants around which the actuator should perform actions in the form of initiating queries. In that sense, effective updates are those that result in the right impact and action at the endpoint. These queries, however, are not communicated to the sensing agent. Instead, the actuation agent acknowledges effective updates to the sensing agent. With prior knowledge that the effectiveness of updates depends on the actuator’s availability to perform actions, the sensing agent can infer the initiated queries based on those acknowledgments. A time diagram showing processes at both agents is depicted in Fig. 1.

![](images/d706188b787959767f3afb3062f9bbe373ade5826ed73c566b175adcb6f5670f.jpg)  
Fig. 1. A timing diagram of processes involving the sensing and actuation agents, illustrating interactions and update communications leading to actions.

We introduce a metric to measure the effectiveness and significance of updates and derive a class of optimal policies for each agent that make effect-aware decisions to maximize the long-term expected effectiveness of the update packets communicated to achieve the goal, subject to induced costs. These costs may arise from transmitting updates, initiating queries, and the availability of the actuation agent to respond and take action, all of which depend on the communication model. To do so, each agent must first estimate the necessary system parameters to make the right decisions. Our analytical and simulation results show that the integrated push-and-pull model offers higher energy efficiency compared to the pushbased model and better effectiveness performance compared to the pull-based one. Moreover, we observe that utilizing effect-aware policies at both agents significantly improves the system’s effectiveness performance in most cases, with a large gap compared to periodic and probabilistic effect-agnostic policies at either or both agents. Accordingly, we demonstrate that the solution for finding an optimal effect-aware policy at each agent converges to a threshold-based agent decision framework where the agent can make timely decisions based on an individual lookup map in hand and threshold boundaries computed to satisfy the goal.

## A. Related Works

This paper widely broadens prior work on push-based and (query-) pull-based communications by enabling both agents to make decisions in order to maximize the effectiveness of communicated updates in the system. The pull-based communication model has been widely analyzed; see, for example, [4], [5], [6], [7], [8], [9], [10]. In [4], a metric called effective age of information (EAoI), which comprises the effects of queries and the freshness of updates in the form of the age of information (AoI) [11], [12], [13], is introduced. Query AoI (QAoI), which is similar to the EAoI, is utilized in [5], [6], [7], [8], and [9]. Following the same concept as QAoI, on-demand AoI was introduced in [10] and [14]. Probebased (query-based) active fault detection, where actuation or monitoring agents adaptively decide to probe sensing agents to detect probable faults at the endpoint, is studied in [15]. Most prior work has employed a pull-based communication model and focuses on the freshness and timeliness of information. In this work, we consider multiple information attributes and propose a grade of effectiveness metric to measure the effectiveness of updates, which goes beyond existing metrics such as AoI, EAoI, QAoI, on-demand AoI, age of incorrect information (AoII) [16], and value of information (VoI) [17], [18]. In particular, we focus on the freshness of successfully received updates and the timeliness of performed actions as two attributes of interest at the link level and on the usefulness of the updates to achieve the goal at the source level.

This paper extends our prior work [1], which only considers a pull-based model and an effectiveness metric with two attributes: freshness and usefulness. As such, [1] conveys a special form of the decision problem we solve here. In this work, we generalize the problem to a push-and-pull communication model, considering that the sensing and actuation agents individually make decisions and converge to a point where they can transmit updates and initiate queries, respectively, to maximize the effectiveness of updates and achieve the desired impact at the endpoint. Importantly, we assume that the source distribution is unknown to the actuation agent, and the sensing agent does not have perfect knowledge of the goal. Therefore, the agents must estimate the required parameters separately. This approach is substantially different from the one in our previous work and other state-of-the-art techniques.

## B. Contributions

The main contributions can be briefly outlined as follows.

We develop an integrated push-and-pull update communication model, which allows both agents to take decision-making roles in communicating updates and taking appropriate actions to satisfy the goal, following the paradigm of goal-oriented communications. This makes the system more adaptable from an effectiveness viewpoint compared to the conventional push- and pullbased models.

We use a grade of effectiveness metric to capture the timely impact of communicated updates at the endpoint, which relies on the freshness of successfully communicated updates, the timeliness of actions performed, and the usefulness of those updates in fulfilling the goal. Our approach maps multiple information attributes into a unique metric that measures the impact or effect that each status update packet traveling over the network can have.

• We obtain optimal model-based control policies for agents that make effect-aware decisions to maximize the discounted sum of updates’ effectiveness while keeping the induced costs within predefined constraints. To achieve this, we formulate an optimization problem, derive its dual form, and propose an iterative algorithm based on dynamic programming to solve the decision problem separately and independently from each agent’s perspective.

• We demonstrate that the integrated push-and-pull model offers higher energy efficiency than the push-based model and better effectiveness performance compared to the pull-based one. We also show that applying effect-aware policies at both agents results in better performance than in the scenarios where one or both agents utilize effect-agnostic policies. We also broaden our results by deriving model-free decisions using reinforcement learning. Finally, we provide a lookup map presenting the optimal decisions for each agent that applies the effectaware policy based on the given solution. This allows the agent to make decisions on time by merely looking up the map with the obtained threshold-based policy for the goal.

Notations: R, $\mathbb { R } _ { 0 } ^ { + }$ , and N indicate the sets of real, nonnegative real, and natural numbers, respectively. E[·] denotes the expectation operator, |·| depicts the absolute value operator, $\mathbb { 1 } \{ \cdot \}$ is the indicator function, $\mathcal { O } ( \cdot )$ denotes growth rate of a function, and d·e is the ceiling function.

## II. SYSTEM MODEL

We consider an end-to-end communication system in which a sensing agent (SA) sends messages in a time-slotted manner to an actuation agent (AA) as a means of taking effective action at the endpoint and satisfy a subscribed goal. Specifically, the SA observes a source and generates status update packets in each time slot, and a transmission controller decides whether to transmit that observation or not, following a specific policy. We assume that the source has finite-dimensional realizations and that the observation at the n-th, $\forall n \in \mathbb { N } ,$ time slot is assigned a rank of importance $v _ { n }$ from a finite set $\mathcal { V } = \{ \nu _ { i } | i \in \mathcal { T } \}$ , with $\mathcal { T } = \{ 1 , 2 , . . . , | \mathcal { V } | \}$ , based on its significance or usefulness for satisfying the goal, measured or judged at the source level.<sup>1</sup> The elements of V are independent and identically distributed (i.i.d.) with probability $p _ { i } = p _ { \nu } ( \nu _ { i } )$ for the i-th outcome, where $p _ { \nu } ( \cdot )$ denotes a given probability mass function (pmf).<sup>2</sup>

The AA is assisted by a query controller that decides to initiate queries and to pull new updates according to a certain policy. A packet received at the AA has a satisfactory or sufficient impact at the endpoint if that update achieves a minimum effectiveness level, subject to the latest query initiated and the AA’s availability to act on it. An effective update communication is followed by an acknowledgment of effectiveness (E-ACK) signal sent from the AA to the SA to report the effective update communication. We assume all transmissions and E-ACK feedback occur over packet erasure channels (PECs), with $p _ { \epsilon }$ and $p _ { \epsilon } ^ { \prime }$ being the erasure probabilities in the forward communication and the acknowledgment links, respectively. Therefore, an E-ACK may not be received at the SA due to either ineffective update communication or erasure in the acknowledgment (backward) channel. With this interpretation, channel errors lead to a graceful degradation of the proposed scheme. An initiated query does not necessarily need to be shared with the SA. As discussed in Section III-C, the SA can deduce the initiation of a query or the availability of the AA to take action from a successful E-ACK, given prior knowledge that an update can be effective only if it arrives within the period during which the AA is available to act.

In this model, we consider the goal to be subscribed at the endpoint, with the AA fully aware of it. In contrast, the SA does not initially know the goal but learns which updates could be useful to accomplish the goal based on the received E-ACK and the significance of observations. Meanwhile, the AA is not aware of the evolution of the source or the likely importance of observations, attempting to approximate it based on arrival updates. Consequently, the agents might use different criteria to measure the usefulness of the updates and may need to adjust their criteria or valuation frameworks to account for possible goal changes over time. Finally, we assume that update acquisition, potential communication, and waiting time for receiving an E-ACK occur within one slot.

## A. Communication Model

The following three strategies can be employed for effective communication of status updates.

1) Push-Based: Under this model, the SA pushes its updates to the AA, taken for instance based on the source evolution, without considering whether the AA has requested them or is available to take any action upon receipt. This bypasses the query controller, enabling the SA to directly influence actions at the AA side.

2) Pull-Based: In this model, the query controller plays a central role in the generation of update arrivals at the AA by pulling those updates from the SA. Here, the AA can only take action when queries are initiated. However, this model excludes the SA from generating and sending updates.

3) Push-and-Pull: This model arises from integrating the push- and pull-based models so that the transmission and query controllers individually decide to transmit updates and send queries, respectively. Thereby, the AA is provided with a level of flexibility where it is also able to take some actions beyond query instances within a limited time. As a result, the effectiveness of an update packet depends on both agents decisions. Dismissing the decision of either agent transforms the push-and-pull model into the push- or pull-based model.

## B. Agent Decision Policies

We propose that the agents can adhere to the following decision policies, namely effect-agnostic and effect-aware, for transmitting updates or initiating queries to satisfy the goal.

1) Effect-Agnostic: This policy employs a predetermined schedule or random process (e.g., Poisson, binomial, or Markov [5], [6], [7], [8], [9]) to send updates (initiate queries) from (by) the SA (AA), without considering their impact at the endpoint. We define a controlled update transmission (query) rate specifying the expected constant number of updates (queries) to be communicated (initiated) within a period. Also, as the effect-agnostic policy does not account for what might be happening in the other agent during the decision time, an aleatoric uncertainty is associated with random updates (queries).

2) Effect-Aware: The effect-aware policy takes into consideration the impacts of both agents’ decisions at the endpoint. In this regard, the SA (AA) predicts the effectiveness status at the endpoint offered by a sent update that is potentially received at the AA (the usefulness of a possible update at the source). Then, based on this prediction, the agent attempts to adapt transmission (query) instants and send (pull) updates in the right slots. This policy comes with an epistemic uncertainty because decisions are made according to probabilistic estimations, not accurate knowledge. However, such uncertainty can be decreased using learning or prediction techniques.

## III. EFFECTIVENESS ANALYSIS METRICS

To achieve the right effect at the endpoint, an update packet that is successfully received at the AA has to satisfy a set of qualitative attributes, captured by the metrics as follows.

## A. Grade of Effectiveness Metric

We introduce a grade of effectiveness (GoE) metric that comprises several qualitative attributes and characterizes the amount of impact an update makes at the endpoint. Mathematically speaking, the GoE metric is modeled via a composite function ${ \mathrm { G o E } } _ { n } = ( f \circ g ) ( { \mathcal { T } } _ { n } )$ for the n-th time slot. Here, $g : \mathbb { R } ^ { x }  \mathbb { R } ^ { y } , x \geq y ,$ is a (nonlinear) function of $x \in \mathbb { N }$ information attributes $\mathcal { T } _ { n } \in \mathbb { R } ^ { x }$ , and $f : \mathbb { R } ^ { y }  \mathbb { R }$ is a contextaware function.<sup>3</sup> The particular forms of functions f and g could vary according to different subscribed goals and their relevant requirements.

In this paper, without loss of generality, we consider freshness of updates and timeliness of actions as the main contextual attributes. The first comes in the form of the AoI metric, which is denoted by $\Delta _ { n } \in \mathbb { N }$ . The second is measured from the action’s lateness, denoted by $\Theta _ { n } \in \mathbb { N }$ . Thereby, we can formulate the GoE metric as follows

$$
\mathrm{GoE} _ {n} = f _ {g} \big (g _ {\Delta} (\hat {v} _ {n}, \Delta_ {n}), g _ {\Theta} (\Theta_ {n}); g _ {c} (C _ {n}) \big)\tag{1}
$$

where $C _ { n } \in \mathbb { R } _ { 0 } ^ { + }$ represents the overall cost incurred at the n-th time slot. Also, $g _ { \Delta } : \hat { \mathcal { V } } \times \mathbb { N } \to \mathbb { R } _ { 0 } ^ { + } , g _ { \Theta } : \mathbb { N } \to \mathbb { R } _ { 0 } ^ { + }$ , and $g _ { c } : \mathbb { R } _ { 0 } ^ { + } \to \mathbb { R } _ { 0 } ^ { + }$ are penalty functions, and $f _ { g } : \mathbb { R } _ { 0 } ^ { + } \times \mathbf { \bar { R } } _ { 0 } ^ { + } \times \mathbf { \bar { \Lambda } }$ $\mathbb { R } _ { 0 } ^ { + } \to \mathbb { R } _ { 0 } ^ { + }$ is a non-decreasing utility function. Moreover, g<sub>∆</sub>, g<sub>Θ</sub>, and $g _ { c }$ are non-increasing with respect to (w.r.t.) $\Delta _ { n } , \Theta _ { n } ,$ and $C _ { n } .$ respectively, while $g _ { \Delta }$ is non-decreasing w.r.t. ${ \hat { v } } _ { n } .$ Here, $\hat { v } _ { n }$ is the usefulness of the received update from the endpoint’s viewpoint at the n-th slot. Thus, we assume that $\hat { v } _ { n }$ belongs to the set $\hat { \mathcal { V } } = \{ 0 \} \cup \{ \hat { \nu } _ { j } | \hat { \nu } _ { j } > 0 , j \in \mathcal { I } \}$ with i.i.d. elements, where $\mathcal { I } = \{ 1 , 2 , . . . , | \hat { \mathcal { V } } | - 1 \}$ , the j-th element has probability $q _ { j } = p _ { \hat { \nu } } ( { \hat { \nu } } _ { j } )$ , and $p _ { \hat { \nu } } ( \cdot )$ is a pmf derived in Section V-A. Since the packet is sent over a PEC, $\hat { v } _ { n } = 0$ if it is erased or the update ends up being useless at the endpoint.

1) AoI: Measuring the freshness of correctly received updates at the AA within a query slot, the AoI is defined as $\Delta _ { n } = n - u ( n )$ , where $\Delta _ { 0 } = 1$ and u(n) is the slot index of the latest successful update, which is given by

$$
u (n) = \max \left\{m \mid m \leq n, \beta_ {m} (1 - \epsilon_ {m}) = 1 \right\}\tag{2}
$$

![](images/9cad25f1463add94bf7abff366e05fb600425868e9142cae4f62aac51b6c0c13.jpg)  
Fig. 2. The outline of the action and idle windows in different models.

with $\epsilon _ { m } \in \{ 0 , 1 \}$ being the channel erasure at the m-th slot. In addition, $\beta _ { m } ~ \in ~ \{ 0 , 1 \}$ indicates the query controller’s decision, where $\beta _ { m } = 1$ means pulling the update; otherwise, $\beta _ { m } = 0$

2) Action Lateness: The lateness of an action performed at the n-th time slot in relevance to a query initiated at the n<sup>0</sup>-th slot, $n ^ { \prime } \leq n ,$ , is calculated as follows

$$
\Theta_ {n} = (1 - \beta_ {n}) (n - n ^ {\prime}),\tag{3}
$$

which is valid for $\Theta _ { n } < \Theta _ { \mathrm { m a x } }$ . Herein, $\Theta _ { \mathrm { m a x } }$ shows the width of action window within which the AA can act on each query based on update arrivals from the SA. Outside the dedicated action window for the SA, the AA might undertake other tasks or communicate with other agents. Employing the push-based, pull-based, and push-and-pull update communication models, we have $\Theta _ { \mathrm { m a x } } = \infty , \Theta _ { \mathrm { m a x } } = 1$ , and $\Theta _ { \mathrm { m a x } } > 1$ , respectively. Fig. 2 shows the action and idle windows for different models. A wider action window enables higher flexibility during heavy action loads at the cost of longer actuation availability.

## B. Special Forms of the GoE

The GoE metric’s formulation in (1) can simply turn into the QAoI and the VoI metrics as special cases. In this regard, we obtain a penalty function of the QAoI such that ${ \mathrm { G o E } } _ { n } = g _ { \Delta } ( \Delta _ { n } )$ if we set $\Theta _ { \mathrm { m a x } } = 1$ , assume linear g<sub>Θ</sub>(·), and overlook updates’ usefulness and cost. In addition, by removing the concepts of query and time, hence the freshness and timeliness in the GoE’s definition, we arrive at a utility function of the VoI, i.e., $\mathrm { G o E } _ { n } = f _ { g } ( \hat { v } _ { n } ; g _ { c } ( C _ { n } ) )$

## C. Effectiveness Indicator

An update at the n-th time slot is considered effective at the system level if its $\mathrm { G o E } _ { n }$ is higher than a target effectiveness grade, which is called $\mathrm { G o E _ { \mathrm { t g t } } }$ and is necessary to satisfy the goal. Let us define $E _ { n }$ as an effectiveness indicator at the n-th time slot. Thus, we can write

$$
E _ {n} = \mathbb {1} \{\mathrm{GoE} _ {n} \geq \mathrm{GoE} _ {\mathrm{tgt}} \wedge \Theta_ {n} <   \Theta_ {\max} \}.\tag{4}
$$

The second condition in (4) appears from (3). According to (4), an update could be effective only $i f$ it arrives within the action window of the AA. Hence, a consequent E-ACK shared with the SA can imply the initiation of a query or the availability of the AA to take action. Given the values of $\Delta _ { n }$ and $\Theta _ { n }$ , and by inserting (1) into (4), we reach a target usefulness level $v _ { \mathrm { t g t } }$ as the importance threshold that the update should exceed to be considered effective. In this case, if $\Theta _ { n } < \Theta _ { \mathrm { m a x } }$ , we have

$$
\begin{array}{r l} & v _ {\mathrm{tgt}} \\ & = \min \Big \{\hat {\nu} _ {j} | \hat {\nu} _ {j} \in \hat {\mathcal {V}}, f _ {g} (g _ {\Delta} (\hat {\nu} _ {j}, \Delta_ {n}), g _ {\Theta} (\Theta_ {n})) \geq \mathrm{GoE} _ {\mathrm{tgt}} \Big \}; \end{array}\tag{5}
$$

otherwise, $v _ { \mathrm { t g t } } ~ = ~ \mathrm { m a x } \{ \hat { \nu } _ { j } | \hat { \nu } _ { j } ~ \in ~ \hat { \nu } \}$ . In (5), $v _ { \mathrm { t g t } }$ can be computed using exhaustive search.

## IV. MODEL-BASED AGENT DECISIONS

In this part, we first formulate a decision problem for effect-aware policies, cast it as a constrained Markov decision process (CMDP) [21], and then solve it based on its dual form.

## A. Problem Formulation

The objective is to maximize the expected discounted sum of the updates’ effectiveness in fulfilling the subscribed goal, where each agent individually derives its decision policy subject to the relevant imposed cost by looking into the problem from its own perspective. Let us define $\pi _ { \alpha } ^ { * }$ and $\pi _ { \beta } ^ { * }$ as the classes of optimal policies for transmission and query controls, respectively. Therefore, we can formulate the decision problem solved at each agent as follows<sup>4</sup>

$$
\begin{array}{l} \mathcal {P} _ {1}: \max _ {\pi_ {\gamma}} \operatorname * {l i m s u p} _ {N \to \infty} \frac {1}{N} \mathbb {E} \left[ \sum_ {n = 1} ^ {N} \lambda^ {n} E _ {n} | E _ {0} \right] \\ \text { s.t. } \operatorname * {l i m s u p} _ {N \to \infty} \frac {1}{N} \mathbb {E} \left[ \sum_ {n = 1} ^ {N} \lambda^ {n} c _ {\gamma} (\gamma_ {n}) \right] \leq C _ {\gamma , \max} \end{array}\tag{6}
$$

where $\lambda \in [ 0 , 1 ]$ indicates a discount factor, and $\gamma \in \{ \alpha , \beta \}$ is replaced with α and $\beta$ for the update transmission and query decision problems, respectively, at the SA and the AA. Herein, $\gamma _ { n } \in \{ 0 , 1 \}$ denotes the decision at the relevant agent, $c _ { \gamma } :$ $\{ 0 , 1 \} \to \mathbb { R } _ { 0 } ^ { + }$ is a non-decreasing cost function, and $C _ { \gamma }$ ,max shows the maximum discounted cost.

For either update communication model introduced in Section II-A, optimal decisions at the agent(s) following the effect-aware policy, i.e., $\pi _ { \alpha } ^ { * }$ and/or $\pi _ { \beta } ^ { * } ,$ , are obtained by solving $\mathcal { P } _ { 1 }$ in (6). However, for every agent that employs an effect-agnostic policy, with regard to Section II-B, there is a predefined/given set of decisions denoted by $\tilde { \pi } _ { \alpha }$ or $\tilde { \pi } _ { \beta }$ such that $\pi _ { \alpha } = \tilde { \pi } _ { \alpha } ~ \mathrm { o r } ~ \pi _ { \beta } = \tilde { \pi } _ { \beta }$ , respectively.

## B. CMDP Modeling

We cast $\mathcal { P } _ { 1 }$ from (6) into an infinite-horizon CMDP denoted by a tuple $( S _ { \gamma } , { \mathcal { A } } _ { \gamma } , P _ { \gamma } , r _ { \gamma } )$ with components that are defined via the agent that solves the decision problem.

1) Modeling at the SA: The CMDP at the SA is modeled according to the following components:

States – The state of the system $S _ { \alpha , n }$ at the n-th slot from the SA’s perspective is depicted by a tuple $( v _ { n } , \hat { E } _ { n } )$ in which $v _ { n }$ is the update’s usefulness, and $\hat { E } _ { n } \in \{ 0 , 1 \}$ shows the E-ACK arrival status at the SA after passing the PEC, as defined in Section II. Herein, we have $\hat { E } _ { n } ^ { \phantom { \dagger } } = 0$ in case $E _ { n } = 0$ or the acknowledgment signal is erased; otherwise, $\hat { E } _ { n } = 1$ . In this regard, $S _ { \alpha , n }$ belongs to a finite and countable state space $S _ { \alpha }$ with $| S _ { \alpha } | = 2 \cdot | \mathcal { V } |$ elements.

Actions – We denote $\alpha _ { n }$ the decision for update communication at the n-th slot, which is a member of an action space $\mathcal { A } _ { \alpha } = \{ 0 , 1 \}$ . In this space, 0 stands for discarding the update, and 1 indicates transmitting the update.

Transition probabilities – The transition probability from the current state $S _ { \alpha , n }$ to the future state $S _ { \alpha , n + 1 }$ via taking the action $\alpha _ { n }$ is written by

$$
\begin{array}{r l} p _ {\alpha} (S _ {\alpha , n}, \alpha_ {n}, S _ {\alpha , n + 1}) & = \operatorname * {P r} \left((v _ {n + 1}, \hat {E} _ {n + 1}) \mid (v _ {n}, \hat {E} _ {n}), \alpha_ {n}\right) \\ & = p _ {\nu} (v _ {n + 1}) \operatorname * {P r} \left(\hat {E} _ {n + 1} \mid v _ {n}, \alpha_ {n}\right) \end{array} \tag {7}\tag{7}
$$

since $\hat { E } _ { n + 1 }$ and $\hat { E } _ { n }$ are independent, and $\hat { E } _ { n }$ is independent of $v _ { n } , \forall n$ . We can derive the conditional probability in (7) as $\bullet \ \operatorname* { P r } \left( { \hat { E } } _ { n + 1 } \ = \ 0 \mid v _ { n } , \alpha _ { n } \right) \ = \ \operatorname* { P r } ( { \hat { v } } _ { \mathrm { t g t } } \ > \ \alpha _ { n } v _ { n } ) \ = \ 1 \ -$ P<sub>vˆtgt</sub> (α<sub>n</sub>v<sub>n</sub>),

$$
\bullet \operatorname * {P r} \left(\hat {E} _ {n + 1} = 1 \mid v _ {n}, \alpha_ {n}\right) = P _ {\hat {v} _ {\mathrm{tgt}}} (\alpha_ {n} v _ {n}),
$$

where $\hat { v } _ { \mathrm { t g t } }$ is a mapped target usefulness that the SA considers, $\begin{array} { r } { \breve { P } _ { \hat { v } _ { \mathrm { t g t } } } ( \hat { v } _ { \mathrm { t g t } } ) ~ = ~ \sum _ { \hat { v } _ { \mathrm { t g t } } ^ { \prime } \leq \hat { v } _ { \mathrm { t g t } } } p _ { \hat { v } _ { \mathrm { t g t } } } ( \hat { v } _ { \mathrm { t g t } } ^ { \prime } ) } \end{array}$ indicates its cumulative distribution function (CDF), and $p _ { \hat { v } _ { \mathrm { t g t } } } ( \cdot )$ shows the pmf derived in Section V-B.

Rewards – The immediate reward of moving from the state $S _ { \alpha , n }$ to the state $S _ { \alpha , n + 1 }$ under the action $\alpha _ { n }$ is equal to $r _ { \alpha } ( S _ { \alpha , n } , \alpha _ { n } , S _ { \alpha , n + 1 } ) = \hat { E } _ { n + 1 }$ where it relies on the E-ACK status in the future state.

Despite possible erasures over the acknowledgment link, the reward defined in this model fits into the decision problem in (6), where the corresponding objective becomes maximizing the expected discounted sum of E-ACK arrivals. In this sense, $\hat { E } _ { n }$ at the SA resembles $E _ { n }$ at the AA plus noise in the form of the E-ACK erasure.

2) Modeling at the AA: For modeling the problem at the AA, we have the components as follows:

States – We represent the state $S _ { \beta , n }$ at the n-th time slot using a tuple $( { \hat { v } } _ { n } , \Delta _ { n } , \Theta _ { n } )$ , where $\hat { v } _ { n }$ is the usefulness of the received update from the perspective of the endpoint, $\Delta _ { n }$ is the AoI, and $\Theta _ { n }$ denotes the action lateness, as modeled in Section III. Without loss of generality, we assume the values of $\Delta _ { n }$ and $\Theta _ { n }$ are truncated by the maximum values notated as $\Delta _ { \mathrm { m a x } }$ and $\Theta _ { \mathrm { m a x } }$ , respectively, such that the conditions

$$
g _ {\Delta} (\hat {v} _ {n}, \Delta_ {\mathrm{max}} - 1) \leq (1 + \varepsilon_ {\Delta}) g _ {\Delta} (\hat {v} _ {n}, \Delta_ {\mathrm{max}}),\tag{8}
$$

for $\hat { v } _ { n } \in \hat { \mathcal { V } }$ , and

$$
g _ {\Theta} (\Theta_ {\mathrm{max}} - 1) \leq (1 + \varepsilon_ {\Theta}) g _ {\Theta} (\Theta_ {\mathrm{max}})\tag{9}
$$

are met with the relevant accuracy $\varepsilon _ { \Delta }$ and $\varepsilon _ { \Theta }$ . Given this, at the $\mathbf { A A } , S _ { \beta , n }$ is a member of a finite and countable space $S _ { \beta }$ having $| S _ { \beta } | = \Delta _ { \mathrm { m a x } } \cdot \Theta _ { \mathrm { m a x } } \cdot | \hat { \mathcal { V } } |$ states.

Actions – As already mentioned, $\beta _ { n }$ shows the decision of initiating a query at the n-th time slot and gets values from an action space $\mathcal { A } _ { \beta } = \{ 0 , 1 \}$ . Here, 0 and 1 depict refusing and confirming to initiate a query, respectively.

Transition probabilities – The transition probability from the current state $S _ { \beta , n }$ to the future state $S _ { \beta , n + 1 }$ under the action $\beta _ { n }$ is modeled as

$$
\begin{array}{l} p _ {\beta} (S _ {\beta , n}, \beta_ {n}, S _ {\beta , n + 1}) \\ = \operatorname * {P r} \big ((\hat {v} _ {n + 1}, \Delta_ {n + 1}, \Theta_ {n + 1}) | (\hat {v} _ {n}, \Delta_ {n}, \Theta_ {n}), \beta_ {n} \big). \end{array}\tag{10}
$$

According to (10), we can write:

• Pr((ˆν<sub>j</sub> , min{∆<sub>n</sub> + $1 , \Delta _ { \mathrm { m a x } } \}$ , min{Θ<sub>n</sub> $\begin{array} { r } { 1 , \Theta _ { \mathrm { m a x } } \big \} \big ) \big | \big ( \hat { \nu } _ { j } , \Delta _ { n } , , \Theta _ { n } \big ) , \beta _ { n } \big ) = 1 - \beta _ { n } , } \end{array}$

$\begin{array} { r l } { \mathrm { P r } ( ( \hat { \nu } _ { j } , \operatorname* { m i n } \{ \Delta _ { n } + 1 , \Delta _ { \operatorname* { m a x } } \} , 1 ) | ( \hat { \nu } _ { j } , \Delta _ { n } , \Theta _ { n } ) , \beta _ { n } ) } & { { } = } \end{array}$ $\beta _ { n } p _ { \epsilon } .$

$$
\operatorname * {P r} ((\hat {\nu} _ {j ^ {\prime}}, 1, 1) \mid (\hat {\nu} _ {j}, \Delta_ {n}, \Theta_ {n}), \beta_ {n}) = \beta_ {n} (1 - p _ {\epsilon}) q _ {j ^ {\prime}},
$$

with $\hat { \nu } _ { j } , \hat { \nu } _ { j ^ { \prime } } \in \hat { \mathcal { V } } .$ . For the rest of the transitions, we have $p _ { \beta } ( S _ { \beta , n } , \beta _ { n } , S _ { \beta , n + 1 } ) = 0$ . As stated earlier, $q _ { j } = p _ { \hat { \nu } } ( { \hat { \nu } } _ { j } )$ with the pmf $p _ { \hat { \nu } } ( \cdot )$ derived in Section V-A.

Rewards – Arriving at the state $S _ { \beta , n + 1 }$ from the state $S _ { \beta , n }$ by taking the action $\beta _ { n }$ , is rewarded based on the effectiveness level provided at the future state such that

$$
\begin{array}{l} r _ {\beta} (S _ {\beta , n}, \beta_ {n}, S _ {\beta , n + 1}) = E _ {n + 1} = \\ \mathbb {1} \big \{f _ {g} (g _ {\Delta} (\hat {v} _ {n + 1}, \Delta_ {n + 1}), g _ {\Theta} (\Theta_ {n + 1})) \geq \mathrm{GoE} _ {\mathrm{tgt}} \big \} \\ \times \mathbb {1} \big \{\Theta_ {n + 1} <   \Theta_ {\max} \big \} \end{array}\tag{11}
$$

by the use of (1) and (4).

3) Independence of the Initial State: Before we delve into the dual problem and solve it, we state and prove two propositions to show that the expected discounted sum of effectiveness in (6) is the same for all initial states.

Proposition 1: The CMDP modeled at the SA satisfies the accessibility condition.

Proof: Given the transition probabilities defined in $( 7 ) .$ , every state $S _ { \alpha , m } \in S _ { \alpha } , m \le N$ , is accessible or reachable from the state $S _ { \alpha , n }$ in finite steps with a non-zero probability, following the policy $\pi _ { \alpha }$ . Therefore, the accessibility condition holds for the CMDP modeled at the SA [22, Definition 4.2.1]. 

Proposition 2: The modeled CMDP at the AA meets the weak accessibility condition.

Proof: We divide the state space $S _ { \beta }$ into two disjoint spaces of $\mathcal { T } _ { a }$ and $\mathcal { T } _ { b } = \mathcal { S } _ { \beta } - \mathcal { T } _ { a }$ , where $\mathcal { T } _ { a }$ consists of all the states whose $\Delta _ { n } = 1$ , i.e., $\mathcal { T } _ { a } = \{ S _ { \beta , n } | S _ { \beta , n } = ( \hat { \nu } _ { j } , 1 , \Theta _ { n } ) , \forall \hat { \nu } _ { j } \ \in$ $\hat { \mathcal { V } } , \Theta _ { n } = 1 , 2 , . . . , \Theta _ { \mathrm { m a x } } \}$ . Thus, $\mathcal { T } _ { b }$ includes the rest of the states with $\Delta _ { n } \geq 2$ . With regard to the transition probabilities derived in (10), all states of $\mathcal { T } _ { b }$ are transient under any policy, while every state of an arbitrary pair of two states in $\mathcal { T } _ { a }$ is accessible from the other state. Accordingly, the weak accessibility condition in the modeled CMDP at the AA is satisfied according to [22, Definition 4.2.2]. 

Given Propositions 1 and 2, we can show that the expected effectiveness obtained by $\mathcal { P } _ { 1 }$ in (6) is the same for all initial states [22, Proposition 4.2.3]. In this regard, $E _ { n } , \forall n$ , is independent of $E _ { 0 }$ for either model, thus we arrive at the following decision problem:

$$
\begin{array}{l} \mathcal {P} _ {2}: \max _ {\pi_ {\gamma}} \operatorname * {l i m s u p} _ {N \to \infty} \frac {1}{N} \mathbb {E} \left[ \sum_ {n = 1} ^ {N} \lambda^ {n} E _ {n} \right] \\ \text { s.t. } \quad \operatorname * {l i m s u p} _ {N \to \infty} \frac {1}{N} \mathbb {E} \left[ \sum_ {n = 1} ^ {N} \lambda^ {n} c _ {\gamma} (\gamma_ {n}) \right] \leq C _ {\gamma , \max} \end{array}\tag{12}
$$

for $\gamma = \{ \alpha , \beta \}$ . Applying Propositions 1 and 2 confirms that there exist stationary optimal policies $\pi _ { \alpha } ^ { * }$ and $\pi _ { \beta } ^ { * }$ for $\mathcal { P } _ { 2 }$ solved at the SA and the AA, respectively, where both policies are unichain [22, Proposition 4.2.6].

## C. Dual Problem

To solve the decision problem $\mathcal { P } _ { 2 }$ given in (12), we first define an unconstrained form for the problem via dualizing the constraint. Then, we propose an algorithm to compute the decision policies for both agents.

The unconstrained form of the problem is derived by writing the Lagrange function $\mathcal { L } ( \mu ; \pi _ { \gamma } )$ as below

$$
\begin{array}{l} \mathcal {L} (\mu ; \pi_ {\gamma}) = \operatorname * {l i m s u p} _ {N \to \infty} \frac {1}{N}   \mathbb {E} \left[ \sum_ {n = 1} ^ {N} \lambda^ {n} \Big (E _ {n} - \mu c _ {\gamma} (\gamma_ {n}) \Big) \right] \\ + \mu C _ {\gamma , \max} \end{array}\tag{13}
$$

with $\mu \geq 0$ being the Lagrange multiplier. According to (13), we arrive at the following dual problem to be solved:

$$
\mathcal {P} _ {3}: \inf _ {\mu \geq 0} \underbrace {\max _ {\pi_ {\gamma}} \mathcal {L} (\mu ; \pi_ {\gamma})} _ {:= h _ {\gamma} (\mu)}\tag{14}
$$

where $h _ { \gamma } ( \mu ) = \mathcal L ( \mu ; \pi _ { \gamma , \mu } ^ { * } )$ is the Lagrange dual function with $\pi _ { \gamma , \mu } ^ { * } : { \mathcal { S } } _ { \gamma } \to { \mathcal { A } } _ { \gamma }$ denoting a stationary µ-optimal policy, which is obtained as

$$
\pi_ {\gamma , \mu} ^ {*} = \underset {\pi_ {\gamma}} {\arg \max} \mathcal {L} (\mu ; \pi_ {\gamma})\tag{15}
$$

for $\mu$ derived in the dual problem ${ \mathcal { P } } _ { 3 }$ . As the dimension of the state space $ { \boldsymbol { S } } _ { \gamma }$ is finite for both defined models, the growth condition is met [23]. Furthermore, the immediate reward and the induced cost are bounded according to Section IV. Given these satisfied conditions, from [23, Corollary 12.2], we can assert that $\mathcal { P } _ { 2 }$ and $\mathcal { P } _ { 3 }$ converge to the same expected values such that we can write

$$
\inf _ {\mu \geq 0} \max _ {\pi_ {\gamma}} \mathcal {L} (\mu ; \pi_ {\gamma}) = \inf _ {\mu \geq 0} \mathcal {L} (\mu ; \pi_ {\gamma} ^ {*}) = \max _ {\pi_ {\gamma}} \mathcal {L} (\mu^ {*}; \pi_ {\gamma})\tag{16}
$$

for some policy class $\pi _ { \gamma } ^ { * } .$ Given the conditions satisfied, there exist non-negative optimal values for the Lagrange multiplier $\mu ^ { * }$ under Slater’s condition such that (16) holds [23, Theorem 12.8], establishing the strong duality between $\mathcal { P } _ { 2 }$ and $\mathcal { P } _ { 3 }$

We can now proceed to derive the optimal policies at the SA and the AA from the decision problem $\mathcal { P } _ { 3 }$ by applying an iterative algorithm in line with the dynamic programming approach based on (13)–(15) [14].

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 1 Solution for Deriving $\pi_{\gamma}^{*}$ and $\mu^{*}$

Input: Given parameters $N \gg 1$, $C_{\gamma,\max}$, $\eta$, $\varepsilon_{\mu}$, CMDP's state space, i.e., $\mathcal{S}_{\gamma}$, and action space, i.e., $\mathcal{A}_{\gamma}$. The form of the cost function $c_{\gamma}(\cdot)$. Initial values $l \leftarrow 0$, $\mu^{(0)} \leftarrow 0$, $\mu_{-}^{(0)} \leftarrow 0$, $\mu_{+}^{(0)} &gt; 0$, $\pi_{\gamma,\mu_{-}^{(0)}} \leftarrow 0$, and $\pi_{\gamma,\mu_{+}^{(0)}} \leftarrow 0$.

1 Derive $\pi_{\gamma,\mu}^{*}(s)$, $\forall s \in \mathcal{S}_{\gamma}$, via running policy ($\mu^{(0)}$).

2 if $\mathbb{E}\left[\sum_{n=1}^{N} c_{\gamma}(\gamma_n)\right] \leq NC_{\gamma,\max}$ then goto 11.

3 while $|\mu_{+}^{(l)} - \mu_{-}^{(l)}| \geq \varepsilon_{\mu}$ do

4 Step $l$: ▷ Outer loop (Bisection search)

5 set $l \leftarrow l + 1$, $\mu_{-}^{(l)} \leftarrow \mu_{-}^{(l-1)}$, and $\mu_{+}^{(l)} \leftarrow \mu_{+}^{(l-1)}$.

6 Update $\mu^{(l)} \leftarrow \frac{\mu_{-}^{(l)} + \mu_{+}^{(l)}}{2}$.

7 Improve $\pi_{\gamma,\mu}^{*} \leftarrow$ policy ($\mu^{(l)}$).

8 if $\mathbb{E}\left[\sum_{n=1}^{N} c_{\gamma}(\gamma_n)\right] \geq NC_{\gamma,\max}$ then

9 $\mu_{-}^{(l)} \leftarrow \mu^{(l)}$, and $\pi_{\gamma,\mu_{-}^{(l)}} \leftarrow$ policy ($\mu_{-}^{(l)}$).

10 else $\mu_{+}^{(l)} \leftarrow \mu^{(l)}$, and $\pi_{\gamma,\mu_{+}^{(l)}} \leftarrow$ policy ($\mu_{+}^{(l)}$).

11 if $\mathbb{E}\left[\sum_{n=1}^{N} c_{\gamma}(\gamma_n)\right] &lt; NC_{\gamma,\max}$ then

12 $\pi_{\gamma,\mu}^{*}(s) \leftarrow \eta \pi_{\gamma,\mu_{-}^{(l)}}(s) + (1 - \eta) \pi_{\gamma,\mu_{+}^{(l)}}(s)$, $\forall s \in \mathcal{S}_{\gamma}$.

13 return $\mu^{*} = \mu^{(l)}$ and $\pi_{\gamma}^{*}(s) = \pi_{\gamma,\mu}^{*}(s)$, $\forall s \in \mathcal{S}_{\gamma}$.

Function policy ($\mu$): 

Input: Known parameters from the outer loop. Initial values $k \leftarrow 1$, $\pi_{\gamma,\mu}(s) \leftarrow 0$, and $V_k^{\pi_{\gamma,\mu}}(s) \leftarrow 0$, $\forall s \in \mathcal{S}_{\gamma}$.

Iteration $k$: ▷ Inner loop (Value iteration)

for state $s \in S_{\gamma}$ do

compute $V_k^{\pi_{\gamma,\mu}}(s)$ from (18).

Improve $\pi_{\gamma,\mu}(s)$ according to (19) and (20).

if sp($V_k^{\pi_{\gamma,\mu}} - V_{k-1}^{\pi_{\gamma,\mu}}$) ≥ $\varepsilon_{\pi}$ as in (22) then

step up $k \leftarrow k + 1$, and goto 12.

return $\pi_{\gamma,\mu}^{*}(s) = \pi_{\gamma,\mu}(s)$, $\forall s \in S_{\gamma}$.
</div>

## D. Iterative Algorithm

The iterative algorithm is given in Algorithm 1 and consists of two inner and outer loops. The inner loop is for computing the µ-optimal policy, i.e., $\pi _ { \gamma , \mu } ^ { * } ,$ , using the value iteration method. Over the outer loop, the optimal Lagrange multiplier $\mu ^ { * }$ is derived via the bisection search method.

1) Computing $\pi _ { \gamma , \mu } ^ { * } \dot { } .$ Applying the value iteration method, the decision policy is iteratively improved given $\mu$ from the outer loop (bisection search). Thus, $\pi _ { \gamma , \mu } ( s ) \in { \mathcal { A } } _ { \gamma } , \forall s \in { \mathcal { S } } _ { \gamma } ,$ is updated such that it maximizes the expected utility (value) $V _ { k } ^ { \pi _ { \gamma , \mu } } ( s )$ at the k-th, $\forall k \in \mathbb { N }$ , iteration, which is obtained as

$$
\begin{array}{c} V _ {k} ^ {\pi_ {\gamma , \mu}} (s) = \mathbb {E} \big [ r _ {k} + \lambda r _ {k + 1} + \lambda^ {2} r _ {k + 2} + \dots | s _ {k} = s \big ] \\ \approx \mathbb {E} \big [ r _ {k} + \lambda V _ {k - 1} ^ {\pi_ {\gamma , \mu}} | s _ {k} = s \big ] \end{array}\tag{17}
$$

where $s _ { k }$ denotes the state at the k-th iteration, and $r _ { k }$ is the corresponding reward at that state. The approximation in (17) appears after bootstrapping the rest of the discounted sum of the rewards by the value estimate $V _ { k - 1 } ^ { \pi _ { \gamma , \mu } }$ . Under the form of the value iteration for the unichain policy MDPs [24], the optimal value function is derived from Bellman’s equation [25], as

$$
\begin{array}{l} V _ {k} ^ {\pi_ {\gamma , \mu}} (s) \\ = \max _ {\gamma \in \mathcal {A} _ {\gamma}} \sum_ {s ^ {\prime} \in \mathcal {S} _ {\gamma}} p _ {\gamma} (s, \gamma , s ^ {\prime}) \Big [ r _ {\gamma , \mu} (s, \gamma , s ^ {\prime}) + \lambda V _ {k - 1} ^ {\pi_ {\gamma , \mu}} (s ^ {\prime}) \Big ] \end{array}\tag{18}
$$

for the state $s \in { \mathcal { S } } _ { \gamma }$ . Consequently, the decision policy in that state is improved by

$$
\begin{array}{l} \pi_ {\gamma , \mu} (s) \\ \in \arg \max _ {\gamma \in \mathcal {A} _ {\gamma}} \sum_ {s ^ {\prime} \in \mathcal {S} _ {\gamma}} p _ {\gamma} (s, \gamma , s ^ {\prime}) \Big [ r _ {\gamma , \mu} (s, \gamma , s ^ {\prime}) + \lambda V _ {k - 1} ^ {\pi_ {\gamma , \mu}} (s ^ {\prime}) \Big ]. \end{array}\tag{19}
$$

In (18) and (19), we define a net reward function as

$$
r _ {\gamma , \mu} (s, \gamma , s ^ {\prime}) = r _ {\gamma} (s, \gamma , s ^ {\prime}) - \mu c _ {\gamma} (\gamma),\tag{20}
$$

which takes into account the cost caused by the action taken. The value iteration stops running at the k-th iteration once the following convergence criterion is met [24]:

$$
\mathrm{sp} \big (V _ {k} ^ {\pi_ {\gamma , \mu}} - V _ {k - 1} ^ {\pi_ {\gamma , \mu}} \big) <   \varepsilon_ {\pi}\tag{21}
$$

where $\varepsilon _ { \pi } > 0$ is the desired convergence accuracy, and sp(·) indicates a span function $\mathbb { R } _ { 0 } ^ { + } \to \mathbb { R } _ { 0 } ^ { + }$ given as

$$
\operatorname{sp} \left(V _ {k ^ {\prime}} ^ {\pi_ {\gamma , \mu}}\right) = \max _ {s \in \mathcal {S}} V _ {k ^ {\prime}} ^ {\pi_ {\gamma , \mu}} (s) - \min _ {s \in \mathcal {S}} V _ {k ^ {\prime}} ^ {\pi_ {\gamma , \mu}} (s)\tag{22}
$$

by using the span seminorm for the arbitrary k<sup>0</sup>-th iteration [24, Section 6.6.1]. As the decision policies are unichain and have aperiodic transition matrices, the criterion in (21) is satisfied after finite iterations for any value of $\lambda \in [ 0 , 1 ]$ [24, Theorem 8.5.4].

2) Computing $\mu ^ { * } .$ : We leverage the bisection search method to compute the optimal Lagrange multiplier over multiple steps in the outer loop based on the derived $\pi _ { \gamma , \mu } ^ { * }$ from the inner loop. Starting with an initial interval $[ \mu _ { - } ^ { ( 0 ) } , \mu _ { + } ^ { ( 0 ) } ]$ such that $h _ { \gamma } ( \mu _ { - } ^ { ( 0 ) } ) h _ { \gamma } ( \mu _ { + } ^ { ( 0 ) } ) ~ < ~ 0 .$ , the value of the multiplier at the l-th, $\forall l \in \mathbb { N } .$ , step is improved by $\begin{array} { r } { \mu ^ { ( l ) } ~ = ~ \frac { \mu _ { - } ^ { ( l ) } + \mu _ { + } ^ { ( l ) } } { 2 } } \end{array}$ As shown in Algorithm 1, at each step, the value of either $\mu _ { - } ^ { ( l ) }$ or $\mu _ { + } ^ { ( l ) }$ and the corresponding decision policy $\pi _ { \gamma , \mu _ { - } ^ { ( l ) } } \ : \mathrm { { o r } } \ : \pi _ { \gamma , \mu _ { + } ^ { ( l ) } } ,$ respectively, are updated according to the cost constraint in (12) until a stopping criterion $| \mu _ { + } ^ { ( \tilde { l } ) } - \mu _ { - } ^ { ( l ) } | < \varepsilon _ { \mu }$ is reached with the accuracy $\varepsilon _ { \mu } .$ Considering (13) and (14), $h _ { \gamma } ( \mu )$ is a non-increasing function of $\mu$ in the unsettled region where the cost constraint has not yet been met. In this regard, the bisection method searches for the smallest Lagrange multiplier that guarantees the constraint. Also, one can show that $h _ { \gamma } ( \mu )$ denotes a Lipschitz continuous function with the Lipschitz constant as below

$$
\bigg | C _ {\gamma , \max} - \operatorname * {l i m s u p} _ {N \to \infty} \frac {1}{N} \mathbb {E} \left[ \sum_ {n = 1} ^ {N} \lambda^ {n} c _ {\gamma} (\gamma_ {n}) \right] \bigg |.
$$

Therefore, the bisection search converges to the optimal value of $\mu$ within finite steps [26, pp. 294].

![](images/29dde21a1dd10d0cc4408ff861e1e7e75bd23359401e4449024fe0ae56ef1bfd.jpg)  
Fig. 3. Time partitioning of the estimation and decision horizons.

After the outer loop stops running, we obtain a stationary deterministic decision policy as $\pi _ { \gamma } ^ { * } = \pi _ { \gamma , \mu }$ if the following condition holds:

$$
\operatorname * {l i m s u p} _ {N \to \infty} \frac {1}{N} \mathbb {E} \left[ \sum_ {n = 1} ^ {N} \lambda^ {n} c _ {\gamma} (\gamma_ {n}) \right] = C _ {\gamma , \max}.\tag{23}
$$

Otherwise, the derived policy becomes randomized stationary in the shape of mixing two deterministic policies $\pi _ { \gamma , \mu _ { - } ^ { ( l ) } }$ and $\pi _ { \gamma , \mu _ { + } ^ { ( l ) } }$ with probability $\eta \in [ 0 , 1 ]$ [27], where

$$
\pi_ {\gamma , \mu_ {-} ^ {(l)}} = \lim _ {\mu \to \mu_ {-} ^ {(l)}} \pi_ {\gamma , \mu}, \quad \pi_ {\gamma , \mu_ {+} ^ {(l)}} = \lim _ {\mu \to \mu_ {+} ^ {(l)}} \pi_ {\gamma , \mu}
$$

in the l-th step, after which the bisection search terminates. Hence, we can write

$$
\pi_ {\gamma} ^ {*} \leftarrow \eta \pi_ {\gamma , \mu_ {-} ^ {(l)}} + (1 - \eta) \pi_ {\gamma , \mu_ {+} ^ {(l)}},\tag{24}
$$

which implies that the decision policy is randomly chosen as $\pi _ { \gamma } ^ { * } = \pi _ { \gamma , \mu _ { - } ^ { ( l ) } }$ and $\pi _ { \gamma } ^ { * } = \pi _ { \gamma , \mu _ { + } ^ { ( l ) } }$ with probabilities $\eta$ and $1 - \eta ,$ respectively. In (24), η is computed such that the condition in (23) is maintained.

3) Complexity Analysis: The value iteration approach in the inner loop is polynomial with $\mathcal { O } ( | \mathcal { A } _ { \gamma } | | \mathcal { S } _ { \gamma } | ^ { 2 } )$ arithmetic operations at each iteration. Besides, the bisection search takes $\lceil \log _ { 2 } \left( \frac { \mu _ { + } ^ { ( 0 ) } } { \epsilon _ { \mu } } \right) \rceil$ steps to reach the optimal Lagrange multiplier within the tolerance of $\varepsilon _ { \mu } ,$ given the derived policy. Here, $\mu _ { + } ^ { ( 0 ) }$ is the upper bound of the initial interval for the multiplier, with the lower bound fixed at zero. Thereby, the overall complexity of Algorithm 1, in terms of the number of arithmetic operations across both loops, can be calculated as follows

$$
\mathcal {O} \left(\frac {2 | \mathcal {S} _ {\gamma} | ^ {2}}{1 - \lambda} \log \left(\frac {1}{1 - \lambda}\right) \log \left(\frac {\mu_ {+} ^ {(0)}}{\varepsilon_ {\mu}}\right)\right)
$$

based on the fixed $\lambda < 1$ (see [28] and [29]). The algorithm’s complexity increases as the state space expands, the initial interval for the multiplier widens, $\lambda \to 1$ , and $\varepsilon _ { \mu } \to 0$

## V. MONTE CARLO PROBABILITY DISTRIBUTION ESTIMATION

In this section, we leverage the Monte Carlo estimation method to statistically compute the estimated pmfs of the received updates’ usefulness from the endpoint’s perspective at the AA, and the mapped target usefulness at the SA. To this end, we consider a time interval in the format of an estimation horizon (E-horizon), followed by a decision horizon (D-horizon), as illustrated in Fig. 3. The E-horizon is exclusively reserved for the estimation processes and has a length of M time slots, which is sufficiently large to enable an accurate estimation. The D-horizon represents the long-term time horizon with a sufficiently large length of $N \gg 1$ slots, as defined in Section IV, during which the agents find and apply their (model) CMDP-based decision policies.

Within the E-horizon, the SA does not make any decisions. Instead, it focuses on communicating updates at the highest possible rate while adhering to cost constraints. Once receiving these updates, the AA measures their usefulness, stores them in memory, and sends E-ACK signals for effective updates. The SA logs whether the E-ACK has been successfully received or not at every slot of the E-horizon. Finally, both agents perform their estimations by employing the received E-ACK signals at the SA and the measured updates’ usefulness at the AA.

## A. Usefulness Probability of Received Updates

Picking the j-th, $\forall j \in { \mathcal { I } } .$ , outcome from the set $\hat { \mathcal { V } }$ (defined in Section III-A) that corresponds to the received update’s usefulness from the endpoint’s perspective at the m-th slot of the E-horizon, i.e., $\hat { v } _ { m } ,$ , the relevant estimated probability of that outcome is given by

$$
q _ {j} = p _ {\hat {\nu}} (\hat {\nu} _ {j}) = \frac {1}{M} \sum_ {m = 1} ^ {M} \mathbb {1} \left\{\hat {v} _ {m} = \hat {\nu} _ {j} \right\}.\tag{25}
$$

## B. Probability of the Mapped Target Usefulness

We assume that the mapped target usefulness, i.e., $\hat { v } _ { \mathrm { t g t } } ,$ is a member of the set $\hat { \mathcal { V } } _ { \mathrm { t g t } } = \{ \vartheta _ { j } | j \in \mathcal { I } _ { \mathrm { t g t } } \}$ with i.i.d. elements, where $\mathcal { T } _ { \mathrm { t g t } } = \{ 1 , 2 , . . . , | \hat { \mathcal { V } } _ { \mathrm { t g t } } | \}$ , and the probability of the j-th element is equal to $p _ { \hat { v } _ { \mathrm { t g t } } } ( \hat { v } _ { \mathrm { t g t } } = \vartheta _ { j } )$ . Herein, as mentioned earlier, $p _ { \hat { v } _ { \mathrm { t g t } } } ( \cdot )$ is the estimated pmf of the mapped target usefulness and obtained by

$$
p _ {\hat {v} _ {\mathrm{tgt}}} (\vartheta_ {j}) = \sum_ {e \in \{0, 1 \}} p _ {\hat {v} _ {\mathrm{tgt}}} \left(\vartheta_ {j} \mid \hat {E} = e\right) \operatorname * {P r} \left(\hat {E} = e\right)\tag{26}
$$

where we find the probability of successfully receiving E-ACK, i.e., e = 1, or not, $\mathrm { i } . \mathrm { e } . , e = 0$ , as follows

$$
\operatorname * {P r} \left(\hat {E} = e\right) = \frac {1}{M} \sum_ {m = 1} ^ {M} \mathbb {1} \left\{\hat {E} _ {m} = e \right\}\tag{27}
$$

where $\hat { E } _ { m }$ indicates the E-ACK arrival status at the m-th slot of the E-horizon. Furthermore, to derive the conditional probability in (26), we first consider the successful arrivals of E-ACK signals such that

$$
p _ {\hat {v} _ {\mathrm{tgt}}} \left(\vartheta_ {j} \mid \hat {E} = 1\right) = \frac {\sum_ {i \in \mathcal {I}} p _ {\nu | \hat {E} = 1} \left(\nu_ {i} \mid \nu_ {i} \geq \vartheta_ {j}\right)}{\sum_ {j \in \mathcal {J} _ {\mathrm{tgt}}} \sum_ {i \in \mathcal {I}} p _ {\nu | \hat {E} = 1} \left(\nu_ {i} \mid \nu_ {i} \geq \vartheta_ {j}\right)}.\tag{28}
$$

Then, we have

$$
p _ {\hat {v} _ {\mathrm{tgt}}} \left(\vartheta_ {j} \mid \hat {E} = 0\right) = \frac {\sum_ {i \in \mathcal {I}} p _ {\nu | \hat {E} = 0} \left(\nu_ {i} \mid \nu_ {i} <   \vartheta_ {j}\right)}{\sum_ {j \in \mathcal {J} _ {\mathrm{tgt}}} \sum_ {i \in \mathcal {I}} p _ {\nu | \hat {E} = 0} \left(\nu_ {i} \mid \nu_ {i} <   \vartheta_ {j}\right)}.\tag{29}
$$

The pmfs $p _ { \nu | \hat { E } = 1 } ( \cdot )$ and $p _ { \nu | \hat { E } = 0 } ( \cdot )$ in (28) and (29) are associated with an observation’s importance rank given the successful and unsuccessful communication of the E-ACK, respectively. In this regard, by applying Bayes’ theorem, we can derive the following formula:

$$
p _ {\nu | \hat {E} = e} (\nu_ {i}) = \frac {\frac {1}{M} \sum_ {m = 1} ^ {M} \mathbb {1} \left\{v _ {m} = \nu_ {i} \wedge \hat {E} _ {m} = e \right\}}{\operatorname * {P r} (\hat {E} = e)}.\tag{30}
$$

## VI. SIMULATION RESULTS

In this section, we present simulation results that corroborate our analysis and assess the performance gains in terms of effectiveness achieved by applying different update models and agent decision policies in end-to-end status update systems.

## A. Setup and Assumptions

We study the performance over $5 \times 1 0 ^ { 5 }$ time slots, which includes the E-horizon and the D-horizon with $1 \times 1 0 ^ { 5 }$ and $4 \times 1 0 ^ { 5 }$ slots, respectively. To model the Markovian effectagnostic policy, we consider a Markov chain with two states, 0 and 1. We assume that the self-transition probability of state 0 is 0.9, while the one for state 1 relies on the controlled update transmission or query rate. Without loss of generality, we assume that the outcome spaces for the usefulness of generated updates, i.e., V, the usefulness of received updates, i.e., V<sup>ˆ</sup>, and the mapped target usefulness, i.e., $\hat { \mathcal { V } } _ { \mathrm { t g t } }$ , are bounded within the span [0, 1]. For simplicity, we divide each space into discrete levels based on the number of its elements in ascending order, where every level shows a randomized value. We also consider that the i-th outcome of the set V notated as $\nu _ { i } , i \in \mathcal { T } ,$ occurs following a beta-binomial distribution with pmf

$$
p _ {\nu} (\nu_ {i}) = \binom {| \mathcal {V} | - 1} {i - 1} \frac {\mathrm{Beta} (i - 1 + a , | \mathcal {V} | - i + b)}{\mathrm{Beta} (a , b)}\tag{31}
$$

where $\mathrm { B e t a } ( \cdot , \cdot )$ is the beta function, and $a = 0 . 3$ and $b = 0 . 3$ are shape parameters.

Moreover, we plot the figures based on the following form of the GoE metric,<sup>5</sup> which comes from the general formulation proposed in (1):

$$
\mathrm{GoE} _ {n} = \frac {\hat {v} _ {n}}{\Delta_ {n} \Theta_ {n}} - \alpha_ {n} C _ {n, 1} - \beta_ {n} C _ {n, 2} - C _ {n, 3}\tag{32}
$$

for the n-th time slot. Herein, $C _ { n , 1 }$ <sub>1</sub> is the communication cost, $C _ { n , 2 }$ denotes the query cost, and $C _ { n , 3 }$ indicates the actuation availability cost at the AA which depends on the update communication model. However, the cost function in the decision problem’s constraint is assumed to be $c _ { \gamma } ( \gamma _ { n } ) = \gamma _ { n } , \forall n \in \mathbb { N } .$ The parameters used in the simulations are summarized in Table I. In the legends of the plotted figures, we depict the policies at the agents in the form of a tuple, with the first and second elements referring to the policy applied in the SA and the AA, respectively. For an effect-aware policy, we use the notation “E-aware,” while for an effect-agnostic policy, only the modeling process is mentioned in the legend.

## B. Results and Discussion

Fig. 4 illustrates the evolution of the average cumulative effectiveness over time for the push-and-pull model and different agent decision policies. As shown, applying the

TABLE I  
PARAMETERS FOR SIMULATION RESULTS

<table><tr><td>Name</td><td>Symbol</td><td>Value</td></tr><tr><td>E-horizon length</td><td>-</td><td> $1 \times 10^{5}$  [slot]</td></tr><tr><td>D-horizon length</td><td>N</td><td> $4 \times 10^{5}$  [slot]</td></tr><tr><td>Erasure probability in update channel</td><td> $p_{\epsilon}$ </td><td>0.2</td></tr><tr><td>Erasure probability in acknowledgment link</td><td> $p'_{\epsilon}$ </td><td>0.1</td></tr><tr><td>Length of generated update usefulness space</td><td> $|\mathcal{V}|$ </td><td>10</td></tr><tr><td>Length of received update usefulness space</td><td> $|\hat{\mathcal{V}}|$ </td><td>11</td></tr><tr><td>Length of mapped target usefulness space</td><td> $|\hat{\mathcal{V}}_{\text{tgt}}|$ </td><td>11</td></tr><tr><td rowspan="2">Shape parameters for usefulness distribution</td><td>a</td><td>0.3</td></tr><tr><td>b</td><td>0.3</td></tr><tr><td>Maximum truncated AoI</td><td> $\Delta_{\text{max}}$ </td><td>10 [slot]</td></tr><tr><td>Action window width in pull-based model</td><td rowspan="3"> $\Theta_{\text{max}}$ </td><td>1 [slot]</td></tr><tr><td>Action window width in push-and-pull model</td><td>5 [slot]</td></tr><tr><td>Action window width in push-based model</td><td>10 [slot]</td></tr><tr><td>Update transmission cost at n-th slot</td><td> $C_{n,1}$ </td><td>0.1</td></tr><tr><td>Query initiation cost at n-th slot</td><td> $C_{n,2}$ </td><td>0.1</td></tr><tr><td>Actuation availability cost at n-th slot</td><td> $C_{n,3}$ </td><td>0.01</td></tr><tr><td>Maximum discounted cost in decision problem</td><td> $C_{\gamma,\text{max}}$ </td><td>0.08</td></tr><tr><td>Target effectiveness grade</td><td>GoEtgt</td><td>0.6</td></tr><tr><td>Discount factor in CMDP</td><td> $\lambda$ </td><td>0.75</td></tr><tr><td rowspan="2">Convergence accuracy in Algorithm 1</td><td> $\varepsilon_{\mu}$ </td><td> $10^{-4}$ </td></tr><tr><td> $\varepsilon_{\pi}$ </td><td> $10^{-4}$ </td></tr><tr><td>Mixing probability in bisection method</td><td> $\eta$ </td><td>0.5</td></tr><tr><td>Controlled transmission rate (effect-agnostic)</td><td>-</td><td>0.8</td></tr><tr><td>Controlled query rate (effect-agnostic)</td><td>-</td><td>0.8</td></tr></table>

![](images/30727fb097d405b487f266b09cbf38640069ed5405112101dd457d95d9963d70.jpg)  
Fig. 4. Evolution of the average effectiveness accumulated over time in the push-and-pull model.

effect-aware policy in both agents offers the highest effectiveness, where the gap between its performance and the other policies’ performance increases gradually as time passes. Nevertheless, using the other effect-agnostic policies at either or both agents diminishes the effectiveness performance of the system by at least 12% or 36%, respectively. Suppose the SA and the AA apply the effect-aware and Markovian effect-agnostic policies sequentially. In that case, the offered effectiveness is even lower than the scenario in which both agents use periodic effect-agnostic policies. One of the reasons is that the Markovian query initiation misleads the SA in estimating the mapped target usefulness of updates. It is also worth mentioning that throughout the E-horizon from slot 1 to $1 \times 1 0 ^ { 5 }$ , the scenarios where the AA initiates effect-aware queries demonstrate the same performance and are better than the other scenarios. However, in the D-horizon, a performance gap appears and evolves depending on the applied policy at the SA. Therefore, by making effect-aware decisions at both agents based on estimations in the E-horizon and CMDP-based policies in the D-horizon, performance can be significantly improved.

![](images/866be2a443eb499221b108ec806b96816db72cb1a8a57a2a0fbddd1cc899257b.jpg)  
Fig. 5. Average update transmission and query rates for different decision policies in the push-and-pull model.

The bar chart in Fig. 5 shows the average rate of update transmissions from the SA and the consequent actions performed at the AA based on the initiated queries that result in the system’s effectiveness, as depicted in Fig. 4. Interestingly, the scenario where both agents apply the effect-aware policy has lower transmission and action rates compared to the other scenarios, except the ones with Markovian effect-agnostic query policies. However, the number of actions that can be taken for those scenarios with Markovian queries is limited since most updates are received outside the action windows. Figs. 4 and 5 show that using effect-aware policies at both the SA and the AA not only brings the highest effectiveness but also needs lower update transmissions by an average of 11%, saving resources compared to the scenarios that have comparable performances. We also note that although effectaware and periodic query decisions with effect-aware update transmission have almost the same action rate, the effect-aware case leads to more desirable effects or appropriate actions at the endpoint. This results in around 16% higher average cumulative effectiveness, referring to Fig. 4.

Figs. 6(a), 6(b), and 6(c) present the average cumulative GoE provided in the system over $5 \times 1 0 ^ { 5 }$ time slots for the push-and-pull, push- and pull-based communication models, respectively. The corresponding effectiveness at the endpoint for the primary model can be found in Fig. 4. The plots demonstrate that when both agents decide based on effectaware policies, regardless of the update communication model, the highest offered GoE of the system is reached. However, in other scenarios, the performance of some policies exceeds that of others, depending on the update model. For instance, having effect-aware update transmission and Markovian queries shows a 2.52 times higher average GoE for the push-based model than the push-and-pull one. This is because the pushbased model has a larger action window.

![](images/12dd3085e2d86c5afb4244136a3e6aa2d8d5d7a47cf78bffe51ff7f68c88022a.jpg)  
(a)

![](images/40f0ce47b317087f811cfc5ee96ca31c615a3b5d01c196772be58cf605d6867d.jpg)  
(b)

![](images/e08051296957d8d31f6fd67423774d4718f9bceb2a0c26b38af131348759d8c1.jpg)  
(c)  
Fig. 6. Temporal evolution of the average cumulative GoE for the (a) pushand-pull, (b) push-based, and (c) pull-based models.

Besides, comparing Figs. 6(a) and 6(b), the reason that the provided GoE by the effect-aware decisions at both agents is 28% lower for the push-based model compared to the pushand-pull is that the AA has to be available longer, which causes a higher cost. Also, with the pull-based model as in Fig. 6(c), the average GoE within a period is less than the average cost since the AA is only available to act at query instants, significantly reducing the average GoE despite the high update transmission rate. In the pull-based model, however, applying the CMDP-based update transmission decisions at the SA can address this issue with a 16% higher average GoE.

![](images/e20b7a2a8b03a1b19ee2a17393c90e877c5e6adedc5581619dfb88d0b8dcae94.jpg)  
Fig. 7. Average effectiveness versus the action window width in the pushand-pull communication model.

![](images/9595a83e8a4d3a405af47840909e2b1017cbd5138efc8a9ba926701824bfdbb2.jpg)  
Fig. 8. Average effectiveness as a function of the target effectiveness grade in the push-and-pull model.

The trade-off between the average effectiveness and the width of the action window, i.e., $\Theta _ { \mathrm { m a x } } .$ , is shown in Fig. 7 for different decision policies. We see that the system cannot offer notable effectiveness with $\Theta _ { \mathrm { m a x } } = 1 , \mathrm { i . e . }$ , under the pullbased model. However, by expanding the action window width from $\Theta _ { \mathrm { m a x } } = 1$ to 10 [slot], the average effectiveness boosts from its lowest to the highest possible value. Since all policies already reach their best performance before $\Theta _ { \mathrm { m a x } } = 1 0$ , which indicates the push-based model, we can conclude that the push-and-pull model with a flexible action window is more advantageous than the push-based one with a very large fixed window. In addition, the scenario where both agents use effectaware policies outperforms the others for $\Theta _ { \mathrm { m a x } } > 1$ . It is worth mentioning that performance converges to the highest level for sufficiently large widths in the scenarios where the AA initiates Markovian queries. As depicted in Fig. 4, the average cumulative effectiveness of these scenarios visibly rises for $\Theta _ { \mathrm { m a x } } \ge 9$

The interplay between the average effectiveness and the target effectiveness grade, i.e., $\mathrm { G o E _ { \mathrm { t g t } } }$ from Section III-C, is depicted in Fig. 8 for the push-and-pull model and different agent decision policies. Evidently, the average effectiveness under all policies decreases gradually with the increase of the target effectiveness grade and converges to zero for $\mathrm { G o E _ { \mathrm { t g t } } \geq }$ 0.9. Using effect-aware policies at both agents offers the highest effectiveness for medium-to-large target grades, i.e., $\mathrm { G o E } _ { \mathrm { t g t } } \geq 0 . 5 2$ here. However, for lower target grades, the effect-aware and periodic effect-agnostic decisions at the SA and the AA, respectively, result in better performance. This comes at the cost of higher transmission and action rates. Thus, a trade-off emerges between incurred cost and offered effectiveness, where different policies can be applied depending on the chosen cost criterion and the target effectiveness grade.

![](images/4f571568a3dae6edd02f441dfe2d49f6e65f57a51929661d73c1284ebba4d08e.jpg)  
Fig. 9. Comparison between different policies with variable update transmission rates but fixed query rates for effect-agnostic policies.

Fig. 9 depicts the average effectiveness obtained in the system through $5 \times 1 0 ^ { 5 }$ time slots versus the controlled update transmission rate for the push-and-pull model and various agent decision policies. Concerning Section II-B, this controlled rate is related to the effect-agnostic update transmission policies at the SA and denotes the expected number of updates to be communicated within the specified period. Therefore, the performance of the other policies should remain fixed for different controlled transmission rates. Fig. 9 reveals that increasing the controlled update rate increases the offered effectiveness when the SA applies the effect-agnostic policies. However, even at the highest possible rate, subject to the maximum discounted cost, using effect-aware policies at both agents is necessary to ensure the highest average effectiveness, regardless of the controlled transmission rate. As an illustrative example, when the AA initiates effect-aware queries, the effectiveness drops by an average of 38% (43%) if the SA transmits updates based on the periodic (Markovian) effectagnostic policy instead of using the effect-aware one.

In Fig. 10, the plot shows the same trend as Fig. 9, but this time it focuses on the changes in the average effectiveness versus the controlled query rate. Herein, the controlled query rate is dedicated to the scenarios where the AA operates under effect-agnostic policies. The results indicate that the average effectiveness rises with the increase of the controlled query rate for the periodic and Markovian policies. However, the increase in effectiveness is not significant for the latter one. Despite this, even with the highest rates, the effectiveness offered in the course of effect-aware queries is still higher than that of initiating effect-agnostic queries. Therefore, the highest average effectiveness is achieved when both agents make effect-aware decisions, as depicted in Figs. 9 and 10.

![](images/01092dee312e0b1d093bdbb0c119088f931426c995441509dd623e7132abb631.jpg)  
Fig. 10. Comparison between different policies with variable query rates but fixed update transmission rates for effect-agnostic policies.

![](images/967bd5853afd4d9b96850c4345e74dbeac92552707b3f4877576028b058a9393.jpg)  
Fig. 11. Average effectiveness achieved through different policies versus the maximum discounted cost in the push-and-pull model.

In the context of the decision-making problem $\mathcal { P } _ { 2 }$ in (12), altering the maximum discounted cost, i.e., $C _ { \gamma , \mathrm { { m a x } } } ,$ can impact the decisions made by each agent. To study this, we have plotted Fig. 11 for the push-and-pull model under different decision policies. The figure shows that the stricter the cost constraint, the lower the average effectiveness, irrespective of the decision policy. Also, for all cost constraints, the scenario in which both agents use effect-aware policy yields the best performance, whereas the other policies outperform each other under different cost constraints. Due to CMDP-based decisions, the gap between the effectiveness performance of the best scenario and that of the others increases as the constraint decreases until $C _ { \gamma , \mathrm { { m a x } } } = 0 . 1$ , where the SA can transmit all updates, and the AA can initiate queries without restrictions.

According to the CMDP modeled at either agent, modelbased effect-aware policies heavily rely on the conditions of the update and/or E-ACK channels. To evaluate this impact, Fig. 12 illustrates the average effectiveness as a function of the channel erasure probability. For clarity, we assume $p _ { \epsilon } ~ = ~ p _ { \epsilon } ^ { \prime }$ , where $p _ { \epsilon }$ and $p _ { \epsilon } ^ { \prime }$ denote the erasure probabilities in the forward communication and the acknowledgment links, respectively. At lower erasure probabilities, particularly when $p _ { \epsilon } ~ \leq ~ 0 . 5 2$ , employing effect-aware policies at both agents yields the highest average effectiveness. However, as channel conditions worsen, the performance of effect-aware decision-making gradually declines. Notably, when $p _ { \epsilon } \geq 0 . 6 6 .$ the effectiveness of pulling updates using effect-aware policies drops to its lowest levels.

![](images/ed09fabd19fb282970d40959dd02e37e8396367c4fa5ac497d34f7465d9567a5.jpg)  
Fig. 12. Interplay between average effectiveness and erasure probability for both the update and E-ACK channels in the push-and-pull model.

Afterward, we compare the performance provided by model-based agent decisions discussed in Section IV with that of model-free decisions. The latter is based on reinforcement learning (RL), where each agent separately learns to make decisions through direct interaction with the environment. This learning process is modeled under the state (here, observation) spaces, action sets, and rewards according to Section IV-B, without relying on the construction of a predefined model. To derive model-free decisions, we employ a deep Q-network (DQN) and parameterize an approximate value function for every agent within the E-horizon through a multilayer perceptron (MLP), assisted with the experience replay mechanism. The neural network consists of two hidden layers, each with 64 neurons, and is trained using the adaptive moment estimation (Adam) optimizer. The default values for the RL setting are taken from [30], except for the learning rate that is $1 0 ^ { - 4 } .$ , and the discount factor is assumed to be 0.75, as aligned with Table I. In this regard, Fig. 13 depicts the evolution of the average cumulative effectiveness over time for the push-andpull model. The graph compares the performance achieved by model-based agent decisions with that of model-free (RLbased) ones. As shown, the model-based approach outperforms the model-free approach across all decision policies. However, the performance gap is less significant when both agents apply effect-aware policies. Considering the CMDP modeled at both agents, several factors may contribute to the higher effectiveness of the model-based approach, such as the relatively small state space, especially for the modeling at the SA.

Additionally, the length of the E-horizon potentially influences the performance and complexity of both decision-making approaches. To analyze this impact, Fig. 14 demonstrates how the E-horizon length affects the average effectiveness of effect-agnostic and effect-aware policies under both model-based and model-free approaches for the push-and-pull model. The results show that increasing the E-horizon length enhances performance, reaching its peak at an optimal E-horizon length. This optimal length value varies depending on the policy and approach employed. For instance, when both agents employ effect-aware policies, achieving the highest effectiveness requires approximately $1 0 ^ { 2 . 9 }$ and $1 0 ^ { 3 . 7 }$ slots for the model-based and model-free approaches, respectively, with convergence accuracy specified in Table I. In this context, the required E-horizon length serves as a measure of the complexity of the corresponding algorithm for each approach. For the above example, the model-based algorithm (Algorithm 1) achieves a complexity that is 6.31 times lower compared to the model-free DQN algorithm.

![](images/69b1e4045e624f698de7e7aa2e4a5b54c692afbcb4d5db8201241ae7321acf49.jpg)  
Fig. 13. Temporal evolution of average cumulative effectiveness under modelbased and model-free (RL-based) policies in the push-and-pull model.

![](images/84e9ffade2040670eef0d2ffebac1cde248f1fb5efd4ffda7b9030c5020294dc.jpg)

Fig. 14. Impact of E-horizon length on the effectiveness of model-based and model-free (RL-based) policies in the push-and-pull model.  
![](images/1cd5070e758d0f44d08da18573e0d23db8aeed11b428574df4035403879d5c58.jpg)  
(a)

![](images/bdb0cdc4a7c6d97fa574e1bfb0c598fdbb69cad958ca64d9f10a7e7fc415e0d5.jpg)  
(b)  
Fig. 15. Lookup maps for decision-making at the SA with (a) $C _ { \alpha , \mathrm { m a x } } = 0 . 0 6$ and (b) $C _ { \alpha , \mathrm { m a x } } = \mathrm { \bar { 0 } } . 0 8$

## C. Lookup Maps for Agent Decisions

As the modeled CMDPs in Section IV-B have finite states, we can depict optimal mode-based decisions derived in Algorithm 1 via a multi-dimensional lookup map for each decision-making agent. Figs. 15 and 16 illustrate the maps for the SA and the AA, respectively, under different maximum discounted costs. The number of dimensions in a map relies on the number of elements constructing every state of the relevant CMDP, with each dimension assigned to one element. With the lookup map in hand, an agent can make optimal decisions at each slot based on its current state. When comparing the same maps for different maximum discounted costs, the observation emerges that the more stringent the cost constraint is, the narrower the agent decision boundaries become. Thus, the maps could vary by changes in the parameters’ values or goals with different target effectiveness grades. It is noteworthy that in Fig. 16, the maps with $\Theta _ { n } ~ = ~ 1$ represent the pull-based model, while the push-and-pull model converges to the push-based model with $\Theta _ { n } ~ \geq ~ 3$ and $\Theta _ { n } ~ \geq ~ 2$ in Figs. 16(a) and 16(b), respectively.

![](images/2648de7707d8adc39c063808c1c5efb9aeb5d0322ae818cf1b97c23f07bb69ef.jpg)

![](images/2f9eeea2d3504586544e5bcaf7c3abc7d4af3045ff37e177125eb5f06fc5f806.jpg)  
(a)

![](images/72f2461f32f36281a609c80350f691023c66b61eaa808a84742a1ec08d1903b7.jpg)  
(b)  
Fig. 16. Lookup maps for decision-making at the AA with (a) $C _ { \beta , \operatorname* { m a x } } =$ 0.06 and (b) $\bar { C _ { \beta , \mathrm { { m a x } } } } = 0 . 0 8$

We compute an optimal threshold for each element of the state as a decision criterion, given the values of the other elements. Let us consider $\Omega _ { \alpha }$ and $\Omega _ { \beta }$ as the decision criteria at the SA and AA, respectively. To derive the optimal decision $\alpha _ { n } ^ { * }$ at the n-th slot, there are two alternative ways to define the criterion:

$\Omega _ { \alpha }$ is a threshold for the index of the update’s importance rank, i.e., $i \in \mathcal { Z } ,$ for $v _ { n } = \nu _ { i } , \forall \nu _ { i } \in \mathcal { V }$ , given the E-ACK, i.e., $\hat { E } _ { n }$ . Thus, we have

$$
\alpha_ {n} ^ {*} = \mathbb {1} \bigl \{i \geq \Omega_ {\alpha} (\hat {E} _ {n}) | \hat {E} _ {n} \bigr \}.\tag{33}
$$

$\Omega _ { \alpha }$ shows a threshold for the E-ACK given the importance rank of the update, such that

$$
\alpha_ {n} ^ {*} = \mathbb {1} \bigl \{\hat {E} _ {n} \geq \Omega_ {\alpha} (v _ {n})   |   v _ {n} \bigr \}.\tag{34}
$$

For instance in Fig. 15(a), $\Omega _ { \alpha } ( \hat { E } _ { n } = 0 ) = \Omega _ { \alpha } ( \hat { E } _ { n } = 1 ) = 7 ,$ ∀n. Also, $\Omega _ { \alpha } ( v _ { n } = \nu _ { i } ) > 1$ for $i \leq 6$ , while $\Omega _ { \alpha } ( v _ { n } = \nu _ { i } ) = 0$ for $i > 6$ . Applying the same approach, we find the decision criterion $\Omega _ { \beta }$ to obtain $\beta _ { n } ^ { * }$ from three different viewpoints.

## VII. CONCLUSION

We investigated decision-making for enhancing the effectiveness of updates communicated in the end-to-end status update system based on a push-and-pull communication model. To this end, we considered that the SA observes an information source and generates updates, and its transmission controller decides whether to send them to the AA or not. On the other hand, the AA is responsible for acting based on the updates that are successfully received and the queries initiated to accomplish a subscribed goal at the endpoint. After defining the GoE metric, we formulated the decision problem of finding optimal effect-aware policies that maximize the expected discounted sum of the update’s effectiveness subject to cost constraints. Using the dual problem, we cast it to a CMDP solved separately for each agent based on different model components and proposed an iterative algorithm to obtain the decision policies. Our results established that the push-and-pull model, on average, outperforms the push- and pull-based models in terms of energy efficiency and effectiveness, respectively. Furthermore, effect-aware policies at both agents significantly enhance the effectiveness of updates with a considerable difference in comparison to that of periodic and probabilistic effect-agnostic policies used at either or both agents. Finally, we proposed a threshold-based decision policy complemented by a tailored lookup map for each agent that employs effect-aware policies. Future work could explore multi-SA scenarios with varying sensing abilities and the realizations’ time-dependent importance.

## REFERENCES

[1] P. Agheli, N. Pappas, P. Popovski, and M. Kountouris, “Effective communication: When to pull updates?,” in Proc. ICC - IEEE Int. Conf. Commun., Jun. 2024, pp. 183–188.

[2] M. Kountouris and N. Pappas, “Semantics-empowered communication for networked intelligent systems,” IEEE Commun. Mag., vol. 59, no. 6, pp. 96–102, Jun. 2021.

[3] P. Popovski, O. Simeone, F. Boccardi, D. Gund¨ uz, and O. Sahin,¨ “Semantic-effectiveness filtering and control for post-5G wireless connectivity,” J. Indian Inst. Sci., vol. 100, no. 2, pp. 435–443, Apr. 2020.

[4] B. Yin et al., “Only those requested count: Proactive scheduling policies for minimizing effective age-of-information,” in Proc. IEEE INFOCOM Conf. Comput. Commun., Apr. 2019, pp. 109–117.

[5] F. Li, Y. Sang, Z. Liu, B. Li, H. Wu, and B. Ji, “Waiting but not aging: Optimizing information freshness under the pull model,” IEEE/ACM Trans. Netw., vol. 29, no. 1, pp. 465–478, Feb. 2021.

[6] J. Holm et al., “Freshness on demand: Optimizing age of information for the query process,” in Proc. ICC - IEEE Int. Conf. Commun., Jun. 2021, pp. 1–6.

[7] O. T. Yavascan, E. T. Ceran, Z. Cakir, E. Uysal, and O. Kaya, “When to pull data for minimum age penalty,” in Proc. 19th Int. Symp. Model. Optim. Mobile, Ad hoc, Wireless Netw. (WiOpt), Oct. 2021, pp. 1–8.

[8] F. Chiariotti et al., “Query age of information: Freshness in pull-based communication,” IEEE Trans. Commun., vol. 70, no. 3, pp. 1606–1622, Mar. 2022.

[9] M. E. Ildiz, O. T. Yavascan, E. Uysal, and O. T. Kartal, “Query age of information: Optimizing AoI at the right time,” in Proc. IEEE Int. Symp. Inf. Theory (ISIT), Jun. 2022, pp. 144–149.

[10] M. Hatami, M. Leinonen, and M. Codreanu, “AoI minimization in status update control with energy harvesting sensors,” IEEE Trans. Commun., vol. 69, no. 12, pp. 8335–8351, Dec. 2021.

[11] A. Kosta, N. Pappas, and V. Angelakis, “Age of information: A new concept, metric, and tool,” Found. Trends Netw., vol. 12, no. 3, pp. 162–259, 2017.

[12] R. D. Yates, Y. Sun, D. R. Brown, S. K. Kaul, E. Modiano, and S. Ulukus, “Age of information: An introduction and survey,” IEEE J. Sel. Areas Commun., vol. 39, no. 5, pp. 1183–1210, Mar. 2021.

[13] N. Pappas, M. A. Abd-Elmagid, B. Zhou, W. Saad, and H. S. Dhillon, Age of Information: Foundations and Applications. Cambridge, U.K.: Cambridge Univ. Press, 2023.

[14] M. Hatami, M. Leinonen, Z. Chen, N. Pappas, and M. Codreanu, “On-demand AoI minimization in resource-constrained cache-enabled IoT networks with energy harvesting sensors,” IEEE Trans. Commun., vol. 70, no. 11, pp. 7446–7463, Nov. 2022.

[15] G. Stamatakis, N. Pappas, A. Fragkiadakis, N. Petroulakis, and A. Traganitis, “Semantics-aware active fault detection in status updating systems,” IEEE Open J. Commun. Soc., vol. 5, pp. 1182–1196, 2024.

[16] A. Maatouk, M. Assaad, and A. Ephremides, “The age of incorrect information: An enabler of semantics-empowered communication,” IEEE Trans. Wireless Commun., vol. 22, no. 4, pp. 2621–2635, Apr. 2023.

[17] R. L. Stratonovich, “On the value of information,” Izv. USSR Acad. Sci. Tech. Cybern., no. 5, 1965.

[18] R. A. Howard, “Information value theory,” IEEE Trans. Syst. Cybern., vol. SC-2, no. 1, pp. 22–26, Jan. 1966.

[19] P. Agheli, N. Pappas, and M. Kountouris, “Semantic filtering and source coding in distributed wireless monitoring systems,” IEEE Trans. Commun., vol. 72, no. 6, pp. 3290–3304, Jun. 2024.

[20] N. Pappas and M. Kountouris, “Goal-oriented communication for realtime tracking in autonomous systems,” in Proc. IEEE Int. Conf. Auto. Syst. (ICAS), Aug. 2021, pp. 1–5.

[21] J. Luo and N. Pappas, “Semantic-aware remote estimation of multiple Markov sources under constraints,” IEEE Trans. Commun., early access, May 20, 2025, doi: 10.1109/TCOMM.2025.3571950.

[22] D. Bertsekas, Dynamic Programming and Optimal Control, vol. 2. Belmont, MA, USA: Athena Scientific, 2007.

[23] E. Altman, Constrained Markov Decision Processes. Boca Raton, FL, USA: CRC Press, 1999.

[24] M. L. Puterman, Markov Decision Processes: Discrete Stochastic Dynamic Programming. Hoboken, NJ, USA: Wiley, 2014.

[25] R. Bellman, “On the theory of dynamic programming,” Proc. Natl. Acad. Sci., vol. 38, no. 8, pp. 716–719, 1952.

[26] G. Wood, Bisection Global Optimization Methods. Cham, Switzerland: Springer, 2009.

[27] F. J. Beutler and K. W. Ross, “Optimal policies for controlled Markov chains with a constraint,” J. Math. Anal. Appl., vol. 112, no. 1, pp. 236–252, Nov. 1985.

[28] P. Tseng, “Solving H-horizon, stationary Markov decision problems in time proportional to log(H),” Operations Res. Lett., vol. 9, no. 5, pp. 287–297, Sep. 1990.

[29] M. L. Littman, T. Dean, and L. P. Kaelbling, “On the complexity of solving Markov decision problems,” in Proc. Conf. Uncertainty Artif. Intell. (UAI), Jan. 2013, pp. 394–402.

[30] V. Mnih et al., “Human-level control through deep reinforcement learning,” Nature, vol. 518, no. 7540, pp. 529–533, 2015.

![](images/b6564d70316ab581ac5e5c9d7f3aa1cc77996e9f6abdeb2eb6f5b556077c281a.jpg)

Pouya Agheli (Member, IEEE) received the B.Sc. degree in electrical engineering from the University of Tabriz, Iran, in 2018, the M.Sc. degree in communication systems engineering from the Amirkabir University of Technology (Tehran Polytechnic), Iran, in 2021, and the Ph.D. degree in telecommunications engineering from Sorbonne University, France, in 2025. During his Ph.D., he conducted a research internship at Nokia Bell Labs, U.K., in 2024. He is currently a Post-Doctoral Researcher at Orange Innovation, France. At the time of submitting this work, he was with the Communication Systems Department, EURECOM, France. His research interests include the design and optimization of radio resource management and multiple access schemes for next-generation wireless networks, with a particular focus on semantics-aware communications and the integration of learning-based techniques.

![](images/a83147c6799130723f0ef796b4253d6a2d45d330acec2f6b99f04292a6bcce97.jpg)

Nikolaos Pappas (Senior Member, IEEE) received the B.Sc. and M.Sc. degrees in computer science, the B.Sc. degree in mathematics, and the Ph.D. degree in computer science from the University of Crete, Greece, in 2005, 2007, 2012, and 2012, respectively. From 2005 to 2012, he was a Graduate Research Assistant with the Telecommunications and Networks Laboratory, Institute of Computer Science, Foundation for Research and Technology–Hellas, Heraklion, Greece; and a Visiting Scholar with the Institute of Systems Research, University of Maryland at College Park, College Park, MD, USA. From 2012 to 2014, he was a Post-Doctoral Researcher with the Department of Telecommunications, CentraleSupelec, France. He is currently an Associate Professor with the´ Department of Computer and Information Science, Linkoping University,¨ Linkoping, Sweden. His main research interests include the field of wireless¨ communication networks, with an emphasis on semantics-aware communications, energy harvesting networks, network-level cooperation, age of information, and stochastic geometry. He has served as the Symposium Co-Chair for the IEEE International Conference on Communications in 2022. He was the General Chair of the 23rd International Symposium on Modeling and Optimization in Mobile, Ad hoc, and Wireless Networks (WiOpt 2025). He is an Area Editor of the IEEE OPEN JOURNAL OF THE COMMUNICATIONS SOCIETY and an Expert Editor of invited papers of the IEEE COMMUNICA-TIONS LETTERS. He is Associate Editor of four IEEE Transactions journals.

![](images/6c3867e1b221218df48b15035e6cdf7a376a6dcccfcfb0b242930077bbd88d2a.jpg)

Petar Popovski (Fellow, IEEE) received the Dipl.- Ing. and M.Sc. degrees in communication engineering from UKIM, in 1997 and 2000, respectively, and the Ph.D. degree from Aalborg University. He is a Professor at Aalborg University, where he is the Director of the Center of Excellence Classical Communication in the Quantum Era (CLASSIQUE). He holds a position of the Visiting Excellence Chair of the University of Bremen and a Visiting Professor at the University of Sts. Cyril and Methodius (UKIM), Skopje. He authored the book Wireless

Connectivity: An Intuitive and Fundamental Guide (Wiley, 2020). His research interests are in the area of wireless communication and communication theory. He received the technical recognition/achievement award from multiple Technical Committees of the IEEE Communications Society: Smart Grid Communications in 2019, Wireless Communications in 2024, and Satellite and Space Communications in 2025. In addition, he received the ERC Consolidator Grant in 2015, Danish Elite Researcher Award in 2016, the IEEE Fred W. Ellersick Prize in 2016, the IEEE Stephen O. Rice Prize in 2018, Danish Telecommunication Prize in 2020, and the Villum Investigator Grant in 2021. He was a Member at Large at the Board of Governors in IEEE Communication Society and the Chair of the IEEE Communication Theory Technical Committee. He is currently the Editor-in-Chief of IEEE JOURNAL ON SELECTED AREAS IN COMMUNICATIONS.

![](images/9d945fc8b9ee443b252d656d60a7492e69fd98bdd1d03e319422dcbce6512a3c.jpg)

Marios Kountouris (Fellow, IEEE) received the Diploma degree in electrical and computer engineering from the National Technical University of Athens (NTUA), Greece, in 2002, and the M.S. and Ph.D. degrees in electrical engineering from Tel´ ecom Paris, France, in 2004 and 2008,´ respectively. He is currently a Professor at the Communication Systems Department, EURECOM, France, and a Distinguished Researcher (Research Professor) at the Department of Computer Science and Artificial Intelligence and the Andalusian

Research Institute in Data Science and Computational Intelligence (DaSCI), University of Granada, Spain. Prior to his current appointments, he held positions at CentraleSupelec, France; the University of Texas at Austin, USA;´ the Huawei Paris Research Center, France; and Yonsei University, South Korea. He is a fellow of AAIA and an AIIA Fellow, and a Professional Engineer registered with the Technical Chamber of Greece. He was a recipient of the Consolidator Grant from European Research Council (ERC) in 2020 on goal-oriented semantic communication. He has received several awards and distinctions, including the 2022 Blondel Medal, the 2020 IEEE ComSoc Young Author Best Paper Award, the 2016 IEEE ComSoc CTTC Early Achievement Award, the 2013 IEEE ComSoc Outstanding Young Researcher Award for the EMEA Region, the 2012 IEEE SPS Signal Processing Magazine Award, the IEEE SPAWC 2013 Best Paper Award, and the IEEE Globecom 2009 Communication Theory Best Paper Award. He has served as an Editor for IEEE TRANSACTIONS ON WIRELESS COMMUNICATIONS, IEEE TRANSACTIONS ON SIGNAL PROCESSING, and IEEE WIRELESS COMMUNICATIONS LETTERS.

Authorized licensed use limited to: XIDIAN UNIVERSITY. Downloaded on December 03,2026 at 13:33:42 UTC from IEEE Xplore. Restrictions apply.
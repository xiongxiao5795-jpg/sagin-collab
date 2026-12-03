# Semantic-Aware Remote Estimation of Multiple Markov Sources Under Constraints

Jiping Luo , Graduate Student Member, IEEE, and Nikolaos Pappas , Senior Member, IEEE

Abstract—This paper studies the remote estimation of multiple Markov sources over a lossy and rate-constrained channel. Unlike most existing studies that treat all source states equally, we exploit the semantics of information and consider that the remote actuator has different tolerances for the estimation errors. We aim to find an optimal scheduling policy that minimizes the long-term state-dependent costs of estimation errors under a transmission frequency constraint. The optimal scheduling problem is formulated as a constrained Markov decision process (CMDP). We show that the optimal Lagrangian cost follows a piece-wise linear and concave (PWLC) function, and the optimal policy is, at most, a randomized mixture of two simple deterministic policies. By exploiting the structural results, we develop a new intersection search algorithm that finds the optimal policy using only a few iterations. We further propose a reinforcement learning (RL) algorithm to compute the optimal policy without knowing a priori the channel and source statistics. To avoid the “curse of dimensionality” in MDPs, we propose an online low-complexity drift-plus-penalty (DPP) algorithm. Numerical results show that continuous transmission is inefficient, and remarkably, our semantic-aware policies can attain the optimum by strategically utilizing fewer transmissions by exploiting the timing of the important information.

Index Terms—Semantic communications, remote estimation, networked control systems, constrained Markov decision process, Lyapunov optimization, reinforcement learning.

## I. INTRODUCTION

R <sup>EMOTE</sup> <sup>estimation</sup> <sup>of</sup> <sup>stochastic</sup> <sup>processes</sup> <sup>is</sup> <sup>a</sup> <sup>funda-</sup>mental problem in networked control systems (NCSs) [3], [4]. However, such applications confront critical scalability challenges due to the scarcity of communication resources and the immensity of sensory data [5]. Therefore, there is a need to reduce the amount of data communicated between sensors, plants, and actuators. This is often done through various metrics that capture the value of communicating and determine whether a new measurement has a positive impact on the control system [6], [7]. Despite significant research efforts, most existing communication protocols are contextand content-agnostic, leading to inefficient communications and degraded performance [7].

The primary objective has been to minimize the estimation error (i.e., the distortion between the source state at the sensor side and the reconstructed state at the receiver [3], [8], [9], [10], [11]). It indicates that information is valuable when it is accurate. However, in practice, this is not always the case, as the actuator may have different tolerance for estimation errors of different states or in different situations. Consider, for example, a remotely controlled vehicle sending status messages to a central node and following instructions to ensure safe and successful operations. While inaccurate estimates of normal status are somewhat acceptable, estimate errors of emergent messages (e.g., off-track or close to obstacles) can cause significant safety hazards and must be avoided. Therefore, it is essential to factor into the communication process the semantics (i.e., state-dependent significance, context-aware requirements, and goal-oriented usefulness) of status updates and prioritize the information flow efficiently [7], [12].

Information freshness, measured by the Age of Information (AoI), that is, the time elapsed since the newest received update at the destination [13], has recently been employed in NCSs [14], [15], [16], [17], [18], [19]. It implies that status updates are more valuable when they are fresh. However, AoI alone cannot fully characterize the estimation error or meet the requirements of NCSs [17], [18]. For linear time-invariant (LTI) systems, the error covariance, also known as the Value of Information (VoI) [17], is a monotonically non-decreasing function of AoI [8], [9]. For Wiener processes, the discrepancy between the source signal and the newest received sample follows a Gaussian distribution with AoI as its covariance [19]. Although AoI is closely related to estimation error in the above systems, the age-optimal policy is not optimal in minimizing the estimation error [17], [19]. Furthermore, AoI ignores the source evolution and the context of the application.

Several metrics have been introduced to address the shortcomings of AoI and distortion [16], [20], [21], [22], [23], [24]. Age of Incorrect Information (AoII) [20], [21], defined as a composite of distortion and age penalties, captures the cost of not having a correct estimate for some time. State-aware AoI [16], [22] accounts for the state-dependent significance of stochastic processes. A weighted distortion metric, namely Urgency of Information (UoI) [23], incorporates context awareness through adaptive weights. Age of Actuation (AoA) [24] is a more general metric than AoI and becomes relevant when the information is utilized to perform actions in a timely manner. However, these metrics treat different estimation errors equally.

A new semantics-aware metric, namely Cost of Actuation Error (CAE), was first introduced in [4] to account for state-dependent significance. Specifically, the CAE prioritizes information flow according to the significance of states, or more precisely, the potential control risks or costs incurred without correct estimates of these states. The problem of remote estimation of a single discrete-time finite-state Markov source was further studied in [25], [26], [27], and [28]. The work in [25] and [26] analyzed a low-complexity randomized policy that takes probabilistic actions independent of the source evolution and the real-time estimation errors. The optimal policy in resource-constrained systems was presented in [27]. These works consider a single-source scenario, assuming that the source or channel statistics are known a priori. However, acquiring such information before deployment may be costly or even not feasible. Theoretical results regarding the existence and structure of the optimal policy have not been developed.

This paper considers a general case where an agent schedules the update time of multiple sources over a lossy and rate-constrained channel. The system consists of slowly and rapidly evolving sources. We aim to find an optimal schedule to minimize average CAE under a transmission frequency constraint. We identify this problem as a constrained Markov Decision Process (CMDP), which is proven to be computationally prohibitive [29]. Moreover, finding an optimal policy in unknown environments is significantly more complicated.

The main contributions of this paper are as follows:

• We formulate the semantic-aware multi-source scheduling problem as an average-cost CMDP. Then, we relax it as an unconstrained two-layer problem using the Lagrangian technique. Our analysis reveals that the optimal Lagrangian cost is a piece-wise linear and concave (PWLC) function, and the optimal policy is, at most, a randomized mixture of two simple deterministic policies. By exploiting these findings, we develop a new policy search method called intersection search that can find the optimal policy using only a few iterations. We further propose a Q-learning algorithm that learns an optimal policy for unknown source and channel statistics.

• To address the “curse of dimensionality” of MDPs, we propose a low-complexity online policy based on the Lyapunov optimization theorem. We demonstrate that this policy satisfies the transmission frequency constraint and show its near-optimality.

We conduct extensive simulations to validate the performance of the proposed policies. We show that continuous transmission is inefficient and yields minimal (even no) performance gains for the communication goal; instead, transmitting less but more significant information can also lead to an optimal outcome.

The rest of this paper is organized as follows. Sections II and III introduce the system model and formulate the optimal scheduling problem. Section IV presents the main structural results. In Section V, we develop algorithms for both known and unknown environments. Numerical results are provided in Section VII, and we conclude our work in Section VIII.

![](images/8b2c36cd4870e0b107e9dc96234346a36b9cce0ee94a72030f9dc57cf7415c60.jpg)  
Fig. 1. Remote estimation of multiple Markov sources with feedback.

## II. SYSTEM MODEL

## A. System Description

We consider a slotted-time communication system shown in Fig. 1, where the destination remotely tracks the states of multiple stochastic processes for achieving a specific control task. We illustrate each component as follows:

1) Sources: Denote $\mathcal { M } \ = \ \{ 1 , 2 , \dotsc , M \}$ as the index set of the sources. Each source m ∈ M is modeled by a $N _ { m }$ -state homogeneous discrete-time Markov chain (DTMC),<sup>1</sup> $\{ X _ { t } ^ { m } \} _ { t \ge 1 }$ , where $t = 1 , 2 , \ldots$ . is the discrete time index. The slot length is defined as the interval between two successive state changes. The value of $X _ { t } ^ { m }$ is chosen from a finite set $\mathcal { X } ^ { m } = \{ 1 , 2 , \ldots , N _ { m } \}$ . The state transition probabilities of each source m are represented by a stochastic matrix $\mathbf { Q } ^ { m }$ where $\mathbf { Q } _ { i , j } ^ { m } \ = \ \mathbb { P } ( X _ { t + 1 } ^ { m } \ = \ j | X _ { t } ^ { m } \ = \ i )$ is the transition probability from state i to state j between two consecutive time slots. A DTMC is said to be slowly evolving if it tends to stay in the same state across two consecutive time slots, i.e., Q is diagonally dominant. Otherwise, we call it rapidly evolving. We consider both slowly and rapidly evolving sources.

2) Agent: An agent observes the sources’ realizations and decides at the beginning of each time slot which source to sample. After generating a status update of some source, the transmitter sends the packet to the destination over a wireless channel. We assume that only one packet can be sent at a time. Each packet contains the state of the source and a header with two fields: a timestamp and an index. The timestamp shows the generation time of the packet, and the index indicates the source from which the packet is sampled. Thus, the receiver knows exactly each packet’s generation time and origin.

We denote the sampling decision at time t by an integer variable $A _ { t } \in \mathcal { A } = \{ 0 , 1 , \dots , M \}$ , where $A _ { t } = 0$ means no source is selected and the transmitter remains salient, while $A _ { t } = m , m \neq 0$ means taking a sample from source m and transmitting it immediately. In practice, the transmitter can only transmit packets intermittently due to resource constraints and network contentions. So we impose a constraint on the transmission frequency that is no larger than $F _ { \mathrm { m a x } } \in ( 0 , 1 ]$

3) Channel: We consider an unreliable channel with i.i.d. packet drops and (possibly) transmission delays. The channel state $H _ { t }$ is 1 if the packet is successfully decoded at the receiver and 0 otherwise. We assume that the channel state information (CSI) is available only at the destination node. Therefore, the agent does not know whether a status update will reach the destination before a transmission attempt. We define the success transmission probability as $p _ { s } = \mathbb { E } [ H _ { t } ]$ . In this paper, we consider two specific delay cases (see Fig. 2):

![](images/bdb20240aebd1775296c44f5a8e7be6f18ab2e10d29d28667b2150bdc233bb3c.jpg)

![](images/b390e142adaa6b20482df301dece629e103cb9671b243eca5b7bce466ba87012.jpg)  
Fig. 2. An illustration of the zero- and one-delay cases.

• Zero-delay: The time duration of the sampling and transmission process is negligible compared to the slot length $( \mathrm { i . e . }$ , the interval between two successive state changes). A sampled packet reaches its destination immediately after being generated.

• One-delay: A transmission attempt occupies (nearly) one slot length. Thus, the receiver receives an update from the transmitter with a delay of one slot.

We denote zero-delay as $d = 0$ and one-delay as $d = 1$ . While channel delays in practice are more complex and variable, these two cases provide a foundational understanding and allow for analytical tractability. Moreover, many practical systems operate under strict delay constraints, where zeroand one-delay approximations are reasonable. We refer readers to [19] for an analysis of the impact of random delays on distortion and AoI.

4) Receiver: The receiver sends an acknowledgment (ACK) signal to the transmitter after each transmission to indicate the transmission success or failure. We assume that these feedback packets are delivered instantly and error-free. The receiver needs to reconstruct the states of the sources from under-sampled and (possibly) delayed measurements, and then forward them to the controller/actuator for control. We assume that the receiver does not know the sources’ evolution patterns and updates its estimate using the latest received packet, i.e.,

$$
\hat {X} _ {t} ^ {m} = \left\{ \begin{array}{l l} X _ {t - d} ^ {m}, & \text { if } A _ {t - d} = m, H _ {t - d} = 1, d = 0, 1, \\ \hat {X} _ {t - 1} ^ {m}, & \text { otherwise }. \end{array} \right.\tag{1}
$$

5) Cost of Actuation Error: Let $S _ { t }$ denote the system state of the MDP. As shown in Fig. 2, the agent observes the sources’ states $X _ { t } = ( X _ { t } ^ { 1 } , \ldots , \bar { X } _ { t } ^ { M } )$ at the beginning of time slot t and then makes a decision $A _ { t }$ based on the available information. In the zero-delay case, the agent has access to the previously reconstructed state $\hat { X } _ { t - 1 }$ , but does not know $\hat { X } _ { t }$ at the time of decision-making. Therefore, the system state for the zero-delay case is defined as $\boldsymbol { S _ { t } } = \left( \boldsymbol { X } _ { t } , \boldsymbol { \hat { X } _ { t - 1 } } \right)$ . In contrast, in the one-delay case, the feedback signal was received at the end of slot $t - 1$ , and the receiver will update its estimate at the beginning of slot t using either $X _ { t - 1 } ~ \mathrm { o r } ~ \hat { X } _ { t - 1 }$ . Therefore the agent knows $\hat { X } _ { t }$ when making the decision $A _ { t }$ . So we define $S _ { t } = ( X _ { t } , \hat { X } _ { t } )$ for the one-delay case. We also define the state of subsystem m at time t as $S _ { t } ^ { m } = ( X _ { t } ^ { m } , \hat { X } _ { t - 1 } ^ { m } )$ for zero-delay case and $S _ { t } ^ { m } = ( X _ { t } ^ { m } , \hat { X } _ { t } ^ { m } )$ for one-delay case.

The discrepancy between the source realizations and the reconstructed states can cause actuation errors. In practice, some source states are more important than others, and thus some actuation errors may have a larger impact than others. Let $\delta _ { i , j } ^ { m } \triangleq \delta ^ { m } ( X ^ { m } = i , \hat { X } ^ { m } = j )$ denote the potential control cost of the sub-system m being at state $s ^ { m } = ( i , j )$ , where $\delta ^ { m } : \mathcal { X } ^ { m } \times \mathcal { X } ^ { m } \to \mathbb { R } _ { \ge 0 }$ is a pre-determined non-commutative function<sup>2</sup> capturing state-dependent significance of estimation errors [4]. Then, the cost of actuation error (CAE) of taking an action in a certain system state is defined as the weighted sum of all subsystems’ control costs

$$
c (S _ {t}, A _ {t}, S _ {t + 1}) = \sum_ {m \in \mathcal {M}} \omega_ {m} \delta^ {m} (X _ {t + d} ^ {m}, \hat {X} _ {t + d} ^ {m}),\tag{2}
$$

where $\omega _ { m }$ represents the relative significance of source m.

Remark 1: The cost function (2) depends on the subsequent system state, so the agent can only evaluate the effectiveness of transmission attempts after receiving feedback packets. It implies that the agent should know a priori the expected CAE of taking an action in a certain state. Therefore, the agent must consider several factors in the decision-making process, such as the weight $( \omega _ { m } ) ,$ , the channel conditions (d and $p _ { s } ) ,$ the source evolution pattern $( \mathbf { Q } ^ { m } )$ , and the system resource constraint $( F _ { \operatorname* { m a x } } )$ to make more informed decisions.

Remark 2: It is worth mentioning that, although the cost function in (2) is decomposable, the results in this paper extend automatically to coupled collective costs. For example, in collaborative beamforming [33], each transmitter compensates for its channel phase offsets using up-to-date channel knowledge such that the received signals from different transmitters add up coherently at the receiver to improve the overall beamforming gain. In this context, the discrepancy between the true channel phase $X ( t )$ and the estimated state ${ \hat { X } } ( t )$ leads to incorrect phase adjustments and performance losses.

## B. Performance Measures

At each time t, the information available at the agent is $I _ { t } =$ $\left( S _ { 1 : t } , { A _ { 1 : t - 1 } } \right)$ . Let $\mathcal { T } _ { t }$ and S denote the set of all information leading up to time t and the system state space, respectively. A decision rule is a function that maps the information set into the set of probability distributions on the action space, that is $\pi _ { t } : { \mathcal { T } } _ { t } \to { \mathcal { P } } ( { \mathcal { A } } )$ . A decision rule is said to be Markovian if it depends only on the current system state, that is $\pi _ { t } : S $ $\mathcal { P } ( A )$ . Moreover, a decision rule is deterministic if it chooses a unique action in each state, i.e., $\pi _ { t } : { \mathcal { S } }  A$

A policy $\pi = \{ \pi _ { t } \} _ { t = 1 } ^ { \infty }$ is a sequence of decision rules. We call a policy stationary if the mapping $\pi _ { t }$ does not depend on t. The taxonomy of decision rules leads to three classes of policies, ranging in generality from stationary Markovian deterministic (MD), stationary Markovian randomized (MR), to non-stationary and/or history-dependent. We denote these classes of policies as $\Pi ^ { \mathrm { M D } } , \Pi ^ { \mathrm { M R } }$ , and Π, respectively.

At each time t, the system incurs two costs: an actuation cost defined in (2), and a transmission cost given by

$$
f \left(S _ {t}, A _ {t}\right) = \mathbb {1} \left(A _ {t} \neq 0\right).\tag{3}
$$

We define the limsup<sup>3</sup> average CAE of a policy $\pi \in \Pi$ by

$$
C _ {s} (\pi) \triangleq \operatorname * {l i m s u p} _ {T \to \infty} \frac {1}{T} \sum_ {t = 1} ^ {T} \mathbb {E} ^ {\pi} \bigg [ c (S _ {t}, A _ {t}, S _ {t + 1}) \bigg | S _ {1} = s \bigg ],\tag{4}
$$

where $\mathbb { E } ^ { \pi }$ represents the conditional expectation, given that policy π is employed with initial state $s \in S$ . Similarly, the average transmission cost can be defined as

$$
F _ {s} (\pi) \triangleq \operatorname * {l i m s u p} _ {T \to \infty} \frac {1}{T} \sum_ {t = 1} ^ {T} \mathbb {E} ^ {\pi} \bigg [ f (S _ {t}, A _ {t}) \bigg | S _ {1} = s \bigg ].\tag{5}
$$

## C. System Dynamics

Let $P : \mathcal { S } \times \mathcal { A }  \mathcal { S }$ denote the system transition function, where $P ( s ^ { \prime } | s , a ) : = \mathbb { P } ( S _ { t + 1 } = s ^ { \prime } | S _ { t } = s , A _ { t } = a )$ is the probability that the system state becomes $s ^ { \prime }$ at time $t + 1$ when the agent chooses action a in state s at time t. For a given sampling decision, each subsystem $m \in { \mathcal { M } }$ evolves independently. Thus, we have

$$
P (s ^ {\prime} | s, a) = \prod_ {m \in \mathcal {M}} P ^ {m} (s ^ {\prime} (m) | s (m), a),\tag{6}
$$

where $P ^ { m }$ is the transition function of subsystem m, given by P<sup>m</sup>(s<sup>0</sup>(m)|s(m), a)

$$
= \left\{ \begin{array}{l l} \mathbf {Q} _ {i, k} ^ {m} p _ {s}, & \text {if a = m,s(m) = (i,j), s^{\prime} (m) = (k,i)}, \\ \mathbf {Q} _ {i, k} ^ {m} p _ {f}, & \text {if a = m,s(m) = (i,j), s^{\prime} (m) = (k,j)}, \\ \mathbf {Q} _ {i, k} ^ {m}, & \text {if a = m,s(m) = (i,i), s^{\prime} (m) = (k,i)}, \\ \mathbf {Q} _ {i, k} ^ {m}, & \text {if a\neq m,s(m) = (i,j), s^{\prime} (m) = (k,j)}, \\ \mathbf {Q} _ {i, k} ^ {m}, & \text {if a\neq m,s(m) = (i,i), s^{\prime} (m) = (k,i)}, \\ 0, & \text {otherwise}, \end{array} \right.\tag{7}
$$

where $p _ { f } = 1 - p _ { s } , i , j , k \in \mathcal { X } ^ { m } , i \ne j$ . Note that Eq. (7) is common for both zero- and one-delay cases.

## III. PROBLEM FORMULATION AND ANALYSIS

## A. CMDP Formulation

We aim to find a policy π in space Π that minimizes the average CAE while satisfying a transmission frequency constraint. We can formulate this as an optimization problem

$$
\mathcal {P} _ {\mathrm{CMDP}}: \inf _ {\pi \in \Pi} C _ {s} (\pi), \text { s.t. } F _ {s} (\pi) \leq F _ {\max}.\tag{8}
$$

The above problem is essentially an average-cost constrained Markov Decision Process (CMDP), which is, however, challenging to solve since it imposes a global constraint that involves the entire decision-making process. Notably, this transmission frequency constraint can enhance system scalability. In large-scale systems, sources can be grouped into smaller clusters, each utilizing only a small portion of the spectrum resource. This approach reduces resource contention and allows the system to scale more effectively.

Definition 1: (Globally Feasible Policy) A policy π is called globally feasible, or simply, feasible, if it satisfies the transmission constraint for all initial states, i.e., $F _ { s } ( \pi ) \leq F _ { \operatorname* { m a x } }$ for all initial state $s \in S .$

Definition 2: (Constrained Optimal Policy) Any feasible policy that attains $C _ { s } ^ { * } = \operatorname* { i n f } _ { \pi \in \Pi } C _ { s } ( \pi )$ for each $s \in \mathcal { S }$ is termed a (constrained) optimal policy.

## B. Average Costs of Stationary Policies

There is no loss of optimality in restricting attention to stationary policies [35, Proposition 6.2.3]. Under a stationary Markovian policy π, the induced stochastic process $\{ S _ { t } \} _ { t \ge 1 }$ is a time-homogeneous Markov chain with transition matrix $\mathbf { P } ( \pi )$ . The $( s , s ^ { \prime } )$ -th entry of $\mathbf { P } ( \pi )$ is given by

$$
\mathbf {P} _ {s, s ^ {\prime}} (\pi) = \left\{ \begin{array}{l l} P (s ^ {\prime} | s, \pi (s)), & \text { if } \pi \in \Pi^ {\mathrm{MD}}, \\ \sum_ {a \in \mathcal {A}} P (s ^ {\prime} | s, a) \pi (a | s), & \text { if } \pi \in \Pi^ {\mathrm{MR}}. \end{array} \right.\tag{9}
$$

Since $\mathbf { P } ( \pi )$ is stationary, the probability of the system transitioning to state $s ^ { \prime }$ at time t, given an initial state of s, can be represented as $\mathbf { P } _ { s , s ^ { \prime } } ^ { t - 1 } ( \pi )$

To simplify notation, we denote the expected CAE of a policy $\pi \in \Pi ^ { \mathrm { M R } }$ in state s as

$$
\boldsymbol {c} ^ {\pi} (s) = \left\{ \begin{array}{l l} \sum_ {s ^ {\prime} \in \mathcal {S}} c (s, \pi (s), s ^ {\prime}) P (s ^ {\prime} | s, \pi (s)), & \text { if } \pi \in \Pi^ {\mathrm{MD}}, \\ \sum_ {s ^ {\prime} \in \mathcal {S}} \sum_ {a \in \mathcal {A}} c (s, a, s ^ {\prime}) P (s ^ {\prime} | s, a) \pi (a | s), & \text { if } \pi \in \Pi^ {\mathrm{MR}}. \end{array} \right. \tag {13}
$$

Similarly, the expected transmission cost in state s is

(10)

$$
\boldsymbol {f} ^ {\pi} (s) = \left\{ \begin{array}{l l} f (s, \pi (s)), & \text { if } \pi \in \Pi^ {\mathrm{MD}}, \\ \sum_ {a \in \mathcal {A}} f (s, a) \pi (a | s), & \text { if } \pi \in \Pi^ {\mathrm{MR}}. \end{array} \right.\tag{11}
$$

Then, the average costs can be rewritten as

$$
C _ {s} (\pi) = \sum_ {s ^ {\prime} \in \mathcal {S}} \mathbf {P} _ {s, s ^ {\prime}} ^ {*} (\pi) \boldsymbol {c} ^ {\pi} (s ^ {\prime}),\tag{12}
$$

$$
F _ {s} (\pi) = \sum_ {s ^ {\prime} \in \mathcal {S}} \mathbf {P} _ {s, s ^ {\prime}} ^ {*} (\pi) \pmb {f} ^ {\pi} (s ^ {\prime}),\tag{13}
$$

where $\begin{array} { r } { \mathbf { P } ^ { * } ( \pi ) ~ = ~ \operatorname* { l i m } _ { T  \infty } \frac { 1 } { T } \sum _ { t = 1 } ^ { T } \mathbf { P } ^ { t - 1 } ( \pi ) } \end{array}$ is the limiting matrix.<sup>4</sup>

In average cost problems, the limiting behavior of $\mathbf { P } ( \pi )$ is fundamental. When $\mathbf { P } ( \pi )$ is unichain, that is, it has a single recurrent class R and a set $\tau$ of transient state, the limiting matrix $\mathbf { P } ^ { * } ( \pi )$ has equal rows and satisfies [34, Theorem A.4]

$$
\mathbf {P} _ {s, s ^ {\prime}} ^ {*} (\pi) = \left\{ \begin{array}{l l} \boldsymbol {\nu} (s ^ {\prime}), & s ^ {\prime} \in \mathcal {R}, \\ 0, & s ^ {\prime} \in \mathcal {T}, \end{array} \right.
$$

(14)

where ν is the stationary distribution of $\mathcal { R }$ . Consequently, the average CAE and the average transmission cost are independent of initial states, i.e., $C ( \pi ) = C _ { s } ( \pi ) , F ( \pi ) = F _ { s } ( \pi )$ for all $s \in \mathcal { S }$ . When $\tau = \emptyset$ , then $\mathbf { P } ( \pi )$ is recurrent, and the average costs satisfy $C ( \pi ) = \nu ^ { \mathrm { T } } c ^ { \pi }$ and $F ( \pi ) = \nu ^ { \mathrm { T } } f ^ { \pi }$

## C. Source-Agnostic Policy

Before discussing the constrained optimal policy, we first examine a special subclass of stationary randomized policies, termed source-agnostic (SA) policy. At each time $t ,$ the $\mathtt { S A }$ policy takes probabilistic actions independent of source states. Specifically, it selects each source m with a fixed probability $f _ { m }$ , where $\sum _ { m \in \mathcal { M } } f _ { m } \leq F _ { \operatorname* { m a x } }$ . The transition matrix of each subsystem m of an $\mathtt { S A }$ policy $\pi _ { \mathrm { s a } }$ is given by

$$
\begin{array}{l l} \mathbf {P} _ {s (m), s ^ {\prime} (m)} ^ {m} (\pi_ {\mathrm{sa}}) = \\ \left\{ \begin{array}{l l} \mathbf {Q} _ {i, k} ^ {m} f _ {m} p _ {s}, & \text { if } s (m) = (i, j), s ^ {\prime} (m) = (k, i), \\ \mathbf {Q} _ {i, k} ^ {m} (1 - f _ {m} p _ {s}), & \text { if } s (m) = (i, j), s ^ {\prime} (m) = (k, j), \\ \mathbf {Q} _ {i, k} ^ {m}, & \text { if } s (m) = (i, i), s ^ {\prime} (m) = (k, i), \\ 0, & \text { otherwise }, \end{array} \right. \end{array}\tag{15}
$$

where $i , j , k \in \mathcal { X } ^ { m } , i \neq j$ . The system’s transition matrix is

$$
\mathbf {P} _ {s, s ^ {\prime}} (\pi_ {\mathrm{sa}}) = \prod_ {m \in \mathcal {M}} \mathbf {P} _ {s (m), s ^ {\prime} (m)} ^ {m} (\pi_ {\mathrm{sa}}).\tag{16}
$$

The following result shows that the Markov chain induced by an SA policy is recurrent and aperiodic. This result is useful in proving the theorems in Section IV and Section VI.

Proposition 1: Suppose $\mathbf { Q } ^ { m }$ is irreducible and $0 < f _ { m } <$ $F _ { \mathrm { m a x } } .$ . Then $\mathbf { P } ^ { m } ( \pi _ { s a } )$ forms a recurrent and aperiodic chain.

Proof: Since the self-transition probability of each state in ${ \mathcal { S } } ^ { m }$ is positive, i.e., $\mathbf { P } _ { s , s } ^ { m } ( \pi _ { \mathrm { { s a } } } ) > 0 , \forall s \in \mathcal { S } ^ { m }$ , then $\mathbf { P } ^ { m } ( \pi _ { \mathrm { { s a } } } )$ is aperiodic. To prove the recurrence of $\mathbf { P } ^ { m } ( \pi _ { \mathrm { { s a } } } )$ , we need to show that every state $s \in S ^ { m }$ communicates with every other state $s ^ { \prime } \in \mathcal { S } ^ { m } \backslash \{ s \}$ [36, Chapter 4]. Suppose the chain is at state $s = ( i , j )$ , it can change to state $s ^ { \prime } = ( k , j )$ with a positive probability $\mathbf { Q } _ { i , k } ^ { m } \big ( 1 - f _ { m } p _ { s } \big )$ . Then, the chain can access state $s ^ { \prime \prime } = ( l , k )$ with a probability of $\mathbf { Q } _ { k , l } ^ { m } f _ { m } p _ { s } . \ s _ { 0 } , s ^ { \prime \prime }$ is accessible from s. Likewise, we can show that s is accessible from $s ^ { \prime \prime } .$ Hence, s communicates with $s ^ { \prime \prime } .$ . This holds for any $s , s ^ { \prime \prime } \in S ^ { m }$ , which completes the proof.

Corollary 1: It follows from Proposition 1 that $\mathbf { P } ( \pi _ { s a } )$ is recurrent and aperiodic.

## IV. MAIN RESULTS

In this section, we show the existence and structure of a constrained optimal policy. We first relax the original CMDP as an unconstrained Lagrangian MDP with a multiplier $\lambda \geq 0$ termed $\mathcal { P } _ { \mathrm { L } \mathrm { { - } M D P } } ^ { \lambda }$ . Theorem 1 shows that the Lagrangian MDP for any given $\lambda \geq 0$ is communicating and the corresponding λ-optimal policy is stationary deterministic. We use relative value iteration to solve $\mathcal { P } _ { \mathrm { L } \mathrm { { - } M D P } } ^ { \lambda }$ and show its convergence in Proposition 2. Proposition 3 shows some important properties of the cost functions, based on which we establish the structure of an optimal policy in Theorem 2.

## A. The Lagrangian MDP

Now we derive the structure of an optimal policy based on the Lagrangian technique [29]. We start with rewriting $\mathcal { P } _ { \mathrm { C M D P } }$ in its Lagrangian form. The Lagrangian average cost of a policy π with multiplier $\lambda \geq 0$ is defined as

$$
\begin{array}{l} \mathcal {L} _ {s} ^ {\lambda} (\pi) \triangleq \operatorname * {l i m s u p} _ {T \to \infty} \frac {1}{T} \sum_ {t = 1} ^ {T} \mathbb {E} ^ {\pi} \big [ l ^ {\lambda} (S _ {t}, A _ {t}, S _ {t + 1}) | S _ {1} = s \big ] \\ = C _ {s} (\pi) + \lambda F _ {s} (\pi), \end{array}\tag{17}
$$

where the Lagrangian instantaneous cost, $l ^ { \lambda } ( s , a , s ^ { \prime } )$ , is

$$
l ^ {\lambda} (s, a, s ^ {\prime}) = c (s, a, s ^ {\prime}) + \lambda f (s, a).\tag{18}
$$

Given any $\lambda \geq 0 .$ , define the unconstrained Lagrangian MDP

$$
\mathcal {P} _ {\mathrm{L-MDP}} ^ {\lambda}: \inf _ {\pi \in \Pi} \mathcal {L} _ {s} ^ {\lambda} (\pi).\tag{19}
$$

The above problem is a standard MDP with an average cost criterion. We note that the case $\lambda = 0$ corresponds to the trivial case where the constraint in (8) is not active.

The Lagrangian approach thereafter solves the following two-layer unconstrained “sup-inf” problem [29]:

$$
\sup _ {\lambda \geq 0} \inf _ {\pi \in \Pi} \mathcal {L} _ {s} ^ {\lambda} (\pi) - \lambda F _ {\max}.\tag{20}
$$

The inner layer solves a standard MDP with a fixed multiplier, while the outer layer searches for the largest multiplier that produces a feasible policy. In the rest of the paper, we shall refer to $\mathcal { P } _ { \mathrm { L } \mathrm { - } \mathrm { M D P } } ^ { \lambda }$ as the inner problem since $\lambda F _ { \mathrm { m a x } }$ is constant.

In what follows we show that for any $\lambda \geq 0$ and $F _ { \mathrm { m a x } } \in$ $( 0 , 1 ]$ , there exists an unconstrained optimal policy for the inner problem, that is stationary and Markovian deterministic. We show in Section IV-B the structural results of Lagrangian MDPs, based on which the supremum of the outer problem can be easily achieved. It is known that the duality gap, defined as the difference between the optimal values obtained in problems (8) and (20), is generally non-zero. An important consequence of Theorem 2 is that our approach leads to a constrained optimal policy, i.e., achieving zero duality gap.

Definition 3: (λ-optimal policy) A policy π is called λ-optimal if it solves $\mathcal { P } _ { L - M D P } ^ { \lambda }$ for a given multiplier λ and the average costs $\mathcal { L } ^ { \lambda } , C ^ { \lambda }$ , and $F ^ { \lambda }$ are independent of initial states.

Theorem 1: For any given $\lambda \geq 0 ,$ there exists a vector $h ^ { \lambda }$ that satisfies the following Bellman’s optimality equation:

$$
\mathcal {L} ^ {\lambda} + \boldsymbol {h} ^ {\lambda} (s) = \min _ {a \in \mathcal {A}} \sum_ {s ^ {\prime} \in \mathcal {S}} P (s ^ {\prime} | s, a) \left(l ^ {\lambda} (s, a, s ^ {\prime}) + \boldsymbol {h} ^ {\lambda} (s ^ {\prime})\right),\tag{21}
$$

for all $s \in S .$ . The quantities ${ \mathcal { L } } ^ { \lambda } , F ^ { \lambda } { \mathrm { ; } }$ , and $C ^ { \lambda }$ are independent of initial states. Furthermore, the λ-optimal policy belongs to $\dot { \Pi } ^ { M D }$ and can be obtained by

$$
\pi_ {\lambda} ^ {*} (s) = \underset {a \in \mathcal {A}} {\arg \min} \sum_ {s ^ {\prime} \in \mathcal {S}} P (s ^ {\prime} | s, a) \bigl (l ^ {\lambda} (s, a, s ^ {\prime}) + \boldsymbol {h} ^ {\lambda} (s ^ {\prime}) \bigr).\tag{22}
$$

Proof: According to [34, Theorem 8.3.2] and [37, Chapter 4.2], it is sufficient to show that the transition kernel P is (weakly) communicating. By [34, Proposition 8.3.1], this holds if there exists a randomized stationary policy that induces a recurrent chain. Clearly, the SA policy satisfies this condition (see Proposition 1), which completes the proof.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 1 RVI for Solving $\mathcal{P}_{\mathrm{L-MDP}}^{\lambda}$

Input: λ, c, f, P, ε
Output: πλ*, Fλ, Cλ, Lλ

1 s_ref = 0, v0 = $\tilde{v}^0$ = 0 for all s ∈ S
2 for k = 1, 2, ... do
3    for each s ∈ S do
4    UPDATE v^k, $\tilde{v}^k$ using (23)-(24).
5    end
6    if ||v^k - v^{k-1}||_∞ &lt; ε then
7    for each s ∈ S do
8    COMPUTE πλ* using (22) with h^λ = $\tilde{v}^k$.
9    end
10    COMPUTE average costs using (25)-(27).
11    return πλ*, F^λ, C^λ, L^λ
12    end
13 end
</div>

We can use the relative value iteration (RVI) [34, Section 8.5.5] to solve $\mathcal { P } _ { \mathrm { L } \mathrm { { - } M D P } } ^ { \lambda }$ for any given $\lambda ~ \geq ~ 0$ , as shown in Algorithm 1. Let $s _ { \mathrm { r e f } } \ \in \ S$ denote an arbitrarily chosen reference state, $v ^ { k }$ and $\tilde { v } ^ { k }$ denote the value function and the relative value function for iteration $k ,$ respectively. In the beginning, we set ${ \pmb v } ^ { 0 } = \tilde { { \pmb v } } ^ { 0 } = { \pmb 0 }$ . Then, for each $k \geq 1$ , the RVI updates the value functions as follows:

$$
\boldsymbol {v} ^ {k + 1} (s) = \min _ {a \in \mathcal {A}} \sum_ {s ^ {\prime} \in \mathcal {S}} P (s ^ {\prime} | s, a) \left(l ^ {\lambda} (s, a, s ^ {\prime}) + \tilde {\boldsymbol {v}} ^ {k} (s ^ {\prime})\right),\tag{23}
$$

$$
\tilde {\boldsymbol {v}} ^ {k + 1} (s) = \boldsymbol {v} ^ {k + 1} (s) - \boldsymbol {v} ^ {k + 1} (s _ {\text { ref }}).\tag{24}
$$

As stated in Proposition 2 below, the sequences $\{ \boldsymbol { v } ^ { k } \} _ { k \geq 0 }$ and $\{ \tilde { \boldsymbol { v } } ^ { k } \} _ { k \geq 0 }$ converge to $v ^ { * }$ and $h ^ { \lambda }$ , respectively. Then, the λ-optimal policy can be obtained by solving (22), and the average costs are obtained as

$$
C ^ {\lambda} = \sum_ {s \in \mathcal {S}} \boldsymbol {\nu} ^ {\pi_ {\lambda} ^ {*} (s)} \boldsymbol {c} ^ {\pi_ {\lambda} ^ {*} (s)},\tag{25}
$$

$$
F ^ {\lambda} = \sum_ {s \in \mathcal {S}} \boldsymbol {\nu} ^ {\pi_ {\lambda} ^ {*} (s)} \boldsymbol {f} ^ {\pi_ {\lambda} ^ {*} (s)},\tag{26}
$$

$$
\mathcal {L} ^ {\lambda} = C ^ {\lambda} + \lambda F ^ {\lambda},\tag{27}
$$

where $\nu ^ { \pi _ { \lambda } ^ { * } }$ is the stationary distribution of $\mathbf { P } ( \pi _ { \lambda } ^ { * } )$ , and $\nu ^ { \pi _ { \lambda } ^ { * } } ( s )$ can be interpreted as the fraction of time the system is in s.

Proposition 2: For any $\lambda \geq 0 ,$ , the sequences $\{ \pmb { v } ^ { k } \} _ { k \geq 0 } g e n -$ erated by Eqs. $( 2 3 ) ‐ ( 2 4 )$ convergences, i.e., lim $\boldsymbol { k } \to _ { \infty } \boldsymbol { v } ^ { k } \to \boldsymbol { v } ^ { * }$ Moreover, $\mathcal { L } ^ { \lambda } = v ^ { * } ( s _ { r e f } )$ and $\bar { \pmb { h } ^ { \lambda } } = \pmb { v } ^ { * } - \pmb { v } ^ { * } ( s _ { r e f } )$ is a solution to (21).

Proof: A sufficient condition for the convergence of the RVI is the recurrence and aperiodicity of the Markov chain induced by optimal stationary policies [37, Proposition 4.3.2], [35, Proposition 6.6.3]. The recurrence of the optimal policy follows directly from Theorem 1. Moreover, the self-transition probabilities satisfy $P ( s | s , a ) > 0$ for any $s \in S$ and $a \in { \mathcal { A } }$ Therefore, aperiodicity can always be achieved.

## B. Structure of the Optimal Policy

Until now, we have shown the existence of an optimal deterministic policy for the inner problem. In the following, we show that there exists a constrained optimal policy that is in no case more complex than a randomized mixture of two deterministic policies. Before stating that, we first present some important properties of the cost functions $\mathcal { L } ^ { \lambda } , C ^ { \lambda }$ , and $F ^ { \lambda }$ . These properties provide the basis for solving the outer problem in (20).

Proposition 3: $\mathcal { L } ^ { \lambda }$ is a piecewise linear, concave, and monotonically increasing function of λ. $F ^ { \lambda } ( C ^ { \lambda } )$ is piece-wise constant, monotonically non-increasing (non-decreasing).

Proof: The monotonicity of $\mathcal { L } ^ { \lambda }$ and $F ^ { \lambda }$ is demonstrated in [38, Lemma 3.1] and [39, Lemma 3.5]. It remains to show that $\mathcal { L } ^ { \lambda }$ is piecewise-linear and concave (PWLC) and $F ^ { \lambda } ( C ^ { \lambda } )$ is piecewise constant. We give a proof by induction based on the recursion (23)-(24). Since $l ^ { \lambda } ( s , a , s ^ { \prime } ) = c ( s , a , s ^ { \prime } ) +$ $\lambda f ( s , a )$ is a linear function, then for all $s \in \mathcal { S } \ v ^ { 1 } ( s ) \ =$ min $\begin{array} { r } { \mathfrak { i } _ { a \in \mathcal { A } } \sum _ { s ^ { \prime } \in \mathcal { S } } P ( s ^ { \prime } | s , a ) l ^ { \lambda } ( s , a , s ^ { \prime } ) } \end{array}$ is a PWLC function of λ. Then, the function $\tilde { \boldsymbol { v } } ^ { 1 } ( s ) = \boldsymbol { v } ^ { 1 } ( s ) - \boldsymbol { v } ^ { 1 } ( s _ { \mathrm { r e f } } )$ is also PWLC. Assume the following induction hypothesis: $\tilde { \boldsymbol { v } } ^ { k } ( s )$ is PWLC for all $s \in S$ . Consequently, $\begin{array} { r l } { \sum _ { s ^ { \prime } \in \mathcal { S } } \overset { \cdot } { P } ( s ^ { \prime } | s , a ) \tilde { \pmb { v } } ^ { k } ( s ^ { \prime } ) } \end{array}$ is PWLC since the summation of PWLC functions is PWLC. It follows that $\begin{array} { r } { { \pmb v } ^ { k + 1 } ( s ) = \operatorname* { m i n } _ { a \in \mathcal { A } } \sum _ { s ^ { \prime } \in \mathcal { S } } P ( s ^ { \prime } | s , a ) ( l ^ { \lambda } ( s , a , s ^ { \prime } ) + } \end{array}$ $\tilde { \boldsymbol { v } } ^ { k } ( s ^ { \prime } ) )$ is still PWLC since the min of PWLC functions is PWLC. By Proposition 2, $v ^ { k }$ converges to a vector $v ^ { * }$ Consequently, ${ \mathcal { L } } ^ { \lambda } = { \pmb { v } } ^ { * } ( s _ { \mathrm { r e f } } )$ is PWLC. $F ^ { \lambda }$ is the derivative of $\mathcal { L } ^ { \lambda }$ , so it is piecewise constant.

Definition 4: $( \gamma$ value) By the monotonicity of $F ^ { \lambda }$ and $\mathcal { L } ^ { \lambda }$ the solution to the outer problem in (20) can be defined by

$$
\gamma \triangleq \inf \{\lambda : \lambda \geq 0, F ^ {\lambda} \leq F _ {\max} \}.\tag{28}
$$

Proposition 4: For any $F _ { \mathrm { m a x } } \in ( 0 , 1 ] ,$ , the unconstrained problem in (20) always returns a solution, that is $0 \leq \gamma < \infty$

Proof: Suppose that the assertion of the Lemma is false. Then $\gamma = \infty$ and $F ^ { \lambda } > F _ { \operatorname* { m a x } }$ for all $\lambda \geq 0$ . Consequently, $\mathcal { L } ^ { \lambda } \ = \ C ^ { \lambda } + \lambda F ^ { \lambda } \ > \ C ^ { \lambda } + \lambda F _ { \operatorname* { m a x } }$ . On the other hand, we can construct an SA policy $\pi _ { \mathrm { s a } }$ that satisfies $F _ { s } ( \pi _ { \mathrm { s a } } ) =$ $F _ { \mathrm { m a x } } - \sigma$ , where $0 ~ \leq ~ \sigma ~ < ~ F _ { \mathrm { m a x } }$ . This can be achieved by setting $\begin{array} { r } { \sum _ { m \in \mathcal { M } } f _ { m } = F _ { \operatorname* { m a x } } - \sigma } \end{array}$ . For this $\pi _ { \mathrm { s a } }$ , we have ${ \mathcal { L } } _ { s } ^ { \lambda } ( \pi _ { \mathrm { { s a } } } ) = { \dot { C } } _ { s } { \ddot { ( \pi _ { \mathrm { { s a } } } ) } } + \lambda F _ { s } ( \pi _ { \mathrm { { s a } } } ) = C _ { s } ( \pi _ { \mathrm { { s a } } } ) + \lambda ( F _ { \mathrm { { m a x } } } - \sigma )$ Hence, $\mathcal { L } ^ { \lambda } > \mathcal { L } _ { s } ^ { \lambda } ( \pi _ { \mathrm { s a } } )$ for sufficient large λ, which is clearly a contradiction as $\mathcal { L } ^ { \lambda }$ attains the infimum. The above holds for any $0 < F _ { \mathrm { m a x } } \le 1 .$ , which completes the proof.

Although the above propositions ensure the existence of an optimal solution to problem (20), it may not be optimal to the original CMDP (8) since the duality gap can be non-zero. The authors in [38, Theorem 4.3] provide the sufficient conditions under which an optimal policy $\pi ^ { * }$ for a Lagrangian MDP is also optimal for the original constrained problem $\mathcal { P } _ { \mathrm { C M D P } }$ $\mathrm { i . e . }$ , zero duality gap. Specifically, the policy $\pi ^ { * }$ must solve $\mathcal { P } _ { \mathrm { L } \mathrm { { - } M D P } } ^ { \lambda }$ for some $\lambda > 0 ,$ , and in addition, the average costs satisfy $\begin{array} { r } { \dot { F } ^ { \lambda } = F _ { s } ( \pi ^ { * } ) = F _ { \mathrm { m a x } } , C ^ { \lambda } = C _ { s } ( \pi ^ { * } ) } \end{array}$ for all $s \in S$ Notice that $\pi ^ { * }$ needs not to be deterministic. We verify these conditions and establish the structure of the optimal policy in the following result.

![](images/ec595372fbaf6a225be19264fbb30c79206043231592e4749b88cc0fbed457c5.jpg)  
Fig. 3. Schematic representation of the flow diagram of finding the constrained optimal policy of CMDPs. The RVI algorithm is applied to solve Lagrangian MDPs with a fixed λ. We will develop a Q-learning algorithm for unknown environments in Section V-B. The Lagrangian multiplier is updated until the γ value is found. Then, the constrained optimal policy is constructed as a mixture of two deterministic policies. The pseudo-code is summarized in Algorithm 2

Theorem 2: The optimal policy $\pi ^ { * }$ belongs to $\Pi ^ { M D }$ if the following condition holds:

$$
\gamma (F ^ {\gamma} - F _ {\mathrm{max}}) = 0.\tag{29}
$$

Otherwise, the optimal policy is a mixture of two policies in space $\Pi ^ { M D }$ , i.e.,

$$
\pi^ {*} = q \pi_ {\gamma^ {-}} ^ {*} + (1 - q) \pi_ {\gamma^ {+}} ^ {*},\tag{30}
$$

where $q = ( F _ { \mathrm { m a x } } - F ^ { \gamma ^ { + } } ) / ( F ^ { \gamma ^ { - } } - F ^ { \gamma ^ { + } } ) , F ^ { \gamma ^ { - } }$ and $F ^ { \gamma ^ { + } }$ are the left-hand limit and right-hand limit at point $\gamma .$ . Notice that $\pi _ { \gamma ^ { - } } ^ { * }$ is infeasible while $\pi _ { \gamma ^ { + } } ^ { * }$ is feasible<sup>5</sup>.

Proof: Since $F ^ { \lambda }$ is a piecewise constant and non-increasing function of λ (see Proposition 3), it can be expressed as

$$
F ^ {\lambda} = \sum_ {i = 0} ^ {N} F ^ {\lambda_ {i}} \mathbb {1} \left(\lambda \in [ \lambda_ {i}, \lambda_ {i + 1})\right),\tag{31}
$$

where $0 ~ = ~ \lambda _ { 0 } ~ < ~ \lambda _ { 1 } ~ < ~ . ~ . . ~ < ~ \lambda _ { N } ~ < ~ \lambda _ { N + 1 } ~ $ ∞ are the breakpoints of $F ^ { \lambda } , \ F ^ { 0 } \ > \ F ^ { \lambda _ { 1 } } \ > \ . . . > F ^ { \lambda _ { N } }$ are the possible values of $F ^ { \lambda }$ . Since $\gamma < \infty$ for any $F _ { \mathrm { m a x } } \in ( 0 , 1 ]$ (see Proposition 4), we prove the theorem by distinguishing between three cases:

(1) When $F ^ { 0 } \ \leq \ F _ { \operatorname* { m a x } } ,$ it implies that $\gamma ~ = ~ 0$ and the unconstrained policy $\pi _ { 0 } ^ { * }$ is feasible. By [38, Lemma 3.1], $C ^ { \lambda }$ is monotonically non-decreasing in λ. Hence, $\pi _ { 0 } ^ { * }$ achieves the minimum average CAE, $C ^ { 0 }$ , and it is therefore optimal.

(2) When $F ^ { \lambda _ { n } } = F _ { \operatorname* { m a x } }$ for some n, then any $\lambda \in [ \lambda _ { n } , \infty )$ can result in a feasible λ-optimal policy. So we have $\gamma = \lambda _ { n }$ . The corresponding γ-optimal policy $\pi _ { \gamma } ^ { * }$ satisfies $F ( \pi _ { \gamma } ^ { * } ) ~ = ~ F _ { \mathrm { m a x } }$ and ${ \mathcal L } ( \pi _ { \gamma } ^ { * } ) = { \mathcal L } ^ { \gamma }$ . Therefore, $\pi _ { \gamma } ^ { * }$ is constrained optimal.

(3) When $F ^ { \lambda _ { n - 1 } } ~ < ~ F _ { \mathrm { m a x } } ~ < ~ F ^ { \lambda _ { n } }$ for some n, then $[ \lambda _ { n - 1 } , \lambda _ { n } )$ is an infeasible region and $[ \lambda _ { n } , \infty )$ is a feasible region. So we have $\gamma ~ = ~ \lambda _ { n }$ . For this case, it is proved in [38, Theorem 4.4] that the policy in (30) satisfies the sufficient conditions and it is therefore constrained optimal.

<sup>5</sup>Recall that $F ^ { \lambda }$ and $C ^ { \lambda }$ may have a jump discontinuity at point $\gamma . ~ \pi _ { \gamma ^ { - } } ^ { \ast }$ and $\pi _ { \gamma ^ { + } } ^ { * }$ can behave quite differently. Hence, we cannot simply apply the feasible policy $\pi _ { \gamma ^ { + } } ^ { * }$ since it may result in undesirable performance.

Corollary $2 \colon \gamma$ is a corner of $\mathcal { L } ^ { \lambda }$ and a breakpoint of $F ^ { \lambda }$ Proof: This follows from the proof of Theorem 2.

## V. COMPUTATION OF THE OPTIMAL POLICY

This section presents algorithms for finding the optimal policy both with and without priori knowledge of the source and channel statistics. When the system statistics are known a priori, we propose a novel policy search algorithm, termed intersection search, which exploits the monotonicity of $\mathcal { L } ^ { \lambda }$ to reduce computation overhead. Moreover, we propose a Reinforcement Learning (RL) algorithm that asymptotically achieves the minimum in unknown environments.

## A. An Efficient Search Method for CMDP

1) Bisection Search: Fig. 3 illustrates the standard procedure for solving CMDPs [40], [41]. Specifically, the inner loop seeks a λ-optimal policy for a given λ, while in the outer loop, λ is updated until the optimal multiplier $\gamma$ is found. However, in practice, computing γ and the corresponding optimal policies is computationally demanding [42].

A commonly used method is the Bisection search plus RVI (Bisec-RVI) [21], [43]. It leverages the monotonicity of $F ^ { \lambda }$ to determine γ. More precisely, the $\mathbf { \tilde { r } 0 0 } \mathbf { \vec { l } } \mathbf { \vec { \tau } }$ of $F ^ { \lambda } - F _ { \operatorname* { m a x } }$ in a predetermined interval $[ 0 , \lambda _ { \operatorname* { m a x } } ]$ , where $\lambda _ { \mathrm { m a x } }$ is a reasonably large constant satisfying $F ^ { \lambda _ { \operatorname* { m a x } } } < F _ { \operatorname* { m a x } }$ . Notice that the “root” needs not to exist because of the discontinuity of $F ^ { \lambda }$ . However, we can bracket γ within an arbitrarily small interval.

At each iteration, the Bisec-RVI method divides the interval into two halves and selects the subinterval that brackets the root. We denote the interval at the n-th iteration as ${ \cal I } _ { n } ~ = ~ [ \lambda _ { - } ^ { n } , \lambda _ { + } ^ { n } ]$ and the middle point of $I _ { n } \mathrm { ~ a s ~ } \gamma ^ { n }$ , where $I _ { 0 } = [ 0 , \lambda _ { \operatorname* { m a x } } ]$ and $\gamma ^ { n } = ( \lambda _ { - } ^ { n } + \lambda _ { + } ^ { n } ) / 2$ . The Bisec-RVI uses the RVI to solve the problem $\mathcal { P } _ { \mathrm { L } \mathrm { - } \mathrm { M D P } } ^ { \gamma ^ { n } }$ . If the average transmission cost at point $\gamma ^ { n }$ is larger than $F _ { \mathrm { m a x } } ,$ it implies that the root $\gamma$ is located within the subinterval $[ \gamma ^ { n } , \lambda _ { + } ^ { n } ]$ . Therefore, we can update the interval as $I _ { n + 1 } = [ \gamma ^ { n } , \lambda _ { + } ^ { n } ]$ . On the other hand, if the average transmission cost at point $\gamma ^ { n }$ is smaller than $F _ { \mathrm { m a x } }$ , then we have $I _ { n + 1 } = [ \lambda _ { - } ^ { n } , \gamma ^ { n } ]$ . This process continues until a desired accuracy is achieved, i.e., $| \lambda _ { - } ^ { n } - \lambda _ { + } ^ { n } | < \xi$ . Then, the optimal policy is given by

$$
\pi^ {*} = \mu \pi_ {\lambda_ {-} ^ {n}} ^ {*} + (1 - \mu) \pi_ {\lambda_ {+} ^ {n}} ^ {*},\tag{32}
$$

![](images/3309b578b9060a58525d45b422a16d974b1c3aa0e3c458bcd46afa985a4f965e.jpg)  
Fig. 4. An illustration of the Insec-RVI method. Consider that function $\mathcal { L } ^ { \lambda }$ has 4 segments within the interval $\left[ 0 , \lambda _ { \operatorname* { m a x } } \right]$ and γ is the second corner of $\mathcal { L } ^ { \lambda }$ . The red dots represent the intersection points at each iteration, while the black dots are the corresponding projected points onto the curve ${ \dot { \mathcal { L } } } ^ { \lambda }$

where $\mu$ is a randomization factor given by

$$
\mu = \frac {F _ {\mathrm{max}} - F ^ {\lambda_ {+} ^ {n}}}{F ^ {\lambda_ {-} ^ {n}} - F ^ {\lambda_ {+} ^ {n}}}.\tag{33}
$$

Remark 3: The time complexity of the bisection search is $\mathcal { O } \left( \log _ { 2 } \frac { \lambda _ { \operatorname* { m a x } } } { \xi } \right)$ . So it requires a large number of iterations to reach a desired accuracy. Moreover, it exhibits a slow convergence rate near the breakpoint $\gamma$ because $\frac { d F ^ { \lambda } } { d \lambda }$ is zero. 2) Intersection Search: Next, we propose a novel method, called Intersection search plus RVI (Insec-RVI), that efficiently solves $\mathcal { P } _ { \mathrm { C M D P } }$ by exploiting the concavity and piecewise linearity of $\mathcal { L } ^ { \lambda }$ . In this method, $\gamma ^ { n }$ is no longer the middle point of $I _ { n }$ but an intersection point of two tangents to the function ${ \mathcal { L } } ^ { \lambda } ,$ as shown in Fig 4. More specifically, one tangent is formed by a point $( { \lambda } _ { - } ^ { n } , { \mathcal { L } } ^ { \lambda _ { - } ^ { n } } )$ with a slop of $F ^ { \lambda _ { - } ^ { n } }$ and another tangent is formed by a point $( \lambda _ { + } ^ { n } , \mathcal { L } ^ { \lambda _ { + } ^ { n } } )$ with a slop of $F ^ { \lambda _ { + } ^ { n } }$ . Then, the intersection point of these two lines, $( \gamma ^ { n } , \tilde { \mathcal { L } } ^ { \gamma ^ { n } } )$ , is given by

$$
\gamma^ {n} = \frac {C ^ {\lambda_ {+} ^ {n}} - C ^ {\lambda_ {-} ^ {n}}}{F ^ {\lambda_ {-} ^ {n}} - F ^ {\lambda_ {+} ^ {n}}},\tag{34}
$$

$$
\tilde {\mathcal {L}} ^ {\gamma^ {n}} = F ^ {\lambda_ {-} ^ {n}} \left(\gamma^ {n} - \lambda_ {-} ^ {n}\right) + \mathcal {L} ^ {\lambda_ {-} ^ {n}}.\tag{35}
$$

Analogous to the Bisec-RVI method, if $F ^ { \gamma ^ { n } } \geq F _ { \operatorname* { m a x } }$ , then $\lambda _ { - } ^ { n + 1 } \bar { = } \gamma ^ { n }$ , otherwise $\lambda _ { + } ^ { n + 1 } = \gamma ^ { n }$

According to Corollary $2 , \gamma$ is a corner of $\mathcal { L } ^ { \lambda }$ . Therefore, the algorithm converges when the intersection point is located on $\mathcal { L } ^ { \bar { \lambda } }$ , that is $\tilde { \mathcal { L } } ^ { \gamma ^ { n } } = \mathcal { L } ^ { \gamma ^ { n } }$ . To compute the optimal policy, we can simply use Eqs. (32)–(33) by setting $\lambda _ { - } ^ { n } \ = \ \gamma ^ { n } \ -$ $\zeta / 4 , \lambda _ { + } ^ { n } = \gamma ^ { n } + \zeta / 4$ , where ζ is an arbitrarily chosen small perturbation. Recall that the stopping criterion of the Bisec-RVI is $| \lambda _ { - } ^ { n } - \lambda _ { + } ^ { n } | < \xi$ . Therefore, the Insec-RVI can achieve comparable performance to the Bisec-RVI by setting $\zeta = \xi ,$ without introducing any additional computations. In addition, choosing an appropriate $\lambda _ { \mathrm { m a x } }$ value can be problematic when using Bisec-RVI since it can either be too large, leading to excessive computation time, or too small, rendering it infeasible. Fortunately, in our Insec-RVI algorithm, we can simply initialize the costs as $F ^ { \lambda _ { + } } \gets 0$ and $C ^ { \lambda _ { + } } \gets C _ { \operatorname* { m a x } }$ , where $C _ { \mathrm { m a x } }$ is the average CAE induced by the non-transmission policy. The pseudo-code is summarized in Algorithm 2.

Remark 4: To the best of our knowledge, intersection search is the first method to solve single-constraint CMDPs by leveraging the piecewise linearity of $\mathcal { L } ^ { \lambda }$ . Suppose $\mathcal { L } ^ { \lambda }$ has W segments in the range $[ 0 , \lambda _ { \operatorname* { m a x } } ]$ . The Insec-RVI method requires at most W − 1 iterations, which is much fewer compared to the Bisec-RVI method as $\begin{array} { r } { W - 1 \ll \log _ { 2 } \left( \frac { \lambda _ { \operatorname* { m a x } } } { \xi } \right) } \end{array}$ when $\xi  0$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 2 Insec-RVI for Solving $\mathcal{P}_{\text{CMDP}}$

Input: $c, f, P, \lambda_{\text{max}}, \epsilon, \xi$
Output: $\gamma, \pi^*$

/* check if $\gamma = 0$    */
1 $\pi_{\lambda_ {-}}^*, F^{\lambda_ {-}}, C^{\lambda_ {-}}, \mathcal{L}^{\lambda_ {-}} \leftarrow \text{RVI}(0, f, d, P, \epsilon)$
2 if $F^{\lambda_ {-}} \leq F_{\text{max}}$ then
3    return $\gamma \leftarrow 0, \pi^* \leftarrow \pi_{\lambda_ {-}}^*$
4 end
    /* find a $\gamma &gt; 0$ with $F^{\gamma} = F_{\text{max}}$    */
5 $F^{\lambda_ {+}} \leftarrow 0, C^{\lambda_ {+}} \leftarrow C_{\text{max}}, \mathcal{L}^{\lambda_ {+}} \leftarrow C_{\text{max}}$
6 while True do
    // Compute the intersection point
7    $\gamma = (C^{\lambda_ {+}} - C^{\lambda_ {-}}) / (F^{\lambda_ {-}} - F^{\lambda_ {+}})$
8    $\tilde{\mathcal{L}}^{\gamma} = F^{\lambda_ {-}} (\gamma - \lambda_ {-}) + \mathcal{L}^{\lambda_ {-}}$
9    // Check the stopping condition
10    $F^{\gamma}, C^{\gamma}, \mathcal{L}^{\gamma} \leftarrow \text{RVI}(\gamma, f, d, P, \epsilon)$
11    if $\mathcal{L}^{\gamma} = \tilde{\mathcal{L}}^{\gamma}$ then
12    // Compute the optimal policy
13    if $F^{\gamma} = F_{\text{max}}$ then
14    else
15    $\pi_{\lambda_ {-}}^*, F^{\lambda_ {-}} \leftarrow \text{RVI}(\gamma - \xi/4, f, d, P, \epsilon)$
16    $\pi_{\lambda_ {+}}^*, F^{\lambda_ {+}} \leftarrow \text{RVI}(\gamma + \xi/4, f, d, P, \epsilon)$
17    $\mu \leftarrow (F_{\text{max}} - F^{\lambda_ {+}}) / (F^{\lambda_ {-}} - F^{\lambda_ {+}})$
18    $\pi^* \leftarrow \mu \pi_{\lambda_ {-}}^* + (1 - \mu) \pi_{\lambda_ {+}}^*$
19    end
20    return $\gamma, \pi^*$
21    else
22    // Shrink the interval
23    if $F^{\gamma} \leq F_{\text{max}}$ then
24    $\lambda_ {+} \leftarrow \gamma, C_{+}^{\lambda} \leftarrow C^{\gamma}, F_{+}^{\lambda} \leftarrow F^{\gamma}, \mathcal{L}_{+}^{\lambda} \leftarrow \mathcal{L}^{\gamma}$
25    else
26    $\lambda_ {-} \leftarrow \gamma, C_{-}^{\lambda} \leftarrow C^{\gamma}, F_{-}^{\lambda} \leftarrow F^{\gamma}, \mathcal{L}_{-}^{\lambda} \leftarrow \mathcal{L}^{\gamma}$
27    end
28 end
</div>

## B. RL for Unknown Environments

Until now, we have focused on cases where the system transition probabilities are known a priori. We rely on this information to compute expected costs in the RVI recursions. However, in practice, it is common for this information to be unknown at the time of deployment or to change over time.

We propose an RL algorithm to address this challenge. The learning algorithm follows the procedure<sup>6</sup> in Fig. 3. Specifically, we replace the original RVI recursion (23)-(24) with a model-free (free of transition probabilities) iterates [41], [46]. The RL agent learns optimal policies through trial and error by observing state-action-reward transitions.

Now, we present the essence of the learning algorithm. Define the Q-factor $\pmb q ^ { \lambda } ( s , a )$ so that

$$
\pmb {h} ^ {\lambda} (s) = \min _ {a \in \mathcal {A}} \pmb {q} ^ {\lambda} (s, a).\tag{36}
$$

Then, the Bellman’s equation (21) can be written as

$$
\mathcal {L} ^ {\lambda} + \boldsymbol {q} ^ {\lambda} (s, a) = \sum_ {s ^ {\prime} \in \mathcal {S}} P (s ^ {\prime} | s, a) \left(l ^ {\lambda} (s, a, s ^ {\prime}) + \min _ {a ^ {\prime} \in \mathcal {A}} \boldsymbol {q} ^ {\lambda} \left(s ^ {\prime}, a ^ {\prime}\right)\right).\tag{37}
$$

The RVI for the Q-factors is given by

$$
\begin{array}{l} \boldsymbol {q} ^ {k + 1} (s, a) + \min _ {a ^ {\prime} \in \mathcal {A}} \boldsymbol {q} ^ {k} (s _ {\text {ref}}, a ^ {\prime}) = \\ \sum_ {s ^ {\prime} \in \mathcal {S}} P (s ^ {\prime} | s, a) \big (l ^ {\lambda} (s, a, s ^ {\prime}) + \min _ {a ^ {\prime} \in \mathcal {A}} \boldsymbol {q} ^ {k} (s ^ {\prime}, a ^ {\prime}) \big). \end{array}\tag{38}
$$

The sequence $\textstyle \{ \operatorname* { m i n } _ { a \in { \mathcal { A } } } { \pmb q } ^ { k } ( s , a ) \} _ { k \geq 0 }$ is expected to converge to $\boldsymbol { h } ^ { \lambda } ( \boldsymbol { s } )$ , and the sequence $\textstyle \{ \operatorname* { m i n } _ { a \in { \mathcal { A } } } { \pmb q } ^ { k } ( s _ { \mathrm { r e f } } , a ) \} _ { k \geq 0 }$ is expected to converge to $\mathcal { L } ^ { \lambda }$

Then the Q-factor can be estimated via the model-free average-cost Q-learning [46] by the recursion

$$
\begin{array}{c} \boldsymbol {q} ^ {k + 1} (s, a) = (1 - \alpha_ {k}) \boldsymbol {q} ^ {k} (s, a) + \alpha_ {k} \bigl (l ^ {\lambda} (s, a, s ^ {\prime}) \\ + \min _ {a ^ {\prime} \in \mathcal {A}} \boldsymbol {q} ^ {k} (s ^ {\prime}, a ^ {\prime}) - \min _ {a ^ {\prime} \in \mathcal {A}} \boldsymbol {q} ^ {k} (s _ {\text {ref}}, a ^ {\prime}) \bigr), \end{array}\tag{39}
$$

where $s ^ { \prime }$ is generated from the pair $( s , a )$ by simulation, $\alpha _ { k } ~ \in ~ ( 0 , 1 )$ is the learning rate that may be constant or diminishing over time. The sequence $\{ \pmb q ^ { k } \}$ remains bounded and convergences to $\pmb q ^ { * }$ almost surely [46, Theorem 3.5]. The Q-learning algorithm for solving $\mathcal { P } _ { \mathrm { L } \mathrm { { - } M D P } } ^ { \lambda }$ is presented in Algorithm 3. To solve $\mathcal { P } _ { \mathrm { C M D P } } .$ , one simply needs to replace the RVI recursions in Algorithm 2 with the Q-learning recursions.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 3 Average-Cost Q-Learning for $\mathcal{P}_{\mathrm{L-MDP}}^{\lambda}$

Input: $\lambda, c, f$

Output: $\pi_{\lambda}^{*}, \hat{F}^{\lambda}, \hat{C}^{\lambda}, \hat{\mathcal{L}}^{\lambda}$

1 $s_{\text{ref}} = 0, q^{0}(s, a) = 0$ for all $s \in \mathcal{S}, a \in \mathcal{A}$

2 for $k = 0, 1, \ldots, K - 1$ do

3    for $(s, a) \in \mathcal{S} \times \mathcal{A}$ do

4    APPLY action $a$ to the system and observe $s'$.

5    UPDATE the Q-factor using Eq. 39

6    end

7 end

8 for each $s \in \mathcal{S}$ do

9    $\pi_{\lambda}^{*}(s) \leftarrow \arg \min_{a \in \mathcal{A}} q^{k}(s, a)$

10 end

11 APPLY policy $\pi_{\lambda}^{*}$ to the system and calculate $\hat{\mathcal{L}}^{\lambda}, \hat{F}^{\lambda}$, and $\hat{C}^{\lambda}$ based on empirical average.

12 return $\pi_{\lambda}^{*}, \hat{F}^{\lambda}, \hat{C}'^{\lambda}, \hat{\mathcal{L}}^{\lambda}$
</div>

However, the use of value iteration in Insec-RVI and RL leads to significant convergence times and increased computational complexity. Moreover, the time complexity can grow exponentially with the number of sources. This is known as the “curse of dimensionality” in MDPs. In Section VI, we will develop a low-complexity online policy.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 4 DPP Policy for $\mathcal{P}_{\text{CMDP}}$

1 Set $V$, and initialize virtual queue $Z_0 = 0$
2 for $t = 1, 2, \ldots$ do
3 OBSERVE $S_t$ and $Z_t$ at the beginning of slot $t$.
4 CALCULATE $\bar{c}_t$ using Lemma 1.
5 SELECT an action $a^*$ according to (44).
6 APPLY action $a^*$. Update $Z_t$ using (40) and $S_t$ according to (7)
7 end
</div>

## VI. DPP: A LOW-COMPLEXITY BENCHMARK

This section presents an online drift-plus-penalty (DPP) policy. Instead of a brute-force search of optimal policies, the DPP policy makes decisions by solving a simple “MinWeight” problem. It converts the average-cost constraint satisfaction problem into the queue stability problem and greedily trades between queue stability and CAE minimization.

## A. Problem Transformation

We first define a virtual queue associated with the constraint in (8) in such a way that a stable virtual queue implies a constraint-satisfying result. Let $Z _ { t }$ denote the virtual queue with update equation

$$
Z _ {t + 1} = \max [ Z _ {t} - F _ {\max}, 0 ] + f _ {t},\tag{40}
$$

where $Z _ { 0 } = 0 , f _ { t } = \mathbb { 1 } \left( A _ { t } \neq 0 \right)$ . Herein, $F _ { \mathrm { m a x } }$ acts as a virtual service rate, and $f _ { t }$ acts as a virtual arrival process. If virtual queue $Z _ { t }$ is mean rate stable, then the constraint in (8) is satisfied with probability 1 [47].

We can use the quadratic Lyapunov function $\begin{array} { r } { \Gamma ( Z _ { t } ) = \frac { 1 } { 2 } Z _ { t } ^ { 2 } } \end{array}$ as a scalar measure of queue congestion. The (one-slot) conditional Lyapunov drift for slot t is defined as

$$
\Delta (Z _ {t}) \triangleq \mathbb {E} _ {\mathrm{a}} \bigl \{\Gamma (Z _ {t + 1}) - \Gamma (Z _ {t}) \big | Z _ {t} \bigr \},\tag{41}
$$

where the expectation is with respect to the (possibly random) sampling actions. By using the inequality $( \operatorname* { m a x } [ W - b , 0 ] +$ $a ) ^ { 2 } \leq \bar { W } ^ { 2 } + a ^ { 2 } + b ^ { \bar { 2 } } + 2 \bar { W } ( a - b )$ , we have that $\Delta ( Z _ { t } )$ for a general policy satisfies

$$
\Delta (Z _ {t}) \leq B + \mathbb {E} _ {\mathrm{a}} \bigl \{Z _ {t} (f _ {t} - F _ {\max}) \big | Z _ {t} \bigr \},\tag{42}
$$

where $B = ( 1 + { F _ { \mathrm { m a x } } ^ { 2 } } ) / 2$

To stabilize the virtual queue and minimize the average CAE, we can seek a policy to minimize the upper bound on the following expression:

$$
\mathbb {E} _ {\mathrm{a}} \bigl \{Z _ {t} (f _ {t} - F _ {\mathrm{max}}) \big | Z _ {t} \bigr \} + V \mathbb {E} _ {\mathrm{sa}} \bigl \{c _ {t} \big | Z _ {t} \bigr \},\tag{43}
$$

where $c _ { t }$ is the CAE at time $t , V \geq 0$ is the weight factor that represents how much emphasis we put on CAE minimization. Notice that the expectation of the second term is with respect to the system dynamics and the (possibly random) actions.

## B. Drift-Plus-Penalty Policy

The DPP method operates as follows. Let $\bar { c } _ { t }$ denote the (onestep) expected CAE given by Lemma 1. Every slot t, given current queue backlog $Z _ { t }$ and system state $S _ { t }$ , it chooses an action by solving the following problem:

$$
\min _ {\alpha_ {t} \in \mathcal {A}} Z _ {t} (f _ {t} - F _ {\max}) + V \bar {c} _ {t}.\tag{44}
$$

The proposed DPP method is summarized in Algorithm 4. In Theorem 3, we show that the proposed DPP policy satisfies the transmission frequency constraint.

Lemma 1: The one-step expected CAE is given by

$$
\bar {c} _ {t} = \mathbb {E} _ {\mathrm{s}} \bigl \{c _ {t} \big | Z _ {t} \bigr \} = \sum_ {m \in \mathcal {M}} \omega_ {m} \bar {\delta} _ {t} ^ {m},\tag{45}
$$

where the expectation is with respect to the system dynamics, $\bar { \delta } _ { t } ^ { m }$ is the one-slot expected CAE of subsystem m. For onedelay case, $\bar { \delta } _ { t } ^ { m }$ is given as

$$
\bar {\delta} _ {t} ^ {m} = \left\{ \begin{array}{l l} \sum_ {k \neq i} \delta_ {k, i} ^ {m} \boldsymbol {Q} _ {i, k} ^ {m} p _ {s} + \sum_ {k \neq j} \delta_ {k, j} ^ {m} \boldsymbol {Q} _ {i, k} ^ {m} (1 - p _ {s}), & \text {if} \alpha_ {t} = m, \\ \sum_ {k \neq j} \delta_ {k, j} ^ {m} \boldsymbol {Q} _ {i, k} ^ {m}, & \text {if} \alpha_ {t} \neq m. \end{array} \right.
$$

where $i , j , k \in \mathcal { X } ^ { m }$ . Similarly, for zero-delay case we have

$$
\bar {\delta} _ {t} ^ {m} = \left\{ \begin{array}{l l} \delta_ {i, j} ^ {m} (1 - p _ {s}), & \text {if} \alpha_ {t} = m, \\ \delta_ {i, j} ^ {m}, & \text {if} \alpha_ {t} \neq m. \end{array} \right.
$$

Theorem 3: For any $V \geq 0 ,$ the DPP policy satisfies the transmission frequency constraint in (8).

Proof: It is sufficient to show that the virtual queue under the DPP policy is mean rate stable. Our proof relies on the SA policy discussed in Section III and the Lyapunov optimization theorem [47, Theorem 4.2]. Consider an SA policy $\pi _ { \mathrm { s a } }$ with

$$
f _ {m} = \frac {F _ {\mathrm{max}} - \sigma}{M}, \quad m = 1, \ldots , M,
$$

where $\sigma \geq 0$ is a small constant. The SA policy takes action irrespective of the system state and the queue backlog. Moreover, it satisfies the following slackness assumption

$$
\mathbb {E} \{f _ {t} (\pi_ {\mathrm{sa}}) - F _ {\mathrm{max}} | Z _ {t} \} = - \sigma .
$$

Implementing both the SA policy and the DPP policy yields:

$$
\begin{array}{l} \Delta (Z _ {t}) + V \bar {c} _ {t} \leq B + V \bar {c} _ {t} (\pi_ {\mathrm{dpp}}) + \mathbb {E} \{Z _ {t} (f _ {t} (\pi_ {\mathrm{dpp}}) - F _ {\max}) | Z _ {t} \} \\ \stackrel {(a)} {\leq} B + V \bar {c} _ {t} (\pi_ {\mathrm{sa}}) + Z _ {t} \mathbb {E} \{f _ {t} (\pi_ {\mathrm{sa}}) - F _ {\max} | Z _ {t} \} \stackrel {(b)} {\leq} B ^ {\prime} - \sigma Z _ {t}, \end{array}
$$

where (a) holds because the DPP chooses the best action, including the one taken by the SA policy; (b) holds because the SA policy is independent of queue backlog and it satisfies the slackness assumption. It follows directly from [47, Theorem 4.2] that $Z _ { t }$ is mean rate stable.

Remark 5: The DPP policy has a low complexity of $\mathcal { O } ( | A | )$ and can support large-scale systems. However, DPP is suboptimal because it greedily selects actions and ignores longterm performance. Moreover, it requires prior knowledge ofthe channel and source statistics to compute the expected costs of taking an action in a given state. Of course, one can apply an estimation of the system statistics and then use this approach, but with a penalty on the performance that will depend on the estimate’s accuracy.

TABLE I COMPARISON OF THE PROPOSED POLICIES

<table><tr><td rowspan="2">Algorithm</td><td rowspan="2">Scalability</td><td rowspan="2">Optimality</td><td colspan="2">Time complexity</td></tr><tr><td>Offline</td><td>Online</td></tr><tr><td>SA</td><td>√</td><td>Sub-optimal</td><td>—</td><td> $\mathcal{O}(1)$ </td></tr><tr><td>Bisec-RVI</td><td>×</td><td>Optimal</td><td> $\mathcal{O}(\log_2(\frac{\lambda_{\max}}{\epsilon})I_{\text{RVI}})$ </td><td> $\mathcal{O}(1)$ </td></tr><tr><td>Insec-RVI</td><td>×</td><td>Optimal</td><td> $\mathcal{O}((W-1)I_{\text{RVI}})$ </td><td> $\mathcal{O}(1)$ </td></tr><tr><td>RL</td><td>×</td><td>Optimal</td><td> $\mathcal{O}((W-1)I_{\text{QL}})$ </td><td> $\mathcal{O}(1)$ </td></tr><tr><td>DPP</td><td>√</td><td>Sub-optimal</td><td>—</td><td> $\mathcal{O}(|\mathcal{A}|)$ </td></tr></table>

A comparison of the proposed policies is provided in Table I, where $I _ { \mathrm { R V I } }$ and $I _ { \mathrm { Q L } } ( I _ { \mathrm { R V I } } \ \ll \ I _ { \mathrm { Q L } } )$ are the number of iterations required for the RVI and the average-cost Q-learning, respectively. We note that the time complexity of a policy includes two phases: (i) an offline phase (before deployment) that tunes the policy parameters using historical data or prior system information, and (ii) an online phase (after deployment) that interacts with the system and selects the best action using pre-determined rules or policies. The Insec-RVI and the RL algorithms exhibit obvious complexity disadvantages in the offline phase. In contrast, the DPP policy requires no computational expenditure in the offline phase and has low online time complexity. Therefore, there is a tradeoff between optimality and complexity. In practice, one can choose a desired policy according to the availability of system dynamics and resources.

## VII. NUMERICAL RESULTS

In this section, we validate the performance of the proposed methods. We consider an NCS with $M \ = \ 2$ information sources, both assumed to be equally important, i.e., $\omega _ { 1 } =$ $\omega _ { 2 } = 1$ . Each source has three states and is characterized by a symmetric transition matrix, that is, $\mathbf { Q } _ { i , j } = p$ for all $i \neq j$ and $1 - 2 p$ otherwise. For comparison purposes, the first source is assumed to be slowly evolving with $p = 0 . 1$ , while the second evolves rapidly with $p = 0 . 4$ . The CAE matrices are given by

$$
\delta^ {1} = \delta^ {2} = \left[ \begin{array}{c c c} 0 & 1 0 & 3 0 \\ 3 0 & 0 & 1 0 \\ 1 0 & 3 0 & 0 \end{array} \right].
$$

The convergence tolerance for the RVI algorithm and the Bisection search are $\epsilon = 1 0 ^ { - 2 }$ and $\xi = 1 0 ^ { - 3 }$ , respectively. The initial search interval for the Bisec-RVI algorithm is set to $\lambda _ { \operatorname* { m a x } } ~ = ~ 1 0 0$ . The weight factor for the DPP method is $V = 1 0 0$ . We consider that the SA policy selects each source with equal probability, i.e., $f _ { 1 } = f _ { 2 } = F _ { \mathrm { m a x } } / 2$

## A. Convergence of the Lagrangian Multiplier Update Methods

Fig. 5 compares the performance of the Bisec-RVI and the Insec-RVI methods in the zero-delay case. It can be observed that $F ^ { \lambda }$ is piecewise constant and $\dot { \mathcal { L } } ^ { \lambda }$ is piecewise linear and concave. Moreover, the optimal Lagrangian multiplier is found at $\lambda = 1 0$ , which is a breakpoint of $F ^ { \overline { { \lambda } } }$ and a corner of $\mathcal { L } ^ { \lambda }$ Interestingly, it can be seen from Fig. 5a that for any $F _ { \mathrm { m a x } } ~ \ge ~ 0 . 8 1 8 5$ the solution to the unconstrained problem $\mathcal { P } _ { \mathrm { L } \mathrm { - } \mathrm { M D P } } ^ { 0 }$ is also a solution to the constrained problem $\mathcal { P } _ { \mathrm { c } }$ <sub>CMDP</sub>. It implies that continuous transmission is unnecessary and has little marginal performance gain. Additionally, when $F _ { \mathrm { m a x } } \in$ [0.8185, 1] ∪ {0.8185, 0.6012, 0.5758, 0.3448, 0.1724, 0}, the optimal policy is Markovian deterministic. Otherwise, there is no such λ that satisfies $F ^ { \lambda } = F _ { \operatorname* { m a x } }$ . By Theorem 2, the optimal policy is a combination of two policies in space Π<sup>MD</sup>.

![](images/a6d9810a3a517c14fd87990b9b34d44a61660cdc90f4f620092791796b7eb22d.jpg)  
(a) Bisection search

![](images/24940d27013bb5c796462c3547e947db7f11126aa3d1ae825dcc782a25e20d52.jpg)  
(b) Intersection search.

![](images/870a4b207b34ad1f3f587c399bb4b790b63c324050f0818e6b1bab877c417944.jpg)  
(c) Convergence performance.

Fig. 5. Comparison of different policy search methods when $F _ { \mathrm { m a x } } = 0 . 4$ and $p _ { s } = 0 . 4 .$ The optimal Lagrangian multiplier is found at $\lambda = 1 0 .$  
![](images/cca55e7e33bd37388b9fbe08aa1cbc9c79b8f2e73e30886f0a67d76519728cb1.jpg)  
(a) Avg. CAE vs. ps when $F _ { \mathrm { m a x } } = 0 . 4 .$

![](images/258410bc4d32f509057e44557650b87acfeb69ecefb6a917d2eec9803d6d7b81.jpg)  
(b) Avg. CAE vs. $F _ { \mathrm { m a x } }$ when $p _ { s } = 0 . 6 .$

![](images/bf0d41dfc621d2fbb119e90fe118ebb162860014ebc105ed24a3aff996e33feb.jpg)  
(c) Convergence of the average-cost Q-learning  
Fig. 6. Performance comparisons of different policies.

Fig. 5c plots the width of the search interval of the Bisec-RVI and the Insec-RVI methods. The Bisec-RVI method demonstrates a logarithmic decrease in the search interval, converging within 17 iterations in this particular case. However, it requires 13 iterations in the subinterval [5.2, 13.4] to meet the convergence tolerance of $\xi = 1 0 ^ { - 3 }$ . Also, the number of iterations goes to infinity as $\epsilon  0 .$ . On the other hand, the Insec-RVI algorithm requires only 4 iterations and it terminates immediately when reaching this subinterval.

## B. Performance Comparisons of Different Policies

Fig. 6a shows the average CAE achieved for different success transmission probabilities $p _ { s }$ and delays d. Clearly, the average CAE decreases as the channel condition improves. Also, the transmission delay has a significant impact on the system performance. An important observation is that the gap between the DPP policy and the Insec-RVI policy is approximately 1.07 for the zero-delay case $( d \ : = \ : 0 )$ and 0 for the one-delay case (d = 1). Therefore, the DPP policy is promising in practice as it achieves near-optimal performance with low computational complexity and good scalability. The SA policy, however, shows a big performance disparity compared to the Insec-RVI policy, especially in relatively reliable channel conditions. This is because the SA policy takes probabilistic actions regardless of the information content, whereas the semantic-aware policy exploits the significance of information to transmit the right packet at the right time.

Fig. 6b depicts the average CAE achieved by different policies for different $F _ { \mathrm { m a x } }$ and d values. Clearly, the average CAE decreases as $F _ { \mathrm { m a x } }$ increases. Notably, when $F _ { \mathrm { m a x } }$ exceeds a specific value (e.g., $F _ { \mathrm { m a x } } = 0 . 8 1 8 5$ for the zero-delay case), the average CAE remains constant despite further increases in $F _ { \mathrm { m a x } }$ . This occurs because, beyond this threshold, the optimal policy is the one used for the unconstrained problem ${ \mathcal P } _ { \mathrm { L - M D P } } ^ { 0 } .$ as discussed in Fig. 5a. For the one-delay case, this threshold is lowered to 0.3. This implies that channel delay diminishes the usefulness of certain status updates, resulting in reduced resource requirements.

Fig. 6c shows the performance of the average-cost Q-learning for $\lambda = 2 , F _ { \operatorname* { m a x } } = 0 . 4 , p _ { s } = 0 . 4$ . It can be seen that a smaller learning rate results in a slower convergence rate but offers more stable and optimal performance. Conversely, a larger learning rate may cause more variations. The Q-learning algorithm with $\alpha = 1 0 ^ { - 3 }$ achieves the same performance as the RVI in 400 iterations. Therefore, it can estimate the optimal policy without prior knowledge of the system dynamics with an appropriately chosen learning rate.

## C. Behavioral Analysis

Fig. 7a and Fig. 7b illustrate the transmission frequency of each source in the zero-delay scenario. Despite a small performance gap, they exhibit distinct behaviors. Evidently, the Insec-RVI policy schedules more frequently the slowly evolving source, whereas the DPP policy consistently prioritizes the rapidly evolving source. This could be attributed to the fact that the DPP policy selects the source with higher (one-step) expected costs, disregarding the long-term system performance. Since the slowly evolving source is more likely to remain synced, the DPP policy places more emphasis on the rapidly evolving source. Additionally, both the DPP and Insec-RVI policies increase the importance of the rapidly evolving source in relatively reliable channel conditions.

![](images/6fb25624b576d4cf84d763076840ec73086a229d62330e2afe26410112d87519.jpg)  
(a) Insec-RVI policy (d = 0).  
Fig. 7. Transmission frequency vs. $p _ { s }$ when $F _ { \mathrm { m a x } } = 0 . 4 .$

![](images/a65bae126b8efda1828d0390fd2423177fc5300b4697676590fb4b2020a7af36.jpg)  
(b) DPP policy (d = 0)

![](images/5f664df4c01350c1d9c41b429c90e9f8ffd8505ee81deb6525020794d40b99ad.jpg)  
(c) Insec-RVI and DPP policies (d = 1).

Fig. 7c demonstrates the transmission frequency of each source in the one-delay scenario. A notable difference compared to the zero-delay case is that both the Insect-RVI and the DPP policies tend to neglect the rapidly evolving source. This distinction is owing to the ineffectiveness of delayed updates of the rapidly evolving source, as the source is more likely to transition to a different state at the time of actuation. Furthermore, we observe that the overall transmission frequency is lower than $F _ { \mathrm { m a x } }$ . It implies that we can attain optimal performance by strategically utilizing fewer transmissions and exploiting the timing of the important information.

Now we look into how the Insec-RVI policy caters to state-dependent requirements. Let $T ^ { 1 }$ and $T ^ { 2 }$ denote the transmission frequencies of the slowly evolving and rapidly evolving sources obtained by the optimal policy. Here, $T _ { i , j } ^ { 1 } ( T _ { i , j } ^ { 2 } )$ represents the transmission frequency when the slowly (rapidly) evolving source is in state i and the reconstructed state is j. When $d = 0 , p _ { s } = 0 . 4 .$ , and $F _ { \mathrm { m a x } } = 0 . 8$ the values of $T ^ { 1 }$ and $T ^ { 2 }$ are as obtained as

$$
\begin{array}{l} T ^ {1} = \left[ \begin{array}{c c c} 0 & 0. 0 4 5 & 0. 0 5 8 \\ 0. 0 5 8 & 0 & 0. 0 4 5 \\ 0. 0 4 5 & 0. 0 5 8 & 0 \end{array} \right], \\ T ^ {2} = \left[ \begin{array}{c c c} 0 & 0. 0 6 6 & 0. 0 9 8 \\ 0. 0 9 8 & 0 & 0. 0 6 6 \\ 0. 0 6 6 & 0. 0 9 8 & 0 \end{array} \right]. \end{array}
$$

In this case, we observe a two-level significance. First, the rapidly evolving source is deemed more important than the slowly evolving one (as also demonstrated in Fig. 7a and Fig. 7c). Second, certain states are scheduled more frequently, indicating that they are more critical than others. In contrast, the transmission frequencies under the distortion-optimal policy are given by

$$
\begin{array}{l} T ^ {1} = \left[ \begin{array}{c c c} 0 & 0. 0 5 8 & 0. 0 5 8 \\ 0. 0 5 8 & 0 & 0. 0 5 8 \\ 0. 0 5 8 & 0. 0 5 8 & 0 \end{array} \right], \\ T ^ {2} = \left[ \begin{array}{c c c} 0 & 0. 0 7 6 & 0. 0 7 6 \\ 0. 0 7 6 & 0 & 0. 0 7 6 \\ 0. 0 7 6 & 0. 0 7 6 & 0 \end{array} \right]. \end{array}
$$

It is clear that the distortion-optimal policy treats each source’s states equally and is unable to meet the state-dependent and context-aware requirements in such systems.

## VIII. CONCLUSION

We studied the semantic-aware remote estimation of multiple sources under a resource constraint. We characterized the existence and structure of a constrained optimal policy, showing that the optimal policy is never more complex than a randomized mixture of two stationary deterministic policies. By exploiting these results, we proposed an efficient intersection search method and developed the Insec-RVI and RL policies for scenarios with known and unknown system statistics, respectively. Additionally, we introduced the lowcomplexity DPP policy as a benchmark. Simulation results underscore that we can reduce the number of uninformative transmissions by exploiting the timing of important information.

## REFERENCES

[1] J. Luo and N. Pappas, “Goal-oriented estimation of multiple Markov sources in resource-constrained systems,” in Proc. IEEE 35th Int. Symp. Pers., Indoor Mobile Radio Commun. (PIMRC), Sep. 2024, pp. 1–6.

[2] J. Luo and N. Pappas, “Semantic-aware remote estimation of multiple Markov sources under constraints,” in Proc. Int. Symp. Model. Optim. Mobile, Ad Hoc, Wireless Netw., 2024, pp. 15–21.

[3] J. Chakravorty and A. Mahajan, “Fundamental limits of remote estimation of autoregressive Markov processes under communication constraints,” IEEE Trans. Autom. Control, vol. 62, no. 3, pp. 1109–1124, Mar. 2017.

[4] N. Pappas and M. Kountouris, “Goal-oriented communication for realtime tracking in autonomous systems,” in Proc. IEEE Int. Conf. Auto. Syst. (ICAS), Aug. 2021, pp. 1–5.

[5] L. Zhang, H. Gao, and O. Kaynak, “Network-induced constraints in networked control systems—A survey,” IEEE Trans. Ind. Informat., vol. 9, no. 1, pp. 403–416, Feb. 2013.

[6] J. Gielis, A. Shankar, and A. Prorok, “A critical review of communications in multi-robot systems,” Curr. Robot. Rep., vol. 3, no. 4, pp. 213–225, Dec. 2022.

[7] M. Kountouris and N. Pappas, “Semantics-empowered communication for networked intelligent systems,” IEEE Commun. Mag., vol. 59, no. 6, pp. 96–102, Jun. 2021.

[8] J. Wu, Q. Jia, K. H. Johansson, and L. Shi, “Event-based sensor data scheduling: Trade-off between communication rate and estimation quality,” IEEE Trans. Autom. Control, vol. 58, no. 4, pp. 1041–1046, Apr. 2013.

[9] A. S. Leong, A. Ramaswamy, D. E. Quevedo, H. Karl, and L. Shi, “Deep reinforcement learning for wireless sensor scheduling in cyber–physical systems,” Automatica, vol. 113, Mar. 2020, Art. no. 108759.

[10] M. Pezzutto, L. Schenato, and S. Dey, “Transmission power allocation for remote estimation with multi-packet reception capabilities,” Automatica, vol. 140, Jun. 2022, Art. no. 110257.

[11] G. Cocco, A. Munari, and G. Liva, “Remote monitoring of two-state Markov sources via random access channels: An information freshness vs. state estimation entropy perspective,” IEEE J. Sel. Areas Inf. Theory, vol. 4, pp. 651–666, 2023.

[12] P. Popovski et al., “A perspective on time toward wireless 6G,” Proc IEEE, vol. 110, no. 8, pp. 1116–1146, Aug. 2022.

[13] N. Pappas, M. A. Abd-Elmagid, B. Zhou, W. Saad, and H. S. Dhillon, Age of Information: Foundations and Applications. Cambridge, U.K.: Cambridge Univ. Press, 2023.

[14] V. Tripathi et al., “WiSwarm: Age-of-Information-based wireless networking for collaborative teams of UAVs,” in Proc. IEEE Conf. Comput. Commun. (IEEE INFOCOM), May 2023, pp. 1–10.

[15] P. Kutsevol, O. Ayan, N. Pappas, and W. Kellerer, “Experimental study of transport layer protocols for wireless networked control systems,” in Proc. 20th Annu. IEEE Int. Conf. Sens., Commun., Netw. (SECON), Sep. 2023, pp. 438–446.

[16] S. Jayanth, N. Pappas, and R. V. Bhat, “Distortion minimization with age of information and cost constraints,” in Proc. 21st Int. Symp. Model. Optim. Mobile, Ad Hoc, Wireless Netw. (WiOpt), Aug. 2023, pp. 1–8.

[17] O. Ayan, M. Vilgelm, M. Klugel, S. Hirche, and W. Kellerer, “Age-of-¨ information vs. value-of-information scheduling for cellular networked control systems,” in Proc. 10th ACM/IEEE Int. Conf. Cyber-Phys. Syst., Apr. 2019, pp. 109–117.

[18] O. Ayan, M. Vilgelm, and W. Kellerer, “Optimal scheduling for discounted age penalty minimization in multi-loop networked control,” in Proc. IEEE 17th Annu. Consum. Commun. Netw. Conf. (CCNC), Jan. 2020, pp. 1–7.

[19] Y. Sun, Y. Polyanskiy, and E. Uysal, “Sampling of the Wiener process for remote estimation over a channel with random delay,” IEEE Trans. Inf. Theory, vol. 66, no. 2, pp. 1118–1135, Feb. 2020.

[20] A. Maatouk, M. Assaad, and A. Ephremides, “The age of incorrect information: An enabler of semantics-empowered communication,” IEEE Trans. Wireless Commun., vol. 22, no. 4, pp. 2621–2635, Apr. 2023.

[21] Y. Chen and A. Ephremides, “Minimizing age of incorrect information for unreliable channel with power constraint,” in Proc. IEEE Global Commun. Conf. (GLOBECOM), Dec. 2021, pp. 1–6.

[22] G. Stamatakis, N. Pappas, and A. Traganitis, “Control of status updates for energy harvesting devices that monitor processes with alarms,” in Proc. IEEE Globecom Workshops (GC Wkshps), Dec. 2019, pp. 1–6.

[23] S. Zhou and Z. Niu, “Urgency of information for context-aware timely status updates in remote control systems,” IEEE Trans. Wireless Commun., vol. 19, no. 11, pp. 7237–7250, Nov. 2020.

[24] A. Nikkhah, A. Ephremides, and N. Pappas, “Age of actuation in a wireless power transfer system,” in Proc. IEEE Conf. Comput. Commun. Workshops (INFOCOM WKSHPS), May 2023, pp. 1–6.

[25] M. Salimnejad, M. Kountouris, and N. Pappas, “Real-time reconstruction of Markov sources and remote actuation over wireless channels,” IEEE Trans. Commun., vol. 72, no. 5, pp. 2701–2715, May 2024.

[26] M. Salimnejad, M. Kountouris, and N. Pappas, “State-aware real-time tracking and remote reconstruction of a Markov source,” J. Commun. Netw., vol. 25, no. 5, pp. 657–669, Oct. 2023.

[27] E. Fountoulakis, N. Pappas, and M. Kountouris, “Goal-oriented policies for cost of actuation error minimization in wireless autonomous systems,” IEEE Commun. Lett., vol. 27, no. 9, pp. 2323–2327, Sep. 2023.

[28] A. Zakeri, M. Moltafet, and M. Codreanu, “Semantic-aware sampling and transmission in real-time tracking systems: A POMDP approach,” IEEE Trans. Commun., early access, Dec. 5, 2024, doi: 10.1109/ TCOMM.2024.3511935.

[29] E. Altman, Constrained Markov Decision Processes. Boca Raton, FL, USA: CRC Press, 1999.

[30] M. Althoff, O. Stursberg, and M. Buss, “Model-based probabilistic collision detection in autonomous driving,” IEEE Trans. Intell. Transp. Syst., vol. 10, no. 2, pp. 299–310, Jun. 2009.

[31] N. K. Ure, M. U. Yavas, A. Alizadeh, and C. Kurtulus, “Enhancing situational awareness and performance of adaptive cruise control through model predictive control and deep reinforcement learning,” in Proc. IEEE Intell. Vehicles Symp. (IV), Jun. 2019, pp. 626–631.

[32] D. Shi, R. J. Elliott, and T. Chen, “On finite-state stochastic modeling and secure estimation of cyber-physical systems,” IEEE Trans. Autom. Control, vol. 62, no. 1, pp. 65–80, Jan. 2017.

[33] M. Lipski, C. Kam, S. Kompella, and T. Ephremides, “Age of channel state information for collaborative beamforming,” in Proc. 25th Int. Symp. Theory, Algorithmic Found., Protocol Design Mobile Netw. Mobile Comput., Oct. 2024, pp. 392–397.

[34] M. L. Puterman, Markov Decision Processes: Discrete Stochastic Dynamic Programming. Hoboken, NJ, USA: Wiley, 1994.

[35] L. I. Sennott, Stochastic Dynamic Programming and the Control of Queueing Systems. Hoboken, NJ, USA: Wiley, 1998.

[36] R. G. Gallager, Discrete Stochastic Processes. New York, NY, USA: Taylor & Francis, 1997.

[37] D. P. Bertsekas, Dynamic Programming and Optimal Control, 3rd ed., Belmont, MA, USA: Athena Scientific, 2007.

[38] F. J. Beutler and K. W. Ross, “Optimal policies for controlled Markov chains with a constraint,” J. Math. Anal. Appl., vol. 112, no. 1, pp. 236–252, Nov. 1985.

[39] L. I. Sennott, “Constrained average cost Markov decision chains,” Probab. Eng. Inf. Sci., vol. 7, no. 1, pp. 69–83, Jan. 1993.

[40] C. Tessler, D. J. Mankowitz, and S. Mannor, “Reward constrained policy optimization,” in Proc. Int. Conf. Learn. Represent. (ICLR), Jan. 2018.

[41] D. V. Djonin and V. Krishnamurthy, “Q-learning algorithms for constrained Markov decision processes with randomized monotone policies: Application to MIMO transmission control,” IEEE Trans. Signal Process., vol. 55, no. 5, pp. 2170–2181, May 2007.

[42] D.-J. Ma, A. Makowski, and A. Shwartz, “Estimation and optimal control for constrained Markov chains,” in Proc. 25th IEEE Conf. Decis. Control, Dec. 1986, pp. 994–999.

[43] M. Ono, M. Pavone, Y. Kuwata, and J. Balaram, “Chance-constrained dynamic programming with application to risk-aware robotic space exploration,” Auto. Robots, vol. 39, no. 4, pp. 555–571, Dec. 2015.

[44] Y. Chow, M. Ghavamzadeh, L. Janson, and M. Pavone, “Riskconstrained reinforcement learning with percentile risk criteria,” J. Mach. Learn. Res., vol. 18, no. 167, pp. 1–51, 2018.

[45] V. Lima, M. Eisen, K. Gatsis, and A. Ribeiro, “Model-free design of control systems over wireless fading channels,” Signal Process., vol. 197, Aug. 2022, Art. no. 108540.

[46] J. Abounadi, D. Bertsekas, and V. S. Borkar, “Learning algorithms for Markov decision processes with average cost,” SIAM J. Control Optim., vol. 40, no. 3, pp. 681–698, Jan. 2001.

[47] M. J. Neely, Stochastic Network Optimization With Application to Communication and Queueing Systems. San Rafael, CA, USA: Morgan & Claypool, 2010.

![](images/608d31d74a87c18a7a8e006a78cdc42d50ba7b58995aa46ab9d9d529504992a8.jpg)  
Jiping Luo (Graduate Student Member, IEEE) received the B.S. degree in electronics and information engineering from Dalian Maritime University, Dalian, China, in 2020, and the M.S. degree in information and communication engineering from Harbin Institute of Technology, Shenzhen, China, in 2023. He is currently pursuing the Ph.D. degree with the Department of Computer and Information Science, Linkoping University, Sweden. His research interests¨ include semantic communications, networked control systems, and stochastic optimization.

![](images/b0f7a40bd054f89b644f8d18963ed0679eae0bec1216f21e75e677ea7f9e03e1.jpg)

Nikolaos Pappas (Senior Member, IEEE) received the first B.Sc. degree in computer science, the M.Sc. degree in computer science, the second B.Sc. degree in mathematics, and the Ph.D. degree in computer science from the University of Crete, Greece, in 2005, 2007, 2012, and 2012, respectively. From 2005 to 2012, he was a Graduate Research Assistant with the Telecommunications and Networks Laboratory, Institute of Computer Science, Foundation for Research and Technology-Hellas, Heraklion, Greece; and a Visiting Scholar with the Institute of

Systems Research, University of Maryland at College Park, College Park, MD, USA. From 2012 to 2014, he was a Post-Doctoral Researcher with the Department of Telecommunications, CentraleSupec, France. He is currently an Associate Professor with the Department of Computer and Information Science, Linkoping University, Link¨ oping, Sweden. His main research¨ interests include the field of wireless communication networks, with an emphasis on semantics-aware communications, energy harvesting networks, network-level cooperation, age of information, and stochastic geometry. He has served as the Symposium Co-Chair for the IEEE International Conference on Communications in 2022. He is the General Chair of the 23rd International Symposium on Modeling and Optimization in Mobile, Ad Hoc, and Wireless Networks (WiOpt 2025). He is an Area Editor of IEEE OPEN JOURNAL OF THE COMMUNICATIONS SOCIETY and an Expert Editor of invited papers of IEEE COMMUNICATIONS LETTERS. He is an associate editor of four IEEE TRANSACTIONS.
# On the Cost of Consecutive Estimation Error: Significance-Aware Non-Linear Aging

Jiping Luo , Graduate Student Member, IEEE, and Nikolaos Pappas , Senior Member, IEEE

Abstract—This paper considers the semantics-aware remote state estimation of an asymmetric Markov chain with prioritized states. Due to resource constraints, the sensor needs to trade of estimation quality against communication cost. The aim is to exploit the significance of information through the history of system realizations to determine the optimal timing of transmission, thereby reducing the amount of uninformative data transmitted in the network. To this end, we introduce a new metric, the significance-aware Age of Consecutive Error (AoCE), that captures three semantic attributes: the significance of estimation error, the cost of consecutive error (or lasting impact, for short), and the urgency of lasting impact. Diferent costs and nonlinear age functions are assigned to diferent estimation errors to account for their relative importance to system performance. We identify the optimal transmission problem as a countably infinite state Markov decision process (MDP) with unbounded costs. We first give suficient conditions on the age functions, source pattern, and channel reliability so that an optimal policy exists to have bounded average costs. We show that the optimal policy exhibits a switching structure. That is, the sensor triggers a transmission only when the system has been trapped in an error for a certain number of consecutive time slots. We also provide suficient conditions under which the switching policy degenerates into a simple threshold policy, i.e., featuring identical thresholds for all estimation errors. Furthermore, we exploit the structural results and develop a structured policy iteration (SPI) algorithm that considerably reduces computation overhead. Numerical results show that the optimal policy outperforms the classic rule-, distortion- and age-based policies. An important takeaway is that the more semantic attributes we utilize, the fewer transmissions are needed.

Index Terms—Remote estimation, semantic communications, significance and value of information, Markov decision process.

## I. INTRODUCTION

R <sup>EMOTE</sup> <sup>state</sup> <sup>estimation</sup> <sup>is</sup> <sup>a</sup> <sup>fundamental</sup> <sup>and</sup> <sup>significant</sup>problem in networked control systems (NCSs) [2], [3],

Received 4 October 2024; revised 18 June 2025; accepted 27 June 2025. Date of publication 3 July 2025; date of current version 17 September 2025. This work has been supported in part by the Swedish Research Council (VR), ELLIIT, the Graduate School in Computer Science (CUGS), the European Union (ETHER, 101096526, ROBUST-6G, 101139068, and 6G-LEADER, 101192080), and the European Union’s Horizon Europe research and innovation programme under the Marie Skłodowska-Curie Grant Agreement No 101131481 (SOVEREIGN). An earlier version of this paper was presented in part at the WiOpt 2025 [1]. (Corresponding author: Jiping Luo.)

The authors are with the Department of Computer and Information Science, Linkoping University, 58183 Link¨ oping, Sweden (e-mail: jiping.luo@liu.se;¨ nikolaos.pappas@liu.se).

![](images/05b7f0ab7ff90e8b6c421c42e50eb103c0feef5a834226fc327caf5c278a059f.jpg)  
Fig. 1. Remote estimation of a Markov source with prioritized states.

[4], [5]. Such systems often involve battery-powered devices sending local observations to remote ends over bandwidthlimited networks. Therefore, the transmitter can only transmit intermittently to trade of estimation quality against resource utilization [6], [7], [8], [9], [10], [11]. An important question arises: How should the transmitter determine which measurements are valuable?

In classical remote estimation, estimation quality is measured by distortion metrics such as Hamming distortion or mean square error, where a measurement is valuable if it contributes to a more accurate estimate at the receiver [6], [7], [8], [9]. The underlying assumption is that all source states convey equally important information, and the cost ofestimation error depends solely on the discrepancy between the source and the reconstructed signal. However, this assumption deserves a careful re-examination in many applications. For example, in manufacturing systems, a plant may either reside in a normal state or shift to an alarm state upon an abnormal change in the operation point [12], [13], [14]. In this context, the alarm state is of greater importance, and consequently, missed alarms incur significantly higher costs than false alarms. Similarly, connected autonomous vehicles demand more precise status information in critical situations (e.g., of-track or dense traffic). This motivates us to revisit the definition of “estimation quality” and incorporate data significance into system design.

This paper considers the remote estimation of a finitestate Markov chain $\{ X _ { t } \} _ { t \geq 1 } { \mathrm { ~ ( s e e ~ F i g . ~ 1 ) ~ } }$ . The sensor observes the chain and decides when to send measurements to the receiver. The receiver is tasked with constructing the estimate process $\{ \hat { X } _ { t } \} _ { t \ge 1 }$ based on the received measurements. Each state, labeled as 1 2 M, can either represent a quantized level of a physical process or an abstract status of the system.<sup>1</sup> Given that some states convey more important information than others, we utilize three semantic<sup>2</sup> attributes to capture data significance: the significance of estimation error, the cost of consecutive error (or lasting impact, for short), and the urgency of lasting impact. The first attribute is represented by the content-aware distortion (see, e.g., [11], [16], [17], [18], [19]), where the cost of estimation error depends not only on the physical discrepancy but also on the contextual relevance and potential control risks to system performance. The second attribute is motivated by the observation that the longer an error persists, the more severe its consequences can become [18], [20], [21], [22]. Moreover, the urgency of lasting impact depends on the significance of estimation error. For example, autonomous vehicles might tolerate a moderate number of consecutive status errors under relatively safe conditions. However, inaccurate information about urgent states, even for a few seconds, can lead to wrong operations or even crashes. Existing metrics cannot adequately capture these semantic attributes. In this paper, we propose using a non-linear age function $g _ { X _ { t } , \hat { X } _ { t } } ( \Delta _ { t } )$ to model the cost of being in estimation error $( X _ { t } , { \hat { X } } _ { t } )$ for $\Delta _ { t }$ consecutive time slots up until time t. Recently, information aging has received significant attention in remote estimation systems. However, most existing studies have been devoted to content-agnostic age metrics. The design of eficient policies for optimizing significance-aware non-linear aging remains largely unexplored.

![](images/95e62a06f40146880fcbbcb09068f9750e17ca47d5410ee1ea8f4ec25009db75.jpg)  
Fig. 2. Switching structure of the optimal policy.

The main contributions of this work are as follows:

• We introduce a new metric, the significance-aware Age of Consecutive Error (AoCE), which accounts for both the significance of the current estimation error and the history-dependent cost of consecutive error. In essence, this metric assigns diferent costs and age functions to diferent estimation errors, ofering the flexibility to handle the lasting impact of each error separately. For example, one might impose higher costs and exponential age functions on missed alarms while applying lower costs and logarithmic age functions to false alarms.

• The remote estimation problem is formulated as a countably infinite state Markov decision process (MDP) with unbounded costs. We give suficient conditions on the source pattern, age functions, and channel reliability that yield a deterministic optimal policy for this MDP. We prove that the optimal policy exhibits a switching structure, as depicted in Fig. 2. That is, the sensor triggers a transmission only when the age of the error $( X _ { t } , \hat { X } _ { t } ) = ( i , j )$ exceeds a fixed threshold $\tau _ { i , j } ^ { * }$ . We also give conditions under which the optimal policy degenerates into a simple threshold policy; that ${ \mathrm { i s } } ,$ it has identical thresholds for all errors.

Our switching policy is significant in several aspects. It circumvents the “curse of memory” and the “curse of dimensionality” of the MDP. One only needs to compute a small number of threshold values ofline and store them in the sensor memory instead of solving a highdimensional dynamic programming recursion and saving the results for infinitely many states. Moreover, it answers the fundamental question of “what and when to transmit”. According to [11], distortion-optimal policies only tell “whether to transmit when a certain error occurs”. That is, the optimal threshold for the error $( X _ { t } , \hat { X } _ { t } ) = ( i , j )$ is either $\tau _ { i , j } ^ { * } = 1 \mathrm { ~ ( i . e . ~ }$ , always transmit) or $\tau _ { i , j } ^ { * }  \infty \ ( \mathrm { i . e . , }$ never transmit). By incorporating error holding time as the third dimension in the decision-making process, our approach further determines the optimal timing to initiate a transmission, allowing for transmissions to occur after several consecutive errors, i.e., $\tau _ { i , j } ^ { * } \geq 1$

• For numerical tractability, we propose a state-space truncation method and show the asymptotic optimality of the truncated MDP. We exploit these findings to develop a structured policy iteration (SPI) algorithm to compute the switching policy with reduced computation overhead. Our numerical results show that the switching policy can be much better than the classic rule-, distortion-, and agebased policies. This highlights that the significance-aware AoCE ofers more informed decisions and extends the current understanding of distortion and information aging.

The rest of this paper is organized as follows. Related work is summarized in Section II. Section III introduces the system model and formulates the optimal transmission problem. Section IV presents our main results, including the structure of the optimal policy, the asymptotic optimality of the truncated MDP, and the SPI algorithm. The numerical results and the conclusion are provided in Section V and Section VI.

## II. RELATED WORK

In the remote estimation literature, the primary objective has been to minimize distortion over constraints on available resources, such as channel bandwidth or energy budget. Since distortion depends on the physical discrepancy between the original and reconstructed signals, the optimal transmission and estimation policies must be signal-aware and derived by accounting for the source’s evolution pattern. Numerous studies have been devoted to linear Gaussian systems. Remote estimation of a scalar Gaussian source with communication costs was studied in [23], where the authors proved that a threshold transmission policy (i.e., the sensor transmits whenever the current error exceeds a threshold) and a Kalmanlike estimator are jointly optimal. These results were further extended to systems with multidimensional Gaussian sources and energy-harvesting sensors [7], hard constraints on transmission frequency [9], unreliable channels with adaptive noise [24] and packet drops [25], to name a few.

Another line of research focuses on the use of smart sensors (e.g., with Kalman filters) to pre-estimate source states and then send the estimated states, rather than raw measurements, to the receiver [6], [8], [26], [27], [28]. Besides tractability, this approach establishes a connection between distortion and the Age of Information<sup>3</sup> (AoI). It has been shown that the error covariance is a monotonic non-decreasing function of $\mathrm { A o I . ^ { 4 } }$ Consequently, AoI serves as a suficient statistic for decision-making, and the optimal policy initiates a transmission whenever the age exceeds a threshold. These results suggest that, in such systems, measurements are more valuable when they are fresh. However, this may not always be the case, as AoI ignores the source pattern and is, therefore, signalagnostic. For instance, in the remote estimation of Wiener and Ornstein-Uhlenbeck processes [10], [32], the estimation error achieved by the distortion-optimal policy can be much smaller than that of the age-optimal policy.

Remote estimation of discrete-state Markov chains has gained significant interest in recent years [25], [33], [34]. A salient feature of Markov processes is that they evolve in a probabilistic manner; consequently, the estimation error does not necessarily evolve monotonically with AoI. Another reason traditional distortion and AoI metrics become ineficient in Markovian systems is that the states often convey richer information beyond simple physical amplitudes [11], [22]. Such motivated, the concept of semantics-aware estimation and a series of content-aware metrics that go beyond information accuracy and freshness have been proposed. Content-aware distortion was first introduced in [16] to represent the significance of diferent estimation errors. Performance analysis and comparison of diferent policies were studied in [11], [17], [18], and [19]. Structural results of the optimal policy in resource-constrained systems were established in [11]. Various age metrics have been proposed to address the shortcomings of AoI. Content-aware AoI [20] and the Uncertainty of Information (UoI) [35] reveal that the information quality depends on its content and evolves at diferent rates. The Version Age of Information (VAoI) tracks the number of content changes and is more relevant than AoI in Markovian systems [36], [37], [38]. The Age of Incorrect Information (AoII) is a signal-aware metric that counts only the time elapsed since the system was last synced [21], [39], [40], [41]. The optimality of threshold policies for symmetric Markov chains was established in [21]. The authors of [41] extended these results to general continuous-time Markov chains, showing that the AoII-optimal policy has a switching structure that depends on the instantaneous estimation error. However, these age metrics treat all estimation errors equally, leading to inadequate transmissions in alarm states but excessive transmissions in normal states.

The closest study to this paper is our previous work in [22], where we introduced the Age of Missed Alarm (AoMA) and the Age of False Alarm (AoFA) to account for the lasting impact of a binary Markov chain. This paper generalizes [22] in the following aspects: i) In this paper, we introduce a change-aware age metric, termed AoCE, that resets upon error variations, based on which we extend the results to general finite-state Markov chains. ii) While [22] showed that an optimal policy always exists for linear age metrics, this does not hold for non-linear age functions. In this paper, we give suficient conditions on the age functions, source pattern, and channel reliability so that an optimal policy exists to have bounded average costs. iii) The proofs in [22] relied on analytical expressions of the switching policy, which do not apply to multi-state sources and non-linear age functions. We can generalize the theoretical results and greatly simplify the proofs by adopting new proof techniques. iv) In [22], the optimal policy was obtained by exhaustively searching for two optimal thresholds using analytical results. In contrast, this paper presents an SPI algorithm that exploits the structural properties to reduce computation overhead.

## III. SYSTEM MODEL AND PROBLEM FORMULATION

## A. Remote Estimation Model

Consider the remote state estimation model illustrated in Fig. 1. The system comprises four main components: an information source, a local sensor (transmitter), a remotely placed estimator (receiver), and a wireless channel.

The stochastic process considered is a finite-state, homogeneous, discrete-time Markov chain (DTMC) $\{ X _ { t } \} _ { t \ge 1 }$ defined on the finite state space

$$
\mathcal {X} = \{1, 2, \dots , M \}.\tag{1}
$$

Here, state 1 is labeled as the “alarm” state. We note that the results in this paper extend automatically to models with multiple alarm states. For later reference, we distinguish between the following types of estimation errors:

• Missed alarms occur when the receiver falsely announces a normal state while the source is actually in the alarm state, i.e., $X _ { t } ~ = ~ 1 , \hat { X } _ { t } ~ \neq ~ 1$ . Timely detection of abnormalities is crucial for decision-making and system maintenance [12].

• False alarms refer to erroneously raising an alarm at the receiver when the source is in a normal state, i.e., $X _ { t } \neq$ $1 , { \hat { X } } _ { t } = 1$ . Although less critical than missed alarms, false alarms can lead to unnecessary expenditure on checking the system thus wasting resources.

• Other normal errors are considered indistinguishable and are not of primary interest.

Let Q denote the state transition probability matrix, where

$$
Q = (Q _ {i, j}, i, j \in \mathcal {X}), Q _ {i, j} = \operatorname * {P r} [ X _ {t + 1} = j | X _ {t} = i ].\tag{2}
$$

To avoid pathological cases, we assume $Q$ is irreducible. Let $\mathcal { X } _ { \mathrm { a p } }$ and $\mathcal { X } _ { \mathrm { p } }$ denote the sets of states with and without selftransitions, respectively, where

$$
\mathcal {X} _ {\mathrm{ap}} = \{i \in \mathcal {X}: Q _ {i, i} > 0 \}, \mathcal {X} _ {\mathrm{p}} = \mathcal {X} - \mathcal {X} _ {\mathrm{ap}}.\tag{3}
$$

If there is at least one self-transition, i.e., ${ \mathcal { X } } _ { \mathrm { a p } } \neq \emptyset ,$ , then $Q$ is aperiodic. Unless otherwise stated, we assume $\mathcal { X } _ { \mathrm { a p } } \neq \emptyset$

The sensor sequentially observes the source state $X _ { t }$ and decides at every decision epoch (i.e., the beginning of time slot t) whether or not to transmit a new measurement. Let $A _ { t } \in \{ 0 , 1 \}$ denote the decision variable, where $A _ { t } = 1$ means transmission while $A _ { t } = 0$ means no transmission. We consider an error-prone channel with i.i.d. packet drops. Let $H _ { t } \in \{ 0 , 1 \}$ denote the packet dropout process, which is an i.i.d. Bernoulli process satisfying

$$
\operatorname * {P r} [ H _ {t} = 1 ] = p _ {s}, \operatorname * {P r} [ H _ {t} = 0 ] = 1 - p _ {s} = p _ {f}.\tag{4}
$$

Here, $H _ { t } ~ = ~ 1$ means the packet arrives at the destination by the end of time slot t (i.e., the decision epoch $t + 1$ in continuous time), whereas $H _ { t } ~ = ~ 0$ indicates deep fading channel conditions, resulting in transmission failure.

Upon successful reception, the receiver updates its estimate using the latest received measurement,<sup>5</sup> i.e., ${ \hat { X } } _ { t + 1 } = X _ { t } ,$ , and sends an acknowledgment (ACK) packet to the sensor. Otherwise, a negative ACK (NACK) is feedback, and the remote estimate remains unchanged, i.e., $\hat { X } _ { t + 1 } = \hat { X } _ { t }$ . We assume that ACK/NACK packets are delivered instantaneously and errorfree. Therefore, the sensor knows precisely the remote estimate $\hat { X } _ { t }$ at every decision epoch. The information available at the sensor up to time t is

$$
I _ {t} = (X _ {1: t}, \hat {X} _ {1: t}, A _ {1: t - 1}).\tag{5}
$$

At decision epoch t, a decision $A _ { t }$ is taken according to a transmission rule $\pi _ { t } ,$ i.e.,

$$
A _ {t} = \pi_ {t} (I _ {t}) = \pi_ {t} (X _ {1: t}, \hat {X} _ {1: t}, A _ {1: t - 1}).\tag{6}
$$

A transmission policy is a sequence of transmission rules, i.e., $\pi = ( \pi _ { 1 } , \pi _ { 2 } , . . . )$ . We call a policy stationary if it employs the same rule at every epoch t. A policy is deterministic if, given the history $I _ { t } ,$ it selects an action with certainty. A randomized policy specifies a probability distribution on the action space.

## B. Significance of Estimation Error

In classical remote state estimation, whether a measurement is discarded or transmitted does not depend on the significance of the measurement. A widely used performance metric for Markov chains is the Hamming distortion [43], [44], i.e.,

$$
d (X _ {t}, \hat {X} _ {t}) = 1 \{X _ {t} \neq \hat {X} _ {t} \},\tag{7}
$$

where 1{·} is the indicator function.

Recall that in our problem, the alarm state (labeled as state 1) is of greater interest. Intuitively, missed alarms typically incur higher costs than other estimation errors. Therefore, we employ a content-aware distortion metric that assigns diferent costs to diferent estimation errors [11], [16], defined as

$$
\bar {d} (X _ {t}, \hat {X} _ {t}) := \left\{ \begin{array}{l l} D _ {i, j}, & \text { if } (X _ {t}, \hat {X} _ {t}) = (i, j), i \neq j, \\ 0, & \text { otherwise }, \end{array} \right.\tag{8}
$$

where $D _ { i , j } > 0$ represents the significance of error $( i , j ) .$

A notable shortcoming of distortion lies in its historyindependence. Although the source evolution is Markovian, the value of information carried by the measurement depends on the history of past observations and decisions. For instance, not only does the instantaneous estimation error matter but also how long the system has been trapped in this error, i.e., the cost of consecutive error (or lasting impact, for short) [22].

Definition 1: In this paper, we introduce a new age process, termed Age of Consecutive Error (AoCE), to capture this history-dependent attribute, defined as

$$
\Delta_ {t} := \left\{ \begin{array}{l l} \Delta_ {t - 1} + 1, & \text { if } X _ {t} \neq \hat {X} _ {t}, (X _ {t}, \hat {X} _ {t}) = (X _ {t - 1}, \hat {X} _ {t - 1}), \\ 1, & \text { if } X _ {t} \neq \hat {X} _ {t}, (X _ {t}, \hat {X} _ {t}) \neq (X _ {t - 1}, \hat {X} _ {t - 1}), \\ 0, & \text { if } X _ {t} = \hat {X} _ {t}. \end{array} \right.\tag{9}
$$

Fig. 3 compares AoCE with typical distortion and age metrics. Remark 1: We note that AoCE (9) is change-aware, as it resets upon error changes, whereas AoII is change-agnostic and increments by 1 regardless of the error type. This feature allows us to reconstruct AoII from AoCE without additional information, but the reverse is not possible. Moreover, it ofers the flexibility to handle the lasting impact of diferent estimation errors separately. However, age alone may not sufice, as it ignores the urgency of the current estimation error. This gives incentives to significance-aware age metrics.

Let S <sub>t</sub> denote the system state at decision epoch t, where

$$
S _ {t} = (X _ {t}, \hat {X} _ {t}, \Delta_ {t}).\tag{10}
$$

The significance-aware AoCE for estimation error $( X _ { t } , \hat { X } _ { t } )$ at decision epoch t is defined as

$$
c (S _ {t}) = c (I _ {t}) := \bar {d} (X _ {t}, \hat {X} _ {t}) \cdot g _ {X _ {t}, \hat {X} _ {t}} (\Delta_ {t}),\tag{11}
$$

where $( g _ { i , j } ( \cdot ) , i , j \in \mathcal { X } )$ are non-negative, non-decreasing, and possibly unbounded age functions. $g _ { i , j } ( \delta )$ represents the cost of being in error $( i , j )$ for δ consecutive time slots. These age functions are quite general and may be discontinuous and nonconvex. Given that no cost is incurred in synced states, we impose $g _ { i , i } ( \cdot ) = 0$ for all $i \in \mathcal { X } .$

Remark 2: The significance of information is represented by the content-aware distortion ${ \bar { d } } ,$ the history-dependent lasting impact $\Delta _ { t } .$ , and the non-linear age functions $g _ { i , j } .$ The system state (10) can be interpreted as a collection of $M ( M - 1 )$ dependent age processes, each corresponding to an estimation error (see Fig. 4). Notably, the AoCE (9) is not a suficient statistic<sup>6</sup> for decision-making unless Assumption 1 holds. We formally state this finding in Lemma 1. This result can be generalized to any age process whose evolution depends on the source pattern.

![](images/7c1bce427a203d3fdaa05c5ea93392583cd266277e22ab0a84bc5905c67c2789.jpg)  
(a) Distortion

![](images/d0a581e619505a8e2baa5846af0664963ed5b56518a07c6ad989975322850eb8.jpg)

![](images/86eb423d17bbe2cc42c04d5fa5f61b2e98a6c46d0663e34b14110b50f22dbd3c.jpg)  
(d) AoII

(b) Content-aware distortion  
![](images/f35ca17c1f68a639ff662908b7ae26164c72d3ae9010dc243254cc0187d2041a.jpg)  
(c) AoI  
c(St)

![](images/0283eb977c4a1b4af08d0d2ad75d1d5a8f3d007e5c7fbb999fd26079287c73c6.jpg)  
(e) AoCE

![](images/d6d3d910fadb41d70ddd6a23903e618cd5e9c8bcdf149f29204d222e461bb14f.jpg)  
(f) Significance-aware AoCE  
Fig. 3. Illustration of typical distortion and age metrics, where (1 2) is a missed alarm, and (3 1) is a false alarm. New measurements are received at t<sub>0</sub> and t ; however, the system remains erroneous due to changes in the source state. The system is automatically synced at $t 5 \cdot$ Distortion metrics (a)-(b) evaluate only the current estimation error, whereas age-based metrics (c)-(f) account for the history of past observations. The AoI (c) ignores the source evolution and continues to grow even when the system is synced. The AoII (d) increases by 1 whenever an estimation error occurs, while the AoCE (e) resets upon error variations. The significance-aware AoCE (f) assigns exponential age penalties to missed alarms and logarithmic penalties to false alarms, accounting for the urgency of the lasting impact of diferent estimation errors.

Assumption 1: The source is non-prioritized, i.e., $D _ { i , j } = D$ and $g _ { i , j } = g$ for all $i \neq j ,$ , and is symmetric with equal state change probabilities, i.e.,

$$
Q _ {i, j} = \left\{ \begin{array}{l l} p, & \text { if } i \neq j, \\ \bar {p}, & \text { otherwise }, \end{array} \right.\tag{12}
$$

where $\bar { p } + ( M - 1 ) p \ = \ 1 , 0 \ < \ p \ < \ 1$ . In other words, all estimation errors contribute equally to the system in terms of both costs and occurrences.

Lemma 1: The AoCE (9) is a suficient statistic for the MDP only if Assumption 1 holds.

Proof: See Appendix A.

## C. System Evolution

The system state $\{ S _ { t } \} _ { t \ge 1 }$ is a three-dimensional controlled Markov chain. It is possible to achieve the desired performance by controlling the chain’s transition probabilities. Let

$$
P = (P _ {s, s ^ {\prime}} (a), s, s ^ {\prime} \in \mathcal {S}, a \in \mathcal {A})\tag{13}
$$

denote the transition probability matrix, where

$$
P _ {s, s ^ {\prime}} (a) = \operatorname * {P r} [ S _ {t + 1} = s ^ {\prime} | S _ {t} = s, A _ {t} = a ]\tag{14}
$$

is the probability of transitioning to state $s ^ { \prime }$ at time $t + 1$ , given that the system is in state s and action a is taken at time t.

Fig. 4 illustrates the system evolution of a binary chain. There are two dependent age processes interconnected through the synced states. The always-transmit policy (i.e., $A _ { t } = 1 , t \geq$ 1) induces an irreducible Markov chain, whereas the nontransmit policy $( \mathrm { i . e . , ~ } A _ { t } \ = \ 0 , t \ \geq \ 1 )$ divides the state space into two isolated groups. Below, we discuss the transition probabilities of a multi-state model.

For any estimation error $( i , j ) , i \neq j$ with an age $\delta \geq 1$ , if the sensor decides not to transmit, the system will: (1) remain in this error, i.e., $s ^ { \prime } = ( i , j , \delta + 1 )$ , with probability $( \mathbf { w . p . } ) \ Q _ { i , i } ,$ (2) become synced, i.e., $\boldsymbol { s } ^ { \prime } = ( j , j , 0 )$ , w.p. $Q _ { i , j } ,$ , or (3) change to another error $( k , j , 1 ) , k \neq i , j \mathrm { \ w . p . \ } Q _ { i , k }$ . Thus, we have

$$
\operatorname * {P r} [ s ^ {\prime} | (i, j, \delta), 0 ] = \left\{ \begin{array}{l l} Q _ {i, i}, & \text { if } s ^ {\prime} = (i, j, \delta + 1), \\ Q _ {i, j}, & \text { if } s ^ {\prime} = (j, j, 0), \\ Q _ {i, k}, & \text { if } s ^ {\prime} = (k, j, 1), k \neq i, j, \\ 0, & \text { otherwise }. \end{array} \right.\tag{15}
$$

If the sensor initiates a transmission and the packet is successfully received at the receiver w.p. $p _ { s } .$ , the system may either enter a synced state (i i 0) w.p. $Q _ { i , i } p _ { s }$ <sub>s</sub> or change to a new error $( k _ { 1 } , i , 1 ) , k _ { 1 } \neq i \mathrm { \ w . p . ~ } Q _ { i , k _ { 1 } } p _ { s }$ . On the other hand, if the transmission is unsuccessful w.p. $p _ { f } .$ , the system will: (1) stay in the current error w.p. $Q _ { i , i } p _ { f } , ( 2 )$ become synced w.p. $Q _ { i , j } p _ { f }$ , or (3) change to another error $( k _ { 2 } , j ) , k _ { 2 } \ \ne \ i , j \ \mathrm { w . p }$ $Q _ { i , k _ { 2 } P f }$ . Thus, we obtain

$$
\operatorname * {P r} [ s ^ {\prime} | (i, j, \delta), 1 ] = \left\{ \begin{array}{l l} Q _ {i, i} p _ {s}, & \text { if } s ^ {\prime} = (i, i, 0), \\ Q _ {i, k _ {1}} p _ {s}, & \text { if } s ^ {\prime} = (k _ {1}, i, 1), k _ {1} \neq i, \\ Q _ {i, i} p _ {f}, & \text { if } s ^ {\prime} = (i, j, \delta + 1), \\ Q _ {i, j} p _ {f}, & \text { if } s ^ {\prime} = (j, j, 0), \\ Q _ {i, k _ {2}} p _ {f}, & \text { if } s ^ {\prime} = (k _ {2}, j, 1), k _ {2} \neq i, j, \\ 0, & \text { otherwise }. \end{array} \right.\tag{16}
$$

For any synced state $( i , i , 0 ) , \forall i \in \mathcal { X } .$ , the remote estimate remains unchanged, regardless of whether a new measurement is received or not. Therefore, the system will either remain synced w.p. $Q _ { i , i }$ , or enter an estimation error $( k , i ) , k \neq i$ w.p. $Q _ { i , k }$ . Formally, for each $a \in \{ 0 , 1 \}$ ,

![](images/ab37cf44c89401f3df9a777aa753e6eccf9497b184bb33119a0405372360b85d.jpg)  
Fig. 4. DTMC representing the system state evolution of a binary Markov chain, where $p = Q _ { 1 , 2 } , q = Q _ { 2 , 1 } , \bar { p } = 1 - p , \bar { q } = 1 - q .$

$$
\operatorname * {P r} [ s ^ {\prime} | (i, i, 0), a ] = \left\{ \begin{array}{l l} Q _ {i, i}, & \text { if } s ^ {\prime} = (i, i, 0), \\ Q _ {i, k}, & \text { if } s ^ {\prime} = (k, i, 1), k \neq i, \\ 0, & \text { otherwise }. \end{array} \right.\tag{17}
$$

It should be noted that, in all the above cases, the AoCE is no greater than 1 if the source is in a state $i \in \mathcal { X } _ { \mathfrak { p } }$

Lemma 2: The DTMC $\{ S _ { t } \} _ { t \ge 1 }$ controlled by the alwaystransmit policy is irreducible and positive recurrent. Moreover, for every pair of states s and $s ^ { \prime }$ in S, the expected first passage time from s to $s ^ { \prime }$ is finite.

Proof: See Appendix B.

## D. Optimal Transmission Problem

The goal is to achieve a desired balance between estimation performance and communication cost. Given the cost of each transmission λ, the (per-stage) cost of taking an action $A _ { t }$ in state $S _ { t }$ is given by

$$
l (S _ {t}, A _ {t}) = c (S _ {t}) + \lambda 1 \{A _ {t} \neq 0 \}.\tag{18}
$$

The expected average cost of a transmission policy π over an infinite horizon is defined as

$$
\mathcal {L} (\pi) := \operatorname * {l i m s u p} _ {T \to \infty} \frac {1}{T} \sum_ {t = 1} ^ {T} \mathbb {E} ^ {\pi} \big [ l (S _ {t}, A _ {t}) \big | S _ {1} = s _ {1} \big ],\tag{19}
$$

where $\mathbb { E } ^ { \pi }$ represents the conditional expectation, given that policy π is employed with initial state $s _ { 1 } .$ . The sensor aims to determine the optimal policy $\pi ^ { * }$ to minimize (19), i.e.,

$$
\mathcal {L} ^ {*} = \inf _ {\pi \in \Pi} \mathcal {L} (\pi),\tag{20}
$$

where Π is the set of all admissible policies.

Problem (20) is a Markov Decision Process (MDP) with an average cost optimality criterion. This MDP can be described by a tuple $( S , { \mathcal { A } } , P , l )$ , where $s$ is the state space of all possible values of $S _ { t } , \mathcal { A } = \{ 0 , 1 \}$ is the action space, P is the transition probability matrix defined in (13), and l is the cost function given by (18). The state space S is the union of the set of all synced states, ${ \cal { S } } _ { 0 } ,$ and $M ( M - 1 )$ sets of error holding times, $\boldsymbol { S } _ { i , j }$ for all $i \neq j .$ These sets are defined as

$$
\mathcal {S} _ {0} := \{(i, i, 0): i \in \mathcal {X} \},\tag{21}
$$

$$
\mathcal {S} _ {i, j} := \left\{ \begin{array}{l l} \{(i, j, \delta): \delta \geq 1 \}, & \text { if } i \neq j, i \in \mathcal {X} _ {\mathrm{ap}}, \\ \{(i, j, 1) \}, & \text { if } i \neq j, i \in \mathcal {X} _ {\mathrm{p}}. \end{array} \right.\tag{22}
$$

We note that S is a countably infinite $\mathrm { s e t } ^ { 7 }$ since the error holding time can grow indefinitely. Consequently, the problem encounters computing and memory challenges because classical dynamic programming methods cannot iterate over an infinite state space. Moreover, due to unbounded per-stage costs, an optimal policy may not exist [46]. The following questions relating to the optimal policy are of interest:

1) Under what conditions does an optimal policy exist?

2) Are there any special structures of the optimal policy that facilitate policy implementation and computation?

3) Is it possible to achieve asymptotic optimality by approximating the MDP with a finite state space?

4) How to compute the optimal policy with reduced com putation?

## IV. MAIN RESULTS

This section aims to answer the above questions. We first give suficient conditions on the source pattern, age functions, and channel reliability that yield a deterministic optimal policy for the MDP. Next, we prove that the optimal policy exhibits a switching structure, which facilitates policy storage and algorithm design. We also give suficient conditions under which the optimal policy degenerates into a simple threshold policy. For numerical tractability, we propose a state-space truncation method and show the asymptotic optimality of the truncated MDP. By exploiting these findings, we develop a structure-aware algorithm to compute this switching policy with reduced computation overhead.

## A. Existence of an Optimal Policy

Recall that the AoCE is countably infinite, and the age functions are non-decreasing and unbounded. Consequently, the long-term average cost may never be bounded, no matter how we choose the transmission policy. Thus, we will be concerned with the conditions under which an optimal policy exists to achieve bounded average costs.

<sup>7</sup>A counterexample is when the source has no self-transitions, i.e., $\mathcal { X } _ { \mathrm { a p } } = \emptyset .$

Assumption 2 gives such conditions, based on which we show the existence of an optimal policy in Theorem 1. This result reveals that the policy space Π can be reduced to a small subset of Markovian (i.e., independent of $S _ { 1 : t - 1 }$ and $A _ { 1 : t - 1 } )$ , stationary, and deterministic policies without losing optimality. Moreover, since the optimal policy depends only on the current observation $S _ { t } ,$ all previous measurements can be discarded, thereby saving sensor memory.

Assumption 2: The age functions, source pattern, and channel condition satisfy the following convergence conditions:

$$
\lim _ {\delta \rightarrow \infty} \frac {g _ {i , j} (\delta + 1)}{g _ {i , j} (\delta)} <   \frac {1}{Q _ {i , i} p _ {f}}, \forall i \in \mathcal {X} _ {\mathrm{ap}}, i \neq j,\tag{23}
$$

where $Q _ { i , i } p _ { f }$ represents the probability of remaining in error $( i , j )$ after each transmission attempt.

Theorem 1: Suppose Assumption 2 holds. Then there exists an optimal stationary deterministic policy $\pi ^ { * }$ such that for every $s \in S , a = \pi ^ { * } ( s )$ solves the following Bellman equation:

$$
\mathcal {L} ^ {*} + h (s) = \min _ {a} \left\{l (s, a) + \sum_ {s ^ {\prime}} P _ {s, s ^ {\prime}} (a) h (s ^ {\prime}) \right\},\tag{24}
$$

where h is a bounded function, $\mathcal { L } ^ { * }$ is the minimal average cost independent of the initial state $s _ { 1 }$

Proof: See Appendix C.

Remark 3: The conditions in Assumption 2 are relatively relaxed if the source evolves rapidly and the channel condition is good, i.e., when $Q _ { i , i }$ and $p _ { f }$ are small. The intuition behind this is that frequent state changes in the source lead to more frequent error variations (age drops), and good channel conditions increase the likelihood of successful transmissions. Note that in the remote estimation of linear Gaussian processes, the system is easier to stabilize if the source evolves slowly [8], [27]. This notable contradiction arises because the error covariance of linear systems increases monotonically with time and only drops when a new measurement is received. From this perspective, the Markovian nature helps resist lasting impact.

Remark 4: The convergence condition depends on the source pattern and how we define the “age”. If the age is defined as the time elapsed since the last data reception (i.e., AoI), then the convergence condition $\mathrm { i s } ^ { 8 }$

$$
\lim _ {\delta \rightarrow \infty} \frac {g (\delta + 1)}{g (\delta)} <   \frac {1}{p _ {f}}.\tag{25}
$$

We note that (25) is independent of the source statistics. This implies that AoI is ineficient for Markovian sources.

If AoII is considered, the condition becomes

$$
\lim _ {\delta \rightarrow \infty} \frac {g (\delta + 1)}{g (\delta)} <   \frac {1}{1 - \min _ {i \neq j} \left\{Q _ {i , j} p _ {f} + Q _ {i , i} p _ {s} \right\}}.\tag{26}
$$

Given that

$$
\frac {1}{\max _ {i} \left\{Q _ {i , i} \right\} p _ {f}} > \frac {1}{1 - \min _ {i \neq j} \left\{Q _ {i , j} p _ {f} + Q _ {i , i} p _ {s} \right\}} > \frac {1}{p _ {f}},\tag{27}
$$

it follows that the more information we utilize in defining the $ { \mathbf { \hat { \phi } } } ^ { \mathrm { a g e } ^ { \mathrm { , * } } }$ , the more relaxed the restrictions on age functions will be.

As a result, we provide several age functions and derive their convergence conditions. It reveals that an optimal policy trivially exists when the age functions are bounded, linear, or logarithmic; it also holds for exponential functions with rate constraints. Similar analyses can be applied to other age metrics, e.g., [20], [21], [22], [38].

Corollary 1: The assertion of Theorem 1 holds if:

i. $g _ { i , j } ( \delta )$ is an upper bounded clipping function, i.e.,

$$
g _ {i, j} (\delta) = \left\{ \begin{array}{l l} g _ {i, j} (\delta), & \mathrm{if} \delta <   \Delta_ {\max}, \\ g _ {i, j} (\Delta_ {\max}), & \mathrm{if} \delta \geq \Delta_ {\max}, \end{array} \right.
$$

where $\Delta _ { \mathrm { m a x } }$ is a finite constant.

ii. $g _ { i , j } ( \delta ) = \alpha \delta + \beta$ is linear, where $\alpha \geq 0 .$

iii. $g _ { i , j } ( \delta ) = \log ( \alpha \delta ) + \beta$ is logarithmic, where $\alpha \geq 0 .$

iv. $g _ { i , j } ( \delta ) = \alpha ^ { \beta \delta } + \zeta$ is an exponential function, where the base and power satisfy $\alpha ^ { \beta } < 1 / ( Q _ { i , i } p _ { f } )$ . For example, if $g _ { i , j } ( \delta ) = e ^ { \beta \delta } + \zeta ,$ , we impose $0 \leq \beta < - \ln { ( Q _ { i , i } p _ { f } ) } ;$ if $g _ { i , j } ( \delta ) = \alpha ^ { \delta } + \zeta ,$ we impose $1 \leq \alpha < 1 / ( Q _ { i , i } p _ { f } )$

## B. Structure of an Optimal Policy

Next, we show that the optimal policy has a switching structure. This result significantly remedies the “curse of memory” and the “curse of dimensionality.” Moreover, under Assumption 1, we show that the optimal policy degenerates into a threshold policy, i.e., featuring identical thresholds.

Theorem 2: The optimal policy, if it exists, exhibits a switching structure. That is, for any given estimation error $( i , j )$ with an age $\delta \geq 1$ , the sensor initiates a transmission only when δ exceeds a fixed threshold $\tau _ { i , j } ^ { * } \geq 1$ . Formally,

$$
\pi^ {*} (s) = \left\{ \begin{array}{l l} 1, & \text { if } \delta \geq \tau_ {i, j} ^ {*}, i \neq j, \\ 0, & \text { otherwise }, \end{array} \right.\tag{28}
$$

where $\tau _ { i , j } ^ { * } = 1$ means always transmitting in estimation error $( i , j )$ , whereas $\tau _ { i , j } ^ { * } $ ∞ means no transmission.

Proof: See Appendix D.

Combining Lemma 1 and Theorem 2 gives the following: Corollary 2: Under Assumption 1, the optimal policy degenerates to a simple threshold policy, i.e., $\tau _ { i , j } ^ { * } = \tau ^ { * } , \forall i \neq j$

Proof: See Appendix E.

Remark 5: The nice property of the switching policy (28) is its simplicity in implementation and computation: i) to embed the optimal policy in the sensor memory, one only needs to store at most $M ( M - 1 )$ threshold values instead of all possible state-action pairs; ii) to implement the policy in a real-time sensor scheduler, trigger a transmission only when the age of error exceeds the threshold and remain silent otherwise; iii) to compute the optimal policy, it sufices to search for a small number of optimal thresholds as opposed to solving a highdimensional dynamic programming recursion.

Remark 6: Theorem 2 answers the fundamental question of “what and when to transmit”. Distortion-optimal policies specify a deterministic mapping from estimation error to transmission decision [11], guiding us on “whether to transmit when a certain error occurs”. By exploiting the lasting impact, our approach further determines the optimal timing to initiate a transmission for each estimation error. Therefore, existing results on distortion can be viewed as special cases of our framework where the thresholds are restricted to $\tau _ { i , j } ^ { * } ~ = ~ 1$ (always-transmit) or $\tau _ { i , j } ^ { * }  \infty$ (non-transmit). An important takeaway is that the more semantic attributes we utilize, the fewer transmissions are needed.

## C. Problem Approximation and Asymptotic Optimality

We have shown several convenient properties of the optimal policy. However, it is challenging to analytically calculate the switching policy for general source patterns and age functions because: i) Computing the stationary distribution $\mu ^ { \pi }$ of the underlying system induced by a switching policy π is a nontrivial task. ii) The average cost $\begin{array} { r } { \mathcal { L } ( \pi ) = \sum _ { s \in \mathcal { S } } \mu ^ { \pi } ( s ) l ( s , \pi ( s ) ) } \end{array}$ may not have closed-form expressions for general cases. iii) Even with such results at hand, ${ \mathcal { L } } ( \pi )$ is a high dimensional and non-convex function, which does not translate into analytical expressions for the optimal thresholds [22].

Thus, we resort to numerical methods to compute the optimal policy. Although Theorem 2 considerably reduces the policy searching space, finding the optimal thresholds is still challenging as we cannot iterate over infinitely many states. To make the problem numerically tractable, we truncate the age process and propose a finite-state approximate MDP. The truncated AoCE is defined as

$$
\Delta_ {t} (N) := \min \{\Delta_ {t}, N \},\tag{29}
$$

where $\Delta _ { t }$ is the original age process defined in (9), $N > 0$ is the truncation size. In this way, the age associated with each estimation error $( i , j )$ is confined within

$$
\mathcal {S} _ {i, j} ^ {N} = \left\{ \begin{array}{l l} \{(i, j, \delta): 1 \leq \delta \leq N \}, & \text { if } i \neq j, i \in \mathcal {X} _ {\mathrm{ap}}, \\ \{(i, j, 1) \}, & \text { if } i \neq j, i \in \mathcal {X} _ {\mathrm{p}}. \end{array} \right.\tag{30}
$$

The truncated state space is $\begin{array} { r } { S ^ { N } = S _ { 0 } \bigcup _ { i \neq j } S _ { i , j } ^ { N } } \end{array}$

The state space truncation, however, inevitably changes the stationary distribution of the induced Markov chain, yielding inconsistent system performance. Consequently, an optimal policy for the truncated $\mathrm { M D P ^ { 9 } }$ may be suboptimal for the original problem. Generally, there is no guarantee that the truncated MDP will converge to the original one as N approaches infinity [46]. Thus, we will be concerned with the performance loss caused by state space truncation. Fortunately, the following result establishes the asymptotic optimality of the truncated MDP, and we shall feel safe to truncate the AoCE with an appropriately chosen N.

Theorem 3: Suppose Assumption 2 holds. Let ${ \mathcal { L } } ^ { * } ( N )$ denote the minimal cost of the truncated MDP. Then, $\mathcal { L } ^ { * } ( N )$ converges to the optimal value $\mathcal { L } ^ { * } ,$ , i.e., lim<sub>N</sub> $\ L _ { \infty } \ L ^ { * } ( N ) \ \to \ { \mathcal { L } } ^ { * }$ , at an exponential rate of ma $\mathfrak { c } _ { i \in \mathcal { X } _ { \mathrm { a p } } } \{ ( Q _ { i , i } p _ { f } ) ^ { N } \}$

Proof: See Appendix F.

## D. Structured Policy Iteration Algorithm

Classical unstructured policy iteration methods can be applied to solve the Bellman equation (24) and obtain an optimal stationary deterministic policy [39], [47]. Let $\Pi ^ { \mathrm { S D } }$ and

Π<sup>∗</sup> denote the space of stationary deterministic policies and the space of switching policies, respectively, where $\Pi ^ { * } \subset \Pi ^ { \mathrm { S D } }$ Assume the AoCE comprises m $( m = | \mathcal { X } _ { \mathrm { a p } } | ( M - 1 ) \leq M ( M - 1 ) )$ sub age processes (see Remark 2), each with a truncation size of $N \left( m \ll N \right)$ . Recall that there are $| S ^ { N } | = M ^ { 2 } – m + m N$ states and $| { \mathcal { A } } | = 2$ possible actions. The numbers of possible policies in Π<sup>∗</sup> and $\bar { \Pi } ^ { \mathrm { S D } }$ are given by

$$
| \Pi^ {*} | = N ^ {m}, | \Pi^ {\mathrm{SD}} | = | \mathcal {A} | ^ {| \mathcal {S} ^ {N} |} = 2 ^ {M ^ {2} - m + m N} \approx 2 ^ {m N}.
$$

Taking a logarithm of these numbers yields

$$
\log_ {2} (| \Pi^ {*} |) = m \log_ {2} (N) \ll \log_ {2} (| \Pi^ {\mathrm{SD}} |) = m N.
$$

Therefore, the reduction in the size of the structured policy space is quite significant compared to the set of all deterministic policies. Moreover, unstructured iteration methods evaluate all possible policies in a stochastic manner, which makes the convergence rate even slower.

Next, we propose a structured policy iteration (SPI) algorithm that exploits the switching structure established in Theorem 2. The algorithm proceeds as follows:

1) Initialization: Arbitrarily select an initial policy $\pi ^ { n }$ , a reference state $s _ { \mathrm { r e f } } .$ , and set $n = 0 .$ . Choose a truncation size N such that $( Q _ { i , i } p _ { f } ) ^ { N } < \epsilon$ for all $i \in \mathcal { X } _ { \mathrm { a p } }$ , where $\epsilon > 0$ is an arbitrarily small constant.

2) Policy Evaluation: Find a scalar ${ \mathcal { L } } ^ { n }$ and a vector $h ^ { n }$ by solving

$$
\mathcal {L} ^ {n} + h ^ {n} (s) = l \left(s, \pi^ {n} (s)\right) + \sum_ {s ^ {\prime} \in \mathcal {S} ^ {N}} P _ {s, s ^ {\prime}} \left(\pi^ {n} (s)\right) h ^ {n} \left(s ^ {\prime}\right)
$$

for all $s \in S ^ { N }$ such that $h ^ { n } ( s _ { \mathrm { r e f } } ) = 0$

3) Policy Improvement: For each error $( i , j ) .$ , update $\pi ^ { n + 1 } ( i , j , \delta )$ in the increasing order of the AoCE δ:

a. Initialize $s = ( i , j , \delta )$ with $\delta = 1$

b. Update the policy as

$$
\pi^ {n + 1} (s) = \underset {a \in \mathcal {A}} {\arg \min} \left[ l (s, a) + \sum_ {s ^ {\prime} \in \mathcal {S} ^ {N}} P _ {s, s ^ {\prime}} (a) h ^ {n} (s ^ {\prime}) \right].
$$

c. If $\pi ^ { n + 1 } ( s ) = 1$ , the optimal action for all subsequent states $s ^ { \prime } ~ = ~ ( i , j , \delta ^ { \prime } )$ with $\delta ^ { \prime } \ > \ \delta$ is to transmit without further computation. Thus, set $\pi ^ { n + 1 } ( s ^ { \prime } ) = 1$ for all $\delta ^ { \prime } \geq \delta$ and proceed to step $3 ( \mathrm { a } )$ with an unvisited error. Otherwise, increment δ by setting $s = ( i , j , \delta + 1 )$ and return to step 3(b).

4) Stopping Criterion: If $\pi ^ { n + 1 } = \pi ^ { n } .$ , the algorithm terminates with ${ \mathcal { L } } ^ { * } = { \mathcal { L } } ^ { n }$ and $\pi ^ { * } = \pi ^ { n } ;$ otherwise increase $n = n + 1$ and return to step 2.

The time complexity of SPI depends on the switching curve of the optimal policy rather than the full state space. The total number of operations in step 3 scales as $\textstyle \sum _ { i \neq j } \tau _ { i , j } ^ { * } .$ , which is bounded by $\mathcal { O } ( M ^ { 2 } N )$ . This is significantly smaller than the $\mathcal { O } ( | \mathcal { S } ^ { N } | ^ { 2 } | \dot { \mathcal { A } } | )$ complexity of classical policy iteration. For instance, when $M = N = 1 0$ , SPI requires at most $M ^ { 2 } N = 1 0 ^ { 3 }$ operations, while classical method involves $\vert \boldsymbol { S } ^ { N } \vert ^ { 2 } \vert \boldsymbol { \mathcal { A } } \vert \approx 2 \times 1 0 ^ { 6 }$ operations.

Remark 7: We note that, while it is feasible to obtain an asymptotically optimal policy for general source patterns and age functions through age process truncation, Assumption 2 remains a necessary prerequisite for the theorems established earlier. For instance, consider a digital twin that maintains a virtual representation of a physical system. It is essential to ensure that the policy computed in the virtual twin yields bounded average costs when applied to the real system.

TABLE I  
OPTIMAL THRESHOLDS FOR DIFFERENT COMMUNICATION COSTS λ WITH $p _ { s } = 0 . 9 , N = 2 0$

<table><tr><td rowspan="2">λ</td><td colspan="3">Switching policy</td><td>Distortion</td><td>AoI</td><td>AoII</td></tr><tr><td>Missed alarms</td><td>False alarms</td><td>Normal errors</td><td>All errors</td><td>All states</td><td>All errors</td></tr><tr><td>0</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td></tr><tr><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td><td>2</td><td>1</td></tr><tr><td>2</td><td>1</td><td>1</td><td>∞</td><td>∞</td><td>2</td><td>1</td></tr><tr><td>3</td><td>2</td><td>3</td><td>∞</td><td>∞</td><td>3</td><td>1</td></tr><tr><td>4</td><td>3</td><td>11</td><td>∞</td><td>∞</td><td>3</td><td>1</td></tr><tr><td>5</td><td>3</td><td>∞</td><td>∞</td><td>∞</td><td>3</td><td>2</td></tr><tr><td>6</td><td>3</td><td>∞</td><td>∞</td><td>∞</td><td>4</td><td>2</td></tr><tr><td>7</td><td>3</td><td>∞</td><td>∞</td><td>∞</td><td>4</td><td>3</td></tr></table>

TABLE II

OPTIMAL THRESHOLDS FOR DIFFERENT CHANNEL CONDITIONS $p _ { s }$ WITH $\lambda = 3 , N = 2 0$

<table><tr><td rowspan="2"> $p_s$ </td><td colspan="3">Switching policy</td><td>Distortion</td><td>AoI</td><td>AoII</td></tr><tr><td>Missed alarms</td><td>False alarms</td><td>Normal errors</td><td>All errors</td><td>All states</td><td>All errors</td></tr><tr><td>0.1</td><td>1</td><td>∞</td><td>∞</td><td>∞</td><td>4</td><td>5</td></tr><tr><td>0.2</td><td>1</td><td>∞</td><td>∞</td><td>∞</td><td>3</td><td>3</td></tr><tr><td>0.3</td><td>1</td><td>∞</td><td>∞</td><td>∞</td><td>3</td><td>2</td></tr><tr><td>0.4</td><td>2</td><td>∞</td><td>∞</td><td>∞</td><td>3</td><td>2</td></tr><tr><td>0.5</td><td>2</td><td>∞</td><td>∞</td><td>∞</td><td>3</td><td>1</td></tr><tr><td>0.6</td><td>3</td><td>∞</td><td>∞</td><td>∞</td><td>3</td><td>1</td></tr><tr><td>0.7</td><td>3</td><td>10</td><td>∞</td><td>∞</td><td>3</td><td>1</td></tr><tr><td>0.8</td><td>3</td><td>5</td><td>∞</td><td>∞</td><td>3</td><td>1</td></tr><tr><td>0.9</td><td>2</td><td>3</td><td>∞</td><td>∞</td><td>3</td><td>1</td></tr><tr><td>1.0</td><td>2</td><td>2</td><td>∞</td><td>∞</td><td>3</td><td>1</td></tr></table>

## V. NUMERICAL RESULTS

In this section, we provide numerical simulations to illustrate our results on the optimal switching policy.

## A. Behavioral Analysis

In the first example, we show the impact of significanceaware non-linear aging on the switching curve. To isolate the efect of other factors, we consider a symmetric source of the form in (12) with the following parameters: $M = 4 , p =$ $0 . 1 , \bar { p } = 0 . 7 ,$ , and $D _ { i , j } = 1 , \forall i \neq j .$ We assign exponential age functions to missed alarms and logarithmic age functions to false alarms, i.e.,

$$
g _ {i, j} (\delta) = \left\{ \begin{array}{l l} e ^ {0. 3 \delta}, & \text { if } i = 1, j \neq 1, \\ \log (\delta) + 1, & \text { if } i \neq 1, j = 1, \\ 1, & \text { otherwise }. \end{array} \right.
$$

This assignment satisfies the convergence condition (23). By Theorem 2, there exists an optimal switching policy.

The optimal thresholds for diferent communication costs λ, with a fixed success probability $p _ { s } ,$ , are shown in Table I. Similarly, the thresholds for diferent $p _ { s }$ , with a fixed λ, are presented in Table II. We use the SPI to find the optimal switching policy. The AoI- and AoII-optimal policies are obtained by classical policy iteration [39]. When communication is costly or the channel condition is relatively poor, the optimal switching policy is to transmit less frequently (or never transmit) in false alarms and normal errors while consistently prioritizing missed alarms. In contrast, the distortion-optimal policy either initiates transmissions for all errors $( \mathrm { i } . \mathrm { e } . , \tau _ { i , j } =$ 1 $\forall i \ne j )$ when communication is inexpensive $( \lambda \leq 1 )$ or remains silent otherwise $( \mathrm { i . e . , } \tau _ { i , j } \to \infty , \forall i \neq j )$ . Due to source symmetry, the AoI- and AoII-optimal policies specify a single threshold for all errors [21]. The AoI metric shows obvious disadvantages as it completely ignores the source pattern and initiates transmissions even in synced states. The AoII metric is also ineficient in our problem since it treats all errors equally, resulting in excessive transmissions for less critical errors. From Table II, we observe that the optimal threshold for missed alarms does not always increase as the channel quality $p _ { s }$ degrades. The reason is that the sensor must schedule missed alarms more frequently to counteract the exponential growth of the lasting cost caused by the high probability of transmission failures. Therefore, the significance-aware AoCE ofers more informed decisions and extends the current understanding of distortion and information aging.

## B. Performance Comparisons

We now consider a general asymmetric source with

$$
Q = \left[ \begin{array}{c c c c} 0. 7 & 0. 1 & 0. 1 & 0. 1 \\ 0. 0 5 & 0. 7 & 0. 1 5 & 0. 1 \\ 0. 1 & 0. 1 & 0. 6 & 0. 2 \\ 0. 0 5 & 0. 1 & 0. 0 5 & 0. 8 \end{array} \right].
$$

The other parameters are the same as in the first example. For comparison purposes, we consider the following rule-based policies [10], [16]:

• Randomized: The sensor transmits at every slot t with a fixed probability $p _ { \alpha } \leq 1$

• Periodic: The sensor transmits every $d _ { \mathrm { t h } } \ \geq \ 1$ slots, and remains salient otherwise.

• Reactive: A new transmission is triggered only on state changes, i.e., $X _ { t } \neq X _ { t - 1 }$

• Error-triggered: A new transmission is triggered whenever an error occurs, i.e., $X _ { t } \neq \hat { X } _ { t - 1 }$

• Threshold: A new transmission is triggered once the AoCE exceeds a threshold $\delta _ { \mathrm { t h } } ~ \geq ~ 1$ , irrespective of the instantaneous estimation error. The optimal threshold policy is global optimal when the source is symmetric and all states are equally important (see Corellary 2).

The first three policies are open-loop policies since they do not require feedback links. The optimal values $p _ { \alpha } ^ { * } , \ d _ { \mathrm { t h } } ^ { * } .$ and $\delta _ { \mathrm { t h } } ^ { * }$ for the randomized, periodic, and threshold policies are obtained by brute force search. When testing policy performance, we take the average cost over $1 0 ^ { 7 }$ samples. A comparison of these policies is summarized in Table III. It is observed that when communication is cost-free $( \lambda = 0 )$ , most policies adopt the always-transmit strategy. As λ increases, the classic rule-, distortion- and age-based policies become increasingly ineficient. This is because they disregard data significance and transmit measurements in less critical errors. Specifically, they make decisions based on insuficient statistics. For example, the distortion policy relies on $( X _ { t } , \hat { X } _ { t } )$ , while the threshold policy utilizes only the AoCE $\Delta _ { t }$

TABLE III  
PERFORMANCE COMPARISON OF DIFFERENT POLICIES WITH $p _ { s } = 0 . 9 , N = 2 0$

<table><tr><td rowspan="2">λ</td><td colspan="9">Achievable minimal average costs</td></tr><tr><td>Randomized</td><td>Periodic</td><td>Reactive</td><td>Error-triggered</td><td>Threshold</td><td>Distortion</td><td>AoI</td><td>AoII</td><td>Switching</td></tr><tr><td>0</td><td>0.31</td><td>0.31</td><td>0.43</td><td>0.31</td><td>0.31</td><td>0.31</td><td>0.31</td><td>0.31</td><td>0.31</td></tr><tr><td>1</td><td>0.93</td><td>0.85</td><td>0.72</td><td>0.62</td><td>0.62</td><td>0.59</td><td>0.84</td><td>0.62</td><td>0.59</td></tr><tr><td>2</td><td>1.46</td><td>1.05</td><td>0.98</td><td>0.91</td><td>0.88</td><td>1.32</td><td>1.14</td><td>0.91</td><td>0.73</td></tr><tr><td>3</td><td>1.20</td><td>1.20</td><td>1.27</td><td>1.21</td><td>0.97</td><td>1.34</td><td>1.42</td><td>1.14</td><td>0.80</td></tr><tr><td>4</td><td>1.20</td><td>1.20</td><td>1.55</td><td>1.50</td><td>1.01</td><td>1.34</td><td>1.65</td><td>1.34</td><td>0.85</td></tr><tr><td>5</td><td>1.20</td><td>1.20</td><td>1.83</td><td>1.80</td><td>1.04</td><td>1.34</td><td>1.84</td><td>1.34</td><td>0.88</td></tr></table>

The switching curve also depends on the source pattern. For instance, the optimal thresholds for $\lambda = 3$ are obtained as

$$
[ \tau_ {i, j} ^ {*} ] _ {4 \times 4} = \left[ \begin{array}{c c c c} \infty & 2 & 2 & 3 \\ 3 & \infty & \infty & \infty \\ \infty & \infty & \infty & \infty \\ 1 & 1 & 1 & \infty \end{array} \right].
$$

We observe that the thresholds for missed alarms (first row) are larger than those for normal errors (last row). This occurs because $Q _ { 4 , 4 }$ is large, and the system is likely to remain in these normal errors for an extended period if no measurements are received. So it is beneficial to schedule frequently these normal errors, even though their age penalties are relatively small. In outline, the switching policy determines the optimal timing for data transmission based on the significance and dynamic evolution of estimation errors. This highlights the efectiveness of exploiting significance and timing aspects of information in such systems.

## VI. CONCLUSION

In this paper, we have investigated the semantics-aware remote estimation of prioritized Markov chains through the significance-aware AoCE. We first give suficient conditions for the existence of an optimal policy. We prove that a switching policy is optimal and develop a structure-aware algorithm to find the optimal thresholds with reduced computation. Numerical comparisons show that the optimal policy can be much better than existing rule-, distortion- and age-based policies. The results in this paper generalize recent research on distortion and information aging.

## APPENDIX A PROOF OF LEMMA 1

The AoCE $\Delta _ { t }$ is a suficient statistic if it satisfies [45]:

1) the controlled Markov property

$$
\operatorname * {P r} [ \Delta_ {t + 1} | I _ {t}, A _ {t} ] = \operatorname * {P r} [ \Delta_ {t + 1} | \Delta_ {t}, A _ {t} ],\tag{31}
$$

2) and the absorbing property

$$
\operatorname * {P r} [ c (I _ {t}) | I _ {t}, A _ {t} ] = \operatorname * {P r} [ c (\Delta_ {t}) | \Delta_ {t}, A _ {t} ].\tag{32}
$$

Recall that the AoCE (9) depends on the source pattern Q and transmission decision $A _ { t } .$ . Therefore, knowing the current age $\Delta _ { t }$ is inadequate for inferring the next age $\Delta _ { t + 1 }$ . When the transition matrix Q is of the special form described in (12), the state change probabilities become independent of the current state $X _ { t }$ and the target state $X _ { t + 1 }$ . Hence, it makes no diference which error the system encounters. What matters is whether the system is in an erroneous state and how long it has stayed there. This information is fully captured by the age $\Delta _ { t } .$ . From the system dynamics in (15)–(17), the transition probabilities of $\Delta _ { t }$ are given by

$$
\begin{array}{l} \operatorname * {P r} [ \delta^ {\prime} | \delta , 0 ] = \left\{ \begin{array}{l l} \bar {p}, & \text { if } \delta = 0, \delta^ {\prime} = 0, \\ 1 - \bar {p}, & \text { if } \delta = 0, \delta^ {\prime} = 1, \\ p, & \text { if } \delta > 0, \delta^ {\prime} = 0, \\ \bar {p}, & \text { if } \delta > 0, \delta^ {\prime} = \delta + 1, \\ 1 - p - \bar {p}, & \text { if } \delta > 0, \delta^ {\prime} = 1, \end{array} \right. \\ \operatorname * {P r} [ \delta^ {\prime} | \delta , 1 ] = \left\{ \begin{array}{l l} \bar {p}, & \text { if } \delta = 0, \delta^ {\prime} = 0, \\ 1 - \bar {p}, & \text { if } \delta = 0, \delta^ {\prime} = 1, \\ \bar {p} p _ {s} + p p _ {f}, & \text { if } \delta > 0, \delta^ {\prime} = 0, \\ \bar {p} p _ {f}, & \text { if } \delta > 0, \delta^ {\prime} = \delta + 1, \\ 1 - \bar {p} - p p _ {f}, & \text { if } \delta > 0, \delta^ {\prime} = 1. \end{array} \right. \end{array}\tag{33}
$$

(34)

Hence, the controlled Markov property follows. Further, when the source is non-prioritized, the cost function becomes $c ( I _ { t } ) =$ $D g ( \Delta _ { t } )$ , which satisfies the absorbing property.

## APPENDIX B PROOF OF LEMMA 2

Since the AoCE ∆ is uniquely determined by the realization of $\boldsymbol { Z _ { t } } = ( X _ { t } , \boldsymbol { \hat { X } _ { t } } )$ , it sufices to show that the subsystem $Z _ { t } ,$ , when controlled by the always-transmit policy, is positive recurrent. From (15)–(17), the state transition matrix of $Z _ { t }$ under the always-transmit policy are obtained as

$$
R = (R _ {z, z ^ {\prime}}, z, z ^ {\prime} \in \mathcal {Z}),\tag{35}
$$

where ${ \mathcal { Z } } = { \mathcal { X } } \times { \mathcal { X } }$ and

$$
\begin{array}{l} R _ {z, z ^ {\prime}} = \operatorname * {P r} [ Z _ {t + 1} = z ^ {\prime} | Z _ {t} = z, A _ {t} = 1 ] \\ = \left\{ \begin{array}{l l} Q _ {i, k} p _ {s}, & \text { if } z = (i, j), z ^ {\prime} = (k, i), \\ Q _ {i, k} p _ {f}, & \text { if } z = (i, j), z ^ {\prime} = (k, j), \\ Q _ {i, k}, & \text { if } z = (i, i), z ^ {\prime} = (k, i), \\ 0, & \text { otherwise }. \end{array} \right. \end{array}\tag{36}
$$

Given that $Z _ { t }$ is a finite-state Markov chain, the positive recurrence property is verified if R is irreducible [48]; that is, every pair of states $( z , z ^ { \prime } )$ communicates with each other. Let $z = ( i , j )$ and $z ^ { \prime } = ( m , n )$ be two distinct states in Z. Since $Q$ is irreducible, the source can jump from state i to state n in a finite number of steps. Suppose this transition takes $t _ { 1 }$ steps and all transmission attempts fail. This probability is

$$
\operatorname * {P r} [ (i, j) \rightarrow (n, j) ] = Q _ {i, n} ^ {t _ {1}} (p _ {f}) ^ {t _ {1}} > 0.\tag{37}
$$

![](images/d6e794bda816589d11d3dea91773724d9a63be40c8f18fc4802e940e7a677c57.jpg)  
Fig. 5. The evolution of the AoCE on error $( i , j ) .$ Here, $Q _ { i , i } p _ { f }$ is the probability of remaining in this error after each transmission attempt, while $\bar { 1 } - Q _ { i , i } p _ { f }$ is the probability of leaving this error.

Suppose that in the subsequent time slot, a new measurement is received w.p. $p _ { s }$ and the estimate becomes n. After that, the source moves from state n to state m in $t _ { 2 }$ steps while all transmission attempts fail. Thus, we have

$$
\operatorname * {P r} [ (n, j) \to (m, n) ] = Q _ {n, m} ^ {t _ {2} + 1} (p _ {f}) ^ {t _ {2}} p _ {s} > 0.\tag{38}
$$

From (37) and (38), the probability of the system transitioning from state $z \ \mathrm { t o } \ z ^ { \prime }$ along the above sample path is

$$
\operatorname * {P r} [ z \to z ^ {\prime} ] = Q _ {i, n} ^ {t _ {1}} Q _ {n, m} ^ {t _ {2} + 1} (p _ {f}) ^ {t _ {1} + t _ {2}} p _ {s} > 0.\tag{39}
$$

Similarly, we can show that there exists a sample path from z<sup>0</sup> to z along which the probability $\mathrm { P r } [ z \ \gets \ z ^ { \prime } ]$ is positive. Therefore, the chain $Z _ { t }$ under the always-transmit policy is irreducible and positive recurrent. It follows that the expected first passage time from every state $z \ \mathrm { t o } \ z ^ { \prime }$ is finite.

## APPENDIX C PROOF OF THEOREM 1

Suficient conditions ensuring the existence of an optimal policy for average-cost MDPs with countably infinite state spaces are presented in [46, Corollary 7.5.10]. We need to verify the following conditions: (C1) Given any positive constant U, the set $S _ { U } : = \{ s \in S : l ( s , a ) \leq U$ for some a} is finite. (C2) There exists a distinguished state $z \in { \mathcal { S } }$ and $\mathrm { ~ a ~ } z -$ standard policy (see Definition 2). Based on the cost function (18), C1 holds trivially.

Definition 2: A stationary policy is called standard if the underlying system induced by the policy forms an irreducible and positive recurrent Markov chain. Further, if there exists a state z such that the expected first passage time and the expected first passage cost from any state s to z are finite, the policy is called z-standard.

To verify C2, let π be the always-transmit policy. By Lemma 2, there exists a state $z \in { \mathcal { S } } ,$ , say ${ z } = ( 0 , 0 , 0 )$ , such that π is standard and the expected first passage time from any state s to z is finite. It remains to show that the expected first passage cost from any state s to z is also finite. Since the AoCE drops upon error variations, it sufices to ensure that the expected cost incurred in each estimation error $( i , j )$ is finite. To establish this, we first define a fictitious “zero” state.

Definition 3: For each estimation error $( i , j ) , i \in \mathcal { X } _ { \mathrm { a p } } , i \neq j ,$ we define a fictitious “zero” state that consists of all the synced states and other estimation errors with unit age, i.e.,

$$
(i, j, 0) := \mathcal {S} _ {0} \cup \{(m, n, 1): \forall m \neq n, (m, n) \neq (i, j) \}.\tag{40}
$$

Fig. 5 depicts the evolution of the error holding time induced by the always-transmit policy. Assume the system is initialized in error $( i , j )$ with an age δ. The probability of the system staying in error $( i , j )$ for n consecutive time slots is

$$
p _ {i, j} (n) = (1 - Q _ {i, i} p _ {f}) (Q _ {i, i} p _ {f}) ^ {n}.\tag{41}
$$

The first passage cost along this sample path is

$$
M _ {i, j} (n) = \sum_ {t = 0} ^ {n} \left(D _ {i, j} g _ {i, j} (\delta + t) + \lambda\right) + \tilde {D},\tag{42}
$$

where $\tilde { D }$ is the cost incurred in the $\ " \mathrm { z e r o } ^ { \prime \prime }$ state. Since $\tilde { D }$ is a finite constant, we omit it for brevity.

From (41) and (42), the expected first passage cost is

$$
\begin{array}{l} \bar {M} _ {i, j} = \sum_ {n = 0} ^ {\infty} p _ {i, j} (n) M _ {i, j} (n) \\ \qquad = \sum_ {n = 0} ^ {\infty} (1 - Q _ {i, i} p _ {f}) (Q _ {i, i} p _ {f}) ^ {n} \big (D _ {i, j} g _ {i, j} (\delta + n) + \lambda \big) \\ \qquad = \lambda + (1 - Q _ {i, i} p _ {f}) D _ {i, j} \sum_ {n = 0} ^ {\infty} \xi_ {i, j} (n), \end{array}\tag{43}
$$

where $\xi _ { i , j } ( n ) = ( Q _ { i , i } p _ { f } ) ^ { n } g _ { i , j } ( \delta + n )$

The proof is therefore reduced to showing that the summation $\textstyle \sum _ { n = 0 } ^ { \infty } \xi _ { i , j } ( n )$ is finite. By the ratio test, the series $\{ \xi _ { i , j } ( n ) \} _ { n \geq 0 }$ converges if

$$
\lim _ {n \to \infty} \frac {\xi_ {i , j} (n + 1)}{\xi_ {i , j} (n)} <   1.\tag{44}
$$

Rearranging the terms yields

$$
\lim _ {n \rightarrow \infty} \frac {g _ {i , j} (\delta + n + 1)}{g _ {i , j} (\delta + n)} = \lim _ {n ^ {\prime} \rightarrow \infty} \frac {g _ {i , j} (n ^ {\prime} + 1)}{g _ {i , j} (n ^ {\prime})} <   \frac {1}{Q _ {i , i} p _ {f}}.
$$

This concludes our proof.

(45)

## APPENDIX D PROOF OF THEOREM 2

Recall that transmitting in synced states has no efect on the estimation performance but incurs additional communication costs (see Eq. (17)). Thus, we have

$$
\pi^ {*} (s) = 0, \text {   if   } i = j.\tag{46}
$$

We are therefore only interested in erroneous states. The switching structure implies that the optimal policy $\pi ^ { * } ( s )$ is monotonically non-decreasing in δ for any fixed estimation error $( i , j )$ . By Theorem 1, the optimal policy satisfies $\pi ^ { * } ( s ) =$ arg mi $\mathfrak { n } _ { a } f ( s , a )$ , where

$$
f (s, a) = l (s, a) + \sum_ {s ^ {\prime}} P _ {s, s ^ {\prime}} (a) h (s ^ {\prime}).\tag{47}
$$

Establishing structural results requires the submodularity property of $f ( s , a )$

Definition 4: For each error $( i , j )$ , where $i \in \mathcal { X } _ { \mathrm { a p } }$ and $i \neq j ,$ the states in the sub-space $\boldsymbol { S } _ { i , j }$ are ordered by the age δ. That is, for any two states s and s<sup>0</sup> in $\boldsymbol { S } _ { i , j }$ , we define $s \leq s ^ { \prime }$ if their age satisfies $\delta \leq \delta ^ { \prime }$

Definition 5: The function $f ( s , a )$ is submodular on $\begin{array} { r } { { \cal S } _ { i , j } \times \mathcal { A } , } \end{array}$ if for all $s ^ { \prime } \geq s$ and $a ^ { \prime } \geq a ,$ it satisfies the inequality

$$
f (s ^ {\prime}, a ^ {\prime}) + f (s, a) \leq f (s ^ {\prime}, a) + f (s, a ^ {\prime}).\tag{48}
$$

If the inequality is reversed, $f ( s , a )$ is called supermodular.

Lemma 3 ([47, Lemma 4.7.1]): If $f ( s , a )$ is submodular on $S _ { i , j } \ \times \mathcal { A }$ , the optimal policy for error $( i , j ) , \pi ^ { * } ( s ) \ =$ arg min $\iota _ { a \in { \mathcal { A } } } f ( s , a )$ , is non-decreasing in δ.

The proof is therefore reduced to verifying the inequality in (48). Based on the system state transition probabilities derived in Section III-C, the function $f ( s , a )$ can be expressed as

$$
\begin{array}{l} f (s, 0) = c (s) + Q _ {i, i} h (i, j, \delta + 1) + Q _ {i, j} h (j, j, 0) \\ \quad + \sum_ {k \neq i, j} Q _ {i, k} h (k, j, 1), \\ f (s, 1) = c (s) + \lambda + Q _ {i, i} p _ {s} h (i, i, 0) + \sum_ {k _ {1} \neq i} Q _ {i, k _ {1}} p _ {s} h (k _ {1}, i, 1) \\ \quad + Q _ {i, i} p _ {f} h (i, j, \delta + 1) + Q _ {i, j} p _ {f} h (j, j, 0) \\ \quad + \sum_ {k _ {2} \neq i, j} Q _ {i, k _ {2}} p _ {f} h (k _ {2}, j, 1). \end{array} \tag {5}\tag{49}
$$

(50)

Substituting (49) and (50) into (48) yields

$$
\begin{array}{l} f (s ^ {\prime}, 1) + f (s, 0) - f (s ^ {\prime}, 0) - f (s, 1) \\ = - Q _ {i, i} p _ {s} \Big (h (i, j, \delta^ {\prime} + 1) - h (i, j, \delta + 1) \Big). \end{array}\tag{51}
$$

We show in Theorem 4 that $h ( i , j , \delta )$ is non-decreasing in $\delta .$ We can thus conclude that $f ( s , a )$ is submodular on $\begin{array} { r } { S _ { i , j } \times \mathcal { A } } \end{array}$

Therefore, for each error $( i , j )$ , the optimal policy $\pi ^ { * } ( s )$ is non-decreasing in δ. That is, there exists a transmission threshold $\tau _ { i , j } .$ such that a transmission is initiated once the age $\delta$ exceeds this threshold. Formally, we write

$$
\pi^ {*} (s) = \left\{ \begin{array}{l l} 1, & \text { if } \delta \geq \tau_ {i, j} ^ {*}, i \neq j, \\ 0, & \text { if } 1 \leq \delta <   \tau_ {i, j} ^ {*}, i \neq j. \end{array} \right.\tag{52}
$$

Combining (46) and (52) yields the switching policy in (28). Theorem 4: h(s) is non-decreasing in δ for any fixed (i j).

Proof: Theorem 1 suggests that we can use the relative value iteration (RVI) [47] to solve the Bellman equation (24). For each iteration $n \geq 1$ , the RVI updates the value function using the following recursion:

$$
f ^ {n} (s, a) = l (s, a) + \sum_ {s ^ {\prime}} P _ {s, s ^ {\prime}} (a) h ^ {n - 1} (s ^ {\prime}),\tag{53}
$$

$$
\tilde {h} ^ {n} (s) = \min _ {a} f ^ {n} (s, a),\tag{54}
$$

$$
h ^ {n} (s) = \tilde {h} ^ {n} (s) - \tilde {h} ^ {n} (s _ {\mathrm{ref}}),\tag{55}
$$

where $s _ { \mathrm { r e f } } \in S$ is an arbitrary reference state. The sequences $\{ \tilde { h } ^ { n } ( s ) \}$ and $\{ h ^ { n } ( s ) \}$ converge as $n  \infty ~ [ 4 7 ]$ . Moreover, $\lambda ^ { * } =$ $\tilde { h } ( s _ { \mathrm { r e f } } )$ and $h ( s ) = \tilde { h } ( s ) - \tilde { h } ( s _ { \mathrm { r e f } } )$ are a solution to (24).

We prove the monotonicity of $h ( s )$ by induction. Choose $h ^ { 0 } ( i , j , \delta )$ to be non-decreasing in δ, i.e.,

$$
h ^ {0} (i, j, \delta) \leq h ^ {0} (i, j, \delta^ {\prime}), \forall \delta \leq \delta^ {\prime}.\tag{56}
$$

Assume that $h ^ { n } ( i , j , \delta )$ is non-decreasing in δ. We need to show that $h ^ { n + 1 } ( i , j , \delta )$ is still a non-decreasing function. By (53)–(55), we can write

$$
h ^ {n + 1} (s) = \min _ {a} f ^ {n + 1} (s, a) - \min _ {a} f ^ {n + 1} (s _ {\text { ref }}, a).\tag{57}
$$

By (49)–(50) and the induction hypothesis, we have

$$
\begin{array}{c} f ^ {n + 1} (s, 0) = c (s) + Q _ {i, i} h ^ {n} (i, j, \delta + 1) + Q _ {i, j} h ^ {n} (j, j, 0) \\ + \sum_ {k \neq i, j} Q _ {i, k} h ^ {n} (k, j, 1) \end{array}\tag{58}
$$

$$
\begin{array}{l} \leq c (s) + Q _ {i, i} h ^ {n} (i, j, \delta^ {\prime} + 1) + Q _ {i, j} h ^ {n} (j, j, 0) \\ \quad + \sum_ {k \neq i, j} Q _ {i, k} h ^ {n} (k, j, 1) \\ = f ^ {n + 1} (s ^ {\prime}, 0), \\ f ^ {n + 1} (s, 1) = c (s) + \lambda + Q _ {i, i} p _ {s} h ^ {n} (i, i, 0) \\ + \sum_ {k _ {1} \neq i} Q _ {i, k _ {1}} p _ {s} h ^ {n} (k _ {1}, i, 1) + Q _ {i, i} p _ {f} h ^ {n} (i, j, \delta + 1) \\ + Q _ {i, j} p _ {f} h ^ {n} (j, j, 0) + \sum_ {k _ {2} \neq i, j} Q _ {i, k _ {2}} p _ {f} h ^ {n} (k _ {2}, j, 1) \\ \leq c (s) + \lambda + Q _ {i, i} p _ {s} h ^ {n} (i, i, 0) \\ + \sum_ {k _ {1} \neq i} Q _ {i, k _ {1}} p _ {s} h ^ {n} (k _ {1}, i, 1) + Q _ {i, i} p _ {f} h ^ {n} (j, j, \delta^ {\prime} + 1) \\ + Q _ {i, j} p _ {f} h ^ {n} (j, j, 0) + \sum_ {k _ {2} \neq i, j} Q _ {i, k _ {2}} p _ {f} h ^ {n} (k _ {2}, j, 1) \\ = f ^ {n + 1} (s ^ {\prime}, 1). \end{array} \tag {5}\tag{59}
$$

It gives that

$$
\begin{array}{l} h ^ {n + 1} (s) = \min \left\{f ^ {n + 1} (s, 0), f ^ {n + 1} (s, 1) \right\} - \underset {a} {\min} f ^ {n + 1} \left(s _ {\text {ref}}, a\right) \\ \leq \min \left\{f ^ {n + 1} \left(s ^ {\prime}, 0\right), f ^ {n + 1} \left(s ^ {\prime}, 1\right) \right\} - \underset {a} {\min} f ^ {n + 1} \left(s _ {\text {ref}}, a\right) \\ = \underset {a} {\min} f ^ {n + 1} \left(s ^ {\prime}, a\right) - \underset {a} {\min} f ^ {n + 1} \left(s _ {\text {ref}}, a\right) \\ = h ^ {n + 1} \left(s ^ {\prime}\right). \end{array} \tag {6}\tag{60}
$$

Therefore, $h ^ { n + 1 } ( s )$ is a non-decreasing function. Since the monotonicity property is preserved as $n  \infty$ , we can conclude that h(s) is non-decreasing in $\delta$ for any fixed $( i , j )$ This completes the inductive proof. 

## APPENDIX E PROOF OF COROLLARY 2

Let Assumption 1 hold. By Lemma 1, the AoCE $\Delta _ { t }$ is a suficient statistic for the problem. Therefore, we need to show that the optimal policy to the MDP with system state $\Delta _ { t }$ and transition probabilities (33)–(34) is a threshold policy. Similar to Theorem 2, the proof is reduced to showing that the optimal policy is non-decreasing in δ. Thus, we will verify the submodularity of the function $f ( s , a )$ defined in (47).

Based on the state transition probabilities (33)–(34), f(s a) can be written as

$$
f (s, 0) = D g (\delta) + p h (0) + \bar {p} h (\delta + 1) + (1 - p - \bar {p}) h (1),\tag{61}
$$

$$
\begin{array}{c} f (s, 1) = D g (\delta) + \lambda + (\bar {p} p _ {s} + p p _ {f}) h (0) + \bar {p} p _ {f} h (\delta + 1) \\ \qquad + (1 - \bar {p} - p p _ {f}) h (1), \end{array}\tag{62}
$$

where p and $\bar { p }$ are defined in (12). Substituting (61) and (62) into the submodularity condition (48) yields

$$
\begin{array}{c} f (s ^ {\prime}, 1) + f (s, 0) - f (s ^ {\prime}, 0) - f (s, 1) \\ = - \bar {p} p _ {s} \big (h (\delta^ {\prime} + 1) - h (\delta + 1) \big). \end{array}\tag{63}
$$

We can show by induction that $h ( \delta )$ is a non-decreasing function. It follows that $f ( s , a )$ is submodular.

## APPENDIX F PROOF OF THEOREM 3

We prove the result by two steps:

1) For any given switching policy π, show that the cost of the truncated problem converges to the original one as $N \to \infty ,$ , i.e., lim $\mathsf { 1 } _ { N \to \infty } \mathcal { L } ( \pi , N ) \to \mathcal { L } ( \pi )$

2) Use the above result and the squeeze theorem to show that $\begin{array} { r } { \operatorname* { l i m } _ { N \to \infty } \mathcal { L } ^ { * } ( N ) \to \mathcal { L } ^ { * } } \end{array}$

Step 1: Recall that the optimal policy for the truncated MDP is a switching type as well. Let $\pi$ denote a switching policy with all threshold values less than $N , \mathrm { i . e . , } \tau _ { i , j } < N , \forall i \neq j .$ . Let $\mu$ and $\mu ^ { \prime }$ denote the stationary distribution of the original and truncated systems induced by policy π, respectively. Denote $S _ { i , j } ^ { \mathrm { i n } }$ and $\mathcal { S } _ { i , j } ^ { \mathrm { o u t } }$ as the sets of inner and outer states associated with error (i j), respectively, where

$$
\mathcal {S} _ {i, j} ^ {\mathrm{in}} := \{(i, j, \delta) \in \mathcal {S} _ {i, j}: 1 \leq \delta <   N \},\tag{64}
$$

$$
\mathcal {S} _ {i, j} ^ {\text { out }} := \{(i, j, \delta) \in \mathcal {S} _ {i, j}: \delta \geq N \}.\tag{65}
$$

Let $s _ { i , j } ^ { \mathrm { b } } = ( i , j , N )$ denote the boundary state of error $( i , j )$

Since the state space truncation does not afect the stationary probabilities of inner states, we have

$$
\mu (s) = \mu^ {\prime} (s), \quad \forall s \in \mathcal {S} _ {i, j} ^ {\mathrm{in}}.\tag{66}
$$

The boundary state $s _ { i , j } ^ { \mathrm { b } }$ absorbs the efect of all discarded states. Thus, we can write

$$
\mu^ {\prime} (s _ {i, j} ^ {\mathrm{b}}) = \sum_ {s \in \mathcal {S} _ {i, i} ^ {\mathrm{out}}} \mu (s) = \sum_ {k = 0} ^ {\infty} \mu (s _ {i, j} ^ {\mathrm{b}}) (Q _ {i, i} p _ {f}) ^ {k} = \frac {\mu (s _ {i , j} ^ {\mathrm{b}})}{1 - Q _ {i , i} p _ {f}}.\tag{67}
$$

For error (i j), the performance gap can be computed as

$$
\begin{array}{l} \sigma_ {i, j} (\pi , N) = \mathcal {L} _ {i, j} (\pi) - \mathcal {L} _ {i, j} (\pi , N) \\ \qquad = \sum_ {s \in \mathcal {S} _ {i, j} ^ {\mathrm{out}}} \mu (s) l (s, 1) - \mu^ {\prime} (s _ {i, j} ^ {\mathrm{b}}) l (s _ {i, j} ^ {\mathrm{b}}, 1) \\ \qquad = \sum_ {s \in \mathcal {S} _ {i, j} ^ {\mathrm{out}}} \mu (s) c (s) - \mu^ {\prime} (s _ {i, j} ^ {\mathrm{b}}) c (s _ {i, j} ^ {\mathrm{b}}) \\ \qquad = \mu (s _ {i, j} ^ {\mathrm{b}}) D _ {i, j} \sum_ {k = 0} ^ {\infty} \epsilon_ {i, j} (k), \end{array}\tag{68}
$$

where $\epsilon _ { i , j } ( k ) : = ( Q _ { i , i } p _ { f } ) ^ { k } \big ( g _ { i , j } ( k + N ) - g _ { i , j } ( N ) \big )$

By the ratio test, the summation $\textstyle \sum _ { k = 0 } ^ { \infty } \epsilon _ { i , j } ( k )$ is finite if

$$
\lim _ {k \rightarrow \infty} \frac {\epsilon_ {i , j} (k + 1)}{\epsilon_ {i , j} (k)} = Q _ {i, i} p _ {f} \lim _ {k \rightarrow \infty} \frac {g _ {i , j} (k + N + 1)}{g _ {i , j} (k + N))} <   1.\tag{69}
$$

Therefore, if Assumption 2 holds, the summation of the series $\{ \epsilon _ { i , j } ( k ) \} _ { k \geq 0 }$ is finite. Let $B _ { \mathrm { m a x } }$ be a finite constant such that $\textstyle \sum _ { k = 0 } ^ { \infty } \epsilon _ { i , j } ( k ) \leq B _ { \mathrm { m a x } }$ . It follows that

$$
\sigma_ {i, j} (\pi , N) \leq \mu (s _ {i, j} ^ {\mathrm{b}}) D _ {i, j} B _ {\max}.\tag{70}
$$

The stationary distribution of the boundary state $s _ { i , j } ^ { \mathrm { b } }$ is

$$
\mu (s _ {i, j} ^ {\mathrm{b}}) = \mu (i, j, 1) (Q _ {i, i}) ^ {\tau_ {i, j} - 1} (Q _ {i, i} p _ {f}) ^ {N - \tau_ {i, j}}.\tag{71}
$$

Substituting (71) into (70) and taking a limit as N → ∞ yields

$$
0 <   \lim _ {N \to \infty} \sigma_ {i, j} (\pi , N) \leq D _ {i, j} B _ {\max} \lim _ {N \to \infty} \mu (s _ {i, j} ^ {\mathrm{b}}) \to 0.\tag{72}
$$

Then, the overall performance gap satisfies

$$
\lim _ {N \to \infty} \sigma (\pi , N) = \lim _ {N \to \infty} \sum_ {i \neq j} \sigma_ {i, j} (\pi , N) \to 0.\tag{73}
$$

Therefore, for any given switching policy π, the average costs satisfy the inequality li $\mathfrak { m } _ { N \to \infty } \mathcal { L } ( \pi , N ) \to \mathcal { L } ( \pi )$

Step 2: Next, we rely on the squeeze theorem to prove the result [22]. Let $\pi ^ { * }$ and $\pi ^ { * } ( N )$ be the optimal policies for the original and truncated MDPs, respectively. Suppose N is chosen such that the optimal thresholds are smaller than N. From step 1 we have $\mathcal { L } ( \pi ) = \mathcal { L } ( \pi , N ) + \sigma ( \pi , N )$ for any switching policy π. It follows that

$$
\begin{array}{l} \mathcal {L} (\pi^ {*} (N), N) + \sigma (\pi^ {*}, N) \\ \stackrel {{(a)}} {{\leq}} \mathcal {L} (\pi^ {*}, N) + \sigma (\pi^ {*}, N) = \mathcal {L} (\pi^ {*}) \\ \stackrel {{(b)}} {{\leq}} \mathcal {L} (\pi^ {*} (N)) = \mathcal {L} (\pi^ {*} (N), N) + \sigma (\pi^ {*} (N), N). \end{array}\tag{74}
$$

Herein, (a) holds because $\pi ^ { * } ( N )$ solves the truncated MDP, (b) holds because $\pi ^ { * }$ solves the original MDP. Using the facts that $\mathcal { L } ( \pi ^ { * } ( N ) , N ) = \mathcal { L } ^ { * } ( N )$ and $\mathcal { L } ( \pi ^ { * } ) = \mathcal { L } ^ { * }$ , we obtain

$$
\mathcal {L} ^ {*} (N) + \sigma (\pi^ {*}, N) \leq \mathcal {L} ^ {*} \leq \mathcal {L} ^ {*} (N) + \sigma (\pi^ {*} (N), N).\tag{75}
$$

Rearranging the terms yields

$$
\mathcal {L} ^ {*} - \sigma (\pi^ {*} (N), N) \leq \mathcal {L} ^ {*} (N) \leq \mathcal {L} ^ {*} - \sigma (\pi^ {*}, N).\tag{76}
$$

Taking a limit as $N  \infty$ and using the fact that lim $\mathsf { 1 } _ { N \to \infty } \sigma ( \pi , N ) \to 0$ , we obtain

$$
\lim _ {N \to \infty} \mathcal {L} ^ {*} (N) \to \mathcal {L} ^ {*}.\tag{77}
$$

This completes the proof.

## REFERENCES

[1] J. Luo and N. Pappas, “Revisiting estimation quality: Significance-aware age of consecutive error,” in Proc. Int. Symp. Model. Optim. Mobile, Ad Hoc, Wireless Netw. (WiOpt), Linkoping, Sweden, May 2025.¨

[2] W. S. Wong and R. W. Brockett, “Systems with finite communication bandwidth constraints. I. State estimation problems,” IEEE Trans. Autom. Control, vol. 42, no. 9, pp. 1294–1299, Sep. 1997.

[3] J. P. Hespanha, P. Naghshtabrizi, and Y. Xu, “A survey of recent results in networked control systems,” Proc. IEEE, vol. 95, no. 1, pp. 138–162, Jan. 2007.

[4] L. Schenato, B. Sinopoli, M. Franceschetti, K. Poolla, and S. S. Sastry, “Foundations of control and estimation over lossy networks,” Proc. IEEE, vol. 95, no. 1, pp. 163–187, Jan. 2007.

[5] P. Park, S. Coleri Ergen, C. Fischione, C. Lu, and K. H. Johansson, “Wireless network design for control systems: A survey,” IEEE Commun. Surveys Tuts., vol. 20, no. 2, pp. 978–1013, 2nd Quart., 2018.

[6] J. Wu, Q.-S. Jia, K. H. Johansson, and L. Shi, “Event-based sensor data scheduling: Trade-of between communication rate and estimation quality,” IEEE Trans. Autom. Control, vol. 58, no. 4, pp. 1041–1046, Apr. 2013.

[7] A. Nayyar, T. Basar, D. Teneketzis, and V. V. Veeravalli, “Optimal strategies for communication and remote estimation with an energy harvesting sensor,” IEEE Trans. Autom. Control, vol. 58, no. 9, pp. 2246–2260, Sep. 2013.

[8] A. S. Leong, S. Dey, and D. E. Quevedo, “Sensor scheduling in variance based event triggered estimation with packet drops,” IEEE Trans. Autom. Control, vol. 62, no. 4, pp. 1880–1895, Apr. 2017.

[9] J. Chakravorty and A. Mahajan, “Fundamental limits of remote estimation of autoregressive Markov processes under communication constraints,” IEEE Trans. Autom. Control, vol. 62, no. 3, pp. 1109–1124, Mar. 2017.

[10] Y. Sun, Y. Polyanskiy, and E. Uysal, “Sampling of the Wiener process for remote estimation over a channel with random delay,” IEEE Trans. Inf. Theory, vol. 66, no. 2, pp. 1118–1135, Feb. 2020.

[11] J. Luo and N. Pappas, “Semantic-aware remote estimation of multiple Markov sources under constraints,” IEEE Trans. Commun., early access, May 20, 2025, doi: 10.1109/TCOMM.2025.3571950.

[12] L. Xie, S. Zou, Y. Xie, and V. V. Veeravalli, “Sequential (quickest) change detection: Classical results and new directions,” IEEE J. Sel. Areas Inf. Theory, vol. 2, no. 2, pp. 494–514, Jun. 2021.

[13] V. Krishnamurthy, “How to schedule measurements of a noisy Markov chain in decision making?,” IEEE Trans. Inf. Theory, vol. 59, no. 7, pp. 4440–4461, Jul. 2013.

[14] V. Raghavan and V. V. Veeravalli, “Quickest change detection of a Markov process across a sensor array,” IEEE Trans. Inf. Theory, vol. 56, no. 4, pp. 1961–1981, Apr. 2010.

[15] M. Kountouris and N. Pappas, “Semantics-empowered communication for networked intelligent systems,” IEEE Commun. Mag., vol. 59, no. 6, pp. 96–102, Jun. 2021.

[16] N. Pappas and M. Kountouris, “Goal-oriented communication for realtime tracking in autonomous systems,” in Proc. IEEE Int. Conf. Auto. Syst. (ICAS), Aug. 2021, pp. 1–5.

[17] M. Salimnejad, M. Kountouris, and N. Pappas, “Real-time reconstruction of Markov sources and remote actuation over wireless channels,” IEEE Trans. Commun., vol. 72, no. 5, pp. 2701–2715, May 2024.

[18] M. Salimnejad, M. Kountouris, and N. Pappas, “State-aware real-time tracking and remote reconstruction of a Markov source,” J. Commun. Netw., vol. 25, no. 5, pp. 657–669, Oct. 2023.

[19] A. Zakeri, M. Moltafet, and M. Codreanu, “Semantic-aware real-time tracking of a Markov source under sampling and transmission costs,” in Proc. 57th Asilomar Conf. Signals, Syst., Comput., Pacific Grove, CA, USA, Oct. 2023, pp. 694–698.

[20] G. Stamatakis, N. Pappas, and A. Traganitis, “Control of status updates for energy harvesting devices that monitor processes with alarms,” in Proc. IEEE Globecom Workshops (GC Wkshps), Dec. 2019, pp. 1–6.

[21] A. Maatouk, S. Kriouile, M. Assaad, and A. Ephremides, “The age of incorrect information: A new performance metric for status updates,” IEEE/ACM Trans. Netw., vol. 28, no. 5, pp. 2215–2228, Oct. 2020.

[22] J. Luo and N. Pappas, “Minimizing the age of missed and false alarms in remote estimation of Markov sources,” in Proc. 25th Int. Symp. Theory Algorithmic Found. Protoc. Des. Mobile Netw. Mobile Comput. (MobiHoc), Athens, Greece, Oct. 2024, pp. 381–386.

[23] G. M. Lipsa and N. C. Martins, “Remote state estimation with communication costs for first-order LTI systems,” IEEE Trans. Autom. Control, vol. 56, no. 9, pp. 2013–2025, Sep. 2011.

[24] X. Gao, E. Akyol, and T. Bas¸ar, “Optimal communication scheduling and remote estimation over an additive noise channel,” Automatica, vol. 88, pp. 57–69, Feb. 2018.

[25] J. Chakravorty and A. Mahajan, “Remote estimation over a packet-drop channel with Markovian state,” IEEE Trans. Autom. Control, vol. 65, no. 5, pp. 2016–2031, May 2020.

[26] S. Wu, X. Ren, S. Dey, and L. Shi, “Optimal scheduling of multiple sensors over shared channels with packet transmission constraint,” Automatica, vol. 96, pp. 22–31, Oct. 2018.

[27] S. Wu, X. Ren, Q.-S. Jia, K. H. Johansson, and L. Shi, “Learning optimal scheduling policy for remote state estimation under uncertain channel condition,” IEEE Trans. Control Netw. Syst., vol. 7, no. 2, pp. 579–591, Jun. 2020.

[28] W. Liu, D. E. Quevedo, Y. Li, K. H. Johansson, and B. Vucetic, “Remote state estimation with smart sensors over Markov fading channels,” IEEE Trans. Autom. Control, vol. 67, no. 6, pp. 2743–2757, Jun. 2022.

[29] S. Kaul, R. Yates, and M. Gruteser, “Real-time status: How often should one update?,” in Proc. IEEE INFOCOM, Orlando, FL, USA, Mar. 2012, pp. 2731–2735.

[30] A. Kosta, N. Pappas, and V. Angelakis, “Age of information: A new concept, metric, and tool,” Found. Trends Netw., vol. 12, no. 3, pp. 162–259, 2017.

[31] M. K. Chowdhury Shisher and Y. Sun, “On the monotonicity of information aging,” in Proc. IEEE INFOCOM - IEEE Conf. Comput. Commun. Workshops (INFOCOM WKSHPS), Vancouver, BC, Canada, May 2024, pp. 01–06.

[32] T. Z. Ornee and Y. Sun, “Sampling and remote estimation for the Ornstein–Uhlenbeck process through queues: Age of information and beyond,” IEEE/ACM Trans. Netw., vol. 29, no. 5, pp. 1962–1975, Oct. 2021.

[33] W. Chen, J. Wang, D. Shi, and L. Shi, “Event-based state estimation of hidden Markov models through a Gilbert–Elliott channel,” IEEE Trans. Autom. Control, vol. 62, no. 7, pp. 3626–3633, Jul. 2017.

[34] X. Liu, M. Cheng, D. Shi, and L. Shi, “Toward event-based state estimation for neuromorphic event cameras,” IEEE Trans. Autom. Control, vol. 68, no. 7, pp. 4281–4288, Jul. 2023.

[35] G. Chen, S. C. Liew, and Y. Shao, “Uncertainty-of-information scheduling: A restless multiarmed bandit framework,” IEEE Trans. Inf. Theory, vol. 68, no. 9, pp. 6151–6173, Sep. 2022.

[36] R. D. Yates, “The age of gossip in networks,” in Proc. IEEE Int. Symp. Inf. Theory (ISIT), Jul. 2021, pp. 2984–2989.

[37] B. Buyukates, M. Bastopcu, and S. Ulukus, “Version age of information in clustered gossip networks,” IEEE J. Sel. Areas Inf. Theory, vol. 3, no. 1, pp. 85–97, Mar. 2022.

[38] M. Salimnejad, M. Kountouris, A. Ephremides, and N. Pappas, “Version innovation age and age of incorrect version for monitoring Markovian sources,” in Proc. 22nd Int. Symp. Model. Optim. Mobile, Ad Hoc, Wireless Netw. (WiOpt), Seoul, South Korea, Jan. 2024, pp. 162–169.

[39] Y. Chen and A. Ephremides, “Minimizing age of incorrect information over a channel with random delay,” IEEE/ACM Trans. Netw., vol. 32, no. 4, pp. 2752–2764, Aug. 2024.

[40] I. Cosandal, N. Akar, and S. Ulukus, “Modeling AOII in push- and pull-based sampling of continuous time Markov chains,” in Proc. IEEE Conf. Comput. Commun. Workshops (IEEE INFOCOM), Vancouver, BC, Canada, May 2024, pp. 1–6.

[41] I. Cosandal, N. Akar, and S. Ulukus, “AoII-optimum sampling of CTMC information sources under sampling rate constraints,” in Proc. IEEE Int. Symp. Inf. Theory (ISIT), Athens, Greece, Jul. 2024, pp. 1391–1396.

[42] V. Krishnamurthy, Partially Observed Markov Decision Processes: From Filtering to Controlled Sensing. Cambridge, U.K.: Cambridge Univ. Press, 2016.

[43] O. C. Imer and T. Basar, “Optimal estimation with limited measurements,” in Proc. 44th IEEE Conf. Decis. Control, Dec. 2005, pp. 1029–1034.

[44] N. Akar and S. Ulukus, “Query-based sampling of heterogeneous CTMCs: Modeling and optimization with binary freshness,” IEEE Trans. Commun., vol. 72, no. 12, pp. 7705–7714, Dec. 2024.

[45] A. Mahajan and M. Mannan, “Decentralized stochastic control,” Ann. Oper. Res., vol. 241, nos. 1–2, pp. 109–126, 2014.

[46] L. I. Sennott, Stochastic Dynamic Programming and the Control of Queueing Systems. Hoboken, NJ, USA: Wiley, 1998.

[47] M. L. Puterman, Markov Decision Processes: Discrete Stochastic Dynamic Programming. Hoboken, NJ, USA: Wiley, 1994.

[48] R. G. Gallager, Discrete Stochastic Processes. New York, NY, USA: Taylor & Francis, 1997.

Jiping Luo (Graduate Student Member, IEEE) received the B.S. degree in electronics and information engineering from Dalian Maritime University, Dalian, China, in 2020, and the M.S. degree in information and communication engineering from Harbin Institute of Technology, Shenzhen, China, in 2023. He is currently pursuing the Ph.D. degree with the Department of Computer and Information Science, Linkoping University, Sweden. His research¨ interests include semantic communications, networked control systems, and stochastic optimization.

Nikolaos Pappas (Senior Member, IEEE) received the B.Sc. degree in computer science, the M.Sc. degree in computer science, the B.Sc. degree in mathematics, and the Ph.D. degree in computer science from the University of Crete, Greece, in 2005, 2007, 2012, and 2012, respectively. From 2005 to 2012, he was a Graduate Research Assistant with the Telecommunications and Networks Laboratory, Institute of Computer Science, Foundation for Research and Technology-Hellas, Heraklion, Greece; and a Visiting Scholar with the Institute of Systems Research, University of Maryland at College Park, College Park, MD, USA. From 2012 to 2014, he was a Post-Doctoral Researcher with the Department of Telecommunications, CentraleSupelec,´ France. He is currently an Associate Professor with the Department of Computer and Information Science, Linkoping University, Link¨ oping, Sweden.¨ His main research interests include the field of wireless communication networks, with an emphasis on semantics-aware communications, energy harvesting networks, network-level cooperation, age of information, and stochastic geometry. He has served as the Symposium Co-Chair for the IEEE International Conference on Communications in 2022. He is the General Chair of the 23rd International Symposium on Modeling and Optimization in Mobile, Ad hoc, and Wireless Networks (WiOpt 2025). He is an Area Editor of IEEE OPEN JOURNAL OF THE COMMUNICATIONS SOCIETY and an Expert Editor of invited papers of the IEEE COMMUNICATIONS LETTERS. He is an associate editor for four IEEE Transactions journals.
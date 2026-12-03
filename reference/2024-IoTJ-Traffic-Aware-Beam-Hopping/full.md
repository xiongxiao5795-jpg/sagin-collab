# Traffic-Aware Resource Management of Beam Hopping in Satellite-Enabled Internet of Things

Shuang Zheng , Xing Zhang , Senior Member, IEEE, Jaixin Zhan g , Member, IEEE, Peng Wang, and Wenbo Wang , Senior Member, IEEE

Abstract—Beam hopping (BH)-enhanced satellite-enabled Internet of Things (S-IoT) is a significant complement to terrestrial Internet of Things (IoT), and is also a key component of the nonterrestrial network (NTN)-enabled IoT. For BH low-Earth orbit (LEO) satellite IoT, efficient resource management is crucial for improving system performance. The joint allocation of multidimensional resources, such as time, frequency, and power, needs to be investigated urgently, with multiple purposes of maximizing the long-term throughput, minimizing the average delay of real time (RT) services and assuring the fairness. Involving both discrete and continuous variables, the multidimensional resources allocation problem is formulated as a multiobjective mixed integer programming problem. To address this problem, we transform it into two subproblems. First, the power optimization (PO) subproblem is approximated as a convex optimization problem and further solved. Subsequently, the beam scheduling subproblem is modeled as a Markov decision process. Furthermore, an action masking multiobjective double deep Q network (AMM-DDQN) algorithm is proposed based on Chebyshev scaling and action masking strategy. The simulation results demonstrate the convergence of the proposed AMM-DDQN algorithm, which outperforms the baseline methods in terms of multiple performances. Specifically, compared with the greedy with distance limit strategy, TopKDQN without PO method, TopKDQN method, genetic algorithm, and random method, the average delay of RT services of the proposed algorithm is reduced by 22.51%, 10.82%, 4.42%, 34.41%, and 52.13%, respectively, achieving QoS guarantees in BH LEO S-IoT.

Index Terms—Beam hopping (BH), deep reinforcement learning (DRL), multiobjective optimization, satellite-enabled Internet of Things (S-IoT).

## I. INTRODUCTION

N RECENT years, the fifth-generation (5G) technol-I ogy has been proven to enable the Internet of Things (IoT) to offer high-speed, high-throughput, and low-latency services [1], [2], [3]. It is expected that the sixth generation (6G) communication networks will make full use of spectrum resources and achieve seamless global coverage, supporting unlimited robust and reliable human–machine– object connections anytime and anywhere [4]. Due to spatial and environmental limitations, only a small percentage of land and ocean areas are currently covered by terrestrial networks. Specifically, less than 20% of the land area and less than 5% of the ocean area are covered, thereby posing a challenge to further expand the network. By integrating nonterrestrial networks (NTNs) into IoT, satellite-enabled IoT (S-IoT) can provide highly resistant services over a wide geographic area, including rural and hard-to-reach areas, which is the key to realizing the Internet of Everything (IoE). In particular, low-Earth orbit (LEO) satellites have become a better choice for S-IoT owing to their low-transmission delay, low-propagation loss, 3-D networking, and low manufacturing and launch costs [5], [6], [7], [8]. For example, Sateliot launched the world’s first 5G LEO satellite with the help of SpaceX, and planned to use a satellite network of more than 200 satellites to achieve worldwide IoT connectivity [9]. In addition, Myriota provides low-cost, low-power IoT services for remote areas using nanosatellites [10].

According to Gartner’s statistics, there will be 26 billion IoT devices in the world. Thus, the S-IoT needs to have better performance to effectively cope with the explosive growth of mobile traffic and the massive number of terminal devices in the future. High-throughput satellites (HTSs) utilize multiple spot beams and frequency multiplexing technology, significantly improving the system capacity under limited spectrum resources, which has attracted much attention in S-IoT research [11], [12], [13].

As on-board resources are limited and multidimensional resources are coupled in S-IoT, a series of studies have focused on how to efficiently utilize resources to optimize the system, such as improving throughput and minimizing latency [14], [15], [16], [17], [18], [19], [20]. Combining S-IoT with HTS, it is difficult to satisfy the needs of different spatial-temporal distributions of ground users with fixed beam coverage. That is, the beam is in a state of “uneven busy and idle,” which results in low-resource utilization. To overcome these shortcomings, beam hopping (BH) technology is introduce to flexibly allocate resources based on time division, which adapts to the changing of traffic demands [21], [22], [23], [24], [25], [26]. In the industry, Starlink adopted BH technology and successfully implemented in-orbit applications in 2019. Besides, phased array antennas on each satellite with BH can the Earth to provide full coverage and on-demand services in the Telesat Lightspeed network.

Artificial intelligence (AI) plays a vital role in optimizing the allocation of resources in BH S-IoT, ensuring the effective utilization of satellite resources. Specially, deep reinforcement learning (DRL) method combines the advantages of deep learning and reinforcement learning, which makes it powerful for addressing perception and decision-making challenges in complex environments. Consequently, some research has been conducted using DRL methods for BH satellite resource allocation [27], [28], [29], [30], [31]. In addition, efficient and intelligent resource management can be further realized combined with software-defined network (SDN) architecture [32], [33], [34], [35], [36].

Motivated by the aforementioned research, numerous works have focused on the resource allocation to meet diverse traffic demands, which improves system performance through flexible beam scheduling. Due to the high dynamics of LEO satellites, the path loss is affected by the Earth atmosphere, weather, distance and other factors to varying degrees, resulting in changing channel conditions. Ignoring the effects of changing channel conditions, it is difficult for resource allocation strategies based on traditional algorithms and DRL methods to adapt to the dynamic LEO S-IoT environment [24], [25], [27], [28], [29]. Besides, considering that LEO satellite systems support the transmission of multiple types of services, existing efforts distinguished real-time (RT) services and nonreal-time (NRT) services, but first-in first-out (FIFO) mode was adopted [29]. Thus, an efficient multidimensional resources allocation algorithm should be carefully designed, taking into account the time-varying channel states and service scheduling mechanism. Furthermore, constrained that the battery and the energy storage of LEO satellites, it is critical to optimize the power resource and improve learning framework.

In this work, we establish a traffic-aware resource management problem with limited on-board resources. Considering the dynamic LEO satellite environment, the optimization is aiming at maximizing the long-term throughput, minimizing the average delay of RT services and ensuring the fairness. Additionally, by adopting a service scheduling priority, we utilize a multiobjective DRL method and an optimization method to cope with the two subproblems of beam scheduling and power allocation (PO), respectively. In particular, action-masking strategy is introduced to multiobjective DRL framework, leading to a significant improvement in the overall performance of the system. The specific contributions of this study are as follows.

1) BH LEO S-IoT System: A multiobjective optimization problem is formulated to optimize resource allocation in SDN-enabled BH LEO S-IoT systems, dealing with the problem of irregular and varying traffic distribution as well as QoS differences.

2) Problem Decoupling: Using the decomposition approach, we adopt the convex optimization method to solve the PO subproblem using only continuous variables. In addition, we transform the beam scheduling subproblem into a Markov decision process (MDP) comprising only discrete variables.

3) DRL-Based Dynamic Beam Scheduling Algorithm: The beam scheduling subproblem is modeled as an MDP, and an action masking multiobjective double deep Q network (AMM-DDQN) algorithm is proposed based on the Chebyshev scaling and action masking strategy to achieve multiobjective optimization of long-term throughput, average delay of RT services and fairness.

4) Verification: Simulation results show that the proposed algorithm can better balance multiple objectives in BH LEO S-IoT compared with the Greedy with distance strategy, TopKDQN without PO method, TopKDQN method, genetic algorithm (GA) and random method, which has the potential to provide guidance for the implementation of a real-world BH LEO S-IoT.

The remainder of this article is organized as follows. Section II describes related work. Section III introduces the details of the BH S-IoT system model and establishes a multidimensional resources allocation problem. Section IV decouples the problem into two subproblems of PO and beam scheduling and proposes an AMM-DDQN algorithm to solve the long-term optimization problem. Section V presents the simulation results and evaluation of the proposed algorithm. Section VI concludes this article and propose future works.

## II. RELATED WORK

To seamlessly provide services over a wide geographic area, extensive research has been conducted on NTN. Referring to the third-generation partnership project (3GPP), NTN involves high-altitude platforms (HAPs), unmanned aerial vehicles (UAVs) and satellites, in which broadband access network and IoT obtain much attention [37]. An et al. [38] introduced the reconfigurable intelligence surface (RIS) and simultaneous wireless information and energy to solve the problem of severe large-scale fading and energy shortage. In [39], a HAP-TN collaborative architecture was designed and the performance evaluation was presented using a system-level simulator. Applying integrated sensing and communications technique to UAV communications, Zhao et al. [40] proposed an efficient channel estimation method to improve performance. A novel satellite-UAV architecture was introduced to achieve seamless localization and communication in [41].

In recent years, various satellite constellation projects, such as OneWeb, O3b, and Starlink, have been proposed, indicating that satellite communications have become a primary avenue for the development of mobile communications. 6G technologies, such as beamforming and AI, enable satellite communications to significantly enhance network system and user experience [42], [43], [44], [45]. In [42] and [43], beamforming was investigated in satellite networks and [53] presented an alternating optimization scheme to optimize beamforming in RIS-aided hybrid satellite-terrestrial relay networks. Mahboob and Liu [44] provided a comprehensive review of the convergence of AI and satellite-based NTN, addressing many challenges caused by complicated resource allocation, high-Doppler effect, etc. Besides, the AI technique was applied for integrated terrestrial-satellite network, particularly massive satellite networks in [45].

Currently, S-IoT has received considerable interests. In [46], a comprehensive survey was conducted on solutions for

IoT services in remote/rural areas by integrating satellite communications. Fang et al. [47] discussed three cooperative models of hybrid satellite-terrestrial network for 6G ubiquitous IoT. To enable massive connectivity of IoT devices, multicast transmission was adopted in satellite-terrestrial network while rate-splitting multiple access was utilized in UAV subnetwork [48]. A model-free DRL-based random access scheme was researched to overcome the difficulty of complicated situations and long-distance communications in S-IoT networks [49].

As a key issue in S-IoT [15], [16], [17], [18], many scholars have explored resource management to achieve efficient improvement. In [15], an iterative algorithm was proposed to solve the channel allocation problem and maximize the overall throughput in an S-IoT system. Based on satellite-terrestrial integrated architecture, a dynamic channel allocation scheme was optimized to manage the access of IoT terminals with varying priorities [16]. Both studies only focused on 1-D resources, but it is essential to deal with the multidimensional resources allocation problem. In [17], communication and computing resources were utilized to reduce energy consumption in LEO S-IoT. In addition, Chen et al. [18] minimized the total delay of users through the joint optimization of communication, computing, and caching resources.

Compared to traditional satellites, HTS with enhanced service capabilities has received considerable attention in recent years. Specifically, Liu et al. [19] proposed a joint network stability and resource allocation strategy to optimize the long-term network utility of a nonorthogonal multiple access (NOMA) S-IoT downlink system. To ensure the QoS of the satellite Industrial IoT, the power of the beams and nodes is optimized based on optimization theory [20]. In particular, considering the advantages of BH technology in HTS systems, related research is emerging. The scheme that adopts an improved simulated annealing method can satisfy different traffic demands while considering fairness in [24]. Similarly, Zhang et al. [25] used a GA to allocate BH slots dynamically under the effect of time-varying rainfall attenuation. Due to the limitations of conventional iterative heuristics in making timely and effective BH decisions, Lei et al. [26] explored a learning and optimizing (L&O) algorithm to provide a more flexible scheme.

Moreover, AI methods also show great advantages in resource allocation in the S-IoT with BH technology. Both [27] and [28] proposed a BH strategy that considers system throughput and fairness based on the DRL-powered GA and multiagent DRL methods, respectively. In view of the type differences in services in S-IoT, Hu et al. [29] distinguished RT and NRT services and introduced a double-loop learning (DLL) multiaction selection method to minimize RT service transmission delay and maximize NRT throughput while ensuring the fairness of each beam position. Currently, most studies have focused on the geostationary Earth orbit (GEO) satellite system. Aiming at the dynamics of the LEO satellite network, the deep-Q network (DQN) algorithm was adopted to reduce the average delay considering dynamic communication and communication resources [30]. Furthermore, in this study, transfer learning was introduced to accelerate the convergence process of the DRL algorithm for other tasks.

Additionally, numerous previous work has suggested applying SDN architecture in resource management to meet various QoS requirements, significantly enhancing network flexibility and scalability [32], [33], [34], [35], [36]. In [32], a NFV/SDN-based energy-efficient resource allocation method for cloud multimedia networks was proposed, which achieved efficient energy utilization by dynamically adjusting resource allocation. Bera et al. [33] provided a comprehensive overview of SDN applications in IoT, and highlighted the advantages of SDN in simplifying network management and enhancing scalability and flexibility. To meet the differentiated service QoS requirements in the QoS-aware software-defined IoT, both [34] and [35] realized resource management based on load balancing. Specifically, Montazerolghaem [35] monitored and adjusted resource usage in RT via an SDN controller, improving Energy efficiency and enhancing network reliability. Montazerolghaem [36] focused on multimedia streaming transmission in software-defined Internet of Vehicles, then an efficient resource allocation algorithm was proposed to adapt to the highly dynamic and complex network conditions.

Based on the existing work, the joint resource allocation algorithm in the BH LEO S-IoT systems remains a promising area for further investigation aiming improving the overall long-term system performance. Our study remarkably expands the research in [29] by considering the dynamic channel states and service scheduling priorities based on SDN architecture. Moreover, an AMM-DDQN algorithm is proposed to efficiently reduce the action space and enhance the learning framework.

## III. SYSTEM MODEL AND PROBLEM FORMULATION

As illustrated in Fig. 1, we primarily focus on the forward link of LEO S-IoT systems. During a period of time, LEO satellites utilize staring beamforming technology to cover a fixed area. Specifically, LEO satellites support wide beams and spot beams. The satellite utilizes wide beams to gather traffic demand information and channel state information (CSI), engaging in basic signaling interactions like synchronization and access. Meanwhile, K spot beams dynamic provide services to IoT sink nodes in their N respective beam positions, responding to fluctuating traffic demands [50]. Therefore, the K beams are represented by ${ \mathcal { K } } = \{ k | k = 1 , 2 , \ldots , K \}$ , and the N beam positions are represented by $\mathcal { N } = \{ n | n = 1 , 2 , . . . , N \}$

In the BH LEO satellite system, SDN technology separates the control plane from the data plane, with the purpose of centralized control and dynamic resource allocation. The data plane is primarily responsible for data transmission, while the signaling interaction, resource allocation and packet classification are handled on the control plane. The BH controller employs intelligent decision making to allocate resources effectively and flexibly. The arriving packets are segregated into various queues based on their QoS requirements. Multiple sink nodes, which gather the data packets from nearby IoT devices, are distributed at each beam position. In this study, it is assumed that the time series is discrete, and the minimum dwell time of the beam, also known as a slot, is $T _ { b }$ . Besides, it is considered that different users of the same beam position are served in different time slots. To indicate whether the beam position is illuminated, we define $\mathcal { X } ^ { t } ~ = ~ \{ x _ { n } ^ { t } | n ~ =$ $1 , 2 , \ldots , N , x _ { n } ^ { t } = 0 , 1 \}$ , where $x _ { n } ^ { t } = 1$ represents that the beam position n at the time slot t is serviced. In addition, the update time of the on-board queues is $T _ { p }$ and the CSI is collected by the wide beam every $T _ { s }$ . In other words, CSI is considered unchanged for a short period. The primary symbols utilized in this article are summarized in Table I.

![](images/4583c64ef39188b6f439007e2772bdec60d7ffcf6bc4c7c9218faa40a4e990b9.jpg)

Fig. 1. BH LEO S-IoT scenario.

<table><tr><td colspan="2">TABLE I SYMBOLS</td></tr><tr><td>Symbols</td><td>Explanations</td></tr><tr><td> $\mathcal{N}$ </td><td> $\mathcal{N} = \{n | n = 1,2,...,N\}$ , the set of beam positions.</td></tr><tr><td> $\mathcal{K}$ </td><td> $\mathcal{K} = \{k | k = 1,2,...,K\}$ , the set of beams.</td></tr><tr><td>M</td><td>The number of sink nodes at each beam positions</td></tr><tr><td> $\mathcal{X}^{t}$ </td><td> $\mathcal{X}^{t} = \{x_{n}^{t} | n = 1,2,...,N, x_{n}^{t} = 0,1\}$ , the set indicating whether the beam position is illuminated at time slot t.</td></tr><tr><td> $h_{n,k}^{t}$ </td><td>Channel gain of the nth beam position illuminated by the kth beam at time slot t.</td></tr><tr><td> $P_{n}$ </td><td>Noise power.</td></tr><tr><td> $P_{k}^{t}$ </td><td>Power allocated to the kth beam at time slot t.</td></tr><tr><td>B</td><td>Beam bandwidth.</td></tr><tr><td> $SINR_{n,k}^{t}$ </td><td>SINR of the nth beam position illuminated by the kth beam at time slot t.</td></tr><tr><td> $c_{n,k}^{t}$ </td><td>The channel capacity of the nth beam position illuminated by the kth beam at time slot t.</td></tr><tr><td> $\phi_{n}^{t}$ </td><td>The data packet to be transmitted to the nth beam positions at time slot t.</td></tr><tr><td> $\Delta s$ </td><td>Size of packet.</td></tr><tr><td> $Th_{n}^{t}$ </td><td>Throughput of the nth beam position at time slot t.</td></tr><tr><td> $T_{b}$ </td><td>Time slot duration.</td></tr><tr><td> $T_{p}$ </td><td>Packet update interval.</td></tr><tr><td> $T_{s}$ </td><td>Satellite location update interval.</td></tr></table>

Utilizing the ephemeris information to predict the handover, traffic required by IoT devices is transmitted to the target satellite in advance via the intersatellite link, resulting in a lowtransmission delay. Therefore, the prediction-based seamless handover reduces the probability of interruption and guarantee the effectiveness of the proposed architecture.

## A. System Model

The channel gain from beam k to the beam position n at the time slot t is defined as

$$
h _ {n, k} ^ {t} = G _ {t x, k, n} ^ {t} * \mathrm{PL} _ {n, k} ^ {t} * G _ {r x, k, n} ^ {t}\tag{1}
$$

where $G _ { t x , k , n }$ and $G _ { r x , k , n }$ denote the transmit antenna gain and receive antenna gain from beam k to the beam position n at time slot t, respectively. Let $\mathrm { P L } _ { n , k } ^ { t }$ indicate the path loss from beam k to beam position n at time slot t. Thus, the signal-to-interference-noise ratio (SINR) of the beam position n illuminated by beam k is

$$
\mathrm{SINR} _ {n, k} ^ {t} = \frac {h _ {n , k} ^ {t} P _ {k} ^ {t}}{P _ {n} + \sum_ {k \neq k ^ {\prime}} h _ {n , k ^ {\prime}} ^ {t} P _ {k ^ {\prime}} ^ {t}}\tag{2}
$$

where $P _ { n }$ is the noise power, and $P _ { k } ^ { t }$ is the transmission power allocated to the beam position k by the LEO satellite. According to Shannon’s theory, considering that the bandwidth of the forward link is $B ,$ the achievable rate for beam position n illuminated by beam k is

$$
c _ {n, k} ^ {t} = B \mathrm{log} _ {2} \big (1 + \mathrm{SINR} _ {n, k} ^ {t} \big).\tag{3}
$$

At time slot t, the number of packets queuing in the LEO satellite memory is denoted as $\phi ^ { t } = \{ \phi _ { n } ^ { t } | n \} =$ $1 , 2 , \ldots , N \}$ , where $\phi _ { n } ^ { t }$ is the amount of data packets corresponding to the beam position n at time slot t, specifically $\phi _ { n } ^ { t } = \{ \phi _ { n , m } ^ { t } | m ~ = ~ 1 , 2 , \ldots , M \}$ , while M represents the number of sink nodes in the beam position. LEO satellites provide diversified services, including both RT and NRT data packets in the satellite queue, which are denoted by ${ \phi } _ { n , m } ^ { t } \stackrel { \cdot } { = } \{ { \phi } _ { n , m } ^ { R _ { 1 } , t } , \ldots , { \phi } _ { n , m } ^ { R _ { C } , t } , { \phi } _ { n , m } ^ { N R , t } \} ^ { \mathrm { \large ~ 1 } } { [ 3 0 ] } , { [ 5 1 ] } . { \phi } _ { n , m } ^ { R _ { c } , t }$ represents the amount of the cth class RT data packets at the sink node m in the beam position n at time slot t, while $\phi _ { n , m } ^ { N R , t }$ represents the amount of the NRT data packets at the sink node m and beam position n at time slot t. The parameter C denotes the number of categories of RT services. To simplify the analysis, we assume that the packets have a fixed size, $\Delta s .$ . When the waiting time exceeds the delay threshold for the packet in the on-board queue, it will be discarded.

To avoid wasting beam resources, the sink node that requires the most traffic demand in beam position n should be allocated transmission. Thus, the amount of data packets to be transmitted during time slot t can be expressed as

$$
T h _ {n} ^ {t} = \min \left\{\phi_ {n, \max} ^ {t} \Delta s, \sum_ {n = 1} ^ {N} c _ {n, k} ^ {t} \right\}\tag{4}
$$

where $\phi _ { n , \operatorname* { m a x } } ^ { t } = \phi _ { n , \arg \operatorname* { m a x } _ { m } \phi _ { n , m } ^ { t } } ^ { t } .$

## B. Problem Formulation

It is crucial to consider the efficient utilization of limited on-board resources to transmit the largest number of data packets in the BH LEO S-IoT scenario, with the objective of maximizing the long-term throughput of the LEO satellite system, which is given by

$$
\max T h = \frac {1}{T} \sum_ {t = 1} ^ {T} \sum_ {n = 1} ^ {N} T h _ {n} ^ {t}\tag{5}
$$

where T indicates that we consider the long-term performance during T time slots.

Similarly, due to the delay sensitivity of RT services, the waiting delay of RT services in the system should be minimized as much as possible, that is

$$
\min D = \sum_ {t = 1} ^ {T} \sum_ {n = 1} ^ {N} D _ {n} ^ {t}\tag{6}
$$

where $D _ { n } ^ { t }$ represents the RT service delay at the time slot t, that is

$$
D _ {n} ^ {t} = \sum_ {m = 1} ^ {N} \sum_ {l = 1} ^ {L} \phi_ {n, m} ^ {R _ {l}, t} \Delta t.\tag{7}
$$

To guarantee fairness in the beam scheduling of the BH LEO S-IoT system, the fairness index is defined as follows:

$$
F = \frac {\sum_ {n = 1} ^ {N} f _ {n} ^ {t 2}}{N \sum_ {n = 1} ^ {N} f _ {n} ^ {t 2}}\tag{8}
$$

where $f _ { n } ^ { t }$ can be calculated by

$$
f _ {n} ^ {t} = \frac {\phi_ {n} ^ {t} \Delta s}{\hat {R} _ {n} ^ {t}}.\tag{9}
$$

In (9), $\hat { R } _ { n } ^ { t }$ is the traffic demand of beam position n, which is updated every $T _ { s }$ as mentioned above. The fairness index $f _ { n } ^ { t }$ indicates proportional relationship between the packets to be transmitted to the corresponding beam position and the total traffic demand of the beam position. Therefore, the fairness index should be as large as possible to ensure the fairness of beam scheduling.

The main objective of dynamic BH is to optimize both the long-term throughput and average delay of RT services, while ensuring fairness among beam positions considering limitations in bandwidth and power resources. The multiobjective optimization problem is then presented in problem

$$
\begin{array}{l l} \text {opt.} & \mathcal {P} _ {1}: \max _ {P _ {k} ^ {t}, x _ {n} ^ {t}} T h \\ & \mathcal {P} _ {2}: \min _ {P _ {k} ^ {t}, x _ {n} ^ {t}} D \\ & \mathcal {P} _ {3}: \max _ {P _ {k} ^ {t}, x _ {n} ^ {t}} F \\ \text {s.t.} & C 1: x _ {n} ^ {t} \in \{0, 1 \} \forall n \in \mathcal {N} \\ & C 2: \sum_ {n = 1} ^ {N} x _ {n} ^ {t} \leq K \forall n \in \mathcal {N} \\ & C 3: P _ {k} ^ {t} \geq 0 \forall k \in \mathcal {K} \\ & C 4: \sum_ {n = 1} ^ {K} P _ {k} ^ {t} \leq P _ {\max} \forall k \in \mathcal {K}. \end{array}\tag{10}
$$

In problem (10), C1 indicates whether beam position n is illuminated, and C2 indicates that the number of illuminated beam positions cannot exceed the maximum number of beam positions that can be scheduled. C3 requires that the transmit power of the LEO satellite allocated to beam k be nonnegative, and C4 requires that the power allocated to all beams in the same time slot cannot exceed the maximum transmit power of the LEO satellites.

Clearly, the optimization problem involves both binary variables $x _ { n } ^ { t }$ and continuous variables $P _ { k } ^ { t } .$ . Consequently, it is a mixed-integer programming problem, which is known for its inability to find optimal solutions within polynomial time. Additionally, because of its multiobjective and longterm characteristics, the problem is modeled as an MDP. To solve this problem, we employ multiobjective DRL, which is discussed further in the next section.

## IV. PROBLEM DECOUPLING AND SOLUTION PROPOSING

To address the problem presented in Section III, we divide it into two simpler subproblems. The first subproblem is the PO based on fixed beam scheduling, which is approximated as a convex optimization to solve. The second subproblem is beam scheduling after optimizing PO, which is tackled using a multiobjective DRL method. After problem decoupling, we convert the original problem into flexibly beam scheduling to achieve multiple purposes combining PO with the purpose of maximizing throughput, obtaining a suboptimal solution. These two subproblems are analyzed in Sections IV-A–IV-C, respectively.

## A. PO With Fixed Beam Scheduling

As mentioned in the original problem (10), effective beam scheduling and PO solutions can optimize system throughput, average delay of RT services, and fairness. Considering the limited on-board resources of satellites, the purpose of PO is mainly to make full use of resources to efficiently improve the performance and efficiency of the BH S-IoT system. As mentioned above, PO focuses on throughput maximization and not over allocating resources when beam scheduling is fixed at time slot t. Therefore, the optimization problem is transformed into

$$
\begin{array}{l} \mathcal {P} _ {\mathbf {4}}: \max _ {P _ {k} ^ {t}} \sum_ {k = 1} ^ {N _ {b} ^ {t}} B \log_ {2} \left(1 + \frac {h _ {n _ {k} , k} ^ {t} P _ {k} ^ {t}}{P _ {n} + \sum_ {k ^ {\prime}} h _ {n _ {k ^ {\prime}} , k ^ {\prime}} ^ {t} P _ {k ^ {\prime}} ^ {t}}\right) \\ \text {s.t.} C 5: P _ {k} ^ {t} \geq 0 \forall k \in \{1, 2, \ldots , N _ {b} ^ {t} \} \\ C 6: \sum_ {n = 1} ^ {N _ {b} ^ {t}} P _ {k} ^ {t} \leq P _ {\max} \forall k \in \{1, 2, \ldots , N _ {b} ^ {t} \} \\ C 7: B T _ {b} \log_ {2} \left(1 + \frac {h _ {n _ {k} , k} ^ {t} P _ {k} ^ {t}}{P _ {n} + \sum_ {k ^ {\prime}} h _ {n _ {k ^ {\prime}} , k ^ {\prime}} ^ {t} P _ {k ^ {\prime}} ^ {t}}\right) \leq \phi_ {n _ {k}, \max} ^ {t} \Delta s \end{array}\tag{11}
$$

where $N _ { b } ^ { t }$ is the number of beam positions actually illuminated by the LEO satellite at time slot t and $x _ { n _ { k } } = 1$

Instead of coping with the highly nonconvex function in (12) directly, we use the following lower bound to achieve convex relaxation of the objective function [52], [53]. Its effectiveness is theoretically proven in the Appendix

$$
\ln \Big (1 + \mathrm{SINR} _ {n _ {k}, k} ^ {t} \Big) \geq - \frac {\alpha_ {n _ {k} , k} ^ {t}}{\mathrm{SINR} _ {n _ {k} , k} ^ {t}} + \beta_ {n _ {k}, k} ^ {t}\tag{12}
$$

which is tight when

$$
\begin{array}{l} \alpha_ {n _ {k}, k} ^ {t} = \frac {\overline {{\mathrm{SINR} _ {n _ {k} , k} ^ {t}}} ^ {2}}{1 + \overline {{\mathrm{SINR} _ {n _ {k} , k} ^ {t}}}} \\ \beta_ {n _ {k}, k} ^ {t} = \ln \Big (1 + \overline {{\mathrm{SINR} _ {n _ {k} , k} ^ {t}}} \Big) + \frac {\overline {{\mathrm{SINR} _ {n _ {k} , k} ^ {t}}}}{1 + \overline {{\mathrm{SINR} _ {n _ {k} , k} ^ {t}}}}. \end{array}\tag{13}
$$

In general, a continuous convex approximation is used to iteratively obtain the optimal PO scheme. However, considering the computational overhead of the satellite, $\mathrm { S I N R } _ { n , k } ^ { t }$ is obtained based on the average power distribution on the satellite, and the objective function in problem (12) is simplified as follows:

$$
\begin{array}{l} \mathcal {P} _ {\mathfrak {5}}: \max _ {P _ {k} ^ {t}} - \sum_ {k = 1} ^ {N _ {b} ^ {t}} \frac {\alpha_ {n _ {k} , k} ^ {t}}{\text { SINR } _ {n _ {k} , k} ^ {t}} \\ \text { s.t. } C 5 {-} C 7. \end{array}\tag{14}
$$

It is easy to prove that the objective function and constraints in (14) are convex. Thus, the optimization problem can be solved further using the CVX optimizer, thereby obtaining optimal power resource allocation through fixed beam scheduling. Using the above PO method, we can further optimize the BH decision, as described in the next section.

## B. Problem Transformation With MDP Model

As previously mentioned, the primary problem is decomposed into two subproblems, with the second subproblem being a dynamic, long-term, and multiobjective beam scheduling subproblem. To cope with this subproblem, we establish an MDP model, represented by the tuple , , P, R. In the tuple, represents the set of environmental states, represents the set of actions, P represents the transition probability, and R represents the instant reward. Given the large size of the state space in a BH S-IoT dynamic network environment, we utilize the model-free DRL method to solve this problem. Consequently, the MDP corresponding to the problem defined in (11) with only discrete variables can be expressed as,

1) State Space $\textstyle s .$ It consists of position, link, traffic, and beam scheduling states. For ease of analysis, we consider the state of beam position n as an example below

$$
s ^ {t} = \left\{s _ {n} ^ {t} | n = 1, 2, \ldots , N \right\}, s _ {n} ^ {t} = \left\{L _ {n} ^ {t}, H _ {n} ^ {t}, Q _ {n} ^ {t}, \mathbb {F} _ {n} ^ {t} \right\}.\tag{15}
$$

Let $L _ { n } ^ { t }$ represent the position state of beam position n at time slot t, specifically

$$
\begin{array}{c} L _ {n} ^ {t} = \left\{\left(\mathrm{lon} _ {n, 1} ^ {t}, \mathrm{lat} _ {n, 1} ^ {t}\right), \left(\mathrm{lon} _ {n, 2} ^ {t}, \mathrm{lat} _ {n, 2} ^ {t}\right), \ldots \\ \left(\mathrm{lon} _ {n, M} ^ {t}, \mathrm{lat} _ {n, M} ^ {t}\right), \left(\mathrm{lon} _ {n, 0} ^ {t}, \mathrm{lat} _ {n, 0} ^ {t}\right) \right\} \end{array}\tag{16}
$$

where $( \mathrm { l o n } _ { n , m } ^ { t } , \mathrm { l a t } _ { n , m } ^ { t } )$ represents the location of the mth sink node at beam position n and $( \mathrm { l o n } _ { n , 0 } ^ { t } , l a t _ { n , 0 } ^ { t } )$ represents the location of the center of beam position n. It is worth noting that the following $m = 0$ represents the beam center. Moreover, $H _ { n } ^ { t }$ represents the link state of the beam position $n ,$ which is expressed as

$$
H _ {n} ^ {t} = \left\{\left(d _ {n, 1} ^ {t}, \mathrm{PL} _ {n, 1} ^ {t}\right), \left(d _ {n, 2} ^ {t}, \mathrm{PL} _ {n, 2} ^ {t}\right), \ldots , \left(d _ {n, M} ^ {t}, \mathrm{PL} _ {n, M} ^ {t}\right), d _ {n, 0} ^ {t} \right\}\tag{17}
$$

where $d _ { n , m } ^ { t }$ and $\mathrm { P L } _ { n , m } ^ { t } ,$ respectively, denote the satellite-ground distance and corresponding path loss of the mth sink node in beam position n. In addition, $Q _ { n } ^ { t }$ represents the traffic state of beam position n, that is

$$
Q _ {n} ^ {t} = \Big \{\Big (\phi_ {n, 1} ^ {t}, \overline {{c _ {n , 1} ^ {R , t}}} \Big), \Big (\phi_ {n, 2} ^ {t}, \overline {{c _ {n , 2} ^ {R , t}}} \Big), \ldots , \Big (\phi_ {n, M} ^ {t}, \overline {{c _ {n , M} ^ {R , t}}} \Big), \overline {{c _ {n} ^ {t}}}, r _ {n} ^ {t} \Big \}.\tag{18}
$$

In the above formula, $\overline { { c _ { n , m } ^ { R , t } } } = \{ \overline { { c _ { n , m } ^ { R _ { 1 } , t } , c _ { n , m } ^ { R _ { 2 } , t } } } , . . . , \overline { { c _ { n , m } ^ { R _ { C } , t } } } \}$ represents the average throughput of RT services of beam position n, $\overline { { c _ { n } ^ { t } } }$ represents the average throughput of beam position $n ,$ and $r _ { n } ^ { t }$ indicates the ratio of long-term amount of traffic of beam position n to the total amount of traffic. Besides, let $\mathbb { F } _ { n } ^ { t } \in \{ 0 , 1 , \ldots , K \}$ represents beam scheduling state of beam position n, that is, $\mathbb { F } _ { n } ^ { t }$ indicates that the nth beam position is illuminated by the $\mathbb { F } _ { n } ^ { t }$ th beam when $\mathbb { F } _ { n } ^ { t } \neq 0$

2) Action Space : According to strategy π, the agent makes decisions that aim to enhance long-term benefits by considering the current state of the environment. In this study, the agent dynamically determines the beam scheduling scheme. Thus, the action $a ^ { t }$ performed at time slot t is defined as

$$
a ^ {t} = \left\{x _ {1} ^ {t}, x _ {2} ^ {t}, \dots , x _ {N} ^ {t} | \sum_ {n = 1} ^ {N} x _ {n} ^ {t} \leq K, x _ {n} ^ {t} \in \{0, 1 \} \right\}.\tag{19}
$$

![](images/cd6b3b209567863d528e6fd5aed77cd4c608326f621f675bf9916286aecd2349.jpg)  
Fig. 2. Architecture of the proposed AMM-DDQN.

3) Reward Function R: The agent performs an action $a ^ { t }$ based on the observed environmental state $s ,$ and in response, the environment delivers an immediate reward $r ^ { t }$ to the agent. As shown in (10), the reward function should simultaneously ensure throughput, delay, and fairness performance at the same time. Therefore, the defining rewards consist of three parts, that is

$$
\begin{array}{l} r ^ {t} = \left(r _ {1} ^ {t}, r _ {2} ^ {t}, r _ {3} ^ {t}\right) \\ r _ {1} ^ {t} = \sum_ {n = 1} ^ {N} T h _ {n} ^ {t} \\ r _ {2} ^ {t} = \kappa \sum_ {n = 1} ^ {N} T h _ {n} ^ {R _ {c}, t} - \sum_ {n = 1} ^ {N} D _ {n} ^ {t} \\ r _ {3} ^ {t} = \frac {\sum_ {n = 1} ^ {N} f _ {n} ^ {t 2}}{N \sum_ {n = 1} ^ {N} \left(f _ {n} ^ {t}\right) ^ {2}}. \end{array}\tag{20}
$$

In (20), $r _ { 1 } ^ { t }$ and $r _ { 3 } ^ { t }$ indicate the immediate rewards of the system throughput and fairness, respectively. Specifically, $r _ { 2 } ^ { t }$ denotes the delay performance of NRT services in the system. Let κ represent the importance index and $T h _ { n } ^ { R _ { c } , t }$ represent the amount of RT data packets to be transmitted at time slot t. The number of RT data packets expected to be transmitted in each time slot is larger, and the remaining traffic demand is smaller.

4) Transition Probability P: As both the state and action spaces are extensive in this work, obtaining the transition probability from one state to another presents a challenging task. Therefore, we consider a model-free DRL framework to address this issue.

## C. Algorithm Design

The DDQN algorithm is employed by the agent to learn strategy π given the discrete action space defined above [54]. By utilizing the Q network, the agent approximates the Q value $Q ( s ^ { t } , a ^ { t } ; \theta )$ for each state and action, with θ representing the network parameters. In the DDQN architecture, there is also a target network with the same structure as the Q network. The target network is represented by $Q ^ { - } ( s ^ { t } , a ^ { t } ; \theta ^ { - } )$ , with $\theta ^ { - }$ representing the parameters of the target network. The Q network is updated after every iteration, while the target network is updated every S steps by copying the parameters of the Q network.

To find the optimal policy, greedy action selection is performed in each state and training is performed based on minimizing the loss function L(θ), which is defined as

$$
L (\theta) = E \left[ \left(y ^ {t} - Q \left(s ^ {t + 1}, a ^ {t + 1}; \theta\right)\right) \right].\tag{21}
$$

And $y ^ { t }$ can be calculated as follows:

$$
y ^ {t} = \left\{ \begin{array}{l l} r ^ {t}, & \text { if } a ^ {t + 1} \in \mathcal {O} \\ r ^ {t} + \gamma Q ^ {-} \left(s ^ {t + 1}, \underset {a ^ {t + 1} \in \mathcal {A}} {\arg \max} Q (s ^ {t + 1}, a ^ {t + 1}; \theta); \theta^ {-}\right), & \text { else } \end{array} \right.\tag{22}
$$

where $\gamma \in [ 0 ,$ , 1] is discount factor.

In the BH S-IoT scenario, the agent faces the challenge of exploring a large space of actions for beam scheduling decisions, which leads to difficulties in achieving convergence within a short time. A double-loop learning (Dll) framework was applied to reduce the action exploration space [29]. As shown in Fig. 2, Loop 1 involves selecting a single beam through time-division, with the beam scheduling state continually updated until the maximum number of beams is reached. Subsequently, Loop 2 defines the action combination chosen in Loop 1 as a new action, and applies the traditional DDQN method.

![](images/a289f250fe12d6cb20c540be014073208a722694fd35892121106c8856dacf4e.jpg)  
Fig. 3. Implementation of the action masking.

To enable the beam scheduling decision to satisfy the multiobjective optimization of the BH S-IoT scenario, this study uses multiobjective DRL and the action masking strategy based on the DLL framework to enhance the convergence and stability of the algorithm.

1) Scalarized Multiobjective Reinforcement Learning: The multiobjective DRL with linear weighted scaling is relatively simple to implement, but it struggles with nonconvex functions and lacks flexibility. Therefore, the application of nonlinear scaling functions, such as Chebyshev scaling, converts multiobjective problems into single-objective optimization problems [55], [56]. Specifically, the metric $L _ { p }$ is utilized to calculate the distance between a point in the multiobjective space and a utopian point $z ^ { * } .$ . Then we assess the distance from the distance to the value of the objective function $f$ of each objective o of the multiobjective solution x, i.e,

$$
\min _ {x \in \mathbb {R} ^ {n}} L _ {p} (x) = \sum_ {o = 1} ^ {3} w _ {o} \left| f _ {o} (x) - z _ {o} ^ {*} \right| ^ {p 1 / p}\tag{23}
$$

where $w _ { o }$ is the weight of the optimization objective o and $p = \infty$ . Considering that, the Chebyshev metric is

$$
\min _ {x \in \mathbb {R} ^ {n}} L _ {\infty} (x) = \max _ {o = 1, 2, 3} w _ {o} \left| f _ {o} (x) - z _ {o} ^ {*}. \right|\tag{24}
$$

The action selection mechanism involves replacing the objective function with $Q _ { o } ( s ^ { t } , a ^ { t } ) | _ { o = 1 , 2 , 3 }$ to obtain the scaled $Q$ value, which is referred to as the $Q _ { s }$ value. For state $s ^ { t }$ and action $\tilde { \boldsymbol { a } } ^ { t } ,$ we have

$$
\begin{array}{l} Q _ {s} \big (s ^ {t}, a ^ {t} \big) \\ = \max _ {o = 1, 2, 3} \omega_ {o} \frac {\big | Q _ {o} \big (s ^ {t} , a ^ {t} \big) - \max \big \{Q _ {o} \big (s ^ {t} , a ^ {t} \big) \big \} _ {a ^ {t} \in \mathcal {N}} \big |}{\max \big \{Q _ {o} (s ^ {t} , a ^ {t}) \big \} _ {a ^ {t} \in \mathcal {N}} - \min \big \{Q _ {o} (s ^ {t} , a ^ {t}) \big \} _ {a ^ {t} \in \mathcal {N}}}. \end{array}\tag{25}
$$

2) Action Selection Based on Action Masking Strategy: This section adopts an action masking strategy based on the above learning framework to filter invalid actions to avoid sparse rewards caused by invalid actions during the training process of the agent [57], [58].

The action masking strategy is applied in the action selection process of the agent, and two aspects are considered to filter invalid actions: $\phi _ { n } ^ { t }$ can be obtained from the state $s ^ { t } .$ There is no data packet transmission request when $\phi _ { n } ^ { t } = 0 ;$ that is, the beam position is not illuminated. Thus, the action masking vector 1 can be defined as $\vec { z } _ { 1 } ^ { t } = \{ z _ { 1 , n } ^ { t } | \mathbb { 1 } ( \phi _ { n } ^ { t } > 0 ) , n =$ $1 , 2 , \ldots , N \}$ ; in loop 1, multiple beams will not serve the same beam position to effectively suppress interference. We use the action masking vector 2, which can be defined as $\vec { z } _ { 2 } ^ { t } =$ $\{ z _ { 2 . n } ^ { t } | \mathbb { 1 } ( \mathbb { F } _ { n } ^ { t } = 0 ) , n = 1 , 2 , \ldots , N \}$

Considering that in Loop 1, there may be a situation in which the output Q<sub>s</sub> values are all zero after action masking, and effective action selection cannot be given. An auxiliary action dimension $\bar { a } ^ { t } = \{ N + 1 , N + 2 , \ldots , N + K \}$ is introduced to cope with the situation, and action $\tilde { a } ^ { t } \in \{ 1 , 2 , \dots , N + K \}$ is performed at this time.

In summary, the $\hat { Q } _ { s }$ value output by the action masking layer is

$$
\hat {Q} _ {s} \big (s ^ {t}, \tilde {a} ^ {t} \big) = \left\{ \begin{array}{l} Q _ {s} \big (s ^ {t}, \tilde {a} ^ {t} \big) \times \vec {z} _ {1, \tilde {a} ^ {t}} ^ {t} \times \vec {z} _ {2, \tilde {a} ^ {t}} ^ {t},   \tilde {a} ^ {t} \in \{1, 2, \ldots , N \} \\ Q _ {s} \big (s ^ {t}, \tilde {a} ^ {t} \big),   \tilde {a} ^ {t} \in \{N + 1, N + 2, \ldots , N + K \}. \end{array} \right.\tag{26}
$$

Using the $\hat { Q } _ { s }$ value, the action associated with the minimum $\hat { Q } _ { s }$ value is considered to be the optimal action of $s ^ { t } ,$ and combined with the action masking strategy, action selection is achieved

$$
\hat {a} ^ {t} = \left\{ \begin{array}{l} \underset {\tilde {a} ^ {t}} {\arg \max} \frac {1}{\hat {Q} (s ^ {t} , \tilde {a} ^ {t})}, \qquad \text {if} \sum_ {\tilde {a} ^ {t} = 1} ^ {N} \hat {Q} \big (s ^ {t}, \tilde {a} ^ {t} \big) > 0 \\ \underset {\tilde {a} ^ {t} \in \{1, 2, \ldots , N \}} {\max} \mathbb {F} _ {\tilde {a} ^ {t}} ^ {t} + N, \text {else.} \end{array} \right.\tag{27}
$$

The implementation of the action masking strategy is illustrated in Fig. 3. In the example shown in the figure, there is no traffic demand in the first beam position, and the second beam position is illuminated by the other beam; therefore, we obtain $\vec { z } _ { 1 } ^ { t } = \{ 0 , 1 , 1 , 1 \}$ and $\vec { z } _ { 2 } ^ { t } = \{ 1 , 0 , 1 , 1 \}$ Through the action masking layer, the value is obtained, that is, $\{ 0 , 0 , Q _ { s } ( s ^ { t } , 3 ) , Q _ { s } ( s ^ { t } , 4 ) , Q _ { s } ( s ^ { t } , 5 ) , Q _ { s } ( s ^ { t } , 6 ) \}$ , thereby avoiding the selection of invalid actions and reducing the action space.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 1: Action Masking Multiobjective Double Deep Q Learning (AMM-DDQN)-Based QoS-Aware BH Algorithm
Input: ζ, Bs,O, γ, lr, Epmax, K, Tb, Tp, and T
1 Initialize episode, {θo}o=1,2,3, {θo-}o=1,2,3;
2 Observe;
3 while episode &lt; Epmax do
4 Reset time slot t and state st;
5 while t &lt; T do
6 Reset k;
7 while k ≤ K do
8 Select an action $\hat{a}_k^t$ based on policy π;
9 Update the state $\hat{s}^t$;
10 end
11 Get the joint action $\hat{a}^t = \{\tilde{a}_k^t\}_{k=1,2,...,K}$;
12 Allocate power with PO methods;
13 Provide different services according to (28)
14 Calculate reward ($r_1^t$, $r_2^t$, $r_3^t$);
15 Update next state st+1;
16 Save (st, at, st+1, (r1, r2, r3)) in replay buffer;
17 if mod(t, Tp/Tb) == 0 then
18 Sample a mini-batch from replay buffer;
19 Update {θo}o=1,2,3;
20 Update {θo-}o=1,2,3 every S steps;
21 end
22 t = t + 1;
23 end
24 episode = episode + 1;
25 end
</div>

In particular, to better satisfy the differentiated QoS requirements of different services, data packets to be transmitted to the sink node are scheduled based on QoS priorities [59]. Specifically, QoS priority is defined as

$$
\begin{array}{r} \rho_ {n, m} ^ {R _ {c}, t} = \frac {- \log \delta_ {n , m} ^ {R _ {c} , t}}{\tau_ {n , m} ^ {R _ {c} , t}} \frac {\overline {{c _ {n , m} ^ {R _ {c} , t}}}}{\phi_ {n , m} ^ {R _ {c} , t}} \\ \rho_ {n, m} ^ {N R, t} = 0. \end{array}\tag{28}
$$

In $( 2 8 ) , \rho _ { n , m } ^ { R _ { c } , t }$ and $\rho _ { n , m } ^ { N R , t }$ represent the priority of RT services and NRT service, respectively. In addition, $\delta _ { n , m } ^ { R _ { c } , t }$ denotes the delay budget and $\tau _ { n , m } ^ { R _ { c } ^ { \perp } , t }$ denotes the packet loss rate (PLR) budget of RT services.

The AMM-DDQN pseudocode is presented in Algorithm 1. Before training, the agent observes the O step to accumulate experience. During each epoch, Loop 1 is first entered at time slot t. The neural network takes the state $s ^ { t }$ as input, and according to (27), selects the action. Subsequently, the beam scheduling state is updated. After K actions have been selected, the joint action, that is, the beam scheduling decision, is obtained and Loop2 is entered. PO and differentiated service scheduling are realized under fixed scheduling decisions, and the reward function is calculated. The state is then updated and the experience $( s ^ { t } , a ^ { t } , s ^ { t + 1 } , ( r _ { 1 } ^ { t } , r _ { 2 } ^ { t } , r _ { 3 } ^ { t } ) )$ is stored in the replay buffer. A mini-batch of replay buffer is randomly selected for training to break the correlation of the data. When the buffer is full, the old sample is overwritten by the new one. Additionally, the target network updates every S steps. When the time threshold T is reached, the state is reset, and training stops when the episode reaches the maximum episode $E p _ { \mathrm { { m a x } } } .$

## D. Complexity of AMM-DDQN Algorithm

The above AMM-DDQN algorithm is trained on the highprocessing capability server of the ground, and the network parameters of trained model is updated to satellites through feed link. The resource management model inference to make beam scheduling decisions on the LEO satellite, which is scalable in real-word S-IoT deployments. In our AMM-DDQN model, the state dimension is $( M ( 5 + 2 \times C ) + 6 ) N$ and the action dimension is $N { \pm } K .$ . For a given state, the trained model first generates a beam scheduling action and then uses the CVX solver to generate a PO solution.

Each objective function corresponds to a Q network that comprises two hidden layers, an action masking layer and an output layer. The first hidden layer contains $Z _ { H , 1 }$ neurons, while the second contains $Z _ { H , 2 }$ neurons. According to [60], the FLOPs are calculated as $( 2 Z _ { I } - 1 ) Z _ { O }$ , where $Z _ { I }$ is the input dimension and $Z _ { O }$ is the output dimension. Therefore, we calculate the FLOPs of the policy network as $1 2 Z _ { H , 1 } N M C +$ $3 0 Z _ { H , 1 } N M + ( 3 6 Z _ { H , 1 } + 6 Z _ { H , 2 } - 1 ) N + ( 6 Z _ { H , 2 } - 1 ) K +$ $6 Z _ { H , 1 } Z _ { H , 2 } - 3 Z _ { H , 1 } - 3 Z _ { H , 2 } , \mathrm { i . e . , } 3 ( ( 2 N ( M ( 5 + 2 C ) + 6 ) ) -$ $1 ) Z _ { H , 1 } + ( 2 Z _ { H , 1 } - 1 ) Z _ { H , 2 } + ( 2 Z _ { H , 2 } - 1 ) ( N + K ) ) + 2 ( N + K )$ For the PO subproblem, the CVX solver uses optimization algorithms with polynomial complexity, such as the interiorpoint method. Its complexity is $\mathcal { O } ( N _ { b } ^ { t } \log ( 1 / \varsigma ) )$ , where $\varsigma$ denotes the target accuracy.

## V. SIMULATION RESULTS AND PERFORMANCE ANALYSIS

In this section, we introduce the experimental settings and baseline methods first. Subsequently, we evaluate the effectiveness of the proposed AMM-DDQN algorithm by conducting extensive simulations.

## A. Experimental Settings

In this work, a Ka band BH LEO S-IoT system is considered. Moreover, the LEO system is designed to adopt a walker constellation configuration, characterized by orbital planes inclined at $5 5 ^ { \circ }$ and an altitude of 508 km [61]. And the phased array antenna radiation pattern has the form as follows [62]:

$$
\begin{array}{c} G _ {t x} (\theta) = G _ {t x, \max} \bigg (\frac {J _ {1} (u (\theta))}{2 u (\theta)} + 3 6 \frac {J _ {3} (u (\theta))}{(u (\theta)) ^ {3}} \bigg) ^ {2} \\ u (\theta) = \frac {2 . 0 7 1 2 3 \sin \theta}{\sin \theta_ {\mathrm{3dB}}} \end{array}\tag{29}
$$

where $G _ { t x , \mathrm { { m a x } } }$ denotes the maximum gain of satellite transmit antenna and θ denotes the off-axis angle and $\theta _ { 3 \mathrm { d B } }$ denotes the 3-dB beamwidth. Similarly, the receive antenna gain can be calculated using (29).

Table II presents an overview of the primary simulation parameters, some of which are from [29] and [63]. The number of beam positions $\mathcal { N }$ is $^ { 6 1 }$ , and one LEO satellite simultaneously provided up to eight beams. The maximum satellite transmission power is 250 W and the total bandwidth is 200 MHz. To provide a clearer understanding and emphasize the key points, we concentrate on two specified areas along the Belt and Road: 1) Kashgar and 2) Davao. It is assumed that packets arrive in a fixed size of 10 kbit based on a Poisson model. Five sink nodes are randomly located at each beam position, with each containing Video, VoIP and best effort (BE) services. Due to the economic, population, and other factors, the arrival rate of packets λ differs geographically [64]. Besides, the traffic demands are updated every 20 ms, and the location of satellite is updated every 200 ms.

TABLE II SIMULATION PARAMETERS

<table><tr><td>Parameters</td><td>Values</td></tr><tr><td colspan="2">Scenario parameters</td></tr><tr><td>Ka band  $f_c$ </td><td>20 GHz</td></tr><tr><td>Total bandwidth B</td><td>200 MHz</td></tr><tr><td>Number of beams N</td><td>61</td></tr><tr><td>Number of beam positions K</td><td>8</td></tr><tr><td>Number of sink nodes at each beam positions M</td><td>5</td></tr><tr><td>Noise power  $P_n$ </td><td> $7.96 \times 10^{-13}$ </td></tr><tr><td>Maximum transmit power  $P_{max}$ </td><td>250 W</td></tr><tr><td>Maximum transmit antenna gain</td><td>36.2 dBi</td></tr><tr><td>3dB bandwidth of transmit antenna</td><td>2.5°</td></tr><tr><td>Maximum receive antenna gain</td><td>20 dBi</td></tr><tr><td>Packet size Δs</td><td>1 kbit</td></tr><tr><td>3dB bandwidth of receive antenna</td><td>110°</td></tr><tr><td>Video service (RT)</td><td>242 kbps with delay budget300 ms and PLR budget  $10^{-6}$ </td></tr><tr><td>Voice service (RT)</td><td>8.4 kbps with delay budget100 ms and PLR budget  $10^{-3}$ </td></tr><tr><td>BE service (NRT)</td><td>100 kbps</td></tr><tr><td>Time slot duration  $T_b$ </td><td>2 ms</td></tr><tr><td>Packet update interval  $T_p$ </td><td>20 ms</td></tr><tr><td>Satellite location update interval  $T_s$ </td><td>200 ms</td></tr><tr><td colspan="2">Algorithm parameters</td></tr><tr><td>Maximum training episode  $Ep_{max}$ </td><td>3000</td></tr><tr><td>Learning rate  $l_r$ </td><td> $5 \times 10^{-5}$ </td></tr><tr><td>Size of replay buffer ζ</td><td>100000</td></tr><tr><td>Number of the first hidden neurons  $Z_{H,1}$ </td><td>256</td></tr><tr><td>Number of the second hidden neurons  $Z_{H,2}$ </td><td>128</td></tr><tr><td>Discount factor γ</td><td>0.9</td></tr><tr><td>Mini-batch size  $B_s$ </td><td>256</td></tr><tr><td>Target network update frequency S</td><td>10</td></tr><tr><td>Initial exploration rate</td><td>0</td></tr><tr><td>Final exploration rate</td><td>0.999</td></tr></table>

We evaluate the proposed AMM-DDQN algorithm by comparing it with several baseline methods. All these utilize the priority defined in (28) to offer different services.

1) Greedy With Distance Limit Strategy: With the minimum distance constraint, the Greedy with distance limit strategy selects the beam positions with the larger traffic demands to illuminate [63].

2) TopKDQN Without PO Method: The LEO satellite BH controller selects the top K Q value to improve the throughput of system [31].

3) TopKDQN Method: The PO method proposed in this study is adopted based on the method introduced in the second baseline).

![](images/0d43394c4d5f01b1170759ce2b04ac548cc0e0aa8f9221c6a814eafb44e24b22.jpg)  
Fig. 4. Reward curve during training process.

![](images/b388f1c01ccedb0e22afa601d80d55f0352d8dd6fc12cf01ca302a9b348bef0f.jpg)  
Fig. 5. Long-term throughput during training process.

4) GA: The LEO satellite applies GA for BH planning to maximize the system throughput [65].

5) Random Method: It selects K beam positions with nonzero traffic demands to provide services.

## B. Performance Analysis

1) Convergence Analysis: Fig. 4 depicts the reward curve of action-masking DDQN (AM-DDQN) method and traditional DDQN method in the training process, which both take throughput maximization as the optimization objective. Each color represents a specific situation. The thick line denotes the raw data, while the thin line represents the sliding average with a window size of 5. The results show that the two reward curves gradually increase and eventually converge. The AM-DDQN method can obtain a better solution because it effectively avoids invalid actions in the corresponding state and reduces the action search space.

2) Performance Under Different Rewards’ Weight Value Configurations: In Figs. 5–7, the performance in long-term throughput, average delay of RT services and fairness of the proposed AMM-DDQN algorithm is analyzed under different rewards’ weight value configurations. It can be seen that the curves of different rewards eventually converge, which further verifies the convergence of the proposed algorithm. In this study, we choose the following four cases for the analysis.

1) Case 1 w<sub>1</sub> = 0.2, w<sub>2</sub> = 0.7, and w<sub>3</sub> = 0.1.

2) Case 2 w<sub>1</sub> = 0.7, w<sub>2</sub> = 0.2, and w<sub>3</sub> = 0.1.

3) Case 3 w = 0.1, w = 0.8, and w = 0.1.

4) Case $4 ~ w _ { 1 } = 1 , w _ { 2 } = 0 , ~ \mathrm { a n d } ~ w _ { 3 } = 0 .$

![](images/6c4cdbd0cd0f3de3247d07d510986df64fcb9187f0e5f556aa66de29b708774d.jpg)  
Fig. 6. Average delay of RT services during training process.

![](images/d85222a498dd139187241ff95d4f9b841443ad5089e512adfcba3baea218cb0b.jpg)  
Fig. 7. Fairness during training process.

In Fig. 5, cases 2 and 4 achieve similar performance in longterm throughput, with their values converging around 6.6 Gb/s. As case 4 is a single-optimization problem, it performs slightly better than case 2. In addition, the throughput performance of case 3 is the worst because its weight ω<sub>1</sub> is set to 0.1, whereas case 1 is relatively superior.

As shown in Fig. 6, the average delay of RT services converges to 80.39 ms, 87.16 ms, 74.56 ms and 85.40 ms, respectively, in four cases. Obviously, the value of the average delay decreased. Because the value of ω<sub>2</sub> of case 3 is set to the maximum, it has the best average delay performance, while case 4 does not take delay into account.

The training processes for fairness performance are shown in Fig. 7. Although the setting of ω<sub>3</sub> in cases 1–3 is equals to 0.1, it has different effects. A potential explanation is that the three optimization objectives are interrelated, and optimizing the average delay has a beneficial gain in fairness compared to optimizing the long-term throughput. Thus, cases 1 and 3 have a better fairness performance than case 2. Furthermore, although both cases 1 and 3 mainly optimize the average delay, case 3 sacrifices more for a lower average delay, leading to worse fairness performance. In addition, case 4 does not focus on delay optimization; therefore, it has the worst fairness performance.

The convergence performance of the TopKDQN method is illustrated in Figs. 5–7. It can be seen that because the TopKDQN method also focuses only on maximizing the longterm throughput, the performance is similar to that of case 4. However, its throughput performance is lower than that of case 4, which further verifies the effectiveness of the proposed algorithm.

![](images/eb5b548e7fe6fae533ef180595f0a22811988a2658592e2c81af05d2f878d821.jpg)  
Fig. 8. Long-term throughput under different traffic demands.

![](images/6ca05c8868d21f5516a787825e4fe726e6f74f68cb0e33b3252b5260c114abec.jpg)  
Fig. 9. Average delay of RT services under different traffic demands.

3) Performance Under Different Traffic Demands: To verify the performance of the proposed AMM-DDQN algorithm under different traffic demands, case 1 is taken as an example to compare the trained model with the above baseline algorithms in Figs. 8–14. Traffic demands are set to 7.5 Gb/s to 10 Gb/s. Meanwhile, we obtain the average value after repeating this process 500 times independently.

Fig. 8 illustrates the results of the long-term throughput comparison. As traffic demand increases, the long-term throughput gradually increases. The optimization problem presents a complex fitness function and a substantial search space, and the GA is unable to guarantee significant throughput improvements. Moreover, the Greedy with distance limit strategy effectively decreases the CCI based on the minimum distance but fails to make full use of beam resources. In contrast, the three DRL-based methods can optimize the use of LEO satellite resources and enhance throughput after training. Among them, the TopKDQN method is significantly better than the TopKDQN without the PO method in terms of throughput performance, indicating the effectiveness of the proposed PO method. However, since the proposed approach considers multiple optimization objectives, there is a slight loss in throughput performance, and the throughput is lower than that of TopKDQN without the PO method when the traffic demand is 10 Gb/s.

In Fig. 9, the proposed AMM-DDQN algorithm effectively reduces the average delay of RT services. Compared with the Greedy with distance limit strategy, TopKDQN without

<table><tr><td></td><td>Greedy with limit distance</td><td>TopKDQN without PO</td><td>GA</td></tr><tr><td></td><td>TopKDQN</td><td>AMM-DDQN-Case 1</td><td>Random</td></tr></table>

![](images/5836ad3680c1ac3a6d5c53697c6915295091864259fb215166da8800cfe7b090.jpg)

(a)  
![](images/32758d01e700d94c6867bfca2c454d82a2fc1dc4ad9b2f36aaae8719b462f722.jpg)  
(b)

Fig. 10. Delay of RT services under different traffic demands. (a) Video service. (b) VoIP service.  
![](images/2826368baa62973da7d233378e29b9592b8e051e86c2a36bdec99ab43dc87f82.jpg)  
Fig. 11. Fairness under different traffic demands.

PO method, TopKDQN method, GA and random method, the proposed algorithm demonstrates a 22.51%, 10.82%, 4.42%, 34.41%, and 52.13% improvement, respectively. With the increase in traffic demand, the average delay of RT service rises because it is difficult for LEO satellites to achieve service transmission in time. In addition, Fig. 10(a) and (b), illustrate the average time delay of the two RT services, and they generally align with the average time delay trend. However, the TopKDQN method outperforms the proposed algorithm in the average delay of VoIP services. This could be because using QoS scheduling priority to optimize throughput helps improve the average delay, which contributes to the good performance of the TopKDQN method and TopKDQN without PO method.

![](images/f9d7d0deb8ba78a024c11aaf9695e142f6427d70e4d86c94f0360a99e688c332.jpg)  
Fig. 12. Long-term throughput under different time slot durations.

![](images/0ad8b4dfcffac3ae19792ce7964c79007370e4debcb70421cee72912b4d53f22.jpg)  
Fig. 13. Average delay of RT services under different time slot durations.

![](images/3a7c0db9471e11b0399b459cf2148c18a4dfbb31ad7c05f3457acd5b3e6911f3.jpg)  
Fig. 14. Fairness under different time slot durations.

Fig. 11 shows the relationship between fairness and traffic demands with different algorithms. As the Greedy with distance limit strategy makes decisions on beam schedul ing primarily based on traffic demand, it achieves the best fairness performance. Additionally, the random method randomly selects the beam positions to be illuminated, which cannot fully utilize the restricted resources, resulting in queue congestion and ensuring fairness. With an increase in traffic demand, both show an increasing fairness trend. However, the TopKDQN method, TopKDQN method without PO, and GA only consider throughput optimization in BH, so fairness cannot be guaranteed. Accordingly, the proposed algorithm considers fairness and performs well.

![](images/88bffb2a4df77aa2d5bb987d9445daf181f78732a4b9f3571e319c599408c814.jpg)  
Fig. 15. Long-term throughput with perfect and imperfect CSI during training process.

4) Performance Under Different Time Slot Durations: Further, Figs. 12–14 depicts the performance analysis of the proposed AMM-DDQN algorithm and other baseline methods under different slot durations. In terms of throughput performance, the Greedy with distance limit strategy and GA decrease with an increase in time slot durations, while the effect of TopKDQN and AMM-DDQN methods is not clear. As both algorithms apply the proposed PO method, the resources allocated to the slot are not wasted. For the average delay of RT services, NRT services are more likely to be transmitted in larger slot durations, resulting in an increase in waiting delays for RT services. Therefore, the average delay performance of all the algorithms worsens as the slot duration increases. Besides, under different time slot durations, the Greedy with distance limit strategy can achieve better fairness performance, while the proposed algorithm can also ensure a certain degree of fairness.

5) Performance Under Imperfect CSI: It may not be realistic to obtain a perfect CSI in the dynamic and complex LEO satellite environment, so the channel estimation error $e \sim \mathrm { C N } ( 0 , \mu ^ { 2 } )$ is generally considered [66]. Assuming that $\mu ^ { 2 } \ = \ 0 . 1 5 .$ , Figs. 15 and 16 both verify the adaptability and effectiveness of the proposed algorithm with imperfect CSI. As shown in Fig. 15, the proposed AMM-DDQN with different weight ratios converge when the channel estimation is inaccurate. Fig. 16(a)–(c) depict that the long-term throughput performance of the system decreases, because power is allocated under the assumption of perfect CSI conditions. However, combined with the DRL-based beam scheduling scheme, the dynamic optimization ensures better performance in multiple performances compared with other methods, reducing the possibility of service interruption.

## VI. CONCLUSION

In this work, the convex approximation method and multiobjective DRL method are combined to solve the joint optimization problem of multiple objectives. Moreover, an AMM-DDQN algorithm is proposed to efficiently achieve multiobjective resource management. Specifically, we consider the channel state as a part of state space to adapt the dynamics of LEO satellite environment. In addition, Chebyshev scaling is adopted to effectively deal with nonconvexity in optimization problems and an action masking strategy is utilized to avoid invalid actions and reduce action space.

![](images/389461258dba39af81f537d2654638d4a216cad4e35a5e48e0233f572caebc35.jpg)  
(a)

![](images/d93023e7deb13aa7d5144f5f6de73574acaa2cd0c1b6991597ffff77a9a2497d.jpg)  
(b)

![](images/edb818bbe7d008a38acd94cd464aab336c556e822a3ea64621fab2296838ff37.jpg)  
Fig. 16. Multiple performances with perfect and imperfect CSI. (a) Longterm throughput. (b) Average delay. (c) Fairness.

The simulation results demonstrate that the proposed algorithm exhibits outstanding performance in terms of long-term throughput, average delay, and fairness under various traffic demands and slot durations. These results present the proposed algorithm to adapt effectively to the dynamic characteristics of NTN-enabled IoT environments.

As future work, resource management schemes should be more generalized to more flexible in responding to the diverse and time-changing traffic patterns in LEO S-IoT. With the rapid development of satellite Internet technology, largescale constellations are gradually deployed. As a result, an efficient resource management scheme is needed to achieve the suppression of intersatellite CCI. Furthermore, considering the network complexity and communications overhead, distributed approaches should be applied in the future S-IoT.

## APPENDIX

## PROOF OF THE EFFECTIVENESS OF PO

Proof: Assuming that $\{ \mathrm { S I N R } _ { n _ { k } , k } ^ { t , * } \} _ { k = 1 , 2 , \ldots , N _ { h } ^ { t } }$ is the optimal solution of (14) with PO, combined with the approximation inequality relationship, we have the following inequality:

$$
\sum_ {k} \ln \Bigl (1 + \mathrm{SINR} _ {n _ {k}, k} ^ {t, *} \Bigr)
$$

$$
\begin{array}{l} \geq \sum_ {k} \left(- \frac {\alpha_ {n _ {k} , k} ^ {t}}{\mathrm{SINR} _ {n _ {k} , k} ^ {t , *}} + \beta_ {n _ {k}, k} ^ {t}\right) \\ \geq \sum_ {k} \left(- \frac {\alpha_ {n _ {k} , k} ^ {t}}{\overline {{\mathrm{SINR}}} _ {n _ {k} , k} ^ {t}} + \beta_ {n _ {k}, k} ^ {t}\right) \\ = \sum_ {k} \ln \Big (1 + \overline {{\mathrm{SINR}}} _ {n _ {k}, k} ^ {t} \Big). \end{array}
$$

It is proved that the proposed PO method can achieve better throughput performance than the average PO. ■

## REFERENCES

[1] A. Mahmood et al., “Industrial IoT in 5G-and-beyond networks: Vision, architecture, and design trends,” IEEE Trans. Ind. Informat., vol. 18, no. 6, pp. 4122–4137, Jun. 2022.

[2] D. Wang, D. Chen, B. Song, N. Guizani, X. Yu, and X. Du, “From IoT to 5G I-IoT: The next generation IoT-based intelligent algorithms and 5G technologies,” IEEE Commun. Mag., vol. 56, no. 10, pp. 114–120, Oct. 2018.

[3] L. Chettri and R. Bera, “A comprehensive survey on Internet of Things (IoT) toward 5G wireless systems,” IEEE Internet Things J., vol. 7, no. 1, pp. 16–32, Jan. 2020.

[4] M. Vaezi et al., “Cellular, wide-area, and non-terrestrial IoT: A survey on 5G advances and the road toward 6G,” IEEE Commun. Surveys Tuts., vol. 24, no. 2, pp. 1117–1174, 2nd Quart., 2022.

[5] F. Chai, Q. Zhang, H. Yao, X. Xin, R. Gao, and M. Guizani, “Joint multi-task offloading and resource allocation for mobile edge computing systems in satellite IoT,” IEEE Trans. Veh. Technol., vol. 72, no. 6, pp. 7783–7795, Jun. 2023.

[6] X. Tang, Y. Xu, L. Huang, Q. Ning, and H. Ullah, “A multiarea on-demand classification constellation design for satellite IoT,” IEEE Internet Things J., vol. 11, no. 13, pp. 23889–23905, Jul. 2024.

[7] P. Wang, J. Zhang, X. Zhang, Z. Yan, B. G. Evans, and W. Wang, “Convergence of satellite and terrestrial networks: A comprehensive survey,” IEEE Access, vol. 8, pp. 5550–5588, 2019.

[8] J. Zhang, K. Wang, R. Li, Z. Chang, X. Zhang, and W. Wang, “MaCro: Mega-constellations routing systems with multi-edge crossdomain features,” IEEE Wireless Commun., vol. 30, no. 6, pp. 69–76, Dec. 2023.

[9] “SatelIoT.” Accessed: Apr. 30, 2024. [Online]. Available: https:// satelIoT.space

[10] “MyrIoTa.” Accessed: Apr. 30, 2024. [Online]. Available: https:// myrIoTa.com

[11] J. Chu, X. Chen, C. Zhong, and Z. Zhang, “Robust design for nomabased multibeam LEO satellite Internet of Things,” IEEE Internet Things J., vol. 8, no. 3, pp. 1959–1970, Feb. 2021.

[12] P. Gu, R. Li, C. Hua, and R. Tafazolli, “Dynamic cooperative spectrum sharing in a multi-beam LEO-geo co-existing satellite system,” IEEE Trans. Wireless Commun., vol. 21, no. 2, pp. 1170–1182, Feb. 2022.

[13] X. Ding, Y. Ren, X. Xie, Y. Zou, M. Jia, and G. Zhang, “Improving user capacity of satellite Internet of Things via joint user grouping and multibeam processing,” IEEE Trans. Commun., vol. 72, no. 7, pp. 3957–3969, Jul. 2024.

[14] S. Yuan, Y. Sun, M. Peng, and R. Yuan, “Joint beam direction control and radio resource allocation in dynamic multi-beam LEO satellite networks,” IEEE Trans. Veh. Technol., vol. 73, no. 6, pp. 8222–8237, Jun. 2024.

[15] G. Zeng, Y. Zhan, and H. Xie, “Channel allocation for mega LEO satellite constellations in the MEO–LEO networked telemetry system,” IEEE Internet Things J., vol. 10, no. 3, pp. 2545–2556, Feb. 2023.

[16] L. Yan, X. Ding, and G. Zhang, “Dynamic channel allocation aided random access for SDN-enabled leo satellite IoT,” J. Commun. Inf. Netw., vol. 6, no. 2, pp. 134–141, 2021.

[17] Z. Song, Y. Hao, Y. Liu, and X. Sun, “Energy-efficient multiaccess edge computing for terrestrial-satellite Internet of Things,” IEEE Internet Things J., vol. 8, no. 18, pp. 14202–14218, Sep. 2021.

[18] D. Chen et al., “Resource cube: Multi-virtual resource management for integrated satellite-terrestrial industrial IoT networks,” IEEE Trans. Veh. Technol., vol. 69, no. 10, pp. 11963–11974, Oct. 2020.

[19] X. Liu, X. B. Zhai, W. Lu, and C. Wu, “QoS-guarantee resource allocation for multibeam satellite Industrial Internet of Things with noma,” IEEE Trans. Ind. Informat., vol. 17, no. 3, pp. 2052–2061, Mar. 2021.

[20] J. Jiao, Y. Sun, S. Wu, Y. Wang, and Q. Zhang, “Network utility maximization resource allocation for noma in satellite-based Internet of Things,” IEEE Internet Things J., vol. 7, no. 4, pp. 3230–3242, Apr. 2020.

[21] Y. Li, Z. Luo, W. Zhou, and J. Zhu, “Benefits analysis of beam hopping in satellite mobile system with unevenly distributed traffic,” China Commun., vol. 18, no. 9, pp. 11–23, 2021.

[22] L. Chen, V. N. Ha, E. Lagunas, L. Wu, S. Chatzinotas, and B. Ottersten, “The next generation of beam hopping satellite systems: Dynamic beam illumination with selective precoding,” IEEE Trans. Wireless Commun., vol. 22, no. 4, pp. 2666–2682, Apr. 2023.

[23] Z. Shuang, Z. Xing, W. Peng, and W. Wenbo, “Joint beam scheduling and power optimization for beam hopping leo satellite systems,” China Commun., early access, Apr. 9, 2024, doi: 10.23919/JCC.ja.2022-0864.

[24] G. Cocco, T. de Cola, M. Angelone, Z. Katona, and S. Erl, “Radio resource management optimization of flexible satellite payloads for DVB-S2 systems,” IEEE Trans. Broadcast., vol. 64, no. 2, pp. 266–280, Jun. 2018.

[25] C. Zhang, J. Yang, Y. Zhang, Z. Liu, and G. Zhang, “Dynamic beam hopping time slots allocation based on genetic algorithm of satellite communication under time-varying rain attenuation,” Electronics, vol. 10, no. 23, p. 2909, 2021.

[26] L. Lei, E. Lagunas, Y. Yuan, M. G. Kibria, S. Chatzinotas, and B. Ottersten, “Beam illumination pattern design in satellite networks: Learning and optimization for efficient beam hopping,” IEEE Access, vol. 8, pp. 136655–136667, 2020.

[27] X. Hu, L. Wang, Y. Wang, S. Xu, Z. Liu, and W. Wang, “Dynamic beam hopping for DVB-S2X GEO satellite: A DRL-powered GA approach,” IEEE Commun. Lett., vol. 26, no. 4, pp. 808–812, Apr. 2022.

[28] Z. Lin, Z. Ni, L. Kuang, C. Jiang, and Z. Huang, “Dynamic beam pattern and bandwidth allocation based on multi-agent deep reinforcement learning for beam hopping satellite systems,” IEEE Trans. Veh. Technol., vol. 71, no. 4, pp. 3917–3930, Apr. 2022.

[29] X. Hu, Y. Zhang, X. Liao, Z. Liu, W. Wang, and F. M. Ghannouchi, “Dynamic beam hopping method based on multi-objective deep reinforcement learning for next generation satellite broadband systems,” IEEE Trans. Broadcast., vol. 66, no. 3, pp. 630–646, Sep. 2020.

[30] Q. Chen, S. Ma, R. Duan, L. Tang, and C. Liang, “A novel beam hopping resource allocation scheme of low Earth orbit satellite based on transfer deep reinforcement learning,” J. Electron. Inf. Technol., vol. 45, no. 2, pp. 407–417, 2023.

[31] Y. Huang, W. Shufan, Z. Zhankui, K. Zeyu, M. Zhongcheng, and H. Huang, “Sequential dynamic resource allocation in multi-beam satellite systems: A learning-based optimization method,” Chin. J. Aeronaut., vol. 36, no. 6, pp. 288–301, 2023.

[32] A. Montazerolghaem, M. H. Yaghmaee, and A. Leon-Garcia, “Green cloud multimedia networking: NFV/SDN based energy-efficient resource allocation,” IEEE Trans. Green Commun. Netw., vol. 4, no. 3, pp. 873–889, Sep. 2020.

[33] S. Bera, S. Misra, and A. V. Vasilakos, “Software-defined networking for Internet of Things: A survey,” IEEE Internet Things J., vol. 4, no. 6, pp. 1994–2008, Dec. 2017.

[34] A. Montazerolghaem and M. H. Yaghmaee, “Load-balanced and QoSaware software-defined Internet of Things,” IEEE Internet Things J., vol. 7, no. 4, pp. 3323–3337, Apr. 2020.

[35] A. Montazerolghaem, “Software-defined Internet of Multimedia Things: Energy-efficient and load-balanced resource management,” IEEE Internet Things J., vol. 9, no. 3, pp. 2432–2442, Feb. 2022.

[36] A. Montazerolghaem, “Efficient resource allocation for multimedia streaming in software-defined Internet of Vehicles,” IEEE Trans. Intell. Transp. Syst., vol. 24, no. 12, pp. 14718–14731, Dec. 2023.

[37] “Study on new radio (NR) to support non-terrestrial networks; (Release 15), Version 15.2.0,” 3GPP, Sophia Antipolis, France, Rep. TR 38.811, 2019.

[38] K. An et al., “Exploiting multi-layer refracting RIS-assisted receiver for HAP-SWIPT networks,” IEEE Trans. Wireless Commun., early access, May 3, 2024, doi: 10.1109/TWC.2024.3394214.

[39] Y. Hokazono, H. Kohara, Y. Kishiyama, and T. Asai, “Extreme coverage extension in 6G: Cooperative non-terrestrial network architecture integrating terrestrial networks,” in Proc. IEEE Wireless Commun. Netw. Conf. (WCNC), 2022, pp. 138–143.

[40] J. Zhao, F. Gao, W. Jia, W. Yuan, and W. Jin, “Integrated sensing and communications for UAV communications with jittering effect,” IEEE Wireless Commun. Lett., vol. 12, no. 4, pp. 758–762, Apr. 2023.

[41] T. Liang, T. Zhang, and Q. Zhang, “Toward seamless localization and communication: A satellite-UAV NTN architecture,” IEEE Netw., vol. 38, no. 4, pp. 103–110, Jul. 2024.

[42] Z. Lin et al., “Refracting RIS-aided hybrid satellite-terrestrial relay networks: Joint beamforming design and optimization,” IEEE Trans. Aerosp. Electron. Syst., vol. 58, no. 4, pp. 3717–3724, Aug. 2022.

[43] Z. Lin, M. Lin, B. Champagne, W.-P. Zhu, and N. Al-Dhahir, “Secrecyenergy efficient hybrid beamforming for satellite-terrestrial integrated networks,” IEEE Trans. Commun., vol. 69, no. 9, pp. 6345–6360, Sep. 2021.

[44] S. Mahboob and L. Liu, “Revolutionizing future connectivity: A contemporary survey on AI-empowered satellite-based non-terrestrial networks in 6G,” IEEE Commun. Surveys Tuts., vol. 26, no. 2, pp. 1279–1321, 2nd Quart., 2024.

[45] B. Al Homssi et al., “Artificial intelligence techniques for nextgeneration massive satellite networks,” IEEE Commun. Mag., vol. 62, no. 4, pp. 66–72, Apr. 2024.

[46] M. Centenaro, C. E. Costa, F. Granelli, C. Sacchi, and L. Vangelista, “A survey on technologies, standards and open challenges in satellite IoT,” IEEE Commun. Surveys Tuts., vol. 23, no. 3, pp. 1693–1720, 3rd Quart., 2021.

[47] X. Fang, W. Feng, T. Wei, Y. Chen, N. Ge, and C.-X. Wang, “5G embraces satellites for 6G ubiquitous IoT: Basic models for integrated satellite terrestrial networks,” IEEE Internet Things J., vol. 8, no. 18, pp. 14399–14417, Sep. 2021.

[48] Z. Lin, M. Lin, T. De Cola, J.-B. Wang, W.-P. Zhu, and J. Cheng, “Supporting IoT with rate-splitting multiple access in satellite and aerial-integrated networks,” IEEE Internet Things J., vol. 8, no. 14, pp. 11123–11134, Jul. 2021.

[49] X. Liu, H. Zhang, K. Long, A. Nallanathan, and V. C. Leung, “Deep Dyna-reinforcement learning based on random access control in leo satellite IoT networks,” IEEE Internet Things J., vol. 9, no. 16, pp. 14818–14828, Aug. 2022.

[50] Y. Su, Y. Liu, Y. Zhou, J. Yuan, H. Cao, and J. Shi, “Broadband LEO satellite communications: Architectures and key technologies,” IEEE Wireless Commun., vol. 26, no. 2, pp. 55–61, Apr. 2019.

[51] S. Wang, K. Liu, P. Liu, J. Yan, and L. Kuang, “Traffic aggregationbased QoS-sensitive scheduling for beam hopping satellite systems,” in Proc. IEEE/CIC Int. Conf. Commun. China (ICCC), 2022, pp. 82–87.

[52] S. He et al., “Block coordinated beamforming algorithm for multi-cell MISO downlink systems,” in Proc. IEEE Int. Conf. Commun. (ICC), 2013, pp. 4926–4930.

[53] D. T. Ngo, S. Khakurel, and T. Le-Ngoc, “Joint subchannel assignment and power allocation for OFDMA femtocell networks,” IEEE Trans. Wireless Commun., vol. 13, no. 1, pp. 342–355, Jan. 2014.

[54] H. Van Hasselt, A. Guez, and D. Silver, “Deep reinforcement learning with double Q-learning,” in Proc. AAAI Conf. Artif. Intell., 2016, pp. 2094–2100.

[55] K. Van Moffaert, M. M. Drugan, and A. Nowé, “Scalarized multiobjective reinforcement learning: Novel design techniques,” in Proc. IEEE Symp. Adapt. Dyn. Program. Reinforcement Learn. (ADPRL), 2013, pp. 191–199.

[56] X. Zhang, W. Wu, Z. Zhao, J. Wang, and S. Liu, “RMDDQN-learning: Computation offloading algorithm based on dynamic adaptive multiobjective reinforcement learning in Internet of Vehicles,” IEEE Trans. Veh. Technol., vol. 72, no. 9, pp. 11374–11388, Sep. 2023.

[57] X. Yang, H. Luo, Y. Sun, and M. Guizani, “A novel hybrid-ARPPO algorithm for dynamic computation offloading in edge computing,” IEEE Internet Things J., vol. 9, no. 23, pp. 24065–24078, Dec. 2022.

[58] T. Liu, Y. Zhang, Y. Zhu, W. Tong, and Y. Yang, “Online computation offloading and resource scheduling in mobile-edge computing,” IEEE Internet Things J., vol. 8, no. 8, pp. 6649–6664, Apr. 2021.

[59] M. M. Nasralla, “A hybrid downlink scheduling approach for multitraffic classes in LTE wireless systems,” IEEE Access, vol. 8, pp. 82173–82186, 2020.

[60] P. Molchanov, S. Tyree, T. Karras, T. Aila, and J. Kautz, “Pruning convolutional neural networks for resource efficient inference,” 2016, arXiv:1611.06440.

[61] R. Li, J. Zhang, S. Zheng, K. Wang, P. Wang, and X. Zhang, “Leo mega-constellations routing algorithm based on area segmentation,” in Proc. IEEE Wireless Commun. Netw. Conf. (WCNC), 2023, pp. 1–6.

[62] J. Tang, D. Bian, G. Li, J. Hu, and J. Cheng, “Resource allocation for LEO beam-hopping satellites in a spectrum sharing scenario,” IEEE Access, vol. 9, pp. 56468–56478, 2021.

[63] J. Zhang et al., “System-level evaluation of beam hopping in NR-based leo satellite communication system,” in Proc. IEEE Wireless Commun. Netw. Conf. (WCNC), 2023, pp. 1–6.

[64] M. Kummu, M. Taka, and J. H. Guillaume, “Gridded global datasets for gross domestic product and human development index over 1990–2015,” Sci. Data, vol. 5, no. 1, pp. 1–15, 2018.

[65] P. Angeletti, D. Fernandez Prim, and R. Rinaldo, “Beam hopping in multi-beam broadband satellite systems: System performance and payload architecture analysis,” in Proc. 24th AIAA Int. Commun. Satel. Syst. Conf., 2006, p. 5376.

[66] T. N. Nguyen et al., “Security-reliability tradeoffs for satellite–terrestrial relay networks with a friendly jammer and imperfect CSI,” IEEE Trans. Aerosp. Electron. Syst., vol. 59, no. 5, pp. 7004–7019, Oct. 2023.

![](images/82fb2939b3b4a6063dddd5398d4e3d5bf2e6f491d7115f35c3ab32a047e50197.jpg)

Shuang Zheng received the B.E. degree in communication engineering from Beijing University of Posts and Telecommunications, Beijing, China, in 2021, where she is currently pursuing the Ph.D. degree with the Key Laboratory of Universal Wireless Communications, School of Information and Communication Engineering.

Her research interests include 5G/6G network technology and satellite terrestrial networks.

![](images/e61c1c16d8e682e4a4832783ea5d2aa6aa02056e7c0ba0946c48f03256b94509.jpg)

Xing Zhang (Senior Member, IEEE) received the Ph.D. degree from Beijing University of Posts and Telecommunications (BUPT), Beijing, China in 2007.

He is currently a Full Professor with the School of Information and Communications Engineering, BUPT. His research interests are mainly in 5G/6G mobile communication system, mobile-edge computing and data analysis, space-integrated-ground information network, cognitive radio, and collaborative communication.

Dr. Zhang has received a number of Best Paper Awards from well-known international conferences. He is a Senior Member of IEEE ComSoc and a Member of CCF.

![](images/b3d786592d06075c2e37b32f2a7e39d897e14daf3893f5f52f55cfb13cf05732.jpg)

Jiaxin Zhang (Member, IEEE) received the B.S. and Ph.D. degrees from Beijing University of Posts and Telecommunications (BUPT), Beijing, China, in 2012 and 2017, respectively.

He is currently an Associate Professor with the School of Information and Communication Engineering, BUPT. His research interests include 6G networks, integrated satellite–terrestrial networks, nonterrestrial networks, and mobile edge computing.

Dr. Zhang received the IEEE WCSP 10-year

Anniversary Excellent Paper Award (2009–2019) and the IEEE TrustCom Outstanding Service Award 2021.

![](images/61db005b8368e08cba89eb72f0d3d297545f1c0f00a78a433cb670de21f12346.jpg)

Peng Wang received the B.E. degree in electronic and information engineering from Chang’an University, Xi’an, China, in 2012, and the M.E. degree in communication and information systems from Xi’an University of Science and Technology, Xi’an, China, in 2016. He is currently pursuing the Ph.D. degree with the Key Laboratory of Universal Wireless Communications, School of Information and Communication Engineering, Beijing University of Posts and Telecommunications, Beijing, China.

His research interests include 5G network tech-

nology, satellite–terrestrial networks, and mobile edge computing.

![](images/334b6b326c1fce14c3b476ab69bf8bedd0e98b9ac7db7bd6ef8effbb7f21e0f0.jpg)

Wenbo Wang (Senior Member, IEEE) received the B.S. degree in communication engineering and the M.S. and Ph.D. degrees in signal and information processing from Beijing University of Posts and Telecommunications, Beijing, China, in 1986, 1989, and 1992, respectively.

From 1992 to 1993, he was a Researcher with ICON Communication Inc., Dallas, TX, USA. His research interests include transmission technology, broadband wireless access, wireless network theory, digital signal processing, multiple-input–multiple

output, cooperative and cognitive communications, and software radio technology.
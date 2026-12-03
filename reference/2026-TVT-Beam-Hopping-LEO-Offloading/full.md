# Joint Beam Hopping and Computing Offloading Design for LEO Satellite Networks

Gaofeng Cui , Member, IEEE, Liming Liang , Zhihua Tang, Lingxiao Jiao , Jianfei Tong, Yuhao Wang, and Weidong Wang , Member, IEEE

Abstract—Satellite edge computing enables users to offload tasks for onboard processing, which offers a promising solution for reducing the task processing latency. Nonetheless, existing works on computing offloading primarily focus on satellite systems with fixed beams, whose static beam illumination strategy limits the flexibility of resource allocation. Considering the spatial and temporal distribution oftasks, this paperjointly investigates the beam hopping and task offloading for low earth orbit (LEO) multi-satellite multi-beam systems. With the objective of minimizing the maximum latency, the joint beam hopping and computing offloading optimization problem is formulated as a mixed integer programming problem. To address the original optimization problem, it is decomposed into two sub-problems: beam hopping time plan (BHTP) design, and joint computing offloading with computation resource allocation. Specifically, with a given BHTP, the joint computing offloading and computation resource allocation sub-problem is first analyzed and solved. Subsequently, by iteratively solving both sub-problems, the solutions for the original problem can be obtained. The effectiveness of the proposed joint beam hopping and computing offloading (JBHCO-MB) algorithm is validated through simulation, showing clear advantages over referred algorithms.

Index Terms—LEO, task offloading, beam hopping, joint resource allocation.

## I. INTRODUCTION

ECENTLY, low Earth orbit (LEO) satellite networks deand geostationary Earth orbit (GEO) satellites, LEO satellites operate at lower altitudes, resulting in low propagation latency and making them suitable for latency-sensitive services [1]. With the rapid growth of data volumes, achieving timely processing becomes increasingly challenging. As an effective solution, mobile edge computing (MEC) enables low latency processing by effectively utilizing the computation resources of edge nodes such as uncrewed aerial vehicles (UAVs) and satellites [2], [3]. Owing to these advantages, MEC has been widely adopted to reduce processing latency in practical systems [4], [5]. In MEC enhanced LEO satellite networks, users can not only process data locally but also offload their tasks to LEO satellites [6]. Thus, it is particularly beneficial when ground users face intensive processing demands that exceed their local computing capabilities, making satellite mobile edge computing (SMEC) a promising solution [7].

Although SMEC has been studied in many existing works, it is still an open topic to design effective strategies for joint computing offloading and multi-dimensional resources allocation. The specific demands and available communication resources will impact the design of computing offloading strategies, which in turn affects the amount of offloaded tasks, and ultimately influences the design of computation resource allocation strategy. As a result, designing efficient strategies for multi-dimensional resource allocation that meet the specific needs of different users remains a major challenge [8]. In addition, the diverse channel conditions across system nodes must be considered, which further increases the complexity of resource allocation [9], [10]. Currently, extensive works on satellite edge computing have primarily focused on multi-beam satellites with fixed beam illumination [11]. However, the tasks distribution in LEO networks is uneven [12], [13]. Users in different geographical positions have different requirements, and the requirements of the same user may change at different times. The fixed beam illumination approach lacks flexibility, which cannot match the users’ requirements dynamically, and thus reduces the utilization efficiency of system resources.

By exploiting the spatial and temporal flexibility of beams, the beam hopping (BH) technology can effectively address the limitations of fixed beam illumination. BH technology enables a satellite to dynamically illuminate different geographic areas at different time slots according to demand and allows each beam to reuse the entire system spectrum, thereby improving the utilization of limited spectral resources and enhancing system flexibility [14], [15]. Nowadays, the rapid growth of users real-time traffic demands has imposed higher requirements on performance optimization in LEO satellite systems, and extensive works have been conducted on the application of BH for LEO satellite systems, including interference mitigation, beam hopping time plan (BHTP) design, radio resources management, etc. In this paper, we leverage the advantages ofBH and integrate it with SMEC to propose a novel BH-based computing offloading framework, which is able to allocate limited system resources according to the demands of users in different areas. Since only users located in cells illuminated by satellite beams can offload tasks to LEO satellites, the design of BHTP is closely coupled with the offloading strategy. Furthermore, variations in uplink capacity caused by different BHTP can affect the amount of data offloaded, which in turn impacts the allocation of computation resource. The strong coupling among computing offloading, BHTP design, and computation resource allocation makes it difficult to design a joint optimization strategy. To minimize the task processing latency, this paper investigates the joint beam hopping and computing offloading design in LEO satellite networks. Using deep learning (DL) algorithms for resource scheduling is a common approach. However, multi-dimensional resource scheduling design entails high training overhead and poor convergence. Especially as network scale increases, the state and action spaces grow rapidly, making it more challenging to achieve satisfactory performance. Although polling or greedy approaches (e.g., [16] and [17]) have low complexity, they fail to jointly schedule resources in accordance with the optimization objective, leading to poor latency satisfaction. Considering the limitations of the aforementioned methods, this paper proposes a matching theory and block coordinate descent (BCD) based algorithm for joint beam hopping and computing offloading design. A summary of the main contributions is provided below.

1) Existing works on LEO SMEC networks often rely on fixed beam illumination strategies, which ignore the diversity of traffic distribution and consequently limit system resource utilization and flexibility. To address this issue, this paper integrates BH technology with computing offloading, and proposes a novel joint BH-computing offloading framework, which can allocate resources based on traffic distribution, and thus increase system resource utilization and flexibility.

2) To minimize the maximum latency of ground users, this paper formulates a joint beam hopping and computing offloading optimization problem involving computing offloading, periodic BHTP design and computation resource allocation. The resulting problem is a non-linear and non-convex mixed integer problem, where the coupling of variables further increases the complexity.

3) To efficiently address the joint BH and computing offloading problem, we decompose it into two sub-problems: BHTP design, and joint computing offloading and computation resource allocation. Specifically, with a given BHTP, the joint computing offloading and computation resource allocation sub-problem is first analyzed and solved. Through relaxation, the sub-problem is decomposed into computing offloading and resource allocation design, enabling the acquisition of the solution via solving the lower-level convex sub-problems iteratively. And then, we can optimize the solutions for the original problem via iterative updates between the two sub-problems. The effectiveness of the proposed joint beam hopping and computing offloading algorithm is validated through simulation results, which show clear advantages over baseline algorithms.

The rest of the paper is organized as follows. Section II introduces the related works. Section III presents the system model and problem formulation. Section IV describes the joint beam hopping and computing offloading algorithm, and the simulation results are shown in Section V. Finally, Section VI summarizes the article.

## II. RELATED WORK

## A. Computing Offloadingfor SMEC Networks

Recently, the LEO SMEC network has attracted the significant attention, which is considered as one of the important topics for next-generation network deployment. Lyu et al. [6] examined the problem of data offloading in collaborative LEO-IoT, which only considered the case of LEO satellites as relay stations and did not take into account computing capabilities of satellites. Shuai et al. [18] addressed the dynamic channel state caused by terminal mobility, and proposed a computing offloading approach aimed at enhancing ground users’ satisfaction. To reduce overall latency experienced by terrestrial users, Qin et al. [19] proposed an offloading framework that combines centralized training with distributed computing. Zhou et al. [24] proposed an alternating direction method of multipliers (ADMM) based computing offloading strategy for SMEC networks, which reduces system latency and energy consumption. Zhang et al. [16] developed a greedy strategy based task allocation algorithm for SMEC. Zhang et al. [25] proposed a multi-agent computing offloading strategy incorporating an attention mechanism for distributed SMEC. Aiming to minimize task processing delay, Jia et al. [7] designed a multi-agent offloading approach that jointly accounts for queue latency and dynamic channel conditions. To achieve a trade-off between task delay and energy consumption, a computing offloading scheme with dynamic user association is designed in [26]. Hao et al. [20] designed a low-complexity heuristics based offloading scheme with het erogeneous resource allocation, which minimizes the total latency subject to caching resource constraints. Zhang et al. [27] introduced a terminal-satellite-cloud three-tier edge computing architecture, and proposed a deep learning (DL) based offloading scheme with heterogeneous resource allocation. Tun et al. [28] and Zhang et al. [29] proposed a block coordinate descent (BCD) based computing offloading algorithm. Based on the BCD principle and deep Q learning algorithm, Yang et al. [30] proposed a computing offloading algorithm for SMEC, which maximizes long-term performance. Cui et al. [21] proposed an offloading framework, which jointly accounts for the processing capabilities of LEO satellites and the relay functionality of GEO satellites. Cheng et al. [31] accounted for the time-varying available energy on satellites, and proposed a Lyapunov-based offloading method incorporating user association and heterogeneous resource allocation.

However, above studies do not consider multi-beam LEO SMEC scenarios with diverse task distributions. In such cases, satellite beams fail to match user demands dynamically, thus reducing the utilization efficiency of system resources.

TABLE I  
COMPARISON BETWEEN OUR WORK AND THE EXISTING LITERATURE

<table><tr><td>Reference</td><td>Computing offloading</td><td>Communication resource allocation</td><td>Computation resource allocation</td><td>BHTP design</td></tr><tr><td>[6]</td><td></td><td>√</td><td></td><td></td></tr><tr><td>[18]</td><td>√</td><td></td><td>√</td><td></td></tr><tr><td>[19]-[21]</td><td>√</td><td>√</td><td>√</td><td></td></tr><tr><td>[12], [13], [22], [23]</td><td></td><td>√</td><td></td><td>√</td></tr><tr><td>Our work</td><td>√</td><td>√</td><td>√</td><td>√</td></tr></table>

## B. Resource Allocation and BH Design for Satellite Networks

With the rapid growth of global mobile services, a conflict has arisen between limited satellite resources and the non-uniformly distributed traffic demand. In order to address this problem, beam hopping scheme is proposed based on time slicing. To maximize throughput, Gao et al. [32] proposed a weighted search method-based algorithm, which joint optimizes the BHTP design and power allocation. Zhang et al. [17] proposed a BHTP scheme based on the New Radio (NR) protocol specifications. Li et al. [33] studied the global BH and power allocation problem, and proposed a adaptive particle marching (APM)-based algorithm to maximize user satisfaction. Zhao et al. [34] proposed a multi-satellite BH scheme to satisfy inter-satellite load balancing and inter-beam load balancing. Moreover, Lin et al. [13] proposed a multi-satellite BH scheme, which suppresses interference by employing spatially separated BH strategy. On the basis of [13], Lin et al. [22] considered the interference of non-geostationary orbit (NGSO) satellites to geostationary orbit (GSO) ground stations, and proposed a iterative BH design method to maximize the minimum satisfaction. Ran et al. [23] considered a multi-beam satellite networks with uneven traffic distribution, and solved the joint beam hopping and power allocation problem by employing a deep Q-network to optimize system throughput and energy efficiency. In order to improve the throughput while ensuring the latency metric, Wang et al. [12] proposed a majorization-minimization (MM) algorithm based algorithm for the co-optimization of communication resource allocation and BH strategy.

However, the joint computing offloading and BHTP design among multi-satellites is not considered in above works. Table I presents a summary of the differences between our work and the existing literature.

## III. SYSTEM MODEL AND PROBLEM FORMULATION

Fig. 1 illustrates the considered scenario, where the LEO satellite system comprises a total of $N _ { S }$ satellites covering $N _ { I }$ ground cells totally. For LEO satellite networks, a satellite always has four inter-satellite links (ISL) with its adjacent satellites, including two intra-plane ISLs between neighboring satellite on the same orbit and two inter-plane ISLs between neighboring satellite on two adjacent orbits [27]. Upon collecting the demands of service users, LEO satellites interact and aggregate the data through inter-satellite links, subsequently transmitting it to the ground gateway. The gateway then generates resource allocation strategies based on the current system information, and informs the individual nodes with these decisions. Because of the short duration ofresource allocation, typically lasting several beam hopping periods (e.g., hundreds of milliseconds) [35], the channel conditions and user associations remain approximately constant during resource allocation. Therefore, the system is considered quasi-static during resource allocation, namely, both the network topology and associated users of LEO satellites remain invariant during resource allocation [27], [36]. Based on this assumption, we consider that the BH strategy is designed based on periodic BHTP, while the access satellite assignment and onboard computation resources are pre-reserved by the gateway and remain unchanged until all tasks are completed.

![](images/2d90246f504bf960b515f4aa4ad860128e1212d5cf6419658a8bd66da6c77db2.jpg)  
Fig. 1. Joint beam hopping and computing offloading in the LEO satellite system.

In the LEO satellite network considered in this paper, the set of satellites is represented as $\mathcal { S } = \{ 1 , 2 , . . . , N _ { S } \}$ . Employing full frequency reuse technology, each beam is capable of fully utilizing the system’s available bandwidth B. The set ofground cells is represented as $\mathcal { T } = \{ 1 , 2 , . . . , N _ { I } \}$ . In this paper, we assume that there is only one user per ground cell, which accounts for the aggregation of demands across the cell <sup>1</sup> [37], [38]. Consequently, both satellites and users are equipped with computing servers dedicated for task processing. Considering that any ground cell may be covered by multiple satellites, each user needs to select an access satellite to establish a connection. We introduce the set of user association strategies corresponding to different users as $\mathbf { A } = [ \mathbf { a } _ { 1 } , \mathbf { a } _ { 2 } , . . . , \mathbf { a } _ { i } , . . . , \mathbf { a } _ { I } ]$ . For arbitrary user $i ,$ its association strategy is $\mathbf { a } _ { i } = ( a _ { i } ^ { 1 } , a _ { i } ^ { 2 } , . . . , a _ { i } ^ { s } , . . . , a _ { i } ^ { S } ) ^ { T }$ , where $( \cdot ) ^ { T }$ denotes the transpose operation. $a _ { i } ^ { s } \in \{ 0 , 1 \}$ indicates whether user i is associated with satellite s. $a _ { i } ^ { s } = 1$ indicates that user i selects satellite s as its access satellite, and the user will upload its data to s for processing when illuminated by s. $a _ { i } ^ { s } = 0$ is in contrast. It is worth noting that each user can select only one satellite as its access satellite. If all elements of ${ \bf a } _ { i }$ are zero, user i will process its task locally.

Accounting for the variability in traffic distribution, this paper adopts beam hopping technology, which allows different satellites to serve distinct cells at different time slots according to the predefined periodic BHTP. Unlike dynamic BH, periodic BH constructs the BHTP according to statistical traffic demands and each satellite periodically illuminates different ground cells according to the predefined BHTP [35], [37]. By avoiding frequent dynamic updates, periodic BH efficiently reduces system overhead, which is why we consider a periodic BHTP in the proposed framework. The beam hopping period (BHP) is denoted as $T _ { B H } . \Delta t$ and $N _ { w } = T _ { B H } / \Delta t$ represents the duration of a single time slot and the BH window, respectively. Thus, the periodic BHTP is represented as $[ { \bf X } ^ { 1 } , { \bf X } ^ { 2 } , . . . , { \bf X } ^ { t } , . . . , { \bf X } ^ { N _ { w } } ]$ , where $\mathbf { X } ^ { t }$ is given by

$$
\mathbf {X} ^ {t} = \left[ \begin{array}{c c c c} X _ {1, 1} ^ {t} & X _ {1, 2} ^ {t} & \ldots & X _ {1, I} ^ {t} \\ X _ {2, 1} ^ {t} & X _ {2, 2} ^ {t} & \ldots & X _ {2, I} ^ {t} \\ \ldots & \ldots & \ldots & \ldots \\ X _ {S, 1} ^ {t} & X _ {S, 2} ^ {t} & \ldots & X _ {S, I} ^ {t} \end{array} \right].\tag{1}
$$

Considering one beam precisely illuminates a ground cell, we use $X _ { s , i } ^ { t } \in \{ 1 , 0 \}$ to represent the status of illumination for the i-th cell in the t-th slot within the periodic BHTP, where $X _ { s , i } ^ { t } = 1$ signifies that the ground cell i is illuminated by satellite s, and $X _ { s , i } ^ { t } = 0$ is in contrast. In the system, we consider each satellite has the capability to simultaneously generate $N _ { K }$ beams, which implies that arbitrary satellite can illuminate $N _ { K }$ cells concurrently at any given time slot. Note that, for systems incorporating BH technology, a ground user can communicate with a satellite only if it is illuminated by that satellite and the satellite is selected as its access satellite, i.e., only when $X _ { s , i } ^ { t } a _ { i } ^ { s } = 1$ , user i can offload data to satellite s at the same time.

Moreover, different user may generate different real-time task, which have diverse data volume size and latency requirement. Thus, the task generated by user i can be expressed as [20]

$$
\mathcal {R} _ {i} = \{M _ {i}, O _ {i}, D _ {i} \},\tag{2}
$$

where $M _ { i }$ represents the size of the task for user $i , O _ { i }$ and $D _ { i }$ are the required CPU cycles and the maximum tolerable latency of the computing task, respectively. A comprehensive investigation into data transmission and processing is presented in the subsequent subsections.

## A. Transmission Model

At any time slot $t ^ { \prime } ,$ the channel coefficient $h _ { s , i } ^ { t ^ { \prime } }$ for user i illuminated by satellite s is derived as

$$
h _ {s, i} ^ {t ^ {\prime}} = G _ {i, t ^ {\prime}} ^ {t x} * P L _ {s, i} ^ {t ^ {\prime}} * G _ {s, i, t ^ {\prime}} ^ {r x},\tag{3}
$$

where $G _ { i , t ^ { \prime } } ^ { t x }$ is the Tx antenna gain of user i, and we regard $G _ { i , t ^ { \prime } } ^ { t x }$ <sub></sub> as a fixed value by assuming that the transmit antenna always tracks the access satellite. The path loss between user i and its access satellite s includes shadowing fading, rain fading and free space path loss (FSPL), which is represents as $P L _ { s , i } ^ { t ^ { \prime } } .$ Shadowing fading is modeled as a normal distribution, i.e., $S F \sim N ( 0 , \sigma _ { S F } ^ { 2 } )$ [39]. Rain attenuation is calculated using the procedures outlined in ITU-R P.618 [40]. FSPL is defined as

$$
F S P L = \left(\frac {4 \pi d _ {i , s}}{c / f _ {c}}\right) ^ {2},\tag{4}
$$

where the distance between user i and its access satellite s is represented as $d _ { i , s } . f _ { c }$ and c denote the central frequency and the speed of light, respectively. Besides, the Rx antenna gain of the access satellite is denoted by $G _ { s , i , t ^ { \prime } } ^ { r x }$ , which can be calculated by

$$
G _ {s, i, t ^ {\prime}} ^ {r x} = \left\{ \begin{array}{c c} G _ {\max} ^ {r x}, & \theta_ {i, t ^ {\prime}} = 0 ^ {\circ} \\ 4 G _ {\max} ^ {r x} \bigg | \frac {J _ {1} \big (\kappa a \sin \theta_ {i , t ^ {\prime}} \big)}{\kappa a \sin \theta_ {i , t ^ {\prime}}} \bigg | ^ {2}, & 0 ^ {\circ} <   \theta_ {i, t ^ {\prime}} \leq 9 0 ^ {\circ} \end{array} \right.,\tag{5}
$$

where $G _ { \mathrm { m a x } } ^ { r x }$ is the maximum Rx gain. $J _ { 1 } ( * )$ is the first-kind firstorder Bessel function. $\begin{array} { r } { \kappa = \frac { 2 \pi f _ { c } } { c } } \end{array}$ represents the wave number. a is the radius of the antenna. $\theta _ { i , t ^ { \prime } }$ represents the time-varying off-axis angle between user i and the bore-sight direction of its service beam at time slot $t ^ { \prime } .$

Given that multiple users share the same bandwidth, it is essential to acknowledge the presence of co-channel interferences (CCI) among these users. Moreover, since the beam footprints are determined by the antenna pointing direction, different BHTP results in the variable Rx antenna gain of different ground users, which further influences the uplink transmission rate of ground users. Denoting the transmit power of an individual user as $P _ { u } ,$ the signal to interference plus noise ratio (SINR) is calculated by

$$
S I N R _ {i} ^ {t ^ {\prime}} = \frac {X _ {s , i} ^ {\widetilde {t ^ {\prime}}} P _ {u} h _ {s , i} ^ {t ^ {\prime}}}{\sigma^ {2} + \sum_ {j \neq i} X _ {s , j} ^ {\widetilde {t ^ {\prime}}} P _ {u} h _ {s , j} ^ {t ^ {\prime}}},\tag{6}
$$

where $\widetilde { t ^ { \prime } }$ represents the mapping of the current actual time slot to the t-th slot in the periodic BHTP, i.e., at different time slot $t ^ { \prime } ,$ the satellites illuminate different ground cells according to $X ^ { \tilde { t ^ { \prime } } }$ $\widetilde { t ^ { \prime } }$ is calculated by

$$
\widetilde{t}^{\prime} = t^{\prime}\% N_{w},\tag{7}
$$

where $\%$ represents the modulo operation. $\sigma ^ { 2 }$ denotes the additive white Gaussian noise (AWGN) variance. Obviously, the BHTP design directly affects each user’s SINR and further impacts the corresponding capacity. The capacity of user i at time slot $t ^ { \prime }$ is calculated by

$$
C _ {i} ^ {t ^ {\prime}} = B \mathrm{log} _ {2} (1 + S I N R _ {i} ^ {t ^ {\prime}}),\tag{8}
$$

The average capacity associated with a single BHP can be further expressed as

$$
C _ {i} ^ {B H} = \frac {1}{T _ {B H}} \sum_ {t ^ {\prime} = 1} ^ {N _ {w}} C _ {i} ^ {t ^ {\prime}} \Delta t.\tag{9}
$$

## B. Latency Model

Users can process task locally or offload them to the LEO satellite system. When user i processes its task locally, the related latency $\dot { T _ { i } ^ { l } }$ can be expressed as:

$$
T _ {i} ^ {l} = \frac {O _ {i}}{f _ {i} ^ {l}},\tag{10}
$$

where $f _ { i } ^ { l }$ is the computation capacity of the user device.

If user i offloads its task to the LEO satellite system, assume that the data couldn’t be processed until it is fully received by the access satellite. In the situation, the task is sent via uplink to the access satellite. The satellite will handle the task after receiving it. As the network completes the execution, the data processed will return to the user via downlink, and the computing procedure is completed. Let’s consider a scenario where user i offloads the task to its access satellite s. The total processing latency $T _ { i } ^ { s }$ consists of uplink latency $T _ { i } ^ { U }$ , task processing latency $T _ { i } ^ { \check { P } }$ and downlink latency $T _ { i } ^ { D }$ , which can be expressed as

$$
T _ {i} ^ {s} = T _ {i} ^ {U} + T _ {i} ^ {P} + T _ {i} ^ {D}.\tag{11}
$$

The uplink latency associated with the uplink procedure for user i is denoted as $\mathbf { \bar { \Phi } } _ { T _ { i } ^ { U } }$ , which is composed of two parts: the transmission latency $\overset { \bullet } { T _ { i } ^ { U , T } }$ and the propagation latency $T _ { i } ^ { U , P }$ For the uplink transmission latency $\overset { \bullet } { T _ { i } ^ { U , \overset { \bullet } { T } } }$ , it can be described as

$$
T _ {i} ^ {U, T} = \frac {M _ {i}}{C _ {i} ^ {B H}}.\tag{12}
$$

As $T _ { i } ^ { U , T }$ is determined by the capacity $C _ { i } ^ { B H }$ of user i, the uplink transmission latency is affected by the BHTP design. Moreover, the uplink propagation latency is given by

$$
T _ {i} ^ {U, P} = \frac {d _ {i , s}}{c}.\tag{13}
$$

Accordingly, the total latency of uplink procedure is derived as [20]

$$
T _ {i} ^ {U} = T _ {i} ^ {U, T} + T _ {i} ^ {U, P} = \frac {M _ {i}}{C _ {i} ^ {B H}} + \frac {d _ {i , s}}{c}.\tag{14}
$$

Upon arrival at access satellite s, the task is allocated for processing immediately. In this paper, ISLs are considered for information exchange among satellites, while inter-satellite cooperative computing is not taken into account. Assuming the computation resources for a given satellite are reserved to handle pending tasks once the satellite has identified the service users, the processing latency $T _ { i } ^ { P }$ on the LEO satellite could be expressed as

$$
T _ {i} ^ {P} = \frac {O _ {i}}{f _ {s , i} ^ {S}},\tag{15}
$$

where $f _ { s , i } ^ { S }$ denotes the computing capability assigned to user i. Naturally, the processing latency $T _ { i } ^ { P }$ depends on the computation resource allocation strategy $f _ { s , i } ^ { \breve { S } }$ and the required CPU cycles $O _ { i }$ for the corresponding user.

After execution, the processing results are returned to the terminal via the downlink. As the data size of computing results is negligible, we can disregard the transmission latency of downlink [6], [19]. Consequently, the total downlink latency $T _ { i } ^ { D }$ for user i is divided into waiting in downlink transmission queue latency $T _ { i } ^ { D , W }$ and propagation latency $T _ { i } ^ { D , P }$ , i.e.,

$$
T _ {i} ^ {D} = T _ {i} ^ {D, W} + T _ {i} ^ {D, P}.\tag{16}
$$

Since each ground cell must be served at least once within a single BHP, i.e., the transmission of processing results must be completed within one BHP, the value of $T _ { i } ^ { D , \widehat { W } }$ is set equal to $T _ { B H } , T _ { i } ^ { D , P }$ is calculated by

$$
T _ {i} ^ {D, P} = \frac {d _ {i , s}}{c}.\tag{17}
$$

## C. Problem Formulation

The total processing latency of the task generated by user i could be described as follows

$$
T _ {i} = \left(1 - \sum_ {s = 1} ^ {N _ {S}} a _ {i} ^ {s}\right) T _ {i} ^ {l} + \sum_ {s = 1} ^ {N _ {S}} \left(a _ {i} ^ {s} T _ {i} ^ {s}\right).\tag{18}
$$

In this paper, we take total latency optimization and maximum tolerable latency of different ground users into account. To improve the lower bound of the total latency for different users task while ensuring the total latency of each user not exceeding the threshold simultaneously, we define the latency satisfaction as the metric for quality of service. The latency satisfaction of user i is represented as

$$
\lambda_ {i} = \frac {T _ {i}}{D _ {i}}\tag{19}
$$

From the above analysis, the attributes of user i, including location, task size, and required CPU cycles, directly determine the latency $T _ { i }$ . Consequently, the diversity ofuser traffic distribution and the design of joint resource scheduling strategies further influence the latency satisfaction of different users. In this paper, the optimization objective is to minimize the maximum latency satisfaction among all users, and the corresponding optimization problem is formulated as

$$
\mathcal {P} _ {0}: \min _ {\mathbf {A}, X _ {s, i} ^ {t}, f _ {s, i} ^ {S}} \max \lambda_ {i}\tag{20}
$$

$$
\text { s.t. } \quad C 1: \sum_ {i \in \mathcal {I}} X _ {s, i} ^ {t} = N _ {K}, \forall s \in \mathcal {S},\tag{20a}
$$

$$
C 2: \sum_ {i = 1} ^ {N _ {I}} f _ {s, i} ^ {S} \leq f _ {m a x}, \forall s \in \mathcal {S},\tag{20b}
$$

$$
C 3: f _ {s, i} ^ {S} \geq 0, \forall s \in \mathcal {S}, \forall i \in \mathcal {I},\tag{20c}
$$

$$
C 4: \lambda_ {i} \leq 1, \forall i \in \mathcal {I},\tag{20d}
$$

$$
C 5: \sum_ {s = 1} ^ {S} a _ {i} ^ {s} \leq 1, \forall i \in \mathcal {I},\tag{20e}
$$

$$
C 6: a _ {i} ^ {s}, X _ {s, i} ^ {t} \in \{0, 1 \}, \forall s \in \mathcal {S}, \forall i \in \mathcal {I},\tag{20f}
$$

where $f _ { m a x }$ is the computing capability of LEO satellites. C1 constrains the number of beams that can be illuminated simultaneously by each satellite. C2 stipulates the maximum computation resource allocated to users. C3 represents the amount of computation resource allocated to arbitrary user can not be negative. C4 constrains total latency for each user. C5 represents that each user can select only one satellite as its access satellite. C6 indicates the binary optimization variables. Note that, to guarantee that $T _ { i }$ does not exceed the maximum tolerable latency of the computing task for arbitrary user, we should have $T _ { i } \leq D _ { i } , \forall i \in \mathcal { I }$ . Since $D _ { i } > 0$ , dividing both sides of the inequality by $D _ { i }$ yields $\lambda _ { i } \leq 1$ for all i, which corresponds to the constraint C4 in the optimization problem $\mathcal { P } _ { 0 }$

## IV. JOINT BEAM HOPPING AND COMPUTING OFFLOADING STRATEGY

Given the constraints associated with the binary variables $X _ { s , i } ^ { t }$ and $a _ { i } ^ { s } .$ , coupled with the continuous variable $f _ { s , i } ^ { S }$ , problem $\mathcal { P } _ { 0 }$ is a non-linear mixed integer optimization problem. Additionally, due to the presence of SINR introduced in Section III-A, problem $\mathcal { P } _ { 0 }$ also exhibits non-convex characteristics. Moreover, if an user offloads tasks to the SMEC network, the user must select the most suitable access satellite. And once ground users decide to offload their tasks to LEO satellites, these satellites will promptly reserve computation resources for pending tasks. While for a given task, the time slots available for uplink and downlink transmissions can only be confirmed after determining the BHTP, which is essential for latency calculations. As the interdependencies among the multiple optimization variables in ${ \mathcal { P } } _ { 0 } .$ , solving this problem can be challenging. Analyzing the characteristics of $\mathcal { P } _ { 0 }$ , we have identified that if the BHTP is determined, the objective function of $\mathcal { P } _ { 0 }$ can be obtained by finding the joint optimal scheme of computing offloading and computation resource allocation. Then, $\mathcal { P } _ { 0 }$ can be divided into two sub-problems: 1) BHTP design, and 2) joint computing offloading and computation resource allocation. The detailed procedure will be presented in the following sections.

## A. Joint Computing Offloading and Computation Resource Allocation

Assuming that $X _ { s , i } ^ { t }$ is fixed in $\mathcal { P } _ { 0 }$ , the problem of joint computing offloading and computation resource allocation can be formulated as

$$
\mathcal {P} _ {1}: \min _ {\mathbf {A}, f _ {s, i} ^ {S}} \max \lambda_ {i}\tag{21}
$$

$$
\begin{array}{l} \text { s   .   t   . } C 2 - C 6. \end{array}\tag{21a}
$$

To solve $\mathcal { P } _ { 1 }$ , we relax the binary variable $a _ { i } ^ { s }$ into continuous variables $0 \leq a _ { i } ^ { s } \leq 1$ . The retransformed problem $\widetilde { \mathcal { P } _ { 1 } }$ is formulated as

$$
\widetilde {\mathcal {P} _ {1}}: \min _ {\mathbf {A}, f _ {s, i} ^ {s}} \max \lambda_ {i}\tag{22}
$$

$$
\text { s.t. } C 2 - C 5,\tag{22a}
$$

$$
0 \leq a _ {i} ^ {s} \leq 1.\tag{22b}
$$

Solving the non-convex multivariable problem $\widetilde { \mathcal { P } _ { 1 } }$ for its global optimal solutions directly poses a formidable computational challenge due to its high complexity. To address this issue efficiently, the BCD algorithm is employed to solve the problem, whose main idea is to fix the other variables in each iteration and make a decision on a single optimization variable [41]. The BCD algorithm effectively breaks down the original joint multivariate nonconvex problem into simpler components. This decomposition allows us to handle the concavity and solution process of the univariate subproblems independently, ultimately reducing the overall complexity of solving the problem. In the subsequent sections, we will provide a detailed exposition of the BCD algorithm based approach to solve $\widetilde { \mathcal { P } _ { 1 } }$ , offering insights into the specific techniques and methodologies employed to efficiently navigate the intricacies of this optimization problem.

1) Computing Offloading: According to (10), (11), (14)– (19), $\lambda _ { i }$ can be denoted as

$$
\lambda_ {i} = \frac {O _ {i}}{D _ {i} f _ {i} ^ {l}} + \sum_ {s = 1} ^ {N _ {S}} (a _ {i} ^ {s} \varsigma_ {i, s})\tag{23}
$$

where $\varsigma _ { i , s }$ is calculated by

$$
\varsigma_ {i, s} = \frac {1}{D _ {i}} \left(\frac {M _ {i}}{C _ {i} ^ {B H}} + 2 \frac {d _ {i , s}}{c} + \frac {O _ {i}}{f _ {s , i} ^ {S}} + T _ {i} ^ {D, W} - \frac {O _ {i}}{f _ {i} ^ {l}}\right).\tag{24}
$$

Then, with known $X _ { s , i } ^ { t }$ and $f _ { s , i } ^ { S }$ , the computing offloading problem is formulated as

$$
\mathcal {P} _ {2}: \min _ {\mathbf {A}} \max \frac {O _ {i}}{D _ {i} f _ {i} ^ {l}} + \sum_ {s = 1} ^ {N _ {S}} (a _ {i} ^ {s} \varsigma_ {i, s})\tag{25}
$$

$$
\text { s.t. } C 4, C 5, 0 \leq a _ {i} ^ {s} \leq 1,\tag{25a}
$$

Next, we introduce an auxiliary variable $\gamma$ which represents the upper bound of $\begin{array} { r } { \frac { O _ { i } } { D _ { i } f _ { i } ^ { l } } + \sum _ { s = 1 } ^ { N _ { S } ^ { \bf { \nu } } } ( a _ { i } ^ { s } \varsigma _ { i , s } ) } \end{array}$ . Since $\gamma = \operatorname* { m a x } _ { i } \lambda _ { i }$ and $\lambda _ { i } \leq 1$ for all i, we have $\gamma \leq 1$ . Then, $\mathcal { P } _ { 2 }$ can be convexified as

$$
\widetilde {\mathcal {P} _ {2}}: \min _ {\mathbf {A}} \gamma\tag{26}
$$

$$
\mathrm{s.t.} \frac {O _ {i}}{D _ {i} f _ {i} ^ {l}} + \sum_ {s = 1} ^ {N _ {S}} (a _ {i} ^ {s} \varsigma_ {i, s}) \leq \gamma ,\tag{26a}
$$

$$
\gamma \leq 1\tag{26b}
$$

$$
C 5, 0 \leq a _ {i} ^ {s} \leq 1.\tag{26c}
$$

$\widetilde { \mathcal { P } _ { 2 } }$ is a convex optimization problem, which indicates that we can solve it with CVX and bisection method [42]. The details are shown in Algorithm 1, where the lower bound of $\gamma$ can be initialized to 0 and the upper bound of $\gamma$ can be initialized to 1.

2) Computation Resource Allocation: Similar to the analysis of computing offloading problem, $\lambda _ { i }$ can be denoted as

$$
\lambda_ {i} = \psi_ {i, s} + \sum_ {s = 1} ^ {N _ {S}} \frac {a _ {i} ^ {s} O _ {i}}{D _ {i} f _ {s , i} ^ {S}}\tag{27}
$$

where $\psi _ { i , s }$ can be calculated by

$$
\psi_ {i, s} = \frac {O _ {i}}{D _ {i} f _ {i} ^ {l}} + \sum_ {s = 1} ^ {N _ {S}} \frac {a _ {i} ^ {s}}{D _ {i}} \left(\frac {M _ {i}}{C _ {i} ^ {B H}} + 2 \frac {d _ {i , s}}{c} + T _ {i} ^ {D, W} - \frac {O _ {i}}{f _ {i} ^ {l}}\right)\tag{28}
$$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 1: Computing Offloading.
1: Initialize set  $[\alpha_{l}, \alpha_{u}]$  for  $\gamma$ ;
2: repeat
3:  $\gamma \leftarrow \frac{\alpha_{l} + \alpha_{u}}{2}$ ;
4: Solve  $\widetilde{P}_{2}$  with CVX;
5: if  $\widetilde{P}_{2}$  is feasible then
6:  $\alpha_{u} \leftarrow \gamma$ ;
7: else
8:  $\alpha_{l} \leftarrow \gamma$ ;
9: end
10: until convergence
11: Solve  $\widetilde{P}_{2}$  with  $\gamma$  obtained above
</div>

Then, with fixed $X _ { s , i } ^ { t }$ and A, the computation resource allocation problem is given by

$$
\mathcal {P} _ {3}: \min _ {f _ {s, i} ^ {S}} \max \psi_ {i, s} + \sum_ {s = 1} ^ {N _ {S}} \frac {a _ {i} ^ {s} O _ {i}}{D _ {i} f _ {s , i} ^ {S}}\tag{29}
$$

$$
\mathrm{s.t.} C 2 - C 4,\tag{29a}
$$

Introduce an auxiliary variable ε denoting the upper bound of $\begin{array} { r } { \psi _ { i , s } + \sum _ { s = 1 } ^ { N _ { S } } \frac { a _ { i } ^ { s } O _ { i } } { D _ { i } f _ { s , i } ^ { S } } } \end{array}$ . Since $\varepsilon = \operatorname* { m a x } _ { i } \lambda _ { i }$ and $\lambda _ { i } \leq 1$ for all i, we have $\varepsilon \leq 1$ . Then, $\mathcal { P } _ { 3 }$ can be convexified as

$$
\widetilde {\mathcal {P} _ {3}}: \min _ {f _ {s, i} ^ {S}} \varepsilon\tag{30}
$$

$$
\mathrm{s.t.} \psi_ {i, s} + \sum_ {s = 1} ^ {N _ {S}} \frac {a _ {i} ^ {s} O _ {i}}{D _ {i} f _ {s , i} ^ {S}} - \varepsilon \leq 0, \forall i \in \mathcal {I},\tag{30a}
$$

$$
C 2, C 3, \varepsilon \leq 1,\tag{30b}
$$

Lemma $\begin{array} { r l } { I \colon } & { { } \widetilde { \mathcal { P } _ { 3 } } } \end{array}$ is a convex optimization problem.

Proof: Please refer to Appendix A.

$\widetilde { \mathcal { P } _ { 3 } }$ is a convex optimization problem, and we can solve it with CVX and bisection method. The details of computation resource allocation strategy are shown in Algorithm 2, where the lower bound of ε can be initialize to 0 and the upper bound of ε can be initialize to 1.

Based on Algorithms 1 and 2, we present a BCD-based algorithm for joint computing offloading and computation resource allocation, whose details are shown in Algorithm 3. Note that, as $\widetilde { \mathcal { P } _ { 2 } }$ and $\widetilde { \mathcal { P } _ { 3 } }$ are convex optimization problems, the BCD algorithm  ensures convergence to a unique global optimal solution for $\widetilde { \mathcal { P } _ { 1 } }$ thereby yielding the optimal $a _ { i } ^ { s }$ and $f _ { s , i } ^ { S }$ of the relaxed problem $\widetilde { \mathcal { P } _ { 1 } }$ . Then, Steps 7–17 of Algorithm 3 can restore the final 0–1 offloading decision based on the descending order of the users optimal offloading ratios obtained by BCD.

## B. BHTP Design

For arbitrary BTHP, the jointly optimal solutions for the computing offloading and computation resource allocation subproblem can be obtained through Algorithm 3 presented in

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 2: Computation Resource Allocation.
1: Initialize set  $[\beta_{l}, \beta_{u}]$  for  $\varepsilon$ ;
2: repeat
3:  $\varepsilon \leftarrow \frac{\beta_{l} + \beta_{u}}{2}$ ;
4: Solve  $\widetilde{P_{3}}$  with CVX;
5: if  $\widetilde{P_{3}}$  is feasible then
6:  $\beta_{u} \leftarrow \varepsilon$ ;
7: else
8:  $\beta_{l} \leftarrow \varepsilon$ ;
9: end
10: until convergence
11: Solve  $\widetilde{P_{3}}$  with  $\varepsilon$  obtained above
</div>

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 3: BCD Based Joint Selection Of Tasks Offloading And Computation Resource Allocation.

1: Set periodic BHTP  $[X^{1}, X^{2}, \ldots, X^{j}, \ldots, X^{N_{w}}]$ ;
2: Set A and  $f_{s,i}^{S}$  to a feasible value;
3: repeat
4: Update  $f_{s,i}^{S}$  by using Algorithm 2 with given A;
5: Update A by using Algorithm 1 with given  $f_{s,i}^{S}$ ;
6: until convergence
7: for  $i = 1, 2, \ldots, I$  do
8: Set  $S' = S$ ;
9: repeat
10: Find the maximum  $a_{i}^{\widetilde{s}}, \forall\widetilde{s} \in S'$  from the components of set  $a_{i}$ ;
11: if  $a_{i}^{\widetilde{s}} &gt; 0$  then
12: Set  $a_{i}^{\widetilde{s}} = 1$  and  $a_{i}^{s} = 0$  for others  $s \in S \setminus \{\widetilde{s}\}$ ;
13:  $S' \leftarrow S' \setminus \{\widetilde{s}\}$ ;
14: else
15: Set  $a_{i}^{s} = 0$  for all  $s \in S$ ;
16: end
17: until constraints C1 - C6 hold
18: end
</div>

Section IV-A. The subsequent analysis focuses on the relationship between the BHTP design and the joint optimization of the original problem.

Lemma 2: Suppose $\left( X _ { s , i } ^ { t } \right) ^ { * }$ is the optimal BHTP for the original problem $\mathcal { P } _ { 0 }$ . When fixing $\left( X _ { s , i } ^ { t } \right) ^ { * }$ , the jointly optimal solutions $\mathbf { A } ^ { * }$ and $\left( f _ { s , i } ^ { S } \right) ^ { * }$ for the joint computing offloading and computation resource allocation sub-problem are also optimal for the original problem $\mathcal { P } _ { 0 }$

Proof: Please refer to Appendix B.

Thus, the joint optimal solution of $\mathcal { P } _ { 0 }$ can be obtained as long as the optimal BHTP is determined. To solve the BHTP design problem efficiently, this paper adopts an alternative approach. Specifically, the BHTP design problem is modeled as a matching problem, and we propose a matching theory based periodic BHTP design algorithm to solve the BHTP design problem. Note that given any specific BHTP, the values of the other two crucial optimization variables a<sub>i</sub> and $f _ { s , i } ^ { S }$ can be systematically determined through the utilization of Algorithm 3.

The BHTP design entails both the allocation of time slots to individual cells within a BHP and the assignment of satellites to illuminate each cell at the corresponding time slots. Let $\mathcal { V } = \{ v _ { i } ^ { s } | v _ { i } ^ { s } = s N _ { I } + i , \in \mathcal { I } , s \in \mathcal { S } \}$ denote the set of satelliteground cell associations, where the superscript s represents that satellite s illuminates ground cell i. The ensemble of individual time slots within a BHP is formally represented as $\mathcal { I } =$ $\{ J _ { t } | J _ { t } = t , t = 1 , 2 , . . . N _ { w } \}$ . Specify that each ground cell has the potential to be associated with multiple time slots, and each time slot can be matched with a maximum of $N _ { K }$ cells for a single satellite at most. Consequently, the BHTP design problem can be formulated as a many-to-many matching problem [43].

Definition 1: A matching Ω is defined as a function: $\nu  \mathcal { I }$ such that for all $v _ { i } ^ { s } \in \mathcal { V }$ and $J _ { t } \in \mathcal { I }$ 1) $\Omega ( v _ { i } ^ { s } ) \in \mathcal { I } ;$ 2) $\Omega ( J _ { t } ) \in \mathcal { V } ;$ 3) $\begin{array} { r } { \sum _ { i = 1 } ^ { I } | \Omega ( J _ { t } ) | \leq N _ { K } , \forall J _ { t } \in \mathcal { I } , \forall s \in \mathcal { S } ; } \end{array}$ 4) $v _ { i } ^ { s } \in \Omega ( J _ { t } )$ if and only if $J _ { t } \in \Omega ( v _ { i } ^ { s } )$ In this matching game, each $v _ { i } ^ { s }$ prefers the $J _ { t }$ that offers higher throughput, thereby minimizing the uplink transmission latency for ground users. Besides, each $J _ { t }$ prefers the $v _ { i } ^ { s }$ that yields higher throughput under the same time slot allocation. Thus, the preference of $v _ { i } ^ { s }$ under matching Ω is expressed as

$$
\mathcal {U} _ {i, s} ^ {V} (\Omega) = C _ {i} ^ {t}.\tag{31}
$$

If $( v _ { i } ^ { s } , J _ { t } ) \in \Omega$ , it can be obtained that $X _ { s , i } ^ { t } = 1$ . Besides, the preference of $J _ { t }$ under matching Ω is expressed as

$$
\mathcal {U} _ {t} ^ {J} (\Omega) = C _ {i} ^ {t}.\tag{32}
$$

The preference of time slot $J _ { t }$ is determined by the achievable capacity of user i when ground cell i is illuminated by satellite s at $J _ { t ^ { \prime } } { \mathrm { t h } }$ time slot in a BHP. Moreover, since each user can only access to one satellite, illuminating a cell by multiple satellites at the same time slot does not enhance the capacity. To avoid this redundant illumination, we impose that the preference of $J _ { t }$ matching with $v _ { i } ^ { s ^ { \prime } }$ is 0 for any $s ^ { \prime } \neq s$ when $v _ { i } ^ { s }$ is matched to $J _ { t } .$ . Moreover, the design of BHTP must ensure that $C 1 \sim$ C6 are satisfied, among which C1 and C6 are directly related to the design process of BHTP. To satisfy C1, we impose that the preference of $J _ { t }$ matching with $v _ { i } ^ { s }$ is 0 for any $s \in S$ if $\textstyle \sum _ { i ^ { \prime } \in \mathbb { Z } , i ^ { \prime } \not = i } X _ { s , i ^ { \prime } } ^ { t } = N _ { K }$ , while C6 is fulfilled by setting $X _ { s , i } ^ { t }$ to either 0 or 1.

Presenting $J _ { t } \succ _ { v _ { i } ^ { s } } J _ { t ^ { \prime } }$ , it indicates that the preference of $v _ { i } ^ { s }$ for $J _ { t }$ is greater than that of $v _ { i } ^ { s }$ for $J _ { t ^ { \prime } }$ . Similarly, the notation $v _ { i } ^ { s } \succ J _ { t } v _ { i ^ { \prime } } ^ { s ^ { \prime } }$ implies that the preference of $J _ { t }$ for $v _ { i } ^ { s }$ is greater than that of $J _ { t }$ for $v _ { i ^ { \prime } } ^ { s ^ { \prime } }$ [44]. Based on preferences, each $J _ { t }$ and $v _ { i } ^ { s }$ can set their preference lists in descending order. Note that, since data transmission can only occur when a ground cell is illuminated, increasing the quantity of matched time slots leads to more opportunities for data transmission. Consequently, ground cells tend to be matched with as many time slots as possible.

However, the preference of arbitrary $v _ { i } ^ { s }$ depends not only on the matched time slot, but also on the matching results of other satellite-ground cell associations. Co-channel interference from different ground cells also has an impact on utilities. To address the inter-dependence known as peer effects [45], swap operations are introduced between satellite-ground cell associations to exchange their matched time slots. To efficiently determine the optimal matching policy, we adopt swap operations between different time slots and the ground cells associated with a single satellite, which reduces time complexity.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 4: JBHCO-MB.

1: Initialize the scenario parameters; iteration index:
n = 0; maximum number:  $N_{max}$ ;

2: Each  $v_{i}^{s} \in V$  and  $J_{t} \in J$  construct their preference lists;

3: repeat

4: Each  $v_{i}^{s}$  submits a proposal to its most preferred  $J_{t}$ ;

5: Each  $J_{t}$  keeps the most preferred  $v_{i}^{s}$ ;

6: Calculate  $U_{i,s}^{V}$  and  $U_{t}^{J}$  for all  $v_{i}^{s}$  and  $J_{t}$ ;

7: Update preference lists of each  $v_{i}^{s} \in V$  and  $J_{t} \in J$ 

8: until complete the BHTP design

9: Find optimal A and  $f_{s,i}^{S}$  for  $\Omega$  by utilizing Algorithm 3;

10: Calculate  $\mathcal{G}(\Omega)$ ;

11: repeat

12: Randomly select  $J_{t}$  and  $J_{t'}$  for a random satellite under matching state  $\Omega$ ;

13: Find optimal A and  $f_{s,i}^{S}$  for  $\Omega_{i,i'}^{t,t'}$  by utilizing Algorithm 3;

14:  $\Omega \leftarrow \Omega_{i,i'}^{t,t'}$  if ( $J_{t}, J_{t'}$ ) is a swap-blocking pair. Else, keep the current matching strategy;

15: until  $\mathcal{G}(\Omega) - \mathcal{G}(\Omega_{i,i'}^{t,t'}) &lt; \widetilde{\varepsilon}$
</div>

Definition 2: Denote $\mathcal { V } _ { t } ^ { s } = \{ v _ { i } ^ { s } | v _ { i } ^ { s } \in \Omega ( J _ { t } ) \cap \mathcal { V } ^ { s } \}$ , where $\mathcal { V } ^ { s } = \{ v _ { i } ^ { s } | i = 1 , 2 , . . . , N _ { I } \}$ represents the set of ground cells associated with satellite s. Then, given a specific matching Ω with $v _ { i } ^ { s } \in \mathcal { V } _ { t } ^ { s }$ and $v _ { i ^ { \prime } } ^ { s } \in \mathcal { V } _ { t ^ { \prime } } ^ { s }$ , a swap matching $\Omega _ { i , i ^ { \prime } } ^ { t , t ^ { \prime } }$ is presented as

$$
\begin{array}{c} \Omega_ {i, i ^ {\prime}} ^ {t, t ^ {\prime}} = \left\{\Omega \backslash \left\{ \begin{array}{l} \{(v _ {i} ^ {s}, J _ {t})   | v _ {i} ^ {s} \in \mathcal {V} _ {t} ^ {s} \} \\ \cup \{(v _ {i ^ {\prime}} ^ {s}, J _ {t ^ {\prime}})   | v _ {i ^ {\prime}} ^ {s} \in \mathcal {V} _ {t ^ {\prime}} ^ {s} \} \end{array} \right\} \right\} \\ \cup \left\{ \begin{array}{l} \{(v _ {i} ^ {s}, J _ {t ^ {\prime}})   | v _ {i} ^ {s} \in \mathcal {V} _ {t} ^ {s} \} \\ \cup \{(v _ {i ^ {\prime}} ^ {s}, J _ {t})   | v _ {i ^ {\prime}} ^ {s} \in \mathcal {V} _ {t ^ {\prime}} ^ {s} \} \end{array} \right\} \end{array}\tag{33}
$$

Definition 3: For an arbitrary satellite s, consider $\mathcal { V } _ { t } ^ { s }$ and $\mathcal { V } _ { t ^ { \prime } } ^ { s }$ are the sets of matched cells corresponding to $J _ { t }$ and $J _ { t ^ { \prime } : }$ respectively. Given a specific matching Ω with $v _ { i } ^ { s } \in \mathcal { V } _ { t } ^ { s }$ and $v _ { i ^ { \prime } } ^ { s } \in$ $\mathcal { V } _ { t ^ { \prime } } ^ { s } , \left( J _ { t } , J _ { t ^ { \prime } } \right)$ is a swap-blocking pair if and only if

$$
\Omega_ {i, i ^ {\prime}} ^ {t, t ^ {\prime}} \text {   satisfies   constraints   C1   -   C6;   }\tag{34}
$$

$$
\mathcal {G} (\Omega) > \mathcal {G} \left(\Omega_ {i, i ^ {\prime}} ^ {t, t ^ {\prime}}\right).\tag{35}
$$

where G(Ω) is calculated by

$$
\mathcal {G} (\Omega) = \min \max \lambda_ {i}.\tag{36}
$$

Based on swap matching, a periodic BHTP design algorithm is employed to deal with peer effects via random swaps, namely, the matching theory and BCD algorithm-based joint beam hopping and computing offloading (JBHCO-MB) algorithm. The details are shown in Algorithm 4, where $\widetilde { \varepsilon }$ is the prescribed accuracy.

The JBHCO-MB algorithm first constructs an initial solution and subsequently applies a swap operation to explore potentially better strategies, thereby yielding a locally optimal solution [43], [46]. Since a swap-blocking pair must satisfy all constraints while enhancing the optimization objective, the swap operation is able to generate improved solutions. Note that the judgment condition of “complete the BHTP design” in Algorithm 4 means that each satellite has explicitly designated the $N _ { K }$ cells to be illuminated for each time slot in the BH window $N _ { w }$

## C. Complexity Analysis

Firstly, we analyze the complexity of BCD operation. For linear programming problem $\mathcal { P } _ { 2 }$ , the number of variables is $N _ { S } N _ { I }$ and the total number of constraints is $N _ { S } N _ { I } + N _ { S } +$ $2 N _ { I } + 1$ . Thus, the complexity of computing offloading is $O ( ( N _ { S } N _ { I } ) ^ { 2 } ( N _ { S } N _ { I } + N _ { S } + 2 N _ { I } + 1 ) \log ( \varepsilon _ { A } ) )$ , where $\varepsilon _ { A }$ is the prescribed accuracy [47]. For the convex problem $\mathcal { P } _ { 3 }$ with sum of reciprocals constraints, it can be solved by interior point method in CVX toolbox. By solving $\mathcal { P } _ { 3 }$ one by one for all satellites, the overall complexity of problem $\mathcal { P } _ { 3 }$ amounts to ${ \cal O } ( N _ { I } { } ^ { 3 . 5 } N _ { S } \log ( 1 / \varepsilon _ { A } ) )$ [46], [48]. Thus, the complexity of computation resource allocation is $O ( N _ { I } { } ^ { 3 . 5 } N _ { S } ( \log ( \bar { 1 } / \varepsilon _ { A } ) ) ^ { 2 } )$ Consequently, the total complexity of the BCD operation is

$$
O \binom{N _ {1} ((N _ {S} N _ {I}) ^ {2} (N _ {S} N _ {I} + N _ {S} + 2 N _ {I} + 1)}{+ N _ {I} ^ {3. 5} N _ {S} \log (1 / \varepsilon_ {A})) \log (1 / \varepsilon_ {A})}\tag{37}
$$

where $N _ { 1 }$ is the iteration number of BCD.

Then, let us consider the complexity related to matching operation. Owing to Quik Sort ordering operations and performances calculation for all $v _ { i } ^ { s }$ and $J _ { t } ,$ , the complexity of a single matching operation is $O ( N _ { w } N _ { S } N _ { I } \log ( N _ { w } ) +$ $N _ { w } N _ { S } N _ { I } \log ( N _ { S } N _ { I } ) ) = O ( N _ { w } N _ { S } N _ { I } \log ( N _ { w } N _ { S } N _ { I } ) )$

Consequently, the total complexity of the matching operation is $O ( N _ { w } { } ^ { 2 } N _ { S } { } ^ { 2 } N _ { K } N _ { I } \log ( N _ { w } N _ { S } N _ { I } ) )$ ), and the overall complexity of Algorithm 4 can be represented as

$$
O \left( \begin{array}{c} N _ {w} ^ {2} N _ {S} ^ {2} N _ {K} N _ {I} \log (N _ {w} N _ {S} N _ {I}) \\ + (1 + N _ {\max}) (N _ {1} \log (1 / \varepsilon_ {A}) \\ ((N _ {S} N _ {I}) ^ {2} (N _ {S} N _ {I} + N _ {S} + N _ {I} + 1) \\ + N _ {I} ^ {3. 5} N _ {S} \log (1 / \varepsilon_ {A})) \end{array} \right)\tag{38}
$$

where $N _ { m a x }$ denotes the number of swaps. When $N _ { S } , N _ { I }$ • $N _ { m a x } \gg 1$ , the complexity of the JBHCO-MB algorithm can be reduced to the order of

$$
O \binom{N _ {w} ^ {2} N _ {S} ^ {2} N _ {K} N _ {I} \log (N _ {w} N _ {S} N _ {I}) + N _ {\max} N _ {1}}{\log (1 / \varepsilon_ {A}) \left((N _ {S} N _ {I}) ^ {3} + N _ {I} ^ {3. 5} N _ {S} \log (1 / \varepsilon_ {A})\right)}\tag{39}
$$

## V. NUMERICAL RESULT

## A. Simulation Setup

The performance of the proposed JBHCO-MB algorithm is evaluated in this section. If we regard arbitrary satellite and its neighboring four satellites as a sub-network, each satellite of the LEO satellite network can manage its sub-network resources and provide computing services for ground users in parallel [49]. Thus, this paper employs a compact satellite network with 5 satellites to alleviate the complexity of simulation. Indeed, the

TABLE II SYSTEM PARAMETERS

<table><tr><td>Parameter</td><td>Value</td></tr><tr><td>Number of satellites  $N_S$ </td><td>5</td></tr><tr><td>Number of ground cells  $N_I$ </td><td>25</td></tr><tr><td>The maximum beams for each satellite  $N_K$ </td><td>4</td></tr><tr><td>Satellite altitude (km)</td><td>1200</td></tr><tr><td>3 dB beamwidth (deg)</td><td>1.7647</td></tr><tr><td>The radius of antenna&#x27;s circular aperture each satellite (m)</td><td>0.165</td></tr><tr><td>The maximum Rx gain  $G_{rx}^{max}$  (dBi)</td><td>38.5</td></tr><tr><td>Noise density for Ka-band communications  $\sigma^2$  (dBm/Hz)</td><td>-174</td></tr><tr><td>Transmit power of each user  $P_u$  (W)</td><td>2</td></tr><tr><td>Tx antenna gain (dBi)</td><td>43.2</td></tr><tr><td>Ka Band  $f_c$  (GHz)</td><td>30</td></tr><tr><td>System bandwidth (GHz)</td><td>0.4</td></tr><tr><td>Computing capacity of LEO satellite  $f_{max}$  (GC/s)</td><td>5</td></tr><tr><td>Local computing capacity  $f_i^l$  (GC/s)</td><td>1</td></tr><tr><td>Number of CPU cycles for processing one bit (cycle)</td><td>100</td></tr><tr><td>Data size of tasks  $M_i$  (Mbit)</td><td>5 ~ 10</td></tr><tr><td>BH window  $N_w$ </td><td>8</td></tr><tr><td>Time slot duration (ms)</td><td>2</td></tr></table>

JBHCO-MB algorithm proposed in this paper is applicable to any LEO satellite network topology. The height of satellites is 1200 km. Moreover, Ka-band is adopted in this paper, and the system bandwidth is 0.4 GHz. The number of ground cells is 25, and each satellite is capable of supporting up to 4 beams. According to the 3GPP reports, the 3 dB beam angle of LEO satellites is set to 1.7647<sup>◦</sup>, and the radius of antenna’s circular aperture for each satellite is 0.165 m [50]. $G _ { \mathrm { m a x } } ^ { r x }$ is 38.5 dBi, and noise density is -174dBm/Hz. Besides, $P _ { u }$ is 2 W [27], and the transmission antenna gain is set to 43.2 dBi. M is 5∼10 Mbit, and the number of CPU cycles for processing one bit is 100 cycle. $f _ { i } ^ { l }$ is set to 1 Gcycles/s. Moreover, $f _ { m a x }$ is 5 Gcycles/s, and the time slot duration is 2 ms. Table II provides a summary of the parameter settings.

## B. Simulation Result Analysis

To evaluate the performance of the JBHCO-MB algorithm, the following three algorithms are proposed for comparison.

1) Polling Scheme and BCD Algorithm-Based Joint Beam Hopping and Computing Offloading (JBHCO-PB) Algorithm: Refer from [28], [29] and [17]. For JBHCO-PB, polling strategy is used for periodic BHTP design, in which each satellite illuminates the cells yielding the maximum capacity. The offloading problem is solved via BCD algorithm.

2) Computing Locally (CL): For CL, each computing task generated by ground user is processed locally.

3) Polling Scheme and Greed-Based Joint Beam Hopping and Computing Offloading (JBHCO-PG) Algorithm: For

![](images/36887035aa487cec9d1baef43d00906546b6f70f076831b5a18bd21c5250a8ee.jpg)

![](images/0343cd692f894bb49ef936ec0cd594b46d2c270aa4b116abc41ad7f04f999ed7.jpg)  
(a)  
(b)  
Fig. 2. Convergence curves of BCD and JBHCO-MB. (a) Convergence curves of BCD. (b) Convergence curves of JBHCO-MB.

![](images/2d6214fc5b6c183ac62736b90ed1da15f6fdbeb302b94b39d0fb387e99f9a8b2.jpg)  
The computing capability of each ground user (Gcycles/s)  
Fig. 3. The maximum $\lambda _ { i }$ for ground users versus different computing capability of each ground user.

JBHCO-PG, the greedy strategy is adopted for computing offloading, meaning tasks are always offloaded to satellites with considerable ability for processing [51]. The polling strategy derived from [17] is used for BHTP design.

In the simulation, $D _ { i }$ is set to 6 s. Fig. 2(a) and (b) demonstrates the convergence curves of BCD and JBHCO-MB, respectively. Fig. 2(a) shows that the curves corresponding to different simulation scenarios could converge within at most eight BCD iterations. In Fig. 2(b), we can find that in different simulation scenarios, the curves of JBHCO-MB almost all converge to a local optimum after 100 swaps. Accordingly, considering the trade-off between complexity and algorithmic performance, the number of swaps is set to 100 in the subsequent simulations.

In Fig. 3, we compare the maximum $\lambda _ { i }$ for ground users of the four algorithms versus different computing capability of each ground user $f _ { i } ^ { l }$ . Since the JBHCO-PG algorithm offloads all the task to LEO satellites for arbitrary user, the maximum computing latency of ground users will not decrease when $f _ { i } ^ { l }$ increases. The CL algorithm has worse effect than other algorithms when the computing capability of each ground user is less than 0.5 Gcycles/s. When $f _ { i } ^ { l }$ is 0.4 Gcycles/s, the maximum $\lambda _ { i }$ of CL increases by 49.72% compared to JBHCO-PG. However, the performance of CL algorithm improves and exceeds the performance of JBHCO-PG algorithm when $f _ { i } ^ { l }$ is larger than 0.7 Gcycles/s. When $f _ { i } ^ { l }$ is 0.8 Gcycles/s, the maximum $\lambda _ { i }$ of CL is reduced by 25.14% compared to JBHCO-PG. Meanwhile, the proposed JBHCO-MB algorithm shows the best performance to minimize the maximum $\lambda _ { i }$ for ground users, especially when the computing capability of each ground user is little. When $f _ { i } ^ { l }$ is 0.2 Gcycles/s, the maximum $\lambda _ { i }$ of JBHCO-MB is reduced by 78.36% compared to CL.

![](images/c191064f7a54973c105695482ab0d3929fea82d2e5e52f1b8d5bbaacc1005867.jpg)  
Fig. 4. The maximum $\lambda _ { i }$ for ground users versus different computing capability of each satellite.

Fig. 4 demonstrates the maximum $\lambda _ { i }$ for ground users of the four algorithms versus different computing capability of each satellite $f _ { m a x } .$ . Since the maximum $\lambda _ { i }$ of the CL scheme is related to the size of task and the computing capability of each user, the computing latency will not decrease as $f _ { m a x }$ increases. When $f _ { m a x }$ is smaller than 8 Gcycles/s, the performance of CL algorithm is superior to that of JBHCO-PG algorithm. For example, when $f _ { m a x }$ is 7 Gcycles/s, the maximum $\lambda _ { i }$ of CL is reduced by 18.32% compared to JBHCO-PG. While when f<sub>max</sub> is larger than 9 Gcycles/s, the performance of JBHCO-PG algorithm exceeds that of CL algorithm. For example, when $f _ { m a x }$ is 13 Gcycles/s, the maximum $\lambda _ { i }$ of JBHCO-PG is reduced by 28.92% compared to CL. Moreover, the proposed JBHCO-MB algorithm presents smaller maximum $\lambda _ { i }$ for ground users than JBHCO-PB, CL and JBHCO-PG.

In Fig. 5, we show the maximum $\lambda _ { i }$ for ground users versus different number of CPU cycles for processing one bit. The computation payload will increase as the number of CPU cycles for processing one bit increases, which means it will spend more time to process tasks. From the figure, the performances of JBHCO-PB and CL are similar. Moreover, the maximum $\lambda _ { i }$ for ground users of JBHCO-PG is the largest, which means that regardless of the situations, the performance of JBHCO-PG algorithm is always the worst. Especially when the number of CPU cycles for processing one bit is 350, the maximum $\lambda _ { i }$ of JBHCO-PG is 0.928, while the maximum $\lambda _ { i }$ of other algorithms is less than 0.6. For the proposed JBHCO-MB algorithm, it offers ground users two different offloading schemes and designs more suitable BHTP than JBHCO-PB algorithm. Thus, the more efficient offloading scheme can be adopted to process the computing task for each user. On average, the maximum $\lambda _ { i }$ of JBHCO-MB is reduced by 9.43% compared to JBHCO-PB, and the maximum $\lambda _ { i }$ of JBHCO-MB is reduced by 16.09% and 48.11% compared to CL and JBHCO-PG, respectively.

![](images/010c6cffae4929db1a65f0be34f2ffca7e334cff914e378ca001c7b6e9880c48.jpg)  
Fig. 5. The maximum $\lambda _ { i }$ for ground users versus different number of CPU cycles for processing one bit.

![](images/5b87b6060bb5deb0d2f8299244bd7b3561666e2eb8e4f2fa9ef608d1f40a8ccc.jpg)  
The data size of computing task for each ground user (Mbit)  
Fig. 6. The maximum $\lambda _ { i }$ for ground users versus different data size of computing task for each ground user.

Fig. 6 shows the maximum $\lambda _ { i }$ for ground users versus different data size of computing task for each ground user. The total computing latency will increase as the data size of computing task for each ground user increases. The maximum $\lambda _ { i }$ ofJBHCO-PG algorithm is the largest regardless of the size of the computing task for each ground user. From the figure, the performances of JBHCO-MB and JBHCO-PB are similar, while the performance of JBHCO-MB is always better than that of JBHCO-PB and CL. On average, the maximum $\lambda _ { i }$ of JBHCO-MB is reduced by 5.93% and 16.55% compared to JBHCO-PB and CL, respectively, and the maximum $\lambda _ { i }$ of JBHCO-MB is reduced by 50.69% compared to JBHCO-PG.

![](images/1c849231da82361c876f220333041b9e5fb84d327b91ce7175e1dce792af5e8c.jpg)  
Fig. 7. The maximum $\lambda _ { i }$ for ground users versus different system bandwidth.

Fig. 7 shows the maximum $\lambda _ { i }$ for ground users versus different system bandwidth of each ground user. Since the CL algorithm processes all the task locally, the maximum $\lambda _ { i }$ for ground users will not change when the system bandwidth increases. The JBHCO-PG algorithm has worse effect than other algorithms, and the effect of JBHCO-PG algorithm increases obviously when the system bandwidth is less than 0.2GHz. Moreover, the maximum $\lambda _ { i }$ of JBHCO-MB algorithm is the smallest regardless of the size of the system bandwidth. Especially when the system bandwidth is less than 0.4GHz, the proposed JBHCO-MB algorithm demonstrates a more significant performance improvement compared with the other algorithms. When the system bandwidth is 0.1GH $\scriptstyle [ z ,$ the maximum $\lambda _ { i }$ of JBHCO-MB is reduced by 12.48% and 15.73% compared to JBHCO-PB and CL, respectively, and the maximum $\lambda _ { i }$ ofJBHCO-MB is reduced by 56.28% compared to JBHCO-PG.

Fig. 8 presents the maximum $\lambda _ { i }$ for ground users versus different number of satellites. As $N _ { S }$ increasing, the system can provide more capacity and computation resources to ground users. Thus, the maximum $\lambda _ { i }$ of JBHCO-MB algorithm will decrease when $N _ { S }$ increases. Since the CL scheme does not cooperates with satellites, the computing latency will not change as $N _ { S }$ increases. The performances of JBHCO-MB and JBHCO-PB are similar. However, the maximum $\lambda _ { i }$ of JBHCO-MB algorithm is always smaller than that of JBHCO-PB algorithm. Through swap operations, the JBHCO-MB algorithm can find better BHTPs, which results in more capacity for ground users. On average, the maximum $\lambda _ { i }$ of JBHCO-MB is reduced by 3.68% compared to JBHCO-PB, and the maximum $\lambda _ { i }$ of JBHCO-MB is reduced by 15.27% and 60.93% compared to CL and JBHCO-PG, respectively.

Fig. 9 presents the maximum $\lambda _ { i }$ for ground users versus different number of ground cells. The performance of JBHCO-PG is worse than others algorithms. As more users offloads their tasks to satellites, the available resources of LEO satellites will become more constrained. By jointly leveraging MEC and local computing capacity, the JBHCO-MB and JBHCO-PB algorithm achieves better performance than CL and JBHCO-PG. Moreover, the maximum $\lambda _ { i }$ of JBHCO-MB is smaller than that of JBHCO-PB. Especially when the number of cells exceeds 25, the JBHCO-MB algorithm can employ a superior strategy that adapts to the demands of different cells. For example, when $N _ { I }$ is $^ { 3 1 }$ , the maximum $\lambda _ { i }$ of JBHCO-MB is reduced by 13.45% compared to JBHCO-PB. On average, the maximum $\lambda _ { i }$ of JBHCO-MB is reduced by 6.37% compared to JBHCO-PB, and the maximum $\lambda _ { i }$ of JBHCO-MB is reduced by 17.11% and 49.06% compared to CL and JBHCO-PG, respectively.

![](images/f7069a63d1ec725b47835531572fdd1f498c16231610241d83a2e54aba286546.jpg)  
Fig. 8. The maximum $. \lambda _ { i }$ for ground users versus different number of satellites.

![](images/bf6cfa0dbf83ed25ab5defcc9e10d4fafb7fb156291196188af938dc39242054.jpg)  
Fig. 9. The maximum $\lambda _ { i }$ for ground users versus different number of ground cells.

## VI. CONCLUSION

This paper investigates thejoint beam hopping and computing offloading problem in LEO satellite networks. To cope with the uneven distribution of user tasks, the beam hopping technology is introduced to enhance flexibility and resource utilization.

Targeting the minimization of the maximum total latency, we investigate the joint strategy of computing offloading, BHTP design and computation resource allocation. To solve the mixed integer programming problem effectively, we decompose the original problem into multiple sub-problems, and propose a BCD and matching theory based joint beam hopping and computing offloading algorithm. The effectiveness of the proposed JBHCO-MB algorithm is validated through simulation, showing clear advantages over baseline algorithms. In future work, we will investigate the joint beam hopping and computing offloading problem in integrated space-air-ground networks with cooperative computing across different nodes, and extend the system model to scenarios with multiple users within a single ground cell. The future work will focus on designing low-complexity algorithms that not only ensure system efficiency but also satisfy the heterogeneous service demands of users across different regions.

## APPENDIX A PROOF OF LEMMA 1

For a given $\varepsilon \leq 1$ , the constraints (16b) and (16c) are convex since the linear feature they have. To investigate the convexity of (30a), we denote $\begin{array} { r } { ( \psi _ { i , s } + \sum _ { s = 1 } ^ { N _ { S } } \frac { a _ { i } ^ { s } O _ { i } } { D _ { i } f _ { s , i } ^ { S } } - \overline { { \varepsilon } } ) } \end{array}$ as $g ( \mathbf { f } _ { i } )$ , where $\mathbf { f } _ { i } = ( f _ { 1 , i } ^ { S } , f _ { 2 , i } ^ { S } , . . . , f _ { S , i } ^ { S } )$ . Thus, the Hessian matrix of $g ( \mathbf { f } _ { i } )$ is

$$
\left[ \begin{array}{c c c c} \frac {2 a _ {i} ^ {s} O _ {i}}{D _ {i}} \big (f _ {1, i} ^ {S} \big) ^ {- 3} & 0 & \ldots & 0 \\ 0 & \frac {2 a _ {i} ^ {s} O _ {i}}{D _ {i}} \big (f _ {2, i} ^ {S} \big) ^ {- 3} & \ldots & 0 \\ 0 & 0 & \ldots & 0 \\ 0 & 0 & \ldots & \frac {2 a _ {i} ^ {s} O _ {i}}{D _ {i}} \big (f _ {S, i} ^ {S} \big) ^ {- 3} \end{array} \right]\tag{40}
$$

The Hessian matrix of $g ( \mathbf { f } _ { i } )$ is diagonal and the values of its elements are all greater than or equal to 0, which indicates that the matrix has non-negative eigenvalues. Since this matrix is a semi-positive definite matrix, $g ( \mathbf { f } _ { i } )$ is convex, $\mathrm { i . e . , } \widetilde { \mathcal { P } _ { 3 } }$ is a convex optimization problem.

## APPENDIX B PROOF OF LEMMA 2

Based on the analysis in Section IV-A, given that $\left( { X } _ { s , i } ^ { t } \right) ^ { * }$ is fixed, $\mathbf { A } ^ { * }$ and $\left( f _ { s , i } ^ { S } \right) ^ { * }$ are the jointly optimal solutions of the joint computing offloading and computation resource allocation sub-problem, i.e., $( \mathbf { A } ^ { * } , ( \bar { f } _ { s , i } ^ { S } ) ^ { * } )$ is the optimal solution of $\mathcal { P } _ { 1 }$

Next, we prove Lemma 2 by contradiction. Assume that there exists another feasible solution $( \widetilde { \mathbf { A } } , ( X _ { s , i } ^ { t } ) ^ { * } , \widetilde { f _ { s , i } ^ { S } } )$ of the original problem $\mathcal { P } _ { 0 }$  , which yields a smaller maximum $\lambda _ { i }$ than that of $\mathbf { \bar { \rho } } ( \mathbf { A } ^ { * } , ( X _ { s , i } ^ { t } ) ^ { * } , ( f _ { s , i } ^ { S } ) ^ { * } )$

Then, since $( \widetilde { \mathbf { A } } , ( X _ { s , i } ^ { t } ) ^ { * } , \widetilde { f _ { s , i } ^ { S } } )$ is a feasible solution of the problem ${ \mathcal { P } } _ { 0 } ,$ we can get that $( \widetilde { \mathbf { A } } , \widetilde { f _ { s , i } ^ { S } } )$ is also a feasible solution of $\mathcal { P } _ { 1 }$  . According to the given condition, we obtain that the optimal solution of $\mathcal { P } _ { 1 }$ is $\left( \mathbf { A } ^ { * } , ( f _ { s , i } ^ { S } ) ^ { * } \right)$ . As a result, we can get that $( \widetilde { \mathbf { A } } , ( X _ { s , i } ^ { t } ) ^ { * } , \widetilde { f _ { s , i } ^ { S } } )$ yields a smaller maximum $\lambda _ { i }$ than that of $( \mathbf { A } ^ { * } , ( X _ { s , i } ^ { t } ) ^ { * } , ( f _ { s , i } ^ { S } ) ^ { * } )$ , which contradicts the assumption. Thus, $( \mathbf { A } ^ { * } , ( X _ { s , i } ^ { t } ) ^ { * } , ( f _ { s , i } ^ { S } ) ^ { * } )$ is the optimal solution to the original problem $\mathcal { P } _ { 0 }$

## REFERENCES

[1] Q. Wang, X. Liang, H. Zhang, and L. Ge, “AoI-aware energy efficiency resource allocation for integrated satellite-terrestrial IoT networks,” IEEE Trans. Green Commun. Netw., vol. 9, no. 1, pp. 125–139, Mar. 2025.

[2] Y. Xu, T. Zhang, Y. Liu, D. Yang, L. Xiao, and M. Tao, “UAV-assisted MEC networks with aerial and ground cooperation,” IEEE Trans. Wireless Commun., vol. 20, no. 12, pp. 7712–7727, Dec. 2021.

[3] T. Zhang, Y. Xu, J. Loo, D. Yang, and L. Xiao, “Joint computation and communication design for UAV-assisted mobile edge computing in IoT,” IEEE Trans. Ind. Informat., vol. 16, no. 8, pp. 5505–5516, Aug. 2020.

[4] W. Feng et al., “Latency minimization of reverse offloading in vehicular edge computing,” IEEETrans. Veh. Technol., vol. 71, no. 5, pp. 5343–5357, May 2022.

[5] W. Feng, S. Lin, N. Zhang, G. Wang, B. Ai, and L. Cai, “Joint C-V2X based offloading and resource allocation in multi-tier vehicular edge computing system,” IEEE J. Sel. Areas Commun., vol. 41, no. 2, pp. 432–445, Feb. 2023.

[6] Y. Lyu, Z. Liu, R. Fan, C. Zhan, H. Hu, and J. An, “Optimal computation offloading in collaborative LEO-IoT enabled MEC: A multiagent deep reinforcement learning approach,” IEEE Trans. Green Commun. Netw., vol. 7, no. 2, pp. 996–1011, Jun. 2023.

[7] M. Jia, L. Zhang, J. Wu, Q. Guo, G. Zhang, and X. Gu, “Deep multiagent reinforcement learning for task offloading and resource allocation in satellite edge computing,” IEEE Internet Things J., vol. 12, no. 4, pp. 3832–3845, Feb. 2025.

[8] Q. Ren et al., “Resource allocation and slicing strategy for multiple services co-existence in wireless train communication network,” IEEE Trans. Wireless Commun., vol. 24, no. 1, pp. 401–414, Jan. 2025.

[9] S. Li, S. Lin, L. Cai, W. Li, and G. Zhu, “Joint resource allocation and computation offloading with time-varying fading channel in vehicular edge computing,” IEEE Trans. Veh. Technol., vol. 69, no. 3, pp. 3384–3398, Mar. 2020.

[10] Q. Ren et al., “Network slicing strategy for moving networks with imperfect train-to-ground downlink,” IEEE Trans. Commun., vol. 74, pp. 2064–2080, 2026.

[11] M. M. Rahman, M. Z. Hassan, J. H. Reed, and L. Liu, “Joint interference management and traffic offloading in integrated terrestrial and nonterrestrial networks,” IEEETrans. Commun., vol. 73, no. 8, pp. 6748–6763, Aug. 2025.

[12] G. Wang, F. Yang, J. Song, and Z. Han, “Resource allocation and load balancing for beam hopping scheduling in satellite-terrestrial communications: A cooperative satellite approach,” IEEE Trans. Wireless Commun., vol. 24, no. 2, pp. 1339–1354, Feb. 2025.

[13] Z. Lin, Z. Ni, L. Kuang, C. Jiang, and Z. Huang, “Multi-satellite beam hopping based on load balancing and interference avoidance for NGSO satellite communication systems,” IEEE Trans. Commun., vol. 71, no. 1, pp. 282–295, Jan. 2023.

[14] G. Cui, X. Xin, L. Xu, W. Wang, and X. Tang, “Joint beam hopping and precoding for dense LEO satellite communication systems,” IEEE Internet Things J., vol. 12, no. 15, pp. 32132–32147, Aug. 2025.

[15] R. Zhao, J. Cai, J. Luo, J. Gao, and Y. Ran, “Demand-aware beam hopping and power allocation for load balancing in digital twin empowered LEO satellite networks,” IEEE Trans. Wireless Commun., vol. 24, no. 6, pp. 5084–5098, Jun. 2025.

[16] Y. Zhang, C. Chen, L. Liu, D. Lan, H. Jiang, and S. Wan, “Aerial edge computing on orbit: A task offloading and allocation scheme,” IEEE Trans. Netw. Sci. Eng., vol. 10, no. 1, pp. 275–285, Jan./Feb. 2023.

[17] J. Zhang et al., “System-level evaluation of beam hopping in NR-Based LEO satellite communication system,” in Proc. IEEE Wireless Commun. Netw. Conf., 2023, pp. 1–6.

[18] J. Shuai, H. Cui, Y. He, and M. Guizani, “Dynamic satellite edge computing offloading algorithm based on distributed deep learning,” IEEE Internet Things J., vol. 11, no. 16, pp. 27790–27802, Aug. 2024.

[19] Z. Qin, H. Yao, T. Mai, D. Wu, N. Zhang, and S. Guo, “Multi-agent reinforcement learning aided computation offloading in aerial computing for the Internet-of-Things,” IEEE Trans. Serv. Comput., vol. 16, no. 3, pp. 1976–1986, May/Jun. 2023.

[20] Y. Hao, Z. Song, Z. Zheng, Q. Zhang, and Z. Miao, “Joint communication, computing, and caching resource allocation in LEO satellite MEC networks,” IEEE Access, vol. 11, pp. 6708–6716, 2023.

[21] G. Cui, P. Duan, L. Xu, and W. Wang, “Latency optimization for hybrid GEO–LEO satellite-assisted IoT networks,” IEEE Internet Things J., vol. 10, no. 7, pp. 6286–6297, Apr. 2023.

[22] Z. Lin, Z. Ni, L. Kuang, C. Jiang, and Z. Huang, “NGSO satellites beam hopping strategy based on load balancing and interference avoidance for coexistence with GSO systems,” IEEE Commun. Lett., vol. 27, no. 1, pp. 278–282, Jan. 2023.

[23] Y. Ran, F. Tan, S. Chen, J. Lei, and J. Luo, “Towards beam hopping and power allocation in multi-beam satellite systems with parameterized reinforcement learning,” IEEE Trans. Veh. Technol., vol. 73, no. 9, pp. 14050–14055, Sep. 2024.

[24] J. Zhou, Q. Yang, L. Zhao, H. Dai, and F. Xiao, “Mobility-aware computation offloading in satellite edge computing networks,” IEEE Trans. Mobile Comput., vol. 23, no. 10, pp. 9135–9149, Oct. 2024.

[25] H. Zhang, H. Zhao, R. Liu, A. Kaushik, X. Gao, and S. Xu, “Collaborative task offloading optimization for satellite mobile edge computing using multi-agent deep reinforcement learning,” IEEE Trans. Veh. Technol., vol. 73, no. 10, pp. 15483–15498, Oct. 2024.

[26] H. Zhang, H. Zhao, R. Liu, X. Gao, and S. Xu, “Dynamic user association and computation offloading in satellite edge computing networks via deep reinforcement learning,” IEEE Trans. Green Commun. Netw., vol. 8, no. 4, pp. 1888–1901, Dec. 2024.

[27] H. Zhang, R. Liu, A. Kaushik, and X. Gao, “Satellite edge computing with collaborative computation offloading: An intelligent deep deterministic policy gradient approach,” IEEE Internet Things J., vol. 10, no. 10, pp. 9092–9107, May 2023.

[28] Y. K. Tun, G. Dán, Y. M. Park, and C. S. Hong, “Joint UAV deployment and resource allocation in THz-Assisted MEC-enabled integrated space-air-ground networks,” IEEE Trans. Mobile Comput., vol. 24, no. 5, pp. 3794–3808, May 2025.

[29] J. Zhang et al., “Energy-efficient UAV deployment and computation offloading in Space-Air-Ground integrated networks,” IEEE Trans. Veh. Technol., vol. 75, no. 2, pp. 3081–3098, Feb. 2026.

[30] J. Yang, Y. Zhang, Z. Xiao, and Z. Han, “Joint access selection and computation offloading in LEO ubiquitous edge computing networks: An alternating DRL-based approach,” IEEE Trans. Cogn. Commun. Netw., vol. 11, no. 3, pp. 1870–1886, Jun. 2025.

[31] L. Cheng, G. Feng, Y. Sun, S. Qin, F. Wang, and T. Q. S. Quek, “Energyconstrained satellite edge computing for satellite-terrestrial integrated networks,” IEEE Trans. Veh. Technol., vol. 74, no. 2, pp. 3359–3374, Feb. 2025.

[32] R. Gao, K. Wang, W. Lin, and H. Kang, “Joint beam-hopping pattern scheduling and power allocation for LEO satellite network,” in Proc. IEEE Wireless Commun. Netw. Conf., 2024, pp. 1–6.

[33] T. Li, R. Yao, Y. Fan, X. Zuo, and L. Jiang, “Multiobjective optimization for beam hopping and power allocation in dual satellite cooperative transmission networks,” IEEE Syst. J., vol. 17, no. 3, pp. 3870–3881, Sep. 2023.

[34] X. Zhao et al., “Multi-satellite cooperative load-balancing scheme based on dynamic beam coverage for LEO beam hopping systems,” IEEE Wireless Commun. Lett., vol. 13, no. 10, pp. 2892–2896, Oct. 2024.

[35] Digital Video Broadcasting (DVB); Second Generation Framing Structure Channel Coding and Modulation Systems for Broadcasting, Interactive Services, News Gathering and Other Broadband Satellite Applications; Part 2: DVB-S2 Extensions (DVB-S2X), ETSI EN 302 307-2, European Telecommunications Standards Institute, Sophia Antipolis, France, Aug. 2024.

[36] X. Gao, R. Liu, A. Kaushik, and H. Zhang, “Dynamic resource allocation for virtual network function placement in satellite edge clouds,” IEEE Trans. Netw. Sci. Eng., vol. 9, no. 4, pp. 2252–2265, Jul./Aug. 2022.

[37] L. Chen, V. N. Ha, E. Lagunas, L. Wu, S. Chatzinotas, and B. Ottersten, “The next generation of beam hopping satellite systems: Dynamic beam illumination with selective precoding,” IEEE Trans. Wireless Commun., vol. 22, no. 4, pp. 2666–2682, Apr. 2023.

[38] M. Meng, B. Hu, S. Chen, and S. Kang, “Joint beamforming and dynamic beam hopping based on MAPPO for LEO satellite communication system,” IEEE Wireless Commun. Lett., vol. 14, no. 5, pp. 1461–1465, May 2025.

[39] 3rd Generation Partnership Project (3GPP), “Technical specification group radio access network; study on new radio (NR) to support non-terrestrial networks, version 15.4.0,” 3GPP, Sophia Antipolis, France, Tech. Rep. 38.811, 9 2020, version 15.4.0. [Online]. Available: https://portal.3gpp.org/desktopmodules/Specifications/ SpecificationDetails.aspx?specificationId=3525

[40] I. T. Union, “Propagation data and prediction methods required for the design of earth-space telecommunication systems,” ITU-R, Geneva, Switzerland, Tech. Rep. Rec. P.618-13, Dec. 2017. [Online]. Available: https://www.itu.int/rec/R-REC-P.618-13-201712-S/en

[41] A. Beck and L. Tetruashvili, “On the convergence of block coordinate descent type methods,” SIAM J. Optim., vol. 23, no. 4, pp. 2037–2060, 2013, doi: 10.1137/120887679.

[42] M. Grant and S. Boyd, “CVX: Matlab software for disciplined convex programming, version 2.1,” Mar. 2014. [Online]. Available: http://cvxr. com/cvx

[43] B. Di, L. Song, and Y. Li, “Sub-channel assignment, power allocation, and user scheduling for non-orthogonal multiple access networks,” IEEE Trans. Wireless Commun., vol. 15, no. 11, pp. 7686–7698, Nov. 2016.

[44] S. Bayat, Y. Li, L. Song, and Z. Han, “Matching theory: Applications in wireless communications,” IEEE Signal Process. Mag., vol. 33, no. 6, pp. 103–122, Nov. 2016.

[45] E. Bodine-Baron, C. Lee, A. Chong, B. Hassibi, and A. Wierman, “Peer effects and stability in matching markets,” in Proc. 4th Int. Conf. Algorithmic Game Theory, Berlin, Germany, Springer-Verlag, 2011, pp. 117–129.

[46] S. Cai, C. Wang, X. Zhao, L. Xu, and W. Wang, “Energy efficiency-based joint uplink resources allocation for LEO satellite beam-hopping system,” IEEE Internet Things J., vol. 12, no. 19, pp. 41248–41265, Oct. 2025.

[47] A. Bejaoui, K.-H. Park, and M.-S. Alouini, “A QoS-oriented trajectory optimization in swarming unmanned-aerial-vehicles communications,” IEEE Wireless Commun. Lett., vol. 9, no. 6, pp. 791–794, Jun. 2020.

[48] W. Irène, d. Alexandre, and M. Stéphane, “Phase recovery, MaxCut and complex semidefinite programming,” Math. Prog., vol. 149, pp. 47–81, 2015.

[49] X. Gao, R. Liu, A. Kaushik, J. Thompson, H. Zhang, and Y. Ma, “Dynamic resource management for neighbor-based VNF placement in decentralized satellite networks,” in Proc. 1st Int. Conf. 6G Netw., 2022, pp. 1–5.

[50] 3rd Generation Partnership Project (3GPP), “Technical specification group radio access network; solutions for NR to support nonterrestrial networks(NTN),” 3GPP, Sophia Antipolis, France, Tech. Rep. 38.821, 12 2019, version 16.0.0. [Online]. Available: https: //portal.3gpp.org/desktopmodules/Specifications/SpecificationDetails. aspx?specificationId=3525

[51] Y. Chen, B. Ai, Y. Niu, H. Zhang, and Z. Han, “Energy-constrained computation offloading in space-air-ground integrated networks using distributionally robust optimization,” IEEE Trans. Veh. Technol., vol. 70, no. 11, pp. 12113–12125, Nov. 2021.

![](images/b39045de7226e1593debe817b65e01c4a2adb2e22571e072b868c1cecf2bc729.jpg)

![](images/bebd7a77bf6b48e8de0ee1e25f5ac72b2906153cbdae013273e19b3c640f0b0d.jpg)

![](images/0da19ee55ab84f564b244b8fded69b9fa2e1388b6962dedeccec6ac738e2f83f.jpg)  
Gaofeng Cui (Member, IEEE) received the Ph.D. degree from the Beijing University of Posts and Telecommunications, Beijing, China, in 2013. From 2019 to 2020, he was a Visiting Scholar with the University of California, Riverside. He is currently an Associate Professor with Information and Electronics Technology Laboratory, School of Electronic Engineering, Beijing University of Posts and Telecommunications. His research interests include satellite communication, space information networks, integrated satellite-terrestrial networks, radio resource communication system, and Internet of Things.

![](images/e00bfae14303f8d33aa4b5101c0140a5eb70a1f573f9cc5632d874ce00f0c167.jpg)

Jianfei Tong received the Ph.D. degree from the Beijing University of Posts and Telecommunications, in 2022. He is currently with the State Key Laboratory of Satellite Network, Shanghai, China. His research focuses on satellite communications for Non-Terrestria Networks, key technologies for 5G/6G.

Lingxiao Jiao received the Ph.D. degree from the Beijing University of Posts and Telecommunications, in 2018. He is currently with the State Key Laboratory of Satellite Network, Shanghai, China. His research focuses on satellite communications for Non-Terrestrial Networks, key technologiesfor 5G/6G, and RF circuits and antennas.

![](images/d41ef064d9f53230660d0592c277feae5b198d625ad198af69832bedb23f4c12.jpg)

Zhihua Tang received the Ph.D. degree in communication and information system from the University of Science and Technology of China, Hefei, China, in 2009. She is currently an Engineer with the Shangha Satellite Internet Research Institute Company, Ltd. Her research interests include satellite communications and key technologies for 5G/6G systems, with a particular focus on radio resource management for the wireless communication system.

![](images/ec0e8622835cdaaa2ffbb30c8ae34a9dcf1c94879672f5afa75f4a5385938eaf.jpg)

Yuhao Wang received the B.S. degree in communication engineering from the Lanzhou University of Technology, Lanzhou, China, in 2022, where he is currently working toward the M.S. degree with the Key Laboratory of Universal Wireless Communications, Beijing University of Posts and Telecommunications, Beijing, China. His research focuses on satellite communications.

Liming Liang received the B.S. degree in electronic science and technology from the Beijing University of Posts and Telecommunications, Beijing, China, in 2021, where he is currently working toward the Ph.D. degree in electronic science and technology. His research interests include satellite communications, resource management, and mobile edge computing.

![](images/933f599e06a20400b1794bcb0509b322cdd0ba70d90c61d657b538a361a602aa.jpg)

Weidong Wang (Member, IEEE) received the Ph.D. degree from the Beijing University of Posts and Telecommunications, Beijing, China, in 2002. He is currently a Professor with the School of Electronic Engineering, Beijing University of Posts and Telecommunications, Beijing. He is also a Senior Member of the China Association of Communication. His research focuses on satellite communication, radio resource management in telecommunication system, Internet of Things, intelligent transportation, cognitive radio, and mobile terminals.
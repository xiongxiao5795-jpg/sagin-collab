# Joint Design of Beam Hopping and Precoding for RSMA-Enabled LEO Satellite Internet of Things

Xi Han , Shibing Zhu, Yijie Mao , Member, IEEE, Huanxi Cui , Rongke Liu , Senior Member, IEEE, and Jianmei Dai

Abstract—Low-earth orbit (LEO) satellite Internet of Things (IoT) has emerged as a promising solution to address the limitations of terrestrial IoT by providing global coverage and seamless connectivity. Among the various techniques enhancing LEO satellite IoT, beam hopping (BH) stands out as an efficient approach that dynamically adjusts beam illumination to match the varying traffic demands of diverse IoT devices. This flexibility enables optimal utilization of limited on-board resources. However, while BH allows adaptive beam illumination planning, it can also introduce severe interbeam interference, particularly when adjacent beams are simultaneously activated. To address this challenge, we propose a novel rate-splitting multiple access (RSMA)-enabled cluster-based BH (CBH) LEO satellite IoT system. By leveraging RSMA, the proposed framework supports large-scale IoT devices access, and mitigates interbeam interference introduced by CBH. Within this framework, we introduce a metric–the ratio of offered capacity to traffic demand (ROCD)–to quantify how well the required traffic sum rate aligns with the achievable sum rate for each beam. We then focus on jointly optimizing the precoding vector, common rate allocation, and CBH pattern design to maximize the worst-case ROCD among beams. To solve this problem efficiently, we decompose the original problem into three subproblems and propose a two-stage algorithm. Numerical results demonstrate that our proposed scheme improves the minimum satisfaction rate by 14.10% and 39.59% compared to the nonorthogonal multiple access and spacedivision multiple access baselines, achieving effective interference mitigation.

Index Terms—Cluster-based beam hopping (CBH), Internet of Things (IoT), multigroup multicast, precoding, rate-splitting multiple access (RSMA).

## I. INTRODUCTION

we interact with the physical world, facilitating a range of intelligent applications, such as smart homes, remote monitoring, industrial automation, energy management, etc. [1], [2]. Based on the advancement of the Internet of Everything, IoT devices will be distributed in various scenarios [3]. Meanwhile, the proliferation of IoT devices has led to a surge in diverse service needs [4]. However, traditional terrestrial IoT systems often face coverage limitations, particularly in remote areas with challenging geography and limited economic incentives. These areas pose difficulties in fulfilling the requirements of various IoT devices in a cost-effective way, prompting a exploration for alternative solution [5]. Satellite IoT system uses satellite communication networks to connect IoT devices in remote or underserved areas where terrestrial networks are unavailable or unreliable. This enables global coverage, seamless connectivity, and reliable data transmission, making it ideal for real-time monitoring and control over large areas. Specifically, low-earth orbit (LEO) satellites are advantageous for satellite IoT systems due to their lower latency, reduced manufacturing costs, and increased frequency reuse [6], [7]. These benefits make LEO satellite IoT system a promising solution for realizing seamless global coverage of IoT devices in the future.

In satellite IoT systems, on-board resources are extremely scarce and expensive, so it is crucial to efficiently utilize these resources to cater to the varied demands of IoT devices. The traditional multibeam satellite systems require that all spot beams to be illuminated permanently, and on-board resources, such as power and bandwidth to be equally distributed to IoT devices [8]. In this case, the effective utilization of on-board resources is very low, and fail to meet the variable demands of IoT devices with uneven spatial and temporal distribution. To address this issue, beam hopping (BH) is regarded as a feasible way to enhance the utilization of multibeam satellite resources [9], [10]. Furthermore, the DVB-S2X standard offers protocol support for superframe design, which facilitates BH operations [11]. BH satellites are capable of dynamically hopping or moving their finite beams among various locations in distinct timeslots. In this way, the utilization of on-board resources has improved, and the offered capacity can flexibly match the dynamic traffic demand across diverse regions [12]. However, when facing high-traffic demand of hotspot regions, BH satellites typically activate multiple adjacent beams simultaneously due to constraints on-board resources, such as transmit power and bandwidth. This group of adjacent beams is termed as a cluster, following a technique named clusterbased BH (CBH) [13]. This inevitably leads to the problem of interference among adjacent beams within each cluster [14]. In this work, we aim at addressing the interbeam interference issue for such CBH LEO satellite IoT system.

## A. Related Works

BH technology is widely utilized in multibeam satellites due to its ability to dynamically adjust beam pointing across different timeslots, enabling efficient resource allocation through flexible BH scheduling. These features have garned extensive attention in recent years. Recently, several researchers have proposed individual and joint resource allocation algorithms for managing time, frequency, bandwidth, and power in BH satellite systems [15], [16], [17]. An algorithm to jointly optimize BH design and carrier aggregation was proposed in [15] to improve the resource utilization of satellite systems. Shuang et al. [16] introduced a game–theoretic framework aimed at jointly optimizing beam scheduling and power allocation, demonstrating superior performance with respect to throughput and fairness metrics. Ha et al. [17] developed an iterative windowing algorithm to progressively update the precoding vectors, aiming to reduce power consumption while satisfying the data traffic demands of terrestrial users. Nevertheless, the issue of interbeam interference is neglected in the resource allocation algorithms studied above.

Reference [18], [19], and [20] further elaborate on beam management issues by building upon the foundation of resource allocation optimization algorithms. In [18], an enhanced greedy algorithm was proposed to jointly allocate beam pointing, power and bandwidth to realize the flexible allocation of on-board resources according to traffic demand. A new resource allocation algorithm that evaluates the maximum user service weight gain was proposed to improve the quality of service [19]. Jointly optimizing beam power and BH design, a demand-based weighted power adaptive algorithm using fewer particles was proposed for the dual-satellites scenario [20]. However, on the one hand, applying the proposed algorithms to real LEO satellite IoT systems presents a significant challenge due to the high complexity of the resource optimization mechanism. On the other hand, the aforementioned algorithms rely on spacedivision multiple access (SDMA) for interference mitigation. Specifically, SDMA employs precoding technique at the transmitter to spatially separate users and treats interference as noise at the receiver. This approach is suitable for the case where the user channels are as orthogonal as possible to share the same time-frequency resources, a condition that is challenging to achieve in practical settings.

Furthermore, there are works that combine the nonorthogonal multiple access (NOMA) scheme with BH technique to enhance the communication performance of satellite systems [21], [22], [23]. The principle of interference cancelation in NOMA is to decode interference rather than treating it as noise [24]. In the illuminated beams, NOMA was leveraged to multiplex multiple terminals per timeslot, intentionally eliminating interbeam interference by assuming that active beams are far enough apart [21]. Wang et al. [22] proposed a greedy algorithm to minimize the gap of offered capacity and traffic demand through jointly optimizing BH scheduling and NOMA-based power allocation. A unified NOMA-BH satellite communication system was proposed in [23] for meeting the dynamic uneven traffic demands of ground users. Nevertheless, NOMA requires that the paired users exhibit significant channel gain differences and are required to be sorted accordingly. Meanwhile, the complexity of the NOMA scheme increases with the number of terminal devices, which is very unfavorable for practical scenarios.

The aforementioned two multiple access schemes, SDMA and NOMA [18], [19], [20], [21], [22], [23] fail to consider a more dynamic interbeam interference management model. In recent years, rate-splitting multiple access (RSMA) emerges as a potential technique for flexibly managing the interference in multibeam satellites [25], [26]. For RSMA-enabled transmission, each message is split into a common message and a private message. After decoding and eliminating the common stream via successive interference cancelation (SIC), every user subsequently decodes its target private stream, considering the residual interference as noise. In this way, RSMA enables the partial decoding of interference while also treating it as noise. Most existing works indicate that RSMA outperforms other multiple access techniques in terms of spectral efficiency, energy efficient (EE), max-min fairness (MMF), and sum rate in multibeam satellite systems. Yin and Clerckx [27] investigated the problem of achieving MMF in multigroup multicast with RSMA and beamforming. Cui et al. [28] studied the advantages of implementing RSMA in multibeam satellite systems with respect to EE. Si et al. [29] demonstrated the application of RSMA-based multigateway multibeam satellite systems at the gateway along with feeder link interference. Huang et al. [30] proposed a low-complexity deep reinforcement learning RSMA power allocation strategy. This approach aims to maximize the sum rate in LEO satellite scenarios.

However, numerous existing works on the application of RSMA in multibeam satellites have focused on maximizing either the sum rate or the minimum rate within the satellite’s coverage area to enhance communication quality. These approaches ignore the uneven spatial and temporal distribution of user traffic demand, and the mismatch between traffic demand and offered capacity can seriously degrade the system performance. Meanwhile, the conventional multibeam satellites are equipped with fixed beams and fail to make full use of spatial and temporal freedom by flexibly adjusting the beam pointing as in the case of the BH. As a result, these satellites are unable to efficiently utilize on-board resources to meet the varying traffic demands of IoT devices. To the best of our knowledge, there is no work focusing on RSMAenabled BH LEO satellite IoT system designed to address rate-matching issue.

## B. Motivations and Contributions

In response to the problems in the above works, there is an urgent need to design advanced multiple access technology and interference management strategy with the exploding access demand of large-scale IoT devices in BH LEO satellites. The flexibility of beam management and resource allocation of BH LEO satellites needs to be further improved, while RSMA, as a general multiple access technique, can reduce interbeam interference, and enhance on-board resource utilization. Therefore, this is the first work to study RSMA-enabled CBH LEO satellite IoT system to achieve rate-matching.

Inspired by [31], we introduce a metric, the ratio between the offered capacity and traffic demand (ROCD), to measure the ability to match the required traffic sum rate and achievable sum rate in the RSMA-enabled CBH LEO satellite IoT system.

The main contributions of this article’s work are summarized as follows.

1) First, we explore a novel system model of RSMAenabled CBH LEO satellite IoT. In contrast to existing studies, we apply RSMA among adjacent beams within each active cluster to efficiently utilize on-board resources and support largescale access for IoT devices. This approach can mitigate interbeam interference caused by CBH technique.

2) Then, we formulate an mixed inter nonconvex programming (MINCP) problem, jointly optimizing the precoding vector, common rate allocation, and CBH pattern design to improve the total matching performance of ROCD among beams within active cluster in this system. The problem introduces RSMA precoding and discrete CBH pattern design variables that are more general than existing optimization problems.

3) Third, we propose a two-stage algorithm to solve this problem. In the first stage, we optimize RSMA-based precoding vector and common rate allocation iteratively. The second stage is to obtain timeslot-by-timeslot CBH pattern design based on the optimal offered capacity obtained in the first stage. The algorithm facilitates dual benefits by flexibly designing RSMA precoding, effectively reducing interbeam interference while meeting IoT users traffic demand.

4) Finally, we conduct extensive numerical evaluations to compare the proposed approach with the NOMA and SDMA baseline schemes. The numerical results demonstrate that our proposed scheme outperforms the benchmark solutions in terms of the total matching performance of ROCD and can provide guidance for the practical deployment of the CBH LEO satellite IoT systems.

The remainders of this article are organized as follows. Section II describes an RSMA-enabled CBH LEO satellite IoT system model, and formulates a joint resource optimization problem. To solve the problem, in Section III, we decompose the original optimization problem into three subproblems, and present a two-stage algorithm. In Section IV, we provide some numerical simulations and evaluate the performance of the proposed scheme. Section V concludes this article.

![](images/6a2c87e01b9d31ff08ba57154b952cf3bf8c2acdae7e755e16c63ee836996b9f.jpg)  
Fig. 1. Toy example of the system model with the CBH satellite IoT scenario. The cluster consists of four adjacent beams with the same color, except for one cluster that is made up of five beams. Each beam serves two users simultaneously. According to the CBH pattern design, two clusters that are sufficiently distant from each other are activated at same timeslot, so the interference between clusters can be ignored. RSMA is applied to every multicast group within the activated cluster to eliminate interbeam interference.

NOTATIONS AND DEFINITIONS  
TABLE I

<table><tr><td>Notations</td><td>Definitions</td></tr><tr><td> $N_t$ </td><td>Number of antenna feeds on the satellite</td></tr><tr><td>M</td><td>Number of beams generated by the satellite</td></tr><tr><td> $N_c$ </td><td>Number of clusters covered by the satellite</td></tr><tr><td>K</td><td>Number of IoT users covered by the satellite</td></tr><tr><td> $N_w$ </td><td>Number of service clusters at every timeslot</td></tr><tr><td> $N_v$ </td><td>Number of all feasible transition patterns</td></tr><tr><td> $\mathcal{J}$ </td><td>The set of all clusters covered by the satellite</td></tr><tr><td> $\mathcal{K}$ </td><td>The set of all IoT users within  $N_c$  clusters</td></tr><tr><td> $\mathcal{Z}_j$ </td><td>The set of all beams within cluster j</td></tr><tr><td> $\mathcal{K}_j$ </td><td>The set of all IoT users within cluster j</td></tr><tr><td> $\mathcal{G}_{ji}$ </td><td>The set of IoT users belonging to beam i in cluster j</td></tr><tr><td>ρ</td><td>Number of IoT users are served simultaneously by each beam</td></tr><tr><td>μ(jk)</td><td>The mapping from the user k in cluster j to beam i</td></tr><tr><td> $T_H$ </td><td>The period of CBH hopping window</td></tr><tr><td> $T_{slot}$ </td><td>The duration of each timeslot</td></tr><tr><td> $N_{slot}$ </td><td>Number of timeslots that one  $T_H$  contains</td></tr><tr><td> $\mathcal{N}$ </td><td>The set of all timeslots within one  $T_H$ </td></tr><tr><td> $\hat{d}_{ji}$ </td><td>The traffic demand of beam i in cluster j within one  $T_H$ </td></tr><tr><td> $\hat{r}_{ji}$ </td><td>The offered capacity of beam i in cluster j at one  $T_{slot}$ </td></tr><tr><td> $\hat{g}_{ji}$ </td><td>The offered capacity of beam i in cluster j within one  $T_H$ </td></tr><tr><td> $u_{n,j}$ </td><td>Indication whether cluster j is activated at timeslot n</td></tr><tr><td> $\mathbf{h}_{jk}$ </td><td>The channel vector between the satellite and user k within cluster j</td></tr><tr><td> $P_s$ </td><td>The maximum transmit power of all clusters</td></tr><tr><td> $A_{ij}$ </td><td>Indication whether cluster i is adjacent to cluster j</td></tr></table>

## II. SYSTEM MODEL AND PROBLEM FORMULATION

We focus on a multigroup multicast downlink multipleinput–single-output CBH LEO satellite IoT system with full-frequency reuse in Fig. 1. The main notations and definitions in this article are presented in Table I. As shown in Fig. 1, IoT users serviced by the same beam share the same message, which enables the CBH LEO satellite IoT system to efficiently utilize a multigroup multicast<sup>1</sup> transmission model.

![](images/4be0b7be1ee3dd6a3468b5ad859e107ca6d3c588485144d51a6f30352c2a57d7.jpg)  
Fig. 2. CBH patterns design and timeslots schedule. We define the two clusters served at one timeslot as a CBH pattern. There are total of $N _ { \nu }$ valid CBH patterns. In this article, we set $T _ { \mathrm { s l o t } }$ to be 2 ms [11]. Taking CBH pattern 1 as an example, its hopping timeslots within $T _ { H }$ is $\eta _ { 1 } T _ { \mathrm { s l o t } } = 7 \times$ 2ms = 14ms.

The LEO satellite features $N _ { t }$ antenna feeds to serve K IoT users within $N _ { c }$ clusters. Let $\mathcal { T } \triangleq \{ 1 , \dots , j , \dots , N _ { c } \}$ denote the set of all clusters, where $N _ { c }$ is the number of total clusters. Let $\mathcal { Z } _ { j } \ \triangleq \ \{ 1 , \dots , i , \dots , N _ { j } \}$ represent the set of all beams in cluster $j , \mathcal { K } \triangleq \{ 1 , \dots , \tilde { \mathcal { K } } _ { j } , \dots , \mathcal { K } _ { N _ { c } } \}$ as total IoT users set in $N _ { c }$ clusters, where ${ \mathcal { K } } _ { j } \ \triangleq \ \{ 1 , \dots , k , \dots , K _ { j } \}$ is the set of IoT users within cluster $j .$ The operational overload of the system leads to the assumption that each beam concurrently handles $\rho \ \left( \rho \ > \ 1 \right)$ IoT users [34]. For beam i in cluster $j ,$ the IoT users set is given by $\mathcal { G } _ { j i } .$ Every user is served under only one beam, so we have $\mathcal { G } _ { j i } \cap \mathcal { G } _ { j l } \ : = \ : \emptyset \ : \ : \forall i , l \ : \in$ $\begin{array} { r } { \kappa _ { j } , i ~ \neq ~ l , } \end{array}$ and $| \mathcal { G } _ { j i } | = \rho . ~ K ~ = ~ \rho N _ { t }$ is the total number of users within $N _ { c }$ clusters’ coverage areas. Let $\mu ( j k ) = i$ signify the mapping from the kth IoT user within cluster j to beam i.

Fig. 2 shows that the CBH LEO satellite IoT system serves IoT users within a hopping window $T _ { H }$ . One timeslot lasts for $T _ { \mathrm { s l o t } } .$ . So we have $T _ { H } = N _ { \mathrm { s l o t } } \times T _ { \mathrm { s l o t } } .$ , where $N _ { \mathrm { s l o t } }$ signifies the total number of timeslots within each $T _ { H }$ and the set of timeslots is written as $\mathcal { N } \triangleq \{ 1 , \dots , n , \dots , N _ { \mathrm { s l o t } } \}$ . Let $\textbf { D } =$ $\left[ D _ { 1 } , . . . D _ { j } . . . , D _ { N _ { c } } \right] ^ { T }$ describe the traffic demand of $N _ { c }$ clusters. The total traffic demand of all beams within cluster j is represented by $\begin{array} { r } { D _ { j } = \sum _ { i \in \mathcal { Z } _ { i } } \hat { d } _ { j i } } \end{array}$ . Here, $\hat { \boldsymbol { d } } _ { j i }$ is the traffic demand of beam i in cluster j within one $T _ { H }$ . Let $\begin{array} { r } { \hat { d } _ { j i } = T _ { H } \times \sum _ { i \in \mathcal { Z } _ { i } } d _ { j i } . } \end{array}$ where $d _ { j i }$ is the traffic demand of beam i in cluster j. Let $\mathbf { R } = \left[ R _ { 1 } , . . . R _ { j } . . . , R _ { N _ { c } } \right] ^ { T }$ represent the offered capacity of $N _ { c }$ clusters. The total offered capacity of all beams within cluster j is calculated as $\begin{array} { r } { R _ { j } = \sum _ { i \in \mathcal { Z } _ { i } } \hat { r } _ { j i } } \end{array}$ . Here, $\hat { r } _ { j i }$ is the offered capacity of beam i in clusterj within one $T _ { s l o t }$ . Let $\begin{array} { r } { \hat { r } _ { j i } = T _ { s l o t } \times \sum _ { i \in \mathcal { Z } _ { i } } r _ { j i } . } \end{array}$ where $r _ { j i }$ denotes the offered capacity of beam i in cluster j.

In this article, we consider that IoT users are randomly distributed within beam coverage areas, assuming their positions remain static<sup>2</sup> [35] within a hopping window $T _ { H }$ . The satellite should rationally identify the illumination spots at each timeslot to meet the dynamic traffic demand of IoT users.

Meanwhile, we assume that only a few clusters will be selected for illumination at timeslot n. The CBH patterns vector can be expressed as

$$
\mathbf {u} _ {n} = \left[ u _ {n, 1}, \ldots , u _ {n, j}, \ldots , u _ {n, N _ {c}} \right] ^ {T}\tag{1}
$$

where $u _ { n , j } \in \{ 0 , 1 \} ^ { N _ { c } \times 1 }$ is the CBH pattern element. A value of 1 means that cluster $j$ is activated at timeslot n, while 0 indicates otherwise.

## A. Channel Model

The downlink channel matrix, representing the communication links from the CBH LEO satellite to all K IoT users within cluster $j ,$ can be characterized by $\begin{array} { l l } { \mathbf { H } _ { j } } & { \triangleq } \end{array}$ $[ \mathbf { h } _ { j 1 } , \dots , \mathbf { h } _ { j k } , \dots , \mathbf { h } _ { j K } ] \in \mathbb { C } ^ { N _ { t } \times K }$ . It is assumed that IoT users compensate for the Doppler frequency shift caused by satellite motion, similar to the expression in [38], the channel vector $\mathbf { h } _ { j k } \in \mathbb { C } ^ { N _ { t } \times 1 }$ between the satellite and the kth user in cluster j can be expressed as

$$
\mathbf {h} _ {j k} = \mathbf {b} _ {j k} \circ \mathbf {q} _ {j k}\tag{2}
$$

where ◦ is the Hadamard product. The vector ${ \bf b } _ { j k }$ consisting of receiver antenna gain, free space loss, and antenna gain of the LEO satellite. The mth entry of ${ \bf b } _ { j k }$ can be modeled as

$$
\mathsf {b} _ {j k, m} = \sqrt {G _ {R} G _ {j k , m}} \frac {\lambda}{4 \pi d _ {j k} \sqrt {\kappa T _ {s y s} B _ {w}}}\tag{3}
$$

where λ denotes the carrier wavelength. The distance between the satellite and the kth IoT user in cluster j is expressed as $d _ { j k } . \kappa$ is identified as the Boltzmann constant. $T _ { s y s }$ is the receiving system’s noise temperature, and $B _ { w }$ is the bandwidth allocated to the user link. $G _ { R }$ corresponds to the antenna gain at this user terminal. $G _ { j k , m }$ denotes multibeam antenna gain from the mth antenna feed to this user, which can be approximated by

$$
G _ {j k, m} = G _ {\max} \left[ \frac {J _ {1} (\varphi_ {j k , m})}{2 \varphi_ {j k , m}} + 3 6 \frac {J _ {3} (\varphi_ {j k , m})}{(\varphi_ {j k , m}) ^ {3}} \right] ^ {2}\tag{4}
$$

where $G _ { \mathrm { m a x } }$ signifies the maximum transmit antenna gain recorded at the center of each beam and $\begin{array} { r l } { \varphi _ { j k , m } } & { { } = } \end{array}$ 2.07123 sin $( \theta _ { j k , m } ) / \sin ( \theta _ { 3 d B } )$ . Here, $\theta _ { j k , m }$ denotes the offboresight angle between the satellite and this user, and $\theta _ { 3 d B }$ being the half power loss angle from the beam center. ${ \cal J } _ { 1 } ( \varphi _ { j k , m } )$ and $J _ { 3 } ( \varphi _ { j k , m } )$ are the first-kind Bessel functions corresponding to orders 1 and 3, respectively. The rain fading effect and signal phase from the satellite and the kth user in the jth cluster are denoted by $\mathbf { q } _ { j k }$ of which the mth element is formulated by $q _ { j k , m } = ( \chi _ { j k , m } ) ^ { - \mathrm { i } / 2 } e ^ { - j \phi _ { j k , m } }$ . The dB from of rain fading gain is $( \dot { \boldsymbol { \chi } } _ { j k , m } ) ^ { \mathrm { d B } } = 1 0 \mathrm { l o g } _ { 1 0 } ( \chi _ { j k , m } )$ following log-normal distribution with mean of $\mu _ { \mathrm { r a i n } }$ and deviation of $\sigma _ { \mathrm { r a i n } } . ~ \phi _ { j k , m }$ is a phase uniformly distributed between 0 and 2π.

## B. Receiver Model

We consider the 1-layer RSMA scheme [26] among $N _ { j }$ adjacent beams of cluster j at timeslot $n ,$ the multicast messages $M _ { n , j 1 } , \dots , M _ { n , j i } , \dots , M _ { n , j N _ { j } }$ intended to $N _ { j }$ groups of users in cluster $j$ at timeslot n are split into common messages and private messages, i.e., $M _ { n , j i }  \{ M _ { n , j i } ^ { c } , M _ { n , j i } ^ { p } \}$ . All common messages are compiled and encoded into a common stream, which is then shared among all groups in cluster j at timeslot n, i.e., $\{ M _ { n , j 1 } ^ { c } , \hdots , M _ { n , j i } ^ { c } , \hdots , M _ { n , j N _ { j } } ^ { c } \} \to m _ { n , j } ^ { c } .$ Each group’s private message is individually encoded into their respective private stream at timeslot n independently, i.e., $\begin{array} { r c l } { M _ { n , i i } ^ { p } } & { \to } & { m _ { n , j i } . } \end{array}$ As a consequence, the vectors of satellite streams can be formulated as $\begin{array} { r l } { { \bf m } _ { n , j } } & { { } = } \end{array}$ $[ m _ { n , j } ^ { c } , m _ { n , j 1 } , \dots , m _ { n , j i } , \dots , m _ { n , j N _ { j } } ] ^ { T }$ , where $\mathbb { E } \{ \mathbf { m } _ { n , j } \mathbf { m } _ { n , j } ^ { H } \} \ = \ \mathbf { I } .$ The frame-based multigroup multicast precoding matrix of cluster j is $\mathbf { W } _ { j } = [ \mathbf { w } _ { j } ^ { c } , \mathbf { w } _ { j 1 } , \dots , \mathbf { w } _ { j i } , \dots , \mathbf { w } _ { j N _ { j } } ] \in \mathbb { C } ^ { N _ { j } \times ( N _ { j } + 1 ) }$ where $\mathbf { w } _ { i } ^ { c } \in \mathbb { C } ^ { N _ { j } \times 1 }$ is the precoder for the common stream, and $\mathbf { w } _ { j i } \in \mathbb { C } ^ { N _ { j } \times 1 }$ is the precoder for the private stream $m _ { n , j i }$ for beam i in cluster $j .$ Then, the received signal of the kth user in cluster j at timeslot n can be written as

$$
y _ {n, j k} = \mathbf {h} _ {j k} ^ {H} \mathbf {w} _ {j} ^ {c} m _ {n, j} ^ {c} + \mathbf {h} _ {j k} ^ {H} \sum_ {i = 1} ^ {N _ {j}} \mathbf {w} _ {j i} m _ {n, j i} + n _ {j k}\tag{5}
$$

where $n _ { j k } \sim \mathcal { C N } ( 0 , \sigma _ { i k } ^ { 2 } )$ expresses the additive white gaussian noise at the kth user in cluster j. Every user initially decodes the common stream $m _ { n , j } ^ { c }$ while taking the private streams as noise. The SINR for decoding $m _ { n , j } ^ { c }$ at the kth user in cluster j at every timeslot within a $T _ { H }$ is

$$
\gamma_ {j k} ^ {c} = \frac {| \mathbf {h} _ {j k} ^ {H} \mathbf {w} _ {j} ^ {c} | ^ {2}}{\sum_ {i = 1} ^ {N _ {j}} | \mathbf {h} _ {j k} ^ {H} \mathbf {w} _ {j i} | ^ {2} + \sigma_ {j k} ^ {2}}.\tag{6}
$$

Its corresponding achievable rate of the common message is $r _ { j k } ^ { c } = \log _ { 2 } ( 1 + \gamma _ { j k } ^ { c } )$ . To guarantee that all users in cluster j are able to decode $m _ { n , j } ^ { c } ,$ , the achievable rate of the common message is defined as $\begin{array} { r } { r _ { j } ^ { c } = \operatorname* { m i n } _ { k \in \mathcal { K } _ { j } } r _ { j k } ^ { c } = \sum _ { i \in \mathcal { Z } _ { i } } C _ { j i } } \end{array}$ , where $C _ { i i }$ corresponds to the common rate of beam i in cluster $j .$ Once $m _ { n , j } ^ { c }$ is decoded and subsequently eliminated via SIC, every user then decodes its related private message by treating private messages of others as noise. The SINR for decoding $m _ { n , j \mu ( j k ) }$ of the kth user in cluster j at every timeslot within a $T _ { H }$ is given by

$$
\gamma_ {j k} ^ {p} = \frac {\left| \mathbf {h} _ {j k} ^ {H} \mathbf {w} _ {j \mu (j k)} \right| ^ {2}}{\sum_ {i = 1 , i \neq \mu (j k)} ^ {N _ {j}} \left| \mathbf {h} _ {j k} ^ {H} \mathbf {w} _ {j i} \right| ^ {2} + \sigma_ {j k} ^ {2}}\tag{7}
$$

the achievable rate of private message is $r _ { j k } ^ { p } = \log _ { 2 } ( 1 + \gamma _ { j k } ^ { p } )$ To ensure that all $\mathcal { G } _ { j i }$ can successfully decode the multicast information, the shared private rate $r _ { j i } ^ { p }$ for beam i in cluster j is set according to the weakest user and is denoted as $r _ { j i } ^ { p } =$ $\mathrm { m i n } _ { k \in { \mathcal G } _ { j i } } r _ { j k } ^ { p }$ . Thus, the total offered capacity of beam i in cluster j can be written as $r _ { j i } = C _ { j i } + \mathrm { m i n } _ { k \in \mathcal { G } _ { j i } } r _ { j k } ^ { p }$

## C. Problem Formulation

According to the above models, we design an optimization problem to enhance the total matching performance of ROCD in the activated cluster, which means that the traffic demand of each beam within the activated cluster j need to be satisfied as much as possible. The problem is formulated as

$$
\mathrm{P} _ {0}: \max _ {\mathbf {W} _ {j}, \mathbf {C} _ {j}, \{\mathbf {u} _ {n} \} _ {n \in \mathcal {N}}} \min _ {i \in \mathcal {Z} _ {j}} \frac {\hat {g} _ {j i}}{\hat {d} _ {j i}}\tag{8a}
$$

$$
\mathrm{s.t.} \quad \mathrm{C1}: \hat {g} _ {j i} \geq \delta \hat {d} _ {j i} \forall i \in \mathcal {Z} _ {j}\tag{8b}
$$

$$
\mathrm{C} 2: r _ {j k} ^ {c} \geq r _ {j} ^ {c} = \sum_ {i \in \mathcal {Z} _ {j}} C _ {j i} \forall k \in \mathcal {K} _ {j}\tag{8c}
$$

$$
\mathrm{C} 3: C _ {j i} \geq 0 \forall i \in \mathcal {Z} _ {j}\tag{8d}
$$

$$
\mathrm{C} 4: P _ {j} = | | \mathbf {w} _ {j} ^ {c} | | _ {2} ^ {2} + \sum_ {i \in \mathcal {Z} _ {j}} | | \mathbf {w} _ {j i} | | _ {2} ^ {2} \leq \frac {P _ {s}}{N _ {w}}
$$

$$
\mathrm{C5}: u _ {n, j} \in \{0, 1 \} \forall n \in \mathcal {N}\tag{8e}
$$

$$
\mathrm{C6}: \sum_ {j \in \mathcal {J}} u _ {n, j} = N _ {w} \forall n \in \mathcal {N}\tag{8f}
$$

(8g)

$$
\mathbf {C 7}: \mathbf {u} _ {n} ^ {T} \mathbf {A u} _ {n} = 0 \forall n \in \mathcal {N}\tag{8h}
$$

$$
\mathrm{C8}: \hat {g} _ {j i} = \sum_ {n = 1} ^ {N _ {\text { slot }}} \left(\mathrm{u} _ {n, j} \odot \hat {r} _ {j i}\right) \forall i \in \mathcal {Z} _ {j}.\tag{8i}
$$

In the objective function, we focus primarily on enhancing the ROCD and fairness among beams within the illuminated cluster. Specifically, we define the ROCD metric for beam i within cluster j as $( \hat { g } _ { j i } / \hat { d } _ { j i } )$ , where $\hat { g } _ { j i }$ denotes the offered capacity and $\hat { \boldsymbol { d } } _ { j i }$ is the traffic demand. The ROCD metric quantifies the satisfaction of rate matching for each beam within a cluster, capturing the balance between allocated resources and requested demand. Our optimization goal is to maximize the minimum ROCD among beams within cluster j. This approach aims to minimize resource allocation discrepancy, thereby resolving the mismatch between offered capacity and traffic demand and enhancing the overall fairness in the satellite system.

The precoding matrix of the jth cluster $\mathbf { W } _ { j } ,$ common rate allocation vector of total beams in the jth cluster ${ \bf C } _ { j } ~ =$ $[ C _ { j 1 } , \ldots , C _ { j i } , \ldots , C _ { j N _ { j } } ]$ , and CBH pattern vectors $\{ { \mathbf { u } } _ { n } \} _ { n \in \mathcal { N } }$ are the optimization variables. δ refers to the minimum satisfaction rate of traffic demand in constraint (8b). Constraint (8c) is to ensure $m _ { n , j } ^ { c }$ can be decoded by every user in cluster $j .$ Constraint (8d) indicates that every part of common rate is positive. Constraint (8e) represents the maximum transmit power limit of one cluster. Constraint (8f) denotes that the CBH pattern element is a binary variable. Constraint (8g) means the limit of maximum number of activated clusters at each timeslot. In (8h), A means the adjacency matrix between clusters. If $\mathbf { A } _ { i j } ~ = ~ 1$ , it means cluster i lies next to cluster $j$ and vice versa. Constraint (8i) is the offered capacity of beam i in cluster j within a $T _ { H }$ . Here,  denotes element-wise multiplication. Owing to the objective function and constraints of $\mathrm { P _ { 0 } }$ are nonconvex with respect to the optimization parameters $\{ \mathbf { W } _ { j } , \mathbf { C } _ { j } , \mathbf { u } _ { n } \}$ and these three variables are coupled with each other, P<sub>0</sub> is an MINCP problem that cannot be resolved directly. Therefore, we decompose the problem into three subproblems, and propose a two-stage algorithm to solve it.

## III. PROBLEM SOLUTION

In this section, we present how to decompose this MINCP problem into three subproblems, namely, RSMAbased optimization of precoding vector and common rate allocation problem, CBH pattern design with spatial isolation property problem, and timeslot-by-timeslot CBH pattern design based on penalty factor problem. Then, we propose a two-stage algorithm to solve these subproblems. In the first stage, we solve subproblem-1 and subproblem-2 iteratively using an alternating optimization (AO) algorithm based on the weighted minimum mean square error (WMMSE) method and integer programming approach. In the AO algorithm, the first part is to fix the CBH pattern vector, and then optimize the precoding vector and common rate allocation. The second part sequentially optimize the total number of timeslots allocated to each cluster CBH pattern design with spatial isolation properties, based on the rate results of the first subproblem. When the maximum number of iterations is reached or the rate improvement in the subproblem-1 falls below a predefined threshold, the AO algorithm terminates. In the second stage, we design a heuristic decision method to obtain the solution of subproblem-3 based on the rate solution of the AO algorithm for the first stage. The detailed formulations and solutions for these subproblems are described in the following subsections.

## A. RSMA-Based Optimization of Precoding Vector and Common Rate Allocation Problem

In this section, we fix the CBH pattern vectors $\{ { \mathbf { u } } _ { n } \} _ { n \in \mathcal { N } }$ of $\mathrm { P _ { 0 } } .$ where constraints (8f)–(8h) are independent of the precoding vector $\mathbf { W } _ { j }$ and common rate allocations $\mathbf { C } _ { j }$ . The problem is subsequently reformulated as

$$
\mathrm{P} _ {1}: \max _ {\mathbf {W} _ {j}, \mathbf {C} _ {j}} \min _ {i \in \mathcal {Z} _ {j}} \frac {\hat {g} _ {j i}}{\hat {d} _ {j i}}\tag{9a}
$$

$$
\begin{array}{l} \text {s.t.} \quad \mathrm{C1-C3,C4,C8}. \end{array}\tag{9b}
$$

We employ WMMSE to solve the nonconvex $\mathrm { P _ { 1 } }$ [39]. Take the kth user in cluster j as an example, by using equalizer $g _ { j k } ^ { c } , \ m _ { j } ^ { c }$ is estimated as $\hat { m } _ { j k } ^ { c } = g _ { j k } ^ { c } y _ { j k }$ . The estimated of $\hat { m } _ { j k }$ is $\hat { m } _ { j k } \overset {  } { = } g _ { j k } ( y _ { j k } - \mathbf { h } _ { j k } ^ { H } \mathbf { w } _ { j } ^ { c } \dot { m } _ { j } ^ { c } )$ after $m _ { j } ^ { c }$ is thoroughly decoded and separated from $y _ { j k } .$ . The common and private mean square errors (MSEs) are represented as $\varepsilon _ { j k } ^ { c } \triangleq \mathbb { \bar { E } } \{ | \hat { m } _ { j k } ^ { c } - m _ { j } ^ { c } | ^ { 2 } \}$ and $\varepsilon _ { j k } \triangleq { \mathbb { E } \{ | \hat { m } _ { j k } - m _ { j } | ^ { 2 } \} }$ }, respectively. Thus, we can obtain

$$
\varepsilon_ {j k} ^ {c} = | g _ {j k} ^ {c} | ^ {2} T _ {j k} ^ {c} - 2 \operatorname{Re} \left\{g _ {j k} ^ {c} \mathbf {h} _ {j k} ^ {H} \mathbf {w} _ {j} ^ {c} \right\} + 1\tag{10a}
$$

$$
\varepsilon_ {j k} = | g _ {j k} | ^ {2} T _ {j k} - 2 \operatorname{Re} \left\{g _ {j k} \mathbf {h} _ {j k} ^ {H} \mathbf {w} _ {j i} \right\} + 1\tag{10b}
$$

where $\begin{array} { r l r } { T _ { j k } ^ { c } } & { \triangleq } & { | { \bf { h } } _ { j k } ^ { H } { \bf { w } } _ { j } ^ { c } | ^ { 2 } + \sum _ { i = 1 } ^ { N _ { j } } | { \bf { h } } _ { j k } ^ { H } { \bf { w } } _ { j i } | ^ { 2 } + \sigma _ { j k } ^ { 2 } } \end{array}$ and $T _ { j k } \triangleq$ $\begin{array} { r } { \sum _ { i = 1 } ^ { N _ { j } } | \mathbf { h } _ { j k } ^ { H } \mathbf { w } _ { j i } \mid ^ { 2 } + \sigma _ { j k } ^ { 2 } , } \end{array}$ . When $\begin{array} { r l r } { ( \partial \varepsilon _ { i k } ^ { c } / \partial g _ { i k } ^ { c } ) } & { { } = } & { 0 } \end{array}$ and $( \partial \varepsilon _ { j k } / \partial g _ { j k } ^ { \cdot } ) \dot { = } 0$ , then the minimum MSEs (MMSEs) are given by

$$
g _ {j k} ^ {c, \mathrm{MMSE}} = \mathbf {w} _ {j} ^ {c} \mathbf {h} _ {j k} ^ {H} \Big (T _ {j k} ^ {c} \Big) ^ {- 1}\tag{11a}
$$

$$
g _ {j k} ^ {\mathrm{MMSE}} = \mathbf {w} _ {j i} \mathbf {h} _ {j k} ^ {H} \left(T _ {j k}\right) ^ {- 1}.\tag{11b}
$$

Substituting (11) into (10), we model the MMSEs as follows:

$$
\varepsilon_ {j k} ^ {c, \text {MMSE}} = \min _ {g _ {j k} ^ {c}} \varepsilon_ {j k} ^ {c} = \left(T _ {j k} ^ {c}\right) ^ {- 1} \left(T _ {j k} ^ {c} - | \mathbf {h} _ {j k} ^ {H} \mathbf {w} _ {j} ^ {c} | ^ {2}\right)\tag{12a}
$$

$$
\varepsilon_ {j k} ^ {\text { MMSE }} = \min _ {g _ {j k}} \varepsilon_ {j k} = \left(T _ {j k}\right) ^ {- 1} \left(T _ {j k} - | \mathbf {h} _ {j k} ^ {H} \mathbf {w} _ {j i} | ^ {2}\right).\tag{12b}
$$

The MMSEs correspond to the SINRs, implying that $\gamma _ { j k } ^ { c } =$ $1 / \varepsilon _ { j k } ^ { c , \mathrm { M M S E } } - 1$ and $\gamma _ { j k } ^ { p } = 1 / \varepsilon _ { j k } ^ { \mathrm { { M M S E } } } - 1$ . So the correspond ing rates are written as $r _ { j k } ^ { c } ~ = ~ - \mathrm { l o g } _ { 2 } ( \varepsilon _ { j k } ^ { c , \mathrm { M M S E } } )$ and $r _ { j k } ^ { p } \ =$ $- \mathrm { l o g } _ { 2 } ( \varepsilon _ { i k } ^ { \mathrm { M M S E } } )$ . By introducing positive weights $( \nu _ { j k } ^ { c } , \nu _ { j k } ) \big [ 4 0 \big ]$ the weighted MSEs (WMSEs) are defined as

$$
\xi_ {j k} ^ {c} \triangleq v _ {j k} ^ {c} \varepsilon_ {j k} ^ {c} - \log_ {2} \left(v _ {j k} ^ {c}\right)\tag{13a}
$$

$$
\xi_ {j k} \triangleq v _ {j k} \varepsilon_ {j k} - \log_ {2} \left(v _ {j k}\right).\tag{13b}
$$

Then the rate-WMMSE relationships are described by

$$
\xi_ {j k} ^ {c, \text { MMSE }} \triangleq \min _ {v _ {j k} ^ {c}, g _ {j k} ^ {c}} \xi_ {j k} ^ {c} = 1 - r _ {j k} ^ {c}\tag{14a}
$$

$$
\xi_ {j k} ^ {\text { MMSE }} \triangleq \min _ {v _ {j k}, g _ {j k}} \xi_ {j k} = 1 - r _ {j k} ^ {p}\tag{14b}
$$

where $\xi _ { j k } ^ { c , \mathrm { M M S E } }$ and $\xi _ { j k } ^ { \mathrm { M M S E } }$ can be obtained at $g _ { j k } ^ { c , \mathrm { M M S E } } ;$ $g _ { j k } ^ { \mathrm { M M S E } } , \nu _ { j k } ^ { c , \mathrm { M M S E } } = ( \bar { \varepsilon _ { j k } ^ { c , \mathrm { M M S E } } } ) ^ { - 1 }$ , and $\nu _ { j k } ^ { \mathrm { M M S E } } = { ( \varepsilon _ { j k } ^ { \mathrm { M M S E } } ) } ^ { - 1 }$ We substitute constraints C8 into C1 in $\breve { \mathrm { P } } _ { 1 }$ . According to (14), the $\mathrm { P _ { 1 } }$ is rewritten as

$$
\mathrm{P} _ {2}: \max _ {\mathbf {W} _ {j}, \mathbf {C} _ {j}, \mathbf {q} _ {j} ^ {p}, \mathbf {g}, \mathbf {v}} \theta_ {j}\tag{15a}
$$

$$
\text { s.t. } \quad \sum_ {n = 1} ^ {N _ {\text { slot }}} \left(\mathbf {u} _ {n, j} \odot \left(\mathbf {C} _ {j i} + q _ {j i} ^ {p}\right)\right) \geq \delta \theta_ {j} \hat {d} _ {j i} \forall i \in \mathcal {Z} _ {j}\tag{15b}
$$

$$
1 - \xi_ {j k} \geq q _ {j i} ^ {p} \forall k \in \mathcal {G} _ {j i}, i \in \mathcal {Z} _ {j}\tag{15c}
$$

$$
1 - \xi_ {j k} ^ {c} \geq r _ {j} ^ {c} = \sum_ {i \in \mathcal {Z} _ {j}} C _ {j i} \forall k \in \mathcal {K} _ {j}\tag{15d}
$$

$$
C _ {j i} \geq 0 \forall i \in \mathcal {Z} _ {j}\tag{15e}
$$

$$
P _ {j} = | | \mathbf {w} _ {j} ^ {c} | | _ {2} ^ {2} + \sum_ {i \in \mathcal {Z} _ {j}} | | \mathbf {w} _ {j i} | | _ {2} ^ {2} \leq \frac {P _ {s}}{N _ {w}}\tag{15f}
$$

where $\theta _ { j }$ is the threshold of ROCD, and $\begin{array} { r l } { \mathbf { q } _ { j } ^ { p } } & { { } \triangleq } \end{array}$ $\{ q _ { j 1 } ^ { p } , \ldots , { \stackrel { \textstyle - p } { q _ { j i } } } , \ldots , q _ { j N _ { j } } ^ { p } \}$ is the thresholds for the minimum private rate of total beams in cluster $j . \textbf { v } \triangleq \{ \nu _ { j k } ^ { c } , \nu _ { j k } | k \} \in$ ${ \cal { K } } _ { j } , j \in { \mathcal { I } } \}$ and $\mathbf { g } \triangleq \{ g _ { j k } ^ { c } , g _ { j k } | k \in \mathcal { K } _ { j } , j \in \mathcal { T } \}$ are the sets of weights and equalizers, respectively. The equivalence between $P _ { 2 }$ and $\mathrm { P _ { 1 } }$ is demonstrated by observing that the WMSEs are decoupled in their respective equalizers and weights. Thus, the optimal values of v and g are derived by minimizing each WMSE individually, as indicated in (14), resulting in the MMSE solution. During a particular iteration of the algorithm, v and g are first updated according to the solution presented in (14). Subsequently, the set of precoding vector W and each auxiliary variable of $P _ { 2 }$ is updated by addressing $\hat { R } _ { \mathrm { R S } } ^ { \mathrm { M M S E } } ( \mathbf { W } )$ which is established by fixing v and g in $P _ { 2 } .$ . This is a convex problem that can be effectively tackled by CVX [41]. We can solve the $P _ { 2 }$ via Algorithm 1.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 1 RSMA-Enabled WMMSE Precoding Algorithm
1: Input: $P_s, N_w, N_{\text{slot}}, \varepsilon, \mathbf{D}, \mathbf{H}$.
2: Initialize: $n \leftarrow 0, \theta^{(n)} \leftarrow 0, \mathbf{W}$.
3: Fix the CBH strategy vector $\mathbf{u}$ of the $\mathrm{P}_0$.
4: repeat
5:    $n \leftarrow n + 1$.
6:    for $j = 1$ to $N_c$ do
7:    $(g_j^c, g_{jk}) \leftarrow (\arg \varepsilon_{jk}^{c, MMSE}, \arg \varepsilon_{jk}^{MMSE}) \forall j \in \mathcal{J}, k \in \mathcal{K}_j$.
8:    $(v_{jk}^c, v_{jk}) \leftarrow (1/\varepsilon_{jk}^{c, MMSE}, 1/\varepsilon_{jk}^{MMSE}) \forall j \in \mathcal{J}, k \in \mathcal{K}_j$.
9:    $(\theta^{(n)}, (\mathbf{r}_j^p)^{(n)}, \mathbf{C}^{(n)}, \mathbf{W}^{(n)}) \leftarrow \arg \hat{R}_{RS}^{MMSE}(\mathbf{W})$.
10:    end for
11: until $|\theta^{(n)} - \theta^{(n-1)}| \leq \varepsilon$.
12: Calculate the offered capacity of each cluster $R_j = \sum_{i \in \mathcal{Z}_j} \hat{r}_{ji}$ and store them in $\hat{\mathbf{R}}$.
13: Output: $\theta, \mathbf{C}, \mathbf{W}, \hat{\mathbf{R}}$.
</div>

## B. CBH Pattern Design With Spatial Isolation Property Problem

In this section, after the optimization of the precoding vector $\mathbf { W } _ { j }$ and common rate allocations $\mathbf { C } _ { j } .$ the problem of CBH pattern design may be transformed into

$$
\mathrm{P} _ {3}: \quad \max _ {\{\mathbf {u} _ {n} \} _ {n \in \mathcal {N}}} \min _ {i \in \mathcal {Z} _ {j}} \frac {\hat {g} _ {j i}}{\hat {d} _ {j i}}\tag{16a}
$$

$$
\begin{array}{l l} \text {s.t.} & \mathrm{C1,C5-C8.} \end{array}\tag{16b}
$$

${ \sf P } _ { 3 }$ is a binary optimization problem characterized by a vast solution space that involves $2 ^ { \bar { N } _ { \mathrm { s l o t } } \times Q }$ , where $\begin{array} { r } { Q = ( \mathbf { \Phi } _ { N _ { w } } ^ { N _ { c } } . } \end{array}$ ) signifies the number of all CBH patterns. ${ \sf P } _ { 3 }$ is a combinatorial problem featuring an enormous number of valid solutions, leading to significant computational complexity. Consequently, graph theory can be utilized to limit the search space. A binary matrix $\textbf { M } \in \{ 0 , 1 \} ^ { N _ { c } \times Q }$ is established to hold sum CBH patterns. If $\mathbf { m } _ { l } ^ { T } \mathbf { A } \mathbf { m } _ { l } = 0$ , where m<sub>l</sub> is each column of M, all effective clusters matrix associated with $\mathbf { Z } ^ { N _ { c } \times N _ { \nu } }$ , where $N _ { \nu }$ refers to the overall amount of viable CBH patterns. Each column of Z, represented by $z _ { k } ,$ corresponds to a feasible CBH pattern. Note that generating valid cluster sets inherently handle C5, C6, and C7 in ${ \sf P } _ { 3 }$ . Consequently, the optimization of the CBH pattern design can now be modeled by

$$
\mathrm{P} _ {4}: \quad \max _ {\{\mathbf {u} _ {n} \} _ {n \in \mathcal {N}}} \min _ {i \in \mathcal {Z} _ {j}} \frac {\hat {g} _ {j i}}{\hat {d} _ {j i}}\tag{17a}
$$

$$
\mathrm{s.t.} \hat {g} _ {j i} \geq \delta \hat {d} _ {j i} \forall i \in \mathcal {Z} _ {j}\tag{17b}
$$

$$
\hat {g} _ {j i} = \sum_ {n = 1} ^ {\mathrm{slot}} \left(\mathsf {u} _ {n, j} \odot \hat {r} _ {j i}\right) \forall i \in \mathcal {Z} _ {j}\tag{17c}
$$

where $\mathbf u _ { n } \ \in \ \{ z _ { 1 } , z _ { 2 } , \ldots , z _ { N _ { \nu } } \}$ indicates valid cluster sets and their specific activation periods.

Let vector $\hat { \mathbf { R } } = [ \hat { R } _ { 1 } , \hat { \mathbf { \Omega } } , \hat { \mathbf { \Omega } } , \hat { R } _ { j } , \mathbf { \Omega } , \hat { R } _ { N _ { c } } ] ^ { T }$ denote the offered capacity by each cluster after precoding when cluster is in service at one $T _ { \mathrm { s l o t } }$ , where $\hat { \textbf { R } } = T _ { \mathrm { s l o t } } \times \textbf { R }$ . By applying the feasible cluster set matrix Z, we introduce a matrix $\mathrm { ~ \bf ~ s ~ } \in \mathrm { \Omega }$ $\mathbb { R } ^ { N _ { c } \times N _ { \nu } }$ , where the kth column vector results from $\mathbf { s } _ { k } = \mathbf { z } _ { k } \odot \hat { \mathbf { R } } ,$ representing the offered capacity affected by each CBH pattern at one $T _ { \mathrm { s l o t } }$ . Through adding a slack variable λ simplifies the optimization problem is redefined as a maximization problem with constraint $( \hat { g } _ { j i } / \hat { d } _ { j i } ) \geq \lambda \triangleq \hat { g } _ { j i } \geq \lambda \hat { d } _ { j i }$ . λ is set as a positive integer variable denoting the period of operational timeslots for each viable cluster set. Consequently, $\hat { \mathbf { G } }$ is redefined as $\begin{array} { r } { \hat { \mathbf { G } } = \sum _ { k = 1 } ^ { N _ { \nu } } \left( \mathrm { s } _ { k } \times \eta _ { k } \right) } \end{array}$ , where $\hat { \mathbf { G } } = \widehat { [ G _ { 1 } , \hdots , G _ { j } , \hdots , G _ { N _ { c } } ] } ^ { T }$ is the vector of the offered capacity of $N _ { c }$ clusters within one $T _ { H } ,$ where the offered capacity of total beams in cluster j according to $\begin{array} { r } { \hat { G } _ { j } \ = \ \sum _ { i \in \mathcal { Z } _ { j } } \hat { g } _ { j i } } \end{array}$ . Thus, we reformulate the optimization problem by

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 2 CBH Pattern Design With Spatial Isolation Property Optimization Algorithm
1: Input: $N_{\text{slot}}, N_w, N_c, \delta, \mathbf{Z}, \mathbf{D}$.
2: Obtain $\hat{\mathbf{R}}$ via Algorithm 1.
3: Store all possible CBH patterns in $\mathbf{M}$.
4: Calculate the adjacency matrix $\mathbf{A}$ based on whether any two of $N_c$ clusters are adjacent to each other or not.
5: for $l = 1$ to $Q$ do
6: Obtain the $l$-th column of sum possible CBH pattern matrix $\mathrm{m}_l$.
7: if $m_l^T\mathbf{A}m_l = 0$ then
8: Obtain the $k$-th feasible CBH pattern $z_k$.
9: Calculate $s_k = z_k \odot \hat{\mathbf{R}}$.
10: else
11: $z_k$ is not a valid CBH pattern.
12: end if
13: end for
14: Store all valid CBH patterns in $\mathbf{Z}$.
15: Obtain $\eta = [\eta_1, \ldots \eta_k, \ldots, \eta_{N_v}]$ by solving $\mathrm{P}_5$.
16: Output: $\eta$.
</div>

$$
\mathrm{P} _ {5}: \max _ {\{\eta_ {k} \} _ {k = 1} ^ {N _ {v}}} \lambda\tag{18a}
$$

$$
\mathrm{s.t.} \quad \hat {\mathbf {G}} = \sum_ {k = 1} ^ {N _ {v}} (\mathrm{s} _ {k} \times \eta_ {k})\tag{18b}
$$

$$
\hat {G} _ {j} \geq \delta \lambda \hat {D} _ {j} \forall j \in \mathcal {J}\tag{18c}
$$

$$
\sum_ {k = 1} ^ {N _ {v}} \eta_ {k} = N _ {\mathrm{slot}}\tag{18d}
$$

where hopping events are quantified by the number of nonzero $\eta _ { k } .$ , while the associated active duration is derived from these values. $\mathrm { P } _ { 5 } ,$ , an integer programming issue, is efficiently resolved with the CVX solution package [41]. The procedure of the method is presented in Algorithm 2.

After solving the decoupled subproblem-1 and subproblem-2 individually, we propose an AO algorithm as detailed in Algorithm 3 to obtain the optimal offered capacity solution of $\mathrm { P _ { 0 } }$

## C. Timeslot-by-Timeslot CBH Pattern Design Based on Penalty Factor Problem

While ${ \sf P } _ { 3 }$ in Section III-B only calculates the total duration for which valid clusters within $N _ { w }$ clusters are activated, it does not calculate specific timeslots in which these patterns appear. It follows from the foregoing that $\begin{array} { r l } { \mathbf { u } _ { n } } & { { } = } \end{array}$ $[ u _ { n , 1 } , \ldots , u _ { n , j } , \ldots , u _ { n , N _ { c } } ] ^ { T }$ denotes the CBH pattern vector of dimension $N _ { c } ~ \times ~ 1$ at timeslot n. Therefore, u = $[ \mathbf { u } _ { 1 } , \dots , \mathbf { u } _ { n } , \dots , \mathbf { u } _ { N _ { \mathrm { s l o t } } } ]$ represents the CBH pattern matrix for all timeslots of dimension $N _ { c } \times N _ { \mathrm { s l o t } }$ . Referring to the literature [38], [42], the optimization problem can be formulated as

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 3 Proposed AO Algorithm
1: Input: $P_s, N_w, N_{\text{slot}}, \varepsilon, T_{\text{max}}, \mathbf{Z}, \mathbf{D}, \mathbf{H}$.
2: Initialize: $t \leftarrow 0, \hat{\mathbf{R}}^0 \leftarrow 0, \mathbf{u}^0 \leftarrow 0$, generate $\eta^0$ via allocating $N_{\text{slot}}$ timeslots to $N_c$ clusters randomly.
3: repeat
4: $t \leftarrow t + 1$
5: Obtain $\hat{\mathbf{R}}^t$ by using Algorithm 1 with the given $\hat{\mathbf{R}}^{t-1}$ and $\eta^{t-1}$.
6: Update $\eta^t$ according to Algorithm 2 with the given $\hat{\mathbf{R}}^t$.
7: until $|\hat{\mathbf{R}}^t - \hat{\mathbf{R}}^{t-1}| \leq \varepsilon$ or $t = T_{\text{max}}$.
8: $\hat{\mathbf{R}}^* = \hat{\mathbf{R}}^t, \eta^* = \eta^t$.
9: Output: $\hat{\mathbf{R}}^*, \eta^*$.
</div>

$$
\mathrm{P} _ {6}: \min _ {\{\mathbf {u} _ {n} \} _ {n \in \mathcal {N}}} \mathbf {u} ^ {T} \Omega \mathbf {u}\tag{19a}
$$

$$
\mathrm{s.t.} \quad \hat {G} _ {j} \geq \delta \hat {D} _ {j} \forall j \in \mathcal {J}\tag{19b}
$$

$$
\sum_ {j \in \mathcal {J}} u _ {n, j} \leq N _ {w} \forall n \in \mathcal {N}\tag{19c}
$$

$$
u _ {n, j} \in [ 0, 1 ] \forall n \in \mathcal {N}, j \in \mathcal {J}.\tag{19d}
$$

Constraint (19b) indicates that the offered capacity is greater than or equal to the minimum satisfied amount of the traffic demand. Constraint (19c) denotes that at most $N _ { w }$ clusters can be illuminated at each timeslot due to satellite load limitations. Constraint (19d) represents that the elements of optimization vector ${ \bf u } _ { n }$ is a binary number. Here, we assume that the penalty matrix  consists of a matrix of size $N _ { c } \times N _ { c }$ , which has the form as

$$
\Omega = \left[ \begin{array}{c c c c c} 0 & \dots & \rho_ {1, j} & \dots & \rho_ {1, N _ {c}} \\ \vdots & \ddots & \ddots & \ddots & \vdots \\ \rho_ {j, 1} & \ddots & \ddots & \ddots & \rho_ {j, N _ {c}} \\ \vdots & \ddots & \ddots & \ddots & \vdots \\ \rho_ {N _ {c}, 1} & \dots & \rho_ {N _ {c}, j} & \dots & 0 \end{array} \right]\tag{20}
$$

where $\rho _ { j , g }$ represents the interference penalty factor between cluster j and cluster g. The value is specifically expressed as $\rho _ { j , g } = [ 1 / \mathrm { m i n } _ { i \in \mathcal { Z } _ { j } , \nu \in \mathcal { Z } _ { g } }$ {dist(i, v)}] $\forall j , g \in { \mathcal { I } }$ , where i and v denote the activated beams in cluster j and cluster g, respectively. The denominator $\begin{array} { r } { \operatorname* { m i n } _ { i \in \mathcal { Z } _ { j } , \nu \in \mathcal { Z } _ { g } } \{ \mathrm { d i s t } ( i , \nu ) \} } \end{array}$ in expression $\rho _ { j , g }$ indicates the minimum spacing distance between these two clusters as shown in Fig. 3, as a measure of the degree of isolation between these clusters. The larger the value of $\rho _ { j , g } ,$ the greater the degree of interference between these two clusters. Thus,  is a symmetric matrix and has $\rho _ { j , g } = \rho _ { g , j } .$

![](images/1e689cf808492846debe1411608480ecd4df2adee278a50b8fc6dadc06d839af.jpg)  
Fig. 3. Illustration of the interference penalty factor $\rho _ { j , g }$ between cluster j and cluster g.

The problem is a binary quadratic programming with quadratic variables. The indefiniteness of the problem complicates its resolution. Consequently, without altering the optimal solution to the aforementioned problem, we transform it into a positive semi-definite $\tilde { \Omega } = \bar { \Omega } - \mathbf { \Omega } \lambda \mathbf { I } $ , where λ denotes the smallest eigenvalue of . The above problem can be given by

$$
\mathrm{P} _ {7}: \min _ {\{\mathbf {u} _ {n} \} _ {n \in \mathcal {N}}} \mathbf {u} ^ {T} \tilde {\Omega} \mathbf {u}\tag{21a}
$$

$$
\mathrm{s.t.} \quad \hat {G} _ {j} \geq \delta \hat {D} _ {j} \forall j \in \mathcal {J}\tag{21b}
$$

$$
\sum_ {j \in \mathcal {J}} u _ {n, j} \leq N _ {w} \forall n \in \mathcal {N}\tag{21c}
$$

$$
u _ {n, j} \in [ 0, 1 ] \forall n \in \mathcal {N}, j \in \mathcal {J}.\tag{21d}
$$

The problem can be solved through the applications of mixedinteger programming tool CVX [41] and the SDP-based branch and bound method [43]. But the complexity of this method is relatively high. Therefore, we design a heuristic decision method to solve $\mathrm { P } _ { 6 } ,$ as shown in Algorithm 4. The main idea of the algorithm is to select the cluster with the minimum interference with the already activated clusters for activation in each timeslot. Specifically, ${ \bf { X } } _ { n }$ is used to represent the set of activated clusters in line 2. Line 3 indicates that $\hat { \mathbf { R } } ^ { * }$ is obtained based on Algorithm 3. Line 4 shows <sub>the</sub> <sub>calculation</sub> <sub>of</sub> <sub>G</sub>ˆ <sub>according</sub> <sub>to</sub> <sub>(18b),</sub> <sub>which</sub> <sub>is</sub> <sub>used</sub> <sub>in</sub> subsequent processes. Lines 5–21 represent the design of the CBH pattern for $N _ { \mathrm { s l o t } }$ timeslots. Lines 6 and 7 indicate the random selection of cluster j for activation at timeslot n and the update of the set of activated clusters $\mathbf { x } _ { n } ,$ , respectively. Lines 8–20 describe the selection of the nonadjacent cluster with the minimum interference to the already activated clusters for activation.

After solving Algorithm 4, we propose a two-stage algorithm as detailed in Algorithm 5.

## D. Computational Complexity Analysis

In Algorithm 1, we use the WMMSE method to solve $P _ { 2 }$ with a complexity of $\mathcal { O } ( K ^ { 3 . 5 } N _ { t } ^ { 3 } )$ . In Algorithm 2, the total number of spatially isolated CBH patterns has a complexity of $\mathcal { O } ( C _ { N _ { c } } ^ { \hat { N } _ { w } } )$ . In utilizing the mixed-integer programming solver in the CVX solver, the worst-case complexity is $\mathcal { O } ( 2 ^ { N _ { \nu } } )$ . Therefore, the overall complexity of Algorithm 2 is $\mathcal { O } ( C _ { N _ { c } } ^ { N _ { w } } + 2 ^ { N _ { \nu } } )$ ). The complexity of Algorithm 3 is $\mathcal { O } ( T _ { \mathrm { m a x } } ( K ^ { 3 . 5 } N _ { t } ^ { 3 } + C _ { N _ { c } } ^ { N _ { w } } + 2 ^ { N _ { \nu } } ) )$ , where $T _ { \mathrm { m a x } }$ is the maximum number of iterations. The complexity of Algorithm 4 is $\mathcal { O } ( N _ { \mathrm { s l o t } } N _ { w } N _ { c } )$ . Finally, the complexity of the proposed Algorithm 5 is $\mathcal { O } ( T _ { \mathrm { m a x } } ( \dot { K } ^ { 3 . 5 } N _ { t } ^ { 3 } + C _ { N _ { c } } ^ { N _ { w } } + \dot { 2 } ^ { N _ { \nu } } ) + \dot { N _ { \mathrm { s l o t } } } \dot { N _ { w } } N _ { c } )$ In practical scenarios, a satellite typically covers dozens of cells. Due to the limitations of on-board power, the number of beams activated at each timeslot is generally small, resulting in relatively small values for the parameters $\dot { C } _ { N _ { c } } ^ { N _ { w } }$ and $2 ^ { N _ { \nu } }$ . Furthermore, as the number of satellites increases, the computational complexity of the proposed two-stage algorithm scales linearly with the number of satellites, demonstrating good scalability.

TABLE II

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 4 Timeslot-by-Timeslot CBH Pattern Design Based on Penalty Factor Problem
1: Input: $N_{\text{slot}}, N_w, N_c, \delta, \mathbf{A}, \mathbf{D}$.
2: Initialize: The set of clusters that are illuminated at timeslot n: $\mathbf{x}_n = \phi \forall n \in \mathcal{N}$.
3: Obtain $\hat{\mathbf{R}}^*$ according to Algorithm 3.
4: Calculate $\hat{\mathbf{G}}$ according to Eq. (18b).
5: for n = 1 to $N_{\text{slot}}$ do
6: Randomly select cluster j to light: $u_{n,j} = 1$.
7: Update $\mathbf{x}_n = \mathbf{x}_n \cup \{j\}$.
8: while $|\mathbf{x}_n| \leq N_w$ and $\hat{G}_j \geq \delta \hat{D}_j$ do
9: for g = 1 to $N_c$ do
10: if $\mathbf{u}_n^T \mathbf{A} \mathbf{u}_n = 0$ then
11: Calculate the penalty factor $\rho_{j,g}$ between
12: cluster g and illuminated clusters set $\mathbf{x}_n$.
13: else
14: $\rho_{j,g} = 1/2R$.
15: end if
16: end for
17: Find the cluster g with the least interference:
18: $g^* = \arg \min \rho_{j,g}$.
19: Light up cluster $g^*$ at timeslot n.
20: end while
21: end for
22: Output: Timeslot-by-timeslot CBH Pattern Design: u.
Algorithm 5 Proposed Two-Stage Algorithm
1: Input: Obtain $\hat{\mathbf{R}}^*$ and $\eta^*$ after solving Algorithm 3.
2: Obtain u by Algorithm 4.
3: u* = u.
4: Output: $\hat{\mathbf{R}}^*, \eta^*$ and u*.
</div>

## IV. PERFORMANCE SIMULATION

In this section, we present some numerical simulation results to verify the performance of objective function among RSMA+CBH scheme, NOMA+CBH scheme and SDMA+CBH scheme. All three schemes include precoding optimization. A CBH LEO satellite operating at 20 GHz in Ka-band covers an area with every beam radius of 39 km. We define the signal-to-noise ratio (SNR) as $P _ { s } / \sigma ^ { 2 }$ , where $P _ { s }$ is the total transmission power of the satellite, and $\sigma ^ { 2 }$ is the normalized noise and set to 1. The minimum satisfaction rate of traffic demand is specified as $\delta \ : = \ : 9 5 \%$ . Based on the simulation model described in Section II, the simulation

$$
G _ {\mathrm{max}}
$$

$$
G _ {R}
$$

$$
f _ {c}
$$

$$
\overline {{T}}
$$

$$
\theta_ {3 d B}
$$

$$
3 ^ {\circ}
$$

$$
(\mu_ {r a i n}, \sigma_ {r a i n})
$$

$$
j \mathrm{-th}
$$

$$
\sigma_ {j k} ^ {2}
$$

$$
N _ {t}
$$

$$
N _ {c}
$$

$$
\overline {{N _ {s l o t}}}
$$

$$
T _ {s l o t}
$$

$$
N _ {w}
$$

$$
T _ {H}
$$

$$
1 2 8 \times T _ {s l o t}
$$

$$
T _ {\mathrm{max}}
$$

$$
1 0 ^ {- 3}
$$

![](images/43c2aafeb80b0cd6ddc104c10e64c048a8ebfe298cdbc888fd35d1f6c4a9947a.jpg)  
Fig. 4. Iterative performance of the proposed algorithm.

parameters are detailed in Table II. Specifically, we set the traffic demand for cluster j generated randomly within each timeslot $T _ { \mathrm { s l o t } }$ to $D _ { j } \sim \mathcal { N } ( 1 2 , 0 . 5 )$ Mbps. Since the duration of $T _ { \mathrm { s l o t } }$ is very short, it is assumed that the statistical properties of traffic arrivals do not change drastically within a hopping window $T _ { H }$

## A. Convergence Analysis

Initially, we verify the convergence of the proposed RSMA+CBH scheme under different SNRs as depicted in Fig. 4. Notably, all configurations demonstrate satisfactory convergence within the initial nine iterations. Specifically, we show a small-scale example, assuming two users randomly assigned per frame $( \rho = 2 )$ . We evaluate the mean MMF of offered capacity of clusters when the SNR is 20, 25, and 30 dB within one $T _ { H }$ . The objective function consistently improves with each iteration, indicating that the algorithm’s performance is augmented by higher SNR.

![](images/d793aba0b54cbe9bf4c53e102d6e903ca9426b5d65dd07bd0bf0e3237f136dee.jpg)  
Fig. 5. Traffic demand versus offered capacity of each cluster.

![](images/25f1d2c3b8e1a55ce746eee2e0a929303b9d89279e5cda6018a87206d9cd4859.jpg)  
(a)

![](images/0c0048af5f865a2bbbdbac2cd1f15c112a30aeddd89688f1541b462e09c743fa.jpg)  
(b)  
Fig. 6. Traffic demand versus offered capacity of one CBH pattern. (a) Cluster 1. (b) Cluster 7.

## B. Total Matching Performance of ROCD

As shown in Fig. 5, under an SNR of 30dB, the proposed RSMA+CBH scheme outperforms the benchmark schemes NOMA+CBH and SDMA+CBH in terms of ROCD matching capacity. In addition, the offered capacity under our scheme is closely aligned with the traffic demand, which means that all of these clusters are largely satisfied by our approach. This is attributed to our method’s dual focus on-demand transmission and effective mitigation of interbeam interference within cluster. Fig. 6 depicts a randomly illuminated CBH pattern, e.g., clusters 1 and 7 are activated at a specific timeslot simultaneously. Our proposed scheme effectively mitigates the interbeam interference and leverages the synergistic effect of RSMA and multigroup multicast precoding. It can be seen that RSMA+CBH algorithm has a small amount of unused capacity in certain clusters. This tradeoff occurs because our primary objective is to maximize the fairness of matching capacity of the smallest beam within cluster, which inevitably leads to a certain amount of wasted resources. For instance, in Fig. 6(a) and (b), most of beams in both clusters can satisfy the traffic demand. However, the offered capacity will insufficient when the traffic demand exceeds the ability of beam’s offered capacity.

To demonstrate the effectiveness of on-board resource allocation, we conduct an evaluation of two distinct metrics for each cluster, focusing on both unmet capacity and unused capacity. Unmet capacity refers to the portion of the offered capacity that fails to meet the actual traffic demand and is defined as $\begin{array} { r } { C _ { \mathrm { u n m e t } } ^ { j } = \sum _ { i \in \mathcal { Z } _ { i } } { ( \hat { d } _ { j i } - \hat { g } _ { j i } ) } ^ { + } / T _ { H } } \end{array}$ , where $( x ) ^ { + } =$ max(0, x). In addition, unused capacity denotes the amount of offered capacity that exceeds traffic demand and is of the form $\begin{array} { r } { C _ { \mathrm { u n u s e d } } ^ { j } = \sum _ { i \in \mathcal { Z } _ { i } } { ( \hat { g } _ { j i } - \hat { d } _ { j i } ) } ^ { + } / T _ { H } } \end{array}$ . Table III illustrates the variation of matching performance when the variance of traffic demand is 0.5. Specifically, it examines unmet capacity, unused capacity, total mismatch capacity, and minimum satisfaction rate. The proposed RSMA+CBH scheme demonstrates lower levels of unmet capacity, indicating its superior performance in rate matching of ROCD. Compared to the baseline schemes NOMA+CBH and SDMA+CBH, the unmet capacity is reduced by 93.76% and 97.95%, the total mismatch capacity is reduced by 68.46% and 89.66%, and the minimum satisfaction rate is improved by 14.10% and 39.59%. Consequently, our proposed algorithm can effectively make the limited on-board resources match the uneven traffic demand on the ground. Since our proposed two-stage algorithm has a minimal unmet capacity, it can serve hotspot areas of IoT devices with high-traffic demand as efficiently as possible. In addition, we also list the minimum satisfaction rate values for the three algorithms as δ varies for the case of satisfying the dynamic distribution of $D _ { j } \sim \mathcal { N } ( 1 2 , 0 . 5 ) M b p s$ in Table IV. As can be seen from the table, when we set $\delta = 9 5 \%$ , the minimum satisfaction rate is maximum.

TABLE III  
COMPARISON OF UNMET CAPACITY, UNUSED CAPACITY, TOTAL MISMATCH CAPACITY, AND MINIMUM SATISFACTION RATE OF THREE ALGORITHMS

<table><tr><td>Algorithms</td><td>Unmet Capacity (Mbps)</td><td>Unused Capacity (Mbps)</td><td>Total Mismatch Capacity (Mbps)</td><td>Minimum Satisfaction Rate (%)</td></tr><tr><td>RSMA+CBH</td><td>0.8607</td><td>3.4908</td><td>4.3515</td><td>96.28</td></tr><tr><td>NOMA+CBH</td><td>13.7951</td><td>0</td><td>13.7951</td><td>82.18</td></tr><tr><td>SDMA+CBH</td><td>42.0743</td><td>0</td><td>42.0743</td><td>56.69</td></tr></table>

TABLE IV

MINIMUM SATISFACTION RATE VALUES FOR THE THREE ALGORITHMS AS δ VARIES FOR THE DYNAMIC DISTRIBUTION OF $D _ { j } \sim \mathcal { N } ( 1 2 , 0 . 5 ) M b p s$

<table><tr><td>Algorithms</td><td> $\delta = {93}\%$ </td><td> $\delta = {94}\%$ </td><td> $\delta = {95}\%$ </td><td> $\delta = {96}\%$ </td><td> $\delta = {97}\%$ </td></tr><tr><td>RSMA+CBH</td><td>95.83</td><td>95.97</td><td>96.28</td><td>96.03</td><td>96.05</td></tr><tr><td>NOMA+CBH</td><td>81.89</td><td>81.73</td><td>82.18</td><td>81.97</td><td>82.03</td></tr><tr><td>SDMA+CBH</td><td>56.53</td><td>56.61</td><td>56.69</td><td>56.62</td><td>56.43</td></tr></table>

Fig. 7 illustrates the relationship between the variance of the traffic demand of clusters and total mismatch capacity among three schemes. As the variance of traffic demand in clusters increases, namely, the difference in the distribution of traffic demand becomes more evident, the total mismatch capacity of three schemes keeps increasing. However, as the variance gradually increases, the total mismatch capacity of the proposed RSMA+CBH scheme remains nearly unchanged. When the variance increases from 0.1 to 0.5, the growth rate of the total mismatch capacity of the baseline schemes NOMA+CBH and SDMA+CBH is 4.29 times and 6.43 times higher than that of the proposed RSMA+CBH scheme, respectively. This indicates that the proposed RSMA+CBH scheme can effectively adapt to varying traffic demand distributions, thereby enhancing the efficient utilization of the offered capacity.

![](images/4575d98094a60be0271f91374f07dbe5547acc5661210cd0bafb5688d71e9950.jpg)

Fig. 7. Total mismatch capacity versus the variance of the traffic demand in clusters.  
![](images/47ca5d3f2e0c54adc272cc43b8faaa661d2fceaee073048168b7a36f3a116665.jpg)  
Fig. 8. Total MMF of offered capacity versus SNR, ρ = 2, 4, 6.

## C. Total MMF Performance of Offered Capacity

Fig. 8 shows the variation of the total MMF of offered capacity with increasing SNR for different numbers of users per frame, particularly in the cases where each frame has two, four, and six users. It can be observed that as the SNR increases, the total MMF of offered capacity grows for all three schemes regardless of the number of users, with the RSMA+CBH scheme outperforming the others. When the SNR increases from 20 dB to 40 dB, with two, four, and six users in each frame, the total MMF of offered capacity for RSMA+CBH scheme increases by 43.56%, 59.52%, and 65.21%, respectively, compared to the NOMA+CBH scheme. Meanwhile, the corresponding increases relative to the SDMA+CBH scheme are 77.12%, 66.53%, and 67.73%, respectively. This is due to the fact that RSMA simultaneously leverages both nonorthogonal transmission and precoding strategies, whereas NOMA and SDMA employ nonorthogonal transmission and precoding strategies separately. RSMA provides a more generalized multiple access framework through rate splitting at the transmitter and SIC at the receiver, effectively bridging the NOMA scheme, which fully decodes interference, and the SDMA scheme, which treats interference as noise.

![](images/2204f9f3f4b221f450e516af050cd20d7f4a31df705fb0f2d9aabbc50f064198.jpg)  
Fig. 9. Tradeoffs between fairness and power efficiency versus SNR, $\rho =$ 2, 4, 6.

In addition, we demonstrate the sensitivity of the total MMF of offered capacity for all discussed methods to an increase in the number of users per frame at different SNRs. Considering the scenarios where each frame has two, four, and six users, it can be observed that increasing the multicast group size degrades the performance of three schemes. This performance degradation occurs because all users within a beam share a common precoding vector, and the rate of the beam is constrained by the user with the lowest SNR. Furthermore, we can observe that as the SNR increases, the gap between the objective function values of RSMA+CBH and other two schemes grows. This indicates that the gain of the proposed RSMA+CBH scheme grows with the increasing available power from the satellite. The objective function value of the RSMA+CBH scheme increases gradually with the increase of SNR, while the other schemes tend to stabilize. This is because RSMA+CBH can utilize power more effectively to manage interbeam interference. Moreover, RSMA+CBH consistently outperforms other two schemes in terms of MMF rate gain, regardless of system load, thereby ensuring beam fairness.

Fig. 9 shows the tradeoffs between fairness and power efficiency for all the discussed methods with different SNRs for different numbers of users per frame. To ensure the consistency of the units, we define power efficiency as $P _ { \mathrm { u s e } } / P _ { s } ,$ where $P _ { \mathrm { u s e } }$ denotes the power used in the beam where the ROCD is located. The weight factors of fairness and power efficiency are set to 0.5, respectively. We can see in Fig. 9 that the tradeoffs of all the algorithms can be improved with the increase of SNR. In the low SNR range of 20–30 dB, the improvements in tradeoffs are more pronounced, while in the high SNR range of 30–40 dB, the enhancements are less noticeable. This is because when the power provided is low, we need to use almost all of the power, and the power boost is more pronounced. When the power provided is higher, we do not use the full power.

![](images/6a7d4c0dbcde7237f0ed7f542ee4e2e06e511aae06f7471079b77ab5a8014c43.jpg)  
Fig. 10. Ergodic MMF of offered capacity versus SNR, $\sigma _ { e } ^ { 2 } = { 0 } ^ { \circ } , { 5 } ^ { \circ } , { 1 0 } ^ { \circ }$

## D. Impact of Imperfect Channel State Information at Transmitter

Furthermore, to extend the evaluation of the proposed RSMA+CBH scheme in CBH LEO satellite downlink scenario, we also investigate the sensitivity of the ergodic MMF of offered capacity to the increased uncertainty of imperfect channel state information at transmitter (CSIT) at different SNRs for the three schemes in Fig. 10. We assume two users per frame in the simulation scenario. Then, we model the uncertainty of the CSIT based on [44]. The phase error vector is assumed to follow a normal distribution $\mathcal { N } ( 0 , \sigma _ { e } ^ { 2 } \mathbf { I } )$ with a variance of $\sigma _ { e } ^ { 2 }$ . When $\sigma _ { e } ^ { 2 } = 0 ^ { \circ }$ , it implies that the CSIT is perfect and has no phase error. It can be observed that under perfect CSIT, the achievable target values for all three schemes are higher than those under imperfect CSIT. As the value of $\sigma _ { e } ^ { 2 }$ increases, i.e., the CSIT uncertainty increases, the performance of ergodic MMF of offered capacity decreases for all methods, but the RSMA+CBH scheme outperforms the other two schemes in all scenarios. When SNR = 30 dB, from $\sigma _ { e } ^ { 2 } = 0 ^ { \circ }$ to $\sigma _ { e } ^ { 2 } = 5 ^ { \circ }$ and $\sigma _ { e } ^ { 2 } = { 1 0 } ^ { \circ }$ the ergodic MMF of offered capacity decreases by 23.46% and 25.85% for RSMA+CBH scheme. For NOMA+CBH scheme, the corresponding decreases are 24.96% and 27.01%, while for SDMA+CBH scheme, the decreases are 26.91% and 28.09%, respectively. In CBH LEO satellite system, the RSMA scheme demonstrates stronger robustness against imperfect CSIT compared to the other two schemes by partially decoding the interference and treating the remaining interference as noise. This advantage of RSMA effectively addresses the challenges posed by imperfect CSIT in the CBH LEO satellite communication system.

## V. CONCLUSION

In this article, we investigate the performance of RSMAenabled CBH LEO satellite IoT system in multigroup multicast scenario. We consider a two-stage algorithm to solve the MINCP problem by jointly optimizing precoding, common rate allocation and CBH pattern design. This is achieved through a combination of the WMMSE method, graph theory-based integer programming, and a heuristic decision method for improving the ROCD performance of beams within activated clusters. Specifically, we eliminate intercluster interference via spatial isolation and interbeam interference within clusters by using RSMA technique on CBH LEO satellite. Simulation results demonstrate that our proposed RSMA+CBH scheme exhibits superior performance compared to the baseline schemes for the system to obtain total MMF of ROCD enhancement, diverse number of IoT users per beam, different variance changes of traffic demand and robustness under imperfect CSIT scenario. The research in this article can provide guidance for the design of CBH LEO satellite IoT systems.

## REFERENCES

[1] Z. Lin, L. Kuang, B. Liu, C. Jiang, and J. Jin, “A low-complexity returnlink beam-hopping scheduling for NGSO mega-constellations with dynamic topology and uneven traffic,” IEEE Internet Things J., vol. 12, no. 11, pp. 16695–16710, Jun. 2025, doi: 10.1109/JIOT.2025.3532928.

[2] A. Mahmood et al., “Industrial IoT in 5G-and-beyond networks: Vision, architecture, and design trends,” IEEE Trans. Ind. Informat., vol. 18, no. 6, pp. 4122–4137, Jun. 2022.

[3] N. Y. Philip, J. J. P. C. Rodrigues, H. Wang, S. J. Fong, and J. Chen, “Internet of Things for in-home health monitoring systems: Current advances, challenges and future directions,” IEEE J. Sel. Areas Commun., vol. 39, no. 2, pp. 300–310, Feb. 2021.

[4] F. Guo, F. R. Yu, H. Zhang, X. Li, H. Ji, and V. C. M. Leung, “Enabling massive IoT toward 6G: A comprehensive survey,” IEEE Internet Things J., vol. 8, no. 15, pp. 11891–11915, Aug. 2021.

[5] M. Vaezi et al., “Cellular, wide-area, and non-terrestrial IoT: A survey on 5G advances and the road toward 6G,” IEEE Commun. Surveys Tuts., vol. 24, no. 2, pp. 1117–1174, 2nd Quart., 2022.

[6] X. Tang, Y. Xu, L. Huang, Q. Ning, and H. Ullah, “A multiarea on-demand classification constellation design for satellite IoT,” IEEE Internet Things J., vol. 11, no. 13, pp. 23889–23905, Jul. 2024.

[7] J. Zhang, K. Wang, R. Li, Z. Chang, X. Zhang, and W. Wang, “MaCro: Mega-constellations routing systems with multi-edge crossdomain features,” IEEE Wireless Commun., vol. 30, no. 6, pp. 69–76, Dec. 2023.

[8] Y. Couble, C. Rosenberg, E. Chaput, J.-B. Dupé, C. Baudoin, and A.-L. Beylot, “Two-color scheme for a multi-beam satellite return link: Impact of interference coordination,” IEEE J. Sel. Areas Commun., vol. 36, no. 5, pp. 993–1003, May 2018.

[9] S. Panthi, D. Breynaert, C. McLain, and J. King, “Beam hopping— A flexible satellite communication system for mobility,” in Proc. 35th AIAA Int. Commun. Satell. Syst. Conf., 2017, pp. 1–13.

[10] Z. Lin, Z. Ni, L. Kuang, C. Jiang, and Z. Huang, “Satellite-terrestrial coordinated multi-satellite beam hopping scheduling based on multiagent deep reinforcement learning,” IEEE Trans. Wireless Commun., vol. 23, no. 8, pp. 10091–10103, Aug. 2024.

[11] Digital Video Broadcasting (DVB); Second Generation Framing Structure, Channel Coding and Modulation Systems for Broadcasting, Interactive Services, News Gathering and Other Broadband Satellite Applications; Part 2: DVB-S2 Extensions (DVB-S2X), ETSI Standard TR 102 376-2, Jan. 2021.

[12] J. Anzalchi et al., “Beam hopping in multi-beam broadband satellite systems: System simulation and performance comparison with nonhopped systems,” in Proc. 5th Adv. Satell. Multimedia Syst. Conf. 11th Signal Process. Space Commun. Workshop, 2010, pp. 248–255.

[13] M. G. Kibria, E. Lagunas, N. Maturo, D. Spano, and S. Chatzinotas, “Precoded cluster hopping in multi-beam high throughput satellite systems,” in Proc. IEEE Glob. Commun. Conf. (GLOBECOM), 2019, pp. 1–6.

[14] V. K. Gupta, V. N. Ha, E. Lagunas, H. Al-Hraishawi, L. Chen, and S. Chatzinotas, “Combining time-flexible GEO satellite payload with precoding: The cluster hopping approach,” IEEE Trans. Veh. Technol., vol. 72, no. 12, pp. 16508–16523, Dec. 2023.

[15] M. G. Kibria, H. Al-Hraishawi, E. Lagunas, S. Chatzinotas, and B. Ottersten, “Joint beam hopping and carrier aggregation in high throughput multibeam satellite systems,” IEEE Access, vol. 10, pp. 122125–122135, 2022.

[16] Z. Shuang, Z. Xing, W. Peng, and W. Wenbo, “Joint beam scheduling and power optimization for beam hopping LEO satellite systems,” China Commun., vol. 21, no. 10, pp. 1–14, Oct. 2024.

[17] V. N. Ha, T. T. Nguyen, E. Lagunas, J. C. M. Duncan, and S. Chatzinotas, “GEO payload power minimization: Joint precoding and beam hopping design,” in Proc. IEEE Glob. Commun. Conf. (GLOBECOM), 2022, pp. 6445–6450.

[18] F. Tian, L. Huang, G. Liang, X. Jiang, S. Sun, and J. Ma, “An efficient resource allocation mechanism for beam-hopping based leo satellite communication system,” in Proc. IEEE Int. Symp. Broadband Multimedia Syst. Broadcast. (BMSB), 2019, pp. 1–5.

[19] Z. Wu, P. Ren, and D. Xu, “Flexible resource allocation for differentiated QoS provisioning in beam-hopping satellite communications system,” in Proc. IEEE 95th Veh. Technol. Conf. (VTC), 2022, pp. 1–5.

[20] T. Li, R. Yao, Y. Fan, X. Zuo, and L. Jiang, “Multiobjective optimization for beam hopping and power allocation in dual satellite cooperative transmission networks,” IEEE Syst. J., vol. 17, no. 3, pp. 3870–3881, Sep. 2023.

[21] A. Wang, L. Lei, E. Lagunas, S. Chatzinotas, A. I. Pérez-Neira, and B. Ottersten, “Joint optimization of beam-hopping design and NOMAassisted transmission for flexible satellite systems,” IEEE Trans. Wireless Commun., vol. 21, no. 10, pp. 8846–8858, Oct. 2022.

[22] A. Wang, L. Lei, E. Lagunas, S. Chatzinotas, A. I. P. Neira, and B. Ottersten, “Joint beam-hopping scheduling and power allocation in NOMA-assisted satellite systems,” in Proc. IEEE Wireless Commun. Netw. Conf. (WCNC), 2021, pp. 1–6.

[23] X. Zhang et al., “A unified NOMA framework in beam-hopping satellite communication systems,” IEEE Trans. Aerosp. Electron. Syst., vol. 59, no. 5, pp. 5390–5404, Oct. 2023.

[24] S. M. R. Islam, N. Avazov, O. A. Dobre, and K.-S. Kwak, “Powerdomain non-orthogonal multiple access (NOMA) in 5G systems: Potentials and challenges,” IEEE Commun. Surveys Tuts., vol. 19, no. 2, pp. 721–742, 2nd Quart., 2017.

[25] Y. Mao, B. Clerckx, and V. O. K. Li, “Rate-splitting multiple access for downlink communication systems: Bridging, generalizing, and outperforming SDMA and NOMA,” EURASIP J. Wireless Commun. Netw., vol. 2018, no. 1, p. 133, May 2018.

[26] Y. Mao, O. Dizdar, B. Clerckx, R. Schober, P. Popovski, and H. V. Poor, “Rate-splitting multiple access: fundamentals, survey, and future research trends,” IEEE Commun. Surveys Tuts., vol. 24, no. 4, pp. 2073–2126, 4th Quart., 2022.

[27] L. Yin and B. Clerckx, “Rate-splitting multiple access for multigroup multicast and multibeam satellite systems,” IEEE Trans. Commun., vol. 69, no. 2, pp. 976–990, Feb. 2021.

[28] H. Cui, L. Zhu, Z. Xiao, B. Clerckx, and R. Zhang, “Energy-efficient RSMA for multigroup multicast and multibeam satellite communications,” IEEE Wireless Commun. Lett., vol. 12, no. 5, pp. 838–842, May 2023.

[29] Z. W. Si, L. Yin, and B. Clerckx, “Rate-splitting multiple access for multigateway multibeam satellite systems with feeder link interference,” IEEE Trans. Commun., vol. 70, no. 3, pp. 2147–2162, Mar. 2022.

[30] J. Huang, Y. Yang, L. Yin, D. He, and Q. Yan, “Deep reinforcement learning-based power allocation for rate-splitting multiple access in 6G LEO satellite communication system,” IEEE Wireless Commun. Lett., vol. 11, no. 10, pp. 2185–2189, Oct. 2022.

[31] A. Wang, L. Lei, E. Lagunas, A. I. Pérez-Neira, S. Chatzinotas, and B. Ottersten, “NOMA-enabled multi-beam satellite systems: Joint optimization to overcome offered-requested data mismatches,” IEEE Trans. Veh. Technol., vol. 70, no. 1, pp. 900–913, Jan. 2021.

[32] D. Christopoulos, S. Chatzinotas, and B. Ottersten, “Multicast multigroup precoding and user scheduling for frame-based satellite communications,” IEEE Trans. Wireless Commun., vol. 14, no. 9, pp. 4695–4707, Sep. 2015.

[33] J. Wang, L. Zhou, K. Yang, X. Wang, and Y. Liu, “Multicast precoding for multigateway multibeam satellite systems with feeder link interference,” IEEE Trans. Wireless Commun., vol. 18, no. 3, pp. 1637–1650, Mar. 2019.

[34] V. Joroughi, M. Á. Vázquez, and A. I. Pérez-Neira, “Generalized multicast multibeam precoding for satellite communications,” IEEE Trans. Wireless Commun., vol. 16, no. 2, pp. 952–966, Feb. 2017.

[35] S. Gopalam, D. Kudathanthirige, I. B. Collings, S. V. Hanly, H. Inaltekin, and P. Whiting, “Distributed IoT communications with LEO satellites: QoS performance and terminal attempt rate schemes,” IEEE Open J. Commun. Soc., vol. 5, pp. 7400–7418, 2024.

[36] N. P. Eberechukwu, M. Onyekwelu, and D. Yoon, “Extended DL coverage in SAGIN: Cell association and resource allocation with beam hopping LEO,” IEEE Internet Things J., vol. 12, no. 5, pp. 6014–6028, Mar. 2025.

[37] S. Zhang, R. Chai, C. Liang, and Q. Chen, “Dynamic resource allocation for multibeam satellite communication systems,” IEEE Internet Things J., vol. 11, no. 22, pp. 36907–36921, Nov. 2024.

[38] L. Chen, E. Lagunas, S. Chatzinotas, and B. Ottersten, “Satellite broadband capacity-on-demand: Dynamic beam illumination with selective precoding,” in Proc. 29th Eur. Signal Process. Conf. (EUSIPCO), 2021, pp. 900–904.

[39] S. S. Christensen, R. Agarwal, E. De Carvalho, and J. M. Cioffi, “Weighted sum-rate maximization using weighted MMSE for MIMO-BC beamforming design,” IEEE Trans. Wireless Commun., vol. 7, no. 12, pp. 4792–4799, Dec. 2008.

[40] Y. Mao, B. Clerckx, and V. O. K. Li, “Rate-splitting for multiantenna non-orthogonal unicast and multicast transmission: Spectral and energy efficiency analysis,” IEEE Trans. Commun., vol. 67, no. 12, pp. 8754–8770, Dec. 2019.

[41] M. Grant and S. Boyd. “CVX: MATLAB software for disciplined convex programming, Version 2.1.” Mar. 2014. [Online]. Available: http://cvxr.com/cvx

[42] Z. Lin, Z. Ni, L. Kuang, C. Jiang, and Z. Huang, “Multi-satellite beam hopping based on load balancing and interference avoidance for NGSO satellite communication systems,” IEEE Trans. Commun., vol. 71, no. 1, pp. 282–295, Jan. 2023.

[43] Z.-Q. Luo, W.-K. Ma, A. M.-C. So, Y. Ye, and S. Zhang, “Semidefinite relaxation of quadratic optimization problems,” IEEE Signal Process. Mag., vol. 27, no. 3, pp. 20–34, May 2010.

[44] J. Liu, Y. L. Guan, Y. Ge, L. Yin, and B. Clerckx, “Energy efficiency of rate-splitting multiple access for multibeam satellite communications,” in Proc. IEEE 97th Veh. Technol. Conf. (VTC), 2023, pp. 1–5.

![](images/1180225faa68764bad37745e083a913f0d367269aaefa860be9717a8bff9881e.jpg)  
Xi Han received the B.S. degree from Space Engineering University, Beijing, China, in 2022, where she is currently pursuing the Ph.D. degree.  
Her research interests include satellite communication, beam hopping, rate-splitting multiple access, and resource allocation.

![](images/11ff829beaad05e8e8d0a2a2b0688cf4746d3e2baf039d19bdce419a764231b9.jpg)

Shibing Zhu received the B.S. degree from the Equipment College, Beijing, China, in 1992, the M.S. degree from National Defense University, Beijing, in 1997, and the Ph.D. degree from Wuhan University of Technology, Wuhan, China, in 2009.

He is currently a Professor and a Doctoral Supervisor with Space Engineering University, Beijing. His current research interests include spatial information network and security, and 5G mobile communication.

![](images/6e8c7818ecb594efb39ad22fe2d675530c5ccc66963167ca3fc65389c4f6e5a7.jpg)

Yijie Mao (Member, IEEE) received the first B.Eng. degree from Beijing University of Posts and Telecommunications, Beijing, China, in 2014, the second B.Eng. (Hons.) degree from the Queen Mary University of London, London, U.K., in 2014, and the Ph.D. degree from the Electrical and Electronic Engineering Department, University of Hong Kong, Hong Kong, China, in 2018.

She was a Postdoctoral Research Fellow with the University of Hong Kong, from 2018 to 2019 and a Postdoctoral Research Associate with the

Communications and Signal Processing Group, Department of the Electrical and Electronic Engineering, Imperial College London, London, from 2019 to 2021. Since 2021, she has been an Assistant Professor with the School of Information Science and Technology, ShanghaiTech University, Shanghai, China. Her research interests include the design of future wireless communications and artificial intelligence-empowered wireless networks.

Dr. Mao receives the Best Paper Awards of EURASIP Journal on Wireless Communications and Networking in 2022 and the IEEE International Mediterranean Conference on Communications and Networking in 2023, the Exemplary Reviewers for the IEEE TRANSACTIONS ON COMMUNICATIONS in 2021 and the IEEE COMMUNICATIONS LETTERS in 2022 and 2023. She is currently serving as an Associate Editor for IEEE COMMUNICATIONS SURVEYS AND TUTORIALS and IEEE COMMUNICATIONS LETTERS. She was the Lead Guest Editor of one special issue of IEEE TRANSACTIONS ON GREEN COMMUNICATIONS AND NETWORKING, and also a Guest Editor of three special issues of IEEE JOURNAL ON SELECTED AREAS IN COMMUNICATIONS and IEEE OPEN JOURNAL OF THE COMMUNICATIONS SOCIETY. She has been a Workshop Co-Chair of 2020–2024 IEEE ICC, 2021–2023 IEEE WCNC, and 2020–2022 IEEE PIMRC, and she has been a technical program committee member of many symposia on wireless communication for several leading international IEEE conferences. She has been recognized as the World’s Top 2% Scientists by Stanford University in 2023 and 2024.

![](images/f3eee8fe64789fb68c8679adb97338e5b22de2088a6994f785a2cf454e829a19.jpg)

He was a Visiting Professor with the Florida Institution of Technology, Melbourne, FL, USA, in 2006, The University of Tokyo, Bunkyo, Japan, in¯ 2015, and the University of Edinburgh, Edinburgh, U.K., in 2018, respectively. He is currently a Full Professor with the School of Electronic and Information Engineering, Beihang University. He received the support of the New Century Excellent

Rongke Liu (Senior Member, IEEE) received the B.S. and Ph.D. degrees from Beihang University, Beijing, China, in 1996 and 2002, respectively.

![](images/d91851780046dc4853f86068255cf9a042719ad35933fab7ca31fc93a5303366.jpg)

Talents Program from the Minister of Education, China. He has attended many special programs, such as China Terrestrial Digital Broadcast Standard. He has published over 200 papers in international conferences and journals. He has been granted over 50 patents. His research interest covers wireless communication and space information network.

Huanxi Cui received the Ph.D. degree from the Department of Electronic and Information Engineering, Beihang University, Beijing, China, in 2024.

beamforming, movable antenna, communication LLM, and deep meta learning.

He is currently a Research Fellow with the National Research Center, Tsinghua University, Beijing. His current research interests include the mobility management of heterogeneous networks, space–air–ground integrated network architecture, computing power network, digital twin, rate-splitting multiple access, optimization theory, precoding,

![](images/46e77a7b13187897c93f013cebc62df9b2f43957662e690320af641cfb5f66e2.jpg)

Jianmei Dai received the B.S. degree in communication engineering, the M.S. degree in communication and information systems, and the Ph.D. degree in information and communication engineering from Beijing University of Posts and Telecommunications, Beijing, China, in 2004, 2007, and 2021, respectively.

He was a Visiting Scholar with Auburn University, Auburn, AL, USA, from 2019 to 2020. He is currently an Associate Professor with Space Engineering University, Beijing. He is also an

Associate Professor with Beijing University of Posts and Telecommunications. His research interests include optimization theory, machine learning and their applications in wireless multimedia transmission, wireless networks, and satellite communications.
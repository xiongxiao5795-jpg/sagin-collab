# AoI Minimization Based on Deep Reinforcement Learning and Matching Game for IoT Information Collection in SAGIN

Guobin Zhang , Member, IEEE, Xin Wei, Xiao Tan, Student Member, IEEE, Zhu Han , Fellow, IEEE, and Guangchi Zhang

Abstract— A space-air-ground integrated network consisting of a satellite, high altitude platforms (HAPs), unmanned aerial vehicles (UAVs), and terrestrial Internet of Things (IoT) devices is constructed to collect wide-area information. The IoT devices sense the environmental information, the UAVs fly to collect data, and the HAPs deliver the computation results to the satellite. In order to improve the information freshness, the age of information (AoI) of the system is minimized by the UAV trajectory design and network configuration under the cost and practical constraints. The optimization is decomposed into two stages, which are jointly conducted by the HAPs and UAVs. In the first stage, each UAV and IoT device cluster are paired, and the UAV obtains the minimum AoI along with the optimal destined position by deep reinforcement learning (DRL). Afterwards, the HAP performs the matching between the UAVs and the IoT device clusters by the Gale-Shapley algorithm. In the second stage, the HAPs complete the configuration of the coverage area and height of the HAPs and UAVs by the soft actor-critic DRL algorithm. The extensive simulation verifies the AoI deduction of the proposed scheme and depicts the regularities of network configuration and UAV trajectory design for the minimum AoI achievement.

Received 16 January 2024; revised 22 June 2024 and 20 November 2024; accepted 24 December 2024. Date of publication 3 January 2025; date of current version 18 August 2025. This work is supported by the Guangdong Basic and Applied Basic Research Foundation (2023A1515140003, 2023A1515011980), NSF ECCS-2302469, Toyota. Amazon and Japan Science and Technology Agency (JST) Adopting Sustainable Partnerships for Innovative Research Ecosystem (ASPIRE) JPMJAP2326, the Guangdong Science and Technology Plan Project (2022A0505050023), the Jiangxi ICMI BD+ Project (2024JXRH0Y02), and the National Natural Science Foundation of China (62171188). An earlier version of this paper was presented at the International Conference on Intelligent Computing and Signal Processing, Xi’an, China, April 2022 [DOI: 10.1109/ICSP54964.2022.9778637]. The associate editor coordinating the review of this article and approving it for publication was M. C. Gursoy. (Corresponding author: Guangchi Zhang.)

Guobin Zhang is with the School of Low-Altitude Equipment and Intelligent Control, Guangzhou Maritime University, Guangzhou 510725, China (e-mail: guobinzh@163.com).

Index Terms— Space-air-ground integrated network, age of information, network configuration, UAV trajectory design, deep reinforcement learning.

## I. INTRODUCTION

technology, the wide-area Internet of Things (IoT) networks have grown as a significant paradigm in B5G/6G mobile communications and been forecasted to increase at a 22 percent annual rate between 2023 and 2026 [2]. The IoT networks embody the communication and interaction between the controllers and sensors to collect data and leverage information for environment sensing, equipment monitoring and system construction. The large-scale sensors of IoT have been widely utilized in various fields as industry, agriculture and transportation, including in the remote areas (e.g. forests, mines, oceans, deserts) and the vast urban/suburban areas for wide natural environment observation and smart city construction [3], [4]. However, limited by geographical conditions, the sensors in the remote regions may be out of the coverage of terrestrial cellular networks so that the reliable data delivery becomes hard to be guaranteed. Meanwhile, with the explosive increase of the IoT data in cities, cellular networks face difficulties to achieve the expected large capacity and low latency especially in crowed area [5]. All these issues pose severe challenges to the conventional IoT networks for wide information collection and high efficient data delivery.

Satellite communications have been employed in IoT networks owing to the advantages of wide coverage and communication provision for hard-deployed geographic areas [6]. However, due to the long distance between IoT devices and satellite, the low data rate and inherent large latency makes negative impacts on the satellite application in IoT [7]. In recent years, unmanned aerial vehicles (UAVs) have been proposed as relays or air base stations to aid IoT communications due to high maneuverability, superior flexibility and low cost [8], [9], [10]. The data collected by UAVs were processed locally or delivered to the ground server for treatment. However, due to the insufficient computation abilities of UAVs and possible unavailability of the central server, it is difficult for these strategies to be implemented in practical wide-area IoT systems.

To realize wide coverage, flexible data collection and global data processing simultaneously, the satellite and UAVs have been combined with IoT devices to form a spaceair-ground integrated network (SAGIN), which is envisioned as the important trend of IoT networks in the 6G wireless communications [11]. The IoT data collection based on SAGIN has aroused wide attentions mainly focusing on transmission control, offloading design and resource coordination [12], [13]. In [14], UAV was employed in SAGIN to collect the sensory IoT data, and two back transmission modes including from UAVs to ground and through the relay of satellite were designed for the delay-tolerant and delaysensitive data, respectively. A SAGIN architecture was built in [15] to collect the computing tasks of IoT devices and make offloading decision for delay minimization. Furthermore, Chen et al. [16] proposed a distributionally robust latency optimization algorithm for computation offloading between a base station, UAV and satellite. Mostly in these works, the satellite processed the UAV-collected data, controlled the system and coordinated the resources globally. However, due to the limited power and high complexity of global management, the controlling and computing tasks still place a heavy burden for satellite.

To improve the IoT data collection efficiency, lots of works have been contributed on the UAV trajectory optimization in UAV-aided networks [17], [18]. Initially, the trajectory design was explored on the data collection network with one single UAV. Gong et al. [19] formulated a joint optimization of the data collection intervals, UAV speed and sensor power to minimize the UAV flight time. Zhang et al. [20] applied a deep reinforcement learning (DRL) method to adjust the speed, direction and altitude of the UAV so as to minimize its serving time. In [21] and [22], the UAV trajectory was optimized to minimize the expired data packets and the network energy for data collection. The UAV started from the control center and returned after each collection mission, which lacked flexibility and resulted in severe time consumption. The work in [23] and [24] deployed the data collection networks with multiple UAVs and minimized task completion time by the unified UAV trajectory design. However, these works only considered one data collection mission for each UAV, i.e., the UAV flied from the initial position to IoT device, and never conducted the continuous flight design. Moreover, in most existing works, the collected data was assumed to exist in IoT devices, which neglected the fact that the data was generated randomly all the time before and during the UAV flight.

In IoT, the validity of the sensory data is significantly related to the timeliness of transmission. The information freshness directly impacts the system response speed and decision-making capability in various applications such as military, transportation and disaster rescue [25]. The age of information (AoI) has been regarded as a non-trivial evaluation indicator to examine the freshness of the delivered data [26]. Kaul et al. firstly introduced the AoI in [27] by defining the AoI as the time from the message generation until reception by the destined node. Some efforts have been contributed on the AoI reduction in UAV-aided IoT networks, and mostly the AoI was calculated linearly with the time. Han et al. [28] used AoI to define the freshness of IoT data packets, and analyzed the performance in terms of packet loss rate and data quantity.

In [29] and [30], the node association and trajectory planning policies were proposed to minimize the AoI in UAV-assisted sensor networks and wireless powered IoT system.

In the SAGIN based IoT system, the original collected data generally requires to be processed for final results to provide service for application users. The strategy that all the UAV-collected data is sent to satellite for uniform process may lead a large computation amount and slow response rate. Moreover, since there are numerous UAVs in the SAGIN, the centralized control of UAVs by satellite is complex and consumes large computation resource, which urges the demand for the revolution of the UAV-assisted satellite-controlled paradigm and the highly efficient coordination of UAVs. Besides, in the practical network deployment, the construction cost is a significant consideration, but it was seldomly noticed in the existing SAGIN studies.

Motivated by the above challenges, we build a SAGIN based IoT system in this paper and study the network construction and UAV trajectory design under the cost constraint to improve the information freshness. The high altitude platform (HAP) is introduced into the system so as to reduce the management complexity and save the power consumption of satellite. As the AoI plays a critical role in maintaining real-time information flow within the SAGIN, we minimize the AoI to ensure prompt perception, rapid response and accurate decision-making of the system. Unlike the existing works commonly considering the overall AoI in the coverage area, we take into account the AoI per unit area, which reflects the system performance more accurately. Meanwhile, different from the previous works that designed the UAV trajectory individually, we plan the UAV trajectory with continuous flight, mutual cooperation and dynamic matching between the UAVs and IoT devices. Due to high dynamic and stochastic features of UAV-aided network, the traditional optimization methods often suffer from great computations and limited scalability to adapt to large-scale variables and volatile variations. Hence we resort to DRL approach which suits numerous variables, multi-dimensional state spaces and complex environment so as to enhance the overall adaptability and efficiency of the solution. The main contributions of the paper are presented as follows.

We construct the SAGIN based data collection system composed of one satellite, multiple HAPs, UAVs and IoT devices, and propose a novel scheme that the HAPs offload computing tasks from the satellite and control the UAV trajectories simultaneously. The IoT devices sense information, and the UAVs fly to collect data from the IoT devices and transmit it to the HAPs. The HAPs execute the local computation and deliver the results to the satellite.

• In order to explore the stable performance with the variation of overall area, the AoI per unit area is innovatively analyzed, and the non-linear time computation is introduced to reduce the existence of peak AoI. Aiming at minimizing the AoI and satisfy the network cost constraints, we formulate the problem by jointly optimizing the number and height of the HAPs and UAVs together with the UAV trajectory design.

![](images/c1aa91226bd6069e112d46dce4ba0e5e845935846b9034057292eb7b2173909b.jpg)  
Fig. 1. System model of the SAGIN based IoT.

• The block coordinate decent (BCD) approach together with the nested deep reinforcement learning (DRL) is deployed for solving the optimization problem, which is divided into the UAV trajectory design and network configuration. We explore the constrained Markov decision process (CMDP) to provide the framework of DRL for guaranteeing the execution of safe training actions. The DRL combined with matching game is deployed for the UAV trajectory design. Moreover, the soft actor-critic (SAC) based DRL is applied in the network configuration to achieve better optimization performance.

The simulations verify the convergency and superiority of the proposed algorithms on the AoI performance. The regularities of network configuration and UAV trajectory design are depicted for the minimum AoI achievement. Specially, the linear variation of the HAP and UAV number with the total area is verified for maintaining the minimum AoI in a unit area.

The rest of the paper is organized as follows. In Section II, we construct the network model, provide the AoI computation and formulate the optimization problem. In Section III, the problem decomposition under BCD framework is provided, and the problem solution with DRL is presented in Section IV. The simulations for validation and analysis are given in Section V, followed by the conclusion in Section VI.

## II. SYSTEM MODEL AND PROBLEM FORMULATION

## A. System Model

We consider a SAGIN model consisting of a LEO satellite, multiple HAPs, UAVs and IoT devices as shown in Fig. 1. The satellite is located at the altitude of 780km. The total area S is covered by the satellite, which is divided into a number of subareas. Each subarea is covered by a HAP connected with multiple UAVs, and the subarea size is denoted by $S ^ { \mathrm { A } }$ . The HAPs stay in the air by hovering mode. The number of the HAPs and the UAVs accessing one HAP is denoted by $Q$ and U, respectively. Define $\mathcal { Q } = \{ 1 , 2 , \ldots , Q \} , \forall q \in \mathcal { Q } .$ , and $\mathcal { U } = \{ 1 , 2 , \dotsc , U \} , \forall u \in \mathcal { U } .$ to indicate the HAP set and the UAVs connected to HAP q. The heights of the HAP and UAV are indicated by $H ^ { \mathrm { A } }$ and $\bar { H } ^ { \mathrm { U } }$ , respectively. The IoT devices are randomly distributed in the area. Each device generates data with a Poisson distribution and the mean value of the data generation rate is denoted by $\delta ^ { \mathrm { I } } .$ . The IoT devices are divided into M clusters in each subarea. Let $\mathcal { M } = \{ 1 , 2 , \dots , M \}$ $\forall m \in { \mathcal { M } } ,$ indicate the IoT device clusters under a HAP. The number of the IoT devices in each cluster is indicated by I. Define $\mathcal { T } = \{ 1 , 2 , \dotsc , I \} , \forall i \in \mathcal { T } .$ , to denote the IoT devices of each cluster. The key notations are listed in Table I. As there exist multiple access links in the system, the access control, equipment coordination and network configuration become complex with the increase of the node number. Thus, the number of the IoT devices, UAVs and HAPs have significant effect on the real-time information collection, reliable data transmission and efficient network management.

KEY NOTATIONS

<table><tr><td>Symbol</td><td>Description</td></tr><tr><td> $S, S^{\mathrm{A}}$ </td><td>Total area covered by the satellite, subarea covered by a HAP</td></tr><tr><td> $Q, U$ </td><td>The number of the HAPs and the UAVs accessing one HAP</td></tr><tr><td> $M, I$ </td><td>The number of the IoT device clusters and the IoT devices in one cluster</td></tr><tr><td> $\mathcal{Q}, \mathcal{U}, \mathcal{I}$ </td><td>The set of the HAPs, UAVs and IoT devices,  $\forall q \in \mathcal{Q}, \forall u \in \mathcal{U}, \forall i \in \mathcal{I}$ </td></tr><tr><td> $H^{\mathrm{A}}, H^{\mathrm{U}}$ </td><td>The height of the HAPs and UAVs</td></tr><tr><td> $\mathcal{M}$ </td><td>The set of the IoT device clusters,  $\forall m \in \mathcal{M}$ </td></tr><tr><td> $\mathcal{T}$ </td><td>Time slot set,  $\forall t \in \mathcal{T}$ </td></tr><tr><td> $p_{q,m,i}^{\mathrm{D}}, p_{q,u}^{\mathrm{U}}, p_{q}^{\mathrm{A}}$ </td><td>The power of IoT device  $i$  of cluster  $m$ , UAV  $u$  and HAP  $q$ </td></tr><tr><td> $R_{q,m,i,u}^{\mathrm{D}}, R_{q,u}^{\mathrm{U}}, R_{q}^{\mathrm{A}}$ </td><td>Data rate from IoT device  $i$  of cluster  $m$  to UAV  $u$  under HAP  $q$ , from UAV  $u$  to HAP  $q$  and from HAP  $q$  to satellite</td></tr><tr><td> $E_{q,u}^{\mathrm{U}}, E_{q}^{\mathrm{A}}$ </td><td>Energy consumption of UAV  $u$  and HAP  $q$ </td></tr><tr><td> $\delta_{q,u}^{\mathrm{U}}, \delta_{q}^{\mathrm{A}}$ </td><td>Transmit data amount of UAV  $u$  and HAP  $q$ </td></tr><tr><td> $A_{q,m,i}$ </td><td>AoI of IoT device  $i$  of cluster  $m$  under HAP  $q$ </td></tr><tr><td> $\overline{C}, C^{\mathrm{U}}, C^{\mathrm{A}}$ </td><td>Network cost of a unit area, cost of a UAV and HAP</td></tr><tr><td> $\overline{Q}, \overline{U}$ </td><td>Average number of the HAP and UAV in a unit area</td></tr><tr><td> $x_{q,u}, y_{q,u}$ </td><td>Horizontal and vertical coordinates of UAV  $u$  under HAP  $q$ </td></tr><tr><td> $b_{q,m,u}$ </td><td>Matching variable of UAV  $u$  and IoT device cluster  $m$  under HAP  $q$ </td></tr><tr><td> $N_{u}^{\mathrm{M}}, N_{\max}^{\mathrm{M}}$ </td><td>The number and maximal value of IoT device clusters paired by UAV  $u$ </td></tr><tr><td> $\mathcal{PL}_{u}^{\mathrm{U}}, \mathcal{PL}_{m}^{\mathrm{I}}$ </td><td>Preference list of UAV  $u$  and IoT device cluster  $m$ </td></tr></table>

TABLE I

As the UAVs are quite far from satellite, the direct transmission from UAV to satellite may take a long time, consume large power and require complex antenna design of UAV. The HAP works as a relay to forward the data from UAV to satellite so as to reduce the transmission distance of UAV and save its power consumption. Furthermore, the HAP processes the original collected data to achieve local results with smaller flow size, which reduces the amount of the data transmitted to satellite. In addition, due to the large coverage of satellite and the existence of numerous UAVs, the centralized management of all the UAVs has very high complexity and the mutual coordination between UAVs is hard to be realized. Therefore, the way managing the UAVs by the HAPs separately can reduce the management complexity and realize more efficient data collection.

In the SAGIN system, each UAV continuously flies from current location to the destined position to collect data and transmit to the HAP. To save the queuing time, each UAV receives data from the IoT devices of a cluster simultaneously. We consider the data collection in time $T .$ Separate the time into multiple slots and define $\mathcal { T } = \{ 1 , 2 , . . . , T \} , \forall t \in \mathcal { T }$ . Due to the Doppler shifts between the UAVs and IoT devices, the duration of each slot is deployed as 1ms to guarantee that the symbol interval time falls within the coherence time [37]. In each slot the unoccupied UAVs start from the current positions and fly to the unserved IoT devices. After the UAV finishes the data collection mission, a new mission starts to be executed in subsequent slot. The HAP receives the data from the UAVs, and sends the local calculation result to the satellite so as to reduce the data reception and computations of the satellite. Through adjusting the data size of the local calculation result, the computation load of the HAPs and satellite is balanced. Afterwards, the satellite aggregates the data to achieve a global result and delivers it to the ground station.

## B. Channel Model

UAV Channel Model: The data transmission from IoT device to UAV is depicted via the probabilistic lineof-sight (LoS) model [31]. The probability of LoS and non-line-of-sight (NLoS) transmission from IoT device i of cluster m to UAV u under HAP q are denoted by $P _ { q , m , i , u } ^ { \mathrm { L o S } }$ and $P _ { q , m , i , u } ^ { \mathrm { N L o S } } ,$ respectively. The path loss for LoS and NLoS are calculated by

$$
\begin{array}{c} L _ {q, m, i, u} ^ {\mathrm{D,LoS}} [ t ] = 2 0 \log (d _ {q, m, i, u} ^ {\mathrm{D}} [ t ]) + 2 0 \log (f _ {q, m, i, u} ^ {\mathrm{D}}) \\ + 2 0 \log \left(\frac {4 \pi}{c}\right) + \eta_ {\mathrm{LoS}} \end{array}\tag{1}
$$

and

$$
\begin{array}{c} L _ {q, m, i, u} ^ {\mathrm{D,NLoS}} [ t ] = 2 0 \log (d _ {q, m, i, u} ^ {\mathrm{D}} [ t ]) + 2 0 \log (f _ {q, m, i, u} ^ {\mathrm{D}}) \\ + 2 0 \log \left(\frac {4 \pi}{c}\right) + \eta_ {\mathrm{NLoS}}. \end{array}\tag{2}
$$

Here $d _ { q , m , i , u } ^ { \mathrm { D } } [ t ]$ indicates the distance from IoT device i to UAV $u , \ f _ { q , m , i , u } ^ { \mathrm { D } }$ is the center frequency, c denotes the speed of light, and $\eta _ { \mathrm { L o S } }$ and $\eta _ { \mathrm { N L o S } }$ are the additive loss due to the shadowing and scattering caused by the man-made structures. The path loss from IoT device i to UAV u is expressed as

$$
L _ {q, m, i, u} ^ {\mathrm{D}} [ t ] = P _ {q, m, i, u} ^ {\mathrm{LoS}} L _ {q, m, i, u} ^ {\mathrm{D,LoS}} [ t ] + P _ {q, m, i, u} ^ {\mathrm{NLoS}} L _ {q, m, i, u} ^ {\mathrm{D,NLoS}} [ t ].\tag{3}
$$

The signal plus noise ratio from IoT device i to UAV u is expressed as

$$
\Gamma_ {q, m, i, u} ^ {\mathrm{D}} [ t ] = \frac {p _ {q , m , i} ^ {\mathrm{D}} 1 0 ^ {- \frac {L _ {q , m , i , u} ^ {\mathrm{D}} [ t ]}{1 0}}}{\sigma^ {2}},\tag{4}
$$

where $p _ { q , m , i } ^ { \mathrm { D } }$ represents the power of IoT device i of cluster m, and $\sigma ^ { 2 }$ denotes Gaussian white noise power. The data rate from IoT device i to UAV u is calculated by

$$
R _ {q, m, i, u} ^ {\mathrm{D}} [ t ] = B ^ {\mathrm{D}} \mathrm{log} _ {2} (1 + \Gamma_ {q, m, i, u} ^ {\mathrm{D}} [ t ])\tag{5}
$$

with $B ^ { \mathrm { D } }$ indicating the bandwidth allocated to a transmission link.

• HAP Channel Model: The propagation channel from UAV to HAP is modelled as a Rician channel due to the main transmission presence of the LoS link [32]. The transmission fading is composed of the free-space path loss and Rician fading, which are denoted by $L _ { q , u } ^ { \mathrm { U } } [ t ]$ and $g _ { \boldsymbol { q } , \boldsymbol { u } } ^ { \mathrm { R } } ,$ respectively. The path loss is modelled as

$$
L _ {q, u} ^ {\mathrm{U}} [ t ] = 2 0 \log (d _ {q, u} ^ {\mathrm{U}} [ t ]) + 2 0 \log (f _ {q, u} ^ {\mathrm{U}}) + 3 2. 4 4,\tag{6}
$$

where $d _ { q , u } ^ { \mathrm { U } } [ t ]$ indicates the distance from UAV u to HAP $q ,$ and $f _ { { q , u } } ^ { \mathrm { U } }$ is the center frequency.

The signal plus noise ratio from UAV u to HAP q is expressed as

$$
\Gamma_ {q, u} ^ {\mathrm{U}} [ t ] = \frac {p _ {q , u} ^ {\mathrm{U}} 1 0 ^ {- \frac {L _ {q , u} ^ {\mathrm{U}} [ t ] g _ {q , u} ^ {\mathrm{R}}}{1 0}}}{\sigma^ {2}},\tag{7}
$$

where $p _ { q , u } ^ { \mathrm { U } }$ represents the transmission power of UAV u under HAP q. The data rate from UAV u to HAP $q$ is calculated by

$$
R _ {q, u} ^ {\mathrm{U}} [ t ] = B ^ {\mathrm{U}} \mathrm{log} _ {2} (1 + \Gamma_ {q, u} ^ {\mathrm{U}} [ t ]),\tag{8}
$$

where $B ^ { \mathrm { U } }$ indicates the bandwidth of the link from UAV to HAP.

• Satellite Channel Model: The channel model between the satellite and HAP can be seen as the Weibull channel, which mainly considers the rain attenuation [33]. Define $H _ { q } ^ { \mathrm { s } } [ t ]$ to indicate the distance from HAP q to satellite. The power attenuation of the link due to the channel fading is expressed as

$$
h _ {q} ^ {\mathrm{S}} [ t ] = \frac {G ^ {\mathrm{s}} G _ {q} ^ {\mathrm{p}} \lambda^ {2}}{(4 \pi H _ {q} ^ {\mathrm{s}} [ t ]) ^ {2}} 1 0 ^ {- \frac {F _ {\mathrm{rain}}}{1 0}},\tag{9}
$$

where λ is the wavelength of carrier, and $G ^ { \mathrm { s } }$ and $G ^ { \mathrm { p } }$ are the antenna gains of the satellite and HAP, respectively. $F _ { \mathrm { r a i n } }$ is rain attenuation following the Weibull distribution [34]. We calculate the transmission rate between the satellite and HAP as

$$
R _ {q} ^ {\mathrm{A}} [ t ] = B ^ {\mathrm{A}} \log_ {2} \left(1 + \frac {p _ {q} ^ {\mathrm{A}} h _ {q} ^ {\mathrm{s}} [ t ]}{\sigma^ {2}}\right),\tag{10}
$$

where $B ^ { \mathrm { A } }$ is the channel bandwidth and $p _ { q } ^ { \mathrm { A } }$ is the transmission power of HAP q.

## C. Energy Consumption

The energy consumption is composed of the energy of UAV propulsion and the communication of the UAVs and HAPs. Consider a data collection mission of UAV u, which sends data with amount $\delta _ { q , u } ^ { \mathrm { U } } [ t ]$ at time t. Assume the UAV propulsion force $p _ { u } ^ { \mathrm f }$ is a fixed value and use $T _ { q , u } ^ { \mathrm { f } } [ t ]$ to express the flight time in this mission. The energy consumption of UAV u at time t is defined as $E _ { q , u } ^ { \mathrm { U } } [ t ]$ and calculated by

$$
E _ {q, u} ^ {\mathrm{U}} [ t ] = \frac {p _ {q , u} ^ {\mathrm{U}} \delta_ {q , u} ^ {\mathrm{U}} [ t ]}{R _ {q , u} ^ {\mathrm{U}} [ t ]} + p _ {u} ^ {\mathrm{f}} T _ {q, u} ^ {\mathrm{f}} [ t ].\tag{11}
$$

The total transmit data amount and energy consumption of UAV u is expressed as $\delta _ { q , u } ^ { \mathrm { U } } \left[ T \right] = \sum _ { t = 1 } ^ { T } \delta _ { q , u } ^ { \mathrm { U } } \left[ t \right]$ and $E _ { q , u } ^ { \mathrm { U } } \left[ T \right] =$ $\sum _ { t = 1 } ^ { T } E _ { q , u } ^ { \mathrm { U } } \left[ t \right]$ , respectively.

Similarly, the amount of the data transmitted from HAP q to the satellite in time t is defined by $\delta _ { \boldsymbol { q } } ^ { \mathrm { A } } [ t ]$ and the total data amount is calculated as $\delta _ { q } ^ { \mathrm { A } } \left[ T \right] = \sum _ { t = 1 } ^ { t } \delta _ { q } ^ { \mathrm { A } } \left[ t \right]$ . The energy consumption of HAP q at time t is computed by $\begin{array} { r } { E _ { q } ^ { \mathrm { A } } \left[ t \right] = \frac { p _ { q } ^ { \mathrm { A } } \delta _ { q } ^ { \mathrm { A } } \left[ t \right] } { R _ { q } ^ { \mathrm { A } } \left[ t \right] } } \end{array}$ . The sum energy consumption is expressed as $E _ { q } ^ { \mathrm { A } } \left[ T \right] = \sum _ { t = 1 } ^ { T } E _ { q } ^ { \mathrm { A } } \left[ t \right]$

![](images/b907492eae1a9bead5c9623ba0aff9d36f5916585096ab13fdcd5323d358a16e.jpg)  
Fig. 2. AoI of the sensory data versus time axis. $t _ { q , m , i } ^ { \mathrm { g } }$ represents the data generation time, $t _ { q , m , i } ^ { \mathrm { w } }$ denotes the time the data is waiting to be transmitted, and $t _ { q , m , i } ^ { \mathrm { U } } , \ : t _ { q , m , i } ^ { \mathrm { H } }$ and $t _ { q , m , i } ^ { \mathrm { S } }$ indicate the time when the UAV, HAP and satellite receive the data.

## D. AoI Calculation

We introduce AoI that describes the freshness of the information received by the satellite to measure the real-time nature of the system. Let $A _ { q , m , i } [ t ]$ represent the AoI of the data of IoT device i at time t. To introduce penalty to large time delay, we change the existing linear-time computation of AoI into the calculation with high power of the time. Therefore, the AoI is defined as

$$
A _ {q, m, i} [ t ] = (t - g _ {q, m, i} [ t ]) ^ {n},\tag{12}
$$

where $g _ { q , m , i } [ t ]$ denotes the time when the data of IoT device i is generated, and n indicates the power number.

Since the sensed data is generated randomly during the UAV flight, the AoI is composed of the UAV flight time and the transmission time from IoT device to UAV, from UAV to HAP and from HAP to satellite. We denote the time by $T _ { q , m , i } ^ { \mathrm { w } } [ t ]$ 4 $T _ { q , m , i } ^ { \mathrm { D U } } [ t ] , T _ { q , m , i } ^ { \mathrm { U H } } [ t ]$ , and $T _ { \boldsymbol { q } , m , i } ^ { \mathrm { H S } } [ t ]$ , respectively. The AoI of IoT device i can be expressed as

$$
A _ {q, m, i} [ t ] = \left(T _ {q, m, i} ^ {\mathrm{w}} [ t ] + T _ {q, m, i} ^ {\mathrm{DU}} [ t ] + T _ {q, m, i} ^ {\mathrm{UH}} [ t ] + T _ {q, m, i} ^ {\mathrm{HS}} [ t ]\right) ^ {n}.\tag{13}
$$

Consider the scenario that a UAV flies to collect the data of the IoT devices of a cluster simultaneously. The AoI versus time axis is shown in Fig. 2.

## E. Problem Formulation

To better depict the AoI performance in wide-area IoT networks, we focus on the average AoI per unit area and minimize it by optimizing the network configuration and UAV trajectory design under the network cost, power and data rate constraints. The network configuration cost of a unit area is expressed by $\overline { { { C } } } [ t ] = \overline { { { Q } } } [ t ] C ^ { \mathrm { { A } } } { + } \overline { { { U } } } [ t ] C ^ { \mathrm { { U } } }$ , where $C ^ { \mathrm { A } }$ and $C ^ { \mathrm { U } }$ mean the cost of each HAP and UAV, and Q[t] and U[t] denote the average number of the HAP and UAV per unit area at time t. Through the optimization of the HAP and UAV number, the network is constructed appropriately for achieving the optimal node coordination and efficient design of the UAV trajectory, which avoids excessive signaling transmission overheads and over-heavy data processing load of the HAPs. Under the UAV continuously flying scenario, define $\pmb { x } = \{ \pmb { x } _ { q , \pmb { u } } | \forall q \in$ $\mathcal { Q } , \forall u \in \mathcal { U } \}$ and ${ \pmb y } = \{ { \pmb y } _ { { \pmb q } , { \pmb u } } | \forall { \pmb q } \in \mathcal { Q } , \forall { \pmb u } \in \mathcal { U } \}$ to denote the trajectory vector with $x _ { q , u } = \{ x _ { q , u } [ t ] | \forall t \in \mathcal { T } \}$ and ${ \bf { { y } } } _ { q , u } =$ $\{ y _ { q , u } [ t ] | \forall t \in T \}$ as the horizontal and vertical coordinates. Let $\boldsymbol { b } = \{ b _ { q , m , u } [ t ] | \forall t \in T , \forall q \in Q , \forall m \in \mathcal { M } , \forall u \in \mathcal { U } \}$ indicate the pairing variable set with $b _ { q , m , u } [ t ]$ denoting the matching variable of UAV u and IoT device cluster m under HAP q at time t. With the objective of minimizing the cumulative computation value of the AoI, the optimization problem is formulated as

$$
\begin{array}{l} \min _ {\boldsymbol {b}, \boldsymbol {x}, \boldsymbol {y}, \overline {{Q}} [ t ], \overline {{U}} [ t ], H ^ {\mathrm{A}} [ t ], H ^ {\mathrm{U}} [ t ]} \frac {\sum_ {q \in \mathcal {Q}} \sum_ {m \in \mathcal {M}} \sum_ {i \in \mathcal {I}} \sum_ {t \in \mathcal {T}} A _ {q , m , i} [ t ]}{S} \\ \text {s.t.} C 1: 0 \leq \sqrt {x _ {q , u} [ t ] ^ {2} + y _ {q , u} [ t ] ^ {2}} \leq L ^ {\mathrm{A}}, \forall q, u, \\ C 2: b _ {q, m, u} [ t ] \in \{0, 1 \}, \forall q, m, u, \\ C 3: \sum_ {m = 1} ^ {M} b _ {q, m, u} [ t ] = 1, \forall q, m, u, \\ C 4: \sum_ {u = 1} ^ {U} b _ {q, m, u} [ t ] = 1, \forall q, m, u, \\ C 5: E _ {q, u} ^ {\mathrm{U}} [ t ] \leq E _ {\max} ^ {\mathrm{U}}, \forall q, u, \\ C 6: E _ {q} ^ {\mathrm{A}} [ t ] \leq E _ {\max} ^ {\mathrm{A}}, \forall q, \\ C 7: R _ {q, m, i, u} ^ {\mathrm{D}} [ t ] \geq R _ {\min} ^ {\mathrm{D}}, \forall q, m, i, u, \\ C 8: R _ {q, u} ^ {\mathrm{U}} [ t ] \geq R _ {\min} ^ {\mathrm{U}}, \forall q, u, \\ C 9: R _ {q} ^ {\mathrm{A}} [ t ] \geq R _ {\min} ^ {\mathrm{A}}, \forall q, \\ C 1 0: \overline {{C}} [ t ] \leq \overline {{C}} _ {\max}, \\ C 1 1: 0 <   \overline {{Q}} [ t ] \leq \overline {{Q}} _ {\max}, \\ C 1 2: 0 <   \overline {{U}} [ t ] \leq \overline {{U}} _ {\max}, \\ C 1 3: H _ {\min} ^ {\mathrm{A}} \leq H ^ {\mathrm{A}} [ t ] \leq H _ {\max} ^ {\mathrm{A}}, \\ C 1 4: H _ {\min} ^ {\mathrm{U}} \leq H ^ {\mathrm{U}} [ t ] \leq H _ {\max} ^ {\mathrm{U}}, \end{array} \tag {14}
$$

where constraint C1 indicates that each UAV continuously flies in the associated subarea and the flight trajectory is limited within the coverage range of the HAP, and C2, C3 and C4 mean the point-to-point matching between the UAVs and IoT device clusters. Constraint C5 and C6 indicate the maximal energy consumption of the UAV and HAP, and C7, C8 and C9 represent the minimal transmission rate of the IoT device, UAV and HAP, respectively. Moreover, C10 denotes the cost limitation of the HAP and UAV in a unit area. C11 and C12 represent the average number limitations of the HAP and UAV. Finally, C13 and C14 indicate the height restrictions for the HAP and UAV.

## III. PROBLEM DECOMPOSITION UNDER THE BCD FRAMEWORK

We construct a BCD framework composed of inner loop and outer loop to solve problem (14). The outer loop takes decisions for the long-term and global performance of the system, while the inner loop decisions are taken under short-term and regional uncertainties due to the strong dependence on the uncertainties. Considering variable coupling, computation complexity and block balancing, we decompose the problem solution into UAV trajectory design and network configuration, forming an inner-outer loop structure. Since the number and height of HAPs and UAVs are strongly correlated and similarly the UAV trajectory planning and matching are significantly interacted, the coupling variables are put into the same block and optimized by unified approach so as to reduce computational load of each block and enhance overall efficiency of the solution. Specially, the network configuration variables are determined jointly by satellite in the outer loop, which facilitates global network management and improves network configuration efficiency. Moreover, the blocks of inner loop and outer loop have approximate variable dimensions and scales, which balances the solving difficulty of each block so as to ensure rapid convergence of the entire solution. The overall structure of the BCD framework is presented as following.

## • Inner loop: UAV trajectory design

UAV: For each pair between all the UAVs and IoT device clusters under a HAP, the UAV achieves the minimal AoI value and the optimal flight destination with the IoT device cluster.

• HAP: The HAP matches the UAVs and IoT device clusters with the received AoI values from the UAVs.

## • Outer loop: Network configuration

• Satellite: The satellite determines the number and height of the HAPs and UAVs to minimize the average AoI under network cost and practical constraints.

Under the BCD framework, problem (14) is divided into subproblem P1 and P2, corresponding to the inner loop and outer loop, respectively. Since subproblem P1 is an NP-hard problem, it is further decomposed into P1.1 and P1.2 for individually solving with lower complexity. In the inner loop, the number and height of the HAP and UAV are fixed, and the UAV trajectory design is conducted. With the UAV trajectory designs under different configurations of the HAPs and UAVs, problem P2 is solved in outer loop for network configuration. The inner loop and outer loop are iteratively executed based on the mutual interaction and asynchronous update.

To tackle the UAV trajectory design, subproblem P1 is further separated into a sequence of problem P1.1 to find the minimal AoI for each pair between the UAVs and IoT device clusters. Consider the pair of UAV u and IoT device cluster m under HAP q. Problem P1.1 is expressed as

$$
\begin{array}{l} \text {P1.1:} \min _ {\boldsymbol {x} _ {q, u}, \boldsymbol {y} _ {q, u}} \frac {\sum_ {i \in \mathcal {I}} \sum_ {t \in \mathcal {T}} A _ {q , m , i} [ t ]}{S} \\ \quad \text {s.t.} C 1: 0 \leq \sqrt {x _ {q , u} [ t ] ^ {2} + y _ {q , u} [ t ] ^ {2}} \leq L ^ {\mathrm{A}}, \\ \quad \quad C 2: E _ {q, u} ^ {\mathrm{U}} [ t ] \leq E _ {\max} ^ {\mathrm{U}}, \\ \quad \quad C 3: R _ {q, m, i, u} ^ {\mathrm{D}} [ t ] \geq R _ {\min} ^ {\mathrm{D}}, \forall i. \end{array}\tag{15}
$$

The matching between the UAVs and IoT device clusters is formulated as problem P1.2

$$
\begin{array}{l} \textbf {P 1 . 2 :} \min _ {\boldsymbol {b}} \frac {\sum_ {m \in \mathcal {M}} \sum_ {i \in \mathcal {I}} \sum_ {t \in \mathcal {T}} A _ {q , m , i} [ t ]}{S} \\ \text {s.t.} C 1: b _ {q, m, u} [ t ] \in \{0, 1 \}, \forall q, m, u, \\ C 2: \sum_ {m = 1} ^ {M} b _ {q, m, u} [ t ] = 1, \forall q, m, u, \\ C 3: \sum_ {i = 1} ^ {N} b _ {q, m, u} [ t ] = 1, \forall q, m, u, \\ C 4: \sum_ {u = 1} ^ {U} b _ {q, m, u} [ t ] = 1, \forall q, m, u. \end{array}\tag{16}
$$

Based on the solutions of problem P1, the optimal network configuration is achieved through problem P2

$$
\begin{array}{l} \textbf {P 2}: \min _ {\overline {{Q}} [ t ], \overline {{U}} [ t ], H ^ {\mathrm{A}} [ t ], H ^ {\mathrm{S}} [ t ]} \frac {\sum_ {q \in \mathcal {Q}} \sum_ {m \in \mathcal {M}} \sum_ {i \in \mathcal {I}} \sum_ {t \in \mathcal {T}} A _ {q , m , i} [ t ]}{S} \\ \text {s.t.} C 1: E _ {q} ^ {\mathrm{A}} [ t ] \leq E _ {\max} ^ {\mathrm{A}}, \forall q, \\ C 2: \overline {{C}} [ t ] \leq \overline {{C}} _ {\max}, \\ C 3: 0 <   \overline {{Q}} [ t ] \leq \overline {{Q}} _ {\max}, \\ C 4: 0 <   \overline {{U}} [ t ] \leq \overline {{U}} _ {\max}, \\ C 5: R _ {q, u} ^ {\mathrm{U}} [ t ] \geq R _ {\min} ^ {\mathrm{U}}, \forall u, q, \\ C 6: R _ {q} ^ {\mathrm{A}} [ t ] \geq R _ {\min} ^ {\mathrm{A}}, \forall q, \\ C 7: H _ {\min} ^ {\mathrm{A}} \leq H ^ {\mathrm{A}} [ t ] \leq H _ {\max} ^ {\mathrm{A}}, \\ C 8: H _ {\min} ^ {\mathrm{U}} \leq H ^ {\mathrm{U}} [ t ] \leq H _ {\max} ^ {\mathrm{U}}. \end{array}\tag{17}
$$

Since the variation of the HAP number actually leads to the change of the HAP coverage area, the HAP number is transformed into HAP area in problem P2, and the solving procedure is performed in the HAP so as to reduce the power consumption of the satellite. Then P2 is transformed to P2<sup>′</sup>

$$
\begin{array}{c} \mathbf {P 2 ^ {\prime}} \min _ {S ^ {\mathrm{A}} [ t ], \overline {{U}} [ t ], H ^ {\mathrm{A}} [ t ], H ^ {\mathrm{U}} [ t ]} \frac {\sum_ {m \in \mathcal {M}} \sum_ {i \in \mathcal {I}} \sum_ {t \in \mathcal {T}} A _ {q , m , i} [ t ]}{S ^ {\mathrm{A}} [ t ]} \\ \text {s.t.} C 1, C 2, C 4, C 5, C 6, C 7, C 8, \\ C 3: S _ {\min} ^ {\mathrm{A}} \leq S ^ {\mathrm{A}} [ t ] \leq S, \end{array}\tag{18}
$$

where $\begin{array} { r } { S _ { \operatorname* { m i n } } ^ { \mathrm { A } } = \frac { S } { \overline { { Q } } _ { \operatorname* { m a x } } } } \end{array}$ exists.

The overall framework of the problem decomposition and solution is given in Fig. 3. A sequence of problem P1.1 is solved in each UAV for all the IoT device clusters under a HAP, and problem P1.2 and $P 2 ^ { \prime }$ are solved separately in each HAP. The solution of the problems will be described in the subsections of Section IV respectively.

## IV. PROBLEM SOLUTIONS WITH DRL AND MATCHING GAME

In this section, we propose a DRL based solution under BCD framework to execute the network configuration and

![](images/4a84d8fa77359f2b3a811080f7db5d970a1983377417ed88edead4a7a37609f5.jpg)  
Fig. 3. Overall framework of the problem decomposition and solution.

![](images/e531725d43f2cc68c3a52e16d1fb0c42f52bd3a93e6e9a93a10e5eea240e9893.jpg)  
Fig. 4. Overall structure of the BCD framework based on DRL and matching.

UAV trajectory design. Since the UAV trajectory design problem contains numerous continuous and discrete variables, the existing approach which applies DRL to find all the answers directly requires large amount of iterations and computational resources. To reduce training overhead and information interaction between different nodes, the distributed DRL combined with matching scheme is deployed in the UAV trajectory design under the given network configurations. Moreover, unlike the general MDP structure, we construct CMDP framework for the DRL so as to strictly enforce action execution under constraints and enhance policy accuracy and sampling efficiency during training. With the achieved UAV trajectory results, the DRL approach with the SAC algorithm is developed in the network configuration for exploring more useful searching routes and obtain better optimization performance. In each training, the network configurations with smaller predicted AoI values are returned for next UAV trajectory design, which forms an iterative conduction of the inner loop and outer loop in BCD framework. The overall structure of the solution is shown in Fig. 4.

## A. DRL for AoI Obtainment

Under the scenario that UAV u flies to collect information of IoT device cluster $m ,$ problem P1.1 is solved to achieve the minimal AoI along with the optimal UAV position. As the UAV requires to solve a sequence of problem P1.1 to find the optimal destination for each IoT device cluster, we apply a low-complexity DQN algorithm to reduce the total computations of the solutions. Owing to the simpler network structure, the DQN algorithm executes smaller number of iterations for network parameter update and is implemented more stably and easily compared with those actor-critic structure based algorithms. Moreover, due to the applicability to discrete actions, fewer searches and training overheads are expended in the DQN algorithm than the algorithms processing continuous actions, such as the deep deterministic policy gradient (DDPG) algorithm.

The constrained Markov decision process (CMDP) is deployed to provide the DRL framework for solving the problem, which allows for inclusion of safety constraints and takes the sequential decisions to achieve the expected cumulative reward under the constraints. If the agent performs an unsafe action, it will receive a huge cost that punishes the risky attempts. The CMDP is composed of quaternion $< S , { \mathcal { A } } , { \mathcal { P } } , { \mathcal { R } } , f , e , w >$ , where S represents the state space, A denotes the action space, $\mathcal { P } \colon \mathcal { S } \times \mathcal { A }  [ 0 , 1 ]$ is the state transition probability distribution, r: $s \times \mathcal { A } \to \mathcal { R }$ is the reward function and $f , e , w \colon \mathcal { S } \times \mathcal { A } \ \to \ \mathcal { R }$ are the cost functions. The detailed meanings of the quaternion are given as below.

1) State $s _ { t } = ( x _ { q , u } [ t ] , y _ { q , u } [ t ] ) , s _ { t } \in \mathcal { S }$ , denotes the position of UAV u at time t.

2) Action $a _ { t } = ( d _ { q , u } [ t ] , \vartheta _ { q , u } [ t ] ) , a _ { t } \in \mathcal { A }$ , where $d _ { q , u } [ t ]$ and $\vartheta _ { u } [ t ]$ represent the flight distance and direction of UAV u at time t, and are discretized in certain ranges to limit the selections.

3) Reward $r _ { t }$ is defined as the negative AoI at time t by $r _ { t } = - \frac { \sum _ { i \in \mathcal { T } } A _ { q , m , i } [ t ] } { S }$

4) Cost $f _ { t } , \ e _ { t }$ and $w _ { t }$ are defined by $e _ { t } = E _ { q , u } ^ { \mathrm { U } } ( t ) , z _ { t } =$ $R _ { q , u , m , i } ^ { \mathrm { D } } ( t )$ , and $f _ { t } = \sqrt { x _ { q , u } { ( t ) } ^ { 2 } + y _ { q , u } { ( t ) } ^ { 2 } }$ to indicate the safety constraints.

In the DRL, the agent selects actions according to policy π. Under a policy $\pi ,$ the Q-value function for selecting action $a _ { t }$ in state $s _ { t }$ is defined as the expected future discounted return by

$$
Q ^ {\pi} (s _ {t}, a _ {t}) = E _ {s _ {t + 1}} \left[ r _ {t} + \gamma Q ^ {\pi} (s _ {t + 1}, a _ {t + 1}) | s _ {t}, a _ {t} \right],\tag{19}
$$

where $\gamma \in [ 0 , 1 ]$ is a discount factor for future rewards.

According to the well-known Bellman’s equation, the optimal strategy is obtained as

$$
\pi^ {*} = \arg \max _ {a _ {t} \in \mathcal {A}} Q ^ {*} (s _ {t}, a _ {t}).\tag{20}
$$

The Q-value function is updated by

$$
Q (s _ {t}, a _ {t}) = Q (s _ {t}, a _ {t}) + \delta [ r _ {t} + \gamma Q (s _ {t + 1}, a _ {t + 1}) - Q (s _ {t}, a _ {t}) ],\tag{21}
$$

where δ is learning rate and influences the updating speed.

The deep Q-network (DQN) and experience replay mechanism are introduced into the DRL. In each training, sequence $< s _ { t } , a _ { t } , r _ { t } , f _ { t } , e _ { t } , w _ { t } , s _ { t + 1 } >$ is stored in experience replay buffer D and the minibatch sequence is uniformly sampled from buffer D. The optimal policy and value function is approximated as a function by $Q ^ { * } ( s _ { t } , a _ { t } ) \approx Q ( s _ { t } , a _ { t } ; \theta )$ where θ is the weights and updated by training. The DQN has a current network and a target network, which are trained by minimizing the loss function to optimize parameter θ. The loss function is given as

$$
\begin{array}{l} L _ {\mathrm{Q}} (\theta) \\ = E \left[ \left(r _ {t} + \gamma \max _ {a _ {t + 1} \in \mathcal {A}} Q (s _ {t + 1}, a _ {t + 1}; \hat {\theta}) - Q (s _ {t}, a _ {t}; \theta)\right) ^ {2} \right], \end{array}\tag{22}
$$

where $Q ( s _ { t } , a _ { t } ; \theta )$ is the output of the current network with parameter θ at state $s _ { t } ,$ and $\hat { \theta }$ represents the parameter of the target network.

To fully develop the DQN under the constraints, the agent in the DRL aims to solve the constrained problem as

$$
\begin{array}{r l} & {\underset {\pmb {x} _ {q, u}, \pmb {y} _ {q, u}, \theta} {\min} J (\theta) = - \sum_ {t = 0} ^ {\infty} \gamma^ {t} r _ {t}} \\ & {\quad \mathrm{s.t.} C 1: F (\theta) = \sum_ {t = 0} ^ {\infty} \gamma^ {t} f _ {t} - L ^ {\mathrm{A}} \leq 0,} \\ & {\qquad C 2: E (\theta) = \sum_ {t = 0} ^ {\infty} \gamma^ {t} e _ {t} - E _ {\max} ^ {\mathrm{U}} \leq 0,} \\ & {\qquad C 3: Z (\theta) = \sum_ {t = 0} ^ {\infty} (R _ {\min} ^ {\mathrm{D}} - \gamma^ {t} z _ {t}) \leq 0, \quad \forall i.} \end{array}\tag{23}
$$

We transform problem (23) into a Lagrangian function and solve the dual problem. Since the cost functions are non-convex as well as continuous and bounded in the feasible range, a sequence of convex relaxations are executed on them to guarantee the convexity. The Lagrangian function is expressed by

$$
\begin{array}{r l} & L \big (\pmb {x} _ {q, u}, \pmb {y} _ {q, u}, \theta , \beta , \omega , \kappa \big) \\ & = J (\theta) + \beta (F (\theta)) + \omega (E (\theta)) + \kappa (Z (\theta)), \end{array}\tag{24}
$$

where $\beta ,$ ω and $\kappa$ are Lagrangian multiplier vectors. The Lagrange dual problem can be expressed as

$$
\begin{array}{l} \max _ {\beta , \omega , \kappa} \min _ {\boldsymbol {x} _ {q, u}, \boldsymbol {y} _ {q, u}, \theta} L \left(\boldsymbol {x} _ {q, u}, \boldsymbol {y} _ {q, u}, \theta , \beta , \omega , \kappa\right) \\ \text {s.t.} C 1: \beta , \omega , \varphi \geq 0. \end{array}\tag{25}
$$

Due to the convexity of the Lagrangian function, the dual problem can be solved according to the Karush-Kuhn-Tucker (KKT) conditions. The DRL composing the gradient descent of the Lagrangian multipliers and DQN parameters is utilized to solve the problem. Since the Lagrangian function is maximized by optimizing the primal variables in each iteration, the reward function in the DRL is iteratively updated with the inclusion of the dual variables and constraint functions. The training procedure of the DRL is summarized in Algorithm 1.

## B. Matching Between UAVs and IoT Device Clusters

By the received AoI values, the HAP sets up the virtual nodes to represent the UAVs and IoT device clusters and executes the matching between them to solve problem $P 1 . 2 .$ The HAP constructs prefer list (PL) $\mathcal { P L } _ { u } ^ { \mathrm { U } }$ and $\mathrm { { \bar { \mathcal P } } } \mathcal { L } _ { m } ^ { \mathrm { D } }$ for each UAV and IoT device cluster with the increasing order of the AoI value, and implements the pairing by the Gale-Shapley (GS) algorithm. Assume $N _ { u } ^ { \mathrm { M } }$ denotes the number of the IoT device clusters that have been paired by UAV u, and $N _ { \operatorname* { m a x } } ^ { \mathrm { M } }$ is the maximal number of the paired IoT device clusters for each UAV. The propose and reject rules of the GS algorithm are summarized as follows.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 1 AoI Training by DQN
Input 1: Initial locations of UAV u and the IoT devices of cluster m under HAP q
Output 1: Minimal AoI  $a_{u,m}$  and the optimal position of UAV u
1: Initialization: Action-value function Q with random weight  $\theta$ , target action-value function  $\hat{\theta} = \theta$ , replay memory D, iteration step K;
2: for episode = 1 to K do
3: Initialize  $s_{t}$ ;
4: for t = 1 to T do
5: Select  $a_{t} = \arg\max Q(s_{t}, a_{t}; \theta)$ ;
6:  $r_{t} \leftarrow r_{t} + \beta f_{t} + \omega e_{t} + \kappa z_{t}$ ;
7: Get new state  $s_{t+1}$ ;
8:  $\mathcal{D} \leftarrow (s_{t}, a_{t}, r_{t}, f_{t}, e_{t}, z_{t}, s_{t+1})$ ;
9: Sample random minibatch of tuples from D;
10: Update  $\theta$  by gradient descent with (24);
11:  $\hat{\theta} \leftarrow \theta$ ;
12: Update dual variables  $\beta, \omega$  and  $\kappa$  by gradient descent;
13:  $s_{t} \leftarrow s_{t+1}$ ;
14: end for
15: end for
</div>

Definition 1 (Propose Rule): For any IoT device cluster m ∈ M, it proposes to the top ranking UAV in ${ \mathcal { P } } { \mathcal { L } } _ { m } ^ { \mathrm { D } } .$

Definition 2 (Reject Rule): For any UAV $u \in \ U$ that receives a matching proposal from an IoT device cluster, $i f N _ { u } ^ { \mathrm { M } } < N _ { \operatorname* { m a x } } ^ { \mathrm { M } }$ the UAV will select it, and if $N _ { u } ^ { \mathrm { M } } > N _ { \operatorname* { m a x } } ^ { \mathrm { M } }$ and the IoT device cluster has a higher priority in PL $\mathcal { P L } _ { u } ^ { \mathrm { U } } ;$ , the UAV will also select it and remove the paired IoT device cluster with the lowest priority. Otherwise, the IoT device cluster will be rejected.

According to the rules, each IoT device cluster proposes the favourite UAV and the UAV responds with acceptance or rejection. The procedure is iteratively executed until completion. The pseudo codes are given in Algorithm 2.

## C. DRL for Network Configuration

With the AoI values of the UAV trajectory design under multiple network configurations, the HAP finds the current optimal configuration by the DRL approach for problem $P 2 ^ { \prime }$ solution. To avoid the training of the UAV trajectory under ergodic samples of network configurations, the new configuration with a larger predicted reward is returned in each episode for next UAV trajectory design. We construct the CMDP of problem P2<sup>′</sup> by quaternion $< \bar { S , } \bar { A , } \mathcal { P } , \mathcal { R } , f _ { t } ^ { \mathrm { U } } , f _ { t } ^ { \mathrm { A } } >$ where S denotes the state space, A represents the action space, P: $S \times A  [ 0 , 1 ]$ is the state transition probability distribution, $\mathcal { R } \colon S { \times } A \to ( - \infty , 0 ]$ is the reward function and $f _ { t } ^ { \mathrm { U } } , f _ { t } ^ { \mathrm { A } } \colon \mathcal { S } \times \mathcal { A }  ( - \infty , 0 ]$ are the cost functions. As the learning based on continuous actions expends large amount of calculations, we discretize the continuous variables into multiple discrete variables in the feasible region to reduce the computational overhead. The discrete interval is chosen to balance the complexity and optimization performance and can be configured small enough for achieving approximate optimal solution of the problem. The detailed meanings of quaternion $< S , { \mathcal { A } } , { \mathcal { P } } , { \mathcal { R } } , f _ { t } ^ { \mathrm { { \bar { U } } } } , f _ { t } ^ { \mathrm { { A } } } >$ are given as below.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 2 GS Matching Between the UAVs and IoT Device Clusters
Input 2: AoI value $a_{u,m}, \forall u \in \mathcal{U}, \forall m \in \mathcal{M}$
Output 2: Matching identifier $e_{u,m}, \forall u \in \mathcal{U}, \forall m \in \mathcal{M}$
1: Initialization: unmatched IoT device cluster set $\Phi^{\mathrm{M}} = \mathcal{M}$, matching identifier $e_{u,m}, \forall u \in \mathcal{U}, \forall m \in \mathcal{M}$;
2: Construct PL $\mathcal{PL}_u^{\mathrm{U}}$ and $\mathcal{PL}_m^{\mathrm{D}}, \forall u \in \mathcal{U}, \forall m \in \mathcal{M}$, for the UAVs and IoT device clusters;
3: repeat
4:    for $m = 1$ to $M$ do
5:    if $m \in \Phi^{\mathrm{M}}$ then
6:    IoT device cluster $m$ proposes to its favorite UAV $u$;
7:    if $N_u^{\mathrm{M}} &lt; N_{\max}^{\mathrm{M}}$ then
8:    UAV $u$ accepts IoT device cluster $m$;
9:    else
10:    UAV $u$ keeps the IoT device cluster with the highest priority;
11:    end if
12:    end if
13:    update $e_{u,m}, N_u^{\mathrm{M}}$ and $\Phi^{\mathrm{M}}$;
14:    end for
15: until $\Phi^{\mathrm{M}} = \emptyset$
</div>

1) State $s _ { t } = ( S ^ { \mathrm { A } } [ t ] , \overline { { U } } [ t ] , H ^ { \mathrm { A } } [ t ] , H ^ { \mathrm { U } } [ t ] ) , s _ { t } \in \mathcal { S }$ , denotes the network configuration at time t.

2) Action $a _ { t } = ( \Delta _ { S ^ { \mathrm { A } } } [ t ] , \Delta _ { \overline { { U } } } [ t ] , \Delta _ { H ^ { \mathrm { A } } } [ t ] , \Delta _ { H ^ { \mathrm { S } } } [ t ] ) , a _ { t } \in \mathcal { A } _ { \sf }$ where $\Delta _ { S ^ { \mathrm { A } } } [ t ] , \Delta _ { \overline { { U } } } [ t ] , \Delta _ { H ^ { \mathrm { A } } } [ t ]$ and $\Delta _ { H ^ { \mathrm { U } } } [ t ]$ represent the variances of the HAP coverage area, UAV number, and the HAP and UAV height at time $t ,$ respectively.

3) Reward $\boldsymbol { r } _ { t } \ = \ - \ \frac { \underset { m \in \mathcal { M } } { \sum } \underset { i \in \mathcal { T } } { \sum } A _ { q , m , i } [ t ] } { \boldsymbol { S ^ { \mathrm { A } } } [ t ] }$ denotes the value of AoI at time t within the mean area.

4) Cost $f _ { t } ^ { \mathrm { U } }$ and $f _ { t } ^ { \mathrm { A } }$ are defined by $f _ { t } ^ { \mathrm { U } } = R ^ { \mathrm { U } } [ t ]$ and $f _ { t } ^ { \mathrm { A } } =$ $R ^ { \mathrm { { A } } } [ t ]$ to indicate the safety constraints.

In order to avoid falling into local optimums during the learning, the SAC algorithm is adopted, which acts on the actor-critic framework and uses a stochastic policy through maximum entropy. The stochastic policy aims to prevent any useful behavior or trajectory from being ignored. Compared with traditional DRL approaches, the SAC algorithm explores extensive action spaces and maintains policy diversity so as to enhance learning efficiency and training stability in handling the tasks with high-dimensional state spaces and great uncertainty. The optimal policy is achieved by maximizing the action value and utilizing an entropy as

$$
\pi^ {*} = \arg \max _ {\pi} \sum_ {t = 0} ^ {\infty} E _ {(s _ {t}, a _ {t}) \sim \rho_ {\pi}} [ r _ {t} + \alpha H (\pi (\cdot | s _ {t})) ],\tag{26}
$$

where $\begin{array} { r c l } { H \left( \pi \left( \cdot | s _ { t } \right) \right) } & { = } & { E _ { a _ { t } } \left[ - \log \pi ( a _ { t } | s _ { t } ) \right] } \end{array}$ is the policy entropy, α represents the temperature parameter balancing the importance of the entropy against the system reward, and $\rho _ { \pi }$ denotes the state marginal of the trajectory distribution induced by a policy $\pi ( \boldsymbol { a } _ { t } | \boldsymbol { s } _ { t } )$

The state value function $V ( s _ { t } )$ and action-state value function $Q ( s _ { t } , a _ { t } )$ are expressed as

$$
V (s _ {t}) = E _ {a _ {t} \sim \pi} [ Q (s _ {t}, a _ {t}) - \alpha \log \pi (a _ {t} | s _ {t}) ]\tag{27}
$$

and

$$
Q (s _ {t}, a _ {t}) = r _ {t} + \gamma E _ {s _ {t + 1} \sim \rho} [ V (s _ {t + 1}) ].\tag{28}
$$

To reduce the overestimation bias, the SAC algorithm constructs two action-state value function $Q _ { \phi _ { i } } \left( s _ { t } , a _ { t } \right) , \forall i \in$ {1, 2}, for the critic-network. The loss function is formulated as

(29)

Lemma 1: With the satisfactory of constraint C1 to C4 and C7 to C8 by the action space construction, problem P2<sup>′</sup> in CMDP is equivalent to the constrained problem

$$
\begin{array}{l} \min _ {\theta \in \Theta} J (\theta) = - \sum_ {t = 0} ^ {\infty} \gamma^ {t} (r _ {t} + \alpha^ {\mathrm{J}} H (\pi (\cdot | s _ {t}))) \\ \text { s.t. } C 1: F ^ {\mathrm{U}} (\theta) = R _ {\min} ^ {\mathrm{U}} - \sum_ {t = 0} ^ {\infty} \gamma^ {t} \left(f _ {t} ^ {\mathrm{U}} + \alpha^ {\mathrm{U}} H (\pi (\cdot | s _ {t}))\right) \leq 0, \\ C 2: F ^ {\mathrm{A}} (\theta) = \max \left[ \frac {p _ {q} ^ {\mathrm{A}} \delta_ {q} ^ {\mathrm{A}} [ t ]}{E _ {\max} ^ {\mathrm{A}}}, R _ {\min} ^ {\mathrm{A}} \right] - \\ \sum_ {t = 0} ^ {\infty} \gamma^ {t} \left(f _ {t} ^ {\mathrm{A}} + \alpha^ {\mathrm{A}} H (\pi (\cdot | s _ {t}))\right) \leq 0, \end{array} \tag {30}
$$

where θ is the actor parameter on a compact set $\Theta ,$ and $\alpha ^ { \mathrm { J } } , \alpha ^ { \mathrm { U } }$ and $\alpha ^ { \mathrm { A } }$ are the temperature parameters for the reward function and cost functions.

Proof: According to the definition of $E _ { q } ^ { \mathrm { A } } [ t ]$ , constraint C1 in problem $P 2 ^ { \prime }$ can be transformed into expression $R _ { q } ^ { \mathrm { A } } \left[ t \right] \ \stackrel { - } { \geq } \ p _ { q } ^ { \mathrm { A } } \delta _ { q } ^ { \mathrm { A } } \left[ t \right] / E _ { \operatorname* { m a x } } ^ { \mathrm { A } } .$ . Then constraint C1 and C6 are combined into C6<sup>′</sup> as

$$
C 6 ^ {\prime}: R _ {q} ^ {\mathrm{A}} [ t ] \geq \max \left[ \frac {p _ {q} ^ {\mathrm{A}} \delta_ {q} ^ {\mathrm{A}} [ t ]}{E _ {\max} ^ {\mathrm{A}}}, R _ {\min} ^ {\mathrm{A}} \right].\tag{31}
$$

Constraint C1, C2, C3, C4, C7 and C8 can be satisfied through the range configuration of the action spaces, and constraint C5 and $C 6 ^ { \prime }$ are transformed into constraint C1 and C2 in the CMDP constrained problem. Thus, problem (30) is obtained with the equivalence of problem $P 2 ^ { \prime }$ ■

During the deployment of the actor-critic framework, the optimization approach and TD error method are utilized for updating the actor and critic parameters [35]. In the actor step, we transform problem (30) by convex relaxation and find the answer of parameter θ by traditional optimization methods. In the critic step, the TD errors of the reward function and cost functions are constructed and the value functions and temperature parameters are updated by gradient decent method. All the procedures are presented as following.

## • Actor parameter

The actor parameters are updated through the iterative solution of problem (30). Let $\theta _ { k }$ denote the estimate of the actor parameter in the kth iteration. We sample a trajectory following current policy $\pi _ { \boldsymbol { \theta } _ { k } }$ and obtain a realization of the negative cumulative reward as $J \left( \theta _ { k } \right) , ~ F ^ { \mathrm { U } } \left( \theta _ { k } \right)$ and $F ^ { \mathrm { A } } \left( \theta _ { k } \right)$ and the gradient of them as $\nabla _ { \theta } J \left( \theta _ { k } \right) , \nabla _ { \theta } F ^ { \mathrm { U } } \left( \theta _ { k } \right)$ and $\nabla _ { \boldsymbol { \theta } } F ^ { \mathrm { A } } \left( \boldsymbol { \theta } _ { k } \right)$ . Due to the non-convexity of the objective and constraints, we transform problem (30) by constructing a sequence of convex relaxations [35]. J (θ), F<sup>U</sup> (θ) and $F ^ { \mathrm { A } } \left( \theta \right)$ are approximated at $\theta _ { k }$ by the quadratic surrogate functions

$$
\widetilde {J} (\theta , \theta_ {k}, \tau) = J (\theta_ {k}) + \langle \nabla_ {\theta} J (\theta_ {k}), \theta - \theta_ {k} \rangle + \tau \| \theta - \theta_ {k} \| _ {2} ^ {2},\tag{32}
$$

$$
\widetilde {F ^ {\mathrm{U}}} \left(\theta , \theta_ {k}, \tau\right) = F ^ {\mathrm{U}} \left(\theta_ {k}\right) + \left\langle \nabla_ {\theta} F ^ {\mathrm{U}} \left(\theta_ {k}\right), \theta - \theta_ {k} \right\rangle + \tau \left\| \theta - \theta_ {k} \right\| _ {2} ^ {2},\tag{33}
$$

$$
\widetilde {F ^ {\mathrm{A}}} \left(\theta , \theta_ {k}, \tau\right) = F ^ {\mathrm{A}} \left(\theta_ {k}\right) + \left\langle \nabla_ {\theta} F ^ {\mathrm{A}} \left(\theta_ {k}\right), \theta - \theta_ {k} \right\rangle + \tau \left\| \theta - \theta_ {k} \right\| _ {2} ^ {2},\tag{34}
$$

where $\tau > 0$ is any fixed constant. In each iteration, we solve the optimization problem

$$
\begin{array}{l} \overline {{\theta}} _ {k} = \underset {\theta} {\arg \min} \overline {{J}} ^ {(k)} (\theta) \\ \text {s.t.} \overline {{F ^ {\mathrm{U}}}} ^ {(k)} (\theta) \leq 0, \overline {{F ^ {\mathrm{A}}}} ^ {(k)} (\theta) \leq 0, \end{array}\tag{35}
$$

where

$$
\overline {{J}} ^ {(k)} (\theta) = (1 - \rho_ {k}) \overline {{J}} ^ {(k - 1)} (\theta) + \rho_ {k} \widetilde {J} (\theta , \theta_ {k}, \tau),\tag{36}
$$

$$
\overline {{F ^ {\mathrm{U}}}} ^ {(k)} (\theta) = (1 - \rho_ {k}) \overline {{F ^ {\mathrm{U}}}} ^ {(k - 1)} (\theta) + \rho_ {k} \widetilde {F ^ {\mathrm{U}}} (\theta , \theta_ {k}, \tau),\tag{37}
$$

$$
\overline {{F ^ {\mathrm{A}}}} ^ {(k)} (\theta) = (1 - \rho_ {k}) \overline {{F ^ {\mathrm{A}}}} ^ {(k - 1)} (\theta) + \rho_ {k} \widetilde {F ^ {\mathrm{A}}} (\theta , \theta_ {k}, \tau),\tag{38}
$$

with $\rho _ { k }$ as the weight parameter. According to definition (36), (37) and (38), problem (30) becomes a convex constrained quadratic program and can be solved by the interior point method. Then $\theta _ { k }$ is updated by

$$
\theta_ {k + 1} = (1 - \eta_ {k}) \theta_ {k} + \eta_ {k} \bar {\theta} _ {k},\tag{39}
$$

where $\eta _ { k }$ is the learning rate.

• Critic parameter

Let $V _ { \mu } ^ { \mathrm { J } } ( s ) , V _ { \varphi } ^ { \mathrm { U } } ( s )$ and $V _ { \eta } ^ { \mathrm { A } } ( s )$ with parameter $\mu , \varphi ,$ and $\eta$ denote the state value function of the reward function and cost functions in critic network. The TD error method is utilized to update $\mu , \varphi ,$ and η with step size $v _ { \mu } , v _ { \varphi }$ and $v _ { \eta }$

## • Temperature parameter

An automatic entropy adjustment scheme for the temperature parameter is employed during the training. In the initial exploration of the spaces, temperature parameter keeps increasing to explore more space, and afterwards it is lowered until being zero. Parameter $\bar { \alpha ^ { \mathrm { J } } } , \alpha ^ { \mathrm { U } }$ and $\alpha ^ { \mathrm { A } }$ are updated by the gradient decent method with the temperature loss

$$
L _ {\mathrm{T}} (\alpha^ {\mathrm{J}}) = E _ {a _ {t} \sim \pi_ {t}} \left[ - \alpha^ {\mathrm{J}} \log \pi_ {t} (a _ {t} | \pi_ {t}) - \alpha^ {\mathrm{J}} H _ {0} \right],\tag{40}
$$

$$
L _ {\mathrm{T}} (\alpha^ {\mathrm{U}}) = E _ {a _ {t} \sim \pi_ {t}} \left[ - \alpha^ {\mathrm{U}} \log \pi_ {t} (a _ {t} | \pi_ {t}) - \alpha^ {\mathrm{U}} H _ {0} \right],\tag{41}
$$

$$
L _ {\mathrm{T}} (\alpha^ {\mathrm{A}}) = E _ {a _ {t} \sim \pi_ {t}} \left[ - \alpha^ {\mathrm{A}} \log \pi_ {t} (a _ {t} | \pi_ {t}) - \alpha^ {\mathrm{A}} H _ {0} \right].\tag{42}
$$

The overall actor-critic framework with the SAC algorithm is listed in Algorithm 3. After training the current optimal network configuration is achieved, and the configuration which neighbors it and has the largest cumulative reward is returned for next UAV trajectory design.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 3 Network Configuration by the SAC Algorithm
Input 3: AoI values from previous network configurations
Output 3: Optimal coverage of the HAP and the number and height of the HAP and UAVs
1: Initialization: state-value function parameter μ, φ, and η, TD error δ$^{J}$, δ$^{U}$ and δ$^{A}$, replay memory D, iteration step K
2: for episode = 1 to K do
3: Initialize state s$_{t}$;
4: for t = 1 to T do
5: Take action a$_{t}$, get reward r$_{t}$, cost f$_{t}^{U}$, f$_{t}^{A}$ and new state s$_{t+1}$;
6: D ← &lt;s$_{t}$, a$_{t}$, r$_{t}$, f$_{t}^{U}$, f$_{t}^{A}$, s$_{t+1}$&gt; ∪ D;
7: Sample a batch of tuples from D;
8: Critic step:
9: μ ← μ + vμδ$^{J}$∇μV$_{μ}^{J}$(s$_{t}$), J ← J + vμ(r$_{t}$ - J);
10: φ←φ + vφδ$^{U}$∇φV$_{φ}^{U}$(s$_{t}$), F$^{U}$ ← F$^{U}$ + vφ(f$_{t}^{U}$ - F$^{U}$);
11: η←η + vηδ$^{A}$∇ηV$_{η}^{A}$(s$_{t}$), F$^{A}$ ← F$^{A}$ + vη(f$_{t}^{A}$ - F$^{A}$);
12: φ$_{i}$ ← φ$_{i}$ - κφ$_{i}$∇φ$_{i}$L$_{C}$ (φ$_{i}$), ∀i ∈ {1, 2};
13: Calculate TD error:
14: δ$^{J}$ = r$_{t}$ - J + Vμ$^{J}$(s$_{t+1}$) - Vμ$^{J}$(s$_{t}$);
15: δ$^{U}$ = f$_{t}^{U}$ - F$^{U}$ + Vφ$^{U}$(s$_{t+1}$) - Vφ$^{U}$(s$_{t}$);
16: δ$^{A}$ = f$_{t}^{A}$ - F$^{A}$ + VηA(s$_{t+1}$) - VηA(s$_{t}$);
17: Actor step:
18: Calculate J(θk), F̅U(θk) and F̅A(θk) by (32), (33) and (34);
19: Solve θ̅k by (35);
20: Temperature parameter:
21: α$^{J}$ ← α$^{J}$ - σαJ∇αJ L$_{T}$(αJ);
22: αU ← αU - σαU∇αU L$_{T}$(αU);
23: αA ← αA - σαA∇αA L$_{T}$(αA);
24: s$_{t}$ ← s$_{t+1}$.
25: end for
26: end for
</div>

## D. Complexity Analysis

The overall computational complexity is composed of the complexity of the DQN, GS and SAC algorithms. The DQN algorithm is executed by each UAV for all the IoT device clusters in a HAP. The GS and SAC algorithms are implemented in each HAP. The number of layers in the DQN and the number of neurons in layer $g$ are represented by G and $n _ { g } .$ . Assume the DQN algorithm experiences N time slots and $F$ episodes before converging, the overall complexity for all the UAVs under a HAP is expressed as $\begin{array} { r } { \mathcal { O } \left( U M N F \left( \sum _ { g = 0 } ^ { G - 1 } n _ { g } n _ { g + 1 } \right) \right) } \end{array}$ In the GS algorithm, each IoT device cluster proposes connection request to the UAVs, and the UAVs make response. Thus, the complexity of GS algorithm in a HAP is $\mathcal { O } \left( M \right)$ The complexity of the SAC neural network composes both actor and critic networks. The layer numbers of the actor and critic networks are denoted by $G ^ { \mathrm { a } }$ and $G ^ { \mathrm { c } }$ , respectively. In the gth layer, $n _ { g } ^ { \mathrm { a } }$ and $n _ { g } ^ { \mathrm { c } }$ represent the neuron numbers in the actor and critic networks. When the SAC neural network parameters converge after N time slots and F episodes, its complexity is $\begin{array} { r } { \mathcal { O } \left( \bar { N } F \left( \sum _ { g = 0 } ^ { G ^ { \mathrm { a } } - 1 } n _ { g } ^ { \mathrm { a } } n _ { g + 1 } ^ { \mathrm { a } } + \sum _ { g = 0 } ^ { G ^ { \mathrm { c } } - 1 } n _ { g } ^ { \mathrm { c } } n _ { g + 1 } ^ { \mathrm { c } } \right) \right) } \end{array}$ Summarily, the computational complexity of the system is expressed as

TABLE II  
MAIN SIMULATION PARAMETERS

<table><tr><td>Symbols</td><td>Parameters</td><td>Values</td></tr><tr><td> $f_{q,m,i,u}^{\mathrm{D}},f_{q,u}^{\mathrm{U}}$ </td><td>Center frequency in UAV and HAP channels</td><td>2000MHz</td></tr><tr><td> $\eta_{\text{l,oS}},\eta_{\text{NLoS}}$ </td><td>Path loss parameters for LoS and NLoS transmission</td><td>2.3, 34</td></tr><tr><td> $g_{q,u}^{\mathrm{R}}$ </td><td>Rician fading coefficient</td><td>15</td></tr><tr><td> $\sigma^{2}$ </td><td>Gaussian white noise power</td><td>-120dBm</td></tr><tr><td> $B^{\mathrm{D}},B^{\mathrm{U}},B^{\mathrm{A}}$ </td><td>Bandwidths of the UAV, HAP and satellite channel</td><td>1MHz</td></tr><tr><td> $\lambda$ </td><td>Wavelength of satellite channel</td><td>10mm</td></tr><tr><td> $G^{\mathrm{s}},G^{\mathrm{p}}$ </td><td>Antenna gains of the satellite and HAP</td><td>41dB, 41dB</td></tr><tr><td> $p_{q,m,i}^{\mathrm{D}},p_{u}^{\mathrm{U}},p_{q}^{\mathrm{A}}$ </td><td>Transmit power of IoT device, UAV and HAP</td><td>100mW, 1W and 10W</td></tr><tr><td> $H_{\min}^{\mathrm{A}},H_{\max}^{\mathrm{A}}$ </td><td>Minimal and maximal values of HAP height</td><td>17km, 22km</td></tr><tr><td> $H_{\min}^{\mathrm{U}},H_{\max}^{\mathrm{U}}$ </td><td>Minimal and maximal values of UAV height</td><td>100m, 1km</td></tr><tr><td> $C^{\mathrm{A}},C^{\mathrm{U}}$ </td><td>Costs of a HAP and UAV</td><td>80, 1.5</td></tr><tr><td> $G,G^{\mathrm{a}},G^{\mathrm{c}}$ </td><td>Layer numbers of neural networks</td><td>3, 3, 3</td></tr><tr><td> $n_{g}$ </td><td>Number of neurons in the layers of DQN</td><td>128, 256, 128</td></tr><tr><td> $n_{g}^{\mathrm{a}}$ </td><td>Number of neurons in the layers of actor networks</td><td>256, 256, 256</td></tr><tr><td> $n_{g}^{\mathrm{c}}$ </td><td>Number of neurons in the layers of critic networks</td><td>256, 256, 256</td></tr></table>

$$
\begin{array}{l} \mathcal {O} \bigg (U M N F \left(\sum_ {g = 0} ^ {G - 1} n _ {g} n _ {g + 1}\right) \bigg) + \mathcal {O} (M) \\ \quad + \mathcal {O} \left(N F \left(\sum_ {g = 0} ^ {G ^ {a} - 1} n _ {g} ^ {\mathrm{a}} n _ {g + 1} ^ {\mathrm{a}} + \sum_ {g = 0} ^ {G ^ {c} - 1} n _ {g} ^ {\mathrm{c}} n _ {g + 1} ^ {\mathrm{c}}\right)\right). \end{array}\tag{43}
$$

## V. NUMERICAL RESULTS

In this section, we evaluate the performance of the proposed algorithms through simulations. The SAGIN model is constructed with IoT devices randomly and uniformly distributed within a round area. The radius of the area varies from 50km to 1000km. The number of the IoT devices ranges between 500 and 10000. The Ka-band (i.e. 27.5-29.5 GHz) is utilized in the data transmission to the satellite [36]. Considering the long distance of the satellite channel and the smaller amount of the data from HAP to satellite, we configure the satellite channel bandwidth the same as the channels from UAV to HAP and from IoT device to UAV [38], [39]. The detailed parameters are presented in Table II.

## A. Performance Comparison

We compare the performance of the proposed scheme with the existing approaches in terms of the AoI computation, UAV trajectory design and learning algorithms. Fig. 5 shows the comparison between the proposed nonlinear-time AoI computation and the existing linear-time calculation for different mean values of the IoT device data. With the punishment on the large time delay by the high power computation, the UAVs have higher priority to collect the IoT device data with possible large time delay so as to reduce the peak AoI of the system.

Fig. 6 compares the AoI performance between the proposed UAV trajectory design approach with the particle swarm optimization (PSO) algorithm and the flying scheme in [23]. In the scheme in [23], the original flying problem is transformed into a discretized equivalent by bisection method and time discretization and solved by the KKT method and successive convex approximation technique. Fig. 6 shows the superiority of the proposed scheme over the existing algorithms in the AoI performance. Moreover, the average AoI increases gradually with the expansion of the distribution range due to the increase of the flight distance of the UAVs. The increasing rate of the AoI decreases with the area radius because the transmission distance occupies larger proportion in overall distance.

![](images/b5d02561e78b55a5236ccfd0cdcc7742e6a96a6872684f4a5e5ca06772b8dddc.jpg)  
Fig. 5. AoI performance of the linear-time and nonlinear-time computations.

![](images/bf890e94206a3dbc540bcfb710b81be2ba8c3d2429a5b38bc38a78ee13245628.jpg)  
Fig. 6. AoI performance of the proposed UAV trajectory design scheme with the existing approaches.

In Fig. 7, we validate the AoI gains of the SAC algorithm over the DQN and DDPG algorithms in the solution of problem P2<sup>′</sup>. In each episode of the training, the AoI value is updated with unique search route. Since more routes are searched in the SAC algorithm, it achieves better performance than the DQN and DDPG algorithms with the same learning rate. Moreover, as more effect of the accumulated value is integrated in the learning process, the performance is enhanced with the larger learning rate. Additionally, compared with the DQN and DDPG algorithms, more episodes are executed in the SAC algorithm for convergency, which means that the SAC algorithm expends more computational resources for the performance enhancement.

![](images/8a1c30dcef0c3dccf301904787d2954f2a6f8f44b4bb35f8b4365d5066b5b64e.jpg)

Fig. 7. Convergence of the SAC, DQN and DDPG algorithms.  
![](images/9f6c5c005789095cc52c0630235b3f569ac2decb4d970403e55b4b0f9b2ce76e.jpg)  
Fig. 8. Convergence of the BCD scheme.

We further analyze the AoI performance of the entire BCD scheme for the solution of problem (14) in Fig. 8. In the two scenarios, the learning rates of both the DQN algorithm in the UAV trajectory design and the SAC algorithm in the network configuration are set to 0.1 and 0.01, respectively. It can be seen that the AoI value converges after approximate 100 iterations between the inner loop and outer loop of the BCD framework.

## B. Performance Analysis

We analyze the regularities of the network configuration and UAV trajectory under the objective of minimizing the system AoI. The AoI variation versus the HAP and UAV number with different coverage area is depicted in Figs. 9(a) and 9(b). With the increase of the HAP and UAV number, the UAV flight time and data transmission time becomes smaller and the global AoI gradually decreases. Meanwhile, since more UAVs keep idle during the data collection with the HAP and UAV number increasing, the further enhancement of the HAP and UAV amount has no impact on the AoI and the AoI intends to converge.

Figs. 10(a) and 10(b) show the variation of the HAP and UAV number per unit area versus the coverage radius under different average cost. The average cost is given in a normalization format to reflect the relative variations. With the extension of the distribution area, the average HAP number in a unit area gradually decreases while the UAV number increases. It verifies that in the case of small distribution area the increase of the UAV number can bring more AoI gain than the increase of the HAP amount. Thus, the system intends to add UAVs at the expense of HAP to enhance the global system performance. Moreover, with the continuous increase of the total area, the HAP and UAV numbers tend to converge, which gives a significant indication that the optimal HAP and UAV number per unit area is constant in the wide-area IoT network.

![](images/abecc7eb239c95b3a85c533ca612b3d75dea4cd51798ca09333a70438f98d5f8.jpg)

(a)  
![](images/5bee7950ecef449e62d0bace32d2e8c5ddbfbf029719ffee106a57cc2a1118f0.jpg)  
(b)  
Fig. 9. AoI versus HAP and UAV number with different area. (a) The HAP number is 10. (b) The UAV number is 200.

In Fig. 11, the ratio of the UAV flight time and data transmission time versus the IoT device data amount is depicted under different total area. With the data amount increasing, the proportion of the UAV flight time becomes larger. It means that the UAVs tend to fly to be nearer to the IoT device for achieving higher transmission rate and ultimately reducing the total AoI. When the distance reduction can not bring more decreased transmission time than the added flight time, the balance is achieved and the curve converges.

![](images/c7e15c1c09e1e9699515540a85b1b99be2c90c0e6d27dc3487930271bc085a64.jpg)

(a)  
![](images/5400b4bcd54728c18475355e53cd895c60b609aaf86bd16df004d2bc78d52aaf.jpg)  
(b)

Fig. 10. Average number of HAP and UAV per unit area versus coverage area with different average cost. (a)The HAP number is 10. (b)The UAV number under each HAP is 20.  
![](images/a06b27794acc622e3c04f4883b420ff749924dcaa897bd5e1d688a4df0853ddb.jpg)  
Fig. 11. Proportion of flight time to transmission time.

Fig. 12 depicts the AoI performance versus the HAP and UAV height. Figs. 12(a) and 12(b) show the extreme points of the HAP and UAV height. The optimal UAV height exists due to the tradeoff between the data collection time from the

![](images/5048773eaa178e0ca04ea57248751865f6f985cf228a24fcc68f39807a883bb8.jpg)

(a)  
![](images/dd541376b83376bb7167091e1adab00700483898fe2d9fe4f29cfac6cf3070b5.jpg)  
(b)

Fig. 12. AoI performance versus the HAP and UAV height.  
![](images/cd2904f8af4e8f8ae7ec28cf1f4f7a0a3a92a16c0aedea7ac4e96d7c2d330926.jpg)  
Fig. 13. UAV trajectory under different data amount of IoT devices. The round dots represent the location of the IoT devices with different data amount. The straight line represents the UAV flight trajectory.

IoT devices and the transmission time from it to the HAP. Similarly, the optimal HAP height is achieved when the data transmission time from the UAVs to it and the delivery time from it to the satellite is balanced best.

Fig. 13 validates the flight regularity of the UAVs with different data amount of the IoT devices. We can observe that the UAVs tend to be closer to the IoT devices with larger data volumes so as to obtain higher transmission rate. If the data amount of multiple IoT devices is similar, the UAV is more inclined to collect data in the middle position of the IoT device distribution area to achieve the minimal sum AoI.

## VI. CONCLUSION

This paper constructed the SAGIN based IoT network to collect the wide-area sensory information. To minimize the AoI per unit area, the network configuration and UAV trajectory design were jointly optimized under the network cost and practical constraints. The BCD framework was adopted in the solution with the iterative execution of the inner loop and outer loop. The UAV trajectory was designed in the inner loop by the DRL approach and the matching between the UAVs and IoT device clusters. In the outer loop, the number and height of the HAP and UAV were optimized by the SAC algorithm. The simulation demonstrated the AoI gains of the proposed algorithms over the benchmarks and depicted the network configuration regularities and UAV trajectory features. The peak AoI reduction based on the non-linear time calculation of AoI was verified, and the optimal heights of the HAP and UAV were found for the minimum AoI achievement. Moreover, we revealed that the HAP and UAV number could be added linearly with the total area in wide-area IoT networks to maintain the minimum AoI on a unit area, which gave significant indication in practical system deployment.

## REFERENCES

[1] X. Wei, G. Zhang, and Z. Han, “Satellite-controlled UAV-assisted IoT information collection with deep reinforcement learning and device matching,” in Proc. 7th Int. Conf. Intell. Comput. Signal Process. (ICSP), Apr. 2022, pp. 1254–1259.

[2] C. Hu, Y. Pu, F. Yang, R. Zhao, A. Alrawais, and T. Xiang, “Secure and efficient data collection and storage of IoT in smart ocean,” IEEE Internet Things J., vol. 7, no. 10, pp. 9980–9994, Oct. 2020.

[3] T. Zhang, Y. Xu, J. Loo, D. Yang, and L. Xiao, “Joint computation and communication design for UAV-assisted mobile edge computing in IoT,” IEEE Trans. Ind. Informat., vol. 16, no. 8, pp. 5505–5516, Aug. 2020.

[4] S. Duan et al., “Distributed artificial intelligence empowered by endedge-cloud computing: A survey,” IEEE Commun. Surveys Tuts., vol. 25, no. 1, pp. 591–624, 1st Quart., 2023.

[5] M. Shirvanimoghaddam, M. Dohler, and S. J. Johnson, “Massive nonorthogonal multiple access for cellular IoT: Potentials and limitations,” IEEE Commun. Mag., vol. 55, no. 9, pp. 55–61, Sep. 2017.

[6] X. Zhang, D. Guo, K. An, G. Zheng, S. Chatzinotas, and B. Zhang, “Auction-based multichannel cooperative spectrum sharing in hybrid satellite-terrestrial IoT networks,” IEEE Internet Things J., vol. 8, no. 8, pp. 7009–7023, Apr. 2021.

[7] M. Centenaro, C. E. Costa, F. Granelli, C. Sacchi, and L. Vangelista, “A survey on technologies, standards and open challenges in satellite IoT,” IEEE Commun. Surveys Tuts., vol. 23, no. 3, pp. 1693–1720, 3rd Quart., 2021.

[8] J. Hu, H. Zhang, L. Song, Z. Han, and H. V. Poor, “Reinforcement learning for a cellular Internet of UAVs: Protocol design, trajectory control, and resource management,” IEEE Wireless Commun., vol. 27, no. 1, pp. 116–123, Feb. 2020.

[9] G. Zhang, Z. Han, and H. Xin, “Power control for NOMA HAP-UAV integrated aerial access networks,” in Proc. GLOBECOM IEEE Global Commun. Conf., Dec. 2020, pp. 1–6.

[10] H. Wu, F. Lyu, C. Zhou, J. Chen, L. Wang, and X. Shen, “Optimal UAV caching and trajectory in aerial-assisted vehicular networks: A learning-based approach,” IEEE J. Sel. Areas. Commun., vol. 38, no. 12, pp. 2783–2797, Dec. 2020.

[11] X. Wang, L. T. Yang, D. Meng, M. Dong, K. Ota, and H. Wang, “Multi-UAV cooperative localization for marine targets based on weighted subspace fitting in SAGIN environment,” IEEE Internet Things J., vol. 9, no. 8, pp. 5708–5718, Apr. 2022.

[12] H. Dai, H. Bian, C. Li, and B. Wang, “UAV-aided wireless communication design with energy constraint in space-air-ground integrated green IoT networks,” IEEE Access, vol. 8, pp. 86251–86261, 2020.

[13] Y. Wang et al., “Joint resource allocation and UAV trajectory optimization for space–air–ground Internet of Remote Things networks,” IEEE Syst. J., vol. 15, no. 4, pp. 4745–4755, Dec. 2021.

[14] Z. Jia, M. Sheng, J. Li, D. Niyato, and Z. Han, “LEO-satellite-assisted UAV: Joint trajectory and data collection for Internet of Remote Things in 6G aerial access networks,” IEEE Internet Things J., vol. 8, no. 12, pp. 9814–9826, Jun. 2021.

[15] C. Zhou et al., “Deep reinforcement learning for delay-oriented IoT task scheduling in SAGIN,” IEEE Trans. Wireless Commun., vol. 20, no. 2, pp. 911–925, Feb. 2021.

[16] Y. Chen, B. Ai, Y. Niu, H. Zhang, and Z. Han, “Energy-constrained computation offloading in space-air-ground integrated networks using distributionally robust optimization,” IEEE Trans. Veh. Technol., vol. 70, no. 11, pp. 12113–12125, Nov. 2021.

[17] N. Zhao et al., “UAV-assisted emergency networks in disasters,” IEEE Wireless Commun., vol. 26, no. 1, pp. 45–51, Feb. 2019.

[18] X. Pang, M. Sheng, N. Zhao, J. Tang, D. Niyato, and K. Wong, “When UAV meets IRS: Expanding air-ground networks via passive reflection,” IEEE Wireless Commun., vol. 28, no. 5, pp. 164–170, Oct. 2021.

[19] J. Gong, T.-H. Chang, C. Shen, and X. Chen, “Flight time minimization of UAV for data collection over wireless sensor networks,” IEEE J. Sel. Areas Commun., vol. 36, no. 9, pp. 1942–1954, Sep. 2018.

[20] C. Zhang, Z. Li, C. He, K. Wang, and C. Pan, “Deep reinforcement learning based trajectory design and resource allocation for UAV-assisted communications,” IEEE Commun. Lett., vol. 27, no. 9, pp. 2398–2402, Sep. 2023.

[21] Y. Wang, M. Chen, C. Pan, K. Wang, and Y. Pan, “Joint optimization of UAV trajectory and sensor uploading powers for UAV-assisted data collection in wireless sensor networks,” IEEE Internet Things J., vol. 9, no. 13, pp. 11214–11226, Jul. 2022.

[22] W. Li, L. Wang, and A. Fei, “Minimizing packet expiration loss with path planning in UAV-assisted data sensing,” IEEE Wireless Commun. Lett., vol. 8, no. 6, pp. 1520–1523, Dec. 2019.

[23] C. Zhan and Y. Zeng, “Completion time minimization for multi-UAVenabled data collection,” IEEE Trans. Wireless Commun., vol. 18, no. 10, pp. 4859–4872, Oct. 2019.

[24] Y. Wang, Z. Hu, X. Wen, Z. Lu, and J. Miao, “Minimizing data collection time with collaborative UAVs in wireless sensor networks,” IEEE Access, vol. 8, pp. 98659–98669, 2020.

[25] T. Liang et al., “Age of information based scheduling for UAV aided localization and communication,” IEEE Trans. Wireless Commun., vol. 23, no. 5, pp. 4610–4626, May 2024.

[26] A. Kosta, N. Pappas, and V. Angelakis, “Age of information: A new concept, metric, and tool,” Found. Trends Netw., vol. 12, no. 3, pp. 162–259, 2017.

[27] S. Kaul, M. Gruteser, V. Rai, and J. Kenney, “Minimizing age of information in vehicular networks,” in Proc. 8th Annu. IEEE Commun. Soc. Conf. Sensor, Mesh Ad Hoc Commun. Netw., Jun. 2011, pp. 350–358.

[28] R. Han, J. Wang, L. Bai, J. Liu, and J. Choi, “Age of information and performance analysis for UAV-aided IoT systems,” IEEE Internet Things J., vol. 8, no. 19, pp. 14447–14457, Oct. 2021.

[29] J. Liu, P. Tong, X. Wang, B. Bai, and H. Dai, “UAV-aided data collection for information freshness in wireless sensor networks,” IEEE Trans. Wireless Commun., vol. 20, no. 4, pp. 2368–2382, Apr. 2021.

[30] H. Hu, K. Xiong, G. Qu, Q. Ni, P. Fan, and K. B. Letaief, “AoI-minimal trajectory planning and data collection in UAV-assisted wireless powered IoT networks,” IEEE Internet Things J., vol. 8, no. 2, pp. 1211–1223, Jan. 2021.

[31] A. Al-Hourani, S. Kandeepan, and S. Lardner, “Optimal LAP altitude for maximum coverage,” IEEE Wireless Commun. Lett., vol. 3, no. 6, pp. 569–572, Dec. 2014.

[32] G. Zhang, Z. Han, H. Xin, X. Wei, and B. Di, “Distortion minimization for multimedia transmission in NOMA HAP-UAV integrated aerial access networks,” Chin. J. Aeronaut., vol. 35, no. 9, pp. 81–94, Sep. 2022.

[33] F. Tang, H. Hofner, N. Kato, K. Kaneko, Y. Yamashita, and M. Hangai, “A deep reinforcement learning-based dynamic traffic offloading in space-air-ground integrated networks (SAGIN),” IEEE J. Sel. Areas Commun., vol. 40, no. 1, pp. 276–289, Jan. 2022.

[34] S. A. Kanellopoulos, C. I. Kourogiorgas, A. D. Panagopoulos, S. N. Livieratos, and G. E. Chatzarakis, “Channel model for satellite communication links above 10 GHz based on Weibull distribution,” IEEE Commun. Lett., vol. 18, no. 4, pp. 568–571, Apr. 2014.

[35] M. Yu, Z. Yang, M. Kolar, and Z. Wang, “Convergent policy optimization for safe reinforcement learning,” in Proc. Adv. Neural Inform. Process. Syst., Jan. 2019, pp. 3127–3139.

[36] K. An, T. Liang, G. Zheng, X. Yan, Y. Li, and S. Chatzinotas, “Performance limits of cognitive-uplink FSS and terrestrial FS for Ka-band,” IEEE Trans. Aerosp. Electron. Syst., vol. 55, no. 5, pp. 2604–2611, Oct. 2019.

[37] Physical Channels and Modulation, Standard 3GPP TS 38.211, V15.2.0, Jun. 2018.

[38] B. Zhu, E. Bedeer, H. H. Nguyen, R. Barton, and Z. Gao, “UAV trajectory planning for AoI-minimal data collection in UAV-aided IoT networks by transformer,” IEEE Trans. Wireless Commun., vol. 22, no. 2, pp. 1343–1358, Feb. 2023.

[39] Study on Narrow-Band Internet of Things (NB-IoT)/Enhanced Machine Type Communication (eMTC) Support for Non-Terrestrial Networks (NTN), Standard 3GPP TR 36.763, V0.0.12, Dec. 2021.

![](images/030cd17147dd19d98d20f2f286ea82fc4b18d10d92008bdf41190c1e9bbd5eb4.jpg)

Guobin Zhang (Member, IEEE) received the B.S. degree from Shandong University, Jinan, China, in 2001, the M.S. degree from Nanjing University of Posts and Telecommunications, Nanjing, China, in 2004, and the Ph.D. degree from South China University of Technology, Guangzhou, China, in 2011. From 2018 to 2019, she was a Visiting Scholar with the Department of Electrical and Computer Engineering, University of Houston, Houston, TX, USA. She is currently an Associate Professor with the School of Low-Altitude Equipment and Intelligent Control, Guangzhou Maritime University, Guangzhou, China. Her research interests include space-air-ground integrated networks, the Internet of Vehicles, integrated sensing and communication, reconfigurable intelligent surfaces, and artificial intelligence.

![](images/7e65f53dc813b1cbd522d42cfcfee9ed4b62e096f408cab07451783cc9265387.jpg)

Xin Wei received the B.S. degree from the Nanhang Jincheng College, Nanjing, China, in 2020, and the M.S. degree from Dongguan University of Technology, Dongguan, China, in 2023. From 2023 to 2024, he was an Assistant Engineer with Beijing Jingwei Hengrun Technology Ltd. Corporation. His research interests include aerospace integration, unmanned aerial vehicle swarm control, and machine learning.

![](images/ae297e9d5eb50276fab12d437856af921eb71152bd73e5033a2bc420f5a639df.jpg)

Xiao Tan (Student Member, IEEE) received the B.E. degree from Jilin University of Zhuhai, Zhuhai, China, in 2023. He is currently pursuing the M.S. degree with Dongguan University of Technology, Dongguan, China. His research interests include space-air-ground integrated networks, integrated sensing and communication, and reinforcement learning.

![](images/069c7e278e4759402f8526b1d6872a67ac829d3cdac543e767ad7d6e58e4cb59.jpg)

Zhu Han (Fellow, IEEE) received the B.S. degree in electronic engineering from Tsinghua University, in 1997, and the M.S. and Ph.D. degrees in electrical and computer engineering from the University of Maryland, College Park, in 1999 and 2003, respectively.

From 2000 to 2002, he was a Research and Development Engineer with JDSU, Germantown, MD, USA. From 2003 to 2006, he was a Research Associate with the University of Maryland. From 2006 to 2008, he was an Assistant Professor

with Boise State University, Boise, ID, USA. Currently, he is a John and Rebecca Moores Professor with the Electrical and Computer Engineering Department and the Computer Science Department, University of Houston, Houston, TX, USA. His main research interests include the novel gametheory-related concepts critical to enabling efficient and distributive use of wireless networks with limited resources, wireless resource allocation and management, wireless communications and networking, quantum computing, data science, smart grids, carbon neutralization, and security and privacy. He received the NSF Career Award in 2010, the Fred W. Ellersick Prize of the IEEE Communication Society in 2011, the EURASIP Best Paper Award for the Journal on Advances in Signal Processing in 2015, the IEEE Leonard G. Abraham Prize in the field of Communications Systems [Best Paper Award in IEEE JOURNAL ON SELECTED AREAS IN COMMUNICATIONS (IEEE JSAC)] in 2016, the IEEE Vehicular Technology Society 2022 Best Land Transportation Paper Award, and several best paper awards in IEEE conferences. He was an IEEE Communications Society Distinguished Lecturer from 2015 to 2018, an ACM Distinguished Speaker from 2022 to 2025, an AAAS Fellow since 2019, and an ACM Fellow since 2024. He has been a 1% highly cited researcher, since 2017, according to Web of Science. He is also the Winner of the 2021 IEEE Kiyo Tomiyasu Award (an IEEE Field Award), for outstanding early to mid-career contributions to technologies holding the promise of innovative applications, with the following citation: “For contributions to game theory and distributed management of autonomous communication networks.”

![](images/caabd41fa22fd3524d69eb893472a9425588ca4376faa7c705aae52b26b75ee1.jpg)

Guangchi Zhang received the B.S. degree in electronic engineering from Nanjing University, Nanjing, China, in 2004, and the Ph.D. degree in communication engineering from Sun Yat-sen University, Guangzhou, China, in 2009. He has been with the School of Information Engineering, Guangdong University of Technology, Guangzhou, since 2009, where he is currently a Professor. His research interests include multiple-input multipleoutput communications, wireless relaying systems, unmanned aerial vehicle-enabled communications, intelligent reflecting surface-assisted communications, physical layer security, and artificial intelligence-enabled communications. He was a recipient of the IEEE Communications Society 2014 Heinrich Hertz Award and IEEE COMMUNICATION LETTERS 2014 Exemplary Reviewer. He was listed as the World’s Top 2% Scientist by Stanford University in 2023 and 2024.
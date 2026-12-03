# IoRT Data Collection With LEO Satellite-Assisted and Cache-Enabled UAV: A Deep Reinforcement Learning Approach

Shuai Zhang , Member, IEEE, Tianzhang Cai , Di Wu , Dominic Schupke , Senior Member, IEEE, Nirwan Ansari , Life Fellow, IEEE, and Cicek Cavdar , Member, IEEE

Abstract—Space air ground integrated network (SAGIN), leveraging low earth orbit (LEO) satellites and Unmanned Aerial Vehicles (UAVs), is expected to play a key role in providing services to Internet of Remote Things (IoRT) in the sixth generation (6G) communications. Our considered SAGIN incorporates a cache node on the UAV to cope with the data rate fluctuation in the backhaul link (UAV to satellite), allowing temporary storage of collected data during low data rate periods. In this paper, we aim to minimize the completion time of data collection in SAGIN by optimizing the UAV trajectory, IoRT device association scheme, and data caching policy (whether to store data temporarily or not in the UAV). Since the formulated problem is challenging to solve by using traditional optimization methods due to the unknown number of decision variables and the changing environment, we propose a deep reinforcement learning (DRL)-based algorithm to efficiently solve it. Simulation results demonstrate that our proposed algorithm requires less time to complete data collection compared to both the circular trajectory scheme and the no-cache node scheme under various setups. Moreover, our proposed algorithm can adapt to uneven data distribution by approaching closer to the IoRT nodes with large data sizes, and it can also mitigate the influence of backhaul link fluctuations with the aid of the cache node.

Index Terms—Low Earth orbit (LEO), unmanned aerial vehicle (UAV), deep reinforcement learning (DRL), trajectory optimization.

## I. INTRODUCTION

B <sup>EYOND</sup> <sup>fifth</sup> <sup>generation</sup> <sup>(B5G)</sup> <sup>or</sup> <sup>sixth</sup> <sup>generation</sup> <sup>(6G)</sup>communications [1], [2], which aim to provide global cov- communications [1], [2], which aim to provide global coverage and ubiquitous service to users, have attracted growing attention from both the industry and academia. Internet of Remote

Things (IoRT) has become one of the most important application scenarios in the next generation communication [3], [4] due to its role in remote surveillance such as animal protection, forest conservation, natural disaster and climate change monitoring, etc. IoRT is a subset of IoT and focuses on connecting and enabling communication with devices and sensors in remote or depopulated areas, such as forests, oceans, and desserts. However, IoRT poses challenges to the existing network architecture since IoRT devices are usually deployed in depopulated areas which lack terrestrial base stations.

The fast development and widespread deployment of Low Earth Orbit (LEO) satellites in recent years (e.g., Starlink, Kuiper, and OneWeb, etc.) present a solution [5], [6], [7] to overcome the above challenge. These satellites offer a means to provide service to IoRT devices in remote areas without the need for extensive ground infrastructure. Building ground infrastructure along the entire route would be inefficient when the goal is to connect devices at the end of the link. Additionally, irrespective of the high costs, constructing ground facilities may be infeasible for hazardous or hard-to-reach areas. LEO satellites are capable of reaching places where cables cannot, ensuring ubiquitous and continuous service. However, due to the large propagation loss and limited energy capacity of IoRT devices, directly offloading data of IoRT devices to the LEO satellites is often impractical, especially for large data volumes such as videos or high-definition pictures collection.

Unmanned Aerial Vehicle (UAV) [8], known for its flying maneuverability, deployment flexibility and low operational cost, has attracted growing interests and investigations in various applications, e.g., service recovery in disaster-stricken areas [9], performance improvement in existing cellular infrastructures [10], [11], and data collection for Internet of Things (IoT) [12]. Leveraging its high mobility and larger transmit power, UAV can build much better connections with both the ground IoRT devices (by approaching each of them in proper order) and LEO satellites (by transmitting with larger power). Therefore, we propose to utilize the UAV as a relay between the ground IoRT devices and the LEO satellites to expedite the data collection process. On the other hand, the rapid movement of LEO satellites and accompanying frequent handovers lead to substantial fluctuations in link capacity [13], [14], especially for users situated far from the equator in a Walker Delta constellation system [15] or service requests during the high network traffic periods. The data collection time can thus be increased if the UAV offloads the data during low rate periods of the backhaul link (UAV to satellites), even if the access link (IoRT devices to UAV) has a much higher data rate. To mitigate the influence of link capacity fluctuations, we further propose equipping the UAV with a cache node. This enables the temporary storage of collected data from IoRT devices in the UAV during low data rate periods of the backhaul link. Subsequently, data can be offloaded to the satellites once the link capacity improves. UAVs can be classified into two types: 1) the fixed wing UAV and 2) the rotary wing UAV. The rotary wing UAV can hover in a stationary point while the fixed wing needs to glide over the air to stay aloft. In addition, the fixed wing UAV is capable of carrying a heavier payload and has a longer flight endurance. Moreover, there is no requirement for the UAV to maintain a strictly stationary hovering position during the data collection process. Hence, we consider to deploy a fixed wing UAV to assist the data collection of IoRT devices. In the remaining sections of the paper, the term “UAV” will refer specifically to the fixed-wing UAV.

Our considered Space Air Ground Integrated Network (SA-GIN), which operates within the framework of airspace and NTN (ASN) [16], consists of LEO satellites in the space, a cache-enabled UAV in the air and IoRT devices on the ground. By leveraging the global coverage provided by LEO satellites and the mobility of UAV, SAGIN enables data collection from remote and inaccessible areas that are typically challenging to reach using traditional ground-based approaches. Moreover, the cache node equipped on the UAV will mitigate the influence of data rate fluctuations in the backhaul link and further accelerates the data collection process. Despite the aforementioned advantages, there are still some challenges that need to be carefully handled to guarantee the performance of the considered SAGIN.

1) How to jointly optimize the trajectory of the UAV, the association scheme ofIoRT devices and the caching policy of collected data? Trajectory design (or path planning) of the UAV has always been the core issue of UAV-assisted data collection. An optimized trajectory can potentially reduce the mission time and the energy consumption of the UAV. Furthermore, by associating with IoRT devices that have favorable channel conditions and properly adjusting the caching policy of the collected data based on the channel conditions of the backhaul link, the completion time can be further reduced. Note that these three problems are mutually dependent and need to be jointly considered to minimize the completion time ofdata collection. However, the joint optimization of these three variables introduces additional complexity, resulting in a highly complex nonconvex and nonlinear problem formulation.

2) How to tackle the unknown number of decision variables? Note that the continuous time dimension of the data collection process is discretized into time intervals to simplify the complexity of the problem. Although this discretization into time slots facilitates analysis, the exact number of time slots required to complete the data collection remains unknown. Consequently, the number of decision variables is also uncertain. This makes the formulated problem challenging to solve using traditional optimization methods.

3) How to make adaptive decisions in a time-varying environment? The fast movement of LEO satellites leads to time-varying channel conditions, which will, in turn, affect data collection in the access link. As a result, the data rate of the backhaul link cannot be considered as constant during the data collection process. In other words, the formulated problem is not a static optimization problem, as the decision variables or constraints may change over time.

Deep Reinforcement Learning (DRL) has demonstrated its efficacy in solving complex problems that are not easily tackled using conventional optimization techniques [17], [18], [19], [20]. Different from traditional optimization methods which assume static relationships between inputs and outputs, the learning-based methods can adapt and learn through interactions with the dynamic environments. The agent takes actions in the environment, receives feedback in the form of rewards or penalties, and learns to improve its decision-making over time [21]. Moreover, DRL can effectively approximate the optimal solution without exhaustively exploring every possible state. Instead, it generalizes from what it has learned to unseen or unvisited states to acquire a near-optimal solution, which guarantees the sample efficiency and convergence of the algorithm. By tuning the parameters of individual neurons in the neural network, the neural network can be used as function approximators to approximate the value function or policy function. This property enables neural networks to capture the underlying dynamics of the environment, which are often complex and non-linear. Additionally, neural networks can continuously learn and update their parameters based on new experiences, allowing them to adapt to changing environments and improve performance over time. The advantages of DRL make it an excellent solution for tackling the challenges posed by our considered SAGIN. Therefore, we reformulate the problem as a Markov Decision Process (MDP) and propose a DRL-based algorithm to learn the near optimal solution of the UAV trajectory, the IoRT devices’ association scheme and the caching strategy of collected data. The main contributions of this article are listed as follows;

1) We consider the dynamics of the LEO satellite link capacity caused by the rapid movement of satellites. Rather than assuming a constant data rate for the backhaul link (which is impractical considering the time span of data collection), we consider its fluctuations and aim to obtain an adaptive solution that accounts for the time-varying environment.

2) We further propose to equip the UAV with a cache node to cope with data rate fluctuations in the satellite link. This cache node serves as a buffer between the access link and backhaul link. In other words, during low data rate periods, the collected data will be temporarily stored in the cache node to circumvent the limitations of the backhaul link. Note that the UAV to satellite data rate is determined by the slower of the two, the access link or the backhaul link.

Without cache node, the data collection process will be bottlenecked by the satellite link during low rate periods and will greatly increase the data collection time.

3) We consider a SAGIN architecture comprising LEO satellites in the space, cache-enabled UAV in the air, and IoRT devices on the ground. We aim to minimize the completion time of data collection without knowing the number of time slots (i.e., the number of decision variables is unknown).

4) We reformulate the original problem, which involves an unknown number of variables and a time-varying backhaul capacity, as an MDP and design a DRL-based algorithm to minimize the completion time of data collection. In addition, we assess the performance of the proposed DRLbased algorithm by considering various relevant parameters.

The remainder of this article is organized as follows. We present the related works in Section II. The system model of SAGIN and the completion time minimization problem are given in Section III. Section IV outlines our approach, where we reformulate the original problem as an MDP and propose a DRL-based algorithm to effectively address it. In Section V, simulation and numerical results are provided to evaluate the performance of the proposed DRL-based algorithm. Finally, the conclusion is given in Section VI.

## II. RELATED WORKS

## A. UAV Solely-Assisted Communications

UAV solely-assisted (without LEO satellites) communications has been widely studied. For example, Xu et al. [22] investigated the deployment of UAVs to assist data collection in a large-scale IoT network. They aimed to minimize the number of UAVs needed by designing the trajectories of the UAVs while ensuring the completion time of each UAV not to exceed a specified threshold. Chu et al. [23] studied the joint speed control and energy replenishment optimization in the context of UAV-assisted IoT data collection. Since the UAV operates under a dynamic and uncertain environment, an MDP is proposed to model the decision-making problem. Considering the limited computing capability and energy resource, a novel learning framework that allows UAVs to share and transfer learning information is developed to reduce the learning time. Cheng et al. [24] proposed to deploy a UAV at the edge of three adjacent cells to help offload traffic from Macro Base Stations (MBSs). They aimed to maximize the sum rate of all edge users served by the UAV by designing the trajectory of the UAV subject to each user’s data rate requirement. The formulated mixed-integer nonconvex problem is then decomposed into two separate convex problems: the UAV trajectory design problem and the cell edge user scheduling problem. These two problems are solved alternately until a predefined threshold is reached. Liu and Zheng [25] studied a UAV-enabled environment monitoring heterogeneous network, where a rotary wing UAV is dispatched to help the MBS collect time-constrained data. They aimed to minimize the mission completion time by determining the trajectory and flying speed of the UAV, and the visiting sequence of monitoring areas. To make the formulated problem more tractable, a Successive Convex Approximation (SCA)-based algorithm is proposed to decompose the primal problem into two subproblem, i.e., the UAV path planning problem and the UAV speed optimization problem. However, the above works focus solely on utilizing UAVs to enhance the performance of IoT and fail to provide service to remote areas with no access to terrestrial infrastructure.

## B. UAV-LEO Integrated Network

The UAV-LEO integrated network, with the inclusion of LEO satellites, provides distinct advantages in terms of ubiquitous service and extensive coverage compared to UAV solely-assisted communications and therefore attracts increasing attention recently. Tran et al. [26] considered LEO satellite and UAVassisted downlink communications for delivering content to ground users. The UAV is equipped with a cache which can pre-store popular contents during off-peak hours to alleviate congestion in the backhaul link during peak hours. They aimed to maximize the minimum data rate of all users by jointly determining the trajectory and resource allocation of the UAV and the cache content placement policy. Cheng et al. [27] investigated the computing offloading issue in remote areas and presented a SAGIN edge/cloud computing framework where the UAVs and the satellites provide access to the edge computing and the cloud computing, respectively. An optimization problem which minimizes the sum delay of all tasks by jointly determining the computing resource allocation and the task execution scheduling is formulated. To tackle the dynamics of the environment, the primal problem is reformulated as an MDP and a DRL-based algorithm is proposed to learn a near-optimal policy. Wang et al. [28] studied the data collection of IoRT in SAGIN where multiple UAVs are utilized as amplify-and-forward relays between the ground smart devices and the LEO satellites. They aimed to maximize the system throughput by optimizing the UAV trajectory, uplink power allocation and the association scheme of smart devices. However, they assumed the LEO satel lite would not switch during the whole data collection process, which is unrealistic considering the frequent handovers in the backhaul link. Jia et al. [29] considered IoRT data collection with the assistance of LEO satellites and UAVs. Depending on the requirements of the data (i.e., delay-sensitive or delay-tolerant), the collected data will be relayed by the LEO satellites instantaneously or stored in the UAV and offloaded to the MBS at the destination point. Their approach is not applicable if there are no accessible MBSs or if the total amount of data to collected exceeds the UAV’s storage capacity. In addition, the assumption that the backhaul capacity is always larger than that of the access link is impractical considering the significant fluctuations. Note that all the above works assume the link capacity from LEO satellite to UAV or to ground users to be unchanged during the considered time span, but this assumption is impractical in most application scenarios due to the rapid movement of LEO satellites. For example, a LEO satellite deployed at an altitude of 550 km has a linear velocity of approximately 7.9 km/s, resulting in a complete orbit cycle of approximately 90 minutes [30]. As a result, the connected devices may experience significant channel fluctuations and may even lose connectivity to a particular LEO satellite after approximately 22.5 minutes (one quarter of the orbital period).

![](images/ba764dc55281ba520348b587dd2936dfbc600a134c8e8b54e10cdb7d97406263.jpg)  
Fig. 1. Scenario of SAGIN.

In contrast to the existing works, we study the employment of SAGIN for IoRT data collection with the consideration of fluctuations in the backhaul link. Specifically, we propose to equip the UAV with a cache node to temporarily store the collected data during low rate periods and offload the data to the LEO satellites during high rate periods. We further optimize the UAV trajectory, IoRT device association scheme and data caching policy to minimize the completion time of data collection.

## III. SYSTEM MODEL AND PROBLEM FORMULATION

In Fig. 1, we illustrate the setup for uplink data collection of IoRT devices in a Space Air Ground Integrated Network. The IoRT devices are assumed to be deployed in a remote area with no accessible terrestrial infrastructure. A UAV is dispatched to assist in data collection from these IoRT devices and returns to the initial point for charging after the data collection is completed. The ground IoRT devices can choose to connect to the LEO satellites directly. However, due to the limited energy capacity of the IoRT devices and the long distance between the IoRT devices and the LEO satellite, the achievable data rate is very limited and cannot satisfy the demand of collecting a large amount of data (e.g., videos or high-resolution pictures). Moreover, the channel condition fluctuates drastically due to the fast movement of the LEO satellites and the resulting frequent handovers. The UAV serves as a relay or caching node, depending on the quality of the backhaul channel. By leveraging its proximity to the IoRT devices, higher transmission power, and higher flying altitude, the UAV improves the channel conditions and accelerates the data collection process. The architecture consists of LEO satellites in the space, one UAV in the air and a set of ground IoRT devices denoted by $\mathcal { T } = \left\{ 1 , \dots , i , \dots , I \right\}$ . At different time slots, the

UAV flies to different locations, and different IoRT devices may connect to the UAV. Similarly, LEO satellites change their positions over time. Consequently, the LEO satellite that can provide the best channel condition (shortest distance) to the UAV varies. In Fig. 1, the solid green line represents the LEO satellites with the best channel condition connected to the UAV, while the dashed green line represents LEO satellites in the UAV’s neighbor list. As illustrated in Fig. 1, the UAV is connected to LEO satellite $S _ { 1 }$ at time slot $t = t _ { 1 }$ and then switches to LEO satellite $S _ { 2 }$ at time slot $t = t _ { 2 }$ when a better channel condition becomes available. The continuous time horizon is discretized into $T$ time slots for simplicity. Each time slot $\delta ( t )$ is assumed to be small enough such that the location of the UAV within each time slot is considered to be unchanged. We adopt orthogonal frequency division multiplex (OFDM) scheme when allocating the bandwidth resources in the access link. We further assume the flight altitude of the UAV to be fixed during the whole mission and denote the 3D coordinate of the UAV at time slot t as $q ( t ) = [ x ( t ) , y ( t )$ , H]. Since we consider remote areas, such as deserts, oceans, and depopulated regions, which often feature natural terrain with few obstructing objects, the communication channels between IoRT devices and UAV are Line ofSight (LoS) link dominated [31], [32], [33]. Furthermore, the significantly higher operating altitude of the UAV (100 meters in this article) in comparison to ground base stations increases the probability of establishing LoS connections. Consequently, the Free Space pathloss model between IoRT device i and the UAV can be calculated as follows:

$$
\begin{array}{c} l _ {i} (t) = \gamma_ {0} \left[ d _ {i} (t) \right] ^ {2} \\ = \gamma_ {0} \left[ (x (t) - x _ {i}) ^ {2} + (y (t) - y _ {i}) ^ {2} + H ^ {2} \right], \end{array}\tag{1}
$$

where $\gamma _ { 0 }$ represents the pathloss value at the reference distance of 1 $m ,$ and $d _ { i } ( t )$ denotes the distance between the i-th IoRT device and the UAV at time slot t. $w _ { i } = [ x _ { i } , y _ { i } , 0 ]$ denotes the location of the i-th IoRT device and is assumed to be known a priori and fixed throughout the mission. Then, the maximum achievable rate from the i-th IoRT node to the UAV during time slot t can be calculated as

$$
R _ {i} (t) = b _ {i} (t) \log_ {2} \left(1 + \frac {P}{l _ {i} (t) \sigma^ {2}}\right),\tag{2}
$$

where $P$ and $b _ { i } ( t )$ represent the transmit power and allocated bandwidth to IoRT i at time slot $t ,$ respectively. Note that the IoRT devices transmit data at a constant maximum allowable power. $\sigma ^ { 2 }$ denotes the environment noise power at the receiver. Similarly, the pathloss between the UAV and the LEO satellite can be calculated by [26], [29]

$$
\begin{array}{l} \xi^ {U \to S} (t) = \beta_ {0} \left[ d ^ {U \to S} (t) \right] ^ {2} \\ \qquad = \beta_ {0} \left\{\left[ x ^ {S} (t) - x (t) \right] ^ {2} + \left[ y ^ {S} (t) - y (t) \right] ^ {2} + \left[ H ^ {S} - H \right] ^ {2} \right\} \\ \qquad \stackrel {{a}} {{\approx}} \beta_ {0} \left\{\left[ x ^ {S} (t) - x (0) \right] ^ {2} + \left[ y ^ {S} (t) - y (0) \right] ^ {2} + \left[ H ^ {S} - H \right] ^ {2} \right\} \\ \qquad \stackrel {{b}} {{\approx}} \beta_ {0} \left\{\left[ x ^ {S} (t) - x (0) \right] ^ {2} + \left[ y ^ {S} (t) - y (0) \right] ^ {2} + \left(H ^ {S}\right) ^ {2} \right\} \end{array}\tag{3}
$$

![](images/2f8a1c82ef60898bd7346844c600049fab6a99ebd37bc2edb685617e8d6fdaa0.jpg)  
Fig. 2. LEO satellite orbit and UAV in the same plane.

where $\beta _ { 0 }$ is the pathloss value between the LEO satellite and the UAV at the reference distance of $1 \ m , \ d ^ { U  S } ( t )$ is the distance between the LEO satellite and the UAV at time slot t. $x ^ { S } ( t ) , y ^ { S } ( t )$ and $H ^ { S }$ are the longitude, latitude, and altitude of the LEO satellite at time slot t, respectively, which are known to the system operator. Step (a) in (3) holds because, compared to the movement distance of the satellite, the UAV can be considered stationary during the entire mission. Step (b) in (3) holds because the altitude of the UAV is negligible compared to that of the LEO satellite. The maximum achievable rate from the UAV to the LEO satellite during time slot t can be calculated as

$$
R ^ {S} (t) = B ^ {U} \log_ {2} \left((1 + \frac {P ^ {U}}{\xi^ {U \to S} (t) \sigma^ {2}}\right),\tag{4}
$$

where $P ^ { U }$ and $B ^ { U }$ are the transmission power and available bandwidth of the UAV, respectively. Since the connection with LEO satellite requires a clear sky view, which is also ensured by the high altitude of the UAV, a similar LoS channel-dominated model is used [27], [28], [29]. Because LEO satellite communication operates on a separate frequency bandwidth (e.g., Ku-Band and Ka-Band), the backhaul link does not suffer interference from the access link. All available bandwidth is allocated to the single UAV, which transmits at maximum power to expedite the data collection process.

Figs. 2 and 3 depict the minimum and maximum distances between the UAV and LEO satellite in scenarios where the LEO satellite orbit and the UAV are in the same plane and in difference planes, respectively. Note that $A ^ { \prime }$ represents the critical point for establishing a LoS connection between the UAV and the LEO satellite. Therefore, $\angle O B A ^ { \prime } = 9 0 ^ { \circ }$ . A corresponds to the location where the LEO satellite is closest to the UAV, O is the center of the Earth, B denotes the location of the UAV. $\theta _ { 1 }$ and $\theta _ { 2 }$ in Fig. 3 represent the elevation angel of the LEO satellite and the latitude of the UAV, respectively. Then, we can easily derive

$$
\min \left\{d ^ {U \rightarrow S} (t) \right\} = A B = H ^ {S},\tag{5}
$$

$$
\max \left\{d ^ {U \to S} (t) \right\} = A ^ {\prime} B = \sqrt {(r ^ {E} + H ^ {S}) ^ {2} - (r ^ {E}) ^ {2}},\tag{6}
$$

![](images/4727179c28e0bfaefd8734f1aa839c5d05946f01dbd2f16502ac4ea2a83a4cd4.jpg)  
Fig. 3. LEO satellite orbit and UAV in different planes.

when the LEO satellite orbit and the UAV are in the same plane, where $r ^ { E }$ is the radius of the Earth, and

$$
\begin{array}{l} \min \left\{d ^ {U \to S} (t) \right\} = \\ \sqrt {(r ^ {E}) ^ {2} + (r ^ {E} + H ^ {S}) ^ {2} - 2 (r ^ {E}) (r ^ {E} + H ^ {S}) \cos (\theta_ {2} - \theta_ {1})}, \end{array}\tag{7}
$$

$$
\max \left\{d ^ {U \to S} (t) \right\} = \sqrt {(r ^ {E} + H ^ {S}) ^ {2} - (r ^ {E}) ^ {2}},\tag{8}
$$

when the LEO satellite orbit and the UAV are in different planes. Depending on the quality of the backhaul channel, the UAV can choose to either directly relay the collected data to the LEO satellite or temporarily store it. In the relay mode, the backhaul capacity must be sufficient enough to accommodate the aggregated data rate in the access link, i.e.,

$$
\sum_ {i = 1} ^ {| \mathcal {I} |} R _ {i} (t) a _ {i} (t) [ 1 - w _ {i} (t) ] \leq R ^ {S} (t), \forall t \in \mathcal {T}.\tag{9}
$$

where $\mathcal { T } = \{ t | 1 \leq t \leq T \}$ denotes the set of time slots, and $a _ { i } ( t )$ and $w _ { i } ( t )$ are the association indicator and caching indicator, respectively. Specifically, $a _ { i } ( t ) = 1$ if IoRT device i is connected to the UAV at time slot t and $a _ { i } ( t ) = 0$ , otherwise. Similarly, $w _ { i } ( t ) = 1$ implies that the collected data from IoRT device i is temporarily stored in the UAV at time slot t and $w _ { i } ( t ) = 0$ , otherwise. |I| denotes the cardinality of set I, and its value is equal to the number of IoRT devices. In the caching mode, the amount of collected data in the upcoming time duration must be less than or equal to the remaining storage capacity of the UAV at the end of the previous time duration $C ( t - 1 )$ , i.e.,

$$
\sum_ {i = 1} ^ {| \mathcal {I} |} R _ {i} (t) \delta (t) a _ {i} (t) w _ {i} (t) \leq C (t - 1), \forall t \in \mathcal {T}.\tag{10}
$$

The mission is considered complete when all data from the IoRT devices has been successfully offloaded to the LEO satellites, indicating that there is no remaining data either in the IoRT devices or in the UAV. This condition can be expressed as

$$
C (T) = C,\tag{11}
$$

$$
D _ {i} (T) = 0, \forall i \in \mathcal {I},\tag{12}
$$

where $C$ represents the capacity of the cache equipped on the UAV, $D _ { i } ( T )$ is the remaining data size of IoRT device i at time slot T. The total mission time can be calculated by summing up the time slots from the start of the mission until the completion of data offloading, which can be expressed as

$$
\sum_ {t = 1} ^ {T} \delta (t).\tag{13}
$$

Note that the value of T is unknown and needs to be determined in the problem formulation.

## A. Problem Formulation

In this section, we tackle the challenge of designing the UAV trajectory, determining the association scheme of the IoRT devices, and formulating an efficient caching policy for the collected data in a network that leverages LEO satellite assistance and UAV-enabled IoRT. Our main goal is to minimize the completion time while considering various factors such as the need for data collection completion, the fluctuations in the backhaul link, the constraints of limited cache capacity and available bandwidth, and the maximum velocity allowed for the UAV. Based on the above discussions, the optimization problem is formulated as follows:

$$
\mathbf {P 0}: \min _ {q (t), \delta (t), a _ {i} (t), w _ {i} (t), b _ {i} (t), T} \sum_ {t = 1} ^ {T} \delta (t)\tag{14}
$$

$$
\mathrm{s.t.} C (T) = C,\tag{15}
$$

$$
D _ {i} (T) = 0, \forall i \in \mathcal {I},\tag{16}
$$

$$
\sum_ {i = 1} ^ {| \mathcal {I} |} R _ {i} (t) \delta (t) a _ {i} (t) w _ {i} (t) \leq C (t - 1), \forall t \in \mathcal {T},\tag{17}
$$

$$
\sum_ {i = 1} ^ {| \mathcal {I} |} R _ {i} (t) a _ {i} (t) [ 1 - w _ {i} (t) ] \leq R ^ {S} (t), \forall t \in \mathcal {T},\tag{18}
$$

$$
q (0) = q (T) = Q,\tag{19}
$$

$$
\left| \left| q (t) - q (t - 1) \right| \right| \leq V ^ {m} \delta (t), \forall t \in \mathcal {T},\tag{20}
$$

$$
\sum_ {i = 1} ^ {| \mathcal {I} |} b _ {i} (t) a _ {i} (t) \leq B, \forall t \in \mathcal {T},\tag{21}
$$

$$
b _ {i} (t) \geq 0, \forall i \in \mathcal {I}, \forall t \in \mathcal {T},\tag{22}
$$

$$
a _ {i} (t), w _ {i} (t) = \{0, 1 \}, \forall i \in \mathcal {I}, \forall t \in \mathcal {T},\tag{23}
$$

where  stands for the Euclidean norm, $Q$ represents the start point and end point of the UAV, $V ^ { m }$ denotes the maximum allowed velocity of the UAV, and B represents the total available bandwidth. Constraint (19) implies that the UAV needs to return to the departure point after completing the data collection. The bandwidth resource budget of the access link is guaranteed by Constraint (21). Constraint (22) imposes bandwidth allocated to

IoRT devices to be non-negative. Constraint (23) imposes $a _ { i } ( t )$ and $w _ { i } ( t )$ to be binary variables.

Lemma 1: Given the trajectory of the UAV, the optimal association scheme of the IoRT devices is to associate the UAV with the IoRT device that has the best channel condition.

Proof: Suppose there are three IoRT devices associating with the UAV and transmitting data at certain time slot t. Devices 1, 2 and 3 have the best channel condition during time interval $\delta ^ { 1 } ( t ) , \delta ^ { 2 } ( t )$ and $\delta ^ { 3 } ( t )$ , respectively. The duration of the time slot $\delta ( t ) = \delta ^ { 1 } ( t ) + \delta ^ { 2 } ( t ) + \delta ^ { 3 } ( t )$ . Next, we will prove that the amount of data collected in the multiple devices association scheme is less than that in the single device association scheme. First, the amount of data collected in the multiple devices association scheme $D _ { \mathrm { m u l t i } }$ can be expressed as

$$
\begin{array}{c} D _ {\text { multi }} = (b _ {1} \eta_ {1} + b _ {2} \eta_ {2} + b _ {3} \eta_ {3}) \delta (t) \\ = (b _ {1} \eta_ {1} + b _ {2} \eta_ {2} + b _ {3} \eta_ {3}) (\delta^ {1} (t) + \delta^ {2} (t) + \delta^ {3} (t)), \end{array}\tag{24}
$$

where $b _ { k }$ and $\eta _ { k } = \log _ { 2 } ( 1 + P / [ l _ { k } ( t ) \sigma ^ { 2 } ] ) , k = 1 , 2$ , and 3, represent the allocated bandwidth and spectral efficiency of device $k ,$ respectively. The above equation can rewritten as

$$
\begin{array}{l} (b _ {1} \eta_ {1} + b _ {2} \eta_ {2} + b _ {3} \eta_ {3}) \delta^ {1} (t) + (b _ {1} \eta_ {1} + b _ {2} \eta_ {2} + b _ {3} \eta_ {3}) \delta^ {2} (t) \\ \quad + (b _ {1} \eta_ {1} + b _ {2} \eta_ {2} + b _ {3} \eta_ {3}) \delta^ {3} (t) \\ \leq (b _ {1} \eta_ {1} + b _ {2} \eta_ {1} + b _ {3} \eta_ {1}) \delta^ {1} (t) + (b _ {1} \eta_ {2} + b _ {2} \eta_ {2} + b _ {3} \eta_ {2}) \delta^ {2} (t) \\ \quad + (b _ {1} \eta_ {3} + b _ {2} \eta_ {3} + b _ {3} \eta_ {3}) \delta^ {3} (t) \end{array}
$$

$$
= (b _ {1} + b _ {2} + b _ {3}) \eta_ {1} \delta^ {1} (t) + (b _ {1} + b _ {2} + b _ {3}) \eta_ {2} \delta^ {2} (t)
$$

$$
+ (b _ {1} + b _ {2} + b _ {3}) \eta_ {3} \delta^ {3} (t)
$$

$$
\stackrel {d} {=} B \eta_ {1} \delta^ {1} (t) + B \eta_ {2} \delta^ {2} (t) + B \eta_ {3} \delta^ {3} (t)
$$

$$
= D _ {\text { single }}.\tag{25}
$$

Step (c) in (25) holds since $l _ { k } ( t ) \leq l _ { m } ( t )$ , for m $\neq k$ during $\delta ^ { k } ( t ) , \mathrm { i . e . , } \eta _ { k } \geq \eta _ { m } .$ , for m $\neq$ k during $\delta ^ { k } ( t )$ . Step (d) in (25) holds because $B = b _ { 1 } + b _ { 2 } + b _ { 3 }$ represent the total available bandwidth. (25) denotes the amount of data collected in the single device association scheme, which connects the UAV with only one IoRT device that has the best channel condition. In this case, all the available bandwidth is allocated to the only connected device. Hence, we have proved that the amount of data collected for the multiple devices association scheme is less than that of the single device association scheme. Note that the above proof process can be easily extended to scenarios where there are more than three IoRT devices associating with the UAV. 

Based on Lemma 1, since there is only one connected IoRT device, $w _ { i } ( t )$ can be simplified to $w ( t )$ , and $b _ { i } ( t )$ can be omitted because all the available bandwidth will be allocated to the only connected device. We further assume equal time durations of all time slots, i.e., $\delta ( 1 ) = \delta ( 2 ) = \cdot \cdot \cdot = \delta ( T ) = \delta$ . Thus, Problem P0 can be simplified as follows:

$$
\mathbf {P 1}: \min _ {q (t), a _ {i} (t), w (t), T} \sum_ {t = 1} ^ {T} \delta\tag{26}
$$

$$
\text { s.t. } \sum_ {i = 1} ^ {| \mathcal {I} |} R _ {i} (t) \delta a _ {i} (t) w (t) \leq C (t - 1), \forall t \in \mathcal {T},\tag{27}
$$

$$
\sum_ {i = 1} ^ {| \mathcal {I} |} R _ {i} (t) a _ {i} (t) [ 1 - w (t) ] \leq R ^ {S} (t), \forall t \in \mathcal {T},\tag{28}
$$

$$
\begin{array}{l} \sum_ {i = 1} ^ {| \mathcal {I} |} a _ {i} (t) = 1, \forall t \in \mathcal {T}, \\ a _ {i} (t), w (t) = \{0, 1 \}, \forall i \in \mathcal {I}, \forall t \in \mathcal {T}, \\ (1 5), (1 6), (1 9), (2 0) \end{array}\tag{29}
$$

(30)

Note that Constraint (21) is simplified to Constraint (29), and Constraint (22) is removed as $b _ { i } ( t )$ is omitted. However, solving P1 remains challenging to due to the indeterminate value of $T ,$ which results in an unknown number of decision variables. In addition, P1 exhibits non-convexity due to the non-convex relationship between $R _ { i } ( t )$ and $q ( t )$ [34]. Furthermore, the presence of integer variables $a _ { i } ( t )$ and $w ( t )$ adds an additional layer of complexity to the problem. It is important to note that the fluctuation ofthe backhaul link capacity makes P1 a dynamic problem, instead of a static one. This means that $R ^ { S } ( t )$ cannot be treated as a constant value.

## IV. PROPOSED DRL-BASED ALGORITHM

In this section, we reformulate P1 as an MDP and propose a DRL-based algorithm to effectively solve it.

## A. MDP Formulation

Note that P1 is intractable and cannot be solved by using traditional optimization methods due to the factors mentioned above. However, MDP is well-suited for P1 because the state in the current time slot depends only on the state of the preceding time slot and the action taken in that time slot. To apply the DRL-based algorithm, we need to reformulate P1 as an MDP. The state space S, the action space A, and the reward function R for UAV trajectory design, association scheme of the IoRT devices and caching policy of the collected data can be defined as follows:

1) State Space: At the start of time slot t, the system state $S _ { t }$ which is inputted into the neural network to determine the subsequent action, comprises the current location of the UAV, the remaining storage of the cache, the data rate of the backhaul link and the remaining data quantity for each IoT node. Specifically,

$$
\mathcal {S} _ {t} = [ q (t), C (t), R ^ {S} (t), D _ {1} (t), D _ {2} (t), \dots , D _ {| \mathcal {I} |} (t) ],\tag{31}
$$

Therefore, the system state space can be expressed as

$$
\mathcal {S} = \{\mathcal {S} _ {t} | 0 \leq D _ {i} (t) \leq D _ {i}, \forall i \in \mathcal {I}, 1 \leq t \leq T \}.\tag{32}
$$

2) Action Space: The action of the proposed SAGIN network $\boldsymbol { A } _ { t }$ at time slot t determines the location of the UAV, the association scheme of the IoRT devices and the caching policy of the collected data at time slot $t + 1$ . Hence, $\boldsymbol { A } _ { t }$

can be defined as

$$
\mathcal {A} _ {t} = [ \phi (t + 1), a _ {1} (t + 1), \dots , a _ {| \mathcal {I} |} (t + 1), w (t) ],\tag{33}
$$

where $\phi ( t + 1 ) = \{ \mathrm { e a s t } { \quad }$ , west, south, north}. To apply DRL, we have discretized the action space ofUAV’s trajectory into a set of limited available directions. Note that this approach has been widely adopted in previous works [35], [36] and is considered a good approximation when the step size is much smaller compared to the size of the moving area. Otherwise, to learn the optimal trajectories, the agent would need to numerically evaluate arbitrary UAV motion, a task that would require a much larger amount of computational resources. $a _ { i } ( t ) , w ( t ) = \{ 0 , 1 \} , \forall i \in \mathcal { T } , \forall t \in \mathcal { T }$ Since $\mathcal { A } _ { t } , \forall t \in \mathcal { T }$ share the same available actions, the system action space can be defined as

$$
\mathcal {A} = \mathcal {A} _ {t}.\tag{34}
$$

3) Reward: The design of the reward function should align with the objective of minimizing the completion time of data collection. The reward function should consist of both positive and negative rewards to provide appropriate incentives or penalties for the agent’s actions. The positive reward component should encourage the agent to make progress towards completing the mission. This can be achieved by providing a reward when data is successfully collected and offloaded, indicating progress towards the completion of the task. On the other hand, the negative reward component should discourage delays or inefficient actions that could hinder the completion time. This can be achieved by imposing a penalty for delays in data collection. Specifically,

$$
r (t) = - \delta + w _ {d} [ \Delta^ {S} (t) + \Delta^ {A} (t) ],\tag{35}
$$

where $\Delta ^ { S } ( t )$ and $\Delta ^ { A } ( t )$ are the amount of data offloaded in the backhaul link and collected in the access link, respectively, and $w _ { d }$ is a coefficient that balances the reward for data collection and the penalty for delay.

In the proposed dynamic SAGIN, the system state transitions from one time slot to another based on the actions taken in previous time slots. Specifically,

$$
C (t) = \min \left\{C, C (t - 1) + R ^ {S} (t) \delta \sum_ {i = 1} ^ {| \mathcal {I} |} a _ {i} (t) \right.
$$

$$
\left. - \sum_ {i = 1} ^ {| \mathcal {I} |} R _ {i} (t) \delta a _ {i} (t) \right\}, \forall t \in \mathcal {T},\tag{36}
$$

$$
\begin{array}{c} D _ {i} (t) = \max \left\{0, D _ {i} (t - 1) - \min \left[ R _ {i} (t - 1) \delta w (t) \right. \right. \\ \times a _ {i} (t - 1), C (t - 1) ] \}, \forall i \in \mathcal {I}, \forall t \in \mathcal {T}. \end{array}\tag{37}
$$

## B. The Learning Rate

To achieve faster convergence while ensuring learning stability, we set the learning rate to be a relatively higher value in the initial stage of learning and decrease it in the later stage, as

![](images/0e644e93e3d493710fad1cdefaceac6b74a1ac3866f2d9de9d96fba64bbf9c88.jpg)  
Fig. 4. Example of the learning rate.

follows,

$$
l _ {r} = \left\{ \begin{array}{l l} l _ {0} - \frac {(l _ {0} - l _ {1})}{m} t, & \text { if } t \leq 0. 5 T _ {s}, \\ l _ {1}, & \text { if } t > 0. 5 T _ {s}, \end{array} \right.\tag{38}
$$

where $l _ { 0 }$ and $l _ { 1 }$ represent the initial and later stage learning rates, respectively. m is the threshold that determines the transition point between the initial larger learning rate and the later smaller learning rate. $T _ { s }$ denotes the maximum allowed time step. Fig. 4 gives an example of the learning rate with $l _ { 0 } = 0 . 0 0 1$ $l _ { 1 } = 0 . 0 0 0 1 , m = 0 . 5$ and $T _ { s } = 6 \times 1 0 ^ { 6 }$ . By starting with a larger learning rate in the beginning, the agent can converge faster towards a good solution. As the training progresses, the learning rate is reduced to a smaller value, slowing down the updates to the model’s parameters. This adjustment helps to fine-tune the learned representations and make more precise adjustments to the parameters. Slowing down the learning rate in later stages of training can also prevent overshooting and oscillations, leading to a more stable convergence.

## C. DRL-Based Algorithm

Next, we apply the Q-learning technique to tackle the reformulated MDP. However, due to the involvement of large state spaces in our problem, using a conventional Q-table would result in a significant increase in memory requirements. To overcome this challenge, we adopt a different approach by leveraging deep neural networks, as proposed in the work [17], to represent the relationship between the action and state space. By utilizing deep neural networks as function approximators, we can effectively handle the large state spaces and capture the complex interactions between actions and states. This allows us to approximate the Q-values and make efficient decisions in our Q-learning framework.

The Q network parameters are updated by minimizing the loss function:

$$
\mathcal {L} (\pmb {\theta}) = (y _ {t} - Q (s _ {t}, a _ {t}; \pmb {\theta})) ^ {2},\tag{39}
$$

![](images/7d898a7b6ca4583d51bc7747f47df603ff2ecdcd76676e68c423b8811eb01655.jpg)  
Fig. 5. DQN with target network.

where $s _ { t }$ and $a _ { t }$ are state and action at time step t, respectively. θ are the weights of the $Q$ network. $Q ( s _ { t } , a _ { t } ; \pmb { \theta } )$ is the approximated action-value function at time step t, and

$$
y _ {t} = \left\{ \begin{array}{l} r _ {t}, \text { if   episode   terminates   at   step   t + 1 }, \\ r _ {t} + \gamma \max _ {a ^ {\prime}} \hat {Q} (s _ {t + 1}, a ^ {\prime}; \hat {\boldsymbol {\theta}}), \text { otherwise }, \end{array} \right.\tag{40}
$$

where $r _ { t }$ is the reward at time step t, γ is the discount factor that specifies the weight of future rewards, and $\hat { \pmb { \theta } }$ is the vector/matrix representing weights of the target $\hat { Q }$ network. $\mathcal { L } ( \pmb \theta )$ measures the discrepancy between the predicted Q-value $Q ( s _ { t } , a _ { t } ; \pmb { \theta } )$ and the target Q-value $y _ { t }$ . The objective of the optimization process is to improve the accuracy of the neural network in approximating the Q-values and ultimately enhance the performance of the Q-learning algorithm. Note that the target network, as shown in Fig. 5, is introduced to reduce the overestimation and avoid the error propagation, which are caused by the maximization operation when calculating the temporal difference (TD) target. The fixed parameters in the target network provide a consistent reference for calculating the TD target, reducing the potential for overestimation and error accumulation. The delayed updates of the target network ensure that the learning process has a more stable target to learn from, thus improving the stability and convergence of the Q-learning algorithm. The details of the DRL-based algorithm is shown in Algorithm 1. The computational complexity of the proposed algorithm is determined by the operations in each iteration. For a fully connected neural network with K hidden layers, the corresponding time complexity can be calculated as [17] $\begin{array} { r } { \mathcal { O } ( n _ { I } n _ { 1 } + \sum _ { k = 1 } ^ { K - 1 } n _ { k } n _ { k + 1 } + n _ { K } n _ { O } ) } \end{array}$ . Here $n _ { I } , n _ { O }$ and $n _ { k } , \forall k \in \{ 1 , 3 , \ldots , K \}$ denote the number of neurons in the input layer, the output layer and the k-th hidden layer, respectively. Consequently, the complexity of each iteration in Algorithm 1 can be expressed as $\begin{array} { r } { \bar { \mathcal { O } } ( | S | ( \bar { n } _ { 1 } ) + \sum _ { k = 1 } ^ { K - 1 } ( n _ { k } n _ { k + 1 } ) + n _ { K } | \mathcal { A } | ) } \end{array}$ where |S| and |A| stand for the cardinality of state space and action space, respectively.

## V. NUMERICAL RESULTS

We consider a 3 km × 3 km area with 5 IoRT devices located at (300, 300), (300, 2700), (1500, 1500), (2700, 300), and (2700, 2700), respectively. The flying height of the UAV H is set to 100 m. The initial and final point of the UAV is located at Q $= ( 0 , 0 )$ . The data size of the IoRT devices are generated using a Gaussian random distribution with an average of 2 GB and a standard deviation of 100 MB. Unless specified otherwise, the simulation employs the parameters presented in Table I. For the DQN implementation, we utilize PyTorch. The DQN model comprises two hidden layers, each containing 128 neurons. The buffer size is set to 200,000, and the discount factor, which determines the weight of future rewards, is set to 0.99.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 1: DRL-Based Algorithm.

1: Initialize the Q network and target  $\hat{Q}$  network with randomly values of  $\theta$  and  $\hat{\theta}$ , respectively;
2: Initialize the replay buffer;
3: for step = 1,  $T_{s}$  do
4: Obtain action  $a_{t}$  according to the  $\epsilon$  greedy policy;
5: Take action  $a_{t}$  and obtain the reward  $r_{t}$  and the next state  $s_{t+1}$ ;
6: Store the tuple  $(s_{t}, a_{t}, r_{t}, s_{t+1})$  in the replay buffer;
7: Randomly obtain N transitions from the replay buffer;
8: Obtain the value of the loss function, (39);
9: Take a gradient descent step with respect to the parameters of Q-network  $\theta$ ;
10: Set  $\hat{Q} = Q$  at every fixed number of steps;
11: end for
</div>

TABLE I SIMULATION PARAMETERS

<table><tr><td>Parameters</td><td>Definitions</td><td>Values</td></tr><tr><td> $\gamma_0$ </td><td>Pathloss at the reference distance</td><td>42 dB</td></tr><tr><td> $\sigma^2$ </td><td>Noise power</td><td>-80 dBm</td></tr><tr><td>B</td><td>Total available bandwidth</td><td>10 MHz</td></tr><tr><td>P</td><td>Transmit power of IoRT devices</td><td>0.3 W</td></tr><tr><td> $V^m$ </td><td>Max velocity of UAV</td><td>20 m/s</td></tr><tr><td>C</td><td>Cache capacity</td><td>1.5 GB</td></tr><tr><td> $μ_D$ </td><td>Average data size</td><td>2 GB</td></tr><tr><td> $σ_D$ </td><td>Deviation of data size</td><td>100 MB</td></tr><tr><td>δ</td><td>Duration of each time slot</td><td>0.5 s</td></tr><tr><td>L</td><td>Buffer size</td><td>200,000</td></tr><tr><td>γ</td><td>Discount factor</td><td>0.99</td></tr><tr><td> $l_0$ </td><td>Initial learning rate</td><td>0.001</td></tr><tr><td> $l_1$ </td><td>Final learning rate</td><td>0.0001</td></tr></table>

![](images/d2d7bcbdb5c6b90e9141b651c8027ceb7baccda476803998c46001a388dbcca6.jpg)  
Fig. 6. Episode reward.

Figs. 6, 7 and 8 show the performance of our proposed DRL-based algorithm. As observed in Fig. 6, the reward value gradually increases as the number of training steps progresses. This upward trend signifies that the algorithm is learning to make improved decisions and accomplish its objectives more effectively. Fig. 7 shows that the training loss gradually decreases over the course of learning. The fluctuations in the training loss can be attributed to the randomness introduced by stochastic gradient descent (SGD) optimization or the variability present in the mini-batches. The decreasing training loss suggests that the model is converging towards a better representation of the problem and is becoming more accurate in predicting the desired outcomes. Fig. 8 provides validation of the effectiveness of the proposed algorithm by demonstrating the gradual increase in the collected percentage of data as the training steps progress. The result shows that the algorithm successfully achieves a collected data percentage of 100%, indicating that the mission can be completed using the DRL-based algorithm. Overall, the above three figures verify the convergence and effectiveness of our proposed algorithm.

![](images/ccd05a11357b142fa1ffaefd46f28f8ee3225804edaf36c10dd2fdd58eac74e3.jpg)  
Fig. 7. Training loss.

![](images/ffb5195f23e98005d6012b0bbd507d1c40c835741cf89a6fb51dfde2d4e1a386.jpg)  
Fig. 8. Collected percent.

Fig. 9 illustrates a snapshot of the UAV’s trajectory obtained using the proposed algorithm and depicts the variation in the cached data size within the UAV. Note that the UAV starts by approaching the nearest IoRT device. In the meantime, the amount of cached data in the UAV continuously increases during this phase because the backhaul link capacity is not large enough to accommodate all the data collected in the access link and the excess data has to be stored in the UAV temporarily. However, as the backhaul link capacity surpasses that of the access link, the cached data size gradually decreases, as observed from steps

![](images/e1a907c04495da1cd87859e8cc77d1ada889553bc661be5eae487f5285e8ca32.jpg)

Fig. 9. Snapshot of UAV’s trajectory obtained by the proposed algorithm.  
![](images/ef7fb2a38e067b3983e28f063e0fb2fc69c39a4f9447323bc91f110fdfc8b46a.jpg)  
Fig. 10. Variation of cached data size.

100 to 300 and steps 1000 to 1350. The above statement can also be verified in Fig. 10, which shows how the cached data size changes as the backhaul link fluctuates. Note that we model the fluctuation of the backhaul link using a triangle wave with an amplitude of 60 Mbps and a period of 500 s (1000 steps).

Fig. 11 illustrates the trajectory of the UAV obtained by the proposed algorithm in two scenarios: even data distribution and uneven data distribution. In the even distribution scenario, all IoRT device have the same data size of 2 GB. However, in the uneven distribution scenario, the data size of the IoRT device located at the upper right (2700, 2700) is increased to 4 GB. It can be observed that the UAV approaches the IoRT device with the larger data size more closely in the uneven distribution scenario because the time saved in data collection by approaching the IoRT device with a larger data size outweighs the additional distance traveled by the UAV. This result demonstrates the adaptability of our proposed algorithm and its intelligent adjustment to minimize the completion time in different scenarios.

Figs. 12, 13 and 14 compare the performance of the proposed algorithm with two baseline algorithms, i.e., the circular trajectory algorithm and the proposed algorithm without cache. In the circular trajectory algorithm, the UAV collects data from each

![](images/6fe6afe8fced394ca5aba966ea1a6e53f78045e5202b6d61dc7661bf87839a88.jpg)  
Fig. 11. UAV’s trajectory with even and uneven IoRT data size.

![](images/52ff6eb40d8fa95a61b2742f891bdab12f8611c44be78eca4a26a6581739483b.jpg)  
Fig. 12. Completion time vs average data size.

![](images/3efb86ecc83037f2f00093abd46cd2196bd6c271e7968ff5e2beffc84281e709.jpg)  
Fig. 13. Completion time vs total available bandwidth.

![](images/0e23ed44d6c4d1d4479ae1b005bd04c60383a9bf48afa57c033a6df09dd14410.jpg)  
Fig. 14. Completion time vs cache capacity.

IoRT device at the nearest location and hovers around until the data collection is complete. The UAV is flying at the maximum allowed speed during the transition from one IoRT device to the next. In the proposed algorithm without cache, all the parameters are maintained the same as the proposed algorithm except that the UAV does not have a cache node. In Fig. 12, it can be observed that as the average data size of each IoRT device increases, the completion time of all three algorithms also increases. However, the proposed algorithm exhibits the shortest completion time compared to the two baseline algorithms. This is attributed to the adaptability of the proposed algorithm in adjusting the UAV’s trajectory and utilizing the cache to store collected data during periods of low data rates in the backhaul link.

In Fig. 13, we can observe that the reduction in completion time for the two baseline algorithms is insignificant when the total available bandwidth exceeds 20 MHz, and even with no further reduction after $B \geq 2 5 \mathrm { M H z }$ . This is because increasing the available bandwidth only enhances the data rate in the access link, while the system throughput remains limited by the backhaul link as the UAV has no cache. On the other hand, the completion time of the proposed algorithm continues to decrease as the total available bandwidth increases, attributed to the cache node equipped on the UAV. The increased available bandwidth reduces the time required in the access link to temporarily store the collected data during periods of low data rates in the backhaul link. By effectively utilizing the cache, the proposed algorithm takes advantage of the increased bandwidth to further optimize the completion time.

Fig. 14 illustrates the impact of cache capacity on the completion time of data collection. Since the two baseline algorithms do not have a cache node on the UAV, their completion times remain unaffected by changes in the cache capacity. However, the completion time achieved by the proposed algorithm decreases as the cache capacity increases. This is because a larger cache capacity allows for more storage of collected data during low data rate periods in the backhaul link, potentially reducing the data collection time during such periods, thereby further reducing the overall completion time.

![](images/93ad12b55980535f7fefa17e06cc0fd49852815be451d357efa9ce6a2a482a4c.jpg)  
Fig. 15. UAV’s trajectory with non-uniformly distributed IoRT devices.

![](images/9589bf2a40cb8d505ff534d85f4e4e45bbac84f05ef9b00d49c9148db2c62762.jpg)  
Fig. 16. Completion time with non-uniformly distributed IoRT devices.

Fig. 15 illustrates the UAV’s trajectory in a scenario with non-uniformly distributed IoRT devices. In this case, the five IoRT devices are located at (300, 300), (1500, 500), (2500, 1500), (2750, 2250) and (300, 900), respectively. All other parameters remain consistent with the scenario where IoRT devices are uniformly distributed. The figure demonstrates that, using the proposed algorithm, the UAV can adaptively adjust its trajectory and approach the IoRT devices properly to potentially reduce the completion time. Furthermore, Fig. 16 confirms that the performance of the proposed algorithm remains superior to the other two benchmark algorithms, just as it does when IoRT devices are uniformly distributed. The reduced completion time is attributed to the cache node, which acts as a buffer between the access link and the backhaul link. During periods of low data rates in the satellite link, data can be collected and temporarily stored in the cache node without being constrained by the limitations of the satellite link. When the satellite link conditions improve, the cached data can be offloaded to the satellite. This strategy enables the full utilization of the satellite link’s capacity during high data rates and helps circumvent the constraints imposed by the satellite link during periods of low data rates, resulting in less time taken by the proposed algorithm.

## VI. CONCLUSION

In this article, we have considered the problem of minimizing the completion time for IoRT data collection in a LEO satelliteassisted and cache-enabled UAV network. Our approach involves designing the UAV’s trajectory, the association scheme of IoRT devices, and the caching policy for collected data to achieve this objective. Unlike existing works, we have taken into account the fluctuation of the backhaul link capacity and proposed equipping the UAV with a cache node to mitigate the impact during low data rate periods. The formulated problem is non-convex, dynamic, and involves an infinite number of decision variables. To solve the formulated problem, we have reformulated it as an MDP and developed a DRL-based algorithm to find near-optimal solutions. We have conducted extensive numerical simulations to validate the effectiveness of the proposed algorithm under various scenarios. The simulation results have demonstrated that our proposed algorithm can adapt to different setups effectively. Moreover, the incorporation of a cache node on the UAV can effectively mitigate the influence of backhaul link capacity fluctuations, resulting in a reduction in completion time when compared to the two baseline algorithms. These findings highlight the benefits of our approach in optimizing IoRT data collection and improving overall system performance.

## REFERENCES

[1] W. Saad, M. Bennis, and M. Chen, “A vision of 6G wireless systems: Applications, trends, technologies, and open research problems,” IEEE Netw., vol. 34, no. 3, pp. 134–142, May/Jun. 2020.

[2] H. Tataria, M. Shafi, A. F. Molisch, M. Dohler, H. Sjöland, and F. Tufvesson, “6G wireless systems: Vision, requirements, challenges, insights, and opportunities,” Proc. IEEE, vol. 109, no. 7, pp. 1166–1199, Jul. 2021.

[3] C. -X. Wang et al., “On the road to 6G: Visions, requirements, key technologies, and testbeds,” IEEE Commun. Surv. Tuts., vol. 25, no. 2, pp. 905–974, Secondquarter2023.

[4] S. Zhang, W. Liu, and N. Ansari, “Joint wireless charging and data collection for UAV-Enabled Internet of Things network,” IEEE Internet Things J., vol. 9, no. 23, pp. 23852–23859, Dec. 2022.

[5] M. Vondra, M. Ozger, D. Schupke, and C. Cavdar, “Integration of satellite and aerial communications for heterogeneous flying vehicles,” IEEENetw., vol. 32, no. 5, pp. 62–69, Sep./Oct. 2018.

[6] M. De Sanctis, E. Cianca, G. Araniti, I. Bisio, and R. Prasad, “Satellite communications supporting Internet of Remote Things,” IEEE Internet Things J., vol. 3, no. 1, pp. 113–123, Feb. 2016.

[7] A. Baltaci, E. Dinc, M. Ozger, A. Alabbasi, C. Cavdar, and D. Schupke, “A survey of wireless networks for future aerial communications (FACOM),” IEEE Commun. Surv. Tuts., vol. 23, no. 4, pp. 2833–2884, Fourthquarter2021.

[8] H. Zhang, G. Pan, S. Ke, S. Wang, and J. An, “Outage analysis of cooperative satellite-aerial-terrestrial networks with spatially random terminals,” IEEE Trans. Commun., vol. 70, no. 7, pp. 4972–4987, Jul. 2022.

[9] X. Liu and N. Ansari, “Resource allocation in UAV-Assisted M2M communications for disaster rescue,” IEEE Wireless Commun. Lett., vol. 8, no. 2, pp. 580–583, Apr. 2019.

[10] S. Zhang and N. Ansari, “3D drone base station placement and resource allocation with FSO-Based backhaul in hotspots,” IEEE Trans. Veh. Technol., vol. 69, no. 3, pp. 3322–3329, Mar. 2020.

[11] A. Manzoor et al., “Ruin theory for energy-efficient resource allocation in UAV-Assisted cellular networks,” IEEE Trans. Commun., vol. 69, no. 6, pp. 3943–3956, Jun. 2021.

[12] X. Sun and N. Ansari, “Dynamic resource caching in the IoT application layer for smart cities,” IEEE Internet Things J., vol. 5, no. 2, pp. 606–613, Apr. 2018.

[13] T. Darwish, G. K. Kurt, H. Yanikomeroglu, M. Bellemare, and G. Lamontagne, “LEO satellites in 5G and beyond networks: A. review from a standardization perspective,” IEEE Access, vol. 10, pp. 35040–35060, 2022.

[14] “Starlink download speeds fluctuate wildly from 300 mbps to 10 mbps in 100 tests,” Accessed: Jun. 06, 2023. [Online]. Available: https://wccftech.com/starlink-download-speeds-fluctuate-wildly-from-300-mbps-to-10-mbps-in-100-tests/

[15] T. Royster, J. Sun, A. Narula-Tam, and T. Shake, “Network performance of pLEO topologies in a high-inclination Walker delta satellite constellation,” inProc. IEEE Aerosp. Conf., 2023, pp. 1–9.

[16] M. Ozger et al., “6G for connected sky: A. vision for integrating terrestrial and non-terrestrial networks,” in Proc. Joint Eur. Conf. Netw. Commun. 6G Summit (EuCNC/6G Summit), 2023, pp. 711–716.

[17] V. Mnih et al., “Human-level control through deep reinforcement learning,” Nature, vol. 518, no. 7540, pp. 529–33, Feb. 2015.

[18] T. P. Lillicrap et al., “Continuous control with deep reinforcement learning,” in Proc. 6th Int. Conf. Learn. Representations, 2016, pp. 1–14.

[19] M. Volodymyr, K. Kavukcuoglu, D. Silver, A. Graves, and I. Antonoglou, “Playing Atari with deep reinforcement learning,” in Proc. NIPS Deep Learn. Workshop, 2013.

[20] J. Schulman, F. Wolski, P. Dhariwal, A. Radford, and O. Klimov, “Proximal policy optimization algorithms,” 2017, arXiv:1707.06347.

[21] R. S. Sutton and A. G. Barto, Reinforcement Learning: An Introduction. Cambridge, MA, USA: MIT Press, 2016.

[22] W. Xu et al., “Minimizing the deployment cost of UAVs for delay-sensitive data collection in IoT networks,” IEEE/ACM Trans. Netw., vol. 30, no. 2, pp. 812–825, Apr. 2022.

[23] N. H. Chu, D. T. Hoang, D. N. Nguyen, N. Van Huynh, and E. Dutkiewicz, “Joint speed control and energy replenishment optimization for UAVassisted IoT data collection with deep reinforcement transfer learning,” IEEE Internet Things J., vol. 10, no. 7, pp. 5778–5793, Apr. 2023, doi: 10.1109/JIOT.2022.3151201.

[24] F. Cheng et al., “UAV trajectory optimization for data offloading at the edge ofmultiple cells,” IEEETrans. Veh. Technol., vol. 67, no. 7, pp. 6732–6736, Jul. 2018.

[25] K. Liu and J. Zheng, “UAV trajectory optimization for time-constrained data collection in UAV-Enabled environmental monitoring systems,” IEEE Internet Things J., vol. 9, no. 23, pp. 24300–24314, Dec. 2022.

[26] D. -H. Tran, S. Chatzinotas, and B. Ottersten, “Satellite- and cache-assisted UAV: A. joint cache placement, resource allocation, and trajectory optimization for 6G aerial networks,” IEEE Open J. Veh. Technol., vol. 3, pp. 40–54, 2022, doi: 10.1109/OJVT.2022.3142170.

[27] N. Cheng et al., “Space/Aerial-assisted computing offloading for IoT applications: A. learning-based approach,” IEEE J. Sel. Areas Commun., vol. 37, no. 5, pp. 1117–1129, May 2019.

[28] Y. Wang et al., “Joint resource allocation and UAV trajectory optimization for space–air–ground Internet of Remote Things networks,” IEEE Syst. J., vol. 15, no. 4, pp. 4745–4755, Dec. 2021.

[29] Z. Jia, M. Sheng, J. Li, D. Niyato, and Z. Han, “LEO-Satellite-Assisted UAV: Joint trajectory and data collection for Internet of Remote Things in 6G aerial access networks,” IEEE Internet Things J., vol. 8, no. 12, pp. 9814–9826, Jun. 2021.

[30] O. Montenbruck and E. Gill, Satellite Orbits: Models, Methods and Applications. Berlin, Germany: Springer-Verlag, 2000.

[31] S. Zhang, W. Liu, and N. Ansari, “Completion time minimization for data collection in a UAV-enabled IoT network: A deep reinforcement learning approach,” IEEE Trans. Veh. Technol., vol. 72, no. 11, pp. 14734–14742, Nov. 2023.

[32] X. Sun, N. Ansari, and R. Fierro, “Jointly optimized 3D drone mounted base station deployment and user association in drone assisted mobile access networks,” IEEE Trans. Veh. Technol., vol. 69, no. 2, pp. 2195–2203, Feb. 2020.

[33] S. Zhang, W. Liu, and N. Ansari, “On tethered UAV-Assisted heterogeneous network,” IEEE Trans. Veh. Technol., vol. 71, no. 1, pp. 975–983, Jan. 2022.

[34] S. Boyd and L. Vandenberghe, Convex Optimization. Cambridge, U.K.: Cambridge Univ. Press, 2004.

[35] K. K. Nguyen, T. Q. Duong, T. Do-Duy, H. Claussen, and L. Hanzo, “3D UAV trajectory and data collection optimisation via deep reinforcement learning,” IEEE Trans. Commun., vol. 70, no. 4, pp. 2358–2371, Apr. 2022.

[36] V. Saxena, J. Jaldén, and H. Klessig, “Optimal UAV base station trajectories using flow-level models for reinforcement learning,” IEEE Trans. Cogn. Commun. Netw., vol. 5, no. 4, pp. 1101–1112, Dec. 2019.

![](images/18346b605ec8d0baece2107f3b5c15c73f8c725e03f67c100abb4c6832991446.jpg)

Shuai Zhang (Member, IEEE) received the B.E. and M.E. degree from the Department of Electronic Engineering, University of Electronic Science and Technology of China, Chengdu, China and Ph.D. degree in electrical engineering from New Jersey Institute of Technology, Newark, NJ, USA, in 2014, 2017 and 2022, respectively. He is currently a Postdoctoral Researcher with the School of EECS, KTH Royal Institute of Technology, Stockholm, Sweden. His research interests include space-air-ground integrated networks, Internet of Things, mobile edge computing, optical networks, UAV-assisted communications, and artificial intelligence in wireless networks.

![](images/946d69fa0201ede235f7e38f503d4c508f7b2630cb8f5341692af0eb409caeae.jpg)

Tianzhang Cai received the B.E. degree in electrical and computer engineering from Shanghai Jiao Tong University, Shanghai, China, in 2021 and the M.Sc. degree in machine learning from the KTH Royal Institute ofTechnology, Stockholm, Sweden, in 2023. He was a Research Engineer with KTH, focusing on machine learning applications in 5G networks. His research interests include multi-agent reinforcement learning, deep learning, and data analytics in the context of wireless communications and network optimization.

![](images/497c8b42518ef0d4650caa8a1f6521d148560b902d50f4c0e288d03cdbbff10d.jpg)  
and blockchain assisted networks.

Di Wu received the B.E. and M.E. degrees from the Department of Electronic and Communication Engineering, Harbin Institute of Technology, Harbin, China, in 2013 and 2015 respectively. He received the Ph.D. degree in electrical engineering from the New Jersey Institute of Technology, Newark, NJ, USA, 2020. He was a Postdoctal Researcher with the KTH Royal Institute of Technology, Stockholm, Sweden, from 2021 to 2023. His research interests include non-terrestrial network, AI assisted wireless communications, Internet of Things, cyper security,

![](images/c9f8eeaef6c26a482a3d51fd16f0972384dc6903910478118fb75a16cea458c5.jpg)

Dominic A. Schupke (Senior Member, IEEE) is a Research Leader in reliable communication networks, currently focusing on Wireless Communications with Airbus, Munich, Germany. He is also a lecturer in network planning with Technical University of Munich (TUM), Munich. Prior to Airbus, he was with Nokia, Espoo, Finland, Siemens, Munich, and TUM. He studied electrical engineering and information technology with RWTH Aachen, Imperial College London, London, U.K., and TUM, from where he received a Dr.-Ing. degree (summa cum laude). He is author or co-author of more than 150 journal and conference papers (Google Scholar h-index 32). His recent research addresses aerospace networks.

![](images/a2e6995311c81f0ac6fa3fc7217de1a2d5dc8ed0147ad6e0156dd610790160e8.jpg)

Nirwan Ansari (Life Fellow, IEEE) is Distinguished Professor of ECE with NJIT. He has co-authored three books and more than 500 technical publications. Some of his recognitions include several Excellence in Teaching Awards, a few best paper awards, the IEEE GCCTC Distinguished Technical Achievement Recognition Award, the ComSoc AHSN TC Technical Recognition Award, Purdue University Outstanding Electrical and Computer Engineer Award, the NCE Excellence in Research Award, the NJ Inventors Hall of Fame Inventor of the Year Award, the Thomas

Alva Edison Patent Award, and designation as a COMSOC Distinguished Lecturer. He has also been granted 36 U.S. patents.

![](images/827f5eae6ecb5e3ce37af62b158b0af9a5172aba88b7e46aeee2c1d70054be94.jpg)

Cicek Cavdar (Member, IEEE) received the Ph.D degree in computer science from the University of California, Davis, CA, USA and Istanbul Technica University, Istanbul, Turkey in 2009. She is currently an Associate Professor, leading a research group on intelligent network systems with the School of EECS, KTH Royal Institute ofTechnology, Stockholm, Sweden. After her Ph.D., she was an Assistant Professor in computer engineering department, Istanbul Technica University. She was the Symposium Chair of IEEE ICC 2017 (GCSN), held in Paris. She has chaired

several workshops on green mobile broadband technologies and Green Mobile Networks last ten years co-located with IEEE ICC and Globecom. She had leading roles in several European projects in the areas of aerial communications and green networks such as EU EIT Digital projects 5GrEEn: Towards Green 5G Mobile Networks and Seamless Direct Air to Ground Communications (DA2GC) in Europe- ICARO-EU. During 2015-2018, she was the leader of Swedish cluster for the EU Celtic Plus Project SooGREEN Service Oriented Optimization of Green Mobile Networks and since 2018, she has been in the same role with the EU Celtic Plus project AI4Green Artificial Intelligence for Green Mobile Networks. Her research interests include design and analysis of telecommunication networks with focus on beyond 5G mobile networks, edge/cloud computing, Big Data in the network, URLLC, energy efficiency, and AI assisted mobile networks. She is the technical coordinator of EU Celtic-Next 6G-SKY - 6G for Connected Sky Project which has started recently.
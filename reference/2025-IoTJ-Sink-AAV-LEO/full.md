# Spectrum-Energy Efficient Sink-AAV-LEO Backbone Networks to Ensure Ubiquitous Data Collection Timeliness

Hanjian Liu and Jinsong Gui , Member, IEEE

Abstract—The rise of low Earth orbit (LEO) satellites and autonomous aerial vehicles (AAVs) has facilitated the integration of space–air–terrestrial networks, enabling ubiquitous data collection in Internet of Remote Things (IoRT) networks. However, limited battery capacity of sinks/AAVs and scarce spectrum in these networks make it challenging to build spectrum-energy efficient backbone networks for timely data collection. In this article, we explore the resource allocation problem in Sink-AAV-LEO-based data collection scenarios, where sink nodes gather data from sensors, and AAVs relay it to LEO satellites. To ensure data collection timeliness while optimizing energy and spectrum use, we focus on optimizing the three-hop network structure, power control for sink nodes, path selection and power control for AAVs, and bandwidth allocation for AAV-LEO links. Although these tasks should theoretically be modeled as a global optimization problem, solving them within tolerable time complexity is difficult. Therefore, we first establish a threehop network using our proposed optimization mechanism. Then, we describe the Sink-AAV and AAV-LEO resource allocation problems, and propose the corresponding solutions via utilizing our improved deep reinforcement learning algorithm, namely ISS-proximal policy optimization. Finally, we solve the global problem based on the solutions to the above two local problems. Besides, our simulation results are compared with various benchmark schemes, validating the effectiveness and superiority of our proposed solutions across different perspectives.

Index Terms—Deep reinforcement learning (DRL), Internet of Remote Things (IoRT), resource allocation, ubiquitous data collection, autonomous aerial vehicle (AAV) path selection.

## I. INTRODUCTION

generation (6G) mobile communication system, the integration of space–air and terrestrial (even underwater) networks is gaining increasing attention, which supports Internet of Remote Things (IoRT) applications [1]. The IoRT applications include various remote monitoring systems for wildlife change, vegetation deterioration, natural disasters, and climate change [2], which can alleviate the difficulty of dispatching personnel and deploying large amounts of costly equipment in remote areas. However, large amounts of lowcost IoRT devices must send their sensed data to remote data centers for further analysis, and there are still many blind spots that ground wireless networks are difficult to cover [3], [4]. Thus, it is of great significance to ensure data collection timeliness in IoRT applications via reliable and efficient endto-end transmission.

Satellite communication systems, such as geostationary (GEO), medium Earth orbit (MEO), and low Earth orbit (LEO) satellites, are widely used in ecological monitoring, emergency rescue, navigation, and positioning due to their seamless coverage and global broadband access [5]. Compared with medium/high Earth orbit satellites, LEO satellites have the advantage of low propagation loss/delay [6], which is an indispensable infrastructure for IoRT devices to connect to remote data centers. However, relying only on LEO satellites to directly connect low-cost IoRT devices still faces some challenges [7]: 1) the number of concurrent connections for a single LEO satellite is limited while the number of low-cost IoRT devices is huge; 2) the limited resources of low-cost IoRT devices cannot guarantee the performance of long-distance transmission; and 3) most low-cost IoRT devices lack the hardware/software to connect directly to LEO satellites.

The use of autonomous aerial vehicles (AAVs) as bridges (or relays) between LEO satellites and IoRT devices effectively addresses the above challenges. They can fulfill diverse aerial functions, such as acting as aerial base stations or relays, air edge computing platforms, and aerial data collectors, while also offering flexible deployment as mobile satellite ground stations [8]. AAV-assisted communication augments the capability of ground networks and offers adaptable connectivity to traditional infrastructures, forming a crucial component of integrated ground–air–space wireless networks [9]. However, new challenges have emerged: 1) how to plan the trajectory of each AAV so that it can collect as much data as possible during a battery-charged flight; 2) how to match the allocated resources (i.e., power and bandwidth) with the communication among sensor nodes, sink nodes, and UAVs to ensure the timeliness of end-to-end data transmission in a cost-effective way; and 3) how to efficiently utilize spectrum resources to meet specific transmission requirements.

In this article, Sink-AAV-LEO backbone networks are needed to ensure ubiquitous data collection timeliness in a cost-effective way. To do this, we divide the three-hop uplink data transmission tasks into two layers. In Sink-AAV layer, a small number of sink nodes are selected from large amounts of IoRT devices via a typical clustering algorithm, while other IoRT devices act as sensor nodes. The sensed data are first aggregated to a few sink nodes and then sent to AAVs, which enables AAVs to collect more data by giving priority to sink nodes with more backlog data. At the same time, AAVs’ movement and sink nodes’ transmission are limited by battery capacity, while the coordination of concurrent access to sink nodes also affects the data collection efficiency of UAVs. Therefore, it is necessary to cope with the challenges of AAV flight path selection and sink nodes power control. In AAV-LEO layer, in order to minimize data backlog and energy consumption of AAVs, we optimize the transmission powers of AAVs and bandwidth allocation for AAV-LEO links. Meanwhile, in order to perfectly match the data collection load to the allocated resources, we merge the optimizations of Sink-AAV layer and AAV-LEO layer into a global optimization problem and present an iterative algorithm based on deep reinforcement learning (DRL) to solve it. The main contributions in this article are listed as follows.

1) We propose a spectrum-energy efficient Sink-AAV-LEO backbone network, which is formed by the proposed three-layer clustering (TLC), consolidation and division processes (CDPs), orientation-based area division (OBAD), data symmetric balance (DSB), and sink rotation mechanism (SRM). Thus, in vast multiregional remote areas, reliable and spectrum-energy efficient realtime data collection can be achieved via this backbone network.

2) We describe the joint sink nodes’ power control and AAV path selection problem in Sink-AAV layer, and the joint AAVs’ power control and bandwidth allocation problem in AAV-LEO layer. Then, we combine proximal policy optimization (PPO) tool with independent action components, self-attention mechanism, and strict-hard Constraint to design an improved PPO (ISS-PPO), which can solve the above two local problems.

3) We describe a global problem about the backbone network and propose a dual iteration algorithm (DIA) to solve it, which aims to match the LEO satellite bandwidth size and AAV energy harvesting panel capacity with the data collection task load. In the DIA, besides completing the network formation, the two ISS-PPObased solutions need to be repeatedly invoked to get an approximate solution to the global problem.

4) The simulation results undergo comprehensive comparison against various benchmark strategies, examining their performance from multiple perspectives. Through this rigorous evaluation, we substantiate the effectiveness and superior capabilities of the proposed solutions.

The remainder of this article is structured as follows. We review the related works in Section II. Then, we describe the system model in Section III, followed by the problem formulation in Section IV. The proposed solutions are elaborated in Section V, and the simulation results are illustrated and analyzed in Section VI. Finally, we conclude this article in Section VII.

## II. RELATED WORK

In recent years, with the development of satellite communication technology, there has been a lot of works on space–air–ground integrated network (SAGIN) architectures. Particularly prominent works among them are AAV-satellite integrated networks [10], [11], [12], [13], [14], [15], [16], [17]. In particular, Hu et al. [10] proposed a novel network using mobile multi-AAVs as decoded-and-forward (DF) relays under the orthogonal time frequency space (OTFS) scheme to address the reliability threat problem in integrated LEO satellite and terrestrial communications. Li et al. [11] investigated the covert performance of the LEO satellite communication system and used the genetic algorithm (GA) to achieve the best covert rate by optimizing the power and trajectory of AAVs. The major emphasis in [12] is on the computational offloading dilemma, where deep learning methods are used to optimize the task success rate via considering energy dynamics and channel circumstances. Lin et al. [13] investigated the computational resource pricing and task offloading strategy in tactical mobile edge computing (MEC) ad-hoc network, which consists of multiple tactical edge nodes, ground MEC servers, AAV-MEC servers, and an LEO-MEC satellite server. Lakew et al. [14] proposed a network model in which MEC-enabled multiple LEO satellites provide computational services for a resource-constrained energy harvesting AAV (EH-AAV). The above works mainly focus on the functional design of AAV-satellite integrated networks, and consider AAVs as the bottleneck points of communication links for system performance optimization. However, as an important part of network applications, data collection is essential as a driver for system performance optimization.

In recent years, some relevant works on the performance optimization of data collection in SAGIN have been proposed [18], [19], [20], [21], [22], [23], [24], [25]. Ma et al. [18] investigated the resource allocation problem for a two-hop uplink AAV-LEO integrated data collection for IoRT networks, where numerous AAVs gather data from Internet of Things (IoT) devices and transmit them to LEO satellites. Lee et al. [19] investigated the problem of forwarding packets between two faraway ground terminals through satellite and AAV relays, where either radio-frequency (RF) or free-space optical (FSO) link is used in a nonterrestrial network (NTN) in which LEO satellites and AAVs are integrated. Prathyusha and Sheu [20] designed a low-complex resource allocation algorithm for IoT devices to maximize the throughput among IoT devices in the two-level uplink network, while Mohamed et al. [21] investigated the problem of joint AAV trajectory planning and LEO satellites selection in SAGIN. Zhang et al. [22] considered SAGIN incorporates a cache node on the AAV to cope with the data rate fluctuation in the backhaul link (from AAV to satellite), allowing temporary storage of collected data during low data rate periods. The above works optimized the overall data transmission of the system, and most of them focus on the improvement of SAGIN communication protocol and strategy.

The work in [18] is the first approach based on AAV-LEO integrated backbone for ubiquitous data collection with the joint consideration of bandwidth allocation of IoRT devices, trajectory design and power control of AAVs, and access selections to LEO satellites. This work is the most relevant to the issue concerned in this article. In [18], the formation of the hierarchical SAGIN IoRT network is mainly through dividing IoRT devices into different fixed areas based on their geographic locations, and each area is assigned one AAV to gather data from IoRT devices in this area. It fits well in scenarios where the number of divided areas is moderate and the number of IoRT devices per area is more balanced. Otherwise, more AAVs need to be deployed and also the average utilization rate per AAV will decline. In fact, there is a highly uneven distribution of IoRT devices in different areas, and thus the corresponding data collection load is also highly uneven, where one AAV per area will limit the optimization space for resource allocation. Therefore, it is necessary to further optimize the network structure of the AAV-LEO integrated backbone.

## III. SYSTEM MODEL

## A. Network Architecture

In remote areas, such as deserts and Gobi, numerous sensor nodes are randomly deployed on the ground to monitor the ecological environment. Due to the small number of personnel stationed and the limited ground communication infrastructure, it is difficult to establish or maintain a large number of concurrent end-to-end connections. At most, only a few satellite-ground stations can be constructed to facilitate onsite research tasks. This results in a large amount of ubiquitous ground-generated data that cannot be timely transmitted to data centers for processing, thus losing its timeliness. However, the deployability and high mobility of AAVs provide the possibility of establishing alternative communication paths for end-to-end data transmission. Since an LEO satellite periodically covers a ground area, it is hopeful and reasonable to establish a complete ground–air–space communication link. This involves how resources are allocated to improve the overall performance of the system. As shown in Fig. 1, we consider Sink-AAV-LEO backbone networks to timely collect data in IoRT applications, where massive IoRT devices $( \mathrm { i . e . , }$ sensor nodes) sense data and then transmit them to remote data centers via the selected Sink-AAV-LEO paths.

## B. Three-Layer Clustering Process

Due to the extremely wide monitoring range, it is reasonable that there are large amounts of sensor nodes distributed in a certain amount of geographically disjoint areas (e.g., denoted by M). In each area, sensor nodes are clustered based on the distance of geographical location, then each cluster is allocated one AAV. However, the number of sensor nodes in a cluster is still large and widely distributed, and the coverage of the AAV is limited, not all sensor nodes can be covered by the AAV at the same time. Hence, a cluster is subdivided into multiple groups, where each group’s size does not exceed the coverage range of the AAV, and the members in a group send data to their sink node. The AAV that belongs to a cluster provides time-sharing services to different groups in the cluster, receiving data collected from the sink node. To make more efficient use of each AAV’s concurrent service capabilities, each group needs to be divided into smaller subgroups and each of them has a sink node. When the AAV hovers over a group, the subgroups’ sink nodes simultaneously send data to the AAV. The above clustering process is called TLC. Any classical clustering algorithm can used in the first two levels of clustering process, while our proposed OBAD method is used in the third level. The OBAD will be introduced later. Each level of clustering in the TLC can be performed before the start of each mission cycle, depending on the position changes of the relevant sensor nodes, but it cannot be performed during the execution of every mission cycle in order to reduce the interference of clustering transformation on task transmission.

![](images/e027804f97659c183940b62decbee19e1ae0ea8cdf1bb7c64cde1c399f6f9df8.jpg)  
Fig. 1. Data collection scenario in the three-hop uplink integrated network.

The total number of AAVs in area m is denoted by $J _ { m } .$ We denote $\mathcal { U } = \{ U _ { 1 , 1 } , . . . , U _ { m , i } , . . . , U _ { M , J _ { M } } \}$ as the set of all AAVs, $\mathcal { C } ~ = ~ \{ C _ { 1 , 1 } , \ldots , C _ { m , i } , \ldots , C _ { M , J _ { M } } \}$ as the set of all clusters, $\begin{array} { r } { \mathcal { J } = \sum _ { m = 1 } ^ { M } J _ { m } } \end{array}$ as the number of clusters, and ${ \mathcal G } _ { m , i } = \{ G _ { m , i , 1 } , . . . , G _ { m , i , n } , . . . , G _ { m , i , N _ { C _ { m , i } } } \}$ as the groups in cluster $C _ { m , i } .$

## C. Consolidation and Division Process

Some small clusters or groups may have few sensor nodes in the first two levels of clustering process. Providing service to these zones alone brings an imbalance between costs and benefits [26]. In order to solve the above problem, we consolidate small clusters or groups into their adjacent clusters or groups. Taking the consolidation of clusters as an example, the selection criteria of adjacent cluster $C _ { \mathrm { n { e i } } }$ is given by

$$
C _ {\mathrm{nei}} = \arg \min _ {e \in \mathcal {C}} d _ {e}\tag{1}
$$

where $\mathcal { C }$ is the set of clusters, e denotes the eth cluster, $d _ { e }$ is the distance between the centroid of the small cluster and that of the eth adjacent cluster. Compared with the similar method in [26], this method reduces the time complexity from $O ( n ^ { 2 } )$ to O(n). Also, some big clusters (or groups) with multiple sensor nodes may emerge. It is unreasonable for limited resources of AAVs to handle these large-scale data transmissions. Therefore, we divided the large cluster into smaller ones based on its range and centroid. Specifically, if a cluster’s horizontal length exceeds its vertical length, it is split by the x-coordinate, where the nodes whose x-coordinates are less than the centroid’s x-coordinate form one cluster and the other nodes form another cluster. Otherwise, it is split by the y-coordinate. By employing the above CDP, we can manage the cluster/group sizes effectively, while maintaining a controllable number of clusters/groups and AAVs. This approach enhances resource utilization and data transmission efficiency.

## D. Three-Hop Transmission Process

1) First Hop Transmission From Sensor Nodes to Sink Nodes: In the 1st hop transmission, the sensor nodes in each subgroup transmit data to their sink node within the same subgroup. We assume that the sensor nodes have energy harvesting devices capable of gathering renewable energy like solar power, stored in batteries. Therefore, battery limitations, along with dynamic energy consumption, affect system performance. A sink node typically has the same restricted hardware resources as a sensor node, usually featuring just a single RF chain paired with an omnidirectional antenna. Hence, sink nodes only transmit data when connected to the AAV and only collect data at other times. Given the need for ubiquitous data transmission over a wide range with low battery consumption, we use long range (LoRa) technology to transmit data from sensor nodes to sink nodes.

In order to prevent a serious imbalance in energy consumption between sensor nodes and sink nodes, for each subgroup, multiple sensor nodes are selected to realize the rotation of aggregation tasks. Specifically, we choose several sensor nodes near the central region as candidate nodes in each subgroup. Then, in each subgroup, we use a circular queue to record these candidate nodes, with a pointer indicating the current sensor node for data collection as a sink node. After transmitting data to the AAV hovering over a group for service provision, each subgroup’s pointer in the group is passed to the next candidate node, which begins data collection upon receiving it. This process is called SRM.

2) Second Hop Transmission From Sink Nodes to AAVs: We set data collection of AAVs as periodic tasks, that is, mission cycle [27]. When a AAV’s mission cycle begins, it takes off from the battery replacement point and then flies to the designated groups to hover and collect data from sink nodes. This process of path selection and data collection is repeated until the AAV has only the remaining power to return to the battery replacement point. We limit the duration of each mission cycle to within T. Due to each AAV being assigned to disjoint clusters, their mission cycles can be conducted independently and synchronously.

AAVs have the same energy harvesting function as sensor nodes to provide power for transmitting data to LEO satellites. We assume that each AAV is equipped with an energy harvesting panel. Meanwhile, AAVs are equipped with replaceable batteries, which can be replaced to perform the data collection task again if the current battery level is depleted. In order to make rational use of limited battery resources and ensure seamless data transmission of AAVs, the replaceable battery energy is only used for noncommunication operations (e.g., flight and hovering of AAVs) and harvested energy for communication operations, i.e., transmitting data to LEO satellites.

3) Third Hop Transmission From AAVs to LEO Satellites: The ultradense LEO satellite constellation is considered in the 3rd hop transmission, so each AAV can always select the proper one from the multiple LEO satellites observed by it to hand over its data. These LEO satellites can temporarily store their received data and transmit them to the data center on the ground eventually. In this hop, AAVs can simultaneously collect and send data during their mission cycles, and relay all untransmitted data to the satellite in the battery replacement points, then proceed to their next mission cycles. We divided the time of AAVs sending data to the satellites into several fixed length time slots (i.e., τ ), and AAVs employ a Store and Forward mode where data collected in one time slot is transmitted during the following time slot.

In the air–space communication scenario, nonorthogonal multiple access (NOMA) is applied to improve spectrum efficiency and system capacity. We divide the frequency band into sub-bands for allocation and sharing. Sub-bands are distributed strategically, with AAVs in the same area using NOMA to share allocated sub-bands.

## E. Ground–Air Transmission Performance Measurement

For simplification, we take cluster $C _ { m , i }$ as an example to analyze the communication among sensor nodes, sink nodes, and AAVs, and assume that the AAV $U _ { m , i }$ serving this cluster is the ith AAV in area m.

Unlike sensor nodes, a typical AAV is assumed to possess enough hardware resources to support K + 1 RF chains with nonoverlapping beams. This enables it to simultaneously receive data from up to K sink nodes within the same ground– air frequency band while communicating with an LEO satellite in the air–space satellite frequency band, e.g., K-above (Ka) band, during a mission cycle. In order to fully utilize the concurrency capability of AAVs, we propose the OBAD method. To be more specific, we use the group centroid as a centre point, equally dividing each group into K subgroups based on K orientations, denoted as $\bar { \mathcal { Q } } = \{ \bar { b } _ { m , i , n } ^ { 1 } , \dots , b _ { m , i , n } ^ { \tilde { k } } , \dots , b _ { m , i , n } ^ { K } \}$ in group $G _ { m , i , n } .$ , and select a sink node using the SRM method in each subgroup so that the sink node in each subgroup can connect to a AAV’s beam when the AAV hovers over the group centroid. The sink nodes in group $G _ { m , i , n }$ are denoted as $\bar { \mathcal { S } _ { m , i , n } } = \{ S _ { m , i , n } ^ { 1 } , \ldots , S _ { m , i , n } ^ { k } , \ldots , \bar { S ^ { K } } _ { m , i , n } \}$ , and the nodes in subgroup $b _ { m , i , n } ^ { k }$ are denoted as $\mathcal { R } ^ { k } = \{ 1 ^ { k } , . . . , r ^ { k } , . . . , R _ { m , i , n } ^ { k } \}$ Due to TLC clustering sensor nodes by geographical location, we assume that the group-air data transmission in different clusters will not interfere with each other and the interference from sensor nodes using low transmission power only affects other sensor nodes in the same group.

In each mission cycle, each active sensor node is scheduled to send data for one fixed duration τ at most to their respective sink nodes. Each sink node can select several active sensor nodes through a fair algorithm to receive data, employing a time division multiple access (TDMA) mode. The sink node aggregates all received data into a single packet for transmission. A binary variable $\phi _ { b _ { m , i , n } ^ { k } , r ^ { k } }$ is employed to indicate whether sensor node $r ^ { k }$ in subgroup $b _ { m , i , n } ^ { k }$ is serviced: it equals 1 to be served and 0 otherwise. The data collected in subgroup $b _ { m , i , n } ^ { k }$ by sink nodes in one mission cycle is denoted as $D G _ { b _ { m , i , n } ^ { k } } ,$ , which is calculated by

$$
\begin{array}{l} R _ {S _ {m, i, n} ^ {k}, r ^ {k}} \\ = \left\{ \begin{array}{l} 0, \qquad \text {if} \phi_ {b _ {m, i, n} ^ {k}, r ^ {k}} = 0 \\ W _ {\mathrm{RS}} \log \left(1 + \frac {p _ {S _ {m , i , n} ^ {k} , r ^ {k}} \hbar_ {S _ {m , i , n} ^ {k} , r ^ {k}}}{W _ {\mathrm{RS}} \mathbb {N} _ {0} + \sum_ {k ^ {\prime} = 1 , k ^ {\prime} \neq k} ^ {K} p _ {S _ {m , i , n} ^ {k ^ {\prime}} , r ^ {k ^ {\prime}}} \hbar_ {S _ {m , i , n} ^ {k} , r ^ {k ^ {\prime}}}}\right), \text {else} \end{array} \right. \end{array}\tag{2}
$$

$$
D G _ {b _ {m, i, n} ^ {k}} = \sum_ {r ^ {k} = 1 ^ {k}} ^ {R _ {m, i, n} ^ {k}} \tau R _ {S _ {m, i, n} ^ {k}, r ^ {k}}, \tau \sum_ {r ^ {k} = 1} ^ {R _ {m, i, n} ^ {k}} \phi_ {b _ {m, i, n} ^ {k}, r ^ {k}} \leq \mathcal {T}\tag{3}
$$

where $\mathbb { N } _ { 0 }$ denotes the power spectral density of the additive white Gaussian noise (AWGN) at the receivers, $W _ { \mathrm { R S } }$ is the bandwidth between any sensor node and any sink node, ${ { p } _ { S _ { m . i . n } ^ { k } } } , { { r } ^ { k } }$ is the transmission power of sensor node $r ^ { k }$ to sink node $S _ { m , i , n } ^ { k }$ which is determined by the available battery energy during each mission cycle, $\mathscr { R } _ { S _ { m , i , n } ^ { k } , r ^ { k } }$ is the channel gain between $r ^ { k }$ and $S _ { m , i , n } ^ { k } .$ Accordingly, the total data collected by all sink nodes in cluster $C _ { m , i }$ each mission cycle is

$$
D G _ {m, i} = \sum_ {n = 1} ^ {N _ {C _ {m, i}}} \sum_ {k = 1} ^ {K} \Big (D G _ {b _ {m, i, n} ^ {k}} \Big).\tag{4}
$$

The transmission from sink nodes to the AAV in a cluster adopts Beamforming mode, where each sink node in the same cluster monopolizes one receiving beam of the AAV to communicate with it. Each sink node’s transmission gain and transmission interference gain are approximated to 1, given its omnidirectional transmission feature as described in [28]. Considering each AAV’s directional reception feature, the reception gain of AAV $U _ { m , i } { ' } :$ s kth receiving beam to sink node $S _ { m , i , n } ^ { k }$ is determined by

$$
g _ {S _ {m, i, n} ^ {k}, k} \binom{\theta_ {S _ {m, i, n} ^ {k}, k},}{\phi_ {U _ {m, i, k}}} = \left\{ \begin{array}{l l} \frac {2 \pi - \big (2 \pi - \phi_ {U _ {m , i , k}} \big) \epsilon}{\phi_ {U _ {m , i , k}}}, & \theta_ {S _ {m, i, n} ^ {k}, k} \leq \frac {\phi_ {U _ {m , i , k}}}{2} \\ \epsilon , & \text {otherwise} \end{array} \right.\tag{5}
$$

where $\phi _ { U _ { m , i } , k }$ is the beam width of $U _ { m , i } { ' } \mathbf { s }$ kth receiving beam, and $\theta _ { S _ { m , i , n } ^ { k } , k }$ is the angle between the beam centerline of $U _ { m , i } { ' } \mathbf { s }$ kth receiving beam and the boresight direction from transmitter $S _ { m , i , n } ^ { k }$ to receiver $U _ { m , i }$ . In addition, $0 \leq \epsilon < 1$ is the side lobe gain, with $\epsilon \ll 1$ for narrow beams. Correspondingly, the transmission rate of sink node $S _ { m , i , n } ^ { k }$ to AAV $U _ { m , i }$ is presented as

$$
R _ {S _ {m, i, n} ^ {k}} = W _ {\mathrm{SU}} \log_ {2} \left(1 + \frac {p _ {S _ {m , i , n} ^ {k}} h _ {S _ {m , i , n} ^ {k}} g _ {S _ {m , i , n} ^ {k} , k}}{W _ {\mathrm{SU}} \mathbb {N} _ {0} + \sum_ {k ^ {\prime} = 1 , k ^ {\prime} \neq k} ^ {K} p _ {S _ {m , i ^ {\prime}} ^ {k}} h _ {S _ {m , i , n} ^ {k ^ {\prime}}} g _ {S _ {m , i , n} ^ {k ^ {\prime}} , k ^ {\prime}}}\right)\tag{6}
$$

where W is the bandwidth between sink nodes and AAVs, ${ { p } _ { { { S } _ { m , i , n } ^ { k } } } }$ is the transmission power of $S _ { m , i , n } ^ { k }$ to $U _ { m , i } , h _ { \ S _ { m , i , n } ^ { k } }$ is the channel gain between $S _ { m , i , n } ^ { k }$ and $U _ { m , i }$

We assign numbers to all groups within the same cluster and use a positive integer sequence $( L _ { m , i , 1 } , \dots , L _ { m , i , x } , \dots , L _ { m , i , X } )$ to represent the group service order of $\mathrm { A A V } ~ U _ { m , i }$ . In a mission cycle, the total data collected $\widehat {  Ḋ \mathbf Ḋ \mathrm Ḋ \mathbf Ḋ G Ḍ Ḍ }  _ { m , i }$ and energy consumption of movement $E _ { m , i }$ by AAV $U _ { m , i }$ in cluster $C _ { m , i }$ can be given by

$$
\widehat {\mathrm{DG}} _ {m, i} = \sum_ {n = 1} ^ {N _ {C _ {m, i}}} \sum_ {k = 1} ^ {K} R _ {S _ {m, i, n} ^ {k}} t _ {m, i, n} ^ {k}\tag{7}
$$

$$
E _ {m, i} = \sum_ {x = 1} ^ {X} \binom{p _ {h} t _ {m, i, L _ {m, i, x}} +}{p _ {f} \frac {d _ {L _ {m , i , x - 1} \cdot L _ {m , i , x}}}{v _ {f}}} + p _ {f} \frac {d _ {L _ {m , i , X} \cdot L _ {m , i , 0}}}{v _ {f}}\tag{8}
$$

where $t _ { m , i , n } ^ { k }$ is the transmission time of $S _ { m , i , n } ^ { k } , t _ { m , i , L _ { m , i , x } }$ is the AAV’s hovering time in group $G _ { m , i , L _ { m , i , x } } , \ p _ { h }$ and $p _ { f }$ are the AAV’s engine powers for hovering and flying, respectively, $d _ { L _ { m , i , x - 1 } \cdot L _ { m , i , x } }$ is the distance between the centroids of group $G _ { m , i , L _ { m , i , x - 1 } }$ and $G _ { m , i , L _ { m , i , x } } , \ G _ { m , i , 0 }$ is the battery replacement point, $\nu _ { f }$ is the flying speed of the AAV. $t _ { m , i , n } ^ { k }$ and $t _ { m , i , n }$ are calculated by

$$
t _ {m, i, n} ^ {k} = \min \left(\frac {\widehat {B} _ {S _ {m , i , n} ^ {k}} ^ {t} + \widehat {H} _ {S _ {m , i , n} ^ {k}} ^ {t}}{p _ {S _ {m , i , n} ^ {k}}}, \frac {D G _ {b _ {m , i , n} ^ {k}}}{R _ {S _ {m , i , n} ^ {k}}}\right)\tag{9}
$$

$$
t _ {m, i, n} = \arg \max _ {1 \leq k \leq K} t _ {m, i, n} ^ {k}\tag{10}
$$

where $B _ { ~ S _ { m , i , n } ^ { k } } ^ { t }$ and $H ^ { t } { } _ { S _ { m , i , n } ^ { k } }$ are the remaining battery energy and the harvested energy of $S _ { m , i , n } ^ { k }$ in mission cycle t, $, ~ p _ { S _ { m , i , n } ^ { k } }$ is the transmit power of $S _ { m , i , n } ^ { k } , R _ { S _ { m , i , n } ^ { k } }$ is the transmission rate from $S _ { m , i , n } ^ { k }$ to $U _ { m , i } .$ . The equation suggests that significant differences in data collection amount among sink nodes within the same subgroup can lead to inefficient data collection by the AAV. This occurs when some sink nodes have more data to transmit, while other sink nodes have already transmitted data, leaving the waste of hovering energy and some idle receiving beam not being utilized. To address this, sink nodes utilize DSB according to the characteristics of normal distribution of data volume. Specifically, within the same group, the sink node with the highest data sends to the sink node with the least; the second highest sends to the second least, and so forth. DSB is executed every certain period of time, with the time interval length depending on the group size: larger groups have shorter time intervals. Ultimately, data volumes are more averaged across sink nodes.

## F. Air–Space Transmission Performance Measurement

We assume that multiple LEO satellites in an orbit take turns to serve AAVs uninterruptedly, and each AAV only accesses its closest LEO satellite at the same time. The ground sensing area examined in this article, such as a coverage radius of 10 km, is significantly smaller compared to the LEO satellite beam coverage area, for instance, with a coverage radius of 50 km. Moreover, the arc length between adjacent LEO satellites sharing the same orbital plane is much longer than the radius of each ground sensing area. Consequently, it holds that during a given time slot, all AAVs share the same LEO satellite.

The LEO satellite receiver uses successive interference cancellation (SIC) to interpret signals from multiple AAVs on the channel. Initially decoded users face interuser interference from their set, while later ones benefit from reduced interference for better throughput. To mitigate SIC’s adverse effects, the decoding sequence should match users’ decreasing channel gains to the LEO satellite. Therefore, users with superior channel gains decode first, achieving high performance despite interuser interference. Conversely, users with weaker channel gain benefits from interference cancellation. Assume the channel gains of the AAVs be sorted in ascending order as $| h _ { m , 1 } | ^ { 2 } \leq | h _ { m , 2 } | ^ { 2 } \leq \cdots | h _ { m , i } | ^ { 2 } \leq \cdots | h _ { m , J _ { m } } | ^ { 2 }$ . Therefore, during the decoding of AAV $U _ { m , j } \mathbf { \bar { s } }$ message, the signals intended for all the AAV $U _ { m , i } ,$ , where $i > j ,$ are canceled, while the signals of the AAVs where $i < j$ are treated as noise [29].

In reality, limitations stemming from hardware, channel estimation inaccuracies, poor signal quality, among other factors, may lead to decoding errors in interfering signals. Consequently, residual interference might persist post-SIC, known as imperfect SIC. The residual interference resulting from imperfect SIC can be modeled as a linear function of the interfering signals’ power, while the coefficient for this function can be determined through long-term measurements [30]. Hence, considering imperfect SIC, the signal-to-interferenceand-noise ratio (SINR) of the jth AAV in sub-band m assigned to $J _ { m }$ AAVs is calculated as

$$
\gamma_ {m, j} = \frac {| h _ {m , j} | ^ {2} P _ {m , j}}{\sum_ {i = 1} ^ {j - 1} | h _ {m , i} | ^ {2} P _ {m , i} + W _ {B} D \rho_ {m} \mathbb {N} _ {0} + \gamma \sum_ {i = j + 1} ^ {J _ {m}} | h _ {m , i} | ^ {2} P _ {m , i}}\tag{11}
$$

where $W _ { B }$ is the bandwidth of each sub-band between AAVs and the LEO satellite. The coefficient $\gamma ,$ which falls within the range of [0, 1], represents imperfect SIC, with a higher value indicating increased interference. Alternatively, when $\gamma$ equals 1, there is no cancellation of interference whatsoever. This represents the most unfavorable scenario, offering a benchmark for analyzing any NOMA-based scenario in practical applications.

In this NOMA-aided multi-AAV network, assume there are a total of D sub-bands, and $\{ \rho _ { 1 } , \hdots , \rho _ { m } , \hdots , \rho _ { M } \}$ denotes the ratio of sub-bands within each area to the total number of subbands, whose total is less than or equal to 1. Each AAV’s total transmission power is evenly distributed across its allocated sub-bands. Accordingly, the instantaneous achievable rate of AAV $U _ { m , i }$ is formulated as

$$
R _ {m, i} (t) = W _ {B} D \rho_ {m} \log_ {2} \bigl (1 + \gamma_ {m, i} \bigr).\tag{12}
$$

## IV. PROBLEM FORMULATION

Given the multilevel transmission characteristics of our three-hop network, to optimize the system’s overall performance, we first need to clarify the data transmission and backlog situation of each hop, as well as the related energy consumption. In cluster $C _ { m , i } ,$ all sink nodes’ possible backlog of data and the energy consumption for ground–air data transmission in a mission cycle can be expressed as

$$
B D _ {m, i} = D G _ {m, i} - \widehat {\mathrm{DG}} _ {m, i}\tag{13}
$$

$$
E _ {m, i} ^ {\prime} = \sum_ {n = 1} ^ {N _ {C _ {m, i}}} \sum_ {k = 1} ^ {K} p _ {S _ {m, i, n} ^ {k}} t _ {m, i, n} ^ {k} + E _ {m, i}.\tag{14}
$$

For AAV $U _ { m , i } ,$ its possible backlog of data and energy consumption for air–space data transmission in a mission cycle is represented by

$$
\widehat {\mathrm{BD}} _ {m, i} = \widehat {\mathrm{DG}} _ {m, i} - \sum_ {t = 1} ^ {\frac {\mathcal {T} ^ {\prime}}{\tau}} R _ {m, i} (t \tau) \tau\tag{15}
$$

$$
\widehat {E} _ {m, i} = D \rho_ {m} P _ {m, i} \mathfrak {T} ^ {\prime}\tag{16}
$$

where $\mathcal { T } ^ { \prime }$ represents the actual time for $U _ { m , i }$ to collect data per mission cycle. The amount of data forwarded by $U _ { m , i }$ to the LEO satellite in a mission cycle is estimated by

$$
\mathrm{FD} _ {m, i} = \min \left(\sum_ {t = 1} ^ {\frac {\mathcal {F} ^ {\prime}}{\tau}} R _ {m, i} (t \tau) \tau , \widehat {\mathrm{DG}} _ {m, i}\right).\tag{17}
$$

To evaluate the fairness of data transmission from groups to the AAV and that from AAVs to the LEO satellite, while avoiding data congestion at any point and achieving fair and reasonable resource allocation, we use Jain’s fairness index, which can be calculated by

$$
\begin{array}{l} \mathcal {P} _ {m, i} = \frac {\left(\widehat {\mathrm{DG}} _ {m , i}\right) ^ {2}}{N _ {C _ {m , i}} \sum_ {n = 1} ^ {N _ {C _ {m , i}}} \left(\sum_ {k = 1} ^ {K} R _ {S _ {m , i , n} ^ {k}} t _ {m , i , n} ^ {k}\right) ^ {2}} \\ \mathcal {P} ^ {\prime} = \frac {\left(\sum_ {m = 1} ^ {M} \sum_ {i = 1} ^ {J _ {m}} \mathrm{FD} _ {m , i}\right) ^ {2}}{\mathcal {J} \sum_ {m = 1} ^ {M} \sum_ {i = 1} ^ {J _ {m}} \left(\mathrm{FD} _ {m , i}\right) ^ {2}} \end{array}\tag{18}
$$

(19)

where $\mathcal { P } _ { m , i }$ and $\mathcal { P } ^ { \prime }$ are the Jain’s fairness of AAV $U _ { m , i }$ <sub>i</sub> and LEO satellites, respectively. The objective of this article is mainly to ensure data collection timeliness as well as to minimize energy consumption and maximize spectrum utilization. To achieve this goal, we must minimize data backlog and resource waste at bottleneck points (e.g., sink nodes and AAVs) along uplink transmission paths, while maximizing the total data uploaded to LEO satellites. Therefore, we formulate the following global optimization problem (GP):

$$
\left\{ \begin{array}{l} \mathbb {G P}: \max _ {D, Q _ {\max} ^ {s}} \sum_ {m = 1} ^ {M} \sum_ {i = 1} ^ {I _ {m}} \left(\frac {\mathrm{FD} _ {m , i} - \widehat {\mathrm{BD}} _ {m , i} - B D _ {m , i}}{\beta (E _ {m , i} ^ {\prime} + \widehat {E} _ {m , i})}\right) \\ \text { s.t. } C 1 \sim C 1 7 \end{array} \right.\tag{20}
$$

where $\beta$ is the weight of energy consumption of the system environment, and ∂ and $\partial ^ { \prime }$ are conservative empirical values. Constraints C1–C17 will be introduced later in P1 and P2. In order to optimize resource allocation more reasonably, we further optimized the total number of sub-bands D between AAVs and LEO satellites and AAV energy harvesting panel capacity $Q _ { \mathrm { m a x } } ^ { s }$ in GP.

GP is difficult to solve because it is a mixed-integer nonlinear programming (MINLP) problem. Moreover, integrating the aforementioned issues into a singular optimization problem poses significant difficulty due to the dynamic alignment of resources and demands over time. Hence, we further consider two local optimization problems based on multihop characteristics of the system. The first local optimization problem is formulated by

$$
\left\{ \begin{array} { l } \mathbb { P } 1 : \operatorname* { m a x } \sum _ { m = 1 } ^ { M } \sum _ { i = 1 } ^ { J _ { m } } \Big ( \frac { \widehat { \mathrm{DG} } _ { m , i } - B D _ { m , i } } { \beta ^ { \prime } E _ { m , i } ^ { \prime } } \Big ) \\ \text {s.t.} C 1 : \sum _ { x = 1 } ^ { X } \binom { t _ { m , i , L _ { m , i , x } } + } { \frac { d _ { L _ { m , i , x - 1 } \cdot L _ { m , i , x } } } { v _ { f } } } + \frac { d _ { L _ { m , i , X } \cdot L _ { m , i , 0 } } } { v _ { f } } \leq \mathcal { T } \forall m , i \\ C 2 : \mathbf { q } _ { m , i } ( 0 ) = \mathbf { q } _ { m , i } \big ( \mathcal { T } ^ { \prime } \big ) \forall m , i \\ C 3 : p _ { S _ { m , i , n } ^ { k } , r ^ { k } } \geq 0 , p _ { S _ { m , i , n } ^ { k } } \geq 0 \forall m , i , n , r ^ { k } , k \\ C 4 : p _ { S _ { m , i , n } ^ { k } , r ^ { k } } \leq P _ { \operatorname* { m a x } } , p _ { S _ { m , i , n } ^ { k } } \leq P _ { \operatorname* { m a x } } \forall m , i , n , r ^ { k } , k \\ C 5 : ^ o p _ { S _ { m , i , n } ^ { k } , r ^ { k } } \leq \operatorname* { m i n } \left\{ \begin{array} { c } \widehat { B } _ { S _ { m , i , n } ^ { k } , r ^ { k } } ^ { t } + \widehat { H } _ { S _ { m , i , n } ^ { k } , r ^ { k } } ^ { t } \\ B _ { \operatorname* { m a x } } ^ { s } \end{array} \right\} \forall m , i , n , r ^ { k } , k \\ C 6 : t _ { m , i , n } ^ { k } p _ { S _ { m , i , n } ^ { k } } \leq \operatorname* { m i n } \left\{ \begin{array} { c } B ^ { t } S _ { m , i , n } ^ { k } + H ^ { t } S _ { m , i , n } ^ { k } \\ B _ { \operatorname* { m a x } } ^ { s } \end{array} \right\} \forall m , i , n , k \\ C 7 : B _ { S _ { m , i , n } ^ { k } , r ^ { k } } ^ { t } \leq B _ { \operatorname* { m a x } } ^ { s } , \widehat { B } _ { S _ { m , i , n } ^ { k } } ^ { t } \leq B _ { \operatorname* { m a x } } ^ { s } \forall m , i , n , r ^ { k } , k \\ C 8 : H _ { S _ { m , i , n } ^ { k } , r ^ { k } } ^ { t } \leq H _ { \operatorname* { m a x } } ^ { s } , \widehat { H } _ { S _ { m , i , n } ^ { k } } ^ { t } \leq H _ { \operatorname* { m a x } } ^ { s } \forall m , i , n , r ^ { k } , k \\ C 9 : E _ { m , i } \leq B _ { \operatorname* { m a x } } ^ { u } \forall m , i \\ C 1 0 : \mathcal { P } _ { m , i } > \partial \forall m , i \end{array} \right.\tag{21}
$$

where $\beta ^ { \prime }$ is the weight of punishing energy consumption of sink nodes, $P _ { \mathrm { m a x } }$ is the maximum achievable transmission power of sensor nodes and sink nodes, $B _ { \mathrm { m a x } } ^ { s }$ and $H _ { \mathrm { m a x } } ^ { s }$ are the upper limits of battery capacity and the harvested energy each mission cycle of sensor nodes and sink nodes, $\widehat { B } _ { S _ { m , i , n } ^ { k } , r ^ { k } } ^ { t }$ and $\widehat { H } _ { S _ { m , i , n } ^ { k } , r ^ { k } } ^ { t }$ are the remaining battery energy and the harvested energy each mission cycle of sensor node $r ^ { k }$ in subgroup $b _ { m , i , n } ^ { k } ,$ and $B _ { \mathrm { m a x } } ^ { u }$ is the maximum battery capacity of AAVs. Constraint C1 limits that all AAVs complete their mission cycle within time $\mathbb { T }$ to ensure system synchronization and avoid ineffective time waste. Constraint C2 specifies the initial and final locations for AAVs, which has practical significance in scenarios like periodic data collection [31]. Constraints C3 and C4 are the minimum and the maximum transmit power constraints on sensor node and sink node, respectively. Constraints C5 and C6 indicate that the energy usage of sensor nodes and sink nodes cannot exceed the current battery storage. Constraints C7 and C8 guarantees that the battery storage and the harvested energy cannot exceed the maximum limits. Constraint C9 indicates that the path selection of AAVs each mission cycle is limited by its maximum energy storage, where we assume that the AAV’s battery is full after each replacement at the battery replacement point. Constraint C10 ensures service fairness of AAVs.

The goal of P1 is to optimize data transmission in each mission cycle of ground–air scenario. Specifically, it aims to maximize data transmission from sensor nodes to AAVs while minimizing sink nodes’ data backlog and transmission energy consumption, and AAVs’ movement energy consumption. However, communication in the air–space scenario is also of concern in this article. It involves the transmission power control of AAVs and the sub-band allocation of each area under NOMA technology. To this end, the second local optimization problem is formulated by

$$
\left\{ \begin{array}{l} \mathbb {P} 2: \max \sum_ {m = 1} ^ {M} \sum_ {i = 1} ^ {J _ {m}} \Big (\frac {\mathrm{FD} _ {m , i} - \widehat {\mathrm{BD}} _ {m , i}}{\widehat {\beta E} _ {m , i}} \Big) \\ \text {s.t.} C 1 1: \sum_ {m = 1} ^ {M} \rho_ {m} \leq 1 \forall m \\ C 1 2: P _ {m, i} \geq 0 \forall m, i \\ C 1 3: P _ {m, i} \leq \widehat {P} _ {\max} \forall m, i \\ C 1 4: \tau D _ {m} P _ {m, i} \leq \min \big \{Q _ {m, i} ^ {t} + H _ {m, i} ^ {t}, Q _ {\max} ^ {s} \big \} \forall m, i \\ C 1 5: Q _ {m, i} ^ {t} \leq Q _ {\max} ^ {s} \\ C 1 6: H _ {m, i} ^ {t} \leq H _ {\max} ^ {U} \\ C 1 7: \mathcal {P} ^ {\prime} > \partial^ {\prime} \forall m, i \end{array} \right.\tag{22}
$$

where $\widehat { \beta }$ is the weight of energy consumption of $\mathbf { A A V s } , \widehat { P } _ { \operatorname* { m a x } }$ is the maximum achievable transmission power of AAVs, $Q _ { \mathrm { m a x } } ^ { s }$ and $H _ { \mathrm { m a x } } ^ { U }$ are the upper limits of AAV energy harvesting panel capacity and the harvested energy each time slot of AAVs, $Q _ { m , i } ^ { t }$ and $H _ { m , i } ^ { t }$ are the remaining energy and the harvested energy each time slot of AAV $U _ { m , i }$ . Constraint C11 ensures that the total allocated bandwidth in all the areas does not surpass the available bandwidth between AAVs and the LEO satellite. Constraints C12 and C13 are the minimum and the maximum transmit power constraints on AAVs, respectively. Constraint C14 indicates that the harvested energy usage of AAVs cannot exceed the current harvested energy storage. Constraints C15 and C16 guarantee that the harvested energy and the harvested energy storage cannot be infinite. Constraint C17 ensures service fairness of LEO satellites. P2 focuses on data transmission from AAVs to LEO satellites, aiming to maximize data transmission amount while minimizing AAVs data backlog and transmission energy consumption.

We use fraction form to represent the relevance of each optimization elements of GP, P1 and P2 to the optimization problems. The optimization elements in the numerator are positively correlated with the max formula and need to be maximized, while the denominators’ elements with negative correlation are minimized. So to analyze the relevance and feasibility among P1, P2, and GP, we need to analyze their numerators and denominators. By separately adding the numerators and denominators of P1 and P2, we get $\mathrm { F D } _ { m , i } +$ $\widehat { \mathrm { D G } } _ { m , i } - \widehat { \mathrm { B D } } _ { m , i } - B D _ { m , i }$ and $\beta ^ { \prime } E _ { \ m , i } ^ { \prime } + \widehat { \beta } \widehat { E } _ { m , i }$ , which contain all the elements in GP ’s numerator and denominator, showing consistent correlation. The only difference is that the former’s numerator includes an extra term, $\widehat { \mathrm { D G } } _ { m , i }$ , representing the data sent to AAVs. Thus, the intersection of P1 and P2 solutions, plus the allocation of the number of sub-bands and AAV energy harvesting panel capacity, forms a subset of the GP solution, indicating that our method for solving GP is theoretically feasible.

## V. DRL-BASED SOLUTIONS

According to the optimization objectives of this article, we need to maximize the amount of data transmission generated by sensor node while reducing resource investment as much as possible, but these two optimization directions are essentially conflicting. However, collaborative optimization is possible with limited and uneven sensor data backlog, where the most critical optimization parameter is AAVs’ path selection of P1 and sub-band allocation proportion of P2. Unfortunately, optimal solutions cannot be characterized by a single path selection or sub-band allocation but path selection for one entire mission cycle and sub-band allocation proportion for all areas, with optimization depending on dynamic changes in the system environment. Thus, the classical or advanced nonconvex optimization methods are challenging to apply. Other advanced resource allocation mechanisms in AAV-LEO networks, such as [32], are only applicable to the specific scenarios described in their papers, and are not applicable to the highly dynamic and unpredictable scenarios proposed by us.

We propose TLC to cluster sensor nodes, followed by processes like CDP, OBAD, DSB, and SRM, for the threehop network architecture optimization, to lay a foundation for designing a DRL-based method for solving the problem P1 and P2. Furthermore, due to the high sensitivity of optimization problems to data timeliness, classical or advanced combinatorial optimization methods struggle to meet delay requirements. These methods rely on hand-crafted heuristics, which can be inadequate for complex problems. DRL, by automatically learning heuristics through agent training, is well-suited for modeling P1 and P2, with a trained model that adapts to dynamic network environments with minimal time costs.

P1 can be solved independently, and the solution of P2 depends on the ground data collected by the AAV in the P1 solution. On the basis of the optimization of P1 and P2, GP just focus on refining the number of LEO Satellite sub-bands and AAV energy harvesting panel capacity. Thus, we first adopt DRL models to address P1 and P2, successively. Then, we combine their solutions to solve GP.

## A. Solution to Local Problem P1

We use the multiagent DRL model with distributed training and distributed execution framework to address P1. In each area’s satellite-Earth station, we assign an agent to each cluster to manage its data transmission decisions. Since each cluster is disjoint and a AAV serves only one cluster, we focus on just one cluster. In ground–air scenario, when a mission cycle begins or a AAV completes serving a group, the satellite-Earth station collects the states of the AAV and all sink nodes in the cluster corresponding to the AAV. Based on these states, the satellite-Earth station uses a DRL agent to make decisions and assigns the next action to the AAV and sink nodes.

During each mission cycle, the agent assigns actions to the AAV and sink nodes of the corresponding cluster. Once a AAV receives the agent’s instructions, it will fly to designated group to provide services accordingly. All the sink nodes in the group adjust their transmission power according to instructions. After executing each action, the agent receives a step reward indicating its contribution to the objective and the cluster system proceeds to the next state accordingly. Throughout the mission cycles, the agent continuously monitors environment changes, updating system states accordingly.

Given P1’s MINLP nature, it necessitates reformulation into a discrete-time Markov decision process (MDP), represented by the tuple (S, A, R). To achieve this, we delineate states, actions, and rewards within this tuple for each mission cycle. Since each cluster is independent in decision-making and has the same data transmission mode, we take cluster $C _ { m , i }$ as an example to analyze the MDP.

1) State Space: The state space of the cluster agent is

$$
\dot {\mathcal {S}} ^ {t} = \left[ \begin{array}{c} B _ {S _ {m, i, 1} ^ {1}} ^ {t}, \ldots , B _ {S _ {m, i, n} ^ {k}} ^ {t}, \ldots , B _ {S _ {m, i, N} ^ {K}} ^ {t}; \\ H _ {S _ {m, i, n} ^ {1}} ^ {t}, \ldots , H _ {S _ {m, i, n} ^ {k}} ^ {t}, \ldots , H _ {S _ {m, i, N} ^ {K}} ^ {t}; \\ q _ {m, i, 1} ^ {t}, \ldots , q _ {m, i, n} ^ {t}, \ldots , q _ {m, i, N} ^ {t}; \\ D G _ {b _ {m, i, 1} ^ {1}}, \ldots , D G _ {b _ {m, i, n} ^ {k}}, \ldots , D G _ {b _ {m, i, N} ^ {K}}; \\ \hbar_ {S _ {m, i, 1} ^ {1}}, \ldots , \hbar_ {S _ {m, i, n} ^ {k}}, \ldots , \hbar_ {S _ {m, i, N} ^ {K}}; B _ {m, i} ^ {t}; q _ {m, i} ^ {t} \end{array} \right].\tag{23}
$$

In this space, the agent gets sink node $S _ { m , i , n } ^ { k } \mathrm { { ^ { s } } }$ remaining energy $B _ { S _ { m . i . n } ^ { k } , r ^ { k } } ^ { t } , S _ { m , i , n } ^ { k } \mathrm { ~ \bar { ~ } s ~ }$ energy harvesting $H _ { S _ { m , i , n } ^ { k } } ^ { t }$ , coordinate $\boldsymbol { q } _ { m , i , n } ^ { t }$ of group $\vec { G _ { m , i , n } \mathrm { ' s } }$ centroid, ${ S _ { m , i , n } ^ { k } } ^ { \prime } \mathrm { s }$ transmission task amount $D G _ { b _ { m , i , n } ^ { k } }$ , AAV $U _ { m , i } { ' } \mathbf { s }$ remaining battery energy $B _ { m , i } ^ { t } ,$ $U _ { m , i } { ' } \mathbf { s }$ coordinate $q _ { m , i } ^ { t } ,$ and the coefficient of the sink-AAV channel $\begin{array} { r c l } { { \mathcal { k } _ { S _ { m , i , n } ^ { k } } } } & { { = } } & { { h _ { \ S _ { m , i , n } ^ { k } } g _ { S _ { m , i , n } ^ { k } , k } } } \end{array}$ , which is calculated by assuming that the AAV hovers over the group’s centroid. Based on the above information, the agent can select an action for the network.

2) Action Space: The action space determined by each cluster agent is

$$
\dot {\mathcal {A}} ^ {t} = \left[ L _ {m, i, n}; p _ {S _ {m, i, n} ^ {1}}, \ldots , p _ {S _ {m, i, n} ^ {k}}, \ldots , p _ {S _ {m, i, n} ^ {K}} \right].\tag{24}
$$

The action determined by the agent includes the scheduling serial number $L _ { m , i , n } ,$ where each group has a number, and the sink node power ${ { p } _ { { { S } _ { m , i , n } ^ { k } } } }$ in the group corresponding to number $L _ { m , i , n }$ . The transmission power of sink node $S _ { m , i , n } ^ { k }$ is regulated according to ${ { p } _ { { S } _ { m . i . n } ^ { k } } }$ . The action space determines the immediate reward by influencing action outcomes and feedback.

3) Immediate Reward: The immediate reward received by each cluster agent in time slot t is calculated as

$$
\dot {\mathcal {R}} ^ {t} = \frac {\widehat {\mathrm{DG}} _ {m , i} - B D _ {m , i}}{\beta^ {\prime} E _ {m , i} ^ {\prime}}.\tag{25}
$$

Although energy consumption is positively correlated with data transmission, this instant reward ensures energy use is minimized while maximizing data transmission.

## B. Solution to Local Problem P2

To avoid sub-band contention by AAVs and improve model training and decision-making efficiency, we use a single-agent DRL model to address P2. The agent is deployed on the LEO satellites, with all the satellites sharing its model parameters. During the model training, after a satellite completes its service, it passes its agent’s model parameters to the next satellite. In the execution phase, since the agent’s model parameters are no longer updated, the satellites stop passing parameters. Specifically, all the AAVs transmit their states to the agent on the current satellite at the beginning of each time slot, which processes and sends decisions back to each AAV. AAVs adjust transmission power accordingly and send data to the LEO satellite via allocated sub-bands. It is worth mentioning that due to the duration of a mission cycle being much longer than that of a time slot, AAVs execute multiple data transmission actions each time they execute data collection actions. The agent decisions in the ground–air scenario will affect the state in the air–space scenario. But when the length of each time slot is small enough, the state of AAVs can be assumed to be constant for the entire time slot. Like P1, P2 has the MINLP property, it can also be formulated as an MDP.

1) State Space: The sate space of the satellite agent is

$$
\ddot {\mathcal {S}} ^ {t} = \left[ \begin{array}{c} Y _ {1, 1} ^ {t}, \ldots , Y _ {m, i} ^ {t}, \ldots , Y _ {M, J _ {M}} ^ {t}; g _ {1, 1} ^ {t}, \ldots , g _ {m, i} ^ {t}, \ldots , g _ {M, J _ {M}} ^ {t} \\ Q _ {1, 1} ^ {t}, \ldots , Q _ {m, i} ^ {t}, \ldots , Q _ {M, J _ {M}} ^ {t}; H _ {1, 1} ^ {t}, \ldots , H _ {m, i} ^ {t}, \ldots , H _ {M, J _ {M}} ^ {t} \\ \widehat {\mathrm{DG}} _ {1, 2} ^ {t}, \ldots , \widehat {\mathrm{DG}} _ {m, i} ^ {t}, \ldots , \widehat {\mathrm{DG}} _ {M, J _ {M}} ^ {t} \end{array} \right].\tag{26}
$$

In this space, $m ,$ i denote the specific area m and the ith AAV in this area, respectively. In each time slot, integer $Y _ { m , i } ^ { t }$ indicates the area to which the AAV $U _ { m , i }$ belongs, $g _ { m , i } ^ { t }$ denotes the coefficient of the channel between AAV $U _ { m , i }$ and the closest LEO satellite, $Q _ { m , i } ^ { t }$ and $H _ { m , i } ^ { t }$ are the remaining harvested energy and the harvested energy of AAV $U _ { m , i } ,$ and $\widehat {  Ḋ \mathbf Ḋ \mathrm Ḋ \mathbf Ḋ G Ḍ Ḍ Ḍ } _ { m , i } ^ { t }$ is the transmission task amount of $U _ { m , i }$ . Based on the above environmental states, the agent can select an action for the network.

2) Action Space: The action space determined by each satellite agent is

$$
\ddot {\mathcal {A}} ^ {t} = \left[ \begin{array}{c} \rho_ {1}, \ldots , \rho_ {m}, \ldots , \rho_ {M}; \\ P _ {1, 1}, \ldots , P _ {m, i}, \ldots , P _ {M, J _ {M}} \end{array} \right].\tag{27}
$$

The action determined by the agent consists of the sub-band allocation proportion $\rho _ { m }$ of area m and the power control $P _ { m , i }$ of AAV $U _ { m , i }$ in each time slot. After the agent takes action, it can receive feedback of instant reward.

3) Immediate Reward: The immediate reward received by each satellite agent in time slot t is calculated as

$$
\ddot {\mathcal {R}} ^ {t} = \sum_ {m = 1} ^ {M} \sum_ {i = 1} ^ {J _ {m}} \left(\frac {\mathrm{FD} _ {m , i} ^ {t} - \widehat {\mathrm{BD}} _ {m , i} ^ {t}}{\widehat {\beta E} _ {m , i}}\right)\tag{28}
$$

where $\mathrm { F D } _ { m , i } ^ { t }$ is the amount of data forwarded by AAV $U _ { m , i }$ to the LEO satellite in time slot t, and $\widehat { \mathrm { B D } } _ { m , i } ^ { t }$ is the data backlog of AAV $U _ { m , i }$ in time slot t. This immediate reward is to ensure the timeliness of data transmission from AAVs to satellites by maximizing the amount of collected data, minimizing the data backlog in each time slot. In addition, it tries to reduce transmission energy consumption of AAVs as much as possible.

## C. ISS-PPO Solution to Local Problem P1 or P2

Due to the interwoven structure of the proposed threehop network, the optimization problem is highly complex, making it impossible for ordinary DRL algorithms to directly solve P1 and P2. Therefore, we improved the PPO algorithm by combining it with independent action components, selfattention mechanism, and strict hard Constraint to obtain the improved version of PPO algorithm (i.e., ISS-PPO). By using ISS-PPO, we can efficiently obtain solutions to P1 or P2. Due to the low coupling and scalability of the algorithm, it is also suitable for other similar problems.

1) Independent Action Components: Since there are multiple decisions in the above action space and each decision contains numerous actions, the combination of all the actions will form a multidiscrete action space. However, it is difficult for ordinary neural networks to deal with this kind of action space, so we introduce independent action components.

Independent action components break down complex action space A into independent, composable subaction spaces, which can be expressed as A $\Im { \mathcal { A } _ { 1 } } \times \cdots \mathcal { A } _ { x } \times \cdots \times \mathcal { A } _ { X }$ and $\mathcal { A } _ { x }$ is the xth independent subaction space. The agent’s strategy π can be express as a combination of independent substrategies π<sub>x</sub>

$$
\pi (a | s) = \prod_ {x = 1} ^ {X} \pi_ {x} (a _ {x} | s)\tag{29}
$$

where s is the current state and $a _ { x } \in \mathcal A _ { x }$ . The agent maximizes the total expected return E[R] by combining individual actions $a _ { x } .$ , which is expressed by

$$
\mathbb {E} \big [ \mathcal {R} \big ] = \mathbb {E} \Bigg [ \sum_ {t = 0} ^ {T} \sum_ {i = 0} ^ {I} \gamma^ {t} r \big (s ^ {t}, a _ {x} ^ {t} \big) \Bigg ]\tag{30}
$$

where $\gamma$ is the discount factor, $r ( s ^ { t } , a _ { x } ^ { t } )$ is the immediate reward obtained when selecting action $a _ { x } ^ { t }$ in state $s ^ { t } .$ This method offers three main advantages: 1) it reduces high dimensional action space to lower dimensions, which simplifies strategy learning; 2) provides an easily expandable and adaptable framework for various tasks and environments; and 3) makes the strategy modular for individual debugging and optimization. The main challenges are handling dependencies between actions and optimizing the combination strategy.

2) Self-Attention Mechanism: The large state space, varying dependencies between state sequences, and different impacts of states on actions make it difficult for the network model to capture global and long-sequence dependencies, reducing feature representation, generalization, and computational efficiency. These limitations hinder decision accuracy and adaptability. However, self-attention mechanism effectively addresses these issues.

Self-attention mechanism processes sequential data by assigning varying attention weights based on relationships within the sequence. It enhances DRL models by capturing global dependencies, dynamically weighting states, and feature representation. The key step of calculating attention score can be represented by

$$
\mathbf {A} = \operatorname{softmax} \left(\frac {\mathbf {Q K} ^ {T}}{\sqrt {d _ {k}}}\right)\tag{31}
$$

where A is attention weight matrix, $\mathbf { Q } = \mathbf { S } \mathbf { W } ^ { Q }$ is query matrix, $\mathbf { K } = \mathbf { S } \mathbf { W } ^ { K }$ is key matrix, S is input matrix, $\mathbf { W } ^ { Q } \in \dot { \mathbb { R } } ^ { d _ { \mathrm { m o d e l } } }$ <sub>l</sub>×d<sub>k</sub> and $\mathbf { W } ^ { K } \in \mathbb { R } ^ { d _ { \mathrm { m o d e l } } \times d _ { k } }$ are learnable weight matrices, d and $d _ { k }$ are the dimensions of the input features and query vector, and $\sqrt { d _ { k } }$ is scaling factor to prevent excessive dot product values. After the attention weight matrix A is obtained, it is weighted and summed with the input state’s feature representation to generate richer and more expressive features.

3) Strict-Hard Constraint: There are many constraints in our system, such as each AAV beam accessing only one sink node and the total bandwidth allocation proportion not exceeding 1. To prevent the neural network from violating these constraints, we must restrict its output. The two main methods are soft constraints and hard constraints. Soft constraints handle invalid actions by assigning a low or negative reward to discourage them, but they cannot fully prevent invalid actions. Hard constraints block invalid actions by masking them before the network outputs, ensuring they do not occur. However, hard constraints require prior knowledge of invalid actions and cannot block those determined only after output, making them unsuitable for our scenario.

Therefore, we propose a new constraint method, stricthard constraint, based on the serialization characteristic of the multidiscrete action space. First, we shuffle the logit sequences to ensure fairness, then set the logits for actions that break constraints to very low values and their gradients to zero. This prevents the softmax function from selecting these actions. Finally, we use the softmax function with the modified logits to determine the actions. It can be described by

$$
a _ {x} = \operatorname{softmax} \left(l _ {x, 1}, \dots , l _ {x, j}, \dots , l _ {x, J}\right)\tag{32}
$$

$$
l _ {x, j} = \left\{ \begin{array}{l l} l _ {x, j} , & \text { if   } I _ {x} \text {   equals   } 0 \\ o, & \text { otherwise } \end{array} \right.\tag{33}
$$

$$
I _ {x} = \left\| \left(I _ {1}, I _ {2}, \dots , I _ {f _ {x}}\right) \right\|\tag{34}
$$

where $\mathcal { \alpha } _ { x }$ denotes the xth dimensional decision, $l _ { x , j }$ denotes the logits value of the jth action of the xth dimensional decision, o is a large negative number $( \mathrm { e . g . , } \mathrm { ~ } \mathcal { O } = - 1 \times 1 0 ^ { 8 } ) , f _ { x }$ denotes the number of constraints related to the xth dimensional decision, $( I _ { 1 } , I _ { 2 } , \ldots , I _ { f _ { x } } )$ is a sequence indicating whether the xth dimension’s constraints are violated, where the 0 element indicates no violation, otherwise it is violated. By using stricthard constraint, we can implement constraints on any action’s dimension at any stage of neural network execution to mask invalid actions. The specific ISS-PPO algorithm is described in Algorithm 1, where $\mathcal { S } ^ { t } = \dot { \mathcal { S } } ^ { t } o \mathbf { r } \ddot { \mathcal { S } } ^ { t } , \mathcal { A } ^ { t } = \dot { \mathcal { A } } ^ { t } \mathrm { o r } \ddot { \mathcal { A } } ^ { t }$ , and $\mathcal { R } ^ { t } =$ <sub>R</sub>˙ <sup>t</sup><sub>or R</sub>¨ <sup>t</sup><sub>.</sub>

We now analyze the time complexity of implementing Algorithm 1. The time complexity of training the PPO at one step is $\begin{array} { r } { \mathcal { O } ( \sum _ { j = 2 } ^ { L _ { A } } N _ { A , j - 1 } \cdot \dot { N _ { A , j } } + \dot { \sum } _ { j = 2 } ^ { L _ { V } } { N _ { V , j - 1 } } \cdot \dot { N _ { V , j } } ) } \end{array}$ , where $L _ { A }$ and $N _ { A , j } , \ L _ { V }$ and $N _ { V , j }$ represent the number of fully connected layers and the number of neurons in the jth layer of actor network and critic network, respectively. Due to the time complexity of Self-Attention Mechanism and strict-hard constraint being $\mathcal { O } ( N _ { A , 1 } ^ { 2 } N _ { A , 2 } )$ and $\scriptstyle { \mathcal { O } } ( \sum _ { x = 1 } ^ { X } f _ { x } )$ , where X is the action dimension, the time complexity of training ISS-PPO at one step is $\begin{array} { r } { \mathcal { O } ( \sum _ { j = 2 } ^ { L _ { A } } N _ { A , j - 1 } \cdot N _ { A , j } + \sum _ { j = 2 } ^ { L _ { V } } N _ { V , j - 1 } \cdot N _ { V , j } + } \end{array}$ $\begin{array} { r } { N _ { A , 1 } ^ { 2 } N _ { A , 2 } + \sum _ { x = 1 } ^ { X } f _ { x } ) } \end{array}$ . Since in ground–air scenario, the agents corresponding to each cluster are trained independently and in parallel, we take the training duration of A single agent and get the time complexity of solving problem P1 as $\mathcal { O } ( E P S \times B _ { \mathrm { m a x } } ^ { u } \times$ $\begin{array} { r } { ( \sum _ { j = 2 } ^ { L _ { A } } N _ { A , j - 1 } \cdot N _ { A , j } + \sum _ { j = 2 } ^ { L _ { V } } N _ { V , j - 1 } \cdot N _ { V , j } + N _ { A , 1 } ^ { 2 } N _ { A , 2 } + \sum _ { x = 1 } ^ { X } f _ { x } ) ) } \end{array}$ where EPS is training rounds. The time complexity of solving problem P2 can be denote as $\begin{array} { r } { \mathcal { O } ( E P S \times T \times ( \sum _ { j = 2 } ^ { L _ { A } } N _ { A , j - 1 } } \end{array}$ $\begin{array} { r } { N _ { A , j } + \sum _ { j = 2 } ^ { L _ { V } } N _ { V , j - 1 } \cdot N _ { V , j } + N _ { A , 1 } ^ { 2 } N _ { A , 2 } + \sum _ { x = 1 } ^ { X } f _ { x } ) ) } \end{array}$ , where T is the number of time slot per round.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 1 ISS-PPO for P1 or P2
Run in any satellite-Earth station or LEO satellite Input: initial actor network parameters $\theta$, initial critic network parameters $\phi$, initial weight matrices $\mathbf{W}^Q$ and $\mathbf{W}^K$, model training iteration M, scaling factor $\sqrt{d_k}$ Output: value function $V_{\phi}$, policy function $\pi_{\theta}$
1: Decompose the action space into independent subspaces
2: for training iterations from 1 to M do
3: Clear the training batch buffer B
4: for each data collection step t do
5: Observe environment state $S^t$
6: Obtain query matrix $\mathbf{Q} = \mathbf{SW}^Q$ and key matrix $\mathbf{K} = \mathbf{SW}^K$
7: Use Q, K, and $\sqrt{d_k}$ to obtain attention weight matrix A via (31)
8: Obtain $\widehat{\mathcal{S}}^t$ by $S^t\mathbf{A}$
9: for Dimension of Action $x = 1,\ldots,X$ do
10: Mask invalid actions via (32), (33), (34)
11: Select action $a_x$ by $\pi_x(a_x|\widehat{\mathcal{S}}^t)$
12: end for
13: Combine actions $a_1,\ldots,a_x,\ldots,a_X$ into $\widehat{\mathcal{A}}^t$
14: Execute action $\widehat{\mathcal{A}}^t$ and obtain the reward $\mathcal{R}^t$
15: The environment transitions to the next state $S^{t+1}$
16: end for
17: Compute advantage estimate $\widehat{A}_t$ of PPO and add the experiences ($S^t, \widehat{\mathcal{A}}^t, \mathcal{R}^t, S^{t+1}$) to training batch buffer B
18: for each DRL training step $t'$ do
19: Recompute advantage estimate $\widehat{A}_t$
20: Split the training batch buffer B into K mini-batches
21: for $k = 1$ to K do
22: Compute the total ISS-PPO loss via (30)
23: Update the critic network, the actor network, and the weight matrices $\mathbf{W}^Q$ and $\mathbf{W}^K$ w.r.t the total ISS-PPO loss
24: end for
25: end for
26: end for
27: Return $V_{\phi}, \pi_{\theta}$
</div>

## D. Solution to Global Problem GP

To solve GP, we propose the DIA. This algorithm mainly aims to find the optimal number of sub-bands and AAV energy harvesting panel capacity based on the solutions to P1 and P2. The main purpose of lines 1–8 is to build the three-hop network and train the ISS-PPO model set to solve P1. The purpose of lines 9–17 is to optimize the number of sub-bands. By iteratively training another ISS-PPO model for P2, environmental feedback is obtained. Based on this, the number of sub-bands is optimized while achieving transmission efficiency requirements. The purpose of lines 18–28 is to optimize the AAV energy harvesting panel capacity, utilizing the idea of binary division to quickly find the most suitable AAV energy harvesting panel capacity under the current number of subbands.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 2 DIA for Resource Allocation
Run in any LEO satellite Input: data backlog threshold ∂, AAV battery capacity range threshold φ Output: the number of sub-bands D, AAV energy harvesting panel capacity  $\widehat{B}_{max}^{u}$ 

1: Collect ground sensor nodes' position information
2: Invoke TLC, CDP and OBAD to form the three-hop network
3: Allocate a AAV for each cluster and build the set U of AAVs
4: Find a LEO satellite that currently providing services and label its successor as the first LEO satellite in the same orbital plane
5: Build the set  $S_{L}$  of LEO satellites based on satellite motion patterns and allocate an ISS-PPO model  $M_{2}$  to them
6: Allocate an ISS-PPO model to each cluster to form model set C

7: Run Algorithm 1 to train model set C for solving local problem P1
8: Initialize D as a conservative empirical value and  $\widehat{B}_{max}^{u}$  a larger value
9: repeat
10: Run Algorithm 1 via using  $FD_{m,i}(\forall m, i)$  (generated by model set C) to train model  $M_{2}$  for solving local problem P2
11: Invoke model  $M_{2}$  to get  $BD = \sum_{m=1}^{M} \sum_{i=1}^{J_{m}} \widehat{BD}_{m,i}$  and  $|BD| = \sum_{m=1}^{M} \sum_{i=1}^{J_{m}} |\widehat{BD}_{m,i}|$ 

12: if  $|BD| \geq \partial$  and BD &lt; 0 then
13: Reduce the number of the sub-bands D with a preset step size
14: else if  $|BD| \geq \partial$  and BD &gt; 0 then
15: Increase the number of the sub-bands D with a preset step size
16: end if
17: until  $|BD| &lt; \partial$  or BD = 0
18: Set high =  $\widehat{B}_{max}^{u}$ , low = 0
19: while high - low ≥φ and BD ≠ 0 do
20:  $\widehat{B}_{max}^{u} = \frac{1}{2}(high + low)$ 
21: Run Algorithm 1 via using  $FD_{m,i}(\forall m, i)$  (generated by model set C) to train model  $M_{2}$  for solving local problem P2
22: Invoke model  $M_{2}$  to get  $BD = \sum_{m=1}^{M} \sum_{i=1}^{J_{m}} \widehat{BD}_{m,i}$  and  $|BD| = \sum_{m=1}^{M} \sum_{i=1}^{J_{m}} |\widehat{BD}_{m,i}|$ 
23: if  $|BD| \geq \partial$  and  $BD \neq 0$  then
24: low =  $\widehat{B}_{max}^{u}$ 
25: else if  $|BD| &lt; \partial$  and  $BD \neq 0$  then
26: high =  $\widehat{B}_{max}^{u}$ 
27: end if
28: end while
29: return D,  $\widehat{B}_{max}^{u}$
</div>

Based on the time complexities of solving problem P1 and P2, the time complexity of our DIA for GP can be expressed as $\begin{array} { r } { \mathcal { O } ( | D - D ^ { \mathrm { e x p } } | \times \log P ^ { \mathrm { m a x } } \times E P S \times T \times ( \sum _ { i = 2 } ^ { L _ { A } } N _ { A , j - 1 } \cdot } \end{array}$ $\begin{array} { r } { N _ { A , j } + \sum _ { j = 2 } ^ { L _ { V } } N _ { V , j - 1 } \cdot N _ { V , j } + N _ { A , 1 } ^ { 2 } N _ { A , 2 } + \sum _ { x = 1 } ^ { X } f _ { x } \ ' ) ) } \end{array}$ , where D is the optimal number of sub-bands, $D ^ { \mathrm { e x p } }$ is initial empirical value of sub-bands number, and $P ^ { \mathrm { m a x } }$ is initial large value of AAV energy harvesting panel capacity. Comparing the time complexity of our DIA with the BCD-based approach for IOP in [18], which is $O ( S S _ { 1 } ( ( M N + K ) ^ { 3 } + ( 3 M + \bar { K } ) ^ { 3 } ) \log ( \epsilon ^ { - 1 } ) +$ SS KLN), it can be observed that the latter grows faster with large-scale inputs and may be more challenging in practical applications, while the former’s time complexity depends more on the product of multiple variables, demonstrating greater flexibility and adaptability. However, due to the nonconvexity of MINLP and gradient descent optimization process, the GP solution we obtained is locally optimal, but it can meet most application needs with lower cost than pursuing global optimality (Algorithm 2).

TABLE I ENVIRONMENT PARAMETERS

<table><tr><td>Symbol</td><td>Parameters</td><td>Value</td></tr><tr><td> $R_s$ </td><td>Simulated ground region size</td><td>10 km×10 km</td></tr><tr><td> $A_s$ </td><td>Area radius range</td><td>1~2 km</td></tr><tr><td> $N_r$ </td><td>Number range of sensor nodes in each area</td><td>100~300</td></tr><tr><td> $\mathcal{T}$ </td><td>Transmission mission cycle length</td><td>10 min</td></tr><tr><td>M</td><td>Number of areas</td><td>6</td></tr><tr><td> $\mathbb{N}_0$ </td><td>Power spectral density of the AWGN</td><td>-174 dBm/Hz</td></tr><tr><td> $W_{RS}$ </td><td>Bandwidth between sensor nodes and sink nodes</td><td>1 MHz</td></tr><tr><td> $W_{SU}$ </td><td>Bandwidth between sink nodes and UAVs</td><td>5 MHz</td></tr><tr><td> $W_B$ </td><td>The sub-band bandwidth between UAVs and the LEO satellite</td><td>1 MHz</td></tr><tr><td> $\mathcal{H}$ </td><td>UAV&#x27;s altitude above ground</td><td>100 m</td></tr><tr><td> $K_s$ </td><td>Number of UAV&#x27;s concurrent services</td><td>4</td></tr><tr><td> $\eta_{LoS}$ </td><td>Excessive path loss coefficients in LoS links</td><td>-41.4dB</td></tr><tr><td> $\eta_{NLoS}$ </td><td>Excessive path loss coefficients in NLoS links</td><td>-60.4dB</td></tr><tr><td>a,b</td><td>Channel coefficients</td><td>9.61, 0.16</td></tr><tr><td> $p_h$ </td><td>UAV hovering engine power</td><td>4 w</td></tr><tr><td> $p_f$ </td><td>UAV flying engine power</td><td>2 w</td></tr><tr><td> $v_f$ </td><td>UAV flying speed</td><td>10 m/s</td></tr><tr><td> $P_{max}$ </td><td>The maximum transmission power of sensor nodes and sink nodes</td><td>1 w</td></tr><tr><td> $\mathcal{Y}$ </td><td>Imperfect SIC coefficient</td><td>0.2</td></tr><tr><td> $\mathcal{H}'$ </td><td>Altitude of LEO satellites</td><td>550 km</td></tr><tr><td> $v_l$ </td><td>Velocity of LEO satellites</td><td>7.59 km/s</td></tr><tr><td> $R_l$ </td><td>Radius of LEO satellite orbit</td><td>6921 km</td></tr><tr><td> $C_l$ </td><td>Circumference of LEO satellite orbit lane</td><td>43486 km</td></tr><tr><td> $D_l$ </td><td>Inter-satellite distance</td><td>1977 km</td></tr></table>

## VI. SIMULATION EXPERIMENTS

## A. Simulation Setups

The ground region we studied is set at 10 km × 10 km and contains 6 nonoverlapping areas due to geographical isolation, each with a radius between 1 and 2 km. Between 100 and 300 sensor nodes are randomly distributed within each area. Assume sensor and sink nodes harvest up to 80% of their maximum energy storage capacity per mission cycle, and AAVs harvest up to 80% of their maximum energy harvesting panel capacity per time slot. Thirty LEO satellites rotate to cover the region, providing seamless access. Other parameters are listed in Table I.

## B. Comparison Schemes

To further examine the effectiveness of our proposed algorithms and the influence of optimized factors on the optimization problem, we propose five performance comparison methods for P1 and P2, respectively.

## 1) Comparison Schemes of Local Problem P1:

a) Sequential path selection with power control: This is our proposed scheme, where the neural network decides the next group to be served by the AAV and the transmission powers of the corresponding sink nodes within that group. After each decision, the AAV serves one step.

b) Simultaneous path selection with power control: This method differs from sequential path selection with power control (SE-PSPC) in that the neural network decides which groups the AAV will serve and corresponding sink nodes powers in subsequent steps. One decision guides the AAV through multiple steps. Its action space is as follows:

$$
\widehat {\mathcal {A}} ^ {t} = \left[ \begin{array}{c} L _ {m, i, 1}, \ldots , L _ {m, i, c}, \ldots , L _ {m, i, C} \\ p _ {S _ {m, i, 1} ^ {1}}, \ldots , p _ {S _ {m, i, n} ^ {k}}, \ldots , p _ {S _ {m, i, N} ^ {K}} \end{array} \right].\tag{35}
$$

c) More data priority withfixed power: Without violating Jain’s Fairness constraints, the AAV selects the group with the highest data collection volume for service at each step, and sink nodes use fixed power.

d) Shorter distance priority with fixed power: The only difference from more data priority with fixed power (MDFP) is that this scheme selects the group closest to the AAV’s current location for service each step.

e) Random path selection with random power: The AAV randomly selects a group to serve at each step, and sink nodes use random power. This method serves as a baseline for system performance.

2) Comparison Schemes of Local Problem P2:

a) Nonorthogonal multiple access with power control: This is our proposed scheme, where the neural network determines the proportion of sub-bands in each area used to access the LEO satellite network and the AAVs’ transmission powers. The AAVs in the same area share sub-bands using NOMA.

b) Frequency division multiple access with power control: The neural network determines the proportion of sub-bands and power of each AAV, with the AAVs using frequency division multiple access (FDMA) on their own subbands.

c) Time division multiple access with power control: The scheme divides a time slot into some equal parts based on the number of AAVs, where each AAV occupies one part for data transmission and uses all the sub-bands during that period. The AAVs’ powers are determined by the neural network.

d) Frequency and time division multiple access with power control: The neural network determines the proportion of sub-bands in each area used to access the LEO satellite network and the AAVs’ transmission powers. The AAVs in different areas use FDMA, while the AAVs in the same area use TDMA.

e) Time division multiple access with fixed power (TDFP): The only difference from TDMA with power control (TDPC) is that the AAVs in this scheme use a fixed power. It is mainly used to verify the effectiveness of power control.

3) Comparison Schemes of Global Problem GP: Since our solution to GP relies on alternately invoking the solutions to P1 and P2, it is called SE-PSPC-NOPC. In addition, because of the advantages of our SE-PSPC over the comparison solutions to P1, the integrated comparison solutions to GP include the combinations of SE-PSPC with the comparison solutions to P2, which are called SE-PSPC-FDPC, SE-PSPC-TDPC, SE-PSPC-FTPC, and SE-PSPC-TDFP, respectively. Finally, in order to better quantify the performance of each scheme, we define two metrics, namely energy transfer efficiency (ETE) and spectrum transmission efficiency (STE). ETE is the ratio of data transmission volume to energy consumption per unit time, while STE is the ratio of data transmission volume to bandwidth per unit time.

![](images/0708b39f560b3047a35a2f2b1d0ac2df12e226f09dba86ef85fb24dd334d1397.jpg)  
(a)

![](images/6d8a2ae581fe4f9cfcdd967522b18a7acd1ea42b70d82c9f0dc9a172cdbf8d0e.jpg)  
(b)

![](images/b1a226efb3679a35dcd960f76ff84bf7d2bb876c917ee9c672771d5b70d4c439.jpg)

![](images/0a7ff76852d56123e16bce82a6029d8f3d1faa2fd34c3aed7f24f25e6c414c55.jpg)  
(d)

(c)  
![](images/c1117a021901bbbfdad754930a3644f665b7c217500e944d19740dc483c76760.jpg)  
(e)

![](images/3e13c7b14705e7f8d60d9361064bb885ee5da86f4e877cac7b9ed37b57e3aa0b.jpg)  
(f)  
Fig. 2. Performance comparison of different solutions to subproblem P1 under different AAV battery capacities. (a) Average data transmission amount of sink nodes per mission cycle. (b) Average data backlog of sink nodes per mission cycle. (c) Average energy consumption of sink nodes per mission cycle. (d) Average energy transmission efficiency from sink nodes to AAVs per mission cycle. (e) Average transmission delay of sink nodes per mission cycle. (f) Average Jain’s fairness of AAVs per mission cycle.

## C. Simulation Results

1) Performance Comparison of Different Solutions to Local Problem P1: From Fig. 2(a) and (b), SE-PSPC performs best, followed by simultaneous path selection with power control (SI-PSPC). MDFS and SDFS show similar performance, while RPRS performs the worst. As battery capacity increases, each scheme’s data transmission capability improves but slows down, with traditional schemes showing a more pronounced slowdown. This is because increased $B _ { \mathrm { m a x } } ^ { u }$ allows AAVs to provide more services per cycle, making transmission performance more reliant on the AAV’s service path decision, thus highlighting the advantages of SE-PSPC and SI-PSPC neural network decisions.

In addition, the transmission performance of the system is not only limited by the AAV’s battery capacity but also by the sink nodes’ battery capacity. Compared with other schemes, the two DRL-based schemes can reasonably control the power of sink nodes. When $B _ { \mathrm { m a x } } ^ { u }$ is small, AAV service frequency is relatively low, making the battery energy storage at sink nodes relatively abundant. As $B _ { \mathrm { m a x } } ^ { u }$ increases, the probability of each sink node being serviced gradually increases, making its battery storage more scarce. At this time, reasonable sink node power control will not set the power too low to prevent the current task from being transmitted, nor will it set the power too high, which will affect subsequent transmission tasks due to excessive use of energy. This is also why as $B _ { \mathrm { m a x } } ^ { u }$ increases, the difference in transmission performance between the two power decision schemes and the other three schemes gradually widens.

Next, we analyze Fig. 2(c)–(f). The transmission delay here refers to the slots required for data to be transmitted from the data arrival at the sink node to AAVs. Comparing SE-PSPC with SI-PSPC, the former has a higher ETE but lower Jain’s Fairness than the latter, due to the differences in their decisionmaking processes. SE-PSPC only provides services for one group’s sink nodes per decision and focuses more on the benefits obtained from current actions, so its data transmission is efficient. SI-PSPC decides on an action sequence each step, focusing on providing services to more groups’ sink nodes and maintaining the overall data transmission of the system, so the transmission opportunities of each sink node tend to be more evenly distributed. Among the three traditional schemes, the shorter distance priority with fixed power (SDFP) achieves the best Jain’s Fairness while exhibiting the highest sink nodes power consumption. This is attributed to the SDFP routing selection strategy, which enables more frequent transmission services, consequently increasing the overall energy consumption at the sink nodes.

Moreover, DRL-based schemes, which adjust transmission power at sink nodes, result in longer and more stable data transmission times. However, this causes AAVs to consume more power while serving fewer sink nodes, leading to slightly lower Jain’s Fairness compared to SDFP and random path selection with random power (RPRP). Despite this, DRL-based schemes achieve faster data transmission due to their efficient transmission. RPRP, with unstable power control, exhibits significant differences in data transmission volume at each sink node, resulting in lower Jain’s Fairness and larger transmission delay.

Further analyzing Fig. 2(d), we can find that DRL-based schemes outperform the other three traditional algorithms. When $B _ { \mathrm { m a x } } ^ { u }$ is very small, i.e., the AAVs’ battery capacities are more limited, the performance of all four algorithms (except RPRP) is relatively similar. This similarity arises because when AAVs in our approach serve very few sink nodes, they tend to serve the nearest or most data storage sink nodes, similar to the path selection in the comparison schemes. As $B _ { \mathrm { m a x } } ^ { u }$ increases, all five schemes’ ETE exhibit a downward trend. This is because, the number of transmissions services per mission cycle also increases with $B _ { \mathrm { m a x } } ^ { u }$ . However, due to limitations in subsequent sink nodes’ energy and data storage, the increased data transmitted by the served sink nodes is less than that of the previously served sink nodes, resulting in decreased ETE.

2) Performance Comparison of Different Solutions to Local Problem P2: In this part, we explore the performance of five schemes under different numbers of sub-bands. From Fig. 3(a) and (b), we can see that NOMA with power control (NOPC) performs the best, verifying that NOMA technology has higher sub-band utilization efficiency than other access schemes. The Frequency and TDMA with power control (FTPC) scheme performs better than the FDMA with power control (FDPC) scheme, indicating that in this communication scenario of regional cooperation, dividing sub-bands by region is more reasonable than directly assigning sub-bands to each AAV.

![](images/52c116892ef6f7cc6f10409d8a901e2d789d82c9e6c84c8a38684d55455a925b.jpg)  
(a)

![](images/7d55bc7b57dfcd3fafb4bf3207a8fbc15e95b9eb2ff498754dac526f6e31f62e.jpg)  
(b)

![](images/95a9a8ec5b0d5d660d9b281d888e00d3df48f1c20eab8f2ddcadbe766882adde.jpg)  
(c)

![](images/cdb4d706d1af069c1dff1843db73eca791f55013f2b3620c35f2a90dcebde154.jpg)

![](images/ac9478b8f42202ae748a473a2c36dcec416cbbc85d00b12c4db2614a97e7a2a2.jpg)  
(e)

(d)  
![](images/4669353766e39dd1e04118066d556290ef7d38340414c7b6f7476c9096f7af8d.jpg)  
(f)

![](images/a7798ccf17d029378ec2433a816b816b63b9fe997b2603a43a65c848178de69c.jpg)  
(g)  
Fig. 3. Performance comparison of different solutions to subproblem P2 under different numbers of sub-bands. (a) Average data transmission amount of AAVs per time slot. (b) Average data backlog of AAVs per time slot. (c) Average energy consumption of AAVs per time slot. (d) Average energy transmission efficiency from AAVs to LEO satellites per time slot. (e) Average STE from AAVs to LEO satellites per time slot. (f) Average transmission delay of AAVs per time slot. (g) Average Jain’s Fairness of AAVs per time slot.

The comparison between TDPC and TDMA with fixed power (TDFP) verifies the effectiveness of transmission power control.

Fig. 3(c) and (d) shows that when the number of subbands is small, NOPC exhibits significantly higher AAVs energy consumption and lower ETE than other schemes. This is because, in relatively scarce bandwidth resources, NOPC requires greater power to meet transmission needs. Based on the principle of sharing sub-bands in NOMA technology, each AAV needs to allocate power among multiple sub-bands for data transmission, making its energy consumption much higher than other schemes. However, both NOPC and FTPC, which excel in transmission capacity, show an upward ETE trend as the sub-band number increases. With increased bandwidth, they reduce transmission power while maintaining data transmission efficiency, resulting in minimal energy fluctuations as sub-bands grow. TDPF achieves the highest ETE by timesharing all the sub-bands, reducing transmission power and sub-band occupancy time. Conversely, TDRF’s inability to control power leads to the lowest ETE.

Next, we analyze Fig. 3(e)–(g). The transmission delay here refers to the time slots needed from data transmission to AAVs to satellite reception. From this, we see that NOPC performs best. Notably, the STE of each scheme decreases as the number of sub-bands increases. This is because, with a constant transmission task volume, sufficient sub-bands and limited AAV energy storage result in less power evenly distributed to each sub-band, and the utilization efficiency of bandwidth also decreases accordingly. In addition, NOPC and FTPC have a more obvious decrease in STE to improve ETE. Fig. 3(g) shows that except for NOPC, all the schemes’ Jain’s Fairness declines. This is because as the number of sub-bands increases, the difference in sub-band allocation between AAVs also increases, and factors, such as uneven data collection and energy storage of AAVs make the difference in transmitted data more significant. However, NOPC is attributed to its ability for AAVs to share sub-bands, resulting in a more balanced utilization of sub-bands by each AAV. It allows for more flexible adjustment of power to maximize system data transmission, and as bandwidth increases, the data transmission of each AAV tends to be balanced, thereby improving Jain’s Fairness.

3) Resource Allocation Comparison of Different Integrated Solutions to Global Problem GP: We divided the loads of data collection tasks into seven levels (A–G, from low to high) to compare the required resource quantity of five integrated schemes under varying loads. For simplicity without loss of generality, we ensured a consistent decrease in the total data transmitted from sink nodes to AAVs from level G to level A in each mission cycle. The load at level G is based on the transmission capacity of sink nodes to AAVs under the most ideal ground communication conditions and maximum transmission power. We assess the number of subbands and AAV energy harvesting panel capacity at different load levels when the average absolute values of AAVs data backlog percentages are below 50%, 30%, and 10% of the total data received in each time slot, as shown in Fig. 4.

First, as the load increases, the demand for sub-band and AAV energy harvesting panel capacity in each scheme also correspondingly increases, which is in line with reality. SE-PSPC-NOPC requires the fewest sub-bands since AAVs share sub-bands, but it demands the highest AAV energy harvesting panel capacity due to energy consumption for data transmission in each shared sub-band. Comparatively, SE-PSPC-NOPC and SE-PSPC-FTPC schemes need more AAV energy harvesting panel capacity for better transmission with fewer sub-bands but rely less on AAV energy harvesting panel capacity with more sub-bands. Thus, as the load level or AAV data backlog percentage decreases, the difference in AAV energy harvesting panel capacity required by SE-PSPC-NOPC and SE-PSPC-FTPC compared to the other three schemes diminishes, in which SE-PSPC-FTPC is sometimes less than SE-PSPC-TDPC and SE-PSPC-TDFP. In general, the other three schemes are less flexible in adjusting resource requirements across different scenarios.

Furthermore, it can be observed that under different data backlog percentages of AAVs, the number of sub-bands required for each scheme increases exponentially with the decrease of backlog ratio at the same load level. This is because, with a constant load, data transmission capacity is not proportional to the number of sub-bands. Due to the limitation of sub-band allocation scheme, sufficient bandwidth resources are needed to ensure that the data backlog of each AAV is sufficiently small in order to reduce the overall data backlog ratio of the system. However, the increase in bandwidth demand for the SE-PSPC-NOPC scheme is much smaller than that for other schemes as the backlog proportion decreases, highlighting its superiority in sub-band allocation. From the above analysis, we can infer that energy capacity determines the lower limit of the system transmission capacity, while bandwidth resources determine its upper limit.

![](images/764149130e53d176c5b09018690e70800da18158fc1e7669754c44e1d80389d6.jpg)  
(a)

![](images/232e6861fdce5c638e30518c5543d6845c6d88d8717ebff2b79c98a77a6d20a3.jpg)  
(b)

![](images/2a46c925f6be00c7348a213281b081bc24b1e942d2702e8477f506497f668231.jpg)  
(c)

![](images/aed5b478ca671ddb55525fdf4bdf3486d938879d1e767f317d95658e5cdd9e7c.jpg)

![](images/0c7d9fd3af9e55ca9b38dff8694bf095bab802809ad8237e99bd26b4eca741aa.jpg)  
(e)

(d)  
![](images/0a5b6fb1f7aa3b60df7062a4aaded139b0dd349e51bb6fb26760817113225659.jpg)  
(f)  
Fig. 4. Required resources of different integrated schemes. (a) Number of sub-bands required when AAVs’ data backlog is below 50%. (b) AAV energy harvesting panel capacity required when AAVs’ data backlog is below 50%. (c) Number of sub-bands required when AAVs’ data backlog is below 30%. (d) AAV energy harvesting panel capacity required when AAVs’ data backlog is below 30%. (e) AAV energy harvesting panel capacity required when AAVs’ data backlog is below 30%. (f) Number of sub-bands required when AAVs’ data backlog is below 10%. (g) AAV energy harvesting panel capacity required when AAVs’ data backlog is below 10%.

## VII. CONCLUSION

In this article, we have investigated the problem of largescale, multiregional data collection and transmission in remote areas that lack infrastructure support. In order to realize ground–air–space transmission, a cost-effective three-hop network architecture is required, which can be built by using our proposed TLC, CDP, OBAD, DSB, and SRM methods. In order to improve the energy and bandwidth utilization efficiency of the system while ensuring the timeliness of ubiquitous data collection, we have formulated a global optimization problem, which is very difficult to solve. Thus, we have also formulated the two local problems that are less complex. That is, the joint sink nodes’ power control and AAV path selection, and the joint AAVs’ power control and bandwidth allocation. Then, we have proposed the ISS-PPObased methods to solve the above local problems. Finally, we have proposed the DIA to solve the global problem based on the solutions to the above local problems. Extensive simulation results have shown the effectiveness and superiority of the proposed scheme when compared with other benchmark schemes.

## REFERENCES

[1] W. Saad, M. Bennis, and M. Chen, “A vision of 6G wireless systems: Applications, trends, technologies, and open research problems,” IEEE Netw., vol. 34, no. 3, pp. 134–142, May/Jun. 2020.

[2] B. Qian, H. Zhou, T. Ma, K. Yu, Q. Yu, and X. Shen, “Multi-operator spectrum sharing for massive IoT coexisting in 5G/B5G wireless networks,” IEEE J. Sel. Area. Comm., vol. 39, no. 3, pp. 881–895, Mar. 2021.

[3] F. Yang, J. B. Wang, M. Cheng, J. Y. Wang, M. Lin, and J. Cheng, “A partially dynamic subarrays structure for wideband mmwave MIMO systems,” IEEE Trans. Commun., vol. 68, no. 12, pp. 7578–7592, Dec. 2020.

[4] H. Bilal, M. S. Obaidat, M. Shamrooz Aslam, J. Zhang, B. Yin, and K. Mahmood, “Online fault diagnosis of industrial robot using IoRT and hybrid deep learning techniques: An experimental approach,” IEEE Internet Things J., vol. 11, no. 19, pp. 31422–31437, Oct. 2024, doi: 10.1109/JIOT.2024.3418352.

[5] B. Jiang, Y. Yan, L. You, J. Wang, W. Wang, and X. Gao, “Robust secure transmission for satellite communications,” IEEE Trans. Aerosp. Electron. Syst., vol. 59, no. 2, pp. 1598–1612, Apr. 2023, doi: 10.1109/TAES.2022.3203027.

[6] Z. Jia, M. Sheng, J. Li, D. Niyato, and Z. Han, “LEO-satellite-assisted UAV: Joint trajectory and data collection for Internet of Remote Things in 6G aerial access networks,” IEEE Internet Things J., vol. 8, no. 12, pp. 9814–9826, Jun. 2021.

[7] S.-Y. Lien, K.-C. Chen, and Y. Lin, “Toward ubiquitous massive accesses in 3GPP machine-to-machine communications,” IEEE Commun. Mag., vol. 49, no. 4, pp. 66–74, Apr. 2011.

[8] Y. T. Liu, J. J. Yan, and X. H. Zhao, “Deep-reinforcement-learning-based optimal transmission policies for opportunistic UAV-aided wireless sensor network,” IEEE Internet Things J., vol. 9, no. 15, pp. 13823–13836, Aug. 2022.

[9] A. V. Savkin, C. Huang, and W. Ni, “Joint multi-UAV path planning and LoS communication for mobile-edge computing in IoT networks with RISs,” IEEE Internet Things J., vol. 10, no. 3, pp. 2720–2727, Feb. 2023, doi: 10.1109/JIOT.2022.3215255.

[10] J. Hu, Y. Jin, J. Shi, X. Liu, Z. Dai, and Z. Li, “Reliability analysis of stochastic geometry-based multi-UAV-aided LEO-Satcom under OTFS,” in Proc. Int. Symp. Wireless Commun. Syst. (ISWCS), Hangzhou, China, 2022, pp. 1–6, doi: 10.1109/ISWCS56560.2022.9940412.

[11] X. Li, G. Duan, S. Yan, Z. Zhao, J. Shi, and Z. Li, “Optimizing UAV jammer for covert communication of LEO satellite system,” in Proc. 10th Int. Conf. Inf. Syst. Comput. Technol. (ISCTech), Guilin, China, 2022, pp. 156–161, doi: 10.1109/ISCTech58360.2022.00032.

[12] K. Jaiswal, A. Dahiya, S. Saxena, V. Singh, A. Singh, and A. Kushwaha, “A novel computation offloading under 6G LEO satellite-UAV-based IoT,” in Proc. 3rd Int. Conf. Comput., Autom. Knowl. Manag. (ICCAKM), Dubai, UAE, 2022, pp. 1–6, doi: 10.1109/ICCAKM54721.2022.9990352.

[13] X. Lin, A. Liu, C. Han, X. Liang, K. Pan, and Z. Gao, “LEO satellite and UAVs assisted mobile edge computing for tactical Ad-Hoc network: A game theory approach,” IEEE Internet Things J., vol. 10, no. 23, pp. 20560–20573, Dec. 2023.

[14] D. S. Lakew, A.-T. Tran, N.-N. Dao, and S. Cho, “Intelligent self-optimization for task offloading in LEO-MEC-assisted energyharvesting-UAV systems,” IEEE Trans. Netw. Sci. Eng., vol. 11, no. 6, pp. 5135–5148, Nov./Dec. 2024, doi: 10.1109/TNSE.2023.3349321.

[15] X. Meng, N. Zhang, M. Jian, M. Kadoch, and D. Yang, “Channel modeling and estimation for reconfigurable-intelligent-surface-based 6G SAGIN IoT,” IEEE Internet Things J., vol. 10, no. 11, pp. 9273–9282, Jun. 2023, doi: 10.1109/JIOT.2022.3224847.

[16] J. Park, J. Youn, S. Ahn, S. Kim, and S. Cho, “A network selection scheme to meet heterogeneous QoS for massive MTC in SAGIN,” in Proc. 14th Int. Conf. Inf. Commun. Technol. Converg. (ICTC), Jeju Island, South Korea, 2023, pp. 295–298, doi: 10.1109/ICTC58733.2023.10393375.

[17] R. P. Marinho, L. F. M. Vieira, M. A. M. Vieira, and A. A. F. Loureiro, “SAGIN-CAIN: A 3D routing protocol for post-disaster SAGIN 6G network,” in Proc. 20th Int. Conf. Distrib. Comput. Smart Syst. Internet Things (DCOSS-IoT), Abu Dhabi, UAE, 2024, pp. 685–692, doi: 10.1109/DCOSS-IoT61029.2024.00106.

[18] T. Ma et al., “UAV-LEO integrated backbone: A ubiquitous data collection approach for B5G Internet of Remote Things networks,” IEEE J. Sel. Area. Comm., vol. 39, no. 11, pp. 3491–3505, Nov. 2021.

[19] J.-H. Lee, J. Park, M. Bennis, and Y.-C. Ko, “Integrating LEO satellites and multi-UAV reinforcement learning for hybrid FSO/RF non-terrestrial networks,” IEEE Trans. Veh. Technol., vol. 72, no. 3, pp. 3647–3662, Mar. 2023.

[20] Y. Prathyusha and T.-L. Sheu, “A data collection scheme for IoT using NOMA techniques in UAV-LEO 6G networks,” in Proc. 2nd Int. Conf. 6G Netw. (6GNet), Paris, France, 2023, pp. 1–4, doi: 10.1109/6GNet58894.2023.10317736.

[21] E. M. Mohamed, M. A. Alnakhli, and M. M. Fouda, “Joint UAV trajectory planning and LEO-Sat selection in SAGIN,” IEEE Open J. Commun. Soc., vol. 5, pp. 1624–1638, 2024.

[22] S. Zhang, T. Cai, D. Wu, D. Schupke, N. Ansari, and C. Cavdar, “IoRT data collection with LEO satellite-assisted and cache-enabled UAV: A deep reinforcement learning approach,” IEEE Trans. Veh. Technol., vol. 73, no. 4, pp. 5872–5884, Apr. 2024.

[23] J. Tao, Z. Na, B. Lin, and N. Zhang, “A joint minimum hop and earliest arrival routing algorithm for LEO satellite networks,” IEEE Trans. Veh. Technol., vol. 72, no. 12, pp. 16382–16394, Dec. 2023, doi: 10.1109/TVT.2023.3289225.

[24] Y. Yang et al., “Joint delay and throughput network resource orchestration in SAGIN based on SDN,” in Proc. 9th Int. Conf. Comput. Commun. (ICCC), Chengdu, China, 2023, pp. 232–236, doi: 10.1109/ICCC59590.2023.10507699.

[25] X. Wang, N. Deng, and H. Wei, “Coverage and rate analysis of LEO satellite-to-airplane communication networks in terahertz band,” IEEE Trans. Wireless Commun., vol. 22, no. 12, pp. 9076–9090, Dec. 2023, doi: 10.1109/TWC.2023.3268097.

[26] N. Jin, J. Gui, and X. Zhou, “Equalizing service probability in UAVassisted wireless powered mmWave networks for post-disaster rescue,” Comput. Netw., vol. 225, Apr. 2023, Art. no. 109644.

[27] N. Jin, J. Gui, and X. Deng, “Performance optimization in UAV-assisted wireless powered mmWave networks for emergency communications,” Wireless Commun. Mobile Comput., vol. 2021, Jun. 2021, Art. no. 9936837.

[28] J. Wildman, P. H. J. Nardelli, M. Latva-aho, and S. Weber, “On the joint impact of beamwidth and orientation error on throughput in directional wireless poisson networks,” IEEE Trans. Wireless Commun., vol. 13, no. 12, pp. 7072–7085, Dec. 2014.

[29] B. Selim, M. S. Alam, G. Kaddoum, and B. L. Agba, “Effect of impulsive noise on uplink NOMA systems,” IEEE Trans. Veh. Technol., vol. 69, no. 3, pp. 3454–3458, Mar. 2020.

[30] M. Zeng, W. Hao, O. A. Dobre, Z. Ding, and H. V. Poor, “Power minimization for multi-cell uplink NOMA with imperfect SIC,” IEEE Wireless Commun. Lett., vol. 9, no. 12, pp. 2030–2034, Dec. 2020.

[31] J. Zhang, Y. Zeng, and R. Zhang, “UAV-enabled radio access network: Multi-mode communication and trajectory design,” IEEE Trans. Signal Process., vol. 66, no. 20, pp. 5269–5284, Oct. 2018.

[32] C. Singhal and S. De, Eds., Resource Allocation in Next-Generation Broadband Wireless Access Networks. Hershey, PA, USA: IGI Global, Feb. 2017.

![](images/acbdaefa894ee7375e635ba594c38d2cd75b7b23cba703e75ef7d6d7ac724c46.jpg)

Hanjian Liu is currently pursuing the master’s degree with the School of Computer Science and Engineering, Central South University, Changsha, China.

His research interests include Internet of Things, mobile edge computing, resource allocation, and performance optimization.

![](images/41f715e40264e55eeacfe8833fdeebd0585975f9395240f03ca1f395cc510626.jpg)

Jinsong Gui (Member, IEEE) received the B.E. degree from the University of Shanghai for Science and Technology, Shanghai, China, in 1992, and the M.S. and Ph.D. degrees from Central South University, Changsha, China, in 2004 and 2008, respectively.

He is currently a Professor with the School of Computer Science and Engineering, Central South University. He published over 60 international journal papers and over 10 international conference papers. His research interests cover the general area of distributed systems, as well as related fields, such as wireless network topology control, cloud and green computing, and network trust and security.

Prof. Gui is a member of China Computer Federation.
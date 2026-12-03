# Demand-Aware Beam Hopping and Power Allocation for Load Balancing in Digital Twin Empowered LEO Satellite Networks

Ruili Zhao , Student Member, IEEE, Jun Cai , Senior Member, IEEE, Jiangtao Luo , Senior Member, IEEE, Junpeng Gao, Student Member, IEEE, and Yongyi Ran , Member, IEEE

Abstract— Low-Earth orbit (LEO) satellites utilizing beam hopping (BH) technology offer extensive coverage, low latency, high bandwidth, and significant flexibility. However, the uneven geographical distribution and temporal variability of ground traffic demands, combined with the high mobility of LEO satellites, present significant challenges for efficient beam resource utilization. Traditional BH methods based on GEO satellites fail to address issues such as satellite interference, overlapping coverage, and mobility. This paper explores a Digital Twin (DT)- based collaborative resource allocation network for multiple LEO satellites with overlapping coverage areas. A two-tier optimization problem, focusing on load balancing and cell service fairness, is proposed to maximize throughput and minimize inter-cell service delay. The DT layer optimizes the allocation of overlapping coverage cells by designing BH patterns for each satellite, while the LEO layer optimizes power allocation for each selected service cell. At the DT layer, an Actor-Critic network is deployed on each agent, with a global critic network in the cloud center. The A3C algorithm is employed to optimize the DT layer. Concurrently, the LEO layer optimization is performed using a Multi-Agent Reinforcement Learning algorithm, where each beam functions as an independent agent. The simulation results show that this method reduces satellite load disparity by about 72.5% and decreases the average delay to 12ms. Additionally, our approach outperforms other benchmarks in terms of throughput, ensuring a better alignment between offered and requested data.

Index Terms— Multi-satellite beam hopping, digital twin, power allocation, load balancing, LEO satellite communications.

## I. INTRODUCTION

OW Earth Orbit (LEO) satellite communication systems, due to their wide coverage, low latency, high transmission capacity, and flexible resource scheduling [1], [2], [3], [4], [5]. To provide broadband transmission and seamless coverage, LEO constellations must ensure multiple coverage, where some areas are served by multiple satellites. However, the uneven geographic distribution of ground users and the high mobility of LEO satellites lead to temporal and spatial variability in traffic demands within a satellite’s coverage area. Beam Hopping (BH) technology, based on time slicing, achieves the traditional multi-beam coverage with fewer beams. This makes LEO satellites equipped with BH antennas highly flexible, which is crucial for addressing the varying demands across different regions [6]. Nonetheless, if beams are powered uniformly, the transmission capacity will still fall short of meeting the uneven traffic demands across different beams [7], [8]. Additionally, onboard power in LEO satellites is extremely limited [9], making the intelligent and real-time joint BH and power allocation (PA) a critical research focus in LEO satellite communication systems.

Nevertheless, there are still some critical issues which are closely related to practical implementations and have not been well addressed in effectively scheduling beams and power resources in LEO satellite constellations [7], [8]. First, the constantly changing topology of LEO satellite networks leads to fluctuations in inter-beam interference and satelliteto-ground link conditions, demanding adaptive rather than static resource management [10], [11]. Second, managing resource scheduling is key to reducing beam interference, both within and between satellites. Third, joint optimization of beam and power resources increases the state-action space. This expansion intensifies the dimensionality challenge and creates a hybrid action space with both discrete and continuous variables. Additionally, this joint optimization creates a discrete-continuous hybrid action space, where BH is discrete, and PA is continuous [12]. Approximating continuous actions using finite discrete sets diminishes the natural structure of continuous actions, while relaxing discrete actions into continuous sets significantly complicates the action space. Finally, scheduling beams and power resources must not be viewed as a simple single-objective optimization, but should concurrently consider multiple performance metrics, such as network throughput, latency, and fairness.

In reviewing the literature, it is evident that most studies concentrated on flexible radio resource allocation with a fixed beam direction, applicable to either a single satellite [7], [13], [14] or multiple satellites [15], [16], [17], [18]. Some studies (e.g., [19]) primarily utilize BH technology to address the uneven geographical distribution of users. However, these studies overlook the importance of adaptive beam resource allocation, opting instead for a static allocation strategy, such as equal distribution across beams. Although certain works [20], [21], [22] are dedicated to joint optimization of PA and beam direction, they are limited to single-satellite scenarios.

In summary, existing research cannot be directly applied to multi-beam, multi-LEO satellite networks to address the aforementioned key issues. Furthermore, addressing all of these issues simultaneously presents new challenges for the dynamic resource management in LEO satellite networks due to the following aspects.

a. Inter-beam interference is unavoidable when multi-beam LEO satellites transmit downlink data through BH. This interference includes both intra-satellite and intersatellite interference, leading to a strong interdependence between resource allocation decisions across satellites. Therefore, to fully exploit the spectrum reuse benefits in multi-beam LEO satellite communications, fostering cooperation among satellites is crucial to mitigate interference and enhance system capacity. However, the limited computational capacity and energy resources of satellites significantly increase the difficulty of satellite cooperation.

b. The resource allocation decisions (including BH and PA) should be jointly optimized to maximize overall network performance. Since BH and PA are closely intertwined, their joint optimization is typically NP-hard, making it difficult to achieve an optimal solution within polynomial time.

c. With the constant movement of LEO satellites, the connections between satellites and ground terminals frequently change. Consequently, resource allocation decisions must be adaptable to this dynamic environment, further increasing the complexity of resource management.

To address these complex challenges, we note that Digital Twin (DT) technology provides an opportunity to represent the real world in a virtualized manner and has emerged as a promising tool for guiding resource deployment and scheduling in the real world [23], [24], [25], [26]. As an effective method for bridging the gap between physical entities and the digital realm, DT has garnered significant attention from both industry and academia [27]. In industries such as manufacturing, power grids, and transportation management, DT has proven its ability to enhance operational efficiency and reduce resource waste through precise system modeling and predictive capabilities [28]. In satellite networks, integrated architectures combining DT with satellite communication systems have been introduced to address key challenges such as data freshness, computing power, reliable connectivity, interoperability, and data security, ultimately enhancing resource allocation efficiency [29], [30]. These studies emphasize the versatility and transformative potential of DT in optimizing resource management, particularly in satellite networks, where it enables real-time monitoring, dynamic resource adjustments, and predictive system optimization. These studies emphasize the versatility and transformative potential of DT in optimizing resource management across different network types.

In multi-LEO satellite communication systems, introducing DT can provide a global perspective for LEO satellite systems. By virtually replicating and monitoring the status and resource dynamics of physical satellite networks, DT can fully capture the real-time status changes of satellites, ground users, and the environment [31]. This global perspective can support the overall optimization of BH and PA, not only helping to coordinate resource allocation for multiple satellites, but also effectively dealing with interference management and load balancing issues between satellites.

Motivated by these considerations, we design a DTempowered multi-beam, multi-satellite cooperative service network and formulate a resource management problem for the downlink scenario that integrates both BH and PA. Our objective is to enhance the fairness of cell service while simultaneously improving throughput. To address this esource management problem, we decompose the original problem into two sub-problems: demand prediction-based BH at the DT layer and beam PA at the LEO satellite layer. We propose two advanced reinforcement learning algorithms to solve these sub-problems. The key contributions of this paper are summarized as follows:

• We propose a DT-empowered resource allocation framework for LEO satellite networks, addressing the joint BH and PA problem in a dynamic multi-beam, multisatellite downlink scenario. The objective is to maximize throughput while ensuring fairness across cells. Given the mixed-integer, non-convex nature of the optimization problem, we decompose it into two simpler sub-problems: a DT layer multi-LEO satellite cooperative BH problem focused on load balancing, and a multi-beam power resource allocation problem at the LEO layer.

• For optimization at the DT layer, the cloud predicts future time slot requirements based on historical demand data, considering the overlapping coverage of LEO satellite systems to design a BH scheme that balances communication demands among satellites. We employ the A3C algorithm, deploying an actor-critic network on each satellite and a global critic network in the cloud to improve training efficiency and stability.

• To optimize resource allocation at the LEO layer, each satellite beam is modeled as an agent, and an on-demand beam PA problem is established. The Multi-Agent Deep Deterministic Policy Gradient (MADDPG) algorithm is utilized to facilitate cooperation and competition among these agents, further enhancing cell service fairness and system throughput.

• Extensive simulation results demonstrate that the proposed joint BH and PA algorithm significantly outperforms baseline algorithms in terms of throughput, load balancing, and cell fairness.

The rest of this paper is organized as follows. Section II reviews the related literature. Section III describes the system model and presents the joint BH and power resource allocation optimization problem for multiple LEO satellites. Section IV decomposes the optimization problem into two sub-problems and provides a detailed explanation of the solution methods for these sub-problems. Section V presents the simulation results, demonstrating the superior performance of the proposed method. Section VI presents a summary of this paper and discusses future research prospects.

## II. RELATED WORK

In recent years, flexible resource allocation strategies for satellite communication systems have garnered significant attention to better align beam resources with non-uniform traffic demands [7], [16], [17], [22], [31], [32], [33], [34], [35], [36], [37], [38], [39], [40], [41], [42], [43], [44], [45], [46], [47]. These studies can be categorized into three key areas: BH optimization, joint optimization of BH and PA and DT-empowered optimization of satellite networks, as summarized in Table I.

## A. BH Optimization

BH optimization focuses on designing efficient BH strategies to dynamically adjust satellite beams, aligning them with changing traffic demands. Current research can be broadly divided into two categories: studies focusing on GEO satellites and those addressing NGSO satellite systems, including LEO and multi-layer satellite networks.

GEO Satellites: [22] introduced adaptive BH schemes focusing on high-traffic regions in LEO systems, improving satellite throughput and reducing service delays. Similarly, [35] proposed dynamic beam scheduling strategies for GEO satellites to enhance resource utilization and reduce service delays. [36] designed delay-aware adaptive BH schemes for GEO satellites, optimizing service quality in high-demand areas.

NGSO Satellites: Liu et al. [32] modeled the dynamic coverage area of LEO satellites as rectangular blocks and applied an iterative algorithm to optimize system capacity. Lin et al. [33], [34] explored BH schemes for NGSO multisatellite systems, addressing the coexistence of NGSO and GSO satellites.

## B. Joint Optimization of BH and PA

Joint optimization of BH and PA addresses the interdependent nature of BH and PA, aiming for global resource coordination to maximize system performance.

Single GEO Satellites: [7] proposed a PA and multi-beam scheduling method to optimize limited power resources while considering the trade-off between total capacity and user fairness. Reference [16] investigated subchannel and PA optimization in multi-beam GEO satellite systems, aiming to satisfy traffic demands with minimal transmission power and bandwidth. Lin et al. [38] presented a two-stage BH design strategy aimed at minimizing energy consumption in BH satellite systems while addressing heterogeneous user demands. Takahashi et al. [39] developed a mathematical model balancing beam pointing and PA, improving satellite resource utilization and highlighting the benefits of joint optimization over single-dimensional approaches. Wang et al. [40] proposed a joint optimization algorithm for PA, beam scheduling, and terminal time-slot allocation in BH-NOMA systems. Shi et al. [45] addressed multi-objective optimization of system throughput and terminal delay, jointly allocating power and bandwidth.

LEO Satellites: [17] formulated a joint optimization problem for data transmission scheduling and PA in LEO satellite-assisted IoT networks, with the objective of maximizing the total data rate. Reference [37] introduced a two-stage approach for BH and PA, targeting throughput improvements in LEO systems. Du et al. [41] introduced a dynamic reinforcement learning-based strategy to integrate BH and PA, demonstrating improved power utilization and throughput. Shuang et al. [42] presented a joint beam scheduling and power optimization algorithm considering geographic distribution and co-channel interference. Li [43] solved high-dimensional optimization problems for dual-satellite systems, focusing on load balancing and resource allocation. Reference [44] proposed a greedy algorithm based on beam position and traffic demand to enhance throughput.

## C. DT-Empowered Optimization of Satellite Networks

The integration of DT with satellite nateworks for resource allocation optimization has been extensively studied. Authors in [46] proposed a satellite network model supported by digital twins, enhancing system service quality and resource utilization through real-time traffic demand prediction and dynamic resource allocation. In [31], a computation offloading method was explored, based on multi-agent deep reinforcement learning, for satellite-ground collaborative edge computing networks powered by digital twins. This method demonstrated efficient resource allocation and collaborative offloading of computational tasks. Reference [47] proposed a DT network combined with privacy protection, introducing a near-real-time data mapping method. This approach optimized resource allocation, effectively reduced network congestion, and enhanced privacy protection capabilities.

Despite these advancements, most existing studies have predominantly focused on general resource allocation methods and computational offloading, with particular attention to storage and computational resources. However, wireless resource management, including beam management, power allocation, and channel optimization, has received comparatively less focus. While DT has shown significant potential in improving satellite network efficiency, its application to addressing complex beam configurations and optimizing the joint operation of beam hopping and power allocation in LEO satellite networks with dynamic traffic demands remains underexplored. This underscores the need for targeted research on leveraging DT to enable dynamic and fine-grained wireless resource management, particularly in multi-beam LEO satellite networks.

## III. SYSTEM MODEL AND PROBLEM FORMULATION

This section first describes the system model, which consists of the digital twin network, traffic model, and communication model. Next, the joint optimization problem of BH and PA is formulated. For convenience, the detailed notations and definitions used in this paper are summarized in Table II.

## A. System Model

1) Digital Twin Network: This paper considers the forward link of a multi-beam LEO satellite communication system in a DT-empowered satellite network, consisting of ground users, LEO satellites, and a cloud center. As shown in Fig.1, LEO satellites serve users in ground coverage cells through BH. Adjacent LEO satellites have overlapping coverage areas, meaning that multiple satellites may cover the same cell at the same time.

TABLE I  
RELATED WORKS

<table><tr><td>Category</td><td>Literature</td><td>Orbit Type</td><td>Multiple Satellites</td><td>Dynamic Topology</td><td>BH</td><td>Power</td><td>Interference</td></tr><tr><td rowspan="6">BH Optimization</td><td>[22]</td><td>GEO</td><td></td><td></td><td>✓</td><td></td><td></td></tr><tr><td>[32]</td><td>LEO</td><td></td><td>✓</td><td>✓</td><td></td><td></td></tr><tr><td>[33]</td><td>NGSO</td><td>✓</td><td></td><td>✓</td><td></td><td>✓</td></tr><tr><td>[34]</td><td>NGSO/GSO</td><td>✓</td><td></td><td>✓</td><td></td><td>✓</td></tr><tr><td>[35]</td><td>GEO</td><td></td><td></td><td>✓</td><td></td><td></td></tr><tr><td>[36]</td><td>GEO</td><td></td><td></td><td>✓</td><td></td><td></td></tr><tr><td rowspan="12">Joint Optimization of BH and PA</td><td>[7]</td><td>GEO</td><td></td><td></td><td>✓</td><td>✓</td><td></td></tr><tr><td>[16]</td><td>GEO</td><td></td><td></td><td>✓</td><td>✓</td><td></td></tr><tr><td>[17]</td><td>LEO/GEO</td><td>✓</td><td>✓</td><td>✓</td><td>✓</td><td></td></tr><tr><td>[37]</td><td>LEO</td><td></td><td>✓</td><td>✓</td><td>✓</td><td></td></tr><tr><td>[38]</td><td>GEO</td><td></td><td></td><td>✓</td><td>✓</td><td></td></tr><tr><td>[39]</td><td>GEO</td><td></td><td></td><td>✓</td><td>✓</td><td></td></tr><tr><td>[40]</td><td>GEO</td><td></td><td></td><td>✓</td><td>✓</td><td>✓</td></tr><tr><td>[41]</td><td>LEO</td><td></td><td></td><td>✓</td><td>✓</td><td></td></tr><tr><td>[42]</td><td>LEO</td><td>✓</td><td></td><td>✓</td><td>✓</td><td></td></tr><tr><td>[43]</td><td>LEO</td><td>✓</td><td></td><td>✓</td><td>✓</td><td></td></tr><tr><td>[44]</td><td>LEO</td><td>✓</td><td></td><td>✓</td><td>✓</td><td></td></tr><tr><td>[45]</td><td>GEO</td><td></td><td></td><td>✓</td><td>✓</td><td></td></tr><tr><td rowspan="4">DT-empowered optimization</td><td>[46]</td><td>LEO</td><td>✓</td><td>✓</td><td></td><td></td><td></td></tr><tr><td>[31]</td><td>LEO</td><td>✓</td><td>✓</td><td></td><td></td><td></td></tr><tr><td>[47]</td><td>LEO</td><td>✓</td><td>✓</td><td></td><td></td><td></td></tr><tr><td>This Work</td><td>LEO</td><td>✓</td><td>✓</td><td>✓</td><td>✓</td><td>✓</td></tr></table>

TABLE II NOTATIONS AND DEFINITIONS

<table><tr><td>Notations</td><td>Definitions</td></tr><tr><td>N</td><td>Number of satellites</td></tr><tr><td>C</td><td>Number of cells covered per satellite</td></tr><tr><td>K</td><td>Number of beams per satellite</td></tr><tr><td>B</td><td>Total satellite bandwidth</td></tr><tr><td>T</td><td>BH period</td></tr><tr><td>J</td><td>Delay fairness</td></tr><tr><td>Q</td><td>Load balancing</td></tr><tr><td>α</td><td>The weight between Load balancing and delay fairness</td></tr><tr><td>β</td><td>The weight between throughput and delay fairness</td></tr><tr><td>Vn</td><td>The set of cells under the coverage of satellite n</td></tr><tr><td>Tttl</td><td>Time to live of a data packet in queue</td></tr><tr><td>ρntn,c</td><td>Arrival traffic in time slot t for cell c of satellite n</td></tr><tr><td>ρhtn,c</td><td>Predicted of arrival traffic at slot t for cell c of satellite n</td></tr><tr><td>λntn</td><td>The arrival rate of cell c covered by satellite n in slot t</td></tr><tr><td>dntn,c</td><td>The total traffic stored in queue c at slot t in satellite n</td></tr><tr><td>φntc,l</td><td>Data packets stored in queue c for l time slots</td></tr><tr><td>xtn,c</td><td>The illumination status of cell c by satellite n in time slot t</td></tr><tr><td>Ltn</td><td>The traffic load of satellite n at slot t</td></tr><tr><td>τntn,c</td><td>Average queue delay per data packet in cell c at time slot t</td></tr><tr><td>Trx</td><td>The noise temperature of the receiver</td></tr><tr><td>Ptot</td><td>The total power of each satellite</td></tr><tr><td>ptn,k</td><td>Power of beam k belonging to satellite n</td></tr><tr><td>Pmax</td><td>The maximum power allocated to each beam</td></tr><tr><td>hkc,l</td><td>Channel coefficients from beam l to user kc in cell c.</td></tr><tr><td>Gt(θkc,l)</td><td>Transmit antenna gain from the l-th beam to the kc-th user</td></tr><tr><td>Grk</td><td>Receive antenna gain of the user kc</td></tr><tr><td>rtn,c</td><td>Channel capacity of cell c served by satellite n in slot t</td></tr><tr><td>ωi,j</td><td>The distance between cells i and j</td></tr><tr><td>ω</td><td>The minimum interference distance between cells</td></tr><tr><td>Thntn,c</td><td>The throughput of cell c during time slot t</td></tr></table>

Adjacent LEO satellites have overlapping coverage areas, meaning multiple satellites may cover a cell. The cloud center maintains a DT model of the entire network to monitor and optimize resource allocation. It periodically collects global network state information, such as cell requests, LEO satellite resource usage, and buffer queue backlogs. Using this DT, the cloud center monitors dynamic changes in the LEO satellite network and optimizes BH plans. The DT network determines the service cells for each time slot, encompassing the allocation of overlapping cells. Unlike standard LEO satellite systems, which often rely on static or pre-defined resource allocation policies, the proposed DT-empowered framework dynamically adjusts BH and PA in real-time based on the current network state. Specifically, the DT acts as a virtual representation of the physical network, enabling the cloud center to comprehensively monitor and predict traffic demands, interference levels, and satellite resources. This integration of DT technology provides a global perspective and supports dynamic and adaptive resource management, improving load balancing, interference management, and overall system performance.

![](images/0faeccd75a0b79fd0f0822b63d7af481555752d8e1c2ae4adc8b4f516053beb7.jpg)  
Fig. 1. Forward link of the DT-empowered multi-beam LEO satellite communication system.

Consider that there are N satellites serving the ground area containing a total of V cells. The sets of satellites and cells are denoted by $\mathcal { N } = \{ n | n = 1 , 2 , \cdots , N \}$ , and $\mathcal { V } = \{ v | v = 1 , 2 , \cdot \cdot \cdot , \overset { \cdot } { V } \}$ , respectively. Each satellite can produce K beams and provide transmission service to $C$ cells through time-division multiplexing (TDM) manner. The set of $K$ beams of satellite n is expressed as ${ \cal K } _ { n } = \{ k _ { n } | k _ { n } =$ $1 , \cdots , k , \cdots , K \}$ . In particular, the set of cells covered by n-th satellite is represented by $V _ { n } , \ | V _ { n } | \ = \ C$ . Owing to the multiple coverage characteristics of the LEO satellite communication system [34], one cell may be covered by multiple satellites, i.e. $V _ { i } \cap V _ { j } \neq \emptyset , \forall i , j \in \mathcal { N }$ . Without loss of generality, we consider the first $T$ time slots, denoted as $\mathcal { T } = \{ t | t = 1 , \cdot \cdot \cdot , t , \cdot \cdot \cdot , T \}$ . The duration of each time slot is $T _ { s l o t }$

2) Traffic Model: Assuming that each satellite holds $C$ queues for storing the arriving traffic from the coverage cells, and each queue capable of storing only the traffic that arrived within the last $T _ { t t l }$ time slots due to the limited queue storage, where $T _ { t t l }$ is defined as Time To Live (TTL) [44]. $\mathbf { \Delta } \mathbf { { A } } _ { n } ^ { t } = \{ \rho _ { n , 1 } ^ { t } , \cdot \cdot \cdot , \rho _ { n , c } ^ { t } , \cdot \cdot \cdot , \rho _ { n , C } ^ { t } \}$ denotes the arrival traffic of satellite n in time slot $t ,$ where $\rho _ { n , c } ^ { t }$ represents the arrival traffic of cell c covered by satellite n in time slot t. Therefore, the total traffic stored in satellite n during time slot t is represented as ${ \cal D } _ { n } ^ { t } = \{ d _ { n , 1 } ^ { t } , \cdot \cdot \cdot , d _ { n , c } ^ { t } , \cdot \cdot \cdot , d _ { n , C } ^ { t } \}$ , where $d _ { n , c } ^ { t }$ is the traffic demand of cell c in time slot t. We can reasonably expand $d _ { n , c } ^ { t } \mathrm {  { ~ t o ~ } } \{ \phi _ { c , 1 } ^ { n , t } , \phi _ { c , 2 } ^ { n , t } , \dots , \phi _ { c , T _ { t t l } } ^ { n , t } \}$ , where $\textstyle \sum _ { l = 1 } ^ { T _ { t t l } } \phi _ { c , l } ^ { n , t } = { \bar { d } } _ { n , c } ^ { t }$ and $\phi _ { c , l } ^ { n , t }$ represents the number of data packets that have been in queue c for l time slots. For users in overlapping coverage cells, all covering satellites will receive their requests.

To satisfy the traffic demand of cells, each satellite should reasonably decide the beam irradiation positions. The BH pattern of satellite n at time slot t can be expressed as

$$
\pmb {X} _ {n} ^ {t} = \{x _ {n, 1} ^ {t}, \dots , x _ {n, c} ^ {t}, \dots , x _ {n, C} ^ {t} \}\tag{1}
$$

where $x _ { n , c } ^ { t } \in \{ 0 , 1 \}$ denotes whether the coverage cell c of satellite n is illuminated by the beam of satellite n in time slot t.

3) Communication Model: In order to fully utilize spectrum resources and enhance spectrum efficiency, all beams are considered to occupy the entire satellite bandwidth B. This implies the use of full frequency reuse in the multi-satellite BH system, where co-frequency interference between beams becomes significant. For example, a user in the cell c served by the k-th beam (referred to as the $k _ { c } \mathrm { - t h \ u s e r } )$ will receive $N K$ signals from N satellites. The channel vector linking the user $k _ { c }$ to NK beams is expressed as $\begin{array} { r l } { h _ { k _ { c } } } & { { } = } \end{array}$ $\left[ h _ { k _ { c } , 1 } , h _ { k _ { c } , 2 } , \ldots , h _ { k _ { c } , N K } \right]$ . Assuming the user compensates for the Doppler frequency offset due to satellite motion and that clear sky conditions prevail, neglecting rain attenuation. Let $G _ { t } \left( \theta _ { k _ { c } , l } \right)$ denote the transmit antenna gain of the l-th beam to user $k _ { c } .$ , which is determined by the off-axis angle $\theta _ { k _ { c } , l }$ between user $k _ { c }$ and the main lobe direction of beam $l .$ The receiving antenna gain for user $k _ { c }$ is denoted by $G _ { r } ^ { k _ { c } } . \ S 0 .$ , the channel coefficient between the $k _ { c } \mathrm { - t h }$ user and the l-th beam

can be denoted by [38],

$$
h _ {k _ {c}, l} = \frac {\sqrt {G _ {t} (\theta_ {k _ {c} , l}) G _ {r} ^ {k _ {c}}}}{4 \pi \frac {\Delta_ {k _ {c} , l} ^ {t}}{\lambda^ {\prime}}}\tag{2}
$$

where $d _ { k _ { c } , l }$ is the distance between user $k _ { c }$ and beam $l ,$ and $\lambda ^ { \prime }$ represents the wavelength.

It should be noted that $G _ { t } ( \theta _ { k _ { c } , l } )$ and $G _ { r } ^ { k _ { c } }$ are determined by the radiation patterns of the satellite and user antennas, respectively. Specifically, the satellite’s antenna pattern is based on 3GPP TR 38.811, and it is given by the following form:

$$
G _ {t} (\theta) = \left\{ \begin{array}{l l} G _ {m}, & \theta = 0 ^ {\circ} \\ G _ {m} \cdot \left| \frac {4 J _ {1} (2 \pi a \sin \theta / \lambda)}{2 \pi a \sin \theta / \lambda} \right| ^ {2}, & 0 ^ {\circ} <   | \theta | \leq 9 0 ^ {\circ} \end{array} \right.\tag{3}
$$

where $\theta$ represents the off-axis angle in degrees, a is the radius of the antenna’s circular aperture, and λ is the wavelength. $J _ { 1 } ( \cdot )$ is the first-order Bessel function of the first kind.

The maximum antenna gain $G _ { m }$ is given by:

$$
G _ {m} = 1 0 \cdot \log_ {1 0} \left(\frac {\pi D ^ {\prime 2}}{\lambda^ {2}}\right),\tag{4}
$$

where $D ^ { \prime } = 2 a$ represents the diameter of the antenna aperture.

In the same way, the radiation pattern of the receiving antenna is given by:

$$
G _ {r} (\theta) = \left\{ \begin{array}{l l} G _ {r} ^ {\max}, & \theta \leq \theta_ {\text { main }} \\ G _ {r} ^ {\max} - \Delta G (\theta), & \theta > \theta_ {\text { main }} \end{array} \right.\tag{5}
$$

Here, θ refers to the off-axis angle between the main lobe direction of the user antenna and the satellite beam. $G _ { r } ^ { \mathrm { m a x } }$ represents the maximum gain of the receiving antenna, which achieved when the off-axis angle $\theta$ is within the main beam range $( \theta ~ \leq ~ \theta _ { \mathrm { { m a i n } } } )$ . For angles greater than $\theta _ { \mathrm { { m a i n } } } .$ , the gain decreases due to angular attenuation, denoted as $\Delta G ( \theta )$ . This attenuation describes the loss in gain as θ moves away from the main beam direction and is modeled as follows:

$$
\Delta G (\theta) = k _ {a} \cdot \left(\frac {\theta}{\theta_ {\mathrm{main}}}\right) ^ {n _ {a}}\tag{6}
$$

where $k _ { a }$ is the attenuation factor, and $n _ { a }$ is the sharpness parameter that determines the rate of gain reduction.

The maximum gain, $G _ { r } ^ { \mathrm { m a x } }$ , is determined by the physical aperture of the antenna and can be calculated as follows:

$$
G _ {r} ^ {\max} = 1 0 \cdot \log_ {1 0} \left(\frac {\pi D ^ {\prime 2}}{\lambda^ {2}}\right),
$$

where $D ^ { \prime }$ denotes the diameter of the antenna aperture.

Therefore, the signal-to-noise ratio of user $k _ { c }$ can be expressed as,

$$
\mathrm{SINR} _ {n, k _ {c}} ^ {t} = \frac {p _ {n , k} ^ {t} \left| h _ {k _ {c} , k} \right| ^ {2}}{\sigma^ {2} + I _ {\text {Intra}} + I _ {\text {Inter}}}\tag{7}
$$

where $\sigma ^ { 2 } = k _ { B } T _ { r x } B$ represents the noise power. $k _ { B }$ is the Boltzmann constant and $T _ { r x }$ is the receiver noise temperature. $\begin{array} { r } { I _ { I n t r a } = \sum _ { l \in \mathcal { K } _ { n } \backslash \left\{ k \right\} } p _ { n , l } ^ { t } \left| h _ { k _ { c } , l } \right| ^ { 2 } } \end{array}$ denotes intra-satellite interference, $\begin{array} { r } { I _ { I n t e r } = \sum _ { n ^ { \prime } \in \mathcal { N } \backslash \{ n \} } \sum _ { l \in \mathcal { K } _ { n ^ { \prime } } } p _ { n ^ { \prime } , l } ^ { t } \left| h _ { k _ { c } , l } \right| ^ { 2 } } \end{array}$ represents inter-satellite interference. $p _ { n , l } ^ { t }$ is the power allocated by satellite n to its l-th beam. Similarly, $p _ { n ^ { \prime } , l } ^ { t }$ is the power allocated by satellite $n ^ { \prime }$ to its l-th beam.

According to (7), let $r _ { n , c } ^ { t }$ denote the channel capacity of cell c served by satellite n in time slot t which can be calculated as follows:

$$
r _ {n, c} ^ {t} = x _ {n, c} ^ {t} B \log_ {2} \left(1 + S I N R _ {n, k _ {c}} ^ {t}\right)\tag{8}
$$

where $x _ { n , c } ^ { t }$ denotes if the cell c is illuminated, and B denotes the bandwidth allocated to beam k serving cell c. Since the system employs full-frequency multiplexing, each beam utilizes the entire available bandwidth B.

Let $T h _ { n , c } ^ { t }$ denote throughput of cell c at time slot t, which can be calculated as follows:

$$
T h _ {n, c} ^ {t} = \min \left\{r _ {n, c} ^ {t}, d _ {n, c} ^ {t} \right\}\tag{9}
$$

## B. Optimization Problem Formulation

It should be noted that multiple beams from different satellites may serve the same cell at the same time slot, resulting in significant inter-satellite interference. Therefore, it is necessary to carefully plan the BH pattern of each satellite and the corresponding PA of the beams. Given the time-varying characteristics of traffic demands, the joint BH and PA aims to maximize the total throughput of the satellite while minimizing delay fairness among all cells, given the limitations of total bandwidth and power resources.

The total throughput of all satellites can be expressed as follows:

$$
T h _ {t o t} = \sum_ {t = 1} ^ {T} \sum_ {n = 1} ^ {N} \sum_ {c = 1} ^ {C} T h _ {n, c} ^ {t}\tag{10}
$$

Likewise, let $\tau _ { n , c } ^ { t }$ denote the average queueing delay of each data packet of the cell c during time slot t, which can be computed by

$$
\tau_ {n, c} ^ {t} = \frac {\sum_ {l = 1} ^ {T _ {t t l}} l \cdot \phi_ {c , l} ^ {n , t}}{\sum_ {l = 1} ^ {T _ {t t l}} \phi_ {c , l} ^ {n , t}}\tag{11}
$$

Therefore, the delay fairness among all cells J is expressed as follows:

$$
J = \sum_ {n = 1} ^ {N} \sum_ {t = 1} ^ {T} \left(\max _ {c \in V _ {n}} \left\{\tau_ {n, c} ^ {t} \right\} - \min _ {c \in V _ {n}} \left\{\tau_ {n, c} ^ {t} \right\}\right)\tag{12}
$$

To maximize throughput while reducing latency fairness, we establish a optimization problem. This problem combines BH and PA, and can be modeled as follows:

$$
P _ {0}: \max _ {\boldsymbol {X} _ {n} ^ {t}, \boldsymbol {P} _ {n} ^ {t}} \beta \frac {T h _ {t o t}}{T h _ {m a x}} - (1 - \beta) \frac {J}{J _ {m a x}}, \beta \in [ 0, 1 ]
$$

$$
\text { s.t. } \quad C _ {1}: x _ {n, c} ^ {t} \in \{0, 1 \}, \forall n \in \mathcal {N}, \forall c \in V _ {n}
$$

$$
C _ {2}: \sum_ {c = 1} ^ {C} x _ {n, c} ^ {t} = K, \forall n \in \mathcal {N}
$$

$$
C _ {3}: \sum_ {n} x _ {n, c} ^ {t} \leq 1, \forall n \in \mathcal {N}
$$

$$
C _ {4}: x _ {n, c} ^ {t} = 0, \forall c \notin V _ {n}, \forall n \in \mathcal {N}
$$

$$
C _ {5}: x _ {n, i} ^ {t} x _ {n ^ {\prime}, j} ^ {t} = 1, \omega_ {i, j} \geq \varpi , \forall i \in V _ {n}, j \in V _ {n ^ {\prime}}
$$

$$
\begin{array}{l} C _ {6}: p _ {n, k} ^ {t} \leq P _ {m a x}, \forall n \in \mathcal {N}, \forall k \in \mathcal {K} _ {n} \\ C _ {7}: \sum_ {k = 1} ^ {K} p _ {n, k} ^ {t} \leq P _ {t o t}, \forall n \in \mathcal {N} \end{array}\tag{13}
$$

In the aforementioned optimization problem, $X _ { n } ^ { t }$ and $P _ { n } ^ { t }$ are the variables to be optimized, representing the BH pattern and the corresponding beam PA of satellite n at time slot $t ,$ respectively. Specifically, $X _ { n } ^ { t } = \{ x _ { n , 1 } ^ { t } , \ldots , x _ { n , c } ^ { t } , \ldots , x _ { n , C } ^ { t } \}$ is a binary vector, where $x n , c ^ { t } = 1$ indicates that the coverage cell c of satellite n is illuminated by the beam of satellite n in time slot t, and $x _ { n , c } ^ { t } = 0$ otherwise. $P _ { n } ^ { t } = \{ p _ { n , k } ^ { t } | k \in \mathcal { K } n \}$ is a continuous vector representing the power allocated to each beam k of satellite n at time slot t, with the constraint that $\sum k \in \mathcal { K } _ { n } , \ p _ { n , k } ^ { t } \ \leq \ P _ { t o t }$ , where $P _ { t o t }$ is the total available power for satellite n. The parameter $\beta$ is a preset weight used to balance the trade-off between throughput and delay fairness, while $T h _ { m a x }$ and $J _ { m a x }$ are normalization constants. $C _ { 1 }$ constrains optimization variables $\ v x _ { n , c } ^ { t }$ to be binary variables. $C _ { 2 }$ states that each satellite can activate exactly K beams at once, meaning each satellite can select K cells within its coverage area for communication services in each time slot. $C _ { 3 }$ emphasizes that each cell is served by at most one beam from one satellite in each time slot. $C _ { 4 }$ means that each satellite can only select cells within its coverage area for service. $C _ { 5 }$ enforces that the distance between cells i and $j$ serviced in time slot t exceeds the minimum interference distance ϖ, with $\omega _ { i , j } ~ = ~ \mathrm { d i s t } ( i , j )$ denoting the distance between cells i and $j . ~ C _ { 6 }$ limits the power $p _ { n , k } ^ { t }$ allocated to each beam not exceeding the maximum beam power $P _ { m a x } .$ $C _ { 7 }$ ensures that the total beam power of satellite n does not exceed the total power of satellite $P _ { t o t }$

It can be observed that problem (13) is both non-convex and nonlinear, with the non-convexity arising from the SINR in equation (7). Additionally, problem (13) involves continuous variables $p _ { n , k } ^ { t }$ and discrete variables $x _ { n , c } ^ { t } . \ \mathrm { A s }$ a result, this optimization problem is NP-hard, making it impractical to find an optimal solution in polynomial time. In the following section, we will introduce a new method that provides a sub-optimal solution with low computational complexity.

## IV. PROBLEM DECOMPOSITION AND PROPOSED BHPA-LBDP ALGORITHM

To tackle the joint optimization of BH and PA in multisatellite systems, we propose the BHPA-LBDP algorithm. This framework decomposes the optimization problem $P _ { 0 }$ into two closely related sub-problems: the BH design problem, which focuses on balancing load and avoiding interference across multiple satellites, and the PA problem, which aims to optimize PA for individual satellites. These two sub-problems are interdependent and collectively contribute to achieving global optimization.

The BHPA-LBDP algorithm addresses these sub-problems using two specialized sub-algorithms. The MA3C-BH (Multi-Agent Actor-Critic Beam Hopping) algorithm is employed for the BH design, dynamically adjusting BH patterns to adapt to traffic demands, balance load, and mitigate interference. Meanwhile, the MAPA (Multi-Agent Power Allocation) algorithm handles the PA problem by optimizing PA for beams, minimizing transmission delays and ensuring fairness, all while adhering to satellite power constraints.

![](images/448b9fb9adde0eacabdbf67673d837b549c6447a04e45b21b1c40fe7d308c3e4.jpg)  
Fig. 2. Solving process of the proposed BHPA-LBDP algorithm.

The workflow of the BHPA-LBDP is illustrated in Fig.2. After MA3C-BH optimizes the BH based on the predicted current traffic conditions, MAPA refines the PA using the updated beam configuration. The results from the PA stage are then fed back into the BH design, iteratively improving the overall resource allocation. This iterative process continues until the system converges, resulting in a globally optimized strategy for resource allocation across the multi-satellite network.

## A. Multi-Satellite BH Design Based on Load Balancing and Interference Avoidance

In LEO satellite BH systems, the distribution of ground services is uneven, resulting in significant differences in service demands across satellites. Certain satellites cover highdemand, densely populated regions, whereas others cover sparsely populated areas with relatively low demand. If all high-demand cells were assigned to a single satellite, it would become overloaded, leaving the resources of other satellites underutilized. As a result, balancing the load among satellites is crucial for improving the system’s overall resource efficiency.

Since hotspot areas can be covered by multiple neighboring satellites simultaneously, serving the same hotspot cell with multiple satellites at the same time can result in severe inter-satellite interference. Therefore, assigning these hotspot areas to different satellites can reduce the load on individual satellites and avoid interference among neighboring satellites.

1) Optimization Problem Formulation: In summary, the multi-satellite traffic-driven BH problem can be described as minimizing the weighted sum of traffic load between satellites and cell service fairness, which is formalized as follow:

$$
\begin{array}{l} P _ {1}: \min _ {\boldsymbol {X} _ {n} ^ {t}} \left\{\alpha \frac {Q}{Q _ {m a x}} + (1 - \alpha) \frac {J}{J _ {m a x}} \right\} \\ \text {s.t.} \quad C _ {1}: Q = \sum_ {t = 1} ^ {T} \max _ {n \in \mathcal {N}} \left\{L _ {n} ^ {t} \right\} - \sum_ {t = 1} ^ {T} \min _ {n \in \mathcal {N}} \left\{L _ {n} ^ {t} \right\} \end{array}
$$

$$
\begin{array}{l} C _ {2}: L _ {n} ^ {t} = \sum_ {c \in V _ {n}} d _ {n, c} ^ {t} x _ {n, c} ^ {t}, \forall n \in \mathcal {N} \\ C _ {3}: C _ {1} - C _ {5} \quad \text { from } \quad P _ {0} \end{array}\tag{14}
$$

where $X _ { n } ^ { t }$ is the only optimization variable of the optimization problem, representing the BH pattern of satellite n at time slot t. In $C _ { 1 } , Q$ represents the load balance among satellites, defined as the difference between the maximum and minimum satellite loads. $L _ { n } ^ { t }$ represents the traffic load of satellite n, which is calculated in $C _ { 2 }$ . The PA in problem $P _ { 1 }$ assumes an initial equal distribution of the total power among all beams of each satellite. This simplification allows the focus of $P _ { 1 }$ to remain on beam-hopping decisions for balancing satellite loads and ensuring service fairness.

It should be noted that the optimization problem (10) is an integer, non-linear, and non-convex problem, which is still NP-hard. Additionally, due to the rapid movement of LEO satellites, the coverage cells of the satellites are dynamically changing, that is, the arrival traffic of the coverage cells received by the satellites is frequently changing. Thus, traditional integer optimization methods, such as branch and bound, cannot be applied here. In this paper, an DRL algorithm is proposed to find the relatively optimal BH decision through continuously interacting with the environment.

2) Multi-Agent MDP Formulation: In fact, the BH optimization problem (14) is essentially a sequential decisionmaking problem, and the traffic $D ^ { t }$ can be expressed as,

$$
\pmb {D} ^ {t} = \pmb {D} ^ {t - 1} - \pmb {X} ^ {t - 1} \pmb {r} ^ {t - 1} + \pmb {\Lambda} ^ {t}\tag{15}
$$

However, the request arrival traffic state $\Lambda ^ { t }$ is unknown during BH decision-making. Fortunately, the states from previous time slots are easily accessible. Given the temporal correlation between state changes, we are motivated to predict the current state by leveraging past state sequences.

Arrival Traffic Estimation: The LSTM model is trained using historical request arrival traffic state sequences of cells, which are collected by DT. The error between the actual state and the predicted state is used to update the weight parameters W and U. At time step t − 1, the request arrival traffic state $\rho _ { n , c } ^ { t - 1 }$ serves as the input to the LSTM network, with the output providing an estimate of the current request arrival traffic state. The memory block parameters are updated as follows:

$$
\begin{array}{l} \boldsymbol {f} _ {t} = \sigma \left[ \boldsymbol {W} _ {f} \boldsymbol {\rho} _ {n, c} ^ {t - 1} + \boldsymbol {U} _ {f} \boldsymbol {h} _ {t - 1} + \boldsymbol {b} _ {f} \right] \\ \boldsymbol {i} _ {t} = \sigma \left[ \boldsymbol {W} _ {i} \boldsymbol {\rho} _ {n, c} ^ {t - 1} + \boldsymbol {U} _ {i} \boldsymbol {h} _ {t - 1} + \boldsymbol {b} _ {i} \right] \\ \hat {\boldsymbol {C}} _ {t} = \operatorname{tanh} \left[ \boldsymbol {W} _ {c} \boldsymbol {\rho} _ {n, c} ^ {t - 1} + \boldsymbol {U} _ {c} \boldsymbol {h} _ {t - 1} + \boldsymbol {b} _ {c} \right] \\ \boldsymbol {C} _ {t} = \boldsymbol {f} _ {t} \odot \boldsymbol {C} _ {t - 1} + \boldsymbol {i} _ {t} \odot \widetilde {\boldsymbol {C}} _ {t} \\ \boldsymbol {o} _ {t} = \sigma \left[ \boldsymbol {W} _ {o} \boldsymbol {\rho} _ {n, c} ^ {t - 1} + \boldsymbol {U} _ {o} \boldsymbol {h} _ {t - 1} + \boldsymbol {b} _ {o} \right] \\ \boldsymbol {h} _ {t} = \boldsymbol {o} _ {t} \odot \operatorname{tanh} (\boldsymbol {C} _ {t}) \\ \hat {\boldsymbol {\rho}} _ {n, c} ^ {t} = \boldsymbol {W} _ {h} \boldsymbol {h} _ {t} + \boldsymbol {b} _ {h} \end{array}\tag{16}
$$

Here, $\boldsymbol { W } _ { f }$ represents the weight between the input and the forget gate, while $U _ { f }$ corresponds to the weight between the previous hidden state $\boldsymbol { h } _ { t - 1 }$ and the forget gate. The bias is $b _ { f }$ , and $\sigma ( \cdot )$ denotes logical sigmoid function. $W _ { i }$ and $W _ { c }$ are the weights linking the input state $\rho _ { n , c } ^ { t - 1 }$ to the input gates, whereas $U _ { i }$ and $U _ { c }$ represent the weights between the previous hidden state $h t - 1$ and the input gate. The hyperbolic tangent function is tanh(·), and $\odot$ stands for the

Hadamard product. $W _ { o }$ refers to the weight between the current input $\rho _ { n , c } ^ { t - 1 }$ and the output gate, and $U _ { f }$ represents the weight between the hidden state $\boldsymbol { h } _ { t - 1 }$ and the output gate. Finally, $W _ { h }$ and $ { \boldsymbol { b } } _ { h }$ are the output weight matrix and bias term corresponding to the predicted state $\hat { \rho } _ { n , c } ^ { t } ,$ , respectively.

Thus, we can model the state evolution using a Markov Decision Process (MDP). Specifically, the four key components of the MDP, i.e., state, observation, action, and reward, are defined as follows.

• State: At time slot t, the system can observe the entire traffic demand as the global state, which is represented as follows:

$$
\begin{array}{c} \boldsymbol {s} ^ {t} = [ \mathrm{vec} (\hat {\mathbf {D}} ^ {t}); \mathrm{vec} (\mathbf {H} ^ {t}) ] \\ \hat {\boldsymbol {D}} ^ {t} = \boldsymbol {D} ^ {t - 1} - \boldsymbol {X} ^ {t - 1} \boldsymbol {r} ^ {t - 1} + \hat {\boldsymbol {\Lambda}} ^ {t} \\ \boldsymbol {D} ^ {t - 1} = \left[ \begin{array}{c c c c} d _ {1, 1} ^ {t - 1} & d _ {1, 2} ^ {t - 1} & \dots & d _ {1, C} ^ {t - 1} \\ d _ {2, 1} ^ {t - 1} & d _ {2, 2} ^ {t - 1} & \dots & d _ {2, C} ^ {t - 1} \\ \dots & \dots & \dots & \dots \\ d _ {N, 1} ^ {t - 1} & d _ {N, 2} ^ {t - 1} & \dots & d _ {N, C} ^ {t - 1} \end{array} \right] \\ \hat {\boldsymbol {\Lambda}} ^ {t} = \left[ \begin{array}{c c c c} \hat {\rho} _ {1, 1} ^ {t} & \hat {\rho} _ {1, 2} ^ {t} & \dots & \hat {\rho} _ {1, C} ^ {t} \\ \hat {\rho} _ {2, 1} ^ {t} & \hat {\rho} _ {2, 2} ^ {t} & \dots & \hat {\rho} _ {2, C} ^ {t} \\ \dots & \dots & \dots & \dots \\ \hat {\rho} _ {N, 1} ^ {t} & \hat {\rho} _ {N, 2} ^ {t} & \dots & \hat {\rho} _ {N, C} ^ {t} \end{array} \right] \\ \boldsymbol {H} ^ {t} = \left[ \begin{array}{c c c c} h _ {1, 1} ^ {t} & h _ {1, 2} ^ {t} & \dots & h _ {1, C} ^ {t} \\ h _ {2, 1} ^ {t} & h _ {2, 2} ^ {t} & \dots & h _ {2, C} ^ {t} \\ \dots & \dots & \dots & \dots \\ h _ {N, 1} ^ {t} & h _ {N, 2} ^ {t} & \dots & h _ {N, C} ^ {t} \end{array} \right] \end{array}\tag{17}
$$

where $\hat { \rho } _ { n , c } ^ { t }$ represents the predicted request arrival traffic in cell c covered by satellite n at time slot t, which can be obtained by (12). $h _ { n , k } ^ { t }$ is channel gain from satellite n to its c-th cell at time slot t, which can be obtained by (2). It should be noted that the state represents global information, which the agents (i.e., the satellites) cannot fully access since they only have local observations. Therefore, the global state can only be utilized by the centralized trainer in DT network.

• Observation: Denote $\mathbf { o } _ { n } ^ { t }$ as the local observation accessed by the n-th agent at time slot t. Similar to the state, the local observation,

$$
\pmb {o} _ {n} ^ {t} = [ \pmb {D} _ {n} ^ {t}; \pmb {H} _ {n} ^ {t} ]\tag{18}
$$

where ${ \cal D } _ { n } ^ { t } = \left[ d _ { n , 1 } ^ { t } , d _ { n , 2 } ^ { t } , \ldots , d _ { n , C } ^ { t } \right]$ represents the status of traffic queues on the n-th satellite. $\begin{array} { r l } { H _ { n } ^ { t } } & { { } = } \end{array}$ $\left[ h _ { n , 1 } ^ { t } , h _ { n , 2 } ^ { t } , \ldots , \dot { h } _ { n , C } ^ { t } \right]$ is the channel information of the n-th satellite.

• Action: As an agent, the satellite must decide which cells to illuminate. Thus, the action of agent can be defined as:

$$
\begin{array}{c} a _ {n} ^ {t} \big | _ {n \in N} = \left(x _ {n, 1} ^ {t}, \ldots , x _ {n, c} ^ {t}, \ldots , x _ {n, C} ^ {t}\right), \\ x _ {n, c} ^ {t} \in \{0, 1 \}, \text {and} \sum_ {c = 1} ^ {C} x _ {n, c} ^ {t} = 1 \end{array}\tag{19}
$$

• Reward: To minimize the objective defined in equation (10), we design the reward at time t as follows:

$$
R ^ {t} = R ^ {t} \left(s ^ {t}, a ^ {t}\right)
$$

![](images/e069412bc2b9f09fb7b7ac2e66230823045880386b836b2f256fe6fc316fc036.jpg)  
Fig. 3. The cooperative multi-agent actor-critic framework of the MA3C-BH algorithm.

$$
\begin{array}{l} = - [ \alpha \frac {\max \left\{L _ {n} ^ {t} \right\} - \min \left\{L _ {n} ^ {t} \right\}}{Q _ {\max}} \\ \quad + (1 - \alpha) \frac {\max \left\{\tau_ {n , i} ^ {t} \right\} - \min \left\{\tau_ {n , j} ^ {t} \right\}}{J _ {\max}} + \Gamma ], \forall i, j \in V _ {n} \end{array}\tag{20}
$$

Note that we introduce a penalty term Γ in the reward to avoid inter-satellite interference. This penalty is proportional to the number of cells illuminated simultaneously. Thus, the reward will be reduced if multiple satellites illuminate the same cell at a time slot.

The request arrival traffic estimation module deployed in DT can predict the state $\hat { \rho } _ { n } ^ { t }$ for time slot t based on the observed state $\rho _ { n } ^ { t - 1 }$ for time slot t − 1. The predicted state, along with the local queue state and channel state of time slot t is then input into the local cooperative BH strategy module. This module outputs the local BH action a that the agent should take at decision time t, thereby determining which cells will be served by satellite n.

3) Multi-Agent BH Decision Based on A3C (MA3C-BH): Since the Actor-Critic method performs better in discrete action spaces, this paper employs a multi-agent A3C algorithm based on Actor-Critic method.

Note that the BH decision is made in the DT, which has sufficient computing power. As shown in Fig.3, each satellite deploys an actor network to select actions and a critic network to estimate the value of actions. Simultaneously, the DT deploys a critic network to integrate the feedback of all agents and provide global value evaluation.

This study establishes I + 1 threads based on the A3C algorithm. Each thread designs N actor networks and $N + 1$ critic networks as illustrated in Fig.3, where N represents the total number of satellites. The network parameters in each thread are denoted as $\{ \theta _ { 1 } , \theta _ { 2 } , \cdot \cdot \cdot , \theta _ { N } , \phi _ { 1 } , \phi _ { 2 } , \cdot \cdot \cdot , \phi _ { N } \}$ The network $\{ \theta _ { 1 } , \theta _ { 2 } , \cdot \cdot \cdot , \theta _ { N } , \phi _ { 1 } , \phi _ { 2 } , \cdot \cdot \cdot , \phi _ { N } \}$ outputs a decision network $\{ a _ { 1 } ^ { t } , a _ { 2 } ^ { t } , \cdots , a _ { N } ^ { t } \}$ based on the observation vector $\{ o _ { 1 } ^ { t } , o _ { 2 } ^ { t } , \cdots , o _ { N } ^ { \bar { t } } \}$ obtained from the environment. The Critic network $\{ \phi _ { 1 } , \phi _ { 2 } , \cdot \cdot \cdot , \phi _ { N } \}$ calculates the Temporal Difference-error (TD-error) δ based on the reward $r ^ { t }$ generated at that moment and passes it to the other actor networks.

Each actor network uses the received TD-error $\delta$ to update its parameters via gradient descent.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 1 Multi-Agent A3C BH Strategy (MA3C-BH)

1: Initialize global parameters $\theta_g$ for actor network, $\phi_g$ for critic network

2: Initialize thread-specific parameters $\theta^i$ for actor network, $\phi^i$ for critic network

3: Initialize shared critic network parameters $\phi_s$

4: Set the number of threads $I$ and the number of actor-critic networks per thread $N$

5: for each thread $i = 1, \ldots, I$ do

6: Initialize environment

7: Initialize local copy of parameters $\theta^i \leftarrow \theta_g$, $\phi^i \leftarrow \phi_g$

8: while not converged do

9: Receive state $s^t$ from environment

10: for each actor-critic network $j = 1, \ldots, N$ do

11: Calculate action $a_j^t = \pi_{\theta_j^i}(s^t)$ using actor network

12: Execute action $a_j^t$ and observe reward $r_j^t$ and next state $s_j^{t+1}$

13: Calculate TD-error $\delta_j^i = r_j^t + \gamma V_{\phi_j^i}(s_j^{t+1}) - V_{\phi_j^i}(s^t)$

14: Update actor network parameters $\theta_j^i$ using policy gradient by: $\Delta\theta_j^i = \nabla_{\theta_j^i} \log \pi_{\theta_j^i}(o_j^t, a_j^t) \delta_j^i$

15: Update local Critic network parameters $\phi_j^i$ using TD-error: $\phi_j^i \leftarrow \phi_j^i + \beta \delta_j^i \nabla_{\phi_j^i} V_{\phi_j^i}(s^t)$

16: end for

17: Update shared critic network parameters $\phi_s$ using average TD error by (24)

18: end while

19: end for

20: Asynchronously update global parameters:
</div>

$$
\theta_ {g} \leftarrow \frac {1}{I} \sum_ {i = 1} ^ {I} \theta^ {i}
$$

$$
\phi_ {g} \leftarrow \frac {1}{I} \sum_ {i = 1} ^ {I} \phi^ {i}
$$

In the A3C architecture, the global network does not participate in actual exploration. Instead, it copies and shares the parameters explored by the preceding threads, achieving asynchronous learning and accelerating convergence. In a separate thread, the critic network predicts the value function at two moments through the states $X ( t )$ and $X ( t + 1 )$ , calculates the TD-error, and updates the network parameters by minimizing the least squares temporal difference (LSTD),

$$
V ^ {*} = \arg \min _ {V} \left(\delta_ {\theta_ {c}} ^ {i}\right) ^ {2}\tag{21}
$$

where $V ^ { * }$ represents the optimization value function. For the actor network, after receiving the TD-error calculated by the critic network, the TD-error is used to calculate its gradient:

$$
\nabla_ {\theta_ {j} ^ {i}} J \left(\theta_ {j} ^ {i}\right) = \mathbb {E} \left[ \nabla_ {\theta_ {j} ^ {i}} \log \pi_ {\theta_ {j} ^ {i}} \left(o _ {j} ^ {t}, a _ {j} ^ {t}\right) \delta_ {j} ^ {i} \right]\tag{22}
$$

where $\pi _ { \theta _ { i } ^ { i } } \left( s , a \right)$ represents the probability of the Actor network taking action $a _ { j } ^ { t }$ under the state observation vector $o _ { j } ^ { t } .$

We then use gradient descent to update the actor network:

$$
\theta_ {j} ^ {i} \leftarrow \theta_ {j} ^ {i} + \alpha \nabla_ {\theta_ {j} ^ {i}} \log \pi_ {\theta_ {j} ^ {i}} \left(o _ {j} ^ {t}, a _ {j} ^ {t}\right) \delta_ {j} ^ {i}\tag{23}
$$

Additionally, each agent will also use the shared critic network to update its value function:

$$
\phi_ {s} \leftarrow \phi_ {s} + \lambda \frac {1}{V} \sum_ {j = 1} ^ {V} \delta_ {j} ^ {i} \nabla_ {\phi_ {s}} V _ {\phi_ {s}} (s ^ {t})\tag{24}
$$

In summary, the proposed algorithm MA3C-BH is showing in Algorithm 1.

## B. PA Based on Delay Fairness

After solving problem $P _ { 1 }$ , the BH pattern is determined, and each satellite has to determine the PA. This scheme should promote the transmission of a larger proportion of packets in the satellite’s buffer queue, preventing packet loss due to queuing delays exceeding the maximum tolerable threshold. This strategy is meticulously designed to enhance the satellite’s data throughput while ensuring minimal delay fairness among the served cells, thus balancing efficiency and equity in resource allocation.

1) Problem Formulation: We define $p _ { n , k } ^ { t }$ to represent the power allocated to the beam k of satellite n during slot t. From problem $P _ { 0 }$ we can formulate the PA problem as:

$$
\begin{array}{l} P _ {2}: \max _ {\boldsymbol {P} _ {n} ^ {t}} \left\{\beta \frac {T h _ {t o t}}{T h _ {m a x}} - (1 - \beta) \frac {J}{J _ {m a x}} \right\}, \beta \in [ 0, 1 ] \\ \text {s.t.} C _ {1}: C _ {6}, C _ {7} \quad \text {from} \quad P _ {0} \end{array}\tag{25}
$$

where $P _ { n } ^ { t } = \{ p _ { n , 1 } ^ { t } , \dotsc , p _ { n , k } ^ { t } , \dotsc , p _ { n , K } ^ { t } \}$ represents the power allocated to each beam of satellite n.

2) The Sequential Decision-Making Problem Reformulation: The problem $P _ { 2 }$ can be regarded as a sequence decision-making problem, which can be further reformulated as an MDP with infinite states and continuous action spaces. Define the formulated MDP as $( s ^ { t - 1 } , \pmb { a } ^ { t - 1 } , r ^ { t - 1 } , \pmb { s } ^ { t } )$ , where s represents the state set of the environment, a indicates the action taken by the agent, and r refers to the reward function.

• State: The states of systems consists of two parts: the matrix of the number of packets $\overline { { \boldsymbol { D } } } _ { n } ^ { t }$ and the downlink loss matrix $\overline { { \pmb { H } } } _ { n } ^ { t } .$ . Thus, the state vector $s ^ { t }$ can be defined as:

$$
\begin{array}{r} \pmb {s} ^ {t} = (\overline {{\pmb {D}}} _ {n} ^ {t}, \overline {{\pmb {H}}} _ {n} ^ {t}), \\ \overline {{\pmb {D}}} _ {n} ^ {t} = [ d _ {n, c} ^ {t} | x _ {n, c} ^ {t} = 1, \forall c \in V _ {n} ] \\ = [ d _ {n, 1} ^ {t}, \ldots , d _ {n, k} ^ {t}, \ldots , d _ {n, K} ^ {t} ] \\ \overline {{\pmb {H}}} _ {n} ^ {t} = [ h _ {n, c} ^ {t} | x _ {n, c} ^ {t} = 1, \forall c \in V _ {n} ] \\ = [ h _ {n, 1} ^ {t}, \ldots , h _ {n, k} ^ {t}, \ldots , h _ {n, K} ^ {t} ] \end{array}\tag{26}
$$

where $\overline { { \boldsymbol { D } } } _ { n } ^ { t }$ represents the traffic of K cells selected to be served by satellite n in time slot t, with $d _ { n , k } ^ { t }$ and $h _ { n , k } ^ { t }$ representing the traffic and channel gain of the selected k-th cell, respectively.

![](images/74c5edcb297e2860711f1c8bef92c214817a1f75a1a683217142bd2427d57204.jpg)  
Fig. 4. The cooperative multi-agent actor-critic framework of the MAPA algorithm.

• Action: In the LEO layer, each beam is considered as an agent that decides PA in each time slot. Thus, the actions can be defined as:

$$
\boldsymbol {a} ^ {t} = \boldsymbol {a} _ {n} ^ {t} = \left[ p _ {n, 1} ^ {t}, \dots , p _ {n, k} ^ {t}, \dots , p _ {n, K} ^ {t} \right]\tag{27}
$$

where $p _ { n , k } ^ { t }$ denotes the power that the satellite n allocates to the beam k at time slot t.

• Reward: To promote cooperation among the agents, they are awarded a global reward, which is defined as follows:

$$
\begin{array}{l} R ^ {t} = R ^ {t} \left(s _ {n} ^ {t}, a _ {n} ^ {t}\right) \\ = \beta \frac {\sum_ {c = 1} ^ {C} T h _ {n , c} ^ {t}}{T h _ {\max}} \\ - (1 - \beta) \frac {\left(\max \left\{\tau_ {n , i} ^ {t} \right\} - \min \left\{\tau_ {n , j} ^ {t} \right\}\right)}{J _ {\max}}, \forall i, j \in V _ {n} \end{array}\tag{28}
$$

3) PA Based on MADDPG (MAPA): We employ the MAD-DPG algorithm, a multi-agent deep reinforcement learning method that merges the Actor-Critic (AC) and Deep Deterministic Policy Gradient (DDPG) algorithms, to solve the reformulated MDP problem. Since all onboard transmitters are deployed on the same satellite, each beam can observe the same state information. The decision for each beam is made by its own policy network, independent of other beams actions. This process is known as decentralized decisionmaking. As shown in Fig.4, an actor network is deployed by each beam to choose actions, and a global critic network is used by the satellite to assess the action values.

However, due to the cooperative and competitive relationships among the beams, an individual beam cannot reach an optimal solution without considering the actions of other beams. Therefore, after the beams make decentralized decisions, a policy evaluation network assesses the overall strategy of all beams on the satellite. The evaluation results are fed back to each beam’s policy network to update the strategy parameters. Through continuous learning and iteration, the multiple beams can ultimately achieve a unique optimal solution. This process is known as centralized training.

In this work, each beam is treated as an agent and is equipped with its own actor network. The task of the actor network is to select actions, represented as:

$$
\pmb {a} _ {i} ^ {t} = \pi_ {\theta_ {i} ^ {t}} (s _ {i} ^ {t}) + \mathcal {N} _ {0}\tag{29}
$$

where $\mathcal { N } _ { 0 }$ represents exploration noise added to promote diverse action exploration. Concurrently, all agents execute their chosen actions $a _ { i } ,$ and the environment responds with a new state $s _ { i } ^ { \prime }$ and an immediate reward $r _ { i } .$ . The local critic network then calculates the $Q$ value, $y _ { i } ,$ , as

$$
y _ {i} ^ {t} = r _ {i} ^ {t} + \gamma Q _ {\phi^ {\prime}} (\{s _ {i} ^ {t + 1} \}, \{a _ {i} ^ {t + 1} \}) | _ {a _ {j} ^ {t + 1} = \pi_ {\theta_ {j ^ {\prime}}} (s _ {j} ^ {t + 1})}\tag{30}
$$

Updates the global critic network parameters by minimizing the $Q$ value error:

$$
L (\phi) = \frac {1}{| R |} \sum_ {j} (y _ {j} - Q _ {\phi} (\{s _ {j} \}, \{a _ {j} \})) ^ {2}\tag{31}
$$

At the same time, each agent’s local actor network parameters are updated using the policy gradient:

$$
\nabla_ {\theta^ {i}} J \approx \frac {1}{| R |} \sum_ {j} \nabla_ {a _ {i}} Q _ {\phi} (\{s _ {j} \}, \{a _ {j} \}) | _ {a _ {i} = \pi_ {\theta^ {i}} (s _ {i})} \nabla_ {\theta^ {i}} \pi_ {\theta^ {i}} (s _ {i})\tag{32}
$$

The specific procedure of the algorithm, called MAPA, is summarized in Algorithm 2.

## C. Complexity Analysis

First, we analyze the complexity of using LSTM to predict the demand of a community. Assume that the LSTM network has L layers, each layer has H hidden units, and the time step is T. Then the complexity of LSTM is $\mathcal { O } ( L _ { l s t m } \cdot H _ { l s t m } ^ { 2 } \cdot T )$

Secondly, we assess the complexity involved in solving sub-problem $P _ { 1 }$ . In the A3C algorithm adopted, each agent (satellite) has an Actor-Critic network, and there is a Critic network is centrally deployed. Assuming that the Actor network has $L _ { \theta }$ layers, each layer has $H _ { \theta }$ neurons, its complexity is $\mathcal { O } ( L _ { \theta } \cdot H _ { \theta } ^ { 2 } )$ ). For the Critic network, assuming that there are $L _ { \phi }$ layers, and each layer has $H _ { \phi }$ neurons, the complexity of the local and global Critic network is: $\mathcal { O } ( L _ { \phi } \cdot H _ { \phi } ^ { 2 } )$ . Thus, the total complexity at each time step can be expressed as $\mathcal { O } ( N \cdot ( L _ { \theta } \cdot \dot { H _ { \theta } ^ { 2 } } + \dot { 2 L _ { \phi } } \cdot H _ { \phi } ^ { 2 } ) ) = \mathcal { O } ( N \cdot ( L _ { \theta } \cdot H _ { \theta } ^ { 2 } + \dot { L } _ { \phi } \cdot H _ { \phi } ^ { 2 } ) )$ In addition, the complexity of asynchronous global parameter update is $\mathcal { O } ( I \cdot ( L _ { \theta } \cdot H _ { \theta } ^ { 2 } + L _ { \phi } \cdot H _ { \phi } ^ { 2 } ) )$ ). As a result, the total complexity for solving sub-problem $P _ { 1 }$ is $\mathcal { O } ( I \cdot T \cdot N \cdot ( L _ { \theta } .$ $H _ { \theta } ^ { 2 } + L _ { \phi } \cdot H _ { \phi } ^ { 2 } ) )$ ).

Thirdly, the complexity of the MAPA algorithm for addressing sub-problem $P _ { 2 }$ (i.e., the single-satellite PA problem) is analyzed. Similarly, assuming that the Actor network for each beam has $L _ { \theta ^ { \prime } }$ layers, each layer has $H _ { \theta ^ { \prime } }$ hidden neurons, and the input dimension is $D _ { A } .$ , the Actor network’s complexity is expressed as $\mathcal { O } ( B \cdot L _ { \theta ^ { \prime } } \cdot H _ { \theta ^ { \prime } } ^ { 2 } )$ . For the Critic network, assuming that the Critic network has $L _ { \phi ^ { \prime } }$ layers, and each layer has $H _ { \phi ^ { \prime } }$ neurons, the Critic network’s complexity is given by $\mathcal { O } ( B \cdot \mathcal { L } _ { \phi ^ { \prime } } \cdot H _ { \phi ^ { \prime } } ^ { 2 } )$ . Thus, the total complexity of sub-problem $P _ { 2 }$ is $\mathcal { O } ( T \cdot K \cdot \mathcal { B } \cdot ( L _ { \theta ^ { \prime } } \cdot H _ { \theta ^ { \prime } } ^ { 2 } + L _ { \phi ^ { \prime } } \cdot H _ { \phi ^ { \prime } } ^ { 2 } )$

To summarize, the computational complexity of entire algorithm BHPA-LBDP is $\mathcal { \bar { O } } ( L _ { l s t m } \cdot H _ { l s t m } ^ { 2 } \cdot \overline { { T } } ) + \mathrm { \bar { \mathcal { O } } } ( I \cdot T \cdot N$ $( \bar { L } _ { \theta } \cdot H _ { \theta } ^ { 2 } + L _ { \phi } \cdot H _ { \phi } ^ { 2 } ) + \mathcal { O } ( T \cdot K \cdot \mathcal { B } \cdot ( \check { L } _ { \theta ^ { \prime } } \cdot H _ { \theta ^ { \prime } } ^ { 2 } + \check { L } _ { \phi ^ { \prime } } \cdot H _ { \phi ^ { \prime } } ^ { 2 } )$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 2 MADDPG for PA (MAPA)

1: Initialize environment with satellites, beams, and cells, global power constraint P

2: Initialize actor network parameters  $\theta_{i}$  for each agent i

3: Initialize global critic network parameters  $\phi$ 

4: Initialize target network parameters  $\theta_{i'} \leftarrow \theta_{i}, \phi' \leftarrow \phi$ 

5: Set learning rates  $\alpha_{\theta}, \alpha_{\phi}$ 

6: Initialize replay buffer R

7: Set the number of beams K, the number of time slots T

8: Set soft update parameter  $\tau$ 

9: for each episode do

10: Initialize state  $s_{i}^{0}$  for each agent i

11: for each time slot  $t = 0, \ldots, T$  do

12: for each agent  $i = 1, \ldots, K$  do

13: Select action  $a_{i}^{t}$  according to (29)

14: end for

15: Execute actions  $\{a_{i}^{t}\}$  and observe new states  $\{s_{i}^{t+1}\}$  and rewards  $\{r_{i}^{t}\}$ 

16: Store transition  $(\{s_{i}^{t}\}, \{a_{i}^{t}\}, \{r_{i}^{t}\}, \{s_{i}^{t+1}\})$  in replay buffer R

17: Sample a random minibatch of transitions  $(\{s_{j}^{t}\}, \{a_{j}^{t}\}, \{r_{j}^{t}\}, \{s_{j}^{t+1}\})$  from R

18: Global critic network update:

19: for each agent i do

20: Set (30)

21: end for

22: Update critic by minimizing the loss: (31)

23: actor network update:

24: for each agent i do

25: Update actor using sampled policy gradient:

26: (32)

27: end for

28: Soft update target networks:

 $\theta_{i'} \leftarrow \tau\theta_{i} + (1 - \tau)\theta_{i'}; \phi' \leftarrow \tau\phi + (1 - \tau)\phi$ 

29: end for

30: end for
</div>

The complexity analysis reveals that the proposed approach is computationally feasible. When extended to large-scale scenarios, the computational cost increases with the number of satellites, beams, and time slots. As the number of satellites (N) increases, the computational cost in MA3C-BH scales linearly due to the independent optimization processes conducted by each satellite. Similarly, in MAPA, the complexity scales linearly with the number of beams (K), as PA is performed individually for each beam. The iterative nature of the joint optimization introduces an additional dependency on T (the number of time slots), with the overall complexity increasing linearly as the system evolves over time. These scaling characteristics highlight the computational feasibility of the proposed method even in large-scale deployments, while also indicating potential computational bottlenecks as the problem dimensions grow.

To further illustrate these analysis, Table III summarizes the computational complexity and corresponding execution time for each stage of the proposed algorithm.

TABLE III  
COMPUTATIONAL COMPLEXITY AND EXECUTION TIME OF ALGORITHM

<table><tr><td>Stage</td><td>Computational Complexity</td><td>Execution Time</td></tr><tr><td>LSTM</td><td> $\mathcal{O}(L_{lstm} \cdot H_{lstm}^2 \cdot T)$ </td><td>0.24 μs</td></tr><tr><td>MA3C-BH</td><td> $\mathcal{O}(I \cdot T \cdot N \cdot (L_\theta \cdot H_\theta^2 + L_\phi \cdot H_\phi^2))$ </td><td>3419 μs</td></tr><tr><td>MAPA</td><td> $\mathcal{O}(T \cdot K \cdot \mathcal{B} \cdot (L_{\theta'} \cdot H_{\theta'}^2 + L_{\phi'} \cdot H_{\phi'}^2))$ </td><td>72944 μs</td></tr></table>

TABLE IV  
SYSTEM PARAMETERS

<table><tr><td>Parameters</td><td>Values</td></tr><tr><td colspan="2">SYSTEM PARAMETERS</td></tr><tr><td>Satellite altitude</td><td>780 km</td></tr><tr><td>Ka-band frequency</td><td>20 GHz</td></tr><tr><td>Number of satellites, N</td><td>12</td></tr><tr><td>The number of cells served by per satellite, C</td><td>19</td></tr><tr><td>Total number of cells covered by all satellites, V</td><td>168</td></tr><tr><td>The coverage radius of a cell, R</td><td>39 km</td></tr><tr><td>Number of beams per satellite, K</td><td>4</td></tr><tr><td>The available bandwidth for the system, B</td><td>100 MHz</td></tr><tr><td>Satellite&#x27;s total power, P</td><td>39 dBW</td></tr><tr><td>The maximum power for each beam,  $P_{max}$ </td><td>30 dBW</td></tr><tr><td>TAperture radius of the antenna</td><td>0.15 m</td></tr><tr><td>The satellite beams&#x27; 3 dB beamwidth</td><td> $3^{\circ}$ </td></tr><tr><td>Maximum gain of the transmit antenna</td><td>35.9 dBi</td></tr><tr><td>Receiving antenna gain at the terminal,  $G_r$ </td><td>0 dBi</td></tr><tr><td>Temperature of noise,  $T_{rx}$ </td><td>300 K</td></tr><tr><td>Time slot duration,  $T_{slot}$ </td><td>2 ms</td></tr><tr><td>The period of BHTP,  $T_H$ </td><td> $64 \times T_{slot}$ </td></tr><tr><td>Weighting factors, α,β</td><td>α = β = 0 : 0.1 : 1</td></tr><tr><td colspan="2">MA3C-BH TRAINING PARAMETERS</td></tr><tr><td>Training Episode</td><td>6000</td></tr><tr><td>Actor network learning rate, αθ</td><td>0.00001</td></tr><tr><td>Critic network learning rate, αφ</td><td>0.0001</td></tr><tr><td>Discount factor, γ</td><td>0.99</td></tr><tr><td>Number of Threads, I</td><td>16</td></tr><tr><td>Optimizer</td><td>Adam</td></tr><tr><td colspan="2">MA-PA TRAINING PARAMETERS</td></tr><tr><td>Training Episode</td><td>6000</td></tr><tr><td>Soft Update Parameter, τ</td><td>0.001</td></tr><tr><td>Replay Buffer size, R</td><td>1000000</td></tr><tr><td>Minibatch size, |B|</td><td>64</td></tr><tr><td>Discount factor, γ</td><td>0.99</td></tr><tr><td>Actor network learning rate αθ</td><td>0.00001</td></tr><tr><td>Critic network learning rate αφ</td><td>0.0001</td></tr><tr><td>Exploration Noise  $N_0$ </td><td>0.2</td></tr><tr><td>Optimizer</td><td>Adam</td></tr></table>

## V. PERFORMANCE EVALUATION

This section first describes the simulation environment and the parameters used for the simulations. Then, we present the simulation results to demonstrate the performance in DTempowered multi-beam satellite network with the proposed algorithm BHPA-LBDP.

## A. Simulation Parameter

In this paper, we simulate a Ka-band forward BH and PA system. In both MA3C-BH and MAPA network architectures, the actor network comprises two hidden layers with 128 neurons each, while the critic network consists of two hidden layers with 256 neurons each. Adam is used as the solver for both networks. The constellation parameters and other main simulation parameters are summarized in Table IV [33].

We present the optimization effects of the proposed BH and PA Algorithm based on Load Balancing and Delay Fairness (named BHPA-LBDF, including MA3C-BH and MAPA) and compare it with four different BHPA schemes as follows:

![](images/5c3e65d46211cd63b1de3a767efbf4018100e2b80ad691794c1a29ac5e1cda8e.jpg)  
(a)

![](images/1857e698e370cd0cd79da98decf13d0d2939b7085f051af48fb8acbe4af26727.jpg)  
(b)

Fig. 5. An illustration of (a) episode reward and (b) loss during training $( \alpha = \beta = 0 . 5 )$  
![](images/8f1bb8cea93ee7b74ffe1bd5709ef6df2a522d0d8d14d5e726bd874bf20aede9.jpg)  
(a)

![](images/bb5197eeafba93f6add8148899d5d73fe3bef09d1a59657cfe2c3c55bed94e36.jpg)  
(b)  
Fig. 6. The performance of (a) traffic load-traffic load gap and (b) delay fairness under different optimization weight α.

1) Random Beam Hopping Fixed Power Allocation (RBH-FP): In RBH-FP, each satellite randomly selects four cells to serve in each time slot, and distributes total power equally among the selected cells.

2) Random Beam Hopping Demand Based Power Allocation (RBH-DP): In RBH-DP, each satellite randomly selects four cells to serve in each time slot and allocates power according to the demand ratio of the selected cells.

3) Beam Hopping Fixed Power Allocation with Load Balancing and Delay Fairness (FPA): In FPA, based on load balancing across all satellites and service fairness within each satellite’s coverage, four cells are selected for each satellite in each time slot, with total power divided equally among the selected cells.

4) Beam Hopping and Discretized Power Allocation Based on DT (DPA): In DPA, each satellite acts as an agent, completing BH and PA (discretized processing) to maximize system throughput and delay fairness.

## B. Convergence Analysis

To illustrate the convergence of the BHPA-LBDF method, we present the episode reward and episode loss from one of the training scenarios with $\alpha = \beta = 0 . 5$ , as depicted in Fig. 5. As shown in Fig. 5(a), the reward increases with the training episodes and converges after 1200 episodes. Fig. 5(b) shows that the episode loss remains stable and converges to $1 0 ^ { - 4 }$ after approximately 4000 episodes. This demonstrates that the convergence of BHPA-LBDF is guaranteed under the parameter settings listed in Table IV. Next, we will compare the performance of BHPA-LBDF with the four aforementioned schemes. The performance metrics include throughput, load balance, queueing delay and delay fairness.

## C. Performance Analysis

1) Performance Under Different Optimization Weights: The optimization weight α reflects the trade-off between load balance Q and delay fairness J. As shown in Fig. 6, the performance of traffic load, traffic load gap and delay fairness changes with α. Both traffic load and delay fairness increase as α rises from 0 to 1 since a larger α focuses more on load balancing. This reduces the load gap, thereby improving delay fairness. A higher delay fairness indicates greater inequity in resource allocation. To strike a balance between load and delay fairness, we use the trained model with $\alpha = 0 . 5$ for comparison with other approaches.

![](images/4e21626696fbe0021c6a9802ed4899eea8b6a04bf6691741bde159eaa31aa33e.jpg)  
(a)

![](images/45da086e0ed645798ebac1f54b0ee47e867981e218d064a4aaa8e4c8939573da.jpg)  
(b)

Fig. 7. The performance of (a) throughput and (b) delay fairness under different optimization weight β.  
![](images/84c46006b7ffd6c596b800834d10dbedfceec9ca124c00cd0b947d6e05f54055.jpg)  
Fig. 8. Results of load balancing after BH for different methods (the proposed MA3C-BH with $\alpha = 0 . 5$ ).

Similarly, the optimization weight β reflects the trade-off between throughput and delay fairness. As shown in Fig. 7, the performance of both throughput and delay fairness improves as β increases from 0 to 1. To achieve a better balance between throughput and delay fairness, we use the trained model with $\beta = 0 . 5$ for comparison with other approaches.

2) Performance of Load Balancing: Fig. 8 shows the traffic load of each satellite after BH using different algorithms. The red box represents the BH strategy using MA3C algorithm, which considers load balancing and delay fairness, achieving the smallest load difference of 82.13 Mbps between satellites. Notably, due to uneven traffic distribution, MA3C algorithm improves load balancing by 75.95%, 43.45%, 60.95%, and 73.11% compared to the Greedy BH (G-BH), Random BH (R-BH), Periodic BH (P-BH), and Queue-Length Priority BH (Q-BH) methods, respectively.

3) Performance of Throughput: Fig. 9 shows the through put versus total traffic demand using different methods, and Fig. 10 shows throughput of 12 satellites among different algorithms. The total traffic demand represents the cumulative demand of all cells. The proposed method, BHPA-LBDP, consistently outperforms other algorithms. This improvement occurs because agents accumulate experience during training, eventually learning to fully utilize the beam’s degrees of freedom in time, space, and power. Specifically, compared to RBH-FP, RBH-DP, FPA, and DPA, the throughput of the proposed method improves by 96.7%, 46.2%, 10.2%, and 5.6%, respectively.

![](images/88baa751587c374fe35784a2b6ae809e93f890435f65466a9ab37d7a6f4e7f7d.jpg)  
Fig. 9. The comparison of throughput versus total traffic demand for different methods (the proposed BHPA-LBDP with $\alpha = \beta = 0 . 5 )$

![](images/3f829323b726c5bdefd9331acda566b5fadde097a23d7f2fe8e196e9b693c0e6.jpg)  
Fig. 10. The throughput of 12 satellites among different algorithms. (the proposed BHPA-LBDP with $\alpha = \beta = 0 . 5 )$

As the total traffic demand increases, the throughput of the BHPA-LBDP, FPA, and DPA algorithms consistently surpasses that of the RBH-FP and RBH-DP algorithms. This is mainly because BHPA-LBDP, FPA, and DPA use reinforcement learning to select service cells for BH based on cell demand, whereas RBH-FP and RBH-DP randomly select cells for service. The throughput of RBH-DP is always higher than that of RBH-FP, especially as the total demand increases, with the gap between them gradually widening. This indicates that intelligent PA significantly enhances overall throughput. This is also validated by the comparison of throughput between the BHPA-LBDP and FPA algorithms.

When the total demand is between 8000 and 20000 Mbps, the throughput of the FPA and DPA algorithms shows little difference, with FPA being slightly higher than FPA. This is because both algorithms perform intelligent BH based on cell demand, and the capacity of each beam exceeds the traffic demand of each cell, resulting in a relatively minor impact from PA on overall throughput. However, when the demand exceeds 20000 Mbps, the throughput of DPA becomes significantly higher than that of FPA. This is mainly because, with increasing total demand, DPA can flexibly allocate limited power resources to different cells. Nevertheless, due to the discretization of power by DPA and its joint decision on BHPA within DT, its throughput is always lower than that of our proposed BHPA-LBDP algorithm.

![](images/e35933e8bf36f6723d29403a5b219627719891e3147c402876694ed961547f69.jpg)  
Fig. 11. The delay fairness versus total traffic demand of different methods. (the proposed BHPA-LBDP with $\alpha = \beta = 0 . 5 )$ .

![](images/7022169fb734dbfe4f3024423cf9308edce7fc13e188ced810cd6a266f5bd9ad.jpg)  
Fig. 12. The delay fairness of 12 satellites among different algorithms. (the proposed BHPA-LBDP with $\alpha = \beta = 0 . 5 )$ .

4) Performance of Delay Fairness: Fig. 11 illustrates the relationship between the delay fairness of various methods and the total traffic demand. Fig. 12 shows the average queuing delay among different satellites for the five algorithms.

With the increase in total traffic demand, delay fairness improves for all methods, as the limited beam resources are insufficient to handle the excessive traffic, resulting queue congestion. Throughout this process, the queueing delay of intelligent BH algorithms (BHPA-LBDP, FPA, and DPA) remains consistently lower than that of the random BH algorithm. Our proposed BHPA-LBDP algorithm also maintains a lowest queue delay. Compared to the RBH-FP, RBH-DP, FPA, and DPA algorithms, the average queue delay is reduced by 46%, 43.23%, 10.8%, and 20.2%, respectively. Additionally, comparing the three algorithms, i.e., BHPA-LBDP, FPA, and DPA, reveals that PA decision-making based on actual channel information on the satellite has significant advantages in improving overall performance.

## VI. CONCLUSION

This paper investigates the coordinated BH and PA problem in multi-beam LEO satellite constellations to align limited satellite resources with uneven service demands. Initially, a digital-twin-based framework for coordinated BH and resource optimization among multiple satellites is established. Acknowledging the NP-hard nature of the optimization task, the problem is decomposed into two subsidiary problems. First, leveraging the multiple coverage offered by LEO satellite constellations, cloud center is employed to select spatially isolated BH patterns for each satellite. This approach balances inter-satellite load demands, ensures equitable service provisioning, and mitigates interference. Second, PA is dynamically managed through a collaborative competitive mechanism among beams within each satellite, catering to real-time needs. Finally, simulations validate that this methodology outperforms existing BHPA schemes in terms of thoughput and delay fairness.

In the future, we aim to develop a comprehensive resource allocation strategy that integrates the optimization of BH, spectrum, time, and power resources to maximize long-term user data rates and minimize system power consumption. We will focus on algorithms that leverage the combination of digital twins and artificial intelligence to enable dynamic and intelligent management of onboard resources, ensuring optimal system performance in dynamic environments. Additionally, we plan to introduce intelligent prediction mechanisms to proactively identify and address potential interference and resource bottlenecks, thereby enhancing overall system efficiency and reliability. We anticipate that these improvements will significantly improve the effectiveness of our proposed joint BH and multi-dimensional resource allocation framework, creating a more efficient and energy-saving communication environment for LEO satellite networks.

## REFERENCES

[1] Q. Ouyang, N. Ye, J. Gao, A. Wang, and L. Zhao, “Joint in-orbit computation and communication for minimizing download time from LEO satellites,” IEEE Trans. Mobile Comput., vol. 23, no. 5, pp. 3950–3963, May 2024.

[2] R. Zhao, Y. Ran, J. Luo, and S. Chen, “Towards coverage-aware cooperative video caching in LEO satellite networks,” in Proc. GLOBECOM - IEEE Global Commun. Conf., Dec. 2022, pp. 1893–1898.

[3] J. Zhang et al., “Learning-assisted dynamic VNF selection and chaining for 6G satellite-ground integrated networks,” IEEE Trans. Veh. Technol., vol. 74, no. 1, pp. 1504–1519, Jan. 2025.

[4] Q. Ye, W. Shi, K. Qu, H. He, W. Zhuang, and X. Shen, “Joint RAN slicing and computation offloading for autonomous vehicular networks: A learning-assisted hierarchical approach,” IEEE Open J. Veh. Technol., vol. 2, pp. 272–288, 2021.

[5] T. Chen et al., “Learning-based computation offloading for IoRT through Ka/Q-band satellite-terrestrial integrated networks,” IEEE Internet Things J., vol. 9, no. 14, pp. 12056–12070, Jul. 2022.

[6] G. Xu, F. Tan, Y. Ran, Y. Zhao, and J. Luo, “Joint beam-hopping scheduling and coverage control in multibeam satellite systems,” IEEE Wireless Commun. Lett., vol. 12, no. 2, pp. 267–271, Feb. 2023.

[7] J. P. Choi and V. W. S. Chan, “Optimum power and beam allocation based on traffic demands and channel conditions over satellite downlinks,” IEEE Trans. Wireless Commun., vol. 4, no. 6, pp. 2983–2993, Nov. 2005.

[8] J. Lei and M. N. Vázquez-Castro, “Multibeam satellite frequency/time duality study and capacity optimization,” J. Commun. Netw., vol. 13, no. 5, pp. 472–480, Oct. 2011.

[9] Y. Su, Y. Liu, Y. Zhou, J. Yuan, H. Cao, and J. Shi, “Broadband LEO satellite communications: Architectures and key technologies,” IEEE Wireless Commun., vol. 26, no. 2, pp. 55–61, Apr. 2019.

[10] J. Zhu, Y. Sun, and M. Peng, “Timing advance estimation in low Earth orbit satellite networks,” IEEE Trans. Veh. Technol., vol. 73, no. 3, pp. 4366–4382, Mar. 2024.

[11] S. Yuan, Y. Sun, and M. Peng, “Joint network function placement and routing optimization in dynamic software-defined satellite-terrestrial integrated networks,” IEEE Trans. Wireless Commun., vol. 23, no. 5, pp. 5172–5186, May 2024.

[12] V. D. Tuong, N.-N. Dao, W. Noh, and S. Cho, “Deep reinforcement learning-based hierarchical time division duplexing control for dense wireless and mobile networks,” IEEE Trans. Wireless Commun., vol. 20, no. 11, pp. 7135–7150, Nov. 2021.

[13] F. Li, K.-Y. Lam, M. Jia, K. Zhao, X. Li, and L. Wang, “Spectrum optimization for satellite communication systems with heterogeneous user preferences,” IEEE Syst. J., vol. 14, no. 2, pp. 2187–2191, Jun. 2020.

[14] Z. Lin, M. Lin, J.-B. Wang, T. de Cola, and J. Wang, “Joint beamforming and power allocation for satellite-terrestrial integrated networks with non-orthogonal multiple access,” IEEE J. Sel. Topics Signal Process., vol. 13, no. 3, pp. 657–670, Jun. 2019.

[15] P. Gu, R. Li, C. Hua, and R. Tafazolli, “Dynamic cooperative spectrum sharing in a multi-beam LEO-GEO co-existing satellite system,” IEEE Trans. Wireless Commun., vol. 21, no. 2, pp. 1170–1182, Feb. 2022.

[16] T. S. Abdu, S. Kisseleff, E. Lagunas, and S. Chatzinotas, “Flexible resource optimization for GEO multibeam satellite communication system,” IEEE Trans. Wireless Commun., vol. 20, no. 12, pp. 7888–7902, Dec. 2021.

[17] D. Zhou, M. Sheng, Y. Wang, J. Li, and Z. Han, “Machine learningbased resource allocation in satellite networks supporting Internet of Remote Things,” IEEE Trans. Wireless Commun., vol. 20, no. 10, pp. 6606–6621, Oct. 2021.

[18] Y. Yuan, L. Lei, T. X. Vu, Z. Chang, S. Chatzinotas, and S. Sun, “Adapting to dynamic LEO-B5G systems: Meta-critic learning based efficient resource scheduling,” IEEE Trans. Wireless Commun., vol. 21, no. 11, pp. 9582–9595, Nov. 2022.

[19] L. Yin, R. Yang, Y. Yang, L. Deng, and S. Li, “Beam pointing optimization based downlink interference mitigation technique between NGSO satellite systems,” IEEE Wireless Commun. Lett., vol. 10, no. 11, pp. 2388–2392, Nov. 2021.

[20] M. Takahashi, Y. Kawamoto, N. Kato, A. Miura, and M. Toyoshima, “DBF-based fusion control of transmit power and beam directivity for flexible resource allocation in HTS communication system toward B5G,” IEEE Trans. Wireless Commun., vol. 21, no. 1, pp. 95–105, Jan. 2022.

[21] A. Wang, L. Lei, E. Lagunas, A. I. Pérez-Neira, S. Chatzinotas, and B. Ottersten, “Joint optimization of beam-hopping design and NOMAassisted transmission for flexible satellite systems,” IEEE Trans. Wireless Commun., vol. 21, no. 10, pp. 8846–8858, Oct. 2022.

[22] X. Hu, Y. Zhang, X. Liao, Z. Liu, W. Wang, and F. M. Ghannouchi, “Dynamic beam hopping method based on multi-objective deep reinforcement learning for next generation satellite broadband systems,” IEEE Trans. Broadcast., vol. 66, no. 3, pp. 630–646, Sep. 2020.

[23] S. D. Okegbile, J. Cai, J. Wu, J. Chen, and C. Yi, “A prediction-enhanced physical-to-virtual twin connectivity framework for human digital twin,” IEEE Trans. Cognit. Commun. Netw., early access, Dec. 17, 2024, doi: 10.1109/TCCN.2024.3519331.

[24] Y. Yang et al., “Dynamic human digital twin deployment at the edge for task execution: A two-timescale accuracy-aware online optimization,” IEEE Trans. Mobile Comput., vol. 23, no. 12, pp. 12262–12279, Dec. 2024.

[25] Q. Zhang, Y. Yang, C. Yi, S. D. Okegbile, and J. Cai, “Energy- and cost-aware offloading of dependent tasks with edge-cloud collaboration for human digital twin,” IEEE Internet Things J., vol. 11, no. 17, pp. 29116–29131, Sep. 2024.

[26] S. D. Okegbile, J. Cai, J. Chen, and C. Yi, “A reputation-enhanced shard-based Byzantine fault-tolerant scheme for secure data sharing in zero trust human digital twin systems,” IEEE Internet Things J., vol. 11, no. 12, pp. 22726–22741, Dec. 2024.

[27] J. Zhao, X. Xiong, and Y. Chen, “Design and application of a network planning system based on digital twin network,” IEEE J. Radio Freq. Identif., vol. 6, pp. 900–904, 2022.

[28] M. Jafari, A. Kavousi-Fard, T. Chen, and M. Karimi, “A review on digital twin technology in smart grid, transportation system and smart city: Challenges and future,” IEEE Access, vol. 11, pp. 17471–17484, 2023.

[29] D. Han et al., “Two-timescale learning-based task offloading for remote IoT in integrated satellite-terrestrial networks,” IEEE Internet Things J., vol. 10, no. 12, pp. 10131–10145, Jun. 2023.

[30] M. Vaezi et al., “Digital twins from a networking perspective,” IEEE Internet Things J., vol. 9, no. 23, pp. 23525–23544, Dec. 2022.

[31] Z. Ji, S. Wu, and C. Jiang, “Cooperative multi-agent deep reinforcement learning for computation offloading in digital twin satellite edge networks,” IEEE J. Sel. Areas Commun., vol. 41, no. 11, pp. 3414–3429, Nov. 2023.

[32] W. Liu, F. Tian, Z. Jiang, G. Li, and Q. Jiang, “Beam-hopping based resource allocation algorithm in LEO satellite network,” in Proc. Space Inf. Netw., Jan. 2019, pp. 113–123.

[33] Z. Lin, Z. Ni, L. Kuang, C. Jiang, and Z. Huang, “Multi-satellite beam hopping based on load balancing and interference avoidance for NGSO satellite communication systems,” IEEE Trans. Commun., vol. 71, no. 1, pp. 282–295, Jan. 2023.

[34] Z. Lin, Z. Ni, L. Kuang, C. Jiang, and Z. Huang, “NGSO satellites beam hopping strategy based on load balancing and interference avoidance for coexistence with GSO systems,” IEEE Commun. Lett., vol. 27, no. 1, pp. 278–282, Jan. 2023.

[35] L. Wang, X. Hu, S. Ma, S. Xu, and W. Wang, “Dynamic beam hopping of multi-beam satellite based on genetic algorithm,” in Proc. IEEE Intl Conf Parallel Distrib. Process. Appl., Big Data Cloud Comput., Sustain. Comput. Commun., Social Comput. Netw. (ISPA/BDCloud/SocialCom/SustainCom), Dec. 2020, pp. 1364–1370.

[36] L. Chen, E. Lagunas, S. Chatzinotas, and B. Ottersten, “Satellite broadband capacity-on-demand: Dynamic beam illumination with selective precoding,” in Proc. 29th Eur. Signal Process. Conf. (EUSIPCO), Dec. 2021, pp. 900–904.

[37] A. I. Aravanis, B. Shankar M. R., P.-D. Arapoglou, G. Danoy, P. G. Cottis, and B. Ottersten, “Power allocation in multibeam satellite systems: A two-stage multi-objective optimization,” IEEE Trans. Wireless Commun., vol. 14, no. 6, pp. 3171–3182, Jun. 2015.

[38] L. Chen et al., “Joint power allocation and beam scheduling in beam-hopping satellites: A two-stage framework with a probabilistic perspective,” IEEE Trans. Wireless Commun., vol. 23, no. 10, pp. 14685–14701, Oct. 2024.

[39] M. Takahashi, Y. Kawamoto, N. Kato, A. Miura, and M. Toyoshima, “Adaptive power resource allocation with multi-beam directivity control in high-throughput satellite communication systems,” IEEE Wireless Commun., vol. 8, no. 4, pp. 1248–1251, Aug. 2019.

[40] A. Wang, L. Lei, E. Lagunas, S. Chatzinotas, A. I. P. Neira, and B. Ottersten, “Joint beam-hopping scheduling and power allocation in NOMA-assisted satellite systems,” in Proc. IEEE Wireless Commun. Netw. Conf. (WCNC), Apr. 2021, pp. 1–6.

[41] X. Du, X. Hu, Y. Wang, and W. Wang, “Dynamic resource allocation for beam hopping satellites communication system: An exploration,” in Proc. IEEE Int. Conf. Trust, Secur. Privacy Comput. Commun. (TrustCom), Dec. 2022, pp. 1296–1301.

[42] Z. Shuang, Z. Xing, W. Peng, and W. Wenbo, “Joint beam scheduling and power optimization for beam hopping LEO satellite systems,” China Commun., vol. 21, no. 10, pp. 1–14, Oct. 2024.

[43] T. Li, R. Yao, Y. Fan, X. Zuo, and L. Jiang, “Multiobjective optimization for beam hopping and power allocation in dual satellite cooperative transmission networks,” IEEE Syst. J., vol. 17, no. 3, pp. 3870–3881, Mar. 2023.

[44] F. Tian, L. Huang, G. Liang, X. Jiang, S. Sun, and J. Ma, “An efficient resource allocation mechanism for beam-hopping based LEO satellite communication system,” in Proc. IEEE Int. Symp. Broadband Multimedia Syst. Broadcast. (BMSB), Jun. 2019, pp. 1–5.

[45] S. Shi, G. Li, Z. Li, H. Zhu, and B. Gao, “Joint power and bandwidth allocation for beam-hopping user downlinks in smart gateway multibeam satellite systems,” Int. J. Distrib. Sensor Netw., vol. 13, no. 5, May 2017, Art. no. 155014771770946, doi: 10.1177/1550147717709461.

[46] B. Mao, X. Zhou, J. Liu, and N. Kato, “Digital twin satellite networks toward 6G: Motivations, challenges, and future perspectives,” IEEE Netw., vol. 38, no. 1, pp. 54–60, Jan. 2024.

[47] Y. Gong, H. Yao, X. Liu, M. Bennis, A. Nallanathan, and Z. Han, “Computation and privacy protection for satellite-ground digital twin networks,” IEEE Trans. Commun., vol. 72, no. 9, pp. 5532–5546, Sep. 2024.

![](images/46253550446136dec0a947a6022b6902f64fe482f2f2b0d2a3969c1e9e67460c.jpg)

Jun Cai (Senior Member, IEEE) received the Ph.D. degree from the University of Waterloo, Canada, in 2004. From June 2004 to April 2006, he was with McMaster University, Canada, as a Natural Sciences and Engineering Research Council of Canada (NSERC) Post-Doctoral Fellow. From July 2006 to December 2018, he was with the Department of Electrical and Computer Engineering, University of Manitoba, Canada, where he was a Full Professor and the NSERC Industrial Research Chair. Since January 2019, he has been with the Department of

Electrical and Computer Engineering, Concordia University, Canada, as a Full Professor and the PERFORM Research Chair. His current research interests include digital twins, distributed learning, edge/fog computing, radio resource management, and performance analysis. He served as the General Chair for IEEE BSC 2023; the Technical Program Committee (TPC) Co-Chair for IEEE GreenCom 2018; and the Track/Symposium TPC Co-Chair for the IEEE VTC-Fall 2019, IEEE CCECE 2017, IEEE VTC-Fall 2012, IEEE Globecom 2010, and IWCMC 2008. He also served on the editorial board of IEEE TRANSACTIONS ON VEHICULAR TECHNOLOGY, IEEE INTERNET OF THINGS JOURNAL, IEEE Wireless Communications magazine, and IEEE ACCESS. He was appointed as the IEEE Vehicular Technology Society Distinguished Lecturer in 2024.

![](images/37f9c74fa1ef6ec8c9b6a6134a0a3fca941ade72fc341bfcf9376c82168c6e9b.jpg)

Jiangtao Luo (Senior Member, IEEE) received the B.S. degree from Nankai University, Tianjin, China, in 1993, and the Ph.D. degree from Chinese Academy of Sciences, Beijing, China, in 1998. From 2015 and 2016, he was a Visiting Scholar with the University of Hamburg, Hamburg, Germany, and the University of Southern California, Los Angeles, CA, USA. He is currently a Full Professor, a Ph.D. supervisor, and the Deputy Dean with the Electronic Information and Networking Research Institute, Chongqing University of Posts and Telecommuni-

cations, Chongqing, China. His main research interests include network data analysis, visual big data, and future internet architecture. He has authored or co-authored more than 150 papers and owned 30 patents in these fields. He was a recipient of Chinese State Award of Scientific and Technological Progress in 2011, Chongqing Provincial Award of Scientific and Technological Progress twice in 2007 and 2010, and Chongqing Science and Technology Award for Youth in 2010.

![](images/8c58be83b93fcf4b16f9a549a3cfa5442e51f2a964bd8d22e505746fb188303f.jpg)

![](images/8ef0920796b18cffa767f620591b9c6e990852aaa4d0a53459506cd9999d0052.jpg)  
Ruili Zhao (Student Member, IEEE) received the B.S. degree from Henan Normal University, Xinxiang, China, in 2015, and the M.S. degree from Chongqing University of Posts and Telecommunications, Chongqing, China, in 2018, where she is currently pursuing the Ph.D. degree. She was a Visiting Researcher at Concordia University, Montreal, QC, Canada, from December 2023 to December 2024. Her research interests include satellite communications, resource allocation, deep reinforcement learning, and digital twins.

Junpeng Gao (Student Member, IEEE) received the B.S. and M.S. degrees from Chongqing University of Posts and Telecommunications, Chongqing, China, in 2014 and 2018, respectively, where he is currently pursuing the Ph.D. degree. He was a Visiting Researcher at Concordia University, Montreal, QC, Canada, from December 2023 to December 2024. His research interests include wireless resource allocation and split learning.

![](images/2f2e84932f045a27b24cad5797142b96b3a427a533db856d67487592f762b8b0.jpg)

Yongyi Ran (Member, IEEE) received the B.S. and Ph.D. degrees from the University of Science and Technology of China, Hefei, China, in 2008 and 2014, respectively. From 2017 to 2018, he was a Post-Doctoral Research Associate with the University of Massachusetts at Lowell, Lowell, MA, USA. From 2019 to 2020, he was a Research Fellow with the Cloud Computing and Application Platform Group, Nanyang Technological University, Singapore. He is currently a Lecturer with Chongqing University of Posts and Telecommunications, Chongqing, China. His research interests include deep reinforcement learning, green data centers, network measurement, and intelligent satellite networks.
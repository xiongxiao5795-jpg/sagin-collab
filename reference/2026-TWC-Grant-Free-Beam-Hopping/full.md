# Beam-Hopping Pattern Design for Grant-Free Random Access in LEO Satellite Communications

Seunghyeon Jeon , Seonjung Kim , Student Member, IEEE, Gyeongrae Im, and Yo-Seb Jeon , Member, IEEE

Abstract—Increasing demand for massive device connectivity in underserved regions drives the development of advanced low Earth orbit (LEO) satellite communication systems. Beamhopping LEO systems without connection establishment provide a promising solution for achieving both demand-aware resource allocation and low access latency. However, integrating beam-hopping with grant-free random access presents unique challenges due to sporadic and unpredictable device activity, fundamentally differing from scheduled systems with deterministic resource allocation. This paper investigates beam-hopping pattern design for grant-free random access systems to dynamically allocate satellite resources according to traffic demands across serving cells. We formulate a binary optimization problem that maximizes the minimum successful transmission probability across cells, which captures performance in systems with unpredictable device activity. To solve this problem, we propose novel beam-hopping design algorithms that alternately enhance the collision avoidance rate to mitigate intra-cell collisions and the decoding success probability to manage inter-cell interference within an alternating optimization framework. Specifically, the algorithms employ a bisection method to optimize illumination allocation for each cell based on demand, while using the alternating direction method of multipliers (ADMM) to optimize beam-hopping patterns for maximizing decoding success probability. Furthermore, we enhance the ADMM by replacing the strict binary constraint with two equivalent continuous-valued constraints. Simulation results demonstrate the superiority of the proposed algorithms compared to other beam-hopping methods and verify robustness in managing traffic demand imbalance.

Index Terms—Beam-hopping, low earth orbit (LEO) satellite, multi-beam satellite, grant-free random access, alternative optimization.

## I. INTRODUCTION

ATELLITE communication has gained significant atten-S tion as a promising solution for providing extensive coverage and ubiquitous connectivity in next-generation wireless networks [1]. Recent advancements in reusable launch systems and decreasing satellite manufacturing costs have made satellite deployment more economically viable, accelerating interest in this technology. While advanced broadband services are available in some regions, vast areas remain underserved due to harsh environmental conditions and high deployment costs. Satellite communication can provide connectivity to unserved regions such as deserts, forests, maritime areas, and polar regions [2] and offers reliable communication services during catastrophic situations, including earthquakes, wildfires, and warfare. Despite its promise, satellite communication is often constrained by hardware limitations, which restrict both transmission power and onboard processing capabilities [3]. Moreover, traffic demand fluctuates across different regions and time periods, necessitating adaptive resource management to maintain service quality. To address these challenges, multi-beam satellites equipped with analog beam steering techniques have been widely adopted [4]. These systems enable multiple spot beam generation to serve different regions simultaneously, offering a balance between coverage flexibility and hardware complexity [5]. However, such systems typically rely on static beam allocation, which fails to adjust to real-time traffic variations, causing resource inefficiencies.

Beam-hopping has emerged as a dynamic resource allocation technique that enhances the adaptability of multi-beam satellite systems by flexibly distributing resources according to varying traffic demands [6]. Unlike conventional multi-beam systems that provide uniform coverage, beam-hopping selectively illuminates specific cells during each time slot based on patterns designed to accommodate non-uniform traffic distributions. This approach enables satellites to allocate more time slots to high-demand areas while providing less frequent service to sparsely populated regions. Such adaptability is particularly crucial for LEO satellites, as their rapid orbital motion induces significant variations in traffic demand within their coverage footprint, necessitating dynamic adjustments [7]. Moreover, beam-hopping offers substantial hardware and cost advantages. By illuminating only a subset of cells at any given time, satellites can serve large geographic areas using limited active transceiver chains. This efficient hardware utilization facilitates satellite miniaturization, reduces power consumption, and lowers operational costs, which are critical for LEO satellite systems. Due to these advantages, beamhopping has been successfully implemented in commercial satellite systems [5].

Satellite communication has recently evolved to offer direct-to-cell services for handheld devices and support for growing IoT connectivity demand. For instance, Starlink has commercialized direct-to-cell services in the United States and New Zealand, with plans to provide IoT services [8]. However, due to the high satellite altitude and expansive coverage areas, the number of supported devices significantly exceeds that of terrestrial networks, necessitating massive connectivity support [9]. Additionally, satellites experience long propagation delays due to large distances to the ground (e.g., 2-10 ms oneway propagation delay from LEO satellites). Consequently, conventional grant-based transmission becomes inefficient, as the overhead of the handshaking procedure increases due to both massive connectivity and long propagation delays.

Grant-free random access offers a promising solution to address these challenges [10]. In grant-free systems, devices transmit packets without prior resource requests whenever they have data to send. This technique eliminates handshaking phases, allowing pilot and data signals to be transmitted simultaneously without requiring dedicated radio resources. By removing the multi-step connection establishment process, grant-free access reduces latency, which is particularly critical in satellite systems where long propagation delays make handshaking procedures inefficient [11]. Furthermore, the elimination of dedicated signaling overhead enables the system to accommodate a massive number of devices efficiently, as devices only consume resources when they have data to transmit rather than maintaining persistent connections. Motivated by these advantages, prior studies have explored integrating grant-free random access into satellite communications [12].

While these prior studies demonstrate the potential of grant-free random access in satellite communications, these approaches primarily rely on single-beam satellites or fully digital beamforming architectures, which face practical limitations due to hardware complexity and processing constraints. Moreover, no prior work has addressed integrating beamhopping with grant-free random access, as existing beamhopping techniques face three fundamental challenges when applied to grant-free systems. First, grant-free systems involve sporadic and unpredictable device activity, fundamentally differing from scheduled systems with deterministic resource allocation. Second, this unpredictability shifts the performance metric from traditional rate-centric measures used in prior beam-hopping studies to success transmission probability, which better captures system performance under random access conditions. Third, the beam-hopping pattern must manage not only inter-cell interference but also intra-cell collisions that occur when multiple devices randomly select the same resources. To address this gap, this paper presents a novel beam-hopping pattern design for LEO satellite systems with grant-free random access.

## A. Related Works

Beam-hopping techniques have demonstrated potential to enhance system performance in both downlink [6] and uplink [13] scenarios. For example, it has been reported that beam-hopping achieves superior performance compared to multi-color frequency reuse when traffic demand is highly imbalanced, while maintaining competitive performance under uniform traffic conditions [14]. Despite this advantage, optimizing beam-hopping patterns remains challenging due to the integer programming formulation. To address this, numerous studies have developed algorithms that dynamically adapt to non-uniform traffic demands across cells. Early work employed a genetic algorithm [15], while reinforcement learning has been applied given its ability to handle binaryconstrained optimization [16]. Beam-hopping has also been explored in various communication system configurations. For instance, its potential benefits in non-orthogonal multiple access (NOMA) scenarios were analyzed in [17]. To address the limited coverage of individual LEO satellites, beam patterns of multiple satellites were jointly scheduled to mitigate both inter-beam and inter-satellite interference [18]. However, no studies have addressed integrating beam-hopping with grant-free random access, despite its potential for massive connectivity in satellite networks.

To support a large number of remote devices in satellite communication, grant-free random access has garnered significant research attention. Several studies have focused on designing device activity detection algorithms that integrate channel estimation and data detection [19], [20], [21], [22]. Specifically, in [19] and [20], compressed sensingbased receivers were proposed for joint device detection and channel estimation. In [21] and [22], orthogonal timefrequency-space (OTFS) modulation was considered, which leverages signal sparsity in the delay-Doppler domain. Access control and resource allocation for satellite random access have also been studied to accommodate the unique characteristics of satellite communication. In [23], a multi-satellite random access protocol was proposed to maximize throughput while minimizing collision rates by employing a multi-agent reinforcement learning model to select serving satellites. In [24], frequency channel allocation and access probabilities were optimized based on device traffic prediction. However, these prior works exhibit limitations due to reliance on singlebeam configurations. This approach limits system capacity by preventing spatial frequency reuse and adapting to varying traffic demands, causing resource inefficiency. While some works consider multi-beam systems to address these issues, they often depend on fully digital beamforming architectures. These approaches, requiring dedicated a radio frequency (RF) chain for each antenna element, face practical limitations in scalability, cost, and power consumption [25], making them challenging to implement in large-scale satellite systems.

## B. Our Contributions

In this paper, we investigate beam-hopping pattern design for multi-beam LEO satellite systems employing grant-free random access. Specifically, we propose novel beam-hopping pattern design methods that effectively manage inter-cell interference and mitigate collision risks inherent to grant-free random access scenarios where device distribution within the satellite coverage area is imbalanced. The main contributions of this paper are summarized as follows:

• We formulate a beam-hopping pattern design problem for multi-beam LEO satellite systems operating with grant-free random access. Unlike existing beam-hopping studies focusing on data rate optimization, our objective is to maximize the minimum successful transmission probability across serving cells, which is the paramount indicator for systems with sporadic and unpredictable device activity. This formulation rigorously accounts for the inherent randomness of grant-free transmissions and the limited satellite beam capacity by characterizing success probability through collision avoidance and decoding success metrics.

• We propose novel beam-hopping pattern design algorithms based on alternating optimization (AO), tailored specifically for multi-beam LEO satellite systems with grant-free random access. A key innovation of our approach is the introduction of an auxiliary variable that enables the decoupled optimization of two critical performance metrics: the collision avoidance rate and the decoding success probability. While the collision avoidance rate can be efficiently maximized using a bisection method, optimizing the decoding success probability is significantly more challenging due to the presence of binary decision variables. To overcome this challenge, we develop alternating direction method of multipliers (ADMM) methods which manage the binary constraint either through simple rounding operations or by applying an $\ell _ { 2 } { \mathrm { - } } \mathsf { b o x }$ constraint.

Through extensive simulations, we demonstrate the superiority of the proposed beam-hopping pattern design algorithms over existing benchmarks. Our results confirm that the proposed algorithms achieve a balance between overall performance and fairness. Furthermore, we analyze the impact of varying scales of satellite systems, showing the robustness of the proposed algorithms.

## II. SYSTEM MODEL

## A. Communication Scenario

Consider a LEO satellite communication system with grantfree random access, where the system consists of multi-beam satellites with beam-hopping capabilities. In this scenario, the Earth is gridded into hexagonal cells following the discrete global grid system (DGGS), and the satellite serves a region consisting of $N _ { c }$ cells, indexed by $\mathcal { N } _ { c } \ \triangleq \ \{ 1 , 2 , \dots , N _ { c } \}$ Each cell $i \in \mathcal { N } _ { c }$ contains $N _ { i }$ single-antenna devices. In this work, grant-free random access is adopted, where devices in each cell transmit data directly to the satellite without establishing any connections. Most devices remain inactive, while only those with data to transmit become active. The activation probability of each device in cell $i \in \mathcal { N } _ { c } .$ , denoted by $\alpha _ { i } ,$ varies across cells and can be inferred by the satellite based on historical records. Specifically, $\alpha _ { i }$ accounts for the aggregate transmission probability including traffic demand dynamics and retransmissions induced by backoff strategies or access control protocols such as access class barring (ACB). Devices are assumed to have a global navigation satellite system (GNSS); thereby, location reports during registration provide the information of $N _ { i }$ to the satellite.

Multi-beam satellites generate $N _ { b }$ beams simultaneously, illuminating only a subset of the $N _ { c }$ cells (i.e., $N _ { b } < N _ { c } )$ .

To enhance spectrum utilization, each beam employs full frequency reuse, leveraging the entire available bandwidth while causing inter-beam interference in neighboring cells. Beam illumination patterns represent the illuminated cells at each time slot and are adjusted dynamically over a beam-hopping window $T _ { w } ,$ , which is divided into $N _ { s l o t }$ time slots of duration $T _ { s l o t } = T _ { w } / N _ { s l o t }$ . Each time slot is indexed by $t \in \mathcal { N } _ { s l o t } \triangleq$ $\{ 1 , 2 , \dots , N _ { s l o t } \}$ . The beam illumination pattern for time slot t is denoted as $\mathbf { x } ^ { t }$ , where $\mathbf { x } ^ { t } = [ x _ { 1 } ^ { t } , x _ { 2 } ^ { t } , \ldots , x _ { N _ { c } } ^ { t } ] ^ { \mathsf { T } } \in \{ 0 , 1 \} ^ { N _ { c } }$ and $x _ { i } ^ { t } = 1$ indicates that cell i is illuminated at time slot t. Then, the beam illumination patterns across the beam-hopping window are represented by a beam-hopping pattern matrix X defined as $\mathbf { X } \doteq \left[ \mathbf { x } ^ { 1 } , \mathbf { x } ^ { 2 } , \ldots , \mathbf { x } ^ { N _ { s l o t } } \right]$

The beam-hopping framework for grant-free random access is illustrated in Fig. 1. Before the beam-hopping window begins, the satellite broadcasts a control signal containing the beam-hopping pattern and synchronization information to all served cells. Propagation delay is assumed to be compensated by employing a time-advance technique based on the synchronization information. When a device is active, it randomly selects one of the time slots allocated to its cell, where the device is located, and transmits its packet within one of the resource blocks for the selected time slot. Based on its beam-hopping pattern, the satellite illuminates designated cells, receives signals from devices within those cells, checks for collisions, and decodes messages. For resource modeling, let $N _ { R }$ be the number of available resource blocks per time slot, which are orthogonally divided. Active devices choose one of the resource blocks, which become available only if the cell is illuminated $( \mathrm { i . e . , } x _ { i } ^ { t } = 1 )$ within a given time slot of the beam-hopping window. Then, the probability that a device in cell i is active and chooses a given resource block from the total available resource blocks within the entire beam-hopping window is given by $\begin{array} { r } { \alpha _ { i } / \left( N _ { R } \sum _ { t = 1 } ^ { N _ { s l o t } } x _ { i } ^ { t } \right) } \end{array}$ . The number of active devices transmitting on a given resource block over the entire beam-hopping window follows a binomial distribution given by

$$
k _ {i} \sim \text { Bino } \left(N _ {i}, \frac {\alpha_ {i}}{N _ {R} \sum_ {t = 1} ^ {N _ {s l o t}} x _ {i} ^ {t}}\right).\tag{1}
$$

Due to the high Doppler shift in LEO satellite communications, the channel between each device and the satellite has a short coherence time, making instantaneous channel state information (iCSI) unavailable in practical systems. Instead, slowly-varying statistical CSI (sCSI) is assumed to be available at the satellite, which includes average received power and angles between the satellite and the devices. The average channel gain between the beam illuminating cell i and the device in cell j is given by

$$
g _ {i j} = \frac {G _ {t} G _ {r} (\theta_ {i j})}{(4 \pi d _ {j} / \lambda) ^ {2}},\tag{2}
$$

where $G _ { t }$ is a transmit antenna gain of devices, $G _ { r } ( \theta )$ is the satellite’s received antenna gain, $d _ { j }$ represents the distance between the satellite and cell $j$ , and $\theta _ { i j }$ is the angle of arrival (AoA) at the satellite illuminating cell i from a device in cell $j .$ For simplicity, devices within each cell are assumed to experience the same channel gain.

![](images/456d3d0644271bbe75d736c30907f9a51a72d8738e9382b750b051aab60b9cc1.jpg)  
Fig. 1. Overview of a LEO satellite communication system with grant-free random access, featuring a satellite equipped with beam-hopping capabilities.

Remark 1: In this work, we assume each active device transmits a packet of equal size. This uniform packet size assumption is consistent with data transmission in massive connectivity scenarios where payloads typically fit within a single packet size, an assumption widely adopted in IoT networks. When data exceeds a single packet, it can be transmitted across multiple beam-hopping windows. For significantly large data, hybrid schemes combining conventional grant-based transmission and grant-free transmission can be employed [26], to which our optimization framework remains applicable.

## B. Traffic Demand Model

The distribution of traffic demands plays a crucial role in designing beam-hopping patterns, as it guides the allocation of beam resources to prioritize high-demand regions and dynamically adapt to diverse traffic conditions across urban, rural, and maritime scenarios. While scenarios with relatively uniform traffic can be adequately modeled using uniform or Poisson distributions, realistically modeling high-contrast demand scenarios remains challenging. Population datasets naturally exhibit strong spatial variation, often covering both densely populated (e.g., urban) and sparsely populated (e.g., rural) areas within a satellite’s coverage footprint. However, publicly available datasets are limited and primarily focused on geostationary satellite systems, making them unsuitable for LEO satellite studies. To address this gap, we construct a dedicated population dataset tailored specifically for LEO satellite systems. Based on this dataset, we propose a population-aware traffic demand model that effectively captures realistic spatial demand variations for LEO satellite systems.

To facilitate the cell-based modeling, we use the H3 DGGS developed by Uber, which partitions the Earth’s surface into hexagonal cells [27]. H3’s seamless grid structure and hierarchical cell sizes make it particularly suitable for LEO satellite applications. At resolution level 4, H3 divides the Earth into 288,122 cells, each with an average radius of 23.73 km, which represents an appropriate size for LEO satellite beams.<sup>1</sup>Additionally, its open-source availability enhances its utility in this study.

<sup>1</sup>The chosen H3 resolution aligns with 3GPP documents [28] for LEO satellites, which specify a beam diameter of approximately 50 km (25 km radius) and 3dB beamwidth around 4.41<sup>◦</sup>.

We consider two primary scenarios for modeling satellite communication demand. The first is ubiquitous communication, where satellites provide connectivity in remote areas such as mountains, deserts, oceans, and polar regions. The demand in this scenario follows a uniform distribution, modeled as $u _ { i } \sim \mathcal { U } ( 0 . 5 , 1 . 5 )$ . The second is population-centric communication, where communication demand is determined by the population density of each cell. We use GPWv4 population data provided by NASA’s SEDAC [29], which maps estimated 2020 population distributions onto a spherical grid. This data is then remapped to H3 cells and yields the estimated population of cell i denoted as $P _ { i }$ . The demand $p _ { i }$ for the second scenario is set as $p _ { i } = P _ { i } ^ { \beta } / P _ { a v g }$ , where $\beta$ is a population scaling factor with $0 \leq \beta \leq 1$ , and $P _ { \mathrm { a v g } }$ is the average population across cells.

In satellite communications, traffic demand partially follows the population distributions while other portion contribute independently of population. Therefore, we propose a hybrid traffic demand model, in which the ubiquitous and populationcentric demand models are linearly combined as follows:

$$
N _ {i} = N _ {a v g} (\eta u _ {i} + (1 - \eta) p _ {i}),\tag{3}
$$

where $N _ { a v g }$ indicates the average traffic demand of cells and $\eta \in [ 0 , 1 ]$ adjusts the weight of the ubiquitous scenario relative to the population-centric scenario. When $\eta = 1$ , the model accounts solely for the ubiquitous scenario, while when $\eta = 1$ the model becomes purely population-centric.

## III. PROBLEM FORMULATION FOR BEAM-HOPPING PATTERN DESIGN

In this section, we formulate a beam-hopping pattern design problem for the LEO satellite communication system with grant-free random access described in Sec. II. The formulation aims to maximize the minimum success transmission probability across all cells, while considering the satellite’s beam generation capacity.

## A. Success Transmission Probability

In the system described in Sec. II, successful transmission is guaranteed when collisions are avoided and the received signals are decoded without error. These two events are statistically independent, implying that the probability of successful transmission can be represented<sup>2</sup> as the product of the collision avoidance rate and decoding success probability. Each factor can be characterized as described below.

1) Collision Avoidance Rate: In the grant-free random access scenario, each active device randomly selects one of the assigned time slots and resource blocks, as described in Sec. II. Collisions occur when multiple devices in the same cell select the same resource block in the same time slot for access. We define the collision avoidance rate $P _ { a , i } \in [ 0 , 1 ]$ at cell $i \in \mathcal { N } _ { c }$ as the probability that a transmitting device successfully avoids collision with other devices in the same cell. Specifically, for a device transmitting in cell i, collision is avoided when none of the other $( N _ { i } - 1 )$ devices in the same cell select the same resource block in the same time slot. Following the derivation presented in [30], the collision avoidance rate at cell is given by

$$
P _ {a, i} (\mathbf {x} _ {i}) = \left(1 - \frac {\alpha_ {i}}{N _ {R} \sum_ {t = 1} ^ {N _ {s l o t}} x _ {i} ^ {t}}\right) ^ {N _ {i} - 1},\tag{4}
$$

where $\mathbf { x } _ { i } = [ x _ { i } ^ { 1 } , x _ { i } ^ { 2 } , \cdots , x _ { i } ^ { N _ { s l o t } } ] ^ { \top }$ represents the beam-hopping pattern for cell i.

2) Decoding Success Probability: Even when devices access satellites without collisions, packet decoding may fail due to inter-beam interference and high pathloss. These are captured by assuming that the packets are successfully decoded only when the signal-to-noise-plus-interference ratio (SINR), including the inter-beam interference effects, exceeds a threshold $\gamma _ { t h } > 0$ . Then, the decoding success probability is expressed as

$$
= \frac {1}{\sum_ {t ^ {\prime} = 1} ^ {N _ {s l o t}} x _ {i} ^ {t ^ {\prime}}} \sum_ {t = 1} ^ {N _ {s l o t}} x _ {i} ^ {t} \mathbb {P} \left[ \frac {g _ {i i}}{\sum_ {j \neq i} x _ {j} ^ {t} k _ {j} g _ {i j} + \rho^ {- 1}} > \gamma_ {t h} \right],\tag{5}
$$

where $\mathbb { P } [ \cdot ]$ denotes the probability function and $\rho$ is the signal-to-noise ratio (SNR) of the system. The inter-beam interference $\textstyle \sum _ { j \neq i } x _ { j } ^ { t } k _ { j } g _ { i j }$ sums interference from all other active cells, determined by the beam indicators $\{ x _ { j } ^ { t } \}$ , the random numbers of active devices $\{ k _ { j } \}$ , and the average channel gains $\{ g _ { i j } \}$ . The beam indicators $\{ x _ { j } ^ { t } \}$ are intertwined with this inter-beam interference, as the interference at one cell depends on the beam indicators $\{ x _ { j } ^ { t } \}$ for all other cells.

Unlike inter-beam interference, intra-cell interference, which occurs when multiple devices within the same cell transmit on the same resource, is not accounted for the decoding success probability but is instead captured solely by the collision avoidance rate $P _ { a , i }$ . This is because devices in the same cell are typically at similar distances from the highaltitude satellite, resulting in received signals with comparable power levels. Consequently, the receiver is unable to distinguish and decode any individual signal, leading to collisions that prevent successful transmission for all involved devices. As a result, only collision-free transmissions are considered for decoding, and their SINRs are primarily affected by interbeam interference.

## B. Problem Formulation

Analysis in Sec. III-A reveals that the success transmission probability for cell $i ,$ given beam-hopping pattern matrix X, is characterized as $P _ { s u c , i } ( \mathbf { X } ) = P _ { a , i } ( \mathbf { x } _ { i } ) P _ { d , i } ( \mathbf { X } )$ , which is the product of collision avoidance rate $P _ { a , i } ( \mathbf { x } _ { i } )$ and decoding success probability $P _ { d , i } ( \mathbf { X } )$ . Using this result, we formulate a beam-hopping pattern design problem to determine the beam-hopping pattern matrix that maximizes the minimum success transmission probability across all cells, considering the satellite’s beam generation capacity. The optimization problem is given below.

$$
\mathcal {P} _ {0}: \max _ {\mathbf {X}} \min _ {i \in \mathcal {N} _ {c}} P _ {s u c, i} (\mathbf {X})\tag{6a}
$$

$$
\mathrm{s.t.} P _ {s u c, i} (\mathbf {X}) = P _ {a, i} (\mathbf {x} _ {i}) P _ {d, i} (\mathbf {X}), \forall i \in \mathcal {N} _ {c},\tag{6b}
$$

$$
\sum_ {i \in \mathcal {N} _ {c}} x _ {i} ^ {t} \leq N _ {b}, \forall t \in \mathcal {N} _ {s l o t},\tag{6c}
$$

$$
x _ {i} ^ {t} \in \{0, 1 \}, \forall i \in \mathcal {N} _ {c}, \forall t \in \mathcal {N} _ {s l o t},\tag{6d}
$$

$$
\sum_ {t = 1} ^ {N _ {s l o t}} x _ {i} ^ {t} \geq 1, \forall i \in \mathcal {N} _ {c}.\tag{6e}
$$

In the above problem, the constraint in (6c) limits the available number of beams because the satellite can illuminate at most $N _ { b }$ cells simultaneously. The constraint in (6d) restricts beam illumination indicators $\ v x _ { i } ^ { t }$ to binary values, and the constraint in (6e) ensures that each cell $i \in \mathcal { N } _ { c }$ is illuminated at least once within the beam-hopping window.

## IV. PROPOSED BEAM-HOPPING PATTERN DESIGN ALGORITHM

In this section, we propose a beam-hopping pattern design algorithm that employs an AO approach to solve the optimization problem $\mathcal { P } _ { 0 }$ formulated in Sec. III-B.

## A. Reformulation of Optimization Problem

Directly solving the problem $\mathcal { P } _ { 0 }$ is challenging, as it is non-convex and NP-hard due to intractable expressions in the decoding success probability $P _ { d , i } ( \mathbf { X } )$ and the binary constraint. The intractability of $P _ { d , i } ( \mathbf { X } )$ in (5) arises from its inter-beam interference term, which is a weighted sum of independent binomial random variables $\{ k _ { j } \}$ . This makes the objective function stochastic and lacks simple closed-form expressions. To make the problem tractable, we introduce a lower bound on the decoding success probability via the Markov inequality. Specifically, the SINR condition from (5) is rewritten as an inequality on the non-negative random interference term $\begin{array} { r } { Z _ { t } ~ = ~ \sum _ { j \neq i } x _ { j } ^ { t } k _ { j } g _ { i j } } \end{array}$ . We then apply the Markov inequality in the form $\begin{array} { r } { \overline { { \mathbb { P } } } ( Z _ { t } ~ < ~ a ) ~ \geq ~ 1 - \frac { \mathbb { E } [ Z _ { t } ] } { a } } \end{array}$ where the expectation $\mathbb { E } [ Z _ { t } ]$ is calculated using properties of the binomial random variable $k _ { j }$ defined in (1). This approximation simplifies the optimization by replacing intractable probabilistic terms with tractable analytical expressions. Based on the above strategy, we derive a lower bound of $P _ { d , i } ( \mathbf { X } )$ as follows:

$$
\begin{array}{l} P _ {d, i} (\mathbf {X}) \\ \geq \frac {1}{\sum_ {t ^ {\prime} = 1} ^ {N _ {s l o t}} x _ {i} ^ {t ^ {\prime}}} \sum_ {t = 1} ^ {N _ {s l o t}} x _ {i} ^ {t} \left(1 - \sum_ {j \neq i} \frac {x _ {j} ^ {t} g _ {i j} N _ {j} \alpha_ {j}}{\sum_ {t ^ {\prime} = 1} ^ {N _ {s l o t}} x _ {j} ^ {t ^ {\prime}} N _ {R} \left(\frac {g _ {i i}}{\gamma_ {t h}} - \rho^ {- 1}\right)}\right) \\ = 1 - \sum_ {t = 1} ^ {N _ {s l o t}} \sum_ {j \neq i} \frac {x _ {i} ^ {t} x _ {j} ^ {t} g _ {i j} N _ {j} \alpha_ {j}}{b _ {i} b _ {j} N _ {R} \left(\frac {g _ {i i}}{\gamma_ {t h}} - \rho^ {- 1}\right)} \triangleq P _ {d, i} ^ {\text {low}} (\mathbf {X}), \end{array} \tag {7}
$$

where $\begin{array} { r } { b _ { i } ~ = ~ \sum _ { t = 1 } ^ { N _ { s l o t } } x _ { i } ^ { t } } \end{array}$ denotes the total number of beam illuminations allocated to cell i and $\rho$ is the SNR of the system. Introducing a new notation $b _ { i }$ allows rewriting the collision avoidance rate $P _ { a , i } ( \mathbf { x } _ { i } )$ as a function of $b _ { i }$ as follows:

$$
P _ {a, i} (b _ {i}) = \left(1 - \frac {\alpha_ {i}}{N _ {R} b _ {i}}\right) ^ {N _ {i} - 1}.\tag{8}
$$

From (7) and (8), we determine the lower bound of the success transmission probability for cell i, given by

$$
P _ {s u c, i} (\mathbf {X}) \geq P _ {s u c, i} ^ {l o w} (\mathbf {X}, \mathbf {b}) = P _ {a, i} (b _ {i}) P _ {d, i} ^ {l o w} (\mathbf {X}),\tag{9}
$$

where $\mathbf { b } ~ = ~ [ b _ { 1 } , \cdots , b _ { N _ { c } } ] ^ { \mathsf { T } }$ . Using this lower bound, we reformulate problem $\mathcal { P } _ { 0 } .$ , which now aims at maximizing the lower bound:

$$
\mathcal {P} _ {1}: \max _ {\mathbf {X}, \mathbf {b}} \min _ {i \in \mathcal {N} _ {c}} P _ {s u c, i} ^ {l o w} (\mathbf {X}, \mathbf {b})\tag{10a}
$$

$$
\mathrm{s.t.} P _ {s u c, i} ^ {l o w} (\mathbf {X}, \mathbf {b}) = P _ {a, i} (b _ {i}) P _ {d, i} ^ {l o w} (\mathbf {X}), \forall i \in \mathcal {N} _ {c},\tag{10b}
$$

$$
b _ {i} = \sum_ {t = 1} ^ {N _ {s l o t}} x _ {i} ^ {t}, \forall i \in \mathcal {N} _ {c},\tag{10c}
$$

$$
b _ {i} \geq 1, \forall i \in \mathcal {N} _ {c},\tag{10d}
$$

$$
(6 \mathrm{d}), (6 \mathrm{e}).\tag{10e}
$$

The reformulation in (10) clearly shows that variables X and b are loosely intertwined. Motivated by this, we employ an AO approach to solve the problem $\mathcal { P } _ { 1 }$ , which alternately determines X and b to maximize the minimum lower bound of the success transmission probability.

## B. Collision Avoidance Rate Maximization: Bisection Method

In our AO approach, we relax the hard constraint in (10c) and treat $b _ { i }$ as free variables to be optimized, while using the fixed X from the previous iteration to calculate the term $P _ { d , i } ^ { l o w } ( \mathbf { X } )$ and initialize $b _ { i }$ . Based on this strategy, we formulate a sub-problem to maximize a minimum weighted collision avoidance rate for the fixed X as follows:

$$
\mathcal {P} _ {2}: \max _ {\mathbf {b}} \min _ {i \in \mathcal {N} _ {c}} P _ {a, i} (b _ {i}) P _ {d, i} ^ {l o w} (\mathbf {X})\tag{11a}
$$

$$
\mathrm{s.t.} \sum_ {i \in \mathcal {N} _ {c}} b _ {i} \leq N _ {s l o t} N _ {b},\tag{11b}
$$

$$
b _ {i} \leq N _ {s l o t}, \forall i \in \mathcal {N} _ {c},\tag{11c}
$$

$$
b _ {i} \in \mathbb {Z} _ {+}, \forall i \in \mathcal {N} _ {c},\tag{11d}
$$

where $P _ { d , i } ^ { l o w } ( \mathbf { X } )$ is treated as a constant computed from the given X. To transform the problem $\mathcal { P } _ { 2 }$ into an epigraph form, we introduce the auxiliary variable $\begin{array} { r } { \xi \triangleq \operatorname* { m i n } _ { i \in \mathcal { N } _ { c } } P _ { a , i } ( b _ { i } ) P _ { d , i } ^ { l o w } ( { \bf X } ) } \end{array}$ . Then, an equivalent problem is given by

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 1 Bisection Method
Input: $P_{d,i}^{low}(\mathbf{X}), \alpha_i, N_i, N_{slot}$, and $N_b$
1 Initialize: $\xi_\ell \leftarrow 0, \xi_u \leftarrow P_{d,i}^{low}(\mathbf{X})$.
2 repeat
3 $\xi_{\text{mean}} \leftarrow \frac{\xi_\ell + \xi_u}{2}$.
4 Update $b_i$ by (14), $\forall i \in \mathcal{N}_c$.
5 if $\sum_{i \in \mathcal{N}_c} b_i \leq N_{slot} N_b$ then
6 $\xi_\ell \leftarrow \xi_{\text{mean}}$.
7 else
8 $\xi_u \leftarrow \xi_{\text{mean}}$.
9 end if
10 until
11 For given $\xi_\ell$, update $b_i$ by (14), $\forall i \in \mathcal{N}_c$.
Output: b
</div>

$$
\mathcal {P} _ {2} ^ {\prime}: \max _ {\mathbf {b}, \xi} \xi\tag{12a}
$$

$$
\text { s.t. } \left(1 - \frac {\alpha_ {i}}{N _ {R} b _ {i}}\right) ^ {N _ {i} - 1} P _ {d, i} ^ {l o w} (\mathbf {X}) \geq \xi , \forall i \in \mathcal {N} _ {c},
$$

$$
(1 1 \mathrm{b}), (1 1 \mathrm{c}), (1 1 \mathrm{d}).\tag{12b}
$$

(12c)

The constraint (12b) can be rewritten as

$$
b _ {i} \geq \frac {\alpha_ {i}}{\left(1 - \exp \frac {\log \xi - \log P _ {d , i} ^ {l o w} (\mathbf {X})}{N _ {i} - 1}\right) N _ {R}} \triangleq \bar {f} _ {i} (\xi), \forall i \in \mathcal {N} _ {c}.\tag{13}
$$

For a given of $\xi ,$ , the variable b satisfying the constraints (12b), (11c), and (11d) is determined as

$$
b _ {i} = \min (\max (\lceil \bar {f} _ {i} (\xi) \rceil , 1), N _ {s l o t}) \triangleq f _ {i} (\xi).\tag{14}
$$

If the the variable b in (14) satisfies the constraint (11b), then the given $\xi$ is valid and can be set as the lower bound of the optimal $\xi ^ { * }$ . Conversely, if infeasible, ξ becomes the upper bound of $\xi ^ { * } ,$ . Since we can verify feasibility and calculate b for a given $\xi$ when feasible, the problem $\mathcal { P } _ { 2 } ^ { \prime }$ can be solved using a bisection method, which iteratively updates the upper and lower bounds of $\xi .$ The bisection method for maximizing the collision avoidance rate is summarized in Algorithm 1.

We characterize the uniqueness and properties of the optimal point of the problem $\mathcal { P } _ { 2 } ^ { \prime }$ , as given in the following lemma:

Lemma 1: If $\mathcal { P } _ { 2 } ^ { \prime }$ is feasible and lim $\begin{array} { r } { \iota _ { \xi \to a + } \sum _ { i } f _ { i } ( \xi ) \ - } \end{array}$ $\textstyle \sum _ { i } f _ { i } ( a ) \leq 1$ , then the optimal point $( \mathbf { b } ^ { * } , \xi ^ { * } )$ is unique and satisfies $\begin{array} { r } { \sum _ { i \in \mathcal { N } _ { c } } b _ { i } ^ { * } = N _ { s l o t } N _ { b } } \end{array}$

Proof: See Appendix A.

Note that the condition $\begin{array} { r } { \operatorname* { l i m } _ { \xi \to a + } \sum _ { i } f _ { i } ( \xi ) - \sum _ { i } f _ { i } ( a ) \le 1 } \end{array}$ in Lemma 1 holds in practice due to the real-valued nature of $P _ { d , i } ^ { l o w } ( \mathbf { X } )$ . Based on this result, we analyze the convergence of the bisection method in Algorithm 1. The result is given in the following theorem:

Theorem 1: Algorithm 1 converges to the optimal solution $\xi ^ { * }$ of problem $\mathcal { P } _ { 2 } ^ { \prime }$

Proof: See Appendix B.

## C. Decoding Success Probability Maximization: ADMM

We now describe the strategy for optimizing X while keeping b fixed. Since the collision avoidance rate is solely determined by b, the rate $P _ { a , i } ( b _ { i } )$ can be treated as a constant computed from b. This allows focusing only on optimizing the decoding success probability. Unfortunately, maximizing the decoding success probability is still challenging due to the intractability of the min operation. To circumvent this challenge, we transform the objective into a summation of the success transmission probabilities across cells as follows:

$$
\mathcal {P} _ {3}: \max _ {\mathbf {X}} \sum_ {i \in \mathcal {N} _ {c}} P _ {a, i} (b _ {i}) P _ {d, i} ^ {l o w} (\mathbf {X})\tag{15a}
$$

$$
\mathrm{s.t.} \sum_ {t = 1} x _ {i} ^ {t} = b _ {i}, \forall i \in \mathcal {N} _ {c},\tag{15b}
$$

$$
(6 \mathrm{c}), (6 \mathrm{d}).\tag{15c}
$$

While this sub-problem maximizes the summation, fairness in beam illumination across cells is preserved by the constraint in (15b) because the beam allocation vector b in this constraint has already been optimized to maximize the minimum success transmission probability by solving the sub-problem $\mathcal { P } _ { 2 }$ . The effectiveness of this approach will be further validated through simulation results in Sec. V. The objective in the sub-problem $\mathcal { P } _ { 3 }$ can be rewritten in quadratic form:

$$
\sum_ {i \in \mathcal {N} _ {c}} P _ {a, i} (b _ {i}) P _ {d, i} ^ {l o w} (\mathbf {X}) = \sum_ {i \in \mathcal {N} _ {c}} P _ {a, i} (b _ {i}) - \sum_ {t = 1} ^ {N _ {s l o t}} (\mathbf {x} ^ {t}) ^ {\top} \tilde {\mathbf {G}} \mathbf {x} ^ {t},\tag{16}
$$

where

$$
\{\tilde {\mathbf {G}} \} _ {i, j} = \left\{ \begin{array}{l l} \frac {P _ {a , i} (b _ {i}) g _ {i j} N _ {j} \alpha_ {j}}{b _ {i} b _ {j} N _ {R} \left(\frac {g _ {i i}}{\gamma_ {t h}} - \rho^ {- 1}\right)}, & i \neq j \\ 0, & i = j. \end{array} \right.\tag{17}
$$

To ensure the convexity of the objective, we make the matrix G<sup>˜</sup> positive semidefinite by applying

$$
\bar {\mathbf {G}} = \frac {1}{2} (\tilde {\mathbf {G}} + \tilde {\mathbf {G}} ^ {T}), \text {and} \mathbf {G} = \bar {\mathbf {G}} - \lambda_ {\min} (\bar {\mathbf {G}}) \mathbf {I},
$$

where $\lambda _ { \operatorname* { m i n } } ( \cdot )$ denotes the smallest eigenvalue of a matrix. Note that the matrix G satisfies $\begin{array} { r l } { \mathbf { \bar { \rho } } } & { { } \sum _ { t = 1 } ^ { N _ { s l o t } } ( \mathbf { x } ^ { t } ) ^ { \mathsf { T } } \mathbf { G } \mathbf { x } ^ { t } \quad = } \end{array}$ $\begin{array} { r } { \sum _ { t = 1 } ^ { N _ { s l o t } } ( \mathbf { x } ^ { t } ) ^ { \top } \tilde { \mathbf { G } } \mathbf { x } ^ { t } - \lambda _ { \operatorname* { m i n } } ( \bar { \mathbf { G } } ) \mathbf { I } } \end{array}$ from the constraint in (15b). Then, the sub-problem $\mathcal { P } _ { 3 }$ is equivalently reformulated as

$$
\mathcal {P} _ {3} ^ {\prime}: \min _ {\mathbf {X}} \sum_ {t = 1} ^ {N _ {s l o t}} (\mathbf {x} ^ {t}) ^ {\mathsf {T}} \mathbf {G x} ^ {t}\tag{18a}
$$

$$
\text { s.t. } \quad (6 c), (6 d), (1 5 b),\tag{18b}
$$

which is a constrained binary quadratic optimization problem.

Although the unconstrained binary quadratic optimization problem has been extensively studied [31], the constrained binary quadratic optimization problem remains an open challenge. Well-known approaches, such as branch-and-bound [32] and semidefinite relaxation [33], are available; however, their application is impractical in our case due to the large dimensionality of the optimization variable X. Instead, we employ the ADMM algorithm, which combines the augmented Lagrangian method and dual ascent to solve the problem $\mathcal { P } _ { 3 } ^ { \prime } .$

While ADMM is widely used for convex optimization, its extension to non-convex problems has gained considerable attention, with recent findings highlighting its advantages [34], [35]. To employ the ADMM algorithm, we define two constraint sets $\Omega _ { 1 }$ and $\Omega _ { 2 }$ as

$$
\Omega_ {1} = \{\mathbf {X}: \mathbf {X} \in \{0, 1 \} ^ {N _ {c} \times N _ {s l o t}} \},\tag{19}
$$

$$
\Omega_ {2} = \{\mathbf {X}: \mathbf {X} ^ {\top} \mathbf {1} = N _ {b} \cdot \mathbf {1}, \mathbf {X} \mathbf {1} = \mathbf {b} \},\tag{20}
$$

which represent the binary and satellite beam constraints, respectively. We then derive the ADMM update step based on the augmented Lagrangian given by

$$
\mathcal {L} (\mathbf {X}, \mathbf {Z} _ {1}, \mathbf {Z} _ {2}, \mathbf {Y} _ {1}, \mathbf {Y} _ {2})
$$

$$
= \sum_ {j = 1} ^ {N _ {s l o t}} \mathbf {x} _ {j} ^ {\mathsf {T}} \mathbf {G x} _ {j} + I _ {\Omega_ {1}} (\mathbf {Z} _ {1}) + I _ {\Omega_ {2}} (\mathbf {Z} _ {2}) + \mathrm{Tr} (\mathbf {Y} _ {1} ^ {\mathsf {T}} (\mathbf {X} - \mathbf {Z} _ {1}))
$$

$$
+ \operatorname{Tr} (\mathbf {Y} _ {2} ^ {\mathsf {T}} (\mathbf {X} - \mathbf {Z} _ {2})) + \frac {\rho_ {1}}{2} \| \mathbf {X} - \mathbf {Z} _ {1} \| _ {F} ^ {2} + \frac {\rho_ {2}}{2} \| \mathbf {X} - \mathbf {Z} _ {2} \| _ {F} ^ {2},\tag{21}
$$

where $I _ { \Omega } ( \cdot )$ denotes the indicator function and $\operatorname { T r } ( \cdot )$ is the matrix trace. $\mathbf { Y } _ { 1 }$ and $\mathbf { Y } _ { 2 }$ denote dual variables, and parameters $\rho _ { 1 }$ and $\rho _ { 2 }$ control the weights of penalty terms. The variables $( \mathbf { X } , \mathbf { Z } _ { 1 } , \mathbf { Z } _ { 2 } )$ are updated to minimize the augmented Lagrangian as follows:

$$
\begin{array}{l} \mathbf {Z} _ {1} ^ {k + 1} = \underset {\mathbf {Z} _ {1} \in \Omega_ {1}} {\operatorname{argmin}} \operatorname{Tr} (\mathbf {Y} _ {1} ^ {\top} (\mathbf {X} - \mathbf {Z} _ {1})) + \frac {\rho_ {1}}{2} \| \mathbf {X} - \mathbf {Z} _ {1} \| _ {F} ^ {2} \\ = \text { round } \left(\mathbf {X} ^ {k} + \frac {1}{\rho_ {1}} \mathbf {Y} _ {1} ^ {k}\right), \end{array}\tag{22}
$$

$$
\mathbf {Z} _ {2} ^ {k + 1} = \underset {\mathbf {Z} _ {2} \in \Omega_ {2}} {\operatorname{argmin}} \operatorname{Tr} (\mathbf {Y} _ {2} ^ {\mathsf {T}} (\mathbf {X} - \mathbf {Z} _ {2})) + \frac {\rho_ {2}}{2} \| \mathbf {X} - \mathbf {Z} _ {2} \| _ {F} ^ {2}
$$

$$
= \mathbf {X} ^ {k} + \frac {1}{\rho_ {2}} \mathbf {Y} _ {2} ^ {k} + \frac {\mathbf {1} \boldsymbol {\lambda} ^ {\top}}{\rho_ {2}} + \frac {\boldsymbol {\nu} \mathbf {1} ^ {\top}}{\rho_ {2}},\tag{23}
$$

$$
\begin{array}{r l} \mathbf {X} ^ {k + 1} = & (2 \mathbf {G} + (\rho_ {1} + \rho_ {2}) \mathbf {I}) ^ {- 1} \\ & \times (\rho_ {1} \mathbf {Z} _ {1} ^ {k + 1} + \rho_ {2} \mathbf {Z} _ {2} ^ {k + 1} - \mathbf {Y} _ {1} - \mathbf {Y} _ {2}), \end{array}\tag{24}
$$

where KKT conditions provide closed-form expressions for updating $\mathbf { Z } _ { 2 }$ and X, with the associated Lagrange multipliers ν and λ having analytical solutions that can be readily derived. The update for $\mathbf { Z } _ { 1 }$ in (22) manages the binary constraint by projecting relaxed, continuous variables onto the set $\{ 0 , \dot { 1 } \} ^ { \dot { N } _ { c } \times \dot { N } _ { s l o t } }$ through simple rounding operations. Following this, the dual ascent is applied to the dual problem, updating ${ \bf Y } _ { 1 }$ and $\mathbf { Y } _ { 2 }$ . The ADMM steps are summarized in Algorithm 2.

## D. Decoding Success Probability Maximization: $\ell _ { 2 } { - } B o x$ ADMM

In the previous subsection, ADMM is employed to find the beam-hopping pattern X which maximizes the decoding success probability. However, the hard rounding operations in (22) make the ADMM updates unstable due to their discrete nature. To address this limitation, we replace the binary constraint (6d) with an equivalent constraint, which is the intersection between a box and an $\ell _ { 2 } \cdot$ -sphere [36]:

$$
\mathbf {x} \in \{0, 1 \} ^ {n} \Leftrightarrow \mathbf {x} \in [ 0, 1 ] ^ {n} \cap \left\{\mathbf {x}: \left\| \mathbf {x} - \frac {1}{2} \mathbf {1} \right\| _ {2} ^ {2} = \frac {n}{4} \right\}.\tag{25}
$$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 2 ADMM
Input: b, G,  $\rho_{1}$ ,  $\rho_{2}$ , and  $\gamma$ 
1 Initialize:  $\xi_{\min} \leftarrow 0$ ,  $\xi_{\max} \leftarrow 1$ .
2 repeat
3  $Z_{1}^{k+1} \leftarrow \text{round}\left(\mathbf{X}^{k} + \frac{1}{\rho_{1}}\mathbf{Y}_{1}^{k}\right).$ 
4  $Z_{2}^{k+1} \leftarrow X^{k} + \frac{1}{\rho_{2}} Y_{2}^{k} + \frac{1\lambda^{\top}}{\rho_{2}} + \frac{\nu\mathbf{1}^{\top}}{\rho_{2}}.$ 
5  $X^{k+1} \leftarrow (2G + (\rho_{1} + \rho_{2})I)^{-1}(\rho_{1}Z_{1}^{k+1} + \rho_{2}Z_{2}^{k+1} - Y_{1} - Y_{2}).$ 
6  $Y_{1}^{k+1} \leftarrow Y_{1}^{k} + \gamma\rho_{1}(X^{k+1} - Z_{1}^{k+1}).$ 
7  $Y_{2}^{k+1} \leftarrow Y_{2}^{k} + \gamma\rho_{2}(X^{k+1} - Z_{2}^{k+1}).$ 
8 until
9  $X_{out} \leftarrow \text{round}(X).$ 
Output:  $X_{out}$
</div>

where $n = N _ { c } \times N _ { s l o t }$ represents the total number of binary variables. These continuous constraints induce soft updates instead of hard decision updates in Algorithm 2. Using the equivalence in (25), we reformulate the sub-problem $\mathcal { P } _ { 3 }$ as follows:

$$
\mathcal {P} _ {4}: \min _ {\mathbf {x}} \sum_ {t = 1} ^ {N _ {s l o t}} (\mathbf {x} ^ {t}) ^ {\top} \mathbf {G x} ^ {t}\tag{26a}
$$

$$
\text { s   .   t   . } (6 \mathrm{c}), (6 \mathrm{d}), (1 5 \mathrm{b}), (2 5).\tag{26b}
$$

This reformulation is key to enhancing the algorithm by eliminating hard rounding operations. Instead, it uses projections onto continuous sets, yielding soft updates that improve convergence and performance. To solve the problem $\mathcal { P } _ { 4 }$ using the ADMM algorithm, we redefine two constraint sets $\Omega _ { 1 }$ and $\Omega _ { 2 }$ as

$$
\Omega_ {1} = \{\mathbf {X}: \mathbf {X} \in [ 0, 1 ] ^ {N _ {c} \times N _ {s l o t}} \},\tag{27}
$$

$$
\Omega_ {2} = \left\{\mathbf {X}: \left\| \mathbf {X} - \frac {1}{2} \mathbf {1 1} ^ {\top} \right\| _ {2} ^ {2} = \frac {N _ {c} N _ {s l o t}}{4} \right\},\tag{28}
$$

which represent the box and the $\ell _ { 2 } { \mathrm { - s p h e r e } } .$ , respectively. We then derive the ADMM updates where the augmented Lagrangian is given by

$$
\begin{array}{l} \mathcal {L} (\mathbf {X}, \mathbf {Z} _ {1}, \mathbf {Z} _ {2}, \mathbf {Y} _ {1}, \mathbf {Y} _ {2}, \mathbf {y} _ {3}, \mathbf {y} _ {4}) \\ = \sum_ {j = 1} ^ {N _ {\text { slot}}} \mathbf {x} _ {j} ^ {\top} \mathbf {G x} _ {j} + I _ {\Omega_ {1}} (\mathbf {Z} _ {1}) + I _ {\Omega_ {2}} (\mathbf {Z} _ {2}) + \operatorname{Tr} \left(\mathbf {Y} _ {1} ^ {\top} (\mathbf {X} - \mathbf {Z} _ {1})\right) \\ + \operatorname{Tr} \left(\mathbf {Y} _ {2} ^ {\top} (\mathbf {X} - \mathbf {Z} _ {2})\right) + \mathbf {y} _ {3} ^ {\top} \left(\mathbf {X} ^ {\top} \mathbf {1} - N _ {b} \mathbf {1}\right) + \mathbf {y} _ {4} ^ {\top} (\mathbf {X} \mathbf {1} - \mathbf {b}) \\ + \frac {\rho_ {1}}{2} \| \mathbf {X} - \mathbf {Z} _ {1} \| _ {F} ^ {2} + \frac {\rho_ {2}}{2} \| \mathbf {X} - \mathbf {Z} _ {2} \| _ {F} ^ {2} + \frac {\rho_ {3}}{2} \| \mathbf {X} ^ {\top} \mathbf {1} - N _ {b} \mathbf {1} \| _ {2} ^ {2} \\ + \frac {\rho_ {3}}{2} \| \mathbf {X} \mathbf {1} - \mathbf {b} \| _ {2} ^ {2}, \end{array} \tag {29}
$$

where the dual variables are denoted by $\mathbf { Y } _ { 1 } , \mathbf { Y } _ { 2 } , \mathbf { y } _ { 3 } , \mathbf { y } _ { 4 } .$ , and the parameters $\rho _ { 1 } , \rho _ { 2 } , \rho _ { 3 }$ control the weights of penalty terms. Devices within each cell are assumed to experience the same channel gain with near-far effect compensation. Note that only two auxiliary variables $\mathbf { Z } _ { 1 }$ and $\mathbf { Z } _ { 2 }$ are used for the constraints, while the satellite beam constraints are applied to the variable X rather than using additional auxiliary variables. This design choice comes from the observation that a large number of auxiliary variables degrade ADMM performance.

The projection of $\mathbf { Z } _ { 1 }$ and $\mathbf { Z } _ { 2 }$ onto closed sets is performed as follows:

$$
\begin{array}{l} \mathbf {Z} _ {1} ^ {k + 1} = \underset {\mathbf {Z} _ {1} \in \Omega_ {1}} {\operatorname{argmin}} \operatorname{Tr} \left(\mathbf {Y} _ {1} ^ {\top} (\mathbf {X} - \mathbf {Z} _ {1})\right) + \frac {\rho_ {1}}{2} \| \mathbf {X} - \mathbf {Z} _ {1} \| _ {F} ^ {2} \\ = \min \left(\mathbf {1} _ {N _ {c} \times N _ {s l o t}}, \max \left(\mathbf {X} ^ {k} + \frac {\rho_ {1}}{2} \mathbf {Y} _ {1} ^ {k}, \mathbf {0} _ {N _ {c} \times N _ {s l o t}}\right), \right. \\ \mathbf {Z} _ {2} ^ {k + 1} = \underset {\mathbf {Z} _ {2} \in \Omega_ {2}} {\operatorname{argmin}} \operatorname{Tr} (\mathbf {Y} _ {1} ^ {\top} (\mathbf {X} - \mathbf {Z} _ {2})) + \frac {\rho_ {2}}{2} \| \mathbf {X} - \mathbf {Z} _ {2} \| _ {F} ^ {2} \\ = P _ {\Omega_ {2}} \left(\mathbf {X} ^ {k} + \frac {1}{\rho_ {2}} \mathbf {Y} _ {2} ^ {k}\right), \end{array} \tag {30}
$$

where

$$
P _ {\Omega_ {2}} (\mathbf {A}) = \frac {N _ {c} N _ {s l o t}}{2} \frac {\mathbf {A} - \frac {1}{2} \mathbf {1} _ {N _ {c} \times N _ {s l o t}}}{\| \mathbf {A} - \frac {1}{2} \mathbf {1} _ {N _ {c} \times N _ {s l o t}} \| _ {F}} + \frac {1}{2} \mathbf {1} _ {N _ {c} \times N _ {s l o t}}.\tag{32}
$$

Next, the variable X is updated by taking the derivative of (29) with respect to X and solving for the value that sets it to zero:

$$
\begin{array}{r l} & {(2 \mathbf {G} + (\rho_ {1} + \rho_ {2}) \mathbf {I} + 2 \rho_ {3} \mathbf {1 1} ^ {\top}) \mathbf {X} + \mathbf {X} (2 \rho_ {3} \mathbf {1 1} ^ {\top})} \\ & {= (\rho_ {1} \mathbf {Z} _ {1} + \rho_ {2} \mathbf {Z} _ {2} - \mathbf {Y} _ {1} - \mathbf {Y} _ {2})} \\ & {\quad + 2 (\rho_ {3} N _ {b} \mathbf {1 1} ^ {\top} + \rho_ {3} \mathbf {b 1} ^ {\top} - \mathbf {1 y} _ {3} ^ {\top} - \mathbf {y} _ {4} \mathbf {1}).} \end{array}\tag{33}
$$

The solution to the above equation can be obtained by taking the Kronecker product and then solving an extended linear equation. However, solving this extended linear equation requires computing the inverse of a matrix of size $N _ { c } N _ { s l o t } \times N _ { c } N _ { s l o t } ,$ , which incurs a computational complexity of $\mathcal { O } ( N _ { c } ^ { 3 } N _ { s l o t } ^ { 3 } )$ at each step, making this approach computationally prohibitive. To mitigate this computational burden, we rewrite the equation in (33) in the following form:

$$
\mathbf {A} \mathbf {X} + \mathbf {X} \mathbf {B} = \mathbf {C},\tag{34}
$$

where $\mathbf { A } = 2 \mathbf { G } + ( \rho _ { 1 } + \rho _ { 2 } ) \mathbf { I } + 2 \rho _ { 3 } \mathbf { 1 } \mathbf { 1 } ^ { \mathsf { T } } , \mathbf { B } = 2 \rho _ { 3 } \mathbf { 1 } \mathbf { 1 } ^ { \mathsf { T } } .$ , and

$$
\begin{array}{l} \mathbf {C} = (\rho_ {1} \mathbf {Z} _ {1} + \rho_ {2} \mathbf {Z} _ {2} - \mathbf {Y} _ {1} - \mathbf {Y} _ {2}) \\ \qquad + 2 (\rho_ {3} N _ {b} \mathbf {1 1} ^ {\top} + \rho_ {3} \mathbf {b 1} ^ {\top} - \mathbf {1 y} _ {3} ^ {\top} + \mathbf {y} _ {4} \mathbf {1}). \end{array}
$$

This equation is known as the Sylvester equation [37]. We then show that this equation has a unique solution, as given in the following proposition:

Proposition 1: The equation in (34) has a unique solution X.

Proof: The Sylvester equation in (34) has a unique solution X if and only if A and −B do not share any eigenvalue [37]. As the matrix A in (34) is composed of two positive definite matrices 2G and $( \rho _ { 1 } + \rho _ { 2 } ) { \bf I }$ and one positive semidefinite matrix $\mathbf { 2 } \rho _ { 3 } \mathbf { 1 1 } ^ { T } , \ \mathbf { A }$ is positive definite matrix. On the other hand, −B is a negative semidefinite matrix. Therefore, A and −B do not share any eigenvalue, and the Sylvester equation (34) has a unique solution.

The Bartels-Stewart algorithm is a well-known numerical method for solving the Sylvester equation [38]. It first applies the Schur decomposition using QR decomposition to transform A and B into quasi-triangular forms. Then, back-substitution is used to solve the quasi-triangular form of the Sylvester equation. The computational complexity of this algorithm is $\bar { \mathcal { O } } ( N _ { c } ^ { 3 } + N _ { s l o t } ^ { 3 } )$ , which is significantly lower than that of the Kronecker-based approach. Finally, gradient ascent is applied to update the dual variables $( { \bf Y } _ { 1 } , { \bf Y } _ { 2 } , { \bf y } _ { 3 } , { \bf y } _ { 4 } )$ . The resulting $\ell _ { 2 } \cdot$ -box ADMM steps are summarized in Algorithm 3.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 3 $\ell_2$-Box ADMM  
Input: b, G, $\rho_1, \rho_2, \rho_3$, and $\gamma$  
1 Initialize: $\xi_{\min} \leftarrow 0, \xi_{\max} \leftarrow 1$  
2 repeat  
3 Obtain $\mathbf{Z}_1^{k+1}$ from (30).  
4 Obtain $\mathbf{Z}_2^{k+1}$ from (31).  
5 Obtain $\mathbf{X}^{k+1}$ by solving (33) using the Bartels-Steward algorithm.  
6 $\mathbf{Y}_1^{k+1} \leftarrow \mathbf{Y}_1^k + \gamma \rho_1 (\mathbf{X}^{k+1} - \mathbf{Z}_1^{k+1})$.  
7 $\mathbf{Y}_2^{k+1} \leftarrow \mathbf{Y}_2^k + \gamma \rho_2 (\mathbf{X}^{k+1} - \mathbf{Z}_2^{k+1})$.  
8 $\mathbf{y}_3^{k+1} \leftarrow \mathbf{y}_3^k + \gamma \rho_3 (\{\mathbf{X}^{k+1}\}^\top \mathbf{1} - N_b \cdot \mathbf{1})$.  
9 $\mathbf{y}_4^{k+1} \leftarrow \mathbf{y}_4^k + \gamma \rho_3 (\mathbf{X}^{k+1} \mathbf{1} - \mathbf{b})$.  
10 until  
11 $\mathbf{X}_{out} \leftarrow$ round(X).  
Output: $\mathbf{X}_{out}$
</div>

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 4 Proposed Alternative Optimization Algorithm
Input: $N_{AO}$
1 Initialize: $k = 1$, $x_i^t = \frac{b_i}{N_{slot}}$, $P_{d,i}(\mathbf{X})$ is computed from (35).
2 repeat
3 Obtain $\mathbf{b}^{(k)}$ with fixed $\mathbf{X}^{(k)}$ by using Algorithm 1.
4 Obtain $\mathbf{X}^{(k+1)}$ with fixed $\mathbf{b}^{(k)}$ by using Algorithm 2 or 3.
5 repeat
6 Evaluate $P_{suc,i}^{low}(\mathbf{X},\mathbf{b})$ with beam-hoping pattern $\mathbf{X}$.
7 Set $x^t = \sum_{i \in \mathcal{N}_c} x_i^t$.
8 if $x^t &lt; N_b$ then
9 Assign $x_i^t = 1$ to the $N_b - x^t$ cells with the lowest $P_{suc,i}^{low}$.
10 end if
11 if $x^t &gt; N_b$ then
12 Assign $x_i^t = 0$ to the $x^t - N_b$ cells with the highest $P_{suc,i}^{low}$.
13 end if
14 $t \leftarrow t + 1$.
15 until $t \leq N_{slot}$
16 $k \leftarrow k + 1$.
17 until $k \leq N_{AO}$
Output: $\mathbf{X}^{(k)}$
</div>

## E. Proposed Alternative Optimization Algorithm

We propose an AO algorithm to solve the problem $\mathcal { P } _ { 1 }$ based on the bisection method and the ADMM algorithms. The overall procedure of the proposed AO algorithm is summarized in Algorithm 4. In our algorithm, we initially set $\begin{array} { r } { x _ { i } ^ { t } = \frac { b _ { i } } { N _ { s l o t } } , } \end{array}$ ensuring that the constraint $\begin{array} { r c l } { b _ { i } } & { = } & { \sum _ { t = 1 } ^ { N _ { s l o t } } x _ { i } ^ { t } , \forall i \in \mathcal { N } _ { c } } \end{array}$ is satisfied. Under this initialization, the decoding success probability becomes

$$
P _ {d, i} ^ {l o w} (\mathbf {X}) = 1 - \sum_ {j \neq i} \frac {g _ {i j} N _ {j} \alpha_ {j}}{N _ {s l o t} N _ {R} \left(\frac {g _ {i i}}{\gamma_ {t h}} - \rho^ {- 1}\right)}.\tag{35}
$$

After the initialization, the bisection method in Algorithm 1 is employed to obtain $\mathbf { b } ^ { ( k ) }$ while keeping the beam-hopping pattern $\dot { \mathbf { X } } ^ { ( k ) }$ fixed. Then, the ADMM algorithm (Algorithm 2) or \` -box ADMM algorithm (Algorithm 3) is employed to determine the beam-hopping pattern $\mathbf { X } ^ { ( k + 1 ) }$ based on $\mathbf { b } ^ { ( k ) }$ Since the ADMM and $\ell _ { 2 }$ -box ADMM algorithms treat $\mathbf { X }$ as a continuous-valued matrix and apply a rounding operation at the end, some constraints may not be satisfied. To satisfy the constraints, in Steps 5–15, we adopt a simple greedy mechanism as post-processing that removes excess beam assignments or adds insufficient assignments that maximize $P _ { s u c , i } ^ { l o w }$ for every time slot.

## F. Computational Complexity

The computational complexity of the proposed AO framework in Algorithm 4 is analyzed on a per outer iteration basis, consisting of two stages: the bisection method and ADMMbased optimization. The bisection method (Algorithm 1) has a complexity that includes one-time initialization of $P _ { d , i } ^ { l o w } ( \mathbf { X } )$ with cost $\mathcal { O } ( N _ { c } ^ { 2 } N _ { s l o t } )$ and $I _ { B }$ bisection iterations, each requiring $\mathcal { O } ( N _ { c } )$ operations, yielding a total complexity of $\mathcal { O } ( N _ { c } ^ { 2 } N _ { s l o t } + I _ { B } N _ { c } )$ . For ADMM methods, the standard ADMM (Algorithm 2) performs $I _ { A }$ iterations of matrixmatrix multiplications with complexity $\mathcal { O } ( I _ { A } N _ { c } ^ { 2 } N _ { s l o t } )$ , while the $\ell _ { 2 } \cdot$ -box ADMM (Algorithm 3) solves Sylvester equations using the Bartels-Stewart algorithm with complexity $\mathcal { O } ( I _ { L 2 A } ( \hat { N _ { c } ^ { 3 } } + N _ { s l o t } ^ { 3 } ) )$ . The total complexity over $I _ { A O }$ outer loops is $\mathcal { O } ( I _ { A O } ( I _ { B } \bar { N } _ { c } + I _ { A } N _ { c } ^ { 2 } N _ { s l o t } ) )$ for the standard ADMM and $\mathcal { O } ( I _ { A O } ( I _ { B } N _ { c } + I _ { L 2 A } ( N _ { c } ^ { 3 } + N _ { s l o t } ^ { 3 } ) ) )$ for $\ell _ { 2 }$ -box ADMM.

## V. SIMULATION RESULTS

This section evaluates the performance of the proposed beam-hopping pattern design algorithms through simulations. Traffic demand follows the proposed traffic demand model described in Sec. II-B. The average number of devices per cell and the population scaling factor are set to $N _ { a v g } = 1 0 0 0$ and $\beta = 0 . 5$ , respectively. For simplicity, all devices within the coverage area are assumed to have an identical activation probability $\alpha _ { i } = 0 . 0 1 , \forall i \in \mathcal { N } _ { c }$ . Satellite system parameters are set according to 3GPP TR 38.811 [28].The satellite orbits at 600 km altitude and serves $N _ { c } ~ = ~ 8 0$ cells. These cells are the closest to the satellite’s nadir, forming a concentrated service area. The satellite has multi-beam antennas that can generate up to $N _ { b } = 6$ beams, with beam-hopping windows divided into $N _ { s l o t } ~ = ~ 6 4$ time slots. Ground devices select one of the $N _ { R } = 2 0$ resource blocks for transmission. The carrier frequency is $f _ { c } = 2 \mathrm { G H z }$ and the SINR threshold is $\gamma _ { t h } ~ = ~ 5 \mathrm { d B }$ . Performance evaluation uses 10,000 randomly sampled satellite positions. The weight parameter $\eta ,$ which balances the population-based and uniform traffic distributions, is set to 0.3, creating significant traffic demand asymmetry. For ADMM, $\rho _ { 2 }$ is set to 2.2 times of $\rho _ { 1 }$ while $\ell _ { 2 }$ -box ADMM uses identical values for $\rho _ { 1 } , \rho _ { 2 }$ , and $\rho _ { 3 }$ . To accelerate convergence, parameters $\rho _ { i }$ are increased by a factor of 1.01 each iteration until reaching 3.6, starting from small initial values determined by traffic demand disparity. Simulation parameters are summarized in Table I. For performance comparison, we consider the following beam-hopping methods:

TABLE I  
SIMULATION PARAMETERS

<table><tr><td>Parameter</td><td>Value</td></tr><tr><td>Rx  $G/T$ </td><td>1.1 dB/K</td></tr><tr><td>Antenna aperture</td><td>2m</td></tr><tr><td>Beam radiation pattern  $G_r(\theta)$ </td><td>Provided in [29] $^3$ </td></tr><tr><td>UE transmit power  $P_{tx}$ </td><td>200 mW (23 dBm)</td></tr><tr><td>Bandwidth per RB  $B$ </td><td>1 MHz/RB</td></tr><tr><td>Frequency band  $f_c$ </td><td>2 GHz</td></tr><tr><td>Satellite height  $h$ </td><td>600 km</td></tr><tr><td>Boltmann constant  $k$ </td><td>-228.6 dBw/K/Hz</td></tr><tr><td>Number of cells  $N_c$ </td><td>80</td></tr><tr><td>Number of beams  $N_b$ </td><td>6</td></tr><tr><td>Number of time slots  $N_{slot}$ </td><td>64</td></tr><tr><td>Number of resource blocks  $N_R$ </td><td>20</td></tr><tr><td>Average number of users  $N_{avg}$ </td><td>1000</td></tr><tr><td>Population scaling factor  $\beta$ </td><td>0.5</td></tr><tr><td>Weight of two distinct scenarios  $\eta$ </td><td>0.3</td></tr><tr><td>Device activation probability  $\alpha$ </td><td>0.01</td></tr><tr><td>Bisection iterations</td><td>100</td></tr><tr><td>ADMM iterations  $I_A$ </td><td>300</td></tr><tr><td>ADMM update rate  $\gamma$ </td><td>1</td></tr><tr><td>AO iterations in Algorithm 4  $I_{AO}$ </td><td>5</td></tr><tr><td>SINR threshold  $\gamma_{th}$ </td><td>5 dB</td></tr></table>

(I) Random selection: Randomly selects $N _ { b }$ cells from the total $N _ { c }$ cells with replacement at each time slot.

(ii) Round robin: Follows a periodic scheduling strategy, where the satellite sequentially serves the covered cells in a cyclic order. Each cell is selected once every $N _ { c } / N _ { b }$ ≈ 13.33 time slots. The computational complexity of this method is $\mathcal { O } ( N _ { s l o t } N _ { b } )$

(iii) Greedy: Selects $N _ { b }$ cells with the lowest ratio of devices to allocated beams at each time slot. The computational complexity of this method is $\mathcal { O } ( N _ { s l o t } ^ { 2 } N _ { c } )$

(iv) Genetic: The genetic method [15] employs selection, crossover, and mutation to evolve solutions X. The population size is set to $P ~ = ~ 1 0 0$ and the number of generations is set to $I _ { G } = 2 5 0$ . The computational complexity of this method is $\mathcal { O } ( I _ { G } P N _ { s l o t } ^ { 2 } N _ { c } )$ , where $I _ { G }$ denotes the number of generations and P represents the population size.

(v) Bisection + LP relaxation (B-LP): The B-LP method adopts the same AO framework, but alternates between the bisection method and linear programming (LP) relaxation. This addresses the problem $\mathcal { P } _ { 3 } ^ { \prime }$ by substituting the binary constraint with a continuous interval and employing the commercial solver MOSEK [39]. The computational complexity of this method is $\mathcal { O } ( I _ { A O } ( I _ { B } N _ { c } + I _ { i n t } ( N _ { s l o t } N _ { c } ) ^ { 3 . 5 } )$ , where $I _ { i n t }$ denotes the number of interior method iterations.

(vi) Proposed B-A/B-L2A: The proposed method from Algorithm 4, combining the bisection method with ADMM in Algorithm 2 (Proposed B-A) or with $\ell _ { 2 }$ -box ADMM in Algorithm 3 (Proposed B-L2A).

## A. Success Transmission Probability

Fig. 2 compares the cumulative distribution functions (CDFs) of the minimum success transmission probability for various beam-hopping methods using randomly selected satellite locations across the globe. The results show that the proposed methods achieve a minimum success transmission probability of 0.6 for the worst performing cell at most satellite locations and consistently outperform other benchmarks. At the 30th percentile, the proposed B-A and B-L2A methods surpass all benchmarks by more than 3.5% and 6.8%, respectively. While the genetic and greedy methods show competitive results, they fail to guarantee a minimum success transmission probability of 0.8 for 60% of the locations. When comparing the two proposed methods, we observe that the B-L2A method consistently demonstrates superior performance, whereas the B-A method shows noticeable degraded performance in the low minimum success probability region. This discrepancy arises because the original ADMM fails to satisfy the beam capacity constraint $C _ { 3 }$ of problem $\mathcal { P } _ { 3 } ^ { \prime }$ under extreme traffic disparity. Specifically, the rounding operation in ADMM suppresses allocations to low-traffic demand cells to zero, leading to significant performance deterioration. These results confirm that our $\ell _ { 2 }$ -box relaxation in Sec. IV-D improves the stability of the beam-hopping pattern determination process.

![](images/6ace0acdf0a77129f4eb9009f66125f78a01f372202a922391425feb5a63b0d6.jpg)

Fig. 2. Comparison of the CDFs of the minimum success transmission probability for various beam-hopping methods.  
![](images/3146b7b550bffbbe19b9aa24fe9a3dd5277042f48946d22e0ef8182bcf9528b2.jpg)  
Fig. 3. Comparison of the success transmission probabilities across the cumulative fraction of worst-performing cells for various beam-hopping methods.

Fig. 3 compares the success transmission probabilities as the cumulative fraction of worst-performing cells increases from 0 to 1. As the fraction increases, the plotted probability transitions from the minimum success transmission probability (i.e., min $i \in \mathcal { N } _ { c }  P _ { s u c , i } ( \mathbf { X } ) )$ to the average success transmission probability $\begin{array} { r } { ( \mathrm { i . e . , ~ } \frac { 1 } { | \mathcal { N } _ { c } | } \sum _ { i \in \mathcal { N } _ { c } } P _ { s u c , i } ( \mathbf { X } ) ) } \end{array}$ . Fig. 3 shows that both the proposed B-A and B-L2A methods outperform other benchmark methods when the fraction is below 0.3, demonstrating their superiority in improving the success transmission probability of the worst-performing cells. Moreover, the proposed B-A and B-L2A methods exhibit comparable performance at a fraction of 1 (i.e., the average success transmission probability), even though maximizing the average success transmission probability is not the primary objective of our optimization problem. These results confirm that our methods effectively balance overall performance and fairness in beam-hopping pattern design. The round robin, greedy, and genetic methods achieve comparable performance to the proposed methods at a fraction of 1, but they suffer from significant performance degradation as the fraction decreases. The B-LP method, despite employing the same AO framework as the proposed methods, exhibits a significant performance gap compared to our methods due to the large integrality gap, leading to inefficient solutions after rounding. This result validates the effectiveness of our ADMM-based approaches in solving the problem $\mathcal { P } _ { 3 } ^ { \prime }$ by enforcing the binary constraint with an explicit update step.

![](images/b3dd8cbceb0923fb98c9721d809796ccce83e8948cee8d0512490500b0385708.jpg)

![](images/41a6723f1f8075eadc4d756cfdcbf36bd2297ba379d63c5fb8c17ddeac401956.jpg)  
(a)

![](images/51ad580061a9a4f0716875fdbda5281974182e1eec1ac55ffbd3651bacb37ae6.jpg)

![](images/2d422f798893fba09037f6977869945e4f386039fc55c8b62602127e54d061a1.jpg)

![](images/7b7294b380844c55e94c22f5ce79ac77c023620010594b763b15b88f837c59fc.jpg)

![](images/cf6ff4fa7c4ee5f6cd8096c6960790a8e0f60b5e31488cf7c0a5eb252f8644c3.jpg)  
(c)

(b)  
![](images/72c7a3d9f8de65d197227001e42723ae4d38c1b9f289177a7ee2aadbf0b6a66f.jpg)

![](images/a4b34a9d9833204b243cb33c366083ef29e3b69149084a85c697fc84dedee90b.jpg)  
(d)  
Fig. 4. Visualization of traffic demand distributions and corresponding beam-hopping patterns generated by the proposed B-L2A method for four scenarios. Left: Binary beam-hopping pattern matrix X, where colored regions indicate $x _ { i } ^ { t } \overset { \cdot } { = } \overset { \cdot } { 1 }$ (cell i illuminated at time slot t) and black regions indicate $x _ { i } ^ { t } = 0$ Cells are sorted by traffic demand (highest at bottom). Right: Spatial distribution of served cells, with color intensity representing traffic demand. (a)-(d) show scenarios with increasing demand concentration.

## B. Visualization of Traffic Demand and Beam-Hppping Pattern

Fig. 4 visualizes population-based traffic demand distributions alongside the corresponding beam-hopping patterns generated by the proposed B-L2A method across four scenarios with varying levels of traffic demand imbalance. The left heatmap in each scenario shows the optimized beam-hopping pattern matrix X, where colored regions indicate $x _ { i } ^ { t } = 1$ (cell i illuminated at time slot t) and black regions indicate $x _ { i } ^ { t } = 0$ The indices of cells are sorted by traffic demand, with highestdemand cells at the bottom. The right map depicts the spatial distribution of the $N _ { c } = 8 0$ cells served by the satellite, where color intensity represents traffic demand (number of devices per cell). Table II provides the satellite position (latitude, longitude) and the minimum success transmission probability achieved by the proposed B-L2A method for each scenario.

TABLE II  
THE POSITION (LATITUDE, LONGITUDE) OF THE SATELLITE AND THE MINIMUM SUCCESS TRANSMISSION PROBABILITY ACHIEVED BY THE PROPOSED B-L2A METHOD FOR THE SCENARIOS CONSIDERED IN FIG. 4

<table><tr><td>Exp</td><td>Latitude</td><td>Longitude</td><td>Minimum success probability</td></tr><tr><td>(a)</td><td>52.3</td><td>9.0</td><td>0.8772</td></tr><tr><td>(b)</td><td>38.7</td><td>-79.0</td><td>0.7815</td></tr><tr><td>(c)</td><td>42.9</td><td>-8.7</td><td>0.7413</td></tr><tr><td>(d)</td><td>50.4</td><td>-7.7</td><td>0.7003</td></tr></table>

The four scenarios demonstrate how the proposed B-L2A algorithm adapts to increasing traffic demand disparity. Fig. 4(a) presents a scenario with low demand variation, where traffic is relatively uniformly distributed across cells. The resulting beam-hopping pattern shows more balanced allocation across cells, with most cells receiving comparable numbers of time slots. Fig. 4(b) shows a scenario with moderate demand imbalance, where a small number of cells exhibit large demand. The algorithm responds by allocating additional time slots to these cells while maintaining coverage for the remaining cells.

Fig. 4(c) and (d) illustrate scenarios with high demand concentration. The beam-hopping patterns show clear adaptation, with dense allocations in the high-demand cells (lower rows) visible as horizontally extended bright regions, while upper rows receive minimal allocations (1-3) time slots). An important observation from scenarios (c) and (d) is that beam allocations do not increase monotonically with cell traffic demand. This is due to the geographic distribution of cells, where isolated high-demand cells receive fewer time slots than similarly high-demand cells located near other dense cells. When high-demand cells are geographically close to each other, particularly in urban regions, the algorithm allocates additional time slots to mitigate the increased inter-beam interference caused by simultaneously illuminating neighboring cells.

![](images/6f4ffd023414574372b6e1e7a8991bc172454524c825f22bf5adb084d51be587.jpg)  
Fig. 5. Convergence curves of the proposed B-A and B-L2A methods versus AO iterations.

These visualizations demonstrate that the proposed B-L2A method effectively generates demand-aware beam-hopping patterns that adapt to diverse traffic distributions. The algorithm achieves a balance between maximizing resource utilization in high-demand areas and maintaining fairness across all served cells. The progression from uniform to highly imbalanced demand scenarios also reveals that achieving high minimum success transmission probability becomes more challenging as demand imbalance increases, highlighting the fundamental trade-off between efficiency and fairness in resource allocation under severe demand asymmetry.

## C. Convergence of Alternative Optimization

Fig. 5 illustrates the convergence curves of the proposed methods versus the number of AO iterations. Both B-A and B-L2A demonstrate a steady increase in success probability over approximately five iterations, followed by stable convergence. While the proposed methods maximize the average success transmission probability during the decoding success probability maximization phase, they also improve the minimum success transmission probability throughout the AO iterations. These results confirm the reliability and effectiveness of the AO approach used in the proposed methods.

## D. Scalability and Computational Complexity

Fig. 6 compares the minimum success transmission probability as a function of the total number of served cells $( N _ { c } )$

![](images/4beff74534ef1a16182b25b0d5c2cd17a4e46bfad0118bf55157b43ab6378b30.jpg)  
Fig. 6. Comparison of the minimum success transmission probabilities in terms of the number of cells and $N _ { b } / N _ { c }$ ratios.

TABLE III  
COMPUTATIONAL TIME (IN SECONDS) REQUIRED BY EACH ALGORITHM TO GENERATE A BEAM-HOPPING PATTERN

<table><tr><td>Cells</td><td>Round robin</td><td>Greedy</td><td>Genetic</td><td>B-A</td><td>B-L2A</td></tr><tr><td>40</td><td> $1.0 \times 10^{-4}$ </td><td> $6.6 \times 10^{-4}$ </td><td>36.72</td><td>0.1453</td><td>0.9636</td></tr><tr><td>80</td><td> $1.0 \times 10^{-4}$ </td><td> $7.8 \times 10^{-4}$ </td><td>88.95</td><td>0.2621</td><td>2.5573</td></tr><tr><td>120</td><td> $1.1 \times 10^{-4}$ </td><td> $8.9 \times 10^{-4}$ </td><td>186.26</td><td>0.4142</td><td>5.2156</td></tr><tr><td>160</td><td> $1.0 \times 10^{-4}$ </td><td> $1.1 \times 10^{-3}$ </td><td>455.92</td><td>0.5986</td><td>7.6184</td></tr></table>

which varies from 40 to 160. To maintain a consistent resource ratio across these scenarios, the number of available beams $( N _ { b } )$ is scaled accordingly, maintaining fixed $N _ { b } / N _ { c }$ ratios of 0.075 and 0.05. Fig. 6 shows that the minimum success probability for all methods degrades as the number of cells increases, when the ratio $N _ { b } / N _ { c }$ is fixed. This occurs because serving a larger number of cells requires covering a wider geographical area, which inevitably includes cells at lower elevation angles. These cells experience higher pathloss and reduced antenna gain, leading to lower overall minimum performance. The results also confirm that a higher $N _ { b } / N _ { c }$ ratio improves performance, as the capacity gains from additional beam availability exceed the performance penalty from increased inter-beam interference. When comparing the algorithms, our proposed B-L2A and B-A methods consistently outperform the greedy and round robin benchmarks across all tested scenarios. While the genetic method performs reasonably well for a small number of cells, and even shows marginal gains over B-A for small-scale $( N _ { c } = 4 0 )$ , its performance degrades much more sharply than our proposed methods as $N _ { c }$ increases. This performance gap becomes significantly pronounced at lower $N _ { b } / N _ { c }$ ratios, where resource allocation becomes more critical.

Table III presents the computational time (in seconds) required by each algorithm to generate a beam-hopping pattern as $N _ { c } .$ , the key parameter affecting complexity, is varied. The experiments were performed using an Intel Core i9-12900K processor with Ubuntu 22.04 LTS. The table shows that the proposed methods have a clear trade-off between performance and computational complexity. The B-L2A algorithm consistently achieves the highest success transmission probability across all tested configurations. This superior performance, however, comes at the cost of higher computational complexity. In contrast, the B-A algorithm provides competitive performance, but with more moderate computational complexity. Therefore, the choice between the algorithms depends on system priorities: B-L2A provides the highest performance, whereas B-A offers a computationally less demanding yet highly effective alternative. Although the genetic method demonstrates performance comparable to the proposed B-A method in certain scenarios (see Fig. 6), it incurs significantly higher computational complexity, making it impractical compared to the proposed approaches.

## VI. CONCLUSION

In this paper, we addressed the beam-hopping pattern design problem for LEO satellite communication systems with grant-free random access. To tackle this challenging binary optimization problem, we proposed an AO-based algorithm that iteratively maximizes both the collision avoidance rate and the decoding success probability. Specifically, the collision avoidance rate is optimized by determining the number of beam illuminations for each cell using a bisection method. Given this allocation, the ADMM framework is employed to determine the beam-hopping pattern that maximizes the decoding success probability by mitigating inter-beam interference. Through extensive simulations, we validated the effectiveness of the proposed algorithms, demonstrating substantial performance gains over other benchmarks. Future research directions include extending our optimization framework by incorporating communication resource allocation in the frequency or power domain. Another promising avenue is the joint optimization of beam-hopping patterns for multi-satellite systems.

## APPENDIX A PROOF OF LEMMA 1

We prove Lemma 1 by contradiction. The function $f _ { i } ( \xi )$ in (14) satisfies the constraints $C _ { 1 } ^ { \prime } , C _ { 3 }$ and $C _ { 4 }$ in $\mathcal { P } _ { 2 } ^ { \prime }$ . For the feasible point $( \mathbf { b } , \xi )$ , we have $_ i ( \xi ) \le \operatorname* { m a x } ( [ \bar { f } _ { i } ( \xi ) ] , 1 ) \le b _ { i }$ $\forall i \in \mathcal { N } _ { c } .$ Suppose that $\begin{array} { r } { \sum _ { i } b _ { i } ^ { * } < N _ { s l o t } N _ { b } } \end{array}$ , then $\Sigma _ { i } \mathnormal { f } ( \xi ^ { * } ) \leq$ $\begin{array} { r } { \sum _ { i } b _ { i } ^ { * } \le N _ { s l o t } N _ { b } - 1 } \end{array}$ . From the condition of the lemma,

$$
\lim _ {\xi \rightarrow \xi^ {*} +} \sum_ {i} f _ {i} (\xi) - 1 \leq \sum_ {i} f \left(\xi^ {*}\right) \leq N _ {s l o t} N _ {b} - 1.\tag{36}
$$

From the inequality, we can find that there exists a constant $\epsilon > 0$ which satisfies $\begin{array} { r } { \sum _ { i } f _ { i } ( \xi ^ { * } + \epsilon ) \le N _ { s l o t } N _ { b } } \end{array}$ . This implies that we can find a feasible $\xi$ larger than $\xi ^ { * }$ , which contradicts the optimality of $\xi ^ { * }$ . Therefore, $\begin{array} { r } { \sum _ { i } b _ { i } ^ { * } = N _ { s l o t } N _ { b } } \end{array}$ holds.

We again exploit the contradiction to show that the optimal point $( \mathbf { b } ^ { * } , \xi ^ { * } )$ is unique. Let $\xi ^ { * }$ be an optimal value of the problem $\mathcal { P } _ { 2 } ^ { \prime }$ . Since the objective function is $\xi$ itself, the optimal value $\xi ^ { * }$ is unique. On the other hand, any b which satisfies all constraints of the problem can be an optimal value and the function $f _ { i } ( \xi ^ { * } )$ is a candidate for b. We set $b _ { i } ^ { * } ~ = ~ f _ { i } ( \xi ^ { * } ) , ~ \forall i \in \mathcal { N } _ { c }$ with $\mathbf b ^ { * } = [ b _ { 1 } ^ { * } , \cdots , b _ { N _ { c } } ^ { * } ] ^ { \mathsf { T } }$ This allocation is an optimal point as $f _ { i } ( \xi )$ satisfies all the constraints. Suppose that there exists another optimal point $( \bar { \mathbf { b } } ^ { * } , \xi ^ { * } )$ such that $\bar { \mathbf { b } } ^ { * } \neq \mathbf { b } ^ { * }$ , where $\bar { \mathbf { b } } ^ { * } = [ \bar { b } _ { 1 } ^ { * } , \cdots , \bar { \bar { b } } _ { N _ { c } } ^ { * } ] ^ { \mathsf { T } }$ . There are some indexes $i \in \mathcal { N } _ { c }$ where $\bar { b } _ { i } ^ { * } \neq b _ { i } ^ { * }$ . Both $\mathbf { b } ^ { * }$ and $\bar { \mathbf { b } } ^ { * }$ satisfy the equation $\begin{array} { r } { \sum _ { i } b _ { i } ^ { * } = \sum _ { i } \bar { b } _ { i } ^ { * } = \bar { N } _ { s l o t } N _ { b } } \end{array}$ . Therefore, there exists $i \ \in \ \mathcal { N } _ { c }$ such that ${ \bar { b } } _ { i } ^ { * } ~ < ~ b _ { i } ^ { * } ~ = ~ f _ { i } ( \xi ^ { * } )$ ), which contradicts $f _ { i } ( \xi ^ { * } ) \leq \bar { b } _ { i } ^ { * }$

## APPENDIX B

## PROOF OF THEOREM 1

The function $f _ { i } ( \xi )$ in (14) increases monotonically for $0 <$ $\xi ~ < ~ P _ { d , i } ^ { l o w } ( \mathbf { X } )$ . Therefore, the sum $\sum _ { i } f _ { i } ( \xi )$ also increases monotonically for $0 < \xi < P _ { d . i } ^ { l o w } ( \mathbf { X } )$ . Suppose that $\xi _ { \ell } ^ { k } \leq \xi ^ { * } \leq$ $\xi _ { u } ^ { k }$ and the optimal point $( \mathbf { b } ^ { * } , \xi ^ { * } )$ , which is unique, satisfies $\begin{array} { r } { \sum _ { i \in \mathcal { N } _ { c } } b _ { i } ^ { * } = N _ { s l o t } N _ { b } . \mathrm { ~ I f ~ } \sum f _ { i } ( \xi _ { m } ) \le N _ { s l o t } N _ { b } , \xi _ { m } ^ { k } \le \xi ^ { * } } \end{array}$ due to the monotonically increasing property, and we can set as lower bound $\xi _ { \ell } ^ { k + 1 } \overset { \circ } { = } \xi _ { m } ^ { k } . \mathrm { I f } \ \overset {  } { { \sum } } \dot { f } _ { i } ( \xi _ { m } ) \overset {  } { > } N _ { s l o t } N _ { b } , \xi _ { m } ^ { k } > \xi ^ { * }$ so that we can set as upper bound $\xi _ { u } ^ { k + 1 } = \xi _ { m } ^ { k }$ . Therefore, if $\xi _ { u } ^ { k }$ and $\xi _ { \ell } ^ { k }$ are the upper and lower bound at iteration $k ,$ the $\bar { \xi } _ { u } ^ { k + 1 }$ and $\xi _ { \ell } ^ { k + 1 }$ are also the upper bound and lower bound at iteration $k + 1$ , with one updated to $\xi _ { m } ^ { k }$ . The error $\epsilon ^ { k }$ can expressed as

$$
| \epsilon^ {k + 1} | = | \xi^ {*} - \xi_ {\ell} ^ {k + 1} | \leq \xi_ {u} ^ {k + 1} - \xi_ {\ell} ^ {k + 1} = \frac {1}{2} (\xi_ {u} ^ {k} - \xi_ {\ell} ^ {k}) = \frac {1}{2} \epsilon^ {k}.\tag{37}
$$

This shows linear convergence of the bisection method to the unique optimal point.

## REFERENCES

[1] O. Kodheli et al., “Satellite communications in the new space era: A survey and future challenges,” IEEE Commun. Surveys Tuts., vol. 23, no. 1, pp. 70–109, 1st Quart., 2021.

[2] M. M. Azari et al., “Evolution of non-terrestrial networks from 5G to 6G: A survey,” IEEE Commun. Surveys Tuts., vol. 24, no. 4, pp. 2633–2672, 4th Quart., 2022.

[3] Z. Xiao et al., “LEO satellite access network (LEO-SAN) toward 6G: Challenges and approaches,” IEEE Wireless Commun., vol. 31, no. 2, pp. 89–96, Apr. 2024.

[4] J. P. Choi and V. W. S. Chan, “Optimum power and beam allocation based on traffic demands and channel conditions over satellite downlinks,” IEEE Trans. Wireless Commun., vol. 4, no. 6, pp. 2983–2993, Nov. 2005.

[5] L. Yu, J. Wan, K. Zhang, F. Teng, L. Lei, and Y. Liu, “Spaceborne multibeam phased array antennas for satellite communications,” IEEE Aerosp. Electron. Syst. Mag., vol. 38, no. 3, pp. 28–47, Mar. 2023.

[6] J. Anzalchi et al., “Beam hopping in multi-beam broadband satellite systems: System simulation and performance comparison with nonhopped systems,” in Proc. 5th Adv. Satellite Multimedia Syst. Conf. 11th Signal Process. Space Commun. Workshop (ASMS/SPSC), Sep. 2010, pp. 248–255.

[7] Q. Zhao, Y. Hu, Z. Pang, and D. Ren, “Beam hopping for LEO satellite: Challenges and opportunities,” in Proc. Int. Conf. Culture-Oriented Sci. Technol. (CoST), Aug. 2022, pp. 319–324.

[8] SpaceX. (Feb. 2025). Starlink Direct to Cell Service Now Available. Accessed: Mar. 30, 2025. [Online]. Available: https://www.starlink.com/ public-files/DIRECT TO CELL SERVICE FEB 25.pdf

[9] J. Jiao, S. Wu, R. Lu, and Q. Zhang, “Massive access in space-based Internet of Things: Challenges, opportunities, and future directions,” IEEE Wireless Commun., vol. 28, no. 5, pp. 118–125, Oct. 2021.

[10] Physical Layer Procedures for Control, document 3GPP TR 38.213, Jul. 2020.

[11] Y. Liu, Y. Deng, M. Elkashlan, A. Nallanathan, and G. K. Karagiannidis, “Analyzing grant-free access for URLLC service,” IEEE J. Sel. Areas Commun., vol. 39, no. 3, pp. 741–755, Mar. 2021.

[12] N. Ye, J. Yu, A. Wang, and R. Zhang, “Help from space: Grant-free massive access for satellite-based IoT in the 6G era,” Digit. Commun. Netw., vol. 8, no. 2, pp. 215–224, Apr. 2022.

[13] Y. Feng, Y. Sun, and M. Peng, “Performance analysis in satellite communication with beam hopping using discrete-time queueing theory,” IEEE Internet Things J., vol. 11, no. 7, pp. 11679–11692, Apr. 2024.

[14] Y. Li, Z. Luo, W. Zhou, and J. Zhu, “Benefits analysis of beam hopping in satellite mobile system with unevenly distributed traffic,” China Commun., vol. 18, no. 9, pp. 11–23, Sep. 2021.

[15] P. Angeletti, D. Fernandez Prim, and R. Rinaldo, “Beam hopping in multi-beam broadband satellite systems: System performance and payload architecture analysis,” in Proc. 24th AIAA Int. Commun. Satell. Syst. Conf., Jun. 2006, pp. 5376–5385.

[16] Z. Lin, Z. Ni, L. Kuang, C. Jiang, and Z. Huang, “Dynamic beam pattern and bandwidth allocation based on multi-agent deep reinforcement learning for beam hopping satellite systems,” IEEE Trans. Veh. Technol., vol. 71, no. 4, pp. 3917–3930, Apr. 2022.

[17] A. Wang, L. Lei, E. Lagunas, A. I. Perez-Neira, S. Chatzinotas, and´ B. Ottersten, “Joint optimization of beam-hopping design and NOMAassisted transmission for flexible satellite systems,” IEEE Trans. Wireless Commun., vol. 21, no. 10, pp. 8846–8858, Oct. 2022.

[18] Z. Lin, Z. Ni, L. Kuang, C. Jiang, and Z. Huang, “Multi-satellite beam hopping based on load balancing and interference avoidance for NGSO satellite communication systems,” IEEE Trans. Commun., vol. 71, no. 1, pp. 282–295, Jan. 2023.

[19] Z. Zhang et al., “User activity detection and channel estimation for grantfree random access in LEO satellite-enabled Internet of Things,” IEEE Internet Things J., vol. 7, no. 9, pp. 8811–8825, Sep. 2020.

[20] Y. Li, S. Chen, W. Meng, and J. Wang, “Low-complexity grant-free detection with enhanced message-passing in LEO satellite-IoT,” IEEE Trans. Wireless Commun., vol. 23, no. 12, pp. 19317–19332, Dec. 2024.

[21] C. Guo, X. Chen, J. Yu, and Z. Xu, “Design of joint device and data detection for massive grant-free random access in LEO satellite Internet of Things,” IEEE Internet Things J., vol. 10, no. 8, pp. 7090–7099, Apr. 2023.

[22] B. Shen, Y. Wu, J. An, C. Xing, L. Zhao, and W. Zhang, “Random access with massive MIMO-OTFS in LEO satellite communications,” IEEE J. Sel. Areas Commun., vol. 40, no. 10, pp. 2865–2881, Oct. 2022.

[23] J.-H. Lee, H. Seo, J. Park, M. Bennis, and Y.-C. Ko, “Learning emergent random access protocol for LEO satellite networks,” IEEE Trans. Wireless Commun., vol. 22, no. 1, pp. 257–269, Jan. 2023.

[24] H. Jia, C. Jiang, L. Kuang, and J. Lu, “Adaptive access control and resource allocation for random access in NGSO satellite networks,” IEEE Trans. Netw. Sci. Eng., vol. 9, no. 4, pp. 2721–2733, Jul. 2022.

[25] Q. Li, M. El-Hajjar, K. Cao, C. Xu, H. Haas, and L. Hanzo, “Holographic metasurface-based beamforming for multi-altitude LEO satellite networks,” IEEE Trans. Wireless Commun., vol. 24, no. 4, pp. 3103–3116, Apr. 2025.

[26] V. Mandawaria, C. Majumdar, S. Park, N. Sharma, A. Nigam, and J. Jung, “Grant-free massive access for LEO-satellite based 6G IoT networks,” in Proc. IEEE Globecom Workshops (GC Wkshps), Rio de Janeiro, Brazil, Dec. 2022, pp. 862–867.

[27] I. Brodsky. (Jun. 2018). H3: Uber’s Hexagonal Hierarchical Spatial Index. Uber Technologies. Accessed: Oct. 30, 2024 [Online]. Available: https://www.uber.com/blog/h3

[28] Study on New Radio (NR) to Support Non-Terrestrial Networks, document 3GPP TR 38.811, Oct. 2020.

[29] NASA Socioeconomic Data and Applications Center (SEDAC). (Dec. 2018).Gridded Population of the World, Version 4 (GPWv4): Population Density, Revision 11. Accessed: Oct. 30, 2024. [Online]. Available: https://doi.org/10.7927/h49c6vhw

[30] H. S. Jang, B. C. Jung, T. Q. S. Quek, and D. K. Sung, “Resourcehopping-based grant-free multiple access for 6G-enabled massive IoT networks,” IEEE Internet Things J., vol. 8, no. 20, pp. 15349–15360, Oct. 2021.

[31] G. Kochenberger et al., “The unconstrained binary quadratic programming problem: A survey,” J. Combinat. Optim., vol. 28, no. 1, pp. 58–81, Apr. 2014.

[32] J. Linderoth, “A simplicial branch-and-bound algorithm for solving quadratically constrained quadratic programs,” Math. Program., vol. 103, no. 2, pp. 251–282, Jun. 2005.

[33] Q. Zhao, S. E. Karisch, F. Rendl, and H. Wolkowicz, “Semidefinite programming relaxations for the quadratic assignment problem,” J. Combinat. Optim., vol. 2, no. 1, pp. 71–109, Mar. 1998.

[34] G. Li and T. K. Pong, “Global convergence of splitting methods for nonconvex composite optimization,” SIAM J. Optim., vol. 25, no. 4, pp. 2434–2460, Jan. 2015.

[35] H. Xiong et al., “A generalized method for binary optimization: Convergence analysis and applications,” IEEE Trans. Pattern Anal. Mach. Intell., vol. 44, no. 9, pp. 4524–4543, Sep. 2022.

[36] B. Wu and B. Ghanem, “P-box ADMM: A versatile framework for integer programming,” IEEE Trans. Pattern Anal. Mach. Intell., vol. 41, no. 7, pp. 1695–1708, Jul. 2019.

[37] R. Bhatia and P. Rosenthal, “How and why to solve the operator equation AX+XB= Y,” Bull. London Math. Soc., vol. 29, no. 1, pp. 1–21, Jan. 1997.

[38] L. Tongxing, “Solution of the matrix equation AX+XB=C,” Commun. ACM, vol. 37, no. 4, pp. 351–355, Sep. 1986.

[39] MOSEK ApS. (Jul. 2025). MOSEK Optimization Toolbox. Accessed: Mar. 30, 2025. [Online]. Available: https://www.mosek.com

![](images/ac0392ecfd702ea10895bdc954047f3f832b68bed54175b57f37ebab4c21b5c1.jpg)  
Seunghyeon Jeon received the B.S. degree from the School of Electronics Engineering, Kyungpook National University (KNU), Daegu, Republic of Korea, in 2022. He is currently pursuing the Ph.D. degree with the Department of Electrical Engineering, POSTECH, Pohang, Republic of Korea. His main research interests include LEO satellite communication, beam-hopping, doppler shift estimation, and machine learning.

![](images/f664c81c7f4a05d5914772f0441790ca6935b22e2b18607071330fb7730bd699.jpg)

Seonjung Kim (Student Member, IEEE) received the B.S. degree in mathematics and electrical engineering from Pohang University of Science and Technology (POSTECH), Pohang, South Korea, in 2022, where he is currently pursuing the Ph.D. degree with the Department of Electrical Engineering. His main research interests include beamforming, distributed AI, and wireless communications.

![](images/ea5de10edb0d60e5a28fcad6e3284f8d7d5735d8d5bbbda2b197204b0b7dfe03.jpg)

Gyeongrae Im received the B.S. degree in electrical engineering from KAIST, Daejeon, South Korea, in 2013, and the Ph.D. degree in wireless communications from Seoul National University, Seoul, South Korea, in 2019. Since 2019, he has been a Senior Researcher with the Electronics and Telecommunications Research Institute (ETRI), Daejeon. He has been actively contributing to 3GPP standardization, particularly in the area of non-terrestrial networks (NTN), and holds numerous international patents. His research interests include 3GPP-based satellite communication systems, AI-enabled wireless communications, and integrated sensing and communication (ISAC).

![](images/1c191224e07515755b3942ca1ac07de659c68d91eac04aced6d64bf2c4d85292.jpg)

Yo-Seb Jeon (Member, IEEE) received the B.S. (Hons.) and Ph.D. degrees from the Department of Electrical Engineering, Pohang University of Science and Technology (POSTECH), Pohang, South Korea, in 2012 and 2016, respectively.

From September 2016 to August 2018, he was a Post-Doctoral Research Associate with POSTECH. From September 2018 to January 2020, he was a Post-Doctoral Research Fellow with the Department of Electrical Engineering, Princeton University. Since 2020, he has been a Faculty Member of

POSTECH, where he is currently an Associate Professor with the Department of Electrical Engineering. His research interests include wireless communications, distributed AI, and AI/ML for wireless communications. He was a recipient of the TJ PARK Graduate Fellowship from POSTECH (2012–2014). He was a recipient of the 2025 IEEE ComSoc Asia–Pacific Outstanding Young Researcher Award. Since 2024, he has been an Associate Editor of IEEE WIRELESS COMMUNICATIONS LETTERS and an Editor of Journal of Communications and Networks. He was recognized as an Exemplary Reviewer of IEEE TRANSACTIONS ON COMMUNICATIONS from 2021 to 2022 and IEEE WIRELESS COMMUNICATIONS LETTERS in 2024.
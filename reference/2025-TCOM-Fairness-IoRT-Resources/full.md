# Fairness-Based Resource Allocation in Space–Air–Ground Integrated Internet-of-Remote-Things Systems

Rui Tang , Member, IEEE, Liao Ma, Ruizhi Zhang , Student Member, IEEE, Wenli Zhou, Yongjun Xu , Senior Member, IEEE, and Chau Yuen , Fellow, IEEE

Abstract—In this paper, we consider a generalized space-airground integrated Internet-of-remote-things system with multiple unmanned aerial vehicles (UAVs) and low earth orbit satellites. To explore the diverse channel propagation conditions and adapt to the practical transmission environment, we investigate the threedimensional node association among sensors, UAVs, and satellites, the spectrum partition between two-hop data collection links, and the multi-UAV deployment under the probabilistic ground-to-air channel model. Unlike existing works, we address the issue of user fairness by maximizing the minimum amount of collected data among all sensors. To cope with the formulated mixed-integer non-convex problem, we decompose it into two subproblems: a node association and spectrum partition subproblem, and a UAV deployment subproblem. To enhance optimized performance, the above two subproblems are solved alternately using the Lagrange dual decomposition and sequential quadratic programming. Simulations show that the proposed strategy converges within 15 iterations and yields an efficient solution, incurring an average loss of approximately 0.2 percent compared to the result of a brute-force search-based algorithm. Additionally, it outperforms benchmarks based on variable relaxation, successive convex approximation, and deep reinforcement learning under various parameter settings.

Received 6 February 2025; revised 19 June 2025 and 16 August 2025; accepted 18 September 2025. Date of publication 29 September 2025; date of current version 23 December 2025. This work was supported in part by the National Natural Science Foundation of China under Grant 62301450; in part by the Sichuan Provincial Natural Science Foundation under Grant 2024NSFSC1420; and in part by the Fundamental Research Funds of China West Normal University under Grant 22kE007. The work of Yongjun Xu was supported in part by the National Natural Science Foundation of China under Grant U23A20279 and Grant 62271094; in part by the Natural Science Foundation of Chongqing, China, under Grant CSTB2024NSCQ-QCXMX0059; and in part by the Open Research Fund of State Key Laboratory of Millimeter Waves, Southeast University under Grant KN202502-07. The associate editor coordinating the review of this article and approving it for publication was O. L. Alcaraz Lopez.´ (Corresponding authors: Rui Tang; Yongjun Xu.)

Rui Tang, Liao Ma, and Wenli Zhou are with the School of Electronic Information Engineering, the Internet of Things Perception and Big Data Analysis Key Laboratory of Nanchong City, and the Key Laboratory of Optimization Theory and Applications, China West Normal University, Nanchong, Sichuan 637002, China (e-mail: tangrui@cwnu.edu.cn; ml18328932526@stu.cwnu.edu.cn; zwl@stu.cwnu.edu.cn).

Ruizhi Zhang is with the School of Information and Communication Engineering, University of Electronic Science and Technology of China, Chengdu 611731, China (e-mail: 202122011309@std.uestc.edu.cn).

Yongjun Xu is with the School of Communications and Information Engineering, Chongqing University of Posts and Telecommunications, Chongqing 400065, China, and also with the State Key Laboratory of Millimeter Waves, Southeast University, Nanjing 210096, China (e-mail: xuyj@cqupt.edu.cn).

Chau Yuen is with the School of Electrical and Electronics Engineering, Nanyang Technological University, Singapore 639798 (e-mail: chau.yuen@ntu.edu.sg).

Digital Object Identifier 10.1109/TCOMM.2025.3615779

Index Terms—Space-air-ground integrated systems, Internetof-Remote-Things, user fairness, resource allocation, Lagrange dual decomposition, sequential quadratic programming.

## I. INTRODUCTION

W <sup>ITH</sup> <sup>the</sup> <sup>emerging</sup> <sup>exploration</sup> <sup>of</sup> <sup>remote</sup> <sup>areas</sup> <sup>(e.g.,</sup> mountains, deserts, underground, and oceans), the data collection for Internet-of-remote-things (IoRT) systems has received much attention due to the absence of the traditional terrestrial cellular coverage [1], [2], [3]. Thanks to the high flexibility, low economic cost, and easy maneuverability, unmanned aerial vehicle (UAV) communication has been recognized as a promising solution [4], [5]. However, the popular fly-gather-store-based data collection protocol results in poor latency performance, which is unacceptable for delay-sensitive applications (e.g., disaster detection, forest fire prevention, and human rescue). Besides, deploying a dense UAV routing network reduces the latency at the cost of high operational expense, limited serving time, and high processing complexity when covering a large remote area [5]. Hence, enhancing the quality-of-service experience of delay-sensitive applications in a stable, controllable, and cost-efficient manner is critical.

As a key component of non-terrestrial networks, satellite communication has evolved as an alternative technique. However, the direct data transmission from IoRT sensors to satellites leads to a fast power drain as a result of long propagation distances [6], and the battery replacement or charging of IoRT sensors is infeasible due to their unfavorable geographic locations. In this sense, the integration of satellites and UAVs into the IoRT system or the space-air-ground integrated IoRT system is a natural solution, where the collected data at UAVs are further relayed to the core network through satellites [7], [8]. Considering the recent commercialization of Starlink, OneWeb, Kuiper, and Telesat, the low earth orbit (LEO) satellite stands out as the most competitive candidate, and it substantially cuts down the transmission delay compared to medium earth orbit and geostationary earth orbit satellites. In addition to data collection, the LEO satellite can facilitate sensing, localization, and edge computing.

The design of resource allocation is of great importance to enhance the quality-of-service experience in the space-airground integrated IoRT system. However, it faces significant challenges when multiple UAVs, multiple satellites, and multidimensional radio resources are involved. To be more specific, the node association problem among sensors, UAVs, and satellites turns out to be an integer program that is extremely hard to handle. Besides, the competition for radio resources between data collection links and the deployment or trajectory of UAVs can further bring non-convexity and make the problem even more challenging, let alone the complicated non-convex coupling relationship among different types of radio resources. Hence, it is urgent to develop novel resource allocation algorithms to balance the optimized performance and computation complexity [9], [10], [11].

## A. Prior Work

The existing literature on data collection of IoRT systems can be divided into two categories: 1) Tailored to delay-insensitive applications: most prior work focuses on the UAV-based IoRT systems without satellites, and one or more UAVs are deployed to fetch the sensed data from the sensors and return to the central controller after completing the mission. 2) Aiming at improving the quality-of-service experience of delay-sensitive applications: a growing number of researchers begin to integrate the satellites into the above IoRT systems and enable the data relaying from UAVs to the central controller, substantially reducing the end-to-end latency at the cost of increased design complexity.

1) UAV-Based IoRT Systems: The resource allocation of UAV-based IoRT systems has been extensively studied. The main topics include the two-dimensional association between sensors and UAVs, the partition of time slot or spectrum bandwidth between data collection links, and the design of UAV deployment or trajectory. Specifically, instead of planning the flying path under UAV trajectory, UAV deployment determines the hovering position for each UAV so as to reduce the Doppler effect, transmission jitter, and design complexity [4]. Concerning the optimization objective, maximizing the sum bit rate (i.e., spectrum efficiency) [12], [13], [14], [15], [16], [17], [18] and maximizing the ratio of the sum bit rate to the total energy consumption (i.e., energy efficiency) [19], [20], [21], [22], [23], [24], [25] are dominant. However, they both intend to make full use of the multiuser diversity by assigning more radio resources to the links with better channel conditions, which can cause fairness issues [26], [27]. Besides, to improve the freshness of the measurements or status updates from IoRT sensors, the average peak age-of-information and the weighted sum of age-of-information were respectively minimized in [28] and [29], addressing the importance of the end-to-end latency. However, the data transmission scheme from UAVs to the core network remains unconsidered. To cope with the formulated mathematical problems, various optimal or sub-optimal algorithms are proposed depending on different problem structures. Among them, successive convex approximation (SCA) [12], [13], [14], [15], [20], [23], [24], [25], [28] and deep reinforcement learning [17], [18], [19], [22], [29] are the most popular, where the former is usually adopted for non-convex problems with continuous variables, and the latter can even be applied for integer or mixed-integer non-convex problems.

2) Space-Air-Ground Integrated IoRT Systems: Although the integration of UAVs and LEO satellites may not fully support delay-sensitive IoRT applications due to the relatively large propagation distance and round-trip time, it is a more stable, controllable, and cost-efficient solution to enhance the quality-of-service experience of the above applications than those based on pure UAVs and pure satellites. To fully enhance its transmission performance, the node association between UAVs and satellites should be further considered together with the resource partition between the resulting communication links. Besides, the access link for each sensor is made up of two hops, and their coupling relationship should also be addressed. However, the current investigation is still in its infancy, and only limited research exists.

In a single-UAV scenario, the authors in [30] analyzed the outage probabilities of two links reusing the same channel under specified channel fading models and the fixed resource allocation. The UAV deployment and power allocation were jointly optimized in [31] to maximize the secrecy rate in the presence of eavesdroppers, and a SCA-based algorithm was proposed together with an initialization scheme for accelerating the convergence. Besides, the authors in [32] maximized the ergodic achievable bit rate subject to interference constraints in a UAV-enhanced maritime satellite communication system. They proposed an efficient UAV trajectory and power allocation algorithm based on the SCA and bisection search. Considering a system supporting two types of services with different delay requirements, the joint optimization of the UAV deployment, bandwidth allocation, and power control was investigated in [33], where a SCA-based algorithm was proposed to overcome the non-convexity of the formulated problem. The joint routing and traffic scheduling was studied in [34] and formulated as a mixed-integer linear programming problem. The authors proposed distributed heuristic algorithms for both the UAV and sensors to maximize the resource utilization while adapting to the network dynamics. In [35], the authors proposed a deep Q learning-based algorithm to minimize the completion time of data collection by jointly optimizing the UAV trajectory and traffic scheduling.

When it comes to the multi-UAV scenario, the authors in [36] maximized the system throughput by jointly optimizing the user association, UAV trajectory, and power allocation, and proposed an efficient algorithm based on the variable relaxation and SCA. A simplified form of UAV trajectory was investigated in [37] to minimize the energy consumption of UAVs. To solve the resulting integer linear programming, the authors proposed an optimal algorithm based on the Dantzig-Wolfe decomposition and the column generation method, followed by a low-complexity heuristic algorithm suitable for the large-scale scenario. Besides, the user association and UAV trajectory were jointly considered in [38] under a practical but complicated ground-to-air (G2A) channel model by incorporating both the line-of-sight (LoS) and the non-line-of-sight (NLoS) propagation. A deep reinforcement learning-based approach, using the graph neural network and Q learning algorithm, was proposed to deal with the network dynamics and high complexity of the formulated problem. In [39], the authors considered a multi-objective optimization problem and proposed an efficient resource allocation algorithm based on the SCA and variable relaxation.

TABLE I  
LITERATURE COMPARISONS

<table><tr><td>Ref.</td><td>node association model</td><td>G2A channel model</td><td>objectives</td><td>algorithmic design</td></tr><tr><td>[30]</td><td>fixed</td><td>LoS only</td><td>outage probability minimization</td><td>statistical analysis and convex optimization</td></tr><tr><td>[31]</td><td>fixed</td><td>LoS only</td><td>secrecy rate maximization</td><td>SCA and convex optimization</td></tr><tr><td>[32]</td><td>fixed</td><td>LoS only</td><td>ergodic achievable rate maximization</td><td>SCA and bisection method</td></tr><tr><td>[33]</td><td>fixed</td><td>LoS only</td><td>data acquisition efficiency maximization</td><td>SCA and convex optimization</td></tr><tr><td>[34]</td><td>one-dimensional selection</td><td>LoS only</td><td>resource utilization maximization</td><td>heuristic algorithms</td></tr><tr><td>[35]</td><td>one-dimensional selection</td><td>LoS only</td><td>completion time minimization</td><td>deep Q learning</td></tr><tr><td>[36]</td><td>two-dimensional association</td><td>LoS only</td><td>system throughput maximization</td><td>variable relaxation and SCA</td></tr><tr><td>[37]</td><td>two-dimensional association</td><td>LoS only</td><td>energy consumption minimization</td><td>column generation method</td></tr><tr><td>[38]</td><td>two-dimensional association</td><td>hybrid LoS and NLoS</td><td>coverage maximization</td><td>deep Q learning</td></tr><tr><td>[39]</td><td>one-dimensional selection</td><td>LoS only</td><td>multi-objective optimization</td><td>variable relaxation and SCA</td></tr><tr><td>our work</td><td>three-dimensional association</td><td>hybrid LoS and NLoS</td><td>user fairness maximization</td><td>LDD and SQP</td></tr></table>

A comparative analysis between the state-of-the-art literature and our work is given in Table I.

## B. Motivations and Contributions

Based on the above analysis, the limitations of the existing literature lie in the following aspects.

An inflexible system model: Prior works all consider completely fixed or partial node association under a system scenario with one UAV or one satellite [30], [31], [32], [33], [34], [35], [36], [37], [38], [39], and most of them assume an idealistic LoS-dominated G2A channel model [30], [31], [32], [33], [34], [35], [36], [37], [39]. However, each sensor or UAV cannot flexibly select the proper network node to establish a reliable link in a dynamic environment, and this significantly degrades the quality of service when NLoS is further involved in mountainous or forested areas.

• A system-centric problem formulation: Prior works all make full use of multiuser diversity to enhance resource utilization, thereby assigning more radio resources to links with favorable channel conditions. However, this compromises user fairness, which is highly expected in the upcoming user-centric mobile networks.

• An unbalanced algorithmic design on efficiency, complexity, and generalization: The existing algorithms can be classified into the following three categories. 1) The heuristic algorithms (e.g., variable relaxation) can cope with binary variables by relaxing them into continuous [34], [36], [39]. However, they lack a strong mathematical background and require the relaxed problems to be convex. 2) The SCA-based algorithm is widely adopted to solve the UAV deployment problem [31], [32], [33], [36], [39]. However, its convergence conditions are satisfied only when the G2A channel is dominated by the LoS propagation [40]. 3) The deep Q learning algorithm can solve various problems [35], [38]. However, it suffers from quantization error, poor convergence, and generalization issues. Besides, the column generation [37] and the brute-force search may approach the global-optimal solution at the cost of exponential-time complexity [41].

Based on the above observations, the main contributions of our work can be summarized as follows.

• A flexible system model: To enable fast and robust adaptation to dynamic channel conditions, we consider a generalized space-air-ground integrated system with multiple UAVs and LEO satellites and address the complete three-dimensional node association among sensors, UAVs, and satellites, where each sensor can flexibly select the UAV and LEO satellite under a realistic G2A channel model with both LoS and NLoS propagation [42], [43].

• A user-centric problem formulation: To enhance user fairness, we maximize the minimum amount of collected data among all sensors by jointly optimizing threedimensional node association, spectrum partition between two-hop data collection links, and multi-UAV deployment subject to practical constraints.

• A balanced algorithmic design on efficiency, complexity, and generalization: To cope with the challenging resource allocation problem, we decompose it into two subproblems: a node association and spectrum partition subproblem, and a multi-UAV deployment subproblem, which are solved alternately using the Lagrange dual decomposition (LDD) and sequential quadratic programming (SQP). 1) In the LDD-based algorithm, we derive the closed-form expressions of primal variables given the dual variables and ensure the binary nature of node association variables throughout the entire computation process. 2) In the SQP-based algorithm, we address the generalized probabilistic G2A channel model by utilizing second-order derivative information and the line search method. 3) For the complete strategy, we prove the convergence and show the polynomial-time complexity.

• A complete performance evaluation: Based on the simulation results, the proposed strategy exhibits a linear convergence rate and outperforms baselines based on variable relaxation, SCA, and deep reinforcement learning. Compared to a brute-force search-based strategy, it suffers only around 0.2% performance loss while substantially reducing the complexity by six orders of magnitude. In contrast to the greedy maximization of a system-centric performance indicator, it enhances the minimum collected data amount by 16.71 times while compromising the sum collected data amount by only 10.84%.

The remainder of this paper is organized as follows. In Section II, we describe the considered space-air-ground integrated IoRT system and formulate the mathematical model of the resource allocation problem. In Section III, we introduce the proposed resource allocation strategy in detail. Subsequently, the experimental results are presented and analyzed in Section IV, followed by the conclusion drawn in Section V. To enhance the readability, we list the frequently used abbreviations and notations in Table II and Table III, respectively.

TABLE II  
ABBREVIATIONS

<table><tr><td>Abbreviation</td><td>Full Name</td></tr><tr><td>IoRT</td><td>Internet-of-remote-things</td></tr><tr><td>UAV</td><td>Unmanned aerial vehicle</td></tr><tr><td>LEO</td><td>Low earth orbit</td></tr><tr><td>G2A</td><td>Ground-to-air</td></tr><tr><td>A2S</td><td>Air-to-space</td></tr><tr><td>LoS</td><td>Line-of-sight</td></tr><tr><td>NLoS</td><td>Non-line-of-sight</td></tr><tr><td>SCA</td><td>Successive convex approximation</td></tr><tr><td>KKT</td><td>Karush-Kuhn-Tucker</td></tr><tr><td>LDD</td><td>Lagrange dual decomposition</td></tr><tr><td>SQP</td><td>Sequential quadratic programming</td></tr><tr><td>QP</td><td>Quadratic program</td></tr><tr><td>BFGS</td><td>Broyden, Fletcher, Goldfarb, and Shanno</td></tr></table>

TABLE III

MAIN NOTATIONS

<table><tr><td>Notation</td><td>Description</td></tr><tr><td> $\mathcal{I}, M$ </td><td>the set and the number of IoRT sensors</td></tr><tr><td> $\mathcal{U}, N$ </td><td>the set and the number of UAVs</td></tr><tr><td> $\mathcal{S}, K$ </td><td>the set and the number of LEO satellites</td></tr><tr><td> $\alpha_{m}^{\mathrm{I}}, \alpha_{n}^{\mathrm{U}}$ </td><td>spectrum partition variables</td></tr><tr><td> $\beta_{m,n}^{\mathrm{G2A}}, \beta_{n,k}^{\mathrm{A2S}}$ </td><td>user association variables</td></tr><tr><td> $t_{n}^{\mathrm{U}}$ </td><td>UAV hovering time variables</td></tr><tr><td> $\zeta_{n}^{\mathrm{U}}$ </td><td>UAV flying speed variables</td></tr><tr><td> $w_{n}^{\mathrm{U}}$ </td><td>UAV placement variables</td></tr><tr><td> $R_{m,n}^{\mathrm{G2A}}$ </td><td>transmitted data amount of G2A links</td></tr><tr><td> $R_{n,k}^{\mathrm{A2S}}$ </td><td>transmitted data amount of A2S links</td></tr><tr><td> $Q(\zeta_{n}^{\mathrm{U}})$ </td><td>propulsion power consumption of UAVs</td></tr><tr><td> $\lambda_{m}, \mu_{n}, \nu, \xi$ </td><td>Lagrange multipliers of P4</td></tr><tr><td> $\sigma_{m}^{(i)}, \varsigma_{n}^{(i)}, \tau^{(i)}, \upsilon^{(i)}$ </td><td>step sizes for updating  $\lambda_{m}, \mu_{n}, \nu, \xi$ </td></tr><tr><td> $u$ </td><td>concatenation of all UAV deployment variables</td></tr><tr><td> $\eta$ </td><td>Lagrange multipliers of P7</td></tr><tr><td> $W^{(j)}$ </td><td>exact Hessian matrix of the Lagrangian of P8</td></tr><tr><td> $B^{(j)}$ </td><td>quasi-Newton approximation of  $W^{(j)}$ </td></tr><tr><td> $\gamma_{u}^{(j)}$ </td><td>step sizes in the SQP algorithm</td></tr><tr><td> $\phi$ </td><td>Fletcher&#x27;s merit function</td></tr><tr><td> $\psi$ </td><td>penalty factor in the Fletcher&#x27;s merit function</td></tr><tr><td> $\varrho$ </td><td>contraction factor in the backtracking line search</td></tr><tr><td> $d$ </td><td>error tolerance in the backtracking line search</td></tr></table>

## II. SYSTEM MODEL AND PROBLEM FORMULATION

As shown in Fig. 1, we consider a space-air-ground integrated IoRT system with no terrestrial cellular coverage, where a set of M sensors $\mathcal { T } \ = \ \{ 1 , 2 , \cdot \cdot \cdot , M \} ( m \ \in \ \mathcal { T } )$ are on the ground, a set of N rotary-wing UAVs U = $\{ 1 , 2 , \cdots , N \} ( n , n _ { 1 } , n _ { 2 } \in \mathcal { U } )$ are in the air, and a set of K satellites ${ \mathcal { S } } = \{ 1 , 2 , \cdots , K \} ( k \in { \mathcal { S } } )$ are in a fixed LEO constellation.<sup>1</sup> The above system model widely resides in modern applications, such as the smart agricultural monitoring, disaster detection, forest fire prevention, and remote oceanic surveillance. By employing the popular fly-hover communication protocol [44], the cruise of each UAV is comprised of three segments: it first flies from the initial position to the hovering position for service preparation (e.g., synchronization), it then stays at the hovering position for data collection, and it finally flies back to the initial position for recharging. For simplicity, we assume that each UAV flies at a constant speed $\bar { \zeta _ { n } ^ { \mathbf { U } } }$ , and omit the acceleration and deceleration when it approaches or leaves the initial and hovering positions.

![](images/09083fcb4c29bdc7abf0d1f28bec017ee6b2790e3b81a9aa60f311943146e7f9.jpg)  
Fig. 1. A space-air-ground integrated IoRT system.

The complete data collection process is made up of two stages: In the first stage, each sensor sends the collected data to the associated UAV by using the sub-6GHz band. In the second stage, each UAV, operating in the out-of-band fullduplex mode, decodes and forwards the received data to the connected satellite by using the millimeter-wave band, and each satellite acts as a gateway of the core network that further routes the data to the central controller. Same with the prior work [30], [31], [32], [33], [34], [35], [36], [37], [38], [39], the capacity of the backhaul link from each satellite to the core network is assumed to be higher than the above two-hop access link. Considering the limited energy budget of sensors and the long propagation distance of each A2S link, we avoid the co-channel interference and adopt the frequency-divisionmultiple-access protocol for both the G2A links and the A2S links, where the m-th sensor is assigned with $\alpha _ { m } ^ { \mathrm { I } }$ proportion of the available sub-6GHz band $\bar { B } ^ { \mathrm { G 2 A } }$ and the n-th UAV is allocated with $\alpha _ { n } ^ { \mathrm { U } }$ proportion of the available millimeterwave band $B ^ { \mathrm { A 2 S } }$ . Despite the exempt from the co-channel interference, the spectrum partition among G2A and A2S links and the coupled relationship within the two-hop transmission will also bring the non-convexity as in the case with spectrum sharing.

For the G2A link from the m-th sensor located at $\pmb { w } _ { m } ^ { \mathrm { I } } =$ $( x _ { m } ^ { \mathrm { I } } , y _ { m } ^ { \mathrm { I } } , 0 ) ^ { \mathrm { T } }$ to the n-th UAV hovering at ${ \pmb w } _ { n } ^ { \mathrm { U } } = ( x _ { n } ^ { \mathrm { U } } , y _ { n } ^ { \mathrm { U } } , z _ { n } ^ { \mathrm { U } } ) ^ { \mathrm { T } } .$ the channel gain $g _ { m , n } ^ { \mathrm { G 2 A } } = G _ { m } ^ { \mathrm { I , t r } } G _ { n } ^ { \mathrm { U , r e } } q _ { m , n } ^ { \mathrm { G 2 A } } | h _ { m , n } ^ { \mathrm { G 2 A } } | ^ { 2 }$ consists of the transmit antenna gain of the sensor $G _ { m } ^ { \mathrm { I , t r } }$ , the receive antenna gain of the UAV $G _ { n } ^ { \mathrm { U , r e } }$ , the large-scale path loss $q _ { m , n } ^ { \mathrm { G 2 A } }$ , and the small-scale fading $h _ { m , n } ^ { \mathrm { G 2 A } }$ . In particular, $q _ { m , n } ^ { \mathrm { G 2 A } }$ follows the practical probabilistic model [42], [43]

$$
\begin{array}{l} q _ {m, n} ^ {\mathrm{G2A}} = \chi_ {m, n} ^ {\mathrm{L}} q _ {m, n} ^ {\mathrm{L}} + \chi_ {m, n} ^ {\mathrm{NL}} q _ {m, n} ^ {\mathrm{NL}}, \\ \chi_ {m, n} ^ {\mathrm{L}} = \frac {1}{\varepsilon_ {1} + \mathsf {e} ^ {- \varepsilon_ {2} (\theta_ {m , n} - \varepsilon_ {1})}}, \\ q _ {m, n} ^ {\mathrm{L}} = \left(\frac {c}{4 \pi f ^ {\mathrm{G2A}} | | \boldsymbol {w} _ {m} ^ {\mathrm{I}} - \boldsymbol {w} _ {n} ^ {\mathrm{U}} | |}\right) ^ {2} \frac {1}{\vartheta^ {\mathrm{L}}}, \\ q _ {m, n} ^ {\mathrm{NL}} = \left(\frac {c}{4 \pi f ^ {\mathrm{G2A}} | | \boldsymbol {w} _ {m} ^ {\mathrm{I}} - \boldsymbol {w} _ {n} ^ {\mathrm{U}} | |}\right) ^ {2} \frac {1}{\vartheta^ {\mathrm{NL}}}, \end{array}\tag{1}
$$

where $\chi _ { m , n } ^ { \mathrm { L } }$ and $\chi _ { m , n } ^ { \mathrm { N L } } ~ = ~ 1 - \chi _ { m , n } ^ { \mathrm { L } }$ are the probabilities of the LoS and the NLoS propagation, and $q _ { m , n } ^ { \mathrm { L } }$ and $q _ { m , n } ^ { \mathrm { N L } }$ are the corresponding path gains. In the definition of $\chi _ { m , n } ^ { \mathrm { L } } ,$ $\varepsilon _ { 1 }$ and $\varepsilon _ { 2 }$ are two system parameters relating to the transmission environment, $\mathrm { a n d } \theta _ { m , n } = { \frac { 1 8 0 } { \pi } }$ arcsin $\left( \frac { z _ { n } ^ { \mathrm { U } } } { | | \pmb { w } _ { m } ^ { \mathrm { I } } - \pmb { w } _ { n } ^ { \mathrm { U } } | | } \right)$ is the elevation angle. In the definitions of $q _ { m , n } ^ { \mathrm { L } }$ and $q _ { m , n } ^ { \mathrm { N L } } ,$ c is the speed of light, $f ^ { \mathrm { G 2 A } }$ is the carrier frequency of the sub-6GHz band, and $\vartheta ^ { \mathrm { L } }$ and $\vartheta ^ { \mathrm { N L } }$ are the excessive pathloss coefficients under the two propagation profiles. Based on [32], the small-scale fading is assumed to be Rician with $\begin{array} { r } { h _ { m , n } ^ { \mathrm { G 2 A } } = \sqrt { \frac { K ^ { \mathrm { G 2 A } } } { 1 + K ^ { \mathrm { G 2 A } } } } + \sqrt { \frac { 1 } { 1 + K ^ { \mathrm { G 2 A } } } } \hat { h } _ { m , n } ^ { \mathrm { G 2 A } } } \end{array}$ , where $K ^ { \mathrm { G 2 A } }$ is the Rician factor of G2A links and $\hat { h } _ { m , n } ^ { \mathrm { G 2 A } }$ is a complex Gaussian random variable with zero mean and unit variance.

For the A2S link from the n-th UAV to the k-th satellite, the channel gain<sup>2</sup> can be characterized by [31], [32], [37]

$$
g _ {n, k} ^ {\mathrm{A2S}} = G _ {n} ^ {\mathrm{U,tr}} G _ {k} ^ {\mathrm{S,re}} \frac {c}{4 \pi f ^ {\mathrm{A2S}} d _ {n , k} ^ {\mathrm{A2S}}} \left| h _ {n, k} ^ {\mathrm{A2S}} \right| ^ {2},\tag{2}
$$

where $G _ { n } ^ { \mathrm { U , t r } }$ is the transmit antenna gain of the UAV, $G _ { k } ^ { \mathrm { S , r e } }$ is the receive antenna gain of the satellite, $f ^ { \mathrm { A 2 S } }$ is the carrier frequency of the millimeter-wave band, and $d _ { n , k } ^ { \mathrm { A 2 S } }$ is the transmission distance of the above A2S link. Similar to $h _ { m , n } ^ { \mathrm { G 2 A } }$ , the above small-scale fading is also assumed to be Rician with $\begin{array} { r } { h _ { n , k } ^ { \mathrm { A 2 S } } = \sqrt { \frac { K ^ { \mathrm { A 2 S } } } { 1 + K ^ { \mathrm { A 2 S } } } } + \sqrt { \frac { 1 } { 1 + K ^ { \mathrm { A 2 S } } } } \hat { h } _ { n , k } ^ { \mathrm { A 2 S } } } \end{array}$ , where $K ^ { \mathrm { A 2 S } }$ is the Rician factor of A2S links and $\hat { h } _ { n , k } ^ { \mathrm { A 2 S } }$ is a complex Gaussian random variable with zero mean and unit variance.

To describe the association relationship between sensors and UAVs, we introduce binary $\beta _ { m , n } ^ { \mathrm { G 2 A } }$ : If the m-th sensor is connected to the n-th UAV, then $\beta _ { m , n } ^ { \mathrm { G 2 A } } = 1 ;$ otherwise, $\beta _ { m , n } ^ { \mathrm { G 2 A } } = 0$ . In case of $\beta _ { m , n } ^ { \mathrm { G 2 A } } = 1$ , the transmitted data amount of the G2A link from the m-th sensor to the n-th UAV is defined as

$$
R _ {m, n} ^ {\mathrm{G2A}} = \alpha_ {m} ^ {\mathrm{I}} B ^ {\mathrm{G2A}} t _ {n} ^ {\mathrm{U}} \log_ {2} \left(1 + \frac {p _ {m} ^ {\mathrm{I}} g _ {m , n} ^ {\mathrm{G2A}}}{\alpha_ {m} ^ {\mathrm{I}} B ^ {\mathrm{G2A}} (\sigma_ {n} ^ {\mathrm{U}}) ^ {2}}\right),\tag{3}
$$

where $t _ { n } ^ { \mathrm { U } }$ is the hovering time of the n-th UAV dedicated for data collection, $p _ { m } ^ { \mathrm { I } }$ is the fixed transmit power of the m-th sensor, and $( \sigma _ { n } ^ { \mathrm { U } } ) ^ { 2 }$ is the power spectral density of the background noise at the receiver of the n-th UAV.

Similarly, to describe the association relationship between UAVs and satellites, we introduce binary $\beta _ { n , k } ^ { \mathrm { A 2 S } }$ : If the n-th UAV is connected to the k-th satellite, then $\beta _ { n , k } ^ { \mathrm { { \bar { A } } 2 { \bar { S } } } } = 1 ;$ ; otherwise, $\beta _ { n , k } ^ { \mathrm { A 2 S } } = 0$ . In case of $\beta _ { n , k } ^ { \mathrm { A 2 S } } = 1$ , the transmitted data amount of the A2S link from the n-th UAV to the k-th satellite is defined as

$$
R _ {n, k} ^ {\mathrm{A2S}} = \alpha_ {n} ^ {\mathrm{U}} B ^ {\mathrm{A2S}} t _ {n} ^ {\mathrm{U}} \log_ {2} \left(1 + \frac {p _ {n} ^ {\mathrm{U}} g _ {n , k} ^ {\mathrm{A2S}}}{\alpha_ {n} ^ {\mathrm{U}} B ^ {\mathrm{A2S}} (\sigma_ {k} ^ {\mathrm{S}}) ^ {2}}\right),\tag{4}
$$

where $p _ { n } ^ { \mathrm { U } }$ is the fixed transmit power of the n-th UAV, and $( \sigma _ { k } ^ { \mathrm { S } } ) ^ { 2 }$ is the power spectral density of the background noise at the receiver of the k-th satellite.

Besides, the energy consumption of each UAV is dominated by the propulsion component [44]

$$
\begin{array}{l} Q \left(\zeta_ {n} ^ {\mathrm{U}}\right) = P _ {0} \left(1 + \frac {3 \left(\zeta_ {n} ^ {\mathrm{U}}\right) ^ {2}}{U _ {\mathrm{tip}} ^ {2}}\right) \\ \qquad + P _ {I} \sqrt {\sqrt {1 + \frac {\left(\zeta_ {n} ^ {\mathrm{U}}\right) ^ {4}}{4 v _ {0} ^ {4}}} - \frac {\left(\zeta_ {n} ^ {\mathrm{U}}\right) ^ {2}}{2 v _ {0} ^ {2}}} \\ \qquad + \frac {1}{2} D _ {0} \times \rho \times S \times A \times \left(\zeta_ {n} ^ {\mathrm{U}}\right) ^ {3}, \end{array}\tag{5}
$$

where $P _ { 0 }$ and $P _ { I }$ indicates the blade profile power and induced power in hovering status, $U _ { \mathrm { t i p } }$ is the tip speed of the rotor blade, v<sub>0</sub> is the mean rotor induced velocity in hover, and $( D _ { 0 } , \rho , S , A )$ in the last term denote the fuselage drag ratio, air density, rotor solidity, and rotor disc area, respectively. In particular, Q(0) is the propulsion energy consumption of each UAV when collecting the data at the hovering position.

Based on the above definitions, the joint optimization problem of the node association, spectrum partition, and UAV deployment can be mathematically formulated as

$$
\begin{array}{l} \text {P1:} \max _ {\alpha_ {m} ^ {\mathrm{I}}, \alpha_ {n} ^ {\mathrm{U}}, \beta_ {m, n} ^ {\mathrm{G2A}}, \beta_ {n, k} ^ {\mathrm{A2S}}, t _ {n} ^ {\mathrm{U}}, \zeta_ {n} ^ {\mathrm{U}}, \boldsymbol {w} _ {n} ^ {\mathrm{U}}} \min _ {m} \left\{\sum_ {n} \beta_ {m, n} ^ {\mathrm{G2A}} R _ {m, n} ^ {\mathrm{G2A}} \right\} \\ \text {s.t. C1:0\leq\alpha_ {m} ^{\mathrm{I}}, \alpha_ {n} ^{\mathrm{U}} \leq 1 ,} \\ \text {C2:} \sum_ {m} \alpha_ {m} ^ {\mathrm{I}} \leq 1, \sum_ {n} \alpha_ {n} ^ {\mathrm{U}} \leq 1, \\ \text {C3:} \beta_ {m, n} ^ {\mathrm{G2A}}, \beta_ {n, k} ^ {\mathrm{A2S}} \in \{0, 1 \}, \\ \text {C4:} \sum_ {n} \beta_ {m, n} ^ {\mathrm{G2A}} \leq 1, \sum_ {k} \beta_ {n, k} ^ {\mathrm{A2S}} \leq 1, \\ \text {C5:} \sum_ {m} \beta_ {m, n} ^ {\mathrm{G2A}} R _ {m, n} ^ {\mathrm{G2A}} \leq \sum_ {k} \beta_ {n, k} ^ {\mathrm{A2S}} R _ {n, k} ^ {\mathrm{A2S}}, \\ \text {C6:0\leq\zeta_ {n} ^{\mathrm{U}} \leq\zeta^{\max}}, \\ \text {C7:} z ^ {\min} \leq z _ {n} ^ {\mathrm{U}} \leq z ^ {\max}, \\ \text {C8:2\times\frac{\|\boldsymbol{w}_{n}^{\mathrm{U}} - \boldsymbol{w}_{0}^{\mathrm{U}}\|}{\zeta_{n}^{\mathrm{U}}} Q(\zeta_{n}^{\mathrm{U}}) + t_{n}^{\mathrm{U}}Q(0)} \\ \leq Q ^ {\max}, \\ \text {C9:}\| \boldsymbol{w}_{n_{1}}^{\mathrm{U}} - \boldsymbol{w}_{n_{2}}^{\mathrm{U}}\| \geq d^{\min},\forall n_{1}<   n_{2}. \end{array}
$$

To achieve user fairness, the objective of P1 maximizes the minimum collected data amount among all sensors. C1 shows the range of the two types of spectrum partition variables, and the sum of either type should be no larger than 1, as indicated by C2. C3 presents the binary property of the node association variables, and C4 confines that each sensor can be associated with at most one UAV and each UAV can be connected to at most one satellite. C5 indicates that the sum received data amount of each UAV should be no larger than its sum transmissible data amount. C6 and C7 restrict the range of the flying speed and the altitude of each UAV for safety consideration, where $\zeta ^ { \mathrm { m a x } }$ is the maximum flying speed, and z<sup>min</sup> and z<sup>max</sup> are the lower and upper bounds of the hovering altitude. C8 limits that the sum propulsion energy consumption of each UAV should not exceed the stored energy $Q ^ { \mathrm { m a x } }$ , where ${ \pmb w } _ { 0 } ^ { \mathrm { U } } = ( x _ { 0 } ^ { \mathrm { U } } , y _ { 0 } ^ { \mathrm { U } } , z _ { 0 } ^ { \mathrm { U } } ) ^ { \mathrm { T } }$ is the initial position, and $\begin{array} { r } { \mathbf { \rho } _ { 2 } \times \frac { \Vert \mathbf { w } _ { n } ^ { \mathrm { U } } - \mathbf { w } _ { 0 } ^ { \mathrm { U } } \Vert } { \zeta _ { n } ^ { \mathrm { U } } } } \end{array}$ is the two-way flying time between the initial position and the hovering position for the n-th UAV. Besides, C9 avoids the collision between any two different UAVs by ensuring a minimum protection distance $d ^ { \mathrm { m i n } }$

## III. THE PROPOSED RESOURCE ALLOCATION STRATEGY

Considering the combinatorial nature of node association variables and the non-convexity of the objective and C5, C8, and C9, P1 turns out to be a mixed-integer non-convex optimization problem that can be extremely complicated. Even the pure optimization of the three-dimensional node association is NP-complete [41]. To obtain an efficient sub-optimal solution with low computation complexity, we apply the alternating optimization framework by decomposing P1 into two subproblems: 1) the joint node association and spectrum partition subproblem and 2) the UAV deployment subproblem.

By fixing the values of partial variables, the coupling relationship among the remaining variables can be simplified, and this provides an opportunity to design efficient algorithm for each subproblem.

• For the joint node association and spectrum partition subproblem involving both binary variables and non-convex structures, we resort to the LDD algorithm by leveraging the separability and convexity from the Lagrange dual perspective, and it converges to a local optimal solution satisfying the KKT optimality conditions through a double-layer procedure. Different from the existing heuristic algorithm that is based on the variable relaxation and bounding, the LDD algorithm ensures the binary nature of node association variables during the whole computation process and avoids the bounding error.

• For the continuous UAV deployment subproblem that cannot be well addressed by the first-order approximation-based SCA algorithm, we resort to the SQP algorithm by further using the second-order derivative information, and it also converges to a local optimal solution satisfying the KKT optimality conditions by solving a series of tractable QPs and by adjusting the step sizes according to the line search method.

The above two subproblems are formally defined as follows:

$$
\begin{array}{c} \text {P2:} \max _ {\alpha_ {m} ^ {\mathrm{I}}, \alpha_ {n} ^ {\mathrm{U}}, \beta_ {m, n} ^ {\mathrm{G2A}}, \beta_ {n, k} ^ {\mathrm{A2S}}} \min _ {m} \left\{\sum_ {n} \beta_ {m, n} ^ {\mathrm{G2A}} R _ {m, n} ^ {\mathrm{G2A}} \right\} \\ \text {s.t. C1 - C5.} \end{array}
$$

![](images/297d815a234e29a45375d88a5f7362674200a8b57b4d114530e2358b7a909ae5.jpg)  
Fig. 2. The framework of the proposed resource allocation strategy.

$$
\begin{array}{l} \text {P3:} \max _ {t _ {n} ^ {\mathrm{U}}, \zeta_ {n} ^ {\mathrm{U}}, \boldsymbol {w} _ {n} ^ {\mathrm{U}}} \min _ {m} \left\{\sum_ {n} \beta_ {m, n} ^ {\mathrm{G2A}} R _ {m, n} ^ {\mathrm{G2A}} \right\} \\ \text {s.t. C5 - C9 .} \end{array}
$$

In particular, P2 aims to optimize $( \alpha _ { m } ^ { \mathrm { I } } , \alpha _ { n } ^ { \mathrm { U } } , \beta _ { m , n } ^ { \mathrm { G 2 A } } , \beta _ { n , k } ^ { \mathrm { A 2 S } } )$ under fixed $( t _ { n } ^ { \mathrm { U } } , \zeta _ { n } ^ { \mathrm { U } } , w _ { n } ^ { \mathrm { U } } )$ , while P3 strives to optimize $( t _ { n } ^ { \mathrm { U } } , \zeta _ { n } ^ { \mathrm { U } } , w _ { n } ^ { \mathrm { U } } )$ under fixed $\left( \alpha _ { m } ^ { \mathrm { I } } , \alpha _ { n } ^ { \mathrm { U } } , \beta _ { m , n } ^ { \mathrm { G 2 A } } , \beta _ { n , k } ^ { \mathrm { A 2 S } } \right)$ . As illustrated in Fig. 2, the above two subproblems are alternately solved and their solutions are used to update the fixed variables of each other.<sup>3</sup> In the following, we will sequentially elaborate on the algorithmic details for solving P2 and P3.

## A. The Design of Node Association and Spectrum Partition

It is worth noting that P2 is still a mixed-integer non-convex problem, but we can efficiently solve its dual problem through LDD and thus obtain a sub-optimal solution satisfying the KKT optimality conditions. For ease of exposition, we first recast P2 into a more tractable form.

Proposition 1: P2 can be equivalently transformed into P4

$$
\begin{array}{l} \text {P4:} \max _ {\alpha_ {m} ^ {\mathrm{I}}, \alpha_ {n} ^ {\mathrm{U}}, \beta_ {m, n} ^ {\mathrm{G2A}}, \beta_ {n, k} ^ {\mathrm{A2S}}, \theta} \theta \\ \text {s.t. C1,C3 - C5,} \\ \text {C2:} \sum_ {m} \sum_ {n} \beta_ {m, n} ^ {\mathrm{G2A}} \alpha_ {m} ^ {\mathrm{I}} \leq 1, \sum_ {n} \sum_ {k} \beta_ {n, k} ^ {\mathrm{A2S}} \alpha_ {n} ^ {\mathrm{U}} \leq 1, \\ \text {C10:} \sum_ {n} \beta_ {m, n} ^ {\mathrm{G2A}} R _ {m, n} ^ {\mathrm{G2A}} \geq \theta , \end{array}
$$

where θ is an auxiliary variable.

Proof: The proof can be found in Appendix A.

Based on Lagrange dual theory, the Lagrangian function of P4 can be formally defined in (6) by absorbing the coupling constraints in C2, C5, and C10.

$$
L _ {1} = \theta + \sum_ {m} \lambda_ {m} \left(\sum_ {n} \beta_ {m, n} ^ {\mathrm{G2A}} R _ {m, n} ^ {\mathrm{G2A}} - \theta\right)
$$

<sup>3</sup>Due to space limitations, we assume the full-buffer transmission model for all sensors. When it comes to the finite-buffer counterpart, the transmission delay and the energy consumption are also important performance metrics apart from user fairness. Nevertheless, it can be readily verified that the proposed resource allocation algorithms are applicable to solve the resulting problems with only slight modifications.

$$
\begin{array}{l} + \sum_ {n} \mu_ {n} \left(\sum_ {k} \beta_ {n, k} ^ {\mathrm{A2S}} R _ {n, k} ^ {\mathrm{A2S}} - \sum_ {m} \beta_ {m, n} ^ {\mathrm{G2A}} R _ {m, n} ^ {\mathrm{G2A}}\right) \\ + \nu \left(1 - \sum_ {m} \sum_ {n} \beta_ {m, n} ^ {\mathrm{G2A}} \alpha_ {m} ^ {\mathrm{I}}\right) + \xi \left(1 - \sum_ {n} \sum_ {k} \beta_ {n, k} ^ {\mathrm{A2S}} \alpha_ {n} ^ {\mathrm{U}}\right), \end{array}\tag{6}
$$

where $\lambda _ { m } , ~ \mu _ { n } , ~ \nu ,$ and $\xi$ are non-negative Lagrange multipliers or dual variables associated with the corresponding absorbed constraints. Then, the dual of P4 is expressed as [48]

$$
\begin{array}{c} \text {P5:} \min _ {\lambda_ {m}, \mu_ {n}, \nu , \xi \geq 0} \max _ {\alpha_ {m} ^ {\mathrm{I}}, \alpha_ {n} ^ {\mathrm{U}}, \beta_ {m, n} ^ {\mathrm{G2A}}, \beta_ {n, k} ^ {\mathrm{A2S}}, \theta} L _ {1} \\ \text {s.t. C1,C3,C4.} \end{array}
$$

To efficiently solve P5, we commonly adopt an iterative process: The primal variables $( \alpha _ { m } ^ { \mathrm { I } } , \bar { \alpha } _ { n } ^ { \mathrm { U } } , \beta _ { m , n } ^ { \bar { \mathrm { G } } 2 \mathrm { A } } , \beta _ { n , k } ^ { \mathrm { A } 2 \mathrm { S } } , \theta )$ are first optimized to maximize $L _ { 1 }$ under given dual variables $( \lambda _ { m } , \mu _ { n } , \nu , \xi )$ . The dual variables are then updated based on the optimized primal variables. The above two steps are alternatively executed until convergence [48], [49], [50].

1) The Optimization of Primal Variables: Under given nonnegative $\left( \lambda _ { m } , \mu _ { n } , \nu , \xi \right)$ , we first maximize $L _ { 1 }$ by adjusting $( \alpha _ { m } ^ { \mathrm { { I } } } , \alpha _ { n } ^ { \mathrm { { U } } } , \beta _ { m , n } ^ { \mathrm { { G 2 A } } } , \beta _ { n , k } ^ { \mathrm { { A 2 S } } } , \theta )$ , and the resulting problem can be formally defined as

$$
\begin{array}{c} \text {P6:} \max _ {\alpha_ {m} ^ {\mathrm{I}}, \alpha_ {n} ^ {\mathrm{U}}, \beta_ {m, n} ^ {\mathrm{G2A}}, \beta_ {n, k} ^ {\mathrm{A2S}}, \theta} L _ {1} \\ \text {s.t. C1,C3,C4.} \end{array}
$$

Different from the original P4, P6 can be decomposed into multiple tractable subproblems that can be efficiently solved, as concluded in the following proposition.

Proposition 2: Denote by $( { \alpha _ { m } ^ { \mathrm { I } } } ^ { * } , { \alpha _ { n } ^ { \mathrm { U } } } ^ { * } , \beta _ { m , n } ^ { \mathrm { G 2 A } ^ { * } } , \beta _ { n , k } ^ { \mathrm { A 2 S } ^ { * } } , \theta ^ { * } )$ the optimal solutions of P6, then they can be derived as follows:

$$
\beta_ {m, n} ^ {\mathrm{G2A} ^ {*}} = \left\{ \begin{array}{l l} 1, & \text { if } n = \underset {n ^ {\prime}} {\arg \max} O _ {m, n ^ {\prime}} ^ {\mathrm{G2A}} \left(\alpha_ {m, n ^ {\prime}} ^ {\mathrm{I} ^ {*}}\right) \\ & \text { and } O _ {m, n} ^ {\mathrm{G2A}} \left(\alpha_ {m, n} ^ {\mathrm{I} ^ {*}}\right) > 0, \\ 0, & \text { otherwise }, \end{array} \right.\tag{7}
$$

$$
\alpha_ {m} ^ {\mathrm{I} ^ {*}} = \sum_ {n} \beta_ {m, n} ^ {\mathrm{G2A} ^ {*}} \alpha_ {m, n} ^ {\mathrm{I} ^ {*}},\tag{8}
$$

$$
\theta^ {*} = \min _ {m} \sum_ {n} \beta_ {m, n} ^ {\mathrm{G2A} ^ {*}} R _ {m, n} ^ {\mathrm{G2A}} \left(\alpha_ {m} ^ {\mathrm{I} ^ {*}}\right),\tag{9}
$$

$$
\beta_ {n, k} ^ {\mathrm{A2S} ^ {*}} = \left\{ \begin{array}{l l} 1, & \text { if } k = \underset {k ^ {\prime}} {\arg \max} O _ {n, k ^ {\prime}} ^ {\mathrm{A2S}} \left(\alpha_ {n, k ^ {\prime}} ^ {\mathrm{U} ^ {*}}\right) \\ & \text { and } O _ {n, k} ^ {\mathrm{A2S}} \left(\alpha_ {n, k} ^ {\mathrm{U} ^ {*}}\right) > 0, \\ 0, & \text { otherwise }, \end{array} \right.\tag{10}
$$

$$
\alpha_ {n} ^ {\mathrm{U} ^ {*}} = \sum_ {k} \beta_ {n, k} ^ {\mathrm{A2S} ^ {*}} \alpha_ {n, k} ^ {\mathrm{U} ^ {*}},\tag{11}
$$

where $O _ { m , n } ^ { \mathrm { G 2 A } } ( a ) = ( \lambda _ { m } - \mu _ { n } ) R _ { m , n } ^ { \mathrm { G 2 A } } ( a ) - \nu a$ and $O _ { n , k } ^ { \mathrm { A 2 S } } ( a ) =$ $\mu _ { n } R _ { n , k } ^ { \mathrm { A 2 S } } ( a ) - \xi a$ . Besides, $\alpha _ { m , n } ^ { \mathrm { I } } { } ^ { * }$ and $\alpha _ { n , k } ^ { \mathrm { U } } { } ^ { * }$ are intermediate

quantities as defined below

$$
\alpha_ {m, n} ^ {\mathrm{I}} * = \left\{ \begin{array}{l} \min \left\{\frac {- \gamma_ {m , n} ^ {\mathrm{G2A}} / \left(B ^ {\mathrm{G2A}} t _ {n} ^ {\mathrm{U}}\right)}{1 + \mathbb {W} \left(\frac {- 1}{\mathrm{e} ^ {\frac {\ln (2) \nu}{B ^ {\mathrm{G2A}} (\lambda_ {m} - \mu_ {n})} + 1}}\right) ^ {- 1}}, 1 \right\}, \\ \text {if} \lambda_ {m} > \mu_ {n}, \\ 0, \text {otherwise}, \end{array} \right.\tag{12}
$$

$$
\alpha_ {n, k} ^ {\mathrm{U}} * = \left\{ \begin{array}{l} \min \left\{\frac {- \gamma_ {n , k} ^ {\mathrm{A2S}} / \left(B ^ {\mathrm{A2S}} t _ {n} ^ {\mathrm{U}}\right)}{1 + \mathbb {W} \left(\frac {- 1}{\mathrm{e} ^ {\frac {\ln (2) \xi}{B ^ {\mathrm{A2S}}} \mu_ {n}} + 1}\right) ^ {- 1}}, 1 \right\}, \\ \text {if} \mu_ {n} > 0, \\ 0, \text {otherwise}, \end{array} \right.\tag{13}
$$

where $\begin{array} { r l r } { \gamma _ { m , n } ^ { \mathrm { G 2 A } } = } & { { } \frac { p _ { m } ^ { \mathrm { I } } g _ { m , n } ^ { \mathrm { G 2 A } } } { ( \sigma _ { n } ^ { \mathrm { U } } ) ^ { 2 } } , \ \gamma _ { n , k } ^ { \mathrm { A 2 S } } = } & { { } \frac { p _ { n } ^ { \mathrm { U } } g _ { n , k } ^ { \mathrm { A 2 S } } } { ( \sigma _ { k } ^ { \mathrm { S } } ) ^ { 2 } } } \end{array}$ , and $\mathbb { W } ( \cdot )$ is the principle branch of Lambert W function [51].

Proof: The proof can be found in Appendix B.

2) The Updating of Dual Variables: Based on the optimal solution of P6 summarized in Proposition 2, we continue to update the dual variables through the subgradient method [49]

$$
\begin{array}{l} \lambda_ {m} ^ {(i + 1)} = \left[ \lambda_ {m} ^ {(i)} - \sigma_ {m} ^ {(i)} \left(\sum_ {n} \beta_ {m, n} ^ {\mathrm{G2A} ^ {* (i)}} R _ {m, n} ^ {\mathrm{G2A}} \left(\alpha_ {m} ^ {\mathrm{I} ^ {* (i)}}\right) - \theta^ {* (i)}\right) \right] ^ {+}, \\ \mu_ {n} ^ {(i + 1)} = \left[ \mu_ {n} ^ {(i)} - \varsigma_ {n} ^ {(i)} \left(\sum_ {k} \beta_ {n, k} ^ {\mathrm{A2S} ^ {* (i)}} R _ {n, k} ^ {\mathrm{A2S}} \left(\alpha_ {n} ^ {\mathrm{U} ^ {* (i)}}\right) \right. \right. \\ \left. \left. - \sum_ {m} \beta_ {m, n} ^ {\mathrm{G2A} ^ {* (i)}} R _ {m, n} ^ {\mathrm{G2A}} \left(\alpha_ {m} ^ {\mathrm{I} ^ {* (i)}}\right)\right) \right] ^ {+}, \\ \nu^ {(i + 1)} = \left[ \nu^ {(i)} - \tau^ {(i)} \left(1 - \sum_ {m} \sum_ {n} \beta_ {m, n} ^ {\mathrm{G2A} ^ {* (i)}} \alpha_ {m} ^ {\mathrm{I} ^ {* (i)}}\right) \right] ^ {+}, \\ \xi^ {(i + 1)} = \left[ \xi^ {(i)} - v ^ {(i)} \left(1 - \sum_ {n} \sum_ {k} \beta_ {n, k} ^ {\mathrm{A2S} ^ {* (i)}} \alpha_ {n} ^ {\mathrm{U} ^ {* (i)}}\right) \right] ^ {+}, \end{array}\tag{14}
$$

where $( { \alpha _ { m } ^ { \mathrm { I } } } ^ { * ( i ) } , { \alpha _ { n } ^ { \mathrm { U } } } ^ { * ( i ) } , \beta _ { m , n } ^ { \mathrm { G } 2 \mathrm { A } ^ { * ( i ) } } , \beta _ { n , k } ^ { \mathrm { A } 2 \mathrm { S } ^ { * ( i ) } } , \theta ^ { * ( i ) } )$ is the optimal solutions of P6 on the i-th iteration, $[ a ] ^ { + } = \operatorname* { m a x } \{ a , 0 \}$ , and $( \sigma _ { m } ^ { ( i ) } , \varsigma _ { n } ^ { ( i ) } , \tau ^ { ( i ) } , \upsilon ^ { ( i ) } )$ are non-negative step sizes for updating the corresponding dual variables that are non-summable and diminishing [49]. To ensure the boundness of P6 shown in the proof of Proposition $^ { 2 , }$ we further perform $\begin{array} { r } { \lambda _ { m } ^ { ( i + 1 ) } = \frac { \lambda _ { m } ^ { ( i + 1 ) } } { \sum _ { m } \lambda _ { m } ^ { ( i + 1 ) } } } \end{array}$ to maintain $\begin{array} { r } { \sum _ { m } \lambda _ { m } ^ { ( i + 1 ) } = 1 } \end{array}$

Based on the above elaborations, the LDD-based joint node association and spectrum partition algorithm can be summarized in Table IV.

TABLE IV

THE LDD-BASED JOINT NODE ASSOCIATION AND SPECTRUM PARTITION ALGORITHM

Initialization: Set $\epsilon _ { 1 }$ as the error tolerance, $i = 1$ as the iteration number, and I as the maximum iteration. Set all $( \lambda _ { m } ^ { ( 0 ) } , \mu _ { n } ^ { ( 0 ) } , \nu ^ { ( 0 ) } , \xi ^ { ( 0 ) } )$ to small positive numbers, $( { \alpha _ { m } ^ { \mathrm { I } } } ^ { * ( 0 ) } , { \alpha _ { n } ^ { \mathrm { U } } } ^ { * ( 0 ) } , \dot { \beta } _ { m , n } ^ { \mathrm { G 2 A } * \dot { ( 0 ) } } , \dot { \beta } _ { n , k } ^ { \mathrm { A 2 S } * \dot { ( 0 ) } } )$ to the node association and spectrum partition variables obtained in the last iteration of the outer-loop alternating optimization process.

Step 1: Update $( \lambda _ { m } ^ { ( i ) } , \mu _ { n } ^ { ( i ) } , \nu ^ { ( i ) } , \xi ^ { ( i ) } )$ by (14) and $\begin{array} { r } { \lambda _ { m } ^ { ( i ) } = \frac { \lambda _ { m } ^ { ( i ) } } { \sum _ { m } \lambda _ { m } ^ { ( i ) } } . } \end{array}$ Step 2: Solve P6 according to Proposition 2. $\mathrm { I f } ~ i \geq I \ \mathrm { o r } \ | L _ { 1 } ^ { * ( i ) }$ $L _ { 1 } ^ { * ( i - 1 ) } | < \epsilon _ { 1 }$ , where $L _ { 1 } ^ { * ( \bar { i } ) }$ is the optimal objective of P6 on the i-th iteration with $L _ { 1 } ^ { * ( 0 ) } = + \infty ,$ , then the algorithm converges; otherwise, increase i by 1 before going back to Step 1

## B. The Design of UAV Deployment

Considering the non-convex probabilistic G2A channel model $q _ { m , n } ^ { \mathrm { G 2 A } }$ with respect to $\pmb { w } _ { n } ^ { \mathrm { U } }$ in (1) and the non-convexity of all constraints in C8 and C9, it is still challenging to solve P3. Besides, P3 and its relaxed version through the first-order Taylor expansion fail to fulfill the convergence conditions required by the SCA algorithm. To cope with the above issues, we resort to the more generalized and sophisticated SQP algorithm [52]. To ensure the smoothness of the objective, we still introduce the auxiliary variable θ and further restate P3 in a standard minimization form

$$
\begin{array}{l} \text {P7:} \min _ {t _ {n} ^ {\mathrm{U}}, \zeta_ {n} ^ {\mathrm{U}}, \boldsymbol {w} _ {n} ^ {\mathrm{U}}, \theta} - \theta \\ \quad \text {s.t.} \sum_ {n} \beta_ {m, n} ^ {\mathrm{G2A}} R _ {m, n} ^ {\mathrm{G2A}} - \theta \geq 0, \\ \quad \sum_ {k} \beta_ {n, k} ^ {\mathrm{A2S}} R _ {n, k} ^ {\mathrm{A2S}} - \sum_ {m} \beta_ {m, n} ^ {\mathrm{G2A}} R _ {m, n} ^ {\mathrm{G2A}} \geq 0, \\ \zeta_ {n} ^ {\mathrm{U}} \geq 0, \zeta^ {\max} - \zeta_ {n} ^ {\mathrm{U}} \geq 0, \\ z _ {n} ^ {\mathrm{U}} \geq 0, z ^ {\max} - z _ {n} ^ {\mathrm{U}} \geq 0, \\ Q ^ {\max} - 2 \times \frac {\| \boldsymbol {w} _ {n} ^ {\mathrm{U}} - \boldsymbol {w} _ {0} ^ {\mathrm{U}} \|}{\zeta_ {n} ^ {\mathrm{U}}} Q (\zeta_ {n} ^ {\mathrm{U}}) - t _ {n} ^ {\mathrm{U}} Q (0) \geq 0, \\ \| \boldsymbol {w} _ {n _ {1}} ^ {\mathrm{U}} - \boldsymbol {w} _ {n _ {2}} ^ {\mathrm{U}} \| - d ^ {\min} \geq 0, \forall n _ {1} <   n _ {2}. \end{array}
$$

For ease of exposition, we denote the concatenation of all optimization variables by $\textbf { \em u } = \mathbf { \boldsymbol { \phi } } ( t _ { n } ^ { \mathrm { U } } , \zeta _ { n } ^ { \mathrm { U } } , { \pmb w } _ { n } ^ { \mathrm { U } } , \theta )$ , the objective by $f ( { \boldsymbol { \mathbf { \mathit { u } } } } )$ , and all the constraint functions by $\begin{array} { l l } { \mathbf { \boldsymbol { c } } ( \mathbf { \boldsymbol { u } } ) } & { = } \end{array}$ $[ c _ { 1 } ( { \pmb u } ) , c _ { 2 } ( { \pmb u } ) , \cdot \cdot \cdot , c _ { H } ( { \pmb u } ) ] ^ { \mathrm { T } }$ with $c _ { h } ( { \boldsymbol { \mathbf { \mathit { u } } } } ) \geq 0$ and H the number of constraints. Besides, we denote the Lagrange multiplier associated with the the h-th constraint $( \mathrm { i } . \mathrm { e } . , c _ { h } ( \pmb { u } ) \geq 0 )$ by $\eta _ { h }$ and further define $\pmb { \eta } = [ \eta _ { 1 } , \eta _ { 2 } , \cdots , \eta _ { H } ] ^ { \mathrm { T } } .$

At the j-th searching point $\pmb { v } ^ { ( j ) } = \overline { { ( \pmb { u } ^ { ( j ) } , \pmb { \eta } ^ { ( j ) } ) } }$ , the SQP algorithm transforms P7 into a QP by replacing the objective with the quadratic approximation of the Lagrangian function and the constraints with their linear approximations

$$
\begin{array}{l} \text {P8:} \min _ {\boldsymbol {p} _ {u}} \frac {1}{2} \boldsymbol {p} _ {u} ^ {\mathrm{T}} \boldsymbol {W} ^ {(j)} \boldsymbol {p} _ {u} + \nabla_ {u} f (\boldsymbol {u} ^ {(j)}) ^ {\mathrm{T}} \boldsymbol {p} _ {u} \\ \quad \text {s.t.} c _ {h} (\boldsymbol {u} ^ {(j)}) + \nabla_ {u} c _ {h} (\boldsymbol {u} ^ {(j)}) ^ {\mathrm{T}} \boldsymbol {p} _ {u} \geq 0, \forall h = 1, 2, \dots H, \end{array}
$$

where $\pmb { p } _ { u }$ is a set of new variables indicating a descent direction at the current searching point, $\nabla _ { u } f ( \pmb { u } ^ { ( j ) } )$ and $\nabla _ { u } c _ { h } ( { \pmb u } ^ { ( j ) } )$ are respectively the first derivatives of the objective and the the h-th constraint function evaluated at $\mathbf { \pmb { u } } ^ { ( j ) }$ , and $W ^ { ( j ) } =$ $\nabla _ { u u } L _ { 2 } \big ( \boldsymbol { v } ^ { ( j ) } \big )$ is the exact Hessian matrix of the Lagrangian function $L _ { 2 }$ evaluated at $\pmb { v } ^ { ( j ) }$ with $L _ { 2 } = f (  { \boldsymbol { u } } ) - \eta ^ { \mathrm { T } }  { \boldsymbol { c } } (  { \boldsymbol { u } } )$

Denote by $\mathbf { \Delta } _ { p _ { u } ^ { ( j ) * } }$ and ${ \pmb p } _ { \eta } ^ { ( j ) * }$ the optimal primal and dual solutions of P8, then $\pmb { p } _ { u } ^ { ( j ) * }$ can provide a descent direction of P7, and an appropriate step size $\gamma _ { u } ^ { ( j ) }$ can be further computed through the line search method or the trusted-region method. Hence, the next searching point $\pmb { v } ^ { ( j + 1 ) } = ( \pmb { u } ^ { ( j + 1 ) } , \pmb { \eta } ^ { ( j + 1 ) } )$ is updated by $\pmb { u } ^ { ( j + 1 ) } = \pmb { u } ^ { ( j ) } + \gamma _ { u } ^ { ( j ) } \pmb { p } _ { u } ^ { ( j ) * }$ and $\pmb { \eta } ^ { ( j + 1 ) } = \pmb { p } _ { \eta } ^ { ( j ) * }$

In the following, we first illustrate a simple local algorithm that motivates the SQP algorithm and explains the transformation from P7 to P8. Then, we consider the integration of the SQP algorithm with the line search method for achieving convergence from remote starting points in practice.

On the one hand, the optimal solution of P7 can be characterized by the following KKT optimality conditions

$$
\left[ \begin{array}{c} \nabla_ {u} f (\boldsymbol {u}) - (\boldsymbol {a} ^ {\mathrm{act}} (\boldsymbol {u})) ^ {\mathrm{T}}   \boldsymbol {\eta} ^ {\mathrm{act}} \\ \boldsymbol {c} ^ {\mathrm{act}} (\boldsymbol {u}) \end{array} \right] = 0,\tag{15}
$$

where $\boldsymbol { c } ^ { \mathrm { a c t } } ( \boldsymbol { u } )$ is the active set of constraints (i.e., the set of constraints that become active or take equality upon the optimal solution), $\eta ^ { \mathrm { a c t } }$ is the set of Lagrange multipliers associated with the constraints in $\boldsymbol { c } ^ { \mathrm { a c t } } ( \boldsymbol { u } )$ , and $\mathbf { \pmb { a } } ^ { \mathrm { a c t } } ( \pmb { u } )$ is the Jacobian matrix of the constraints in $\boldsymbol { c } ^ { \mathrm { a c t } } ( \boldsymbol { u } )$ . For the above non-linear equation system, we can apply the Newton’s method and approach its optimal solution in an iterative fashion [48]. Denote by $( \pmb { u } ^ { ( j ) } , \pmb { \eta } ^ { \mathrm { a c t } ( j ) } )$ the searching point on the j-th iteration of the Newton’s method, then $\bar { \Delta \mathbf { u } ^ { ( j ) } } = \mathbf { u } ^ { ( j + 1 ) } - \bar { \mathbf { u } } ^ { ( j ) }$ and $\Delta \eta ^ { \mathrm { a c t } ( j ) } = \eta ^ { \mathrm { a c t } ( j + 1 ) } - \eta ^ { \mathrm { a c t } ( j ) }$ can be determined by

$$
\begin{array}{l} \left[ \begin{array}{c c} \boldsymbol {W} ^ {(j)} & - \left(\boldsymbol {a} ^ {\mathrm{act}} (\boldsymbol {u} ^ {(j)})\right) ^ {\mathrm{T}} \\ \boldsymbol {a} ^ {\mathrm{act}} (\boldsymbol {u} ^ {(j)}) & \boldsymbol {0} \end{array} \right] \left[ \begin{array}{c} \Delta \boldsymbol {u} ^ {(j)} \\ \Delta \boldsymbol {\eta} ^ {\mathrm{act} (j)} \end{array} \right] \\ = \left[ \begin{array}{c} - \nabla_ {u} f (\boldsymbol {u} ^ {(j)}) + \left(\boldsymbol {a} ^ {\mathrm{act}} (\boldsymbol {u} ^ {(j)})\right) ^ {\mathrm{T}} \boldsymbol {\eta} ^ {\mathrm{act} (j)} \\ - \boldsymbol {c} ^ {\mathrm{act}} (\boldsymbol {u} ^ {(j)}) \end{array} \right], \end{array}\tag{16}
$$

where 0 is an all-zero matrix with the appropriate size. By subtracting $\left( { \pmb a } ^ { \mathrm { a c t } } ( { \pmb u } ^ { ( j ) } ) \right) ^ { \mathrm { T } } \eta ^ { \mathrm { a c t } ( j ) }$ on both sides of (16), we have

$$
\begin{array}{l} \left[ \begin{array}{c c} \boldsymbol {W} ^ {(j)} & - \left(\boldsymbol {a} ^ {\text {act}} (\boldsymbol {u} ^ {(j)})\right) ^ {\mathrm{T}} \\ \boldsymbol {a} ^ {\text {act}} (\boldsymbol {u} ^ {(j)}) & \boldsymbol {0} \end{array} \right] \left[ \begin{array}{c} \Delta \boldsymbol {u} ^ {(j)} \\ \boldsymbol {\eta} ^ {\text {act} (j)} + \Delta \boldsymbol {\eta} ^ {\text {act} (j)} \end{array} \right] \\ = \left[ \begin{array}{c} - \nabla_ {u} f (\boldsymbol {u} ^ {(j)}) \\ - \boldsymbol {c} ^ {\text {act}} (\boldsymbol {u} ^ {(j)}) \end{array} \right]. \end{array}\tag{17}
$$

On the other hand, when certain assumptions hold as specified in Theorem 18.1 of [52] and when $( \pmb { u } ^ { ( j ) } , \pmb { \eta } ^ { \mathrm { a c t } ^ { ( j ) } } )$ is sufficiently close to the optimal solution of P7, then the unique local optimal solution of P8 has the same active set of constraints with that of the optimal solution of P7. Hence, the unique local optimal solution of P8 can be characterized by the following KKT optimality conditions

$$
\left[ \begin{array}{c} \boldsymbol {W} ^ {(j)} \boldsymbol {p} _ {u} ^ {(j) *} + \nabla_ {u} f (\boldsymbol {u} ^ {(j)}) - \left(\boldsymbol {a} ^ {\mathrm{act}} (\boldsymbol {u} ^ {(j)})\right) ^ {\mathrm{T}} \boldsymbol {p} _ {\eta} ^ {(j) *} \\ \boldsymbol {a} ^ {\mathrm{act}} (\boldsymbol {u} ^ {(j)}) \boldsymbol {p} _ {u} ^ {(j) *} + \boldsymbol {c} ^ {\mathrm{act}} (\boldsymbol {u} ^ {(j)}) \end{array} \right] = 0,\tag{18}
$$

which can be equivalently transformed into

$$
\left[ \begin{array}{c c} \boldsymbol {W} ^ {(j)} & - \left(\boldsymbol {a} ^ {\mathrm{act}} (\boldsymbol {u} ^ {(j)})\right) ^ {\mathrm{T}} \\ \boldsymbol {a} ^ {\mathrm{act}} (\boldsymbol {u} ^ {(j)}) & \boldsymbol {0} \end{array} \right] \left[ \begin{array}{c} \boldsymbol {p} _ {u} ^ {(j) *} \\ \boldsymbol {p} _ {\eta} ^ {(j) *} \end{array} \right] = \left[ \begin{array}{c} - \nabla_ {u} f (\boldsymbol {u} ^ {(j)}) \\ - \boldsymbol {c} ^ {\mathrm{act}} (\boldsymbol {u} ^ {(j)}) \end{array} \right].\tag{19}
$$

By comparing (17) and (19), we learn that the iterative solving of P8 is equivalent to the Newton’s method for the KKT optimality conditions of P7 by updating $\pmb { u } ^ { ( j + 1 ) } = \pmb { u } ^ { ( j ) } + \pmb { p } _ { u } ^ { ( j ) * }$ and $\eta ^ { \mathrm { a c t } ( \check { j } + 1 ) } = p _ { \eta } ^ { ( j ) \ast }$ . However, it is worth mentioning that the assumptions specified in Theorem 18.1 of [52] can be violated in practice when starting from a remote searching point. In this way, the SQP algorithm needs to be integrated with the line search method or the trust-region method. In particular, the line search method modifies the Hessian matrix of the Lagrangian function to make it positive definite, so that P8 can be efficiently solved and its solution is a descent direction of the original objective. Besides, a merit function is also needed to guide the algorithm towards an efficient solution by further computing appropriate step sizes. We will elaborate on the above two modifications in sequence below.

1) The Calculation of a Descent Direction: To ensure the tractability of P8 while securing a descent direction, we can replace $\dot { \pmb { W } } ^ { ( j ) }$ in the objective with the quasi-Newton full Hessian approximation $\boldsymbol { B } ^ { ( \bar { j } ) }$ that is updated via the damped BFGS method (the BFGS method names after its four inventors, i.e., Broyden, Fletcher, Goldfarb, and Shanno) [52]

$$
\boldsymbol {B} ^ {(j + 1)} = \boldsymbol {B} ^ {(j)} - \frac {\boldsymbol {B} ^ {(j)} \boldsymbol {s} ^ {(j)} (\boldsymbol {s} ^ {(j)}) ^ {\mathrm{T}} \boldsymbol {B} ^ {(j)}}{(\boldsymbol {s} ^ {(j)}) ^ {\mathrm{T}} \boldsymbol {B} ^ {(j)} \boldsymbol {s} ^ {(j)}} + \frac {\boldsymbol {r} ^ {(j)} (\boldsymbol {r} ^ {(j)}) ^ {\mathrm{T}}}{(\boldsymbol {s} ^ {(j)}) ^ {\mathrm{T}} \boldsymbol {r} ^ {(j)}},\tag{20}
$$

where $\mathbf { \pmb { s } } ^ { ( j ) }$ and $\pmb { r } ^ { ( j ) }$ are expressed as

$$
\boldsymbol {s} ^ {(j)} = \boldsymbol {u} ^ {(j + 1)} - \boldsymbol {u} ^ {(j)}, \boldsymbol {r} ^ {(j)} = \varphi \boldsymbol {q} ^ {(j)} + (1 - \varphi) \boldsymbol {B} ^ {(j)} \boldsymbol {s} ^ {(j)},\tag{21}
$$

with $\pmb q ^ { ( j ) }$ and ϕ given by

$$
\boldsymbol {q} ^ {(j)} = \nabla_ {u} L _ {2} (\boldsymbol {u} ^ {(j + 1)}, \boldsymbol {\eta} ^ {(j + 1)}) - \nabla_ {u} L _ {2} (\boldsymbol {u} ^ {(j)}, \boldsymbol {\eta} ^ {(j + 1)}),\tag{22}
$$

$$
\varphi = \left\{ \begin{array}{l} 1, \quad \text {if} (\boldsymbol {s} ^ {(j)}) ^ {\mathrm{T}} \boldsymbol {q} ^ {(j)} \geq 0. 2 (\boldsymbol {s} ^ {(j)}) ^ {\mathrm{T}} \boldsymbol {B} ^ {(j)} \boldsymbol {s} ^ {(j)}, \\ \frac {0 . 8 (\boldsymbol {s} ^ {(j)}) ^ {\mathrm{T}} \boldsymbol {B} ^ {(j)} \boldsymbol {s} ^ {(j)}}{(\boldsymbol {s} ^ {(j)}) ^ {\mathrm{T}} \boldsymbol {B} ^ {(j)} \boldsymbol {s} ^ {(j)} - (\boldsymbol {s} ^ {(j)}) ^ {\mathrm{T}} \boldsymbol {q} ^ {(j)}}, \quad \text {otherwise}, \end{array} \right.\tag{23}
$$

where $\nabla _ { u } L _ { 2 }$ is the first derivative of the Lagrangian function $L _ { 2 }$ . Different from $W ^ { ( j ) } , B ^ { ( j ) }$ is always positive definite, and P8 can be well addressed by the interior-point method or the active set method [48].

2) The Calculation of a Step Size: To ensure the convergence of the SQP algorithm from any remote searching point, the merit function is introduced in place of the objective in P7 and used to compute the step size in the framework of the line search method. Without loss of generality, we adopt the Fletcher’s merit function [52]

$$
\phi = f (\boldsymbol {u}) - \sum_ {h = 1} ^ {H} \hat {\eta} _ {h} \left(c _ {h} (\boldsymbol {u}) - \hat {\kappa} _ {h}\right) + \frac {1}{2 \psi} \sum_ {h = 1} ^ {H} | | c _ {h} (\boldsymbol {u}) - \hat {\kappa} _ {h} | | ^ {2},\tag{24}
$$

where $\hat { \eta } _ { h }$ and $\hat { \kappa } _ { h }$ are estimations of the Lagrange multiplier and the slack variable of the h-th constraint in P7, and they can be derived as the optimal Lagrange multiplier and the slack variable of the h-th constraint in P8. Besides, ψ is a penalty parameter. It can been proved that if the quasi-Newton full Hessian approximation $\mathbf { \bar { \mathbf { \delta } } } _ { B } ( \mathcal { j } )$ is positive definite and if $\psi$ is sufficiently small, then $\pmb { p } _ { u } ^ { * }$ turns out to be a descent direction for the above merit function. Afterwards, we can obtain an appropriate step size satisfying the Wolfe conditions according

## TABLE V THE SQP-BASED UAV DEPLOYMENT ALGORITHM

Initialization: In the SQP-based iterations, set $\epsilon _ { 2 }$ as the error tolerance, $j = 1$ as the iteration number, J as the maximum iteration, $\mathbf { \delta } _ { \pmb { u } } ^ { ( 1 ) }$ as the UAV deployment variables obtained in the last iteration of the outer-loop alternating optimization process, and the initial $\pmb { B } ^ { ( 1 ) }$ to be positive definite. In the backtracking line search method, set $\hat { \gamma } = 1$ as the initial step size, $\varrho \in ( 0 , 1 )$ as the contraction factor, and d in (25) to be a small positive number.

Step 1: Replace $W ^ { ( j ) }$ in the objective of P8 with $\pmb { B } ^ { ( j ) }$ from the damped BFGS method. Solve P8 and derive the optimal solution $( p _ { u } ^ { * } , p _ { \eta } ^ { * } )$ by using the interior-point method. Step 2: Initialize $\gamma _ { u } ^ { ( j ) } = \hat { \gamma }$ and keep updating $\gamma _ { u } ^ { ( j ) }$ by $\varrho \gamma _ { u } ^ { ( j ) }$ until (25) is satisfied. It ${ \mathrm { ~ \bf ~ j ~ } } \geq J$ or $D ( \boldsymbol { \mathbf { \mathit { u } } } ^ { ( j ) } ; \boldsymbol { \mathbf { \mathit { p } } } _ { u } ^ { * } ) < \bar { \epsilon } _ { 2 } .$ , then the algorithm converges; otherwise, continue with Step 3. Step 3: Update the next searching point via $\pmb { u } ^ { ( j + 1 ) } = \pmb { u } ^ { ( j ) } + \gamma _ { u } ^ { ( j ) } \pmb { p } _ { u } ^ { * }$ and $\begin{array} { r } { \pmb { \eta } ^ { ( j + 1 ) } = \pmb { p } _ { \eta } ^ { * } . } \end{array}$ Calculate $\dot { \boldsymbol B } ^ { ( j + 1 ) }$ based on (20)−(23) and increase j by 1 before returning to Step 1.

## TABLE VI

THE WHOLE PROPOSED RESOURCE ALLOCATION STRATEGY

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Initialization: Set $\epsilon_{3}$ as the error tolerance, $l = 1$ as the iteration number, $L$ as the maximum iteration, and $(t_n^{\mathrm{U}(1)},\zeta_n^{\mathrm{U}(1)},\boldsymbol{w}_n^{\mathrm{U}(1)})$ as the initial UAV deployment variables.  
Step 1: Solve P2 based on the LDD-based algorithm summarized in Table IV under given $(t_n^{\mathrm{U}(l)},\zeta_n^{\mathrm{U}(l)},\boldsymbol{w}_n^{\mathrm{U}(l)})$ and update $(\alpha_m^{\mathrm{I}(l)},\alpha_n^{\mathrm{U}(l)},\beta_{m,n}^{\mathrm{G2A}(l)},\beta_{n,k}^{\mathrm{A2S}(l)})$ with the obtained solutions.  
Step 2: Solve P3 based on the SQP-based algorithm summarized in Table V under given $(\alpha_m^{\mathrm{I}(l)},\alpha_n^{\mathrm{U}(l)},\beta_{m,n}^{\mathrm{G2A}(l)},\beta_{n,k}^{\mathrm{A2S}(l)})$ and update $(t_n^{\mathrm{U}(l + 1)},\zeta_n^{\mathrm{U}(l + 1)},\boldsymbol{w}_n^{\mathrm{U}(l + 1)})$ with the obtained solutions.  
Step 3: If $l\geq L$ or $O^{(l)} - O^{(l - 1)} &lt; \epsilon_3$, where $O^{(l)}$ is the optimal objective of P3 on the $l$-th iteration with $O^{(0)} = -\infty$, then the algorithm converges; otherwise, increase $l$ by 1 and return to Step 1.
</div>

to the backtracking line search method. In particular, we keep shrinking $\gamma _ { u } ^ { ( j ) }$ by a contraction factor $\varrho$ until

$$
\phi (\boldsymbol {u} ^ {(j)} + \gamma_ {u} ^ {(j)} \boldsymbol {p} _ {u} ^ {*}) \leq \phi (\boldsymbol {u} ^ {(j)}) + d \gamma_ {u} ^ {(j)} D (\boldsymbol {u} ^ {(j)}; \boldsymbol {p} _ {u} ^ {*}),\tag{25}
$$

where $d$ is a parameter used to ensure a sufficient decrease in the merit function, and $D ( \boldsymbol { u } ^ { ( j ) } ; \boldsymbol { p } _ { u } ^ { * } )$ is the directional derivative of $\phi$ in the direction $\mathbf { \nabla } p _ { u } ^ { * }$ evaluated at $\mathbf { \pmb { u } } ^ { ( j ) }$

Based on the above elaborations, the SQP-based UAV deployment algorithm can be summarized in Table V.

## C. The Complete Strategy and Complexity Analysis

Based on the above two subsections, the proposed strategy can be summarized in Table VI, where the LDD-based joint node association and spectrum partition algorithm and the SQP-based UAV deployment algorithm are alternatively executed. The convergence of the proposed strategy is guaranteed by the the following proposition.

Proposition 3: The iterative process in Table VI converges to a local optimal solution of P1.

Proof: The proof can be found in Appendix C.

To ensure a non-empty feasible region for P1 and obtain the initial UAV deployment variables, we first set $\| \pmb { w } _ { n } ^ { \mathrm { U } } - \pmb { w } _ { 0 } ^ { \mathrm { U } } \|$ in C8 as the maximumcoverage distance $d ^ { \operatorname* { m a x } } =$ $\sqrt { ( r ^ { \operatorname* { m a x } } ) ^ { 2 } + \operatorname* { m a x } \{ ( z ^ { \operatorname* { m a x } } - z _ { 0 } ^ { \mathrm { U } } ) ^ { 2 } , ( z _ { 0 } ^ { \mathrm { U } } - z ^ { \operatorname* { m i n } } ) ^ { 2 } \} }$ , where $r ^ { \mathrm { m a x } }$ is a predefined horizontal coverage distance. Then, we minimize the first term in C8 with respect to the flying speed under $\begin{array} { r l } { { } } & { { } \mathrm { C 6 ~ ( i . e . , ~ m i n } _ { \zeta _ { n } ^ { \mathrm { U } } } \frac { 2 d ^ { \mathrm { m a x } } } { \zeta _ { n } ^ { \mathrm { U } } } Q ( \zeta _ { n } ^ { \mathrm { U } } ) ~ \mathrm { s . t } } \end{array}$ . C6). Denote by $\zeta ^ { \mathrm { F } }$ and $Q ^ { \mathrm { F } }$ the optimal flying speed and the corresponding optimal objective of the above problem, then we can set all $\zeta _ { n } ^ { \mathbf { \dot { U } } ^ { ( 1 ) } }$ to $\zeta ^ { \mathrm { F } }$ and set $Q ^ { \mathrm { m a x } }$ to a number that is slightly larger than $Q ^ { \mathrm { F } }$ Besides, we randomly distribute the initial hovering position of each $\mathrm { U A V } ~ { \pmb w } _ { n } ^ { \mathrm { U } ^ { ( 1 ) } }$ within the coverage region satisfying C9 and set the initial time length for data collection as $\begin{array} { r } { \begin{array} { r } { t _ { n } ^ { \mathrm { U } } ^ { ( 1 ) } = \left( Q ^ { \operatorname* { m a x } } - \frac { 2 \| w _ { n } ^ { \mathrm { U } ( 1 ) } - w _ { 0 } ^ { \mathrm { U } } \| } { \zeta _ { n } ^ { \mathrm { U } } ^ { \mathrm { U } } } Q ( \zeta _ { n } ^ { \mathrm { U } } ) \right) / Q ( 0 ) } \end{array} } \end{array}$

Complexity analysis: The main complexity of the LDDbased joint node association and spectrum partition algorithm is on the order of $\begin{array} { r } { \mathcal { O } \left( \left( \frac { R G } { \sqrt { \epsilon _ { 1 } } } \right) ^ { - } ( M N + \mathbf { \bar { \phi } } N K + M + N ) \right) } \end{array}$ where $\begin{array} { r l r } { \mathcal { O } } & { { } } & { \left( \frac { R G } { \sqrt { \epsilon _ { 1 } } } \right) } \end{array}$ is the convergence rate of the subgradient method [49] with $\epsilon _ { 1 }$ the desired accuracy defined in Table IV, R the distance between the initial and the optimal Lagrange multipliers, $G$ the Lipschitz constant of $L _ { 1 } , { \mathcal { O } } ( M N + N K )$ is the main complexity of computing the primal variables based on Proposition 2, and $\mathcal { O } ( M + N )$ is the main complexity of updating the dual variables according to (14). Besides, the main complexity of the SQP-based UAVdeployment algorithm is on theorder of $\begin{array} { r } { \mathcal { O } \left( \log \left( \log \left( \frac { 1 } { \epsilon _ { 2 } } \right) \right) \log \left( \frac { 1 } { \varepsilon _ { 0 } } \right) \sqrt { H } V ^ { 3 . 5 } \right) } \end{array}$ where $\begin{array} { r } { \mathcal { O } \left( \log \left( \log \left( \frac { 1 } { \epsilon _ { 2 } } \right) \right) \right) } \end{array}$ indicates the superlinear convergence rate of the SQP procedure [52] with $\epsilon _ { 2 }$ the desired accuracy defined in Table V, and $\mathcal { O } \left( \log \left( \textstyle \frac { 1 } { \epsilon _ { 0 } } \right) \sqrt { H } V ^ { 3 . 5 } \right)$ is the complexity of the interior-point method when solving each positive definite QP with $\epsilon _ { \mathrm { 0 } }$ the desired accuracy of the interior-point method, $H \ = \ M + 6 N + { \textstyle { \frac { N ( N - 1 ) } { 2 } } }$ the number of constraints, and $\begin{array} { r l r } { V } & { { } = } & { 5 N + 1 } \end{array}$ the number of variables. Finally, the main complexity of the complete strategy is approximated by $\begin{array} { r l } { { \mathcal { O } } ( C ( \frac { 1 } { \epsilon _ { 3 } } ) \ \times } \end{array}$ $\begin{array} { r } { \left( \left( \frac { 1 } { \sqrt { \epsilon _ { 1 } } } \right) \left( M N + N K \right) + \log \left( \log \left( \frac { 1 } { \epsilon _ { 2 } } \right) \right) \log \left( \frac { 1 } { \epsilon _ { 0 } } \right) \sqrt { M } N ^ { 4 . 5 } \right) ) } \end{array}$ where $\begin{array} { r } { { \boxed { C } } \left( { \frac { 1 } { \epsilon _ { 3 } } } \right) } \end{array}$ is the convergence rate of the alternating optimization process that can be case-specific [53], [54], [55] and will be observed in the simulation results.

## IV. SIMULATION RESULTS

We consider a circular remote area where the sensors are all randomly distributed. The initial position of each UAV is above the coordinate origin with a height of $\frac { 1 } { 2 } ( z ^ { \mathrm { m i n } } + z ^ { \mathrm { m a x } } )$ The LEO constellation of satellites is in the same plane with the UAVs at a height of 700km, where three LEO satellites are equally separated and each of them can receive data from all UAVs. The complete settings of system parameters are summarized in Table VII unless otherwise specified, and all numerical results are averaged over 200 independent realizations.

To show the efficiency of the proposed resource allocation strategy, we compare it with the following baselines:

• sgUAV (the single UAV scenario [30], [31], [32], [33], [34], [35]): This baseline considers a special case when only one UAV is available, and the proposed strategy is used to obtain a sub-optimal resource allocation solution.

TABLE VII PARAMETER SETTINGS

<table><tr><td>Parameters</td><td>Settings</td></tr><tr><td colspan="2">1) Parameter settings for G2A links [32], [42], [44]</td></tr><tr><td>Available sub-6GHz band</td><td> $B^{G2A} = 3.6MHz$ </td></tr><tr><td>Parameters in the G2A channel model</td><td> $\varepsilon_1 = 9.6177, \varepsilon_2 = 0.1581$ </td></tr><tr><td>Carrier frequency</td><td> $f^{G2A} = 2.3GHz$ </td></tr><tr><td>Excessive path-loss coefficients</td><td> $\vartheta^{\text{L}} = 1dB, \vartheta^{\text{NL}} = 20dB$ </td></tr><tr><td>Antenna gains</td><td> $G_m^{\text{I,tr}} = G_n^{\text{U,re}} = 0\text{dBi}$ </td></tr><tr><td>Rician factor</td><td> $K^{G2A} = 10dB$ </td></tr><tr><td>Fixed transmit power of sensors</td><td> $p_m^{\text{I}} = 20mW$ </td></tr><tr><td>Power spectral density of the noise</td><td> $(\sigma_n^{\text{U}})^2 = -174\text{dBm/Hz}$ </td></tr><tr><td colspan="2">2) Parameter settings for A2S links [31], [32], [37]</td></tr><tr><td>Available millimeter-wave band</td><td> $B^{A2S} = 50MHz$ </td></tr><tr><td>Carrier frequency</td><td> $f^{A2S} = 24GHz$ </td></tr><tr><td>Antenna gains</td><td> $G_n^{\text{U,tr}} = G_k^{\text{S,re}} = 0\text{dBi}$ </td></tr><tr><td>Rician factor</td><td> $K^{A2S} = 20dB$ </td></tr><tr><td>Fixed transmit power of UAVs</td><td> $p_n^{\text{U}} = 200mW$ </td></tr><tr><td>Power spectral density of the noise</td><td> $(\sigma_k^{\text{S}})^2 = -174dBm/Hz$ </td></tr><tr><td colspan="2">3) Parameter settings for UAVs [44]</td></tr><tr><td>Blade profile power</td><td> $P_0 = 80W$ </td></tr><tr><td>Induced power in hovering status</td><td> $P_I = 88.6W$ </td></tr><tr><td>Tip speed of the rotor blade</td><td> $U_{\text{tip}} = 120m/s$ </td></tr><tr><td>Mean rotor induced velocity in hover</td><td> $v_0 = 4.03m/s$ </td></tr><tr><td>Fuselage drag ratio</td><td> $D_0 = 0.6$ </td></tr><tr><td>Air density</td><td> $\rho = 1.225kg/m^3$ </td></tr><tr><td>Rotor solidity</td><td> $S = 0.05m^3$ </td></tr><tr><td>Rotor disc area</td><td> $A = 0.503m^2$ </td></tr><tr><td>Maximum horizontal coverage distance</td><td> $r^{\max} = 200m$ </td></tr><tr><td>Maximum flying speed of UAVs</td><td> $\zeta^{\max} = 10m/s$ </td></tr><tr><td>Bounds on flying height of UAVs</td><td> $z^{\min} = 20m, z^{\max} = 100m$ </td></tr><tr><td>Protection distance of UAVs</td><td> $d^{\min} = 5m$ </td></tr><tr><td colspan="2">4) Parameter settings for the proposed algorithms [49], [52]</td></tr><tr><td>Error tolerances</td><td> $\epsilon_1 = \epsilon_2 = \epsilon_3 = \epsilon_0 = 10^{-6}$ </td></tr><tr><td>Parameters in the line search method</td><td> $\varrho = 0.5, d = 10^{-4}$ </td></tr></table>

• noOptNA (no optimization of node association [36], [37], [38], [39]): Each sensor is randomly associated with a UAV and each UAV is randomly connected to a LEO satellite. The remaining spectrum partition subproblem and the UAV deployment subproblem are both solved by the SQP under the alternating optimization framework.

• noOptSP (no optimization of spectrum partition [36], [37], [38]): The sub-6GHz band and the millimeterwave band are both equally divided among all requesting links. The remaining node association subproblem and the UAV deployment subproblem are respectively solved by the LDD and SQP under the alternating optimization framework.

• noOptHP (no optimization of UAVs’ hovering positions [30], [34]): The hovering positions of UAVs are randomly distributed within the remote area satisfying the collision avoidance constraints. The remaining joint node association and spectrum partition subproblem and the UAV deployment subproblem (concerning the flying speed and hovering time) are respectively solved by the LDD and SQP under the alternating optimization framework.

• scaUD (the SCA-based UAV deployment under the ideal G2A channel model [30], [31], [32], [33], [34], [35], [36], [37], [39]): The resource allocation variables are optimized by assuming that all G2A channels are dominated by the LoS propagation. Particularly, the joint node association and spectrum partition subproblem and the UAV deployment subproblem are respectively solved by the LDD and SCA [31], [32], [33], [36], [39] under the alternating optimization framework.

• vr+sqpAlg (a variable relaxation-based algorithm [36], [39] assisted by the proposed SQP procedure): The binary node association variables are first relaxed into continuous. After the relaxed P1 is solved by the SQP, the node association solutions are then converted into binary through the greedy bounding scheme, and the remaining resource allocation solutions are further updated based on the SQP under the alternating optimization framework.

drlAlg (a deep reinforcement learning-based algorithm [35], [38]): Considering the continuous property of the spectrum partition and UAV deployment variables, this baseline applies the policy-based deep deterministic policy gradient algorithm [56], [57] to learn the optimal resource allocation policy along with the actor-critic training framework. Compared to the Q learning algorithm and its variants [35], [38], this baseline can avoid the quantization error and improve the training convergence. In the resulting Markov decision process, the state is defined as the global channel state information, the action is defined as the concatenation of the relaxed node association, spectrum partition, and the normalized UAV deployment, and the reward is defined as the difference of the objective of P1 and a penalty depending on the violation of constraints, where the penalty factor is set to the average performance of the proposed strategy. The scale and structure of the involved deep neural networks are similar to those used in [35], and the model parameters are trained by using the stochastic gradient descent method and the Adam solver. In case the output of the trained policy network is infeasible, we project it onto the nearest point within the feasible region.

• bfsAlg (a brute-force search-based algorithm [15]): Due to the combinatorial and non-convex nature of P1, it is NP-hard to obtain its global optimal solution [41]. To control the complexity, we first divide the whole variables into multiple parts: all $\big ( \beta _ { m , n } ^ { \mathrm { G 2 A } } , \beta _ { n , k } ^ { \mathrm { A 2 S } } \big )$ , all $( \alpha _ { m } ^ { \mathrm { I } } , \alpha _ { n } ^ { \mathrm { U } } , t _ { n } ^ { \mathrm { U } } , \zeta _ { n } ^ { \mathrm { U } } )$ and $\pmb { w } _ { n } ^ { \mathrm { U } }$ of each UAV. Then, we resort to the alternating optimization framework and sequentially optimize the variables in each part. Specifically, all $\big ( \bar { \beta } _ { m , n } ^ { \mathrm { G 2 A } } , \beta _ { n , k } ^ { \mathrm { A 2 S } } \big )$ are optimized via the Gurobi toolbox since the subproblem turns out to be an integer linear program [37]. All $( \alpha _ { m } ^ { \mathrm { I } } , \alpha _ { n } ^ { \mathrm { U } } , t _ { n } ^ { \mathrm { U } } , \zeta _ { n } ^ { \mathrm { U } } )$ are optimized by using the monotonic optimization theory since the subproblem can be converted into a special formulation with monotonic objective and constraint functions [58]. For $\pmb { w } _ { n } ^ { \mathrm { U } }$ of each UAV, its feasible region is discretized into $N ^ { \mathrm { { b f s } } } ~ = ~ 1 0 ^ { 4 }$ disjoint points with equal spacing, and the solution is obtained via the exhausted search. The worst-case complexity of bfsAlg is dominated by the first and the last parts, so it can be approximated by $\begin{array} { r } { \mathcal { O } \left( \log \left( \frac { 1 } { \epsilon _ { 3 } } \right) ( N ^ { M } \bar { K } ^ { N } + N ( N ^ { \mathrm { b f s } } ) ^ { 3 } ) \right) } \end{array}$ that is notoriously exponential-time.

![](images/46eacd764f8b4cde0d848fb3ba6c14b3675269529220ed12fef56518220f1d9f.jpg)

Fig. 3. The convergence of the proposed strategy under different numbers of UAVs by fixing M = 30.  
![](images/8cfb441629a5fff40ea828558d1bb597ca6f0d29ed9bd11dc77066b155bb85e4.jpg)  
Fig. 4. The performance comparisons between the proposed strategy and the baselines under different numbers of UAVs by fixing M = 30.

As shown in Fig. 3, we observe the average convergence of the proposed strategy. The proposed strategy converges in around 15 iterations and exhibits a linear convergence rate under different numbers of UAVs.

As depicted in Fig. 4, more node association options are available for each sensor and satellite with the increase in the number of UAVs, and the performance of the proposed strategy is enhanced by utilizing the above diversity through sophisticated optimization techniques. In particular, the proposed strategy outperforms sgUAV by 15.24% on average. Notably, the performance of noOptNA only changes slightly with the increase in the number of UAVs since the node association diversity cannot be fully utilized under the random algorithm. Compared to noOptNA, the proposed strategy improves the performance by 10.22% on average. In contrast to noOptSP and noOptHP, the proposed strategy outperforms them by 14.45% and 11.27% on average by considering more resource allocation variables. Based on the above comparisons, we learn that the optimization of spectrum partition has a stronger impact on the performance than that of node association or UAV deployment. Besides, when only the LoS propagation is assumed for the G2A channel model, the coupling relationship between the G2A channel gains and the UAV deployment variables is substantially simplified, so that the UAV deployment subproblem can be efficiently solved by the SCA. However, the above assumption does not comply with the practical propagation environment [42], [43], and scaUD suffers 6.268% performance loss when the NLoS propagation is further included. Moreover, the proposed strategy outperforms vr+sqpAlg by 3.425% on average since the binary property of node association variables is guaranteed in the LDD-based algorithm without the extra relaxation and bounding procedures. As the bounding error deteriorates with the problem scale, the above performance gain rises with the increase in the number of UAVs.

![](images/e17f0a965f5a469153f7c484b18bf39733c9e68731068cbbd298e56defd1b6af.jpg)  
Fig. 5. The convergence of the proposed strategy under different numbers of sensors by fixing $\bar { N } = 4$

Compared to drlAlg, the proposed strategy leverages the model structure of each subproblem when designing algorithms and secures a feasible solution satisfying all constraints with an average performance gain of 8.585%. Notably, when any system parameter changes (e.g., the number of UAVs), the proposed strategy only needs to be re-executed once. By contrast, drlAlg has to re-train the model parameters of the policy network by using sufficiently large training data. Besides, when instantaneous constraints are involved as in P1, they will be converted into penalty terms in the reward by introducing additional penalty factors. The above factors are hyper-parameters and need to be adjusted through lots of trials and errors. In summary, despite the low complexity of the trained policy network, the training time can overwhelm the execution time of the proposed strategy [59], [60]. Compared to bfsAlg, the proposed strategy substantially cuts down the complexity by 6 orders of magnitude while sacrificing only 0.1935% loss on average in terms of the minimum collected data amount.

As shown in Fig. 5, we observe the average convergence of the proposed strategy under different numbers of sensors. Similar to Fig. 3, it can converge in around 15 iterations with a linear convergence rate.

As illustrated in Fig. 6, the multiuser diversity rises with the increase of M, and more radio resources need to be assigned to unfavorable links. As a result, this reduces the resource utilization or spectrum efficiency and thus worsens the individual collected data amount. Compared to the case with $M \ = \ 1 0 ,$ the performance of the proposed strategy with M = 50 declines by 77.72% on average. Compared to sgUAV, noOptNA, noOptSP, and noOptHP, the proposed strategy fully characterizes the competition for spectrum among data collection links and incorporates more radio resources into the optimization model, resulting in performance gains of 14.59%, 10.04%, 15.31%, and 11.40%, respectively. Taking into account the practical NLoS propagation, the proposed strategy obtains 6.690% higher average performance than scaUD. By leveraging sophisticated optimization techniques, each of the two proposed algorithms obtains an efficient solution of the original intractable subproblem. As verified in Fig. 6, the proposed strategy outperforms vr+sqpAlg and drlAlg by 5.165% and 9.982%, respectively. In contrast to an upper-bound performance obtained from the bfsAlg, the proposed strategy suffers only 0.2050% performance loss while reducing the complexity by 6 orders of magnitude.

![](images/257de0ba66fd90cf1fa34dc0d3b4b76d7eab90d2e07eb1f096f2bc33ba759c51.jpg)  
Fig. 6. The performance comparisons between the proposed strategy and the baselines under different numbers of sensors by fixing N = 4.

![](images/97586802bcd8eb26c9aa3cdc1af172859e1cd2cc1e3fd0c79abf94a6cee5f029.jpg)

![](images/98034a34ee9ec15094bacb31a1f25a00ce141b06cbc30313abe1a2885da69455.jpg)  
Fig. 7. The cumulative distribution functions of the normalized performance loss of the proposed strategy.

In Fig. 7, we further observe the cumulative distribution functions of the normalized performance loss of the proposed strategy (i.e., $\begin{array} { r l r } { \delta } & { { } = } & { \frac { \theta ^ { \mathrm { { b f s } } } - \theta ^ { \mathrm { { p r o p } } } } { \theta ^ { \mathrm { { b f s } } } } } \end{array}$ , where $\theta ^ { \mathrm { p r o p } }$ and $\theta ^ { \mathrm { { b f s } } }$ are the optimized performance of the proposed strategy and bfsAlg) under the above two groups of comparisons. Apart from the minor average performance loss shown in Fig. 4 and Fig. 6, the worst-case performance loss of the proposed strategy is also negligible with 3.515% in Fig. 7(a) and 3.484% in Fig. 7(b). Besides, the performance loss is mostly smaller than 0.5% with a 50% probability in both groups.

![](images/bb214be9dd12a27855b77de7dc28ce6c1a263956924961f9cf8f09c0f0875ec1.jpg)  
Fig. 8. The performance comparisons between the optimization of the minimum collected data amount (MaxMin) and that of the sum collected data amount (MaxThr) by fixing $N = 4$

![](images/71c53b679393ed93659807b0fce3317e84bc9bce6623545fd5d66d3bdbb8b3d3.jpg)  
Fig. 9. The performance comparisons between the proposed strategy and the baselines in terms of the sum collected data amount by fixing $N = 4 .$

In Fig. 8, we demonstrate the advantage of the maximization of the minimum collected data amount (labeled as MaxMin) over that of the sum collected data amount or throughput (labeled as MaxThr). The proposed strategy can be readily extended to the maximization of the throughput by changing the objective function of P1 to $\begin{array} { r } { \sum _ { m } \sum _ { n } \beta _ { m , n } ^ { \mathrm { G } 2 \mathrm { \bar { A } } } \bar { R } _ { m , n } ^ { \mathrm { G } 2 \mathrm { A } } } \end{array}$ . Compared to MaxThr, MaxMin enhances the minimum collected data amount by 16.71 times on average while sacrificing the sum collected data amount by only 10.84%. In Fig. 9, we continue to observe the sum collected data amount of all baselines. For the algorithms except for noOptSP, scaUD, and drlAlg, the spectrum partition is performed and the collected data amounts of all links are almost the same. Hence, the one with a higher minimum collected data amount will also have a higher sum collected data amount. Besides, noOptSP assigns more spectrum to the links with favorable channel conditions than the proposed strategy by dividing the whole spectrum equally among the requesting links. As a result, noOptSP achieves a higher sum collected data amount by 0.9348% at the cost of 15.31% loss in terms of user fairness. The above results reveal the fairness-throughput tradeoff: To maximize the sum collected data amount, more resources should be allocated to the links with good propagation condition to make full use of their advantages. Conversely, user fairness aims to compensate the links with adverse propagation conditions by assigning them with more radio resources. In addition, the proposed strategy still outperforms scaUD and drlAlg by leveraging the complete and accurate channel state information.

![](images/51339d88a64e13e987d57c1ec31eb477259192d95ae104d17a0ac69a35708e05.jpg)  
Fig. 10. The performance variation of the proposed strategy with the change in $\mathbf { \widetilde { \boldsymbol { B } } ^ { G 2 A } }$ and $\dot { z } ^ { \mathrm { m i n } }$ by fixing $M = 3 0$ and ${ \bar { N } } = 4 .$

As depicted in Fig. 10, when $B ^ { \mathrm { G 2 A } }$ is relatively small $( \mathrm { e . g . , \it B ^ { G 2 A } < 1 8 M H z } )$ , the performance of the two-hop link is mainly confined by the capacity of the G2A segment, and the performance can increase almost linearly with the rise of $\bar { B } ^ { \mathrm { G 2 A } }$ . With the increase of $B ^ { \mathrm { G 2 A } } ~ ( \mathrm { e . g . , ~ 1 8 M H z } ~ < ~ $ $B ^ { \mathrm { G 2 A } } ~ < ~ 2 5 . 2 \mathrm { M H z } )$ , the growth rate of the performance declines since the capacity of the A2S segment gradually becomes the bottleneck of the two-hop link as a result of C5. Eventually, when $B ^ { \mathrm { G 2 A } }$ is sufficiently large $( \mathrm { e . g . }$ $B ^ { \mathrm { G 2 A } } > 2 5 . 2 \mathrm { M H z } )$ , the capacity of the G2A segment overwhelms that of the A2S segment, so the performance stays almost unchanged with the increase of $\bar { B } ^ { \mathrm { G 2 A } }$ . The above results can be used to perform network planning for higher resource utilization. Besides, the performance is decreasing with the rise of $z ^ { \mathrm { m i n } }$ since the aggregate channel gain is largely affected by the distance-dependent propagation loss. Compared to the case with $z ^ { \mathrm { m i n } } = 9 0 \mathrm { m }$ , the performance of the proposed strategy with $z ^ { \mathrm { m i n } } = 1 0 \mathrm { m }$ is enhanced by 7.694%. Considering the complex coupling relationship between optimized variables and system parameters, it is non-trivial to explicitly analyze the impact of $B ^ { \mathrm { G 2 A } }$ on the performance gap under different settings of $z ^ { \mathrm { m i n } }$ . Here, we provide a straightforward interpretation: Under two different settings of $z ^ { \mathrm { m i n } } ( { \bf e . g . } , z _ { 1 } ^ { \mathrm { m i n } } \mathrm { a n d } z _ { 2 } ^ { \mathrm { m i n } } )$ , the performance gap induced to the normalized collected data amount of each linkcan be approximated by $\begin{array} { r } { \Delta \hat { R } _ { m , n } ^ { \mathrm { G 2 A } } = B ^ { \mathrm { G 2 A } } \log _ { 2 } \left( 1 + \frac { p _ { m } ^ { \mathrm { I } } g _ { m , n } ^ { \mathrm { G 2 A } } ( z _ { 1 } ^ { \mathrm { m i n } } ) } { B ^ { \mathrm { G 2 A } } ( \sigma _ { n } ^ { \mathrm { U } } ) ^ { 2 } } \right) - } \end{array}$ $\begin{array} { r } { B ^ { \mathrm { G 2 A } } \log _ { 2 } \left( 1 + \frac { p _ { m } ^ { \mathrm { I } } g _ { m , n } ^ { \mathrm { G 2 A } } ( z _ { 2 } ^ { \mathrm { m i n } } ) } { B ^ { \mathrm { G 2 A } } ( \sigma _ { n } ^ { \mathrm { U } } ) ^ { 2 } } \right) \} } \end{array}$ ). Based on the second-order derivative, $\Delta \hat { R } _ { m , n } ^ { \mathrm { G 2 A } }$ is strictly concave in $B ^ { \mathrm { G 2 A } }$ with a unique maximal point. Apart from $\Delta \hat { R } _ { m , n } ^ { \mathrm { G 2 A } }$ , the minimum collected data amount is also affected by the optimized spectrum partition and UAV deployment under the current $B ^ { \bar { \mathrm { G 2 A } } }$ . The numerical results show that the performance gap still exhibits a concave-like property: it first increases and then decreases with the turning point around 18MHz.

## V. CONCLUSION

In this paper, we investigated a resource allocation problem in a space-air-ground integrated IoRT system with multiple UAVs and LEO satellites. Unlike the existing work, we addressed user fairness by jointly considering the threedimensional node association, the spectrum partition among data collection links, and the multi-UAV deployment under the practical probabilistic G2A channel model. To balance performance and complexity, we decomposed the original problem into two subproblems and solved them sequentially. By exploring the model structure of each subproblem, we proposed an LDD-based joint node association and spectrum partition algorithm along with an SQP-based UAV deployment algorithm. Compared to the state-of-the-art baselines that are based on the SCA, variable relaxation, and deep reinforcement learning, the proposed strategy respectively enhanced the minimum collected data amount of all sensors by 5% to 10% under different numbers of sensors. Besides, compared to a brute-force search-based algorithm, the proposed strategy suffers only around 0.2% loss on average while substantially cutting down the computation complexity. In the future, we will study scenarios with imperfect or statistical channel state information and incorporate the mobile edge computing technique to improve end-to-end delay performance.

## APPENDIX A

## THE PROOF OF PROPOSITION 1

To simplify the objective of P2, we first introduce an auxiliary variable θ that is no larger than the minimum collected data amount among all sensors with the help of C10. We can show that C10 takes equality upon the optimum by using the contradiction. Hence, the objective of P2 is equivalent to the combination of the objective of P4 and C10.

To facilitate the LDD, we proceed to make some modifications to C2. Particularly, we note that if a sensor is not associated with any UAV, then there is no meaning to assign any spectrum to it. Hence, $\textstyle \sum _ { m } \alpha _ { m } ^ { \mathrm { I } } \leq 1$ in the original C2 of P2 can be rewritten as

$$
\sum_ {m} \mathbb {I} _ {\left\{\sum_ {n} \beta_ {m, n} ^ {\mathrm{G2A}} \geq 1 \right\}} \alpha_ {m} ^ {\mathrm{I}} \leq 1,\tag{26}
$$

where $\mathbb { I } _ { \mathrm { E } }$ is an indicator function: If event E is true, then $\mathbb { I } _ { \mathrm { E } } ~ = ~ 1 ;$ otherwise, $\mathbb { I } _ { \mathrm { E } } ~ = ~ 0$ . Based on C4, we learn that $\begin{array} { r } { \sum _ { n } \beta _ { m , n } ^ { \mathrm { G 2 A } } \in \{ 0 , 1 \} } \end{array}$ and $\begin{array} { r } { \mathbb { I } _ { \left\{ \sum _ { n } \beta _ { m , n } ^ { \mathtt { G 2 A } } \geq 1 \right\} } = \sum _ { n } \beta _ { m , n } ^ { \mathtt { G 2 A } } } \end{array}$ , so (26) can be equivalently transformed into

$$
\sum_ {m} \sum_ {n} \beta_ {m, n} ^ {\mathrm{G2A}} \alpha_ {m} ^ {\mathrm{I}} \leq 1.\tag{27}
$$

Similarly, we can also show that $\textstyle \sum _ { n } \alpha _ { n } ^ { \mathrm { U } } \leq 1$ in the original C2 of P2 can be equivalently transformed into

$$
\sum \sum \beta_ {n, k} ^ {\mathrm{A2S}} \alpha_ {n} ^ {\mathrm{U}} \leq 1.\tag{28}
$$

Combining (27) and (28), we have shown the equivalence between the original C2 of P2 and its modified version of P4. This completes the proof.

## APPENDIX B THE PROOF OF PROPOSITION 2

Based on the definition in $( 6 ) , L _ { 1 }$ can be simplified to

$$
\begin{array}{l} L _ {1} = \left(1 - \sum_ {m} \lambda_ {m}\right) \theta + \nu + \xi \\ \qquad + \sum_ {m} \sum_ {n} \beta_ {m, n} ^ {\mathrm{G2A}} \left((\lambda_ {m} - \mu_ {n}) R _ {m, n} ^ {\mathrm{G2A}} - \nu \alpha_ {m} ^ {\mathrm{I}}\right) \\ \qquad + \sum_ {n} \sum_ {k} \beta_ {n, k} ^ {\mathrm{A2S}} \left(\mu_ {n} R _ {n, k} ^ {\mathrm{A2S}} - \xi \alpha_ {n} ^ {\mathrm{U}}\right). \end{array}\tag{29}
$$

Considering that the optimal objective of P4 is upper bounded, the optimal objective of its dual P5 should be lower bounded and this implies $\begin{array} { r } { \sum _ { m } \lambda _ { m } = 1 } \end{array}$ . Hence, we can readily have (9) based on the complementary slackness of C10. Besides, we notice that $( \alpha _ { m } ^ { \mathrm { I } } , \bar { \beta } _ { m , n } ^ { \mathrm { G 2 A } } )$ and $\left( \alpha _ { n } ^ { \mathrm { U } } , \beta _ { n , k } ^ { \mathrm { A } 2 \mathrm { S } } \right)$ are independent in $L _ { 1 }$ and all constraints in C1, C3, and C4, so the remaining P6 can be decomposed into two subproblems

$$
\begin{array}{l} \text {P6 - 1:} \max _ {\alpha_ {m} ^ {\mathrm{I}}, \beta_ {m, n} ^ {\mathrm{G2A}}} \sum_ {m} \sum_ {n} \beta_ {m, n} ^ {\mathrm{G2A}} \left((\lambda_ {m} - \mu_ {n})   R _ {m, n} ^ {\mathrm{G2A}} - \nu \alpha_ {m} ^ {\mathrm{I}}\right) \\ \qquad \text {s.t.} 0 \leq \alpha_ {m} ^ {\mathrm{I}} \leq 1, \beta_ {m, n} ^ {\mathrm{G2A}} \in \{0, 1 \}, \sum_ {n} \beta_ {m, n} ^ {\mathrm{G2A}} \leq 1, \\ \text {P6 - 2:} \max _ {\alpha_ {n} ^ {\mathrm{U}}, \beta_ {n, k} ^ {\mathrm{A2S}}} \sum_ {n} \sum_ {k} \beta_ {n, k} ^ {\mathrm{A2S}} \left(\mu_ {n} R _ {n, k} ^ {\mathrm{A2S}} - \xi \alpha_ {n} ^ {\mathrm{U}}\right) \\ \qquad \text {s.t.} 0 \leq \alpha_ {n} ^ {\mathrm{U}} \leq 1, \beta_ {n, k} ^ {\mathrm{A2S}} \in \{0, 1 \}, \sum_ {k} \beta_ {n, k} ^ {\mathrm{A2S}} \leq 1. \end{array}
$$

For P6-1, it can be further decomposed into the following two subproblems with a nested structure

$$
\begin{array}{l} \text {P6 - 1 - 1:} \max _ {\alpha_ {m, n} ^ {\mathrm{I}}} O _ {m, n} ^ {\mathrm{G2A}} = (\lambda_ {m} - \mu_ {n})   R _ {m, n} ^ {\mathrm{G2A}} - \nu \alpha_ {m, n} ^ {\mathrm{I}} \\ \quad \text {s.t.} 0 \leq \alpha_ {m, n} ^ {\mathrm{I}} \leq 1, \\ \text {P6 - 1 - 2:} \max _ {\beta_ {m, n} ^ {\mathrm{G2A}}} \sum_ {m} \sum_ {n} \beta_ {m, n} ^ {\mathrm{G2A}} O _ {m, n} ^ {\mathrm{G2A} ^ {*}} \\ \quad \text {s.t.} \beta_ {m, n} ^ {\mathrm{G2A}} \in \{0, 1 \}, \sum_ {n} \beta_ {m, n} ^ {\mathrm{G2A}} \leq 1, \end{array}
$$

where $O _ { m , n } ^ { \mathrm { G 2 A } }$ is the objective of P6-1-1 and $O _ { m , n } ^ { \mathrm { G 2 A } ^ { * } }$ denotes its optimal value. Considering that the solution of P6-1-1 is the optimal spectrum partition under the assumption that the m-th sensor is associated with the n-th UAV, we bring in a new intermediate variable $\alpha _ { m , n } ^ { \mathrm { I } }$ , and denote its optimal solution by $\alpha _ { m , n } ^ { \mathrm { I } } { } ^ { * }$ . Besides, the relationship between $\alpha _ { m , n } ^ { \mathrm { I } } { } ^ { * }$ and $\alpha _ { m } ^ { \mathrm { I } } { } ^ { * }$ can be expressed in (8).

To fully characterize the optimality of P6-1-1 and explicitly obtain $\boldsymbol { \alpha _ { m , n } ^ { \mathrm { I } } } ^ { * }$ , we consider the following two cases:

1) Case One: If $\lambda _ { m } - \mu _ { n } ~ \leq ~ 0$ , then $\alpha _ { m , n } ^ { \mathrm { I } } { } ^ { * } = 0$ since $O _ { m , n } ^ { \mathrm { G 2 A } } \leq 0$ with the equality taken only when $\alpha _ { m , n } ^ { \mathrm { I } } = 0$

2) Case Two: If $\lambda _ { m } - \mu _ { n } > 0$ , we first check the concavity of $R _ { m , n } ^ { \mathrm { G 2 A } }$ in $\alpha _ { m , n } ^ { \mathrm { I } }$ by analyzing its second-order derivative

$$
\frac {\mathrm{d} ^ {2} R _ {m , n} ^ {\mathrm{G2A}}}{\mathrm{d} \left(\alpha_ {m , n} ^ {\mathrm{I}}\right) ^ {2}} = \frac {\left(\hat {B} ^ {\mathrm{G2A}}\right) ^ {2} \gamma_ {m , n} ^ {\mathrm{G2A}} / \ln (2)}{\left(\alpha_ {m , n} ^ {\mathrm{I}} \hat {B} ^ {\mathrm{G2A}} + \gamma_ {m , n} ^ {\mathrm{G2A}}\right) ^ {2}}
$$

<sub>n k</sub> d<sup>(α</sup><sub>m,n</sub><sup>)</sup> (α<sup>I</sup><sub>m,n</sub>B<sup>G2A</sup> + γ<sup>G2A</sup><sub>m,n</sub>)<sub>Authorized</sub> <sub>licensed</sub> <sub>use</sub> <sub>limited</sub> <sub>to:</sub> <sub>XIDIAN</sub> <sub>UNIVERSITY.</sub> <sub>Downloaded</sub> <sub>on</sub> <sub>December</sub> <sub>03,2026</sub> <sub>at</sub> <sub>13:24:26</sub> <sub>UTC</sub> <sub>from</sub> <sub>IEEE</sub> <sub>Xplore.</sub> <sub>Restrictions</sub> <sub>apply.</sub>

$$
- \frac {(\hat {B} ^ {\mathrm{G2A}}) ^ {2} \gamma_ {m , n} ^ {\mathrm{G2A}} / \ln (2)}{\alpha_ {m , n} ^ {\mathrm{I}} \hat {B} ^ {\mathrm{G2A}} (\alpha_ {m , n} ^ {\mathrm{I}} \hat {B} ^ {\mathrm{G2A}} + \gamma_ {m , n} ^ {\mathrm{G2A}})},\tag{30}
$$

where $\hat { B } ^ { \mathrm { G 2 A } } ~ = ~ B ^ { \mathrm { G 2 A } } t _ { n } ^ { \mathrm { U } }$ is used to simplify the following denotations. It can be easily verified that $\frac { \mathrm { d ^ { 2 } } \mathrm {  { R } } _ { m , n } ^ { \mathrm { G 2 A } } } { \mathrm { d } ( \alpha _ { m , n } ^ { \mathrm { I } } ) ^ { 2 } } < 0$ , and this indicates the concavity of $R _ { m , n } ^ { \mathrm { G 2 A } }$ . Hence, $O _ { m , n } ^ { \mathrm { G 2 A } }$ is also concave in $\alpha _ { m , n } ^ { \mathrm { I } }$ by using the composition rule [48]. For the concave P6-1-1, we can obtain its optimal solution based on the first-order optimality condition $\frac { \mathrm { d } \dot { O } _ { m , n } ^ { \mathrm { G 2 A } } } { \mathrm { d } \alpha _ { m , n } ^ { \mathrm { I } } } = 0$ that yields

$$
\begin{array}{l} \ln \left(1 + \frac {\gamma_ {m , n} ^ {\mathrm{G2A}}}{\alpha_ {m , n} ^ {\mathrm{I}} \hat {B} ^ {\mathrm{G2A}}}\right) - \frac {\gamma_ {m , n} ^ {\mathrm{G2A}}}{\gamma_ {m , n} ^ {\mathrm{G2A}} + \alpha_ {m , n} ^ {\mathrm{I}} \hat {B} ^ {\mathrm{G2A}}} \\ = \frac {\ln (2) \nu}{\hat {B} ^ {\mathrm{G2A}} (\lambda_ {m} - \mu_ {n})}. \end{array}\tag{31}
$$

After certain manipulations, we can transform (31) into

$$
\begin{array}{l} \frac {1 + \frac {\gamma_ {m , n} ^ {\mathrm{G2A}}}{\alpha_ {m , n} ^ {\mathrm{I}} \hat {B} ^ {\mathrm{G2A}}}}{\mathrm{e} ^ {\frac {\ln (2) \nu}{\hat {B} ^ {\mathrm{G2A}} (\lambda_ {m} - \mu_ {n})} + 1}} \ln \left(\frac {1 + \frac {\gamma_ {m , n} ^ {\mathrm{G2A}}}{\alpha_ {m , n} ^ {\mathrm{I}} \hat {B} ^ {\mathrm{G2A}}}}{\mathrm{e} ^ {\frac {\ln (2) \nu}{\hat {B} ^ {\mathrm{G2A}} (\lambda_ {m} - \mu_ {n})} + 1}}\right) \\ = \frac {- 1}{\mathrm{e} ^ {\frac {\ln (2) \nu}{\hat {B} ^ {\mathrm{G2A}} (\lambda_ {m} - \mu_ {n})} + 1}}. \end{array}\tag{32}
$$

Since W(a) is monotonically increasing for $a \geq - \mathsf { e } ^ { - 1 }$ [51] and $- \mathrm { e } ^ { - \left( \frac { \ln ( 2 ) \nu } { \hat { B } ^ { \mathrm { G 2 A } } \left( \lambda _ { m } - \mu _ { n } \right) } + 1 \right) } \geq - \mathrm { e } ^ { - 1 }$ , we impose $\mathbb { W } ( a )$ on both sides of (32) and obtain

$$
\begin{array}{l} \mathbb {W} \left(\frac {1 + \frac {\gamma_ {m , n} ^ {\mathrm{G2A}}}{\alpha_ {m , n} ^ {\mathrm{I}} \hat {B} ^ {\mathrm{G2A}}}}{\mathrm{e} ^ {\frac {\ln (2) \nu}{\hat {B} ^ {\mathrm{G2A}} (\lambda_ {m} - \mu_ {n})} + 1}} \ln \left(\frac {1 + \frac {\gamma_ {m , n} ^ {\mathrm{G2A}}}{\alpha_ {m , n} ^ {\mathrm{I}} \hat {B} ^ {\mathrm{G2A}}}}{\mathrm{e} ^ {\frac {\ln (2) \nu}{\hat {B} ^ {\mathrm{G2A}} (\lambda_ {m} - \mu_ {n})} + 0}}\right)\right) \\ = \mathbb {W} \left(\frac {- 1}{\mathrm{e} ^ {\frac {\ln (2) \nu}{\hat {B} ^ {\mathrm{G2A}} (\lambda_ {m} - \mu_ {n})} + 1}}\right). \end{array}\tag{33}
$$

Note that W(a) is the inverse function of $f ( a ) = a \mathbf { e } ^ { a }$ [51], so we can also have

$$
\mathbb {W} (a \ln (a)) = \ln (a), \mathbb {W} (a) \mathrm{e} ^ {\mathbb {W} (a)} = a.\tag{34}
$$

By leveraging the properties shown in (34), we can equivalently transform (33) into

$$
\begin{array}{l} \frac {1 + \frac {\gamma_ {m , n} ^ {\mathrm{G2A}}}{\alpha_ {m , n} ^ {\mathrm{I}} \hat {B} ^ {\mathrm{G2A}}}}{\mathsf {e} ^ {\frac {\ln (2) \nu}{\hat {B} ^ {\mathrm{G2A}} (\lambda_ {m} - \mu_ {n})} + 1}} = \frac {- 1}{\mathsf {e} ^ {\frac {\ln (2) \nu}{\hat {B} ^ {\mathrm{G2A}} (\lambda_ {m} - \mu_ {n})} + 1}} \\ \qquad \qquad \times   \mathbb {W} \left(\frac {- 1}{\mathsf {e} ^ {\frac {\ln (2) \nu}{\hat {B} ^ {\mathrm{G2A}} (\lambda_ {m} - \mu_ {n})} + 1}}\right) ^ {- 1}, \end{array}\tag{35}
$$

which can be simplified to

$$
\alpha_ {m, n} ^ {\mathrm{I}} = \frac {- \gamma_ {m , n} ^ {\mathrm{G2A}} / \hat {B} ^ {\mathrm{G2A}}}{1 + \mathbb {W} \left(\frac {- 1}{\mathrm{e} ^ {\frac {\ln (2) \nu}{\hat {B} ^ {\mathrm{G2A}} (\lambda_ {m} - \mu_ {n})} + 1}}\right) ^ {- 1}}.\tag{36}
$$

Combining the above two cases, the optimal solution of P6-1-1 can be summarized in (12) by further considering the boundness of $\alpha _ { m , n } ^ { \mathrm { I } }$ . Based on all $O _ { m , n } ^ { \mathrm { G 2 A } ^ { * } }$ , the optimal solution of P6-1-2 is given by (7), and the complete solution of P6-1 can be jointly determined by (7), (8), and (12). Since P6-2 has a same problem structure with P6-1, we can readily obtain its optimal solution as given in (10), (11), and (13) by following similar procedures. This completes the proof.

## APPENDIX C THE PROOF OF PROPOSITION 3

On the l-th iteration of Table VI, we solve P4 by progressively solving P6 according to Proposition 2 and updating the Lagrange multipliers according to the subgradient method. In particular, we explicitly derive the global optimal solution of P6 with node association variables staying binary. Under the above conditions, the LDD-based algorithm can approach a local-optimal solution of P4 as long as the convergence of the subgradient method is maintained by properly setting the step sizes (e.g., non-summable and diminishing) [48], [49]. Hence, we readily have

$$
\theta \left(\Lambda^ {(l)} \mid \Xi^ {(l)}\right) \geq \theta \left(\Lambda^ {(l - 1)} \mid \Xi^ {(l)}\right),\tag{37}
$$

where $\Lambda ^ { ( l ) } ~ = ~ ( { \alpha _ { m } ^ { \mathrm { I } } } ^ { ( l ) } , { \alpha _ { n } ^ { \mathrm { U } } } ^ { ( l ) } , \beta _ { m , n } ^ { \mathrm { G 2 A } } { } ^ { ( l ) } , \beta _ { n , k } ^ { \mathrm { A 2 S } } { } ^ { ( l ) } )$ and $\begin{array} { r l } { \Xi ^ { ( l ) } } & { { } = } \end{array}$ $( t _ { n } ^ { \mathrm { U } } , \zeta _ { n } ^ { \mathrm { U } } , { \pmb w } _ { n } ^ { \mathrm { U } } )$ . Once some mild conditions (smoothness and constraint qualification) are satisfied and the algorithmic parameters are properly set [52], we can then obtain a local optimal solution of P3 based on the ${ \tt S Q P }$ algorithm from the initial searching point $\Xi ^ { ( l ) }$ satisfying

$$
\theta \left(\Xi^ {(l + 1)} \mid \Lambda^ {(l)}\right) \geq \theta \left(\Xi^ {(l)} \mid \Lambda^ {(l)}\right).\tag{38}
$$

Based on (37) and (38), we learn that the obtained objective values from the iterative process in Table VI are nondecreasing since $\theta \big ( \Lambda ^ { ( l ) } | \Xi ^ { ( l ) } \big ) ^ { \cdot } = \theta ( \Xi ^ { ( l ) } | \Lambda ^ { ( l ) } )$ ). Considering that the objective of P1 is continuous and upper-bounded and its feasible region is compact, then the iterative process converges to a local optimal solution of P1 [53], [54], [55].

## REFERENCES

[1] X. You et al., “Towards 6G wireless communication networks: Vision, enabling technologies, and new paradigm shifts,” Sci. China Inf. Sci., vol. 64, no. 1, Jan. 2020, Art. no. 110301.

[2] Y. Zuo, M. Yue, H. Yang, L. Wu, and X. Yuan, “Integrating communication, sensing and computing in satellite Internet of Things: Challenges and opportunities,” IEEE Wireless Commun., vol. 31, no. 3, pp. 332–338, Jun. 2024.

[3] D. Zhou, M. Sheng, Y. Wang, J. Li, and Z. Han, “Machine learningbased resource allocation in satellite networks supporting Internet of Remote Things,” IEEE Trans. Wireless Commun., vol. 20, no. 10, pp. 6606–6621, Oct. 2021.

[4] Q. Wu et al., “A comprehensive overview on 5G-and-beyond networks with UAVs: From communications to sensing and intelligence,” IEEE J. Sel. Areas Commun., vol. 39, no. 10, pp. 2912–2945, Oct. 2021.

[5] M. Mozaffari, W. Saad, M. Bennis, Y.-H. Nam, and M. Debbah, “A tutorial on UAVs for wireless networks: Applications, challenges, and open problems,” IEEE Commun. Surveys Tuts., vol. 21, no. 3, pp. 2334–2360, 3rd Quart., 2019.

[6] J.-H. Lee, H. Seo, J. Park, M. Bennis, and Y.-C. Ko, “Learning emergent random access protocol for LEO satellite networks,” IEEE Trans. Wireless Commun., vol. 22, no. 1, pp. 257–269, Jan. 2023.

[7] J. Liu, Y. Shi, Z. M. Fadlullah, and N. Kato, “Space-air-ground integrated network: A survey,” IEEE Commun. Surveys Tuts., vol. 20, no. 4, pp. 2714–2741, 4th Quart., 2018.

[8] N.-N. Dao et al., “Survey on aerial radio access networks: Toward a comprehensive 6G access infrastructure,” IEEE Commun. Surveys Tuts., vol. 23, no. 2, pp. 1193–1225, 2nd Quart., 2021.

[9] Y. Xu, G. Gui, H. Gacanin, and F. Adachi, “A survey on resource allocation for 5G heterogeneous networks: Current research, future trends, and challenges,” IEEE Commun. Surveys Tuts., vol. 23, no. 2, pp. 668–695, 2nd Quart., 2021.

[10] Y.-F. Liu et al., “A survey of recent advances in optimization methods for wireless communications,” IEEE J. Sel. Areas Commun., vol. 42, no. 11, pp. 2992–3031, Nov. 2024.

[11] Y. Xu, X. Zhao, and Y.-C. Liang, “Robust power control and beamforming in cognitive radio networks: A survey,” IEEE Commun. Surveys Tuts., vol. 17, no. 4, pp. 1834–1857, 4th Quart., 2015.

[12] M. Jiang, Y. Li, Q. Zhang, and J. Qin, “Joint position and time allocation optimization of UAV enabled time allocation optimization networks,” IEEE Trans. Commun., vol. 67, no. 5, pp. 3806–3816, May 2019.

[13] Q. Huang, W. Wang, W. Lu, N. Zhao, A. Nallanathan, and X. Wang, “Resource allocation for multi-cluster NOMA-UAV networks,” IEEE Trans. Commun., vol. 70, no. 12, pp. 8448–8459, Dec. 2022.

[14] X. Li et al., “UAV-enabled multi-pair massive MIMO-NOMA relay systems with low-resolution ADCs/DACs,” IEEE Trans. Veh. Technol., vol. 73, no. 2, pp. 2171–2186, Feb. 2024.

[15] M. Katwe, K. Singh, P. K. Sharma, C.-P. Li, and Z. Ding, “Dynamic user clustering and optimal power allocation in UAV-assisted full-duplex hybrid NOMA system,” IEEE Trans. Wireless Commun., vol. 21, no. 4, pp. 2573–2590, Apr. 2022.

[16] J. Li, X. B. Zhai, H. Qian, R. Zhang, and X. Liu, “Joint trajectory design and power allocation in NOMA-based UAV networks,” IEEE Trans. Veh. Technol., vol. 73, no. 2, pp. 2345–2357, Feb. 2024.

[17] R. Zhong, X. Liu, Y. Liu, and Y. Chen, “Multi-agent reinforcement learning in NOMA-aided UAV networks for cellular offloading,” IEEE Trans. Wireless Commun., vol. 21, no. 3, pp. 1498–1512, Mar. 2022.

[18] R. Tang, R. Zhang, Y. Xu, and C. Yuen, “Deep reinforcement learningbased resource allocation for multi-UAV-assisted full-duplex wirelesspowered IoT networks,” IEEE Trans. Cognit. Commun. Netw., vol. 10, no. 6, pp. 2236–2251, Dec. 2024.

[19] S. Fu et al., “Energy-efficient UAV-enabled data collection via wireless charging: A reinforcement learning approach,” IEEE Internet Things J., vol. 8, no. 12, pp. 10209–10219, Jun. 2021.

[20] Y. Li, H. Zhang, K. Long, C. Jiang, and M. Guizani, “Joint resource allocation and trajectory optimization with QoS in UAV-based NOMA wireless networks,” IEEE Trans. Wireless Commun., vol. 20, no. 10, pp. 6343–6355, Oct. 2021.

[21] S. Najmeddin, S. A¨ıssa, and S. Tahar, “Energy-efficient resource allocation in multi-UAV networks with NOMA,” IEEE Trans. Green Commun. Netw., vol. 5, no. 4, pp. 1906–1917, Dec. 2021.

[22] R. Tang, R. Zhang, Y. Xu, and J. He, “Energy-efficient optimization algorithm in NOMA-based UAV-assisted data collection systems,” IEEE Wireless Commun. Lett., vol. 12, no. 1, pp. 158–162, Jan. 2023.

[23] Z. Feng, Z. Sheng, Y. Shi, A. A. Nasir, and Y. Fang, “Multi-agent deep reinforcement learning for energy-efficient UAV-aided hybrid NOMA data collection,” IEEE Commun. Lett., vol. 27, no. 10, pp. 2722–2726, Oct. 2023.

[24] S. Fu, X. Guo, F. Fang, Z. Ding, N. Zhang, and N. Wang, “Towards energy-efficient data collection by unmanned aerial vehicle base station with NOMA for emergency communications in IoT,” IEEE Trans. Veh. Technol., vol. 72, no. 1, pp. 1211–1223, Jan. 2023.

[25] X. Xiong, C. Sun, W. Ni, and X. Wang, “Three-dimensional trajectory design for unmanned aerial vehicle-based secure and energy-efficient data collection,” IEEE Trans. Veh. Technol., vol. 72, no. 1, pp. 664–678, Jan. 2023.

[26] Y. Xu, H. Xie, Q. Wu, C. Huang, and C. Yuen, “Robust max-min energy efficiency for RIS-aided HetNets with distortion noises,” IEEE Trans. Commun., vol. 70, no. 2, pp. 1457–1471, Feb. 2022.

[27] Y. Xu, B. Gu, D. Li, Z. Yang, C. Huang, and K.-K. Wong, “Resource allocation for secure SWIPT-enabled D2D communications with α fairness,” IEEE Trans. Veh. Technol., vol. 71, no. 1, pp. 1101–1106, Jan. 2022.

[28] M. A. Abd-Elmagid and H. S. Dhillon, “Average peak age-ofinformation minimization in UAV-assisted IoT networks,” IEEE Trans. Veh. Technol., vol. 68, no. 2, pp. 2003–2008, Feb. 2019.

[29] A. Ferdowsi, M. A. Abd-Elmagid, W. Saad, and H. S. Dhillon, “Neural combinatorial deep reinforcement learning for age-optimal joint trajectory and scheduling design in UAV-assisted networks,” IEEE J. Sel. Areas Commun., vol. 39, no. 5, pp. 1250–1265, May 2021.

[30] C. Gamal et al., “Performance of hybrid satellite-UAV NOMA systems,” in Proc. IEEE Int. Conf. Commun., May 2022, pp. 189–194.

[31] C. Han, L. Bai, T. Bai, and J. Choi, “Joint UAV deployment and power allocation for secure space-air-ground communications,” IEEE Trans. Commun., vol. 70, no. 10, pp. 6804–6818, Oct. 2022.

[32] X. Li, W. Feng, Y. Chen, C.-X. Wang, and N. Ge, “Maritime coverage enhancement using UAVs coordinated with hybrid satellite-terrestrial networks,” IEEE Trans. Commun., vol. 68, no. 4, pp. 2355–2369, Apr. 2020.

[33] Y. Yao, D. Dong, S. Huang, C. Pan, S. Chen, and X. Li, “Optimization of the Internet of Remote Things data acquisition based on satellite UAV integrated network,” China Commun., vol. 20, no. 7, pp. 15–28, Jul. 2023.

[34] Y. Zheng and K.-W. Chin, “On data collection in SIC-capable space–air–ground integrated IoT networks,” IEEE Syst. J., vol. 17, no. 1, pp. 1431–1442, Mar. 2023.

[35] S. Zhang, T. Cai, D. Wu, D. Schupke, N. Ansari, and C. Cavdar, “IoRT data collection with LEO satellite-assisted and cache-enabled UAV: A deep reinforcement learning approach,” IEEE Trans. Veh. Technol., vol. 73, no. 4, pp. 5872–5884, Apr. 2024.

[36] Y. Wang et al., “Joint resource allocation and UAV trajectory optimization for space–air–ground Internet of Remote Things networks,” IEEE Syst. J., vol. 15, no. 4, pp. 4745–4755, Dec. 2021.

[37] Z. Jia, M. Sheng, J. Li, D. Niyato, and Z. Han, “LEO-satellite-assisted UAV: Joint trajectory and data collection for Internet of Remote Things in 6G aerial access networks,” IEEE Internet Things J., vol. 8, no. 12, pp. 9814–9826, Jun. 2021.

[38] Y.-J. Chen, W. Chen, and M.-L. Ku, “Trajectory design and link selection in UAV-assisted hybrid satellite-terrestrial network,” IEEE Commun. Lett., vol. 26, no. 7, pp. 1643–1647, Jul. 2022.

[39] T. Ma et al., “UAV-LEO integrated backbone: A ubiquitous data collection approach for B5G Internet of Remote Things networks,” IEEE J. Sel. Areas Commun., vol. 39, no. 11, pp. 3491–3505, Nov. 2021.

[40] A. Zappone and E. Jorswieck, “Energy efficiency in wireless networks via fractional programming theory,” Found. Trends Commun. Inf. Theory, vol. 11, nos. 3–4, pp. 185–396, Jun. 2015.

[41] B. B. Bai, W. Chen, K. B. Letaief, and Z. Cao, “A unified matching framework for multi-flow decode-and-forward cooperative networks,” IEEE J. Sel. Areas Commun., vol. 30, no. 2, pp. 397–406, Feb. 2012.

[42] A. Al-Hourani, S. Kandeepan, and S. Lardner, “Optimal LAP altitude for maximum coverage,” IEEE Wireless Commun. Lett., vol. 3, no. 6, pp. 569–572, Dec. 2014.

[43] M. Banagar and H. S. Dhillon, “3D two-hop cellular networks with wireless backhauled UAVs: Modeling and fundamentals,” IEEE Trans. Wireless Commun., vol. 21, no. 8, pp. 6417–6433, Aug. 2022.

[44] Y. Zeng, J. Xu, and R. Zhang, “Energy minimization for wireless communication with rotary-wing UAV,” IEEE Trans. Wireless Commun., vol. 18, no. 4, pp. 2329–2345, Apr. 2019.

[45] J.-H. Lee, J. Park, M. Bennis, and Y.-C. Ko, “Integrating LEO satellites and multi-UAV reinforcement learning for hybrid FSO/RF non-terrestrial networks,” IEEE Trans. Veh. Technol., vol. 72, no. 3, pp. 3647–3662, Mar. 2023.

[46] J. P. Choi and V. W. S. Chan, “Predicting and adapting satellite channels with weather-induced impairments,” IEEE Trans. Aerosp. Electron. Syst., vol. 38, no. 3, pp. 779–790, Jul. 2002.

[47] Y. Zeng et al., “A tutorial on environment-aware communications via channel knowledge map for 6G,” IEEE Commun. Surveys Tuts., vol. 26, no. 3, pp. 1478–1519, 3rd Quart., 2024.

[48] S. Boyd and L. Vandenberghe, Convex Optimization. Cambridge, U.K.: Cambridge Univ. Press, 2009.

[49] S. Boyd and M. Pilanci, “Subgradient methods,” Dept. Elect. Eng., Stanford Univ. Convex Optim. II, Stanford, CA, USA, Lecture Slides, Apr. 2022. [Online]. Available: https://stanford.edu/class/ee364b/ lectures/subgrad method slides.pdf

[50] Y. Xu, Z. Qin, G. Gui, H. Gacanin, H. Sari, and F. Adachi, “Energy efficiency maximization in NOMA enabled backscatter communications with QoS guarantee,” IEEE Wireless Commun. Lett., vol. 10, no. 2, pp. 353–357, Feb. 2021.

[51] R. M. Corless, G. H. Gonnet, D. E. G. Hare, D. J. Jeffrey, and D. E. Knuth, “On the Lambert W function,” Adv. Comput. Math., vol. 5, pp. 329–359, Dec. 1996.

[52] J. Nocedal and S. J. Wright, Numerical Optimization. New York, NY, USA: Springer, 1999.

[53] M. Hong, M. Razaviyayn, Z.-Q. Luo, and J.-S. Pang, “A unified algorithmic framework for block-structured optimization involving big data: With applications in machine learning and signal processing,” IEEE Signal Process. Mag., vol. 33, no. 1, pp. 57–77, Jan. 2016.

[54] Y. Xu, B. Gu, Z. Gao, D. Li, Q. Wu, and C. Yuen, “Applying RIS in multi-user SWIPT-WPCN systems: A robust and environmentallyfriendly design,” IEEE Trans. Cognit. Commun. Netw., vol. 10, no. 1, pp. 209–222, Feb. 2024.

[55] Y. Xu et al., “Robust secure beamforming design for multi-RIS-aided MISO systems with hardware impairments and channel uncertainties,” IEEE Trans. Commun., vol. 73, no. 3, pp. 1517–1530, Mar. 2025.

[56] D. Silver, G. Lever, N. Heess, T. Degris, D. Wierstra, and M. Riedmiller, “Deterministic policy gradient algorithms,” in Proc. Int. Conf. Mach. Learn., 2014, pp. 1–8. [Online]. Available: http://proceedings.mlr.press/ v32/silver14.pdf

[57] T. Lillicrap et al., “Continuous control with deep reinforcement learning,” in Proc. Int. Conf. Learn. Represent., 2016, pp. 1–11.

[58] Y. J. A. Zhang, “Monotonic optimization in communication and networking systems,” Found. Trends Netw., vol. 7, no. 1, pp. 1–75, Oct. 2012.

[59] A. Zappone, M. Di Renzo, and M. Debbah, “Wireless networks design in the era of deep learning: Model-based, AI-based, or both?,” IEEE Trans. Commun., vol. 67, no. 10, pp. 7331–7376, Oct. 2019.

[60] R. Tang, R. Zhang, Y. Xu, C. Liu, C. Huang, and C. Yuen, “Resource allocation for underwater acoustic sensor networks with partial spectrum sharing: When optimization meets deep reinforcement learning,” IEEE Trans. Netw. Service Manage., vol. 22, no. 3, pp. 2715–2730, Jun. 2025.

Rui Tang (Member, IEEE) received the Ph.D. degree in information and communication engineering from Xi’an Jiaotong University, Xi’an, Shaanxi, China, in 2019. He is currently an Associate Professor with the School of Electronic Information Engineering, China West Normal University, Nanchong, Sichuan, China. His current research interests include the emerging techniques in 6G mobile networks. Particularly, he is focusing on the design of radio resource allocation algorithms in the above systems using intelligent mathematical tools,

![](images/6b25df558f33b2ad6415f990f37c6e1a132941373643b98013d8192f4a304949.jpg)

![](images/1a227384a63a205b7dc87601ec5c4e29ba3937a1b0fae26d252fd0b2af898aeb.jpg)

![](images/36d40220c50a9112a2714f0be5bb96f7cd3113901f7efcfec1f5dc5b9a5e5e47.jpg)  
including non-convex optimization, game theory, and machine learning.

Ruizhi Zhang (Student Member, IEEE) received the B.Eng. degree in communication engineering from Chengdu University of Technology, Chengdu, China, in 2021. He is currently pursuing the Ph.D. degree with the University of Electronic Science and Technology of China, Chengdu, China. His current research interests include unmanned aerial vehicle-assisted communication, integrated sensing and communication, and resource allocation.

Wenli Zhou received the B.Eng. degree in electronic information engineering from China West Normal University, Nanchong, China, in 2023, where she is currently pursuing the M.S. degree. Her current research interests include radio resource allocation in space-air-ground integrated networks and underwater wireless communication systems.

![](images/f98a06c935e610ed0a81abab01a8c4c91e132cffa1c0cc682506a4c157b655e6.jpg)

Yongjun Xu (Senior Member, IEEE) received the Ph.D. degree (Hons.) in communication and information systems from Jilin University, Changchun, China, in 2015. He was a Bayu Youth Scholar in Chongqing. From December 2018 to December 2019, he was a Visiting Scholar with Utah State University, Logan, UT, USA. He is currently a Full Professor with the School of Communications and Information Engineering, Chongqing University of Posts and Telecommunications, Chongqing, China. He has co-authored more than 100 IEEE journal

articles. His recent research interests include resource allocation, artificial intelligence, RIS, ISAC, UAV, C-V2X, beamforming design, and backscatter communications. He is on the Editorial Board of IEEE OPEN JOURNAL OF THE COMMUNICATIONS SOCIETY, IEEE SIGNAL PROCESSING LETTERS, IEEE COMMUNICATIONS LETTERS, Signal Processing, Journal on Communications, and Journal of Electronics & Information Technology. He has also serviced as the Guest Editor for Integrated Sensing and Communications (ISAC) for 6G IoE of IEEE I T J .

![](images/25bd15ce5cf6a9324c0f8c46038da77cea29f2e4e6bfed51cd0160d02d7975e4.jpg)  
Liao Ma received the B.Eng. degree in electronic information science and technology from China West Normal University, Nanchong, China, in 2023, where he is currently pursuing the M.S. degree. His current research interests include radio resource management and performance optimization in spaceair-ground integrated networks.

![](images/e0824a0a3c912c92b57a415f095ba0b7a1b151ce6f5bd4b75c85ca00eb315834.jpg)

Chau Yuen (Fellow, IEEE) received the B.Eng. and Ph.D. degrees from Nanyang Technological University, Singapore, in 2000 and 2004, respectively. He was a Post-Doctoral Fellow with Lucent Technologies Bell Laboratories, Murray Hill, NY, USA, in 2005. From 2006 to 2010, he was with the Institute for Infocomm Research, Singapore. From 2010 to 2023, he was with the Engineering Product Development Pillar, Singapore University of Technology and Design. Since 2023, he has been with the School of Electrical and Electronic Engineering, Nanyang

Technological University, where he is currently the Provost’s Chair of Wireless Communications and the Assistant Dean of the Graduate College.
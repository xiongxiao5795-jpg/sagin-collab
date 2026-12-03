# Satellite-Assisted UAV Control: Sensing and Communication Scheduling for Energy-Efficient Data Collection

Tianhao Liang, Member, IEEE, Huahao Ding, Yuqi Ping, Tingting Zhang®, Member, IEEE, Longyu Zhou®, Member, IEEE, Qinyu Zhang, Senior Member, IEEE, and Tony Q. S. Quek, Fellow, IEEE

Abstract—The Internet of Things (IoT) devices play a vital role in collecting mission-critical and time-sensitive sensing data from remote areas, where traditional terrestrial networks are constrained by sparse infrastructures. However, resource-limited ground devices (GDs) in such scenarios often lack the ability to directly transmit essential information to distant data centers. To overcome this challenge, this article proposes a Satellite-unmanned aerial vehicle (UAV)-assisted data collection framework, where the UAV is controlled by a remote control center via satellite relays. Aiming to maximize the energy efficiency (EE) of the UAV, we first design a reference trajectory for the UAV with given hovering positions. Subsequently, we optimize the power allocation for communication and state sensing strategies for trajectory tracking control, while guaranteeing control stability and communication reliability. These challenging problems are addressed using sequently an efficient algorithm, incorporating a deep Q-network (DQN), closed-form derivations, and a 1-D search method. Extensive numerical simulations and experimental validations are conducted to demonstrate the effectiveness of the proposed approach. Key findings point out that the data size of the collection has a greater impact than transmission power. Moreover, the results reveal the relationships among the communication, control, and state sensing in terms of the EE.

Received 18 August 2025; accepted 11 September 2025. Date of publication 24 September 2025; date of current version 5 February 2026. This work was supported in part by the National Natural Science Foundation of China under Grant 62501194 and Grant 62171160, in part by China Postdoctoral Science Foundation under Grant GZC20252782, in part by Guangdong Provincial Key Laboratory in 2024 under Grant 2024KSYS023, in part by Shenzhen Science and Technology Program under Grant KJZD20240903100022029, and in part by the Major Key Project of Pengcheng Laboratory (PCL) under Grant PCL2024A01. (Corresponding author: Tingting Zhang.)

Tianhao Liang, Huahao Ding, and Yuqi Ping are with Guangdong Provincial Key Laboratory of Aerospace Communication and Networking Technology, School of Information Science and Technology, Harbin Institute of Technology (Shenzhen), Shenzhen 518055, China (e-mail: liangth@hit.edu.cn; hitszdhh@163.com; hitpingyq@163.com).

Tingting Zhang and Qinyu Zhang are with Guangdong Provincial Key Laboratory of Aerospace Communication and Networking Technology, School of Information Science and Technology, Harbin Institute of Technology (Shenzhen), Shenzhen 518055, China, and also with the Pengcheng Laboratory (PCL), Shenzhen 518066, China (e-mail: zhangtt@hit.edu.cn; zqy@hit.edu.cn).

Longyu Zhou is with the Information System Technology and Design, Singapore University of Technology and Design, Singapore 487372, and also with China Telecom Singapore Innovation Research Institute, Singapore 068913 (e-mail: zhoulyfuture@outlook.com).

Tony Q. S. Quek is with the Information System Technology and Design Pillar, Singapore University of Technology and Design, Singapore 487372 (e-mail: tonyquek@sutd.edu.sg).

Digital Object Identifier 10.1109/JIOT.2025.3613735

Index Terms—Communication and control co-design, data collection, energy efficiency (EE), resource allocation, wireless networked control.

## I. INTRODUCTION

## A. Background and Motivation

latency, and improved reliability, thereby accelerating the development of the Internet of Things (IoT). Under this promotion, IoT devices have become integral components in various applications, including environmental monitoring, industrial automation, and intelligent transportation, where timely and reliable data collection is crucial for informed decision-making [1], [2]. However, achieving reliable connectivity in remote areas remains challenging due to the high deployment and maintenance costs of terrestrial network infrastructures [3]. These limitations promote the exploration of alternative communication frameworks to overcome connectivity barriers and ensure reliable data collection in these regions [4].

In this context, nonterrestrial networks (NTNs), including unmanned aerial vehicles (UAVs), high altitude platforms, low Earth orbit (LEO) satellites, medium Earth orbit (MEO) satellites, and geostationary Earth orbit (GEO) satellite networks, have emerged as promising solutions to address the above challenges [5], [6]. In our previous work [7], we introduced a Satellite-UAV framework to support seamless localization and communication. This framework leverages the strengths of both satellites and UAVs to create a flexible and scalable platform. The Satellite can provide extensive coverage and communication links to the remote ground core network, while the UAVs have mobility and the ability to operate at relatively lower altitudes, closer to ground IoT devices (GDs) for reliable connected links establishment [8].

Even with its potential, the design and implementation of a Satellite-UAV remote data collection framework still faces several challenges on sensing, communication, and control due to their complex relationships [9]. The frequent control can guarantee the excellent control performance, which, however, will lead to the overuse of resources in time, frequency, and energy. In addition, the defect of state sensing and communication can also lead to control performance degradation. To effectively accomplish the data collection task for GDs, the UAV must execute state sensing periodically or aperiodically and transmit the data to a remote center for control command calculations [10]. The importance of state sensing for the UAV lies on two primary aspects. First, UAV location information, typically obtained through Global Navigation Satellite System (GNSS), is crucial for communication by influencing the process of the random access specified in the 3rd generation partnership project (3GPP) NTN standard. However, the GNSS signals can easily be disturbed by spoofing technologies, which can severely compromise system reliability. Second, the localization accuracy of the UAV can not be consistently guaranteed due to high dynamic motions, particularly in the vertical direction, where precision may deteriorate to over 3 m [11], [12]. Such inaccuracies will increase control cost and may potentially lead to the instability of this remote control system. Integrating GDs and GNSS state sensing technologies has proven effective in improving the localization accuracy of the UAV [13], [14], which; however, will introduce the extra energy cost. Notably, the energy consumption issue is a critical consideration in UAV-involved works [15]. Typically, UAVs are constrained by limited battery capacities, which significantly restrict their operational range and duration. Although frequent state sensing can reduce the control cost and enhance performance, it also leads to increased energy consumption. In addition, the communication process also plays a substantial role in energy usage, not only through transmission power but also by influencing the UAV's flying and hovering process [16]. Consequently, designing optimized sensing, communication, and control strategies to achieve energy-efficient operations in the Satellite-UAV network remains a vital and challenging issue [17]

## B. Related Work

Existing studies on remote data collection can be broadly categorized into three main approaches: satellite-assisted, UAV-assisted, and satellite-UAV cooperative data collection. In satellite-only networks [18], research has primarily focused on optimizing communication aspects, such as maximizing data rates and minimizing power consumption. For UAV-only networks [19], the emphasis has been on designing UAV trajectories and communication resource allocation strategies. Regarding satellite-UAV cooperative networks [20], [21], [22], [23], [24], studies typically investigate cooperative communication schemes alongside UAV trajectory optimization methods. For instance, with the aim of maximizing the uploading data traffic, Han et al. [20] leveraged satellite-assisted to optimize the trajectory of UAV for accomplishing combat missions in adversarial interference environments. Similarly Wang et al. [21] proposed an iterative optimization framework for device association scheduling, power control, and UAV trajectory design, to maximize system communication capacity in space-air-ground Internet of Remote Things (IoRT) networks. In [22], a multiagent Q-learning algorithm was proposed to minimize the average offloading time in Satellite-UAV networks, under the constraints of control performance. Liu et al. [23] addressed the uplink transmission communication issue by jointly optimizing UAV 3-D trajectory design, UAV-sensors association, and sensors' transmission power, aiming to maximize long-term network capacity and simultaneously minimize the total energy consumption of sensors. However, those works are rarely investigated under the remote control structure, where state sensing, communication, and control are inherently coupled [24]. Accurate state sensing is beneficial for both control and communication. Meanwhile, state feedback and control execution are fundamentally dependent on robust and efficient communication processes. Addressing these tightly coupled elements requires appropriate co-design strategies of sensing, communication, and control [25].

Current investigations on the co-design of sensing, communication, and control primarily focus on robot control in integrated sensing and communication (ISAC) systems [26]. Such investigations always address real-time control in industrial wireless networks, where sensing often acts as an auxiliary function with specific performance requirements [27]. The co-design issues between communication and control are the key research points, which can be generally categorized into three main directions [28], [29], [30], [31], [32], [33], [34], [35], [36], [37], [38]. The first direction utilizes the control performance as the optimization objective while treating communication parameters as constraints. For example, Eisen et al. [28] minimized control costs subject to strict latency requirements by dynamically adjusting the packet delivery rate targets and selectively scheduling missions. Similarly, Gatsis et al. [29] formulated a dynamic sensor transmission policy to optimize control costs under the constraint of average communication resources. In [30], communication power allocation was optimized to ensure desired control cost levels in an orthogonal time-frequency-space modulation (OTFS)-assisted wireless control system. The second direction emphasizes improving the communication performance in control systems. For instance, Gatsis et al. [31] developed a channel-aware scheduling and power allocation optimization problem to minimize the entire communication energy consumption while meeting control requirements, such as control stability [32], [33], or controller costs [34]. With considering the communication erasure, the impacts of imperfect communication on vehicle platoon formation and robustness were analyzed under weighted and constrained consensus control conditions in [35] Chang et al. [36] addressed the resource allocation problem of ultra-reliable and low-latency communication (URLLC) in real-time wireless control systems based on uplink transmission by optimizing bandwidth and transmission power allocation while designing the convergence speed jointly under the control constraints. The third direction integrates communication and control factors into a unified optimization objective. For example, in [37], both control cost and communication energy consumption were minimized by incorporating the average age of information (AoI) into the co-design framework. Han et al. [38] investigated a joint optimization problem for communication reliability and control costs in a reconfigurable intelligence surface-assisted closed-loop wireless control system.

In summary, most investigations of in NTN-involved remote scenarios primarily focus on optimizing communication performance. While there has been growing interest in codesign research, these efforts are largely limited to the interplay between communication and control, often assuming simplified control models with idealized, error-free control processes [39]. In addition, these approaches always overlook the critical role of state sensing, which is not only essential for facilitating effective communication but also for enabling robust control [40]. Furthermore, the integration of state sensing within the co-design framework, particularly from the perspective of energy consumption, remains an underexplored area of research.

## C. Main Contributions

Motivated by the aforementioned challenges, this article aspires to design the UAV trajectory control strategies, state sensing scheduling, and communication power allocation within a Satellite-UAV-aided data collection system. Our goal is to maximize the energy efficiency (EE) of the UAV while maintaining control stability and communication reliability. The relationships among control actions, transmission power, and sensing interval are investigated. The main contributions of this work are summarized as follows.

1) We first establish a comprehensive framework for UAV trajectory tracking control, data collecting and uploading, and state sensing in the Satellite-UAV-aided data collection system. The linear quadratic regulator (LQR) is adopted for trajectory tracking, while the Ground-UAV link supports the data collecting and the UAV-Satellite link facilitates data uploading. State sensing is performed through the joint utilization of GNSS and GD measurements. To the best of our knowledge, such a system has not been explored in the existing literature.

2) Subsequently, we formulate a co-design optimization problem aiming to maximize the EE of the UAV by optimizing its trajectory, transmission power, and state sensing interval, while ensuring control stability and data transmission reliability. To tackle this complicated problem, we propose an efficient algorithm that combines a deep Q-network (DQN)-based trajectory determination, closed-form power allocation, and a 1-D search method to achieve a suboptimal solution.

3) Lastly, we conduct extensive simulations and experiments to demonstrate the effectiveness of the proposed framework. The results not only showcase significant improvements in EE but also provide valuable insights into the relationship among state sensing, communication, and control during the remote data collection process. In addition, the findings point out that the data size of the collection has a greater impact than transmission power limitations.

The rest of this article is organized as follows. Section II introduces a comprehensive system model, encompassing the communication, control, and sensing aspects of the proposed framework. Section III formulates an optimization problem aimed at maximizing the EE of the UAV. In Section IV, we propose an efficient algorithm to address the proposed optimization problem. The simulation results and platform experiments are carried out in Section V. Finally, Section VI draws the conclusion and key findings of this article.

![](images/9f72f3e29f4406a61bea2ad2a16847f74b8c9e6bfebd882850beba054ba581cb.jpg)  
Fig. 1. Scenario of satellite-assisted remote UAV control for data collection.

## II. SYSTEM MODEL

In Fig. 1, we illustrate the architecture of a remote data collection scenario, in which satellites are utilized to relay communication information and control commands between the UAV and the remote control center. A set $\mathcal { N } _ { \mathrm { d } }$ comprising $N _ { \mathrm { d } }$ GDs is deployed in advance within the remote area to perform specific tasks, such as environmental monitoring and intelligent agriculture. Without loss of generality, we assume there is one UAV in this system responsible for remote data collection. The UAV is controlled by a LEO satellite, which receives and forward control commands from a remote ground control center to guide the UAV along a reference trajectory. In addition, the LEO satellite receives the data collected by the UAV and transmits it to the ground center for further processing.

The process of the proposed data collection task can be briefly described in the following steps. First, the state of the UAV is sensed and uploaded to the remote ground control center via LEO satellite relay. Second, the remote control center provides a reference trajectory for the UAV to follow during the data collection process. Subsequently, the UAV moves to the GD, and hovers to collect the data. Then, the UAV proceeds to another GD while simultaneously uploading the collected information to the satellite for forwarding to the ground gateway. The reference trajectory is updated by the remote center whenever the UAV's state is sensed and uploaded.

It's important to note that the state prediction uncertainty and control instability will become intolerable if the state of the UAV is not sensed and uploaded in a timely manner. To ensure the control stability and task completion, the state of the UAV must be sampled sufficiently and transmitted to the remote control center for the calculation of appropriate control actions.1 Such a system can be characterized as a wireless networked control structure (WNCS) [41], as depicted in Fig. 2, where the actuator, sensors, and controller are separated and interconnected via wireless links. In particular, the controller is deployed in the remote ground core network, which calculates control commands based on sensor data and transmits these commands to the actuator through satellite relays. The actuator, located at the UAV, is responsible for executing the control commands. In our previous research [42], we emphasized the significance of the UAV in enhancing the localization accuracy for uncertain GDs. Conversely, accurate GDs can also improve the UAV's localization accuracy by performing sensing operations, particularly in the vertical direction. Therefore, we assume the sensor of our proposed WNCS consists of both the UAV on-board and GD's measurement. The sensors’ result is transmitted to the remote control center via satellite relays for control commands calculated by executing sensing operations. After that, those commands are sent back to the UAV's actuator for completing the closed-loop control. Without loss generality, we denote $\mathbf { x } ( t ) = [ p _ { x } ^ { \mathrm { u } } ( t ) , p _ { v } ^ { \mathrm { u } } ( t ) , p _ { z } ^ { \mathrm { u } } ( t ) , \nu _ { x } ^ { \mathrm { u } } ( t ) , \nu _ { v } ^ { \mathrm { u } } ( t ) , \nu _ { z } ^ { \mathrm { u } } ( t ) ] ^ { \mathrm { T } }$ as the state space of the UAV, and let $\mathbf { \widetilde { x } } _ { i } ^ { \mathrm { d } } = [ p _ { i , x } ^ { \mathrm { d } } , \widetilde { p } _ { i , y } ^ { \mathrm { d } } , p _ { i , z } ^ { \mathrm { d } } , 0 , 0 , 0 ] ^ { \mathrm { T } }$ represent the state information of the pre-deployed GD $i \in \mathcal { N } _ { \mathrm { d } }$

![](images/7f0b91fd2b6cdeb03660af3aaa075de6299dc5abc13efadc78e807734ad40ccc.jpg)  
Fig. 2. WNCS structure of remote UAV control.

## A. Control for Trajectory Tracking

In the context of UAV trajectory tracking, we model this wireless control system as a linear time-invariant system [9]. Therefore, the discrete-time linearized control equation at time slot k can be given by

$$
\mathbf { x } ( k + 1 ) = \mathbf { A } \mathbf { x } ( k ) + \mathbf { B } \mathbf { u } ( k ) + \mathbf { w } ( k )\tag{1}
$$

where $\mathbf { A } \in \mathbb { R } ^ { 6 \times 6 } = \mathbf { A } _ { 1 } \otimes \mathbf { I } _ { 3 \times 3 }$ and $\mathbf { B } \in \mathbb { R } ^ { 6 \times 3 } = \mathbf { B } _ { 1 } \bigotimes \mathbf { I } _ { 3 \times 3 }$ represent the state transition matrix and control matrix, respectively. The term $\otimes$ denotes the Kronecker product. In this study, we assume that the UAV is controlled by adjusting its accelerations, which leads to the definition ${ \bf u } ( k ) { \bf \theta } = { \bf \theta }$ $\left[ \mathop { a _ { x } ^ { \prime } } ( k ) , a _ { y } ( k ) , a _ { z } ( k ) \right] ^ { \mathrm { T } }$ . Consequently, the matrices $\mathbf { A } _ { 1 } , \ \mathbf { B } _ { 1 }$ can be expressed as

$$
\mathbf { A } _ { 1 } = { \left[ \begin{array} { l l } { a _ { 0 } \ T _ { s } } \\ { 0 \ a _ { 0 } } \end{array} \right] } , \quad \mathbf { B } _ { 1 } = { \left[ \begin{array} { l } { { \frac { 1 } { 2 } } T _ { s } ^ { 2 } } \\ { T _ { s } } \end{array} \right] }\tag{2}
$$

where $T _ { \mathrm { s } }$ is the sampling interval, and $a _ { 0 }$ is the transition constant, which is typically set to 1. However, in the presence of potential controller errors or hardware impairments, a0 may be greater than unit. The term $\mathbf { w } _ { k } \sim \mathcal { N } ( \mathbf { 0 } _ { 6 \times 1 } , \mathbf { R } )$ represents the state transmission noise.

As mentioned in [17], if the spectral radius of A exceeds unity, the state of the plant will grow indefinitely over time unless appropriate control actions u(k) are implemented. In this article, the controller output is computed utilizing the LQR for trajectory tracking, with the optimal action defined by the following feedback control law:

$$
\mathbf { u } ( k ) = - \underbrace { \left( \mathbf { B } ^ { \mathrm { T } } \mathbf { P } \mathbf { B } + \epsilon \right) ^ { - 1 } \mathbf { B } ^ { \mathrm { T } } \mathbf { P } \mathbf { A } } _ { \mathrm { L Q R ~ c o n t r o l ~ g a i n ~ } \mathbf { K } } ( \mathbf { x } ( k ) - \mathbf { x } _ { \mathrm { r } } ( k ) )\tag{3}
$$

where ε is a positive definite weight matrix of action cost for different states, and $\mathbf { x } _ { \mathrm { r } } ( k )$ is the expected reference state at the current time slot, calculated based on a specific objective function and hovering points [8]. The matrix P is obtained by solving the discrete-time algebraic Riccati equation

$$
\mathbf { P } = \mathbf { A } ^ { \mathrm { T } } \mathbf { P } \mathbf { A } - \mathbf { A } ^ { \mathrm { T } } \mathbf { P } \mathbf { B } \left( \mathbf { B } ^ { \mathrm { T } } \mathbf { P } \mathbf { B } + \boldsymbol { \epsilon } \right) ^ { - 1 } \mathbf { B } ^ { \mathrm { T } } \mathbf { P } \mathbf { A } + \mathbf { Q }\tag{4}
$$

where Q is a positive definite weight matrix associated with state deviation.

From (3), it is evident that the control action of the UAV is determined by the error between the current state and the reference state. This relationship implies that increased uncertainty in the UAV's state will result in higher control costs.

## B. Communication for Data Collection

The data collection process is comprising by UAV receiving the information from ground devices (GDs) and UAV uploading to a satellite for forwarding. For UAV-to-Satellite (U2S) data offloading, the channel gain can be modeled using the free space path loss framework. Due to the considerable distance between the UAV and the LEO satellite, the service radius of the satellite can be neglected in comparison to its altitude for the sake of analysis [43]. Consequently, the channel gain between the satellite and the UAV can be formulated as

$$
g _ { \mathrm { s } } = \frac { g _ { 0 } } { \left( H _ { \mathrm { s } } - p _ { z } ^ { \mathrm { u } } \right) ^ { 2 } } \approx \frac { g _ { 0 } } { H _ { \mathrm { s } } ^ { 2 } }\tag{5}
$$

where $g _ { 0 }$ represents the channel power gain at the reference distance. Therefore, the data rate can be calculated by

$$
R _ { \mathrm { s } } ( k ) = B _ { \mathrm { s } } \log _ { 2 } \left( 1 + \frac { p ( k ) g _ { \mathrm { s } } } { \sigma _ { 0 } ^ { 2 } } \right)\tag{6}
$$

where $B _ { \mathrm { s } }$ is the bandwidth allocated for the U2S uplink. The term $p ( k )$ refers to the transmit power of the UAV, and $\sigma _ { 0 } ^ { 2 }$ denotes the variance of the additive noise power at the receiver.

For Ground-to-UAV (G2U) data collection connections, we employ the model presented in [44] due to its simplicity and generality. The communication link between the UAV and GD n at time slot k can be described as either line-of-sight (LoS) or nonLoS (NLoS) with associated probabilities $P _ { n } ^ { \mathrm { L o S } } ( k )$ and $P _ { n } ^ { \mathrm { N L o S } } = 1 - P _ { n } ^ { \mathrm { L o S } } ( k )$ , respectively. The probability of a LoS connection is given by the following equation:

$$
P _ { n } ^ { \mathrm { L o S } } ( k ) = \frac { 1 } { 1 + a \exp ( - b ( \varphi _ { n } ( k ) - a ) ) }\tag{7}
$$

where a and b are environmental parameters, and $\varphi _ { n } ( k ) \ =$ arctan $( ( p _ { z } ( k ) / d _ { n } ^ { h } ( k ) ) )$ is the elevation angle with the horizontal distance between GD n and the UAV represented as $d _ { n } ^ { h } ( k ) =$ $( ( p _ { n , x } ^ { \mathrm { d } } - p _ { x } ^ { \mathrm { u } } ( k ) ) ^ { 2 } + ( p _ { n , y } ^ { \mathrm { d } } - p _ { y } ^ { \mathrm { u } } ( k ) ) ^ { 2 } ) ^ { 1 / 2 }$ . Subsequently, the average path loss is computed by

$$
\overline { { L } } _ { n } ( k ) = P _ { n } ^ { \mathrm { L o S } } ( k ) L _ { \mathrm { L o S } } ( k ) + P _ { n } ^ { \mathrm { N L o S } } ( k ) L _ { \mathrm { N L o S } } ( k )\tag{8}
$$

where the path loss of LoS link and NLoS link are expressed by $L _ { \mathrm { L o S } } ( k ) = ( ( 4 \pi f _ { c } d _ { n } ( k ) / c ) ) ^ { 2 } \eta _ { \mathrm { L o S } }$ and $L _ { \mathrm { N L o S } } ( k ) =$ $( ( 4 \pi f _ { c } d _ { n } ( k ) / c ) ) ^ { 2 } \eta _ { \mathrm { N L o S } }$ , respectively. Here, $f _ { c }$ and c are the carrier frequency and the speed of light, and $d _ { n } ( k ) = ( d _ { n } ^ { h } ( k ) ^ { 2 } +$ $( p _ { z } ^ { \mathrm { u } } ( k ) - p _ { n , z } ^ { \bar { \mathrm { d } } } ( k ) ) ^ { \bar { 2 } } ) ^ { 1 / 2 }$ is the relative distance between the UAV and GD n. The parameters $\eta _ { \mathrm { L o S } }$ and $\eta _ { \mathrm { N L o S } }$ are the excessive path loss of LoS and NLoS conditions, respectively. Consequently, the signal-to-noise ratio (SNR) can be computed by $\mathrm { S N R } _ { n } ( k ) = ( P _ { n } ( k ) / \overline { { L } } _ { n } ( k ) \sigma _ { 0 } ^ { 2 } )$ , where $p _ { n } ( k )$ is the transmitted power of GD n. The achievable data rate for GD n is then expressed by

$$
R _ { n } ( k ) = B _ { 0 } \log _ { 2 } { ( 1 + \mathrm { S N R } _ { n } ( k ) ) }\tag{9}
$$

where $B _ { 0 }$ is the bandwidth of the G2U link. In this article, we adopt the time division multiple access (TDMA) technology for G2U communication.

## C. Sensing for Control Stability

Typically, stability is a crucial aspect of any control system. In our proposed remote wireless control system, the stability is guaranteed when the state of the UAV satisfies the following condition:

$$
\operatorname* { l i m } _ { T \to \infty } \operatorname* { s u p } _ { T } \mathbb { E } \left[ \sum _ { t = 1 } ^ { T } | | \mathbf { e } ( t ) | | ^ { 2 } \right] < \infty\tag{10}
$$

where ${ \bf e } ( t ) = { \bf x } ( t ) - { \bf x } _ { \mathrm { r } } ( t )$ is the trajectory tracking error. This condition indicates that control stability is determined by the average tracking error of the UAV over time.

To ensure control stability, the UAV needs to transmit sufficiently accurate state information to the remote control center for the calculation of control commands. This requires frequent sensing operations to maintain the great control performance. However, the increased sensing frequency will lead to higher power consumption.

For UAV state sensing, we leverage the fusion of GD's measurements and GNSS data. As illustrated in Fig. 3, we conducted an experiment to validate the effectiveness of UAV localization with the assistance of GD. The UAV is equipped with a single-antenna ultra-wideband (UWB), GNSS, and realtime kinematic (RTK) receivers. Four UWB transmitters are deployed on the ground as anchors, their positions precisely surveyed beforehand using GNSS and RTK. Two experiments, UAV self-localization and GD-aided UAV localization, are carried out on a large open playground. Under these conditions, the combination of GD-assisted with GNSS+RTK method achieves over 70% improvement in localization accuracy compared with the GNSS+RTK-only approach. The performance gain will further improve under high dynamics or GNSSdenied scenarios.

In practice, the remote control center may not receive the state information successfully at every time instant due to sensing scheduling and packet dropouts. We denote γ(k) as a binary sensing scheduling variable, where $\gamma ( k ) = 1$ indicates that the UAV performs a sensing operation at the time slot k based on the received information of the GNSS signals from MEO satellites and pilot signals from GDs. Conversely, $\gamma _ { n } ( k ) = 0$ . Subsequently, these measurements are transmitted to the remote controller for fusion and used to compute control commands.

![](images/3a02eedfbb3d0efdd332b9ee4d55145e81a4fa4b213ffc677836272edd40732b.jpg)  
(a)

![](images/41fa3da5e131ae78db241718987b26a07763c8e6a8d491bbad9b1e12b1951070.jpg)  
(b)  
Fig. 3. Experiment scenario and result of real UAV 3-D localization. (a) Experiment deployment. (b) UAV localization accuracy.

Notably, the transmission delay in this Satellite-UAV network is significantly greater than that in the terrestrial networks. To enhance the robustness of the proposed system, we consider the maximum propagation delay of our architecture, where LEO satellites operate as the transparent payload model based on 3GPP R17 NTN standard. This means the satellite transmits the UAV's state information to the remote ground control center immediately upon receipt. The maximum propagation delay for U2S can be calculated by [45]

$$
\tau _ { \mathrm { m a x } } = \frac { ( R _ { 0 } + H _ { \mathrm { s } } ) \sin \Theta _ { \mathrm { m a x } } } { c \cos \varphi _ { \mathrm { m i n } } }\tag{11}
$$

where $R _ { 0 }$ is the Earth's radius, $\Theta _ { \mathrm { m a x } }$ and $\varphi _ { \mathrm { m i n } }$ are the maximum elevation angle and central angle of the LEO satellite.

Consequently, the state estimation of the UAV in remote control center can be expressed as

$$
\mathbf { x } _ { c } ( k + \Delta ) = \gamma ( k ) \underbrace { \hat { \mathbf { x } } ( k + \Delta ) } _ { \mathrm { e s t i m a t i o n } } + \left( 1 - \gamma ( k ) \right) \underbrace { \tilde { \mathbf { x } } ( k + \Delta ) } _ { \mathrm { p r e d i c t i o n } }\tag{12}
$$

where $\Delta = \lfloor ( 2 \tau _ { \operatorname* { m a x } } / \delta _ { s } ) \rfloor$ is the transmission delay in terms of the sampling interval $\delta _ { s } .$ Here, $\hat { \mathbf { x } } ( k { + } \Delta )$ denotes the most recent state based on estimation in the control center, while $\tilde { \mathbf { x } } ( k + \Delta )$ represents the prediction state. Next, we give two Lemmas to establish the conditions for control stability.

Lemma 1 [32]: If (A,B) is controllable, under the LQR control law $\begin{array} { c c c } { { { \bf u } ( k ) } } & { { = } } & { { - { \bf K } { \bf e } ( k ) } } \end{array}$ , where $\begin{array} { r } { { \bf e } _ { k } } & { { } = \mathrm {  ~ \bf ~ x } _ { b } ( k ) - \mathrm { \bf ~ x } _ { \mathrm { r } } ( k ) } \end{array}$ is the remote estimation tracking error covariance, then if lim su $\begin{array} { r } { \mathrm { p } _ { T  \infty } ( 1 / T ) \sum _ { k = 1 } ^ { T } \mathbb { E } [ \mathbf { e } _ { k } ] \quad < \quad \infty } \end{array}$ , the control system is stable.

Lemma 1: gives a connection between control stability and remote estimation stability. In summary, if the remote estimation is stable, the WNCS is also stable. Subsequently, we introduce Lemma 2 to provide a sufficient condition for guaranteeing the remote estimation stability.

Lemma 2 [33]: Let $\rho ( k ) = \mathbb { P } ( \chi ( k ) = 1 )$ denote the probability of successful state transmission of the UAV at time slot k. For $q ( k ) \geq 2$ , the remote estimation remains stable at time slot $k + q ( k )$ if the following condition is satisfied:

$$
\rho ( k ) > 1 - \frac { 1 } { ( \operatorname* { m a x } { \{ | \lambda _ { m } | \} } ) ^ { q ( k ) } }\tag{13}
$$

where $\lambda _ { m }$ is an eigenvalue of the matrix A, and $q ( k )$ is the time duration from the current time and the next scheduled sensing time.

Lemma 2: showcases the relationship among control stability, sensing scheduling, and sensing success probability. The successful state transmission probability is given by $\rho ( k ) = P _ { \mathrm { G 2 U } } ( k ) P _ { \mathrm { U 2 S } } ( k )$ , where $P _ { \mathrm { G 2 U } } ( k )$ and $P _ { \mathrm { U 2 S } } ( k )$ are the LoS probability on G2U and U2S links, respectively. Due to the high channel quality of U2S links, the LoS probability between UAV and satellite can be denoted as 1. Consequently, we can express $\rho ( k ) = \operatorname* { m a x } \{ P _ { n } ^ { \mathrm { L o S } } ( k ) , \forall n \}$

## III. SENSING, COMMUNICATION AND CONTROL CO-DESIGN PROBLEM

The endurance and service performance of the UAV system are fundamentally constrained by its on-board energy, which is inherently limited due to size and weight restrictions [46]. In this article, we aim to optimize the EE of the UAV by carefully managing its trajectory, power allocation, and sensing strategies, while maintaining the requisite levels of wireless control stability and communication reliability. In Section III, we first provide a comprehensive calculation of energy consumption, followed by the formulation of the optimization problem for maximizing EE.

## A. Energy Consumption Calculation

The energy consumption of the UAV includes state sensing, data uploading, and control actions. The detailed calculation of each component is presented below.

Energy Consumption of Control: The energy consumption for UAV control comprises the propulsion energy required to adjust its trajectory and the hovering energy expended during data collection. First, the propulsion energy is determined by the control actions in (1) based on the given reference state and the LQR output. According to the model proposed in [47], the propulsion energy consumption for control is expressed as

$$
E _ { \mathrm { f } } ( k ) = \delta \left( \kappa _ { 1 } \parallel { \pmb v } ( k ) \parallel ^ { 3 } + \frac { \kappa _ { 2 } } { \parallel { \pmb v } ( k ) \parallel } \left( 1 + \frac { \parallel { \bf u } ( k ) \parallel ^ { 2 } } { g ^ { 2 } } \right) \right)\tag{14}
$$

where $\kappa _ { 1 }$ and $\kappa _ { 2 }$ are the fixed parameters, and $g$ is the gravitational acceleration. The term δ denotes the length of one time slot. The hovering energy of the UAV can be calculated as $E _ { \mathrm { h } } = \delta P _ { \mathrm { h } }$ , where $P _ { \mathrm { h } }$ is the power required for hovering.

Energy Consumption of Sensing and Communication: The energy consumption for sensing is determined by the sensing scheduling strategy. We assume a fixed energy consumption $E _ { \mathrm { s } }$ for each sensing process. The energy consumption for communication is determined by the data uploading schedule. For time slot $k ,$ it is calculated as $E _ { \mathrm { d } } ( k ) = p ( k ) \delta$

## B. Problem Formulation

Denoting the total number of time slots as T, the EE of the UAV is defined as

$$
\eta _ { \mathrm { E E } } = \frac { \sum _ { k = 1 } ^ { \mathrm { T } } R _ { \mathrm { s } } ( k ) \delta } { \sum _ { k = 1 } ^ { T } \left( E _ { \mathrm { f } } ( k ) + E _ { \mathrm { h } } ( k ) + \gamma ( k ) E _ { \mathrm { s } } + E _ { \mathrm { d } } ( k ) \right) } .\tag{15}
$$

In this article, our objective is to maximize the EE of the UAV by optimizing its trajectory, power allocation, and sensing strategies, while maintaining the necessary level of control stability and communication reliability, which imposes the co-design among sensing, communication, and control. Let $\gamma = \{ \gamma ( k ) , \forall k \}$ and $\textbf { P } = \{ p ( k ) , \forall k \}$ denote the variables of sensing scheduling and power allocation, respectively. We denote ${ \mathbf X } = \{ { \mathbf x } ( k ) , \forall k \}$ as the trajectory of the UAV.

Therefore, the proposed optimization problem can be formulated as

$$
\begin{array} { r l } & { \mathrm { m a x } _ { , x } \quad \eta _ { t h , x } } \\ & { \mathrm { c } ^ { p , x , x } } \\ & { \mathrm { s . t . } \quad \mathrm { C } ^ { 1 } : \gamma ( k ) \in \{ 0 , 1 \} \quad \forall k } \\ & { \mathrm { C } : \displaystyle \sum _ { k = 1 } ^ { T } { E } _ { k } ( k ) \geq \sum _ { n = 1 } ^ { T } \sum _ { n = 1 } ^ { T } R _ { n } ( k ) \quad \forall n } \\ & { \mathrm { c . t . } \quad \quad \displaystyle \sum _ { k = 1 } ^ { T } R _ { n } ( k ) \geq \sum _ { s } \forall n } \\ & { \mathrm { C } : \displaystyle \sum _ { k = 1 } ^ { T } R _ { n } ( k ) \geq p _ { s } \quad \forall n } \\ & { \mathrm { C } : \displaystyle \{ p _ { k } \} \leq p _ { k } \mathrm { a r } \quad \forall k } \\ & { \mathrm { C } : \eta _ { s } : \upsilon ( k ) \leq \upsilon _ { \mathrm { m a x } } \quad \forall k } \\ & { \mathrm { C } : \upsilon ( k ) \leq \upsilon _ { \mathrm { m a x } } \quad \forall k } \\ & { \mathrm { C } : \displaystyle \{ a ( k ) \leq \tan \quad \forall k } \\ & { \mathrm { C } : \rho ( k ) > 1 - \quad \quad \quad \quad \quad \quad \quad } \end{array}\tag{16}
$$

where C1 is the constraint for sensing scheduling, while C2 and C3 correspond to the data uploading and collection constraints for communication scheduling, respectively. C4 represents the constraint of power limitation, where $p _ { \mathrm { m a x } }$ is the maximum transmitted power of the UAV. Constraints C5 and C6 are the safe flight constraints for control by limiting velocity and acceleration, and C7 guarantees the control stability.

Note that the objective function is nonconvex and the constraints involve both discrete and continuous variables, rendering a mixed-integer nonlinear programming problem. In general, it is difficult to solve it by using traditional optimal solvers.

## IV. PROPOSED EFFICIENT ALGORITHM

In this section, we present a computationally efficient algorithm to find a suboptimal solution of problem (16) by sequentially optimizing UAV's trajectory, power allocation, and sensing strategies. Specifically, we first determine the optimal reference trajectory with given hovering points for data collection using a DQN-based method, which is a segmented design strategy and can obtain the asymptotically optimal result due to the settings of hovering for data collection and flying for changing location. Next, we derive the closedform power allocation results for each data collection process. Finally, the sensing strategies are provided through a 1-D search method to optimize the output of LQR, which can also guarantee the great performance of our objective.

## A. DQN-Based UAV Trajectory Determination

Before initiating the data collection process, we need to establish the optimal trajectory firstly for the UAV based on the given hovering points $\mathbf { x } _ { \mathrm { r } } ( i ) = [ p _ { x } ^ { \mathrm { r } } ( i ) , p _ { \mathrm { v } } ^ { \mathrm { r } } ( i ) , p _ { z } ^ { \mathrm { r } } ( i ) ] ^ { \mathrm { T } } , i \in \mathcal { N } _ { \mathrm { d } }$ Due to our setting of the UAV hovering for collecting the data of GDs and flying for uploading them to the satellite, the optimal reference trajectory consists of several optimal segments between adjacent hovering points, with the aim of minimizing energy consumption for flying.

Therefore, we can reformulate the total flying energy optimization problem as a multistage flying energy optimization problem. In each stage, the UAV optimizes its reference state solely between adjacent hovering points. Due to the inherent constraints associated with these hovering points, both the initial and final velocities are set to zero. To simplify the problem and identify the reference trajectory X\* that satisfies to dynamic constraints C5 and C6, we discretize the UAV's acceleration u into distinct values. Taking the optimization process of the ith stage as an example, this sub-optimization problem can be expressed as

$$
\begin{array} { r l } & { \underset { \mathbf { X } _ { \mathrm { r } } ^ { \ast } , \mathbf { u } } { \mathrm { m i n } } \quad E _ { \mathrm { f } } ^ { i } } \\ & { \mathrm { s . t . } \quad \mathbf { X } _ { \mathrm { r } } ^ { \ast } ( k _ { i , \mathrm { m a x } } ) = \mathbf { x } _ { \mathrm { r } } ( i ) \quad \forall i } \\ & { \quad v ( k _ { i , 0 } ) = 0 \quad \forall i } \\ & { \quad v ( k _ { i , \mathrm { m a x } } ) = 0 \quad \forall i } \\ & { \quad \mathbf { C } 5 , \mathbf { C } 6 } \end{array}\tag{17}
$$

where $\mathbf { x } _ { \mathrm { r } } ^ { * } ( k _ { i , \operatorname* { m a x } } )$ represents the final state of the ith trajectory, and $\begin{array} { r } { E _ { \mathrm { f } } ^ { i } = \sum _ { j = 1 } ^ { k _ { i , \mathrm { m a x } } } E _ { \mathrm { f } } ( j ) } \end{array}$ denotes the total moving energy consumption during the ith trajectory. The variables $k _ { i , \mathrm { m a x } }$ and $k _ { i , 0 }$ indicate the initial and the final time slots of the ith trajectory, respectively.

This trajectory optimization problem is a sequential optimization problem, where traditional iterative optimization algorithms exhibit poor efficiency due to the frequent reoptimization when the trajectory changes. DQN offers a promising solution by combining the fitting capabilities of neural networks with the decision-making capabilities of reinforcement learning models, thereby facilitating efficient and real-time decision-making. Consequently, we employ the DQN algorithm to address the optimization problem outlined in (17). The overall process is illustrated in Fig. 4.

![](images/ec6cbfec222ad8fab89aba93b17390797de59c0b66e7c9d35c544e96e2433006.jpg)

Fig. 4. Process of DQN-based UAV trajectory optimization.  
![](images/83f698308cf29cdce76973d2389776b5c66c1f21e56926700cbf228c4c0b3d5e.jpg)  
Fig. 5. Timing diagram of the remote UAV control system.

TABLE I  
MAIN SIMULATION PARAMETERS
<table><tr><td>Communication Parameters Carrier frequency</td><td>Value fc = 2 (GHz)</td></tr><tr><td>UAV-Satellite communication bandwidth Ground-UAV communication bandwidth Noise power The channel gain at 1 m Threshold of SNR Height of LEO Minimum elevation angle Motion noise State transmission noise Weight matrix of control cost Weight matrix of LQR</td><td>Bs = 5 (MHz) B0 = 0.5 (MHz) σ2 2 = −110 (dBm) β0 = −80 (dB) γth = 3 (dB) Hs = 1000 (Km) min = 50 (°) σx = σy = σz = 0.005 (m) R = diag{I3×3, 0.1 · I3×3} € = 0.5 · I3×3 Q = I6× 6</td></tr><tr><td>Minimum time slot Sensing energy consumption Control Parameters</td><td>δ = 0.02 (s) Es = pmaxδ (J) Value</td></tr><tr><td>Time slot Ts d v DQN action space DQN reward value for destination DQN target update frequency</td><td>0.1 (s) d ∈ [0, 250] (m) v ∈ [0, 50] (m/s) {0, 1, · · . , 10} (m/s2) Rd = 30000 C = 50</td></tr></table>

To execute the DQN algorithm, we formulate a Markov decision process (MDP) that comprises a state space S, an action space A, and a reward function R. In this MDP, the UAV's dynamic model is presented in (1). To minimize energy consumption, the UAV will navigate toward the target hovering point along the shortest path. Consequently, the trajectory determination can be considered as a 1-D acceleration decision problem. The distance and velocity of the UAV can be expressed as

$$
\begin{array} { c } { { \left[ d ( k + 1 ) \right] = \left[ 1 - \delta \right] \left[ d ( k ) \right] + \left[ - \frac { 1 } { 2 } \delta ^ { 2 } \right] a ( k ) } } \\ { { \nu ( k + 1 ) } } \end{array}\tag{18}
$$

where $d$ denotes the distance of the UAV to the target position, ν represents the UAV's velocity, and $a$ denotes the UAV's acceleration. In addition, d, v, and a are treated as scalars here since the trajectory is a straight line. Due to the symmetry of energy consumption during acceleration and deceleration, we can reduce it to determining the actions required to cover half of the distance with minimal energy consumption. Due to requiring the final velocity to be zero would necessitate penalty terms in the reward function, this simplification allows us to eliminate the constraint of achieving a final velocity of zero, thereby streamlining the reinforcement learning process. Moreover, by considering solely on the acceleration (or deceleration) process, we effectively reduce the action space. In the following, we will define the state space, action space, reward function, and algorithm in detail.

1) State and Action Space: The state is represented as ${ \bf s } =$ $[ d , \nu ] ^ { \mathrm { T } } \in { \mathcal { S } } .$ The actions are represented as $a \in { \mathcal { A } } .$ In this MDP, the objective of UAV trajectory determination is to compute the required acceleration for the subsequent time slot based on the UAV's current distance to the target and its velocity.

2) Reward Function: Our reward function comprises two sub-reward components. The first component, as defined in (14), imposes a penalty for the power consumption incurred by the UAV moving. The second component is an instantaneous reward granted when the UAV successfully reaches the destination, encouraging it to move toward the target. Consequently, the overall reward is denoted as $r = E _ { \mathrm { f } } ( k ) + R _ { \mathrm { d } } .$ where $R _ { \mathrm { d } }$ represents the specific value of the reward for reaching the destination.

3) Algorithm: The proposed DQN-based algorithm is detailed in Algorithm 1. We commence by initializing the replay buffer. Next, both the Q-network $\mu _ { Q }$ and the target $\mathrm { Q } \mathrm { - }$ network $\mu _ { Q ^ { \prime } }$ are initialized with the same random network parameters. At the beginning of each training episode, we reset the state of the UAV, including its distance and velocity. Actions are selected based on a probabilistic approach to explore the state space; otherwise, the action with the highest $Q$ value is chosen. The environment interacts with the chosen action, yielding the new state s and the associated reward r according to the formulas mentioned above. We then store the transition $( \mathbf { s } , a , r , \mathbf { s } ^ { \prime } )$ into the replay buffer and randomly sample a mini-batch of transitions to train the Q-network $\mu _ { Q }$ using the Bellman equation. The target Q-network $\mu _ { Q ^ { \prime } }$ is updated with the parameter $\mu _ { Q }$ every $C$ steps. Each episode is finished when the distance between the UAV and the target point reduces to zero.

## B. Communication Power Allocation for Data Uploading

For a given trajectory in Algorithm 1, the flying time is fixed. As we mentioned, the UAV is hovering for data collection and flying for data uploading. Consequently, this optimization can be solved piecewise without loss of optimality. The hovering time of each hovering point can be easily computed using (9), which collects the information with the maximum data rate to minimize hovering energy consumption and improve the UAV's EE. Taking the ith flying process as an example, we denote the flying time as $T _ { i }$ . Given the variables γ, and X, the original problem for optimizing power allocation to maximize the EE of the UAV during the ith flying process can be reformulated as

Algorithm 1 DQN-Based Algorithm for Determining the   
Reference Trajectory   
1 Initialize replay buffer.   
2 Initialize Q-network $\mu _ { Q }$ and target Q-network $\mu _ { Q ^ { \prime } }$   
with the same random network parameters.   
3 for episode = 1 to M do   
4 Initialize state $s \colon$ set the distance and velocity   
of the UAV.   
5 while s is not terminal do   
6 Select a random action a according to the probabil  
ity, otherwise $a = \arg \operatorname* { m a x } _ { a } \mu _ { Q } ( \mathbf { s } , a ) .$   
7 Execute action a and observe next state $\mathbf { s } ^ { \prime }$   
and reward r.   
8 Store transition $( \mathbf { s } , a , r , \mathbf { s } ^ { \prime } )$ in the replay buffer.   
9 Sample random mini-batch of transitions   
$( \mathbf { s } _ { j } , a _ { j } , r _ { j } , \mathbf { s } _ { j } ^ { \prime } )$ from the replay buffer.   
10 $\mathbf { s } _ { j } ^ { \prime }$ is terminal then   
11 $q _ { j } = r _ { j }$   
12 else   
13 $q _ { j } = r _ { j } + \gamma \operatorname* { m a x } \mu _ { Q ^ { \prime } } ( \mathbf { s } _ { j } ^ { \prime } , a ^ { \prime } )$   
14 end if   
15 Use $q _ { j }$ to train the action value network $\mu _ { Q } .$   
16 for Every C steps do   
17 Update $\mu _ { Q ^ { \prime } } = \mu _ { Q }$   
18 end for   
19 Set ${ \mathbf { s } } = { \mathbf { s } } ^ { \prime } .$   
20 end while   
21 end for

$$
\begin{array} { l } { \underset { \mathbf { \Delta } \mathbf { P } ( i ) } { \operatorname* { m a x } } . \quad \frac { \sum _ { k = 1 } ^ { T _ { i } } R _ { s } ( k ) \delta } { \sum _ { k = 1 } ^ { T _ { i } } E _ { \mathrm { d } } ( k ) + A _ { 1 } ( i ) } } \\ { \mathrm { s . t . } \quad \mathrm { C } 2 , \mathrm { C } 4 } \end{array}\tag{19}
$$

where $\mathbf { P } ( i )$ is the power allocation set for the ith flying process, and $\begin{array} { r } { A _ { 1 } ( i ) = \sum _ { k = 1 } ^ { T _ { i } } ( E _ { \mathrm { f } } ( k ) + \gamma ( k ) E _ { \mathrm { s } } ) } \end{array}$ .

In the context of U2S communication, the channel gain can be approximately dependent on the height of the satellite [21], indicating that the data rate and transmitted power are the same during the ith flying process, denoted by $R ( i )$ and $P ( i ) .$ respectively. Therefore, the objective function in (19) can be rewritten as

$$
f = \frac { D _ { \mathrm { s } } \delta } { \frac { D _ { \mathrm { s } } P ( i ) } { R ( i ) } \delta + A _ { 1 } ( i ) }\tag{20}
$$

where the constraints are satisfied while maximizing $f .$ This leads to the maximization of the following component:

$$
f _ { 1 } = \frac { R ( i ) } { P ( i ) } = \frac { B \log _ { 2 } \left( 1 + \frac { P ( i ) g _ { s } } { \sigma _ { 0 } ^ { 2 } } \right) } { P ( i ) } .\tag{21}
$$

![](images/161608e791d15a8f449585fa4d031ee2289793629baa65e175e0810a21393e41.jpg)

![](images/532b42e2c7edf59b45b6385c5962cbc590e074feeec9bd469fe1a9793082116e.jpg)

![](images/dfee10c3f830fd9ab7a10e084a57dfd020853df268408d31180e431b1e88bc19.jpg)

![](images/06be0808561ab9c321b0f2f17d77087baf62627ccc98ac0a7fbd9bf9edb2dac7.jpg)  
Fig. 6. Convergence of DQN-based trajectory determination.

![](images/eaf8afbf702d1c572b4e41b6a53e2b927c77039f1cff5cd0358b89298b97a6a5.jpg)  
Fig. 7. Illustration of our proposed remote control system for data collection.

![](images/63d71433d5ccabe7a7ba29c0d26c40ff0fa2f15c9ba487b03c18bd4330adf34a.jpg)  
Fig. 8. Sensing scheduling under different control settings.

The first derivative of $f _ { 1 }$ with respect to power is given by

$$
\frac { \partial f _ { 1 } } { \partial P ( i ) } = \frac { \log _ { 2 } \exp \frac { g _ { s } } { \sigma _ { 0 } ^ { 2 } + P ( i ) g _ { s } } - \log _ { 2 } \left( 1 + \frac { P ( i ) g _ { s } } { \sigma _ { 0 } ^ { 2 } } \right) } { ( P ( i ) ^ { 2 } ) } .\tag{22}
$$

It can be easily evident that (22) is monotonically decreasing with respect to $P ( i ) ,$ which means the concavity of the function $f .$ Therefore, there exists an optimal power $P _ { \mathrm { o p t } }$ that

![](images/1ab26048de0736dadb45c5b906eb4b955e5c1cf77f9b6330a992becabc729c84.jpg)  
Fig. 9. Performance of EE versus different λ.

![](images/7eca8ea26977102a1b3d71d48f34588970e5526089b9713e8fa6630b2edbc9e5.jpg)  
Fig. 10. Performance of EE versus different minimum data sizes.

maximizes the EE of the UAV. The optimal power can be calculated by solving the following equation:

$$
\log _ { 2 } \left( \exp \left( \frac { g _ { s } } { \sigma _ { 0 } ^ { 2 } + P ( i ) g _ { s } } \right) \right) - \log _ { 2 } \left( 1 + \frac { P ( i ) g _ { s } } { \sigma _ { 0 } ^ { 2 } } \right) = 0 .\tag{23}
$$

It is clear that this equation has only one root due to the monotonically increasing property of the left term. To ensure the completion of data uploading during the flying time, there exists a minimum data rate $R _ { \mathrm { m i n } } ( i ) ~ = ~ ( D _ { s } / T _ { i } )$ Consequently, we can derive the minimum transmitted power as $P _ { \mathrm { m i n } } ( i ) ~ = ~ ( 2 ^ { ( R _ { \mathrm { m i n } } ( i ) / B ) } ~ - ~ 1 ) ~ \cdot ~ ( \sigma _ { 0 } ^ { 2 } / g _ { s } )$ Since the objective function is concave, the optimal rate for each GD is reached when $P ( i ) = \mathrm { m a x } \{ P _ { \mathrm { o p t } } , P _ { \mathrm { m i n } } ( i ) \}$ . To satisfy constraint C4, the optimal transmitted power during flying times slots is given by $P ^ { o } = \operatorname* { m i n } \{ P ( i ) , P _ { \operatorname* { m a x } } \}$

Remark 1: When the $p _ { \operatorname* { m a x } } \ \leq \ P _ { \operatorname* { m i n } } ( i )$ , it indicates that the UAV cannot finish the data uploading process during the flight. In this situation, the UAV is allowed to spend additional time over the hovering points for data uploading. The new data collection for GD starts when the previous data uploading process has been completed.

## C. Sensing Scheduling for LQR Control

Given the power allocation P and reference state X, the EE depends only on the sensing strategy, which can determine the sensing energy and control energy to combat the trajectory

![](images/6d628ae3b8a232a8ff66551596858e11fcb7c53d089f8d97ac3ce2852b557819.jpg)

![](images/8b5975af324467ec91812100d1bd3511c492224e009ad1e85830ac646e897aed.jpg)  
Fig. 11. Performance of EE versus different maximum transmitted power.

tracking error. Therefore, the original optimization problem can be reformulated as

$$
\begin{array} { l } { \displaystyle \operatorname* { m i n } _ { \gamma } . ~ \sum _ { k = 1 } ^ { T } E _ { \mathrm { f } } ( k ) + \gamma ( k ) E _ { \mathrm { s } } } \\ { \mathrm { s . t . } ~ \mathrm { C } 1 , \mathrm { C } 7 . } \end{array}\tag{24}
$$

As given in (12), the state information utilized for calculating the LQR output is determined by the current sensing scheduling decision. To clearly express the UAV's state at the remote control center, we adopt the AoI metric into the expression (12), where the φ(k) ∈ N represents the time duration between previous successful reception time slot and the current time slot k. Accordingly, the updating rule for AoI can be expressed as

$$
\phi ( k + \Delta ) = \left\{ \begin{array} { l l } { \Delta , } & { \lambda ( k ) = 1 } \\ { \phi ( k + \Delta - 1 ) + 1 , } & { \mathrm { o t h e r w i s e . } } \end{array} \right.\tag{25}
$$

The estimation state at the remote center for $\lambda ( k ) = 1$ can be written as [37]

$$
\begin{array} { l } { { \displaystyle { \hat { \mathbf { x } } } ( k + \Delta ) = \mathbf { A } ^ { \Delta } \mathbf { x } ( k ) + \sum _ { j = 0 } ^ { \Delta - 1 } \mathbf { A } ^ { j } \mathbf { B } { \tilde { \mathbf { u } } } ( k + \Delta - j - 1 ) } } \\ { { \displaystyle ~ + ~ { \tilde { \mathbf { w } } } ( k + \Delta - 1 ) } } \end{array}\tag{26}
$$

where $\begin{array} { r } { \tilde { \mathbf { w } } ( k + \Delta - 1 ) = \sum _ { j = 1 } ^ { \Delta } \mathbf { A } ^ { j - 1 } \mathbf { w } ( k + \Delta - j ) } \end{array}$ and $\tilde { \mathbf { u } } ( k ) =$ K(δ(k) − xr(k)).

When $\lambda ( k ) = 0 ,$ the predicated state at the remote center at time slot k is expressed as

$$
\tilde { \mathbf { x } } ( k + 1 ) = \mathbf { A } \tilde { \mathbf { x } } ( k ) + \mathbf { B } \tilde { \mathbf { u } } ( k ) + \mathbf { w } ( k ) .\tag{27}
$$

Fig. 5 illustrates the entire control process of the proposed architecture. The first diagram depicts the sensing action, while the second diagram illustrates the sensing state at the sensor located in the UAV. The third diagram shows the state of the UAV at the remote control center for calculating the control commands, and the final diagram displays the received actions at the actuator. When $\gamma ( k ) ~ = ~ 1$ , the sensing operation is performed to obtain the current UAV state x(k). Then, the state is transmitted to the remote control center, where the controller computes the control commands based on the latest estimated state and predicts the state for subsequent control command calculations. Following this, the actuator in the UAV executes a set of actions for control over a specified period until receiving the next set of control commands.

To guarantee the control stability in C7, we take the logarithm operation. Then, we can obtain the upper bound for the sensing interval at each time step using the equation

$$
q _ { \operatorname* { m a x } } ( k ) = \frac { - \ln ( 1 - \rho ( k ) ) } { \ln ( \operatorname* { m a x } \{ \lambda _ { m } \} ) } .\tag{28}
$$

As long as the scheduling duration between two sampling time instants is less than this upper bound, the control process is considered stable. Given the maximum sensing interval and the detailed control function, there exists an optimal sensing interval for each time slot. Therefore, the problem (24) can be effectively addressed by a 1-D search method.

## V. SIMULATION RESULTS

In this section, we evaluate the proposed method through extensive numerical simulations and platform experiments. The basic simulation setup is based on the existing specifications, which are summarized in Table I. The performance of the proposed method is investigated within a 1000 × 1000 × 300 m area, where 10 GDs and one UAV are deployed. The hovering points are set directly above the GDs.

## A. Numerical Simulations

At the beginning, we assess the proposed DQN-based algorithm to determine the velocity and acceleration of the reference trajectory X with the given hovering points $\mathbf { X } _ { \Gamma } .$ Fig. 6 depicts the convergence performance of the proposed DQN method for different optimization distances. During the training process, we select typical positions of the UAV relative to the target at distances of 250, 200, 150, and 100 m. Training begins at a distance of 250 m, and the first figure illustrates the rapid convergence of energy consumption of the UAV flying during this training phase (The first subfigure). Subsequently, for the other training distances (200, 150, and 100 m), fewer episodes are required to obtain the reference trajectory with low energy consumption due to the longer-distance trajectory encompassing the shorterdistance trajectories. This training process demonstrates that our method exhibits good generalization capabilities.

Next, we illustrate the comparison between the reference trajectory and the trajectory generated by our proposed method. As shown in Fig. 7, the proposed method can obtain an excellent tracking performance in relation to the reference state. The sub-figure showcases the detailed UAV motions, which closely align with the reference points. Specifically, as we expected, the tracking control performance at the hovering points is better than the flying process due to the better and stabler sensing results.

![](images/1d43d0af007e075196400001ccf4d45fc58797b461c61a93943f87334e15f5b9.jpg)

![](images/d5dc36d41ba60e4a5b5ae384ade55d272540874e68c72bd7deb1d82abed4400f.jpg)  
Fig. 12. Experiment of UAV flying on Rflytools.

Fig. 8 illustrates the sensing scheduling actions under various system settings. The parameter $\lambda _ { m }$ can be changed by adjusting a0. As discussed in Section II, a higher eigenvalue $\lambda = \operatorname* { m a x } ( \lambda _ { m } )$ of the state transition matrix results in increased instability of the control system. Consequently, this necessitates a higher sensing frequency to maintain the stability of our wireless control system. As shown in Fig. 8, sensing operations decrease around the time slot 140 s, when the UAV has finished the data collection process and is hovering over the final location for a long time. This is due to the high probability of successful sensing and a stable state during UAV hovering. As a result, sensing operations should be reduced in this situation to save energy.

In Fig. 9, we investigate the EE under different control settings of λ. An increase in λ leads to greater action energy consumption by the UAV to counter control instability during state transitions in (1), which reflects the lower EE. For the minimum data collection size of $D _ { \mathrm { s } } ~ = ~ 1 0 ~ { \mathrm { M b } } .$ the EE is comparable between $p _ { \operatorname* { m a x } } = 1 0 \mathrm { W }$ and $p _ { \operatorname* { m a x } } = 1 5 ~ \mathrm { W } ,$ as the optimal power allocation derived in Section III remians below $p _ { \mathrm { m a x } }$ . However, when the minimum data size is increased tp $D _ { \mathrm { s } } ~ = ~ 1 5 ~ \mathrm { { M b } }$ , the performance of EE with $p _ { \mathrm { m a x } } ~ = ~ 1 5$ W is better than $p _ { \mathrm { m a x } } \ : = \ : 1 0 \ : \ : \mathrm { W } ,$ indicating that the optimal transmitted power exceeds $p _ { \mathrm { m a x } }$ . The higher power accelerates the data uploading process, thereby reducing the UAV's flight duration. Notably, the EE for $D _ { \mathrm { s } } ~ = ~ 1 5$ Mb is significantly greater than that for $D _ { \mathrm { s } } = 1 0 ~ \mathrm { M b }$ , as the $\mathrm { U A V } \mathbf { \hat { s } }$ flight time is not fully utilized for smaller data sizes.

![](images/834f586cb24cd327a5625e46334b7034edf084ba847ddaf1b4a542f7ec45e274.jpg)

![](images/2c9f21917d09397268c49ffba19332a1183b8b2deef127424ae0d2c99121222f.jpg)

To reveal the relationship between the maximum transmission power and the minimum data collection size, we conduct the simulation presented in Fig. 10. For a given $p _ { \mathrm { m a x } }$ the performance of EE increases with increasing Ds when the data size is small, which corroborates the observations in Fig. 9. Nevertheless, as the data size continues to increase, the EE begins to decline due to the extended hovering and uploading durations. For larger data sizes, the value of EE is mainly up to the maximum power, which can reduce the time duration for the data collection task. In contrast, for relatively small data sizes, the EE depends on the optimal power rather than the maximum power.

In Fig. 11, we further elucidate the results presented in Fig. 10. In the low transmission power region, the EE for smaller data sizes outperforms that for relatively larger data sizes. The smaller data size allows for a faster data uploading process, which can be completed during the UAV's fight stage. Conversely, increasing the data size at low transmission power leads to additional hovering time for data uploading, resulting in a decrease in EE. The clearer results are shown in the second sub-figure. We can find that each data size has an associated optimal transmission power. Beyond this optimal point, increasing the transmission power results in a decline of EE due to the increased energy consumption for sensing. This observation reflects a fundamental trade-off among communication, UAV control, and state sensing.

## B. Platform Experiments

In this section, we conduct the system-level experiment on the Rflytoos platform, which is developed with tools such as Pixhawk/PX4, MATLAB/Simulink, Python/AI, and Linux/ROS, and supports the development of algorithms for intelligent unmanned systems, including 3-D scene modeling, vehicle motion modeling, low-level flight control, intelligent perception and planning, etc. Leveraging the foundational principles of flight control and kinematic logic, the Rfly-Tools platform performs UAV simulations under realistic flight control conditions. By integrating the Unreal Engine, the platform accurately reproduces various external environments encountered during UAV flight, such as terrain, weather, wind speed, and tall buildings. The simulation scenario in this part is a custom-built urban environment modeled in Unreal Engine 4 (UE4), incorporating features such as high-rise buildings, roads, and vehicles. Due to the complexity of the custombuilt environment, the simulation space is constrained to $1 0 0 \times 1 0 0 \times 5 0 \mathrm { ~ m ~ }$ . The UAV model used in this experiment simulation is a custom-designed quadrotor equipped with DJI 2312 KV960 motors, APC10 × 4.5MR propellers, Hobbywing XRotor 20A ESCs, and a Gens ace LiPo 3S-11.1V-25C-5500 mAh battery. The total weight of the UAV is 1.5 kg, with a frame size of 450 mm.

This experiment uses outputs of the proposed algorithm to conduct real-time flight testing, including sensing scheduling results on LQR control, flying, and hovering time durations. Fig. 12 illustrates the process of the UAV's takeoff and data collection, where the left red text in each sub-figure displays the UAV's states, generated by the platform based on the inputs from simulation results, and the right side of each sub-figure depicts the corresponding stage of the proposed data collection procedure. These results demonstrate the consistency between the theoretical simulation and the system-level implementation, thereby validating the feasibility and effectiveness of our proposed algorithm.

## VI. CONCLUSION

In this article, we propose a Satellite-UAV architecture for remote data collection, where the UAV is controlled by a remote control center via satellite relays. We first establish a framework for UAV control, data collection, and uploading, and UAV's state sensing. A joint optimization problem is presented subsequently by designing UAV trajectory, transmission power, and sensing strategies to maximize the EE of the UAV, while ensuring the control stability and communication reliability. The numerical results consistently demonstrate that our proposed method achieves excellent EE performance without compromising communication reliability and control stability, and also provides comprehensive design strategies with different data sizes and power limitations. In addition, the results showcase the inherent relationships among UAV control, data communication, and state sensing in terms of the EE. Our study can provide promising solutions and valuable insights for efficient data collection in remote environment monitoring and emergency rescue operations.

## REFERENCES

[1] Z. Wang, R. Liu, Q. Liu, J. S. Thompson, and M. Kadoch, "Energyefficient data collection and device positioning in UAV-assisted IoT," IEEE Internet Things J., vol. 7, no. 2, pp. 1122–1139, Feb. 2020.

[2] X. Qi, J. Chong, Q. Zhang, and Z. Yang, “Toward cooperatively caching in multi-UAV-assisted network: A queue-aware CDS-based reinforcement learning mechanism with energy-efficiency maximization," IEEE Internet Things J., vol. 11, no. 9, pp. 16461–16477, May 2024.

[3] T. Do-Duy, L. D. Nguyen, T. Q. Duong, S. R. Khosravirad, and H. Claussen, “Joint optimisation of real-time deployment and resource allocation for UAV-aided disaster emergency communications," IEEE J. Sel. Areas Commun., vol. 39, no. 11, pp. 3411–3424, Nov. 2021.

[4] T. Liang, W. Liu, J. Yang, and T. Zhang, "Age of information based scheduling for UAV aided emergency communication networks," in Proc. IEEE Int. Conf. Commun. (ICC), May 2022, pp. 5128–5133.

[5] X. Qi, J. Chong, Q. Zhang, and Z. Yang, "Collaborative computation offloading in the multi-UAV fleeted mobile edge computing network via connected dominating set," IEEE Trans. Veh. Technol., vol. 71, no. 10, pp. 10832–10848, Oct. 2022.

[6] T. Liang, T. Zhang, S. Zhou, W. Liu, D. Li, and Q. Zhang, "UAVaided localization and communication: Joint frame structure, beamwidth, and power allocation," IEEE J. Sel. Areas Sensors, vol. 1, pp. 154–165, 2024.

[7] T. Liang, T. Zhang, and Q. Zhang, “Toward seamless localization and communication: A satellite-UAV NTN architecture," IEEE Netw., vol. 38, no. 4, pp. 103–110, Jul. 2024.

[8] J. Liu, P. Tong, X. Wang, B. Bai, and H. Dai, "UAV-aided data collection for information freshness in wireless sensor networks," IEEE Trans. Wireless Commun., vol. 20, no. 4, pp. 2368–2382, Apr. 2021.

[9] C. Lei, W. Feng, J. Wang, S. Jin, and N. Ge, “Control-oriented power allocation for integrated satellite-UAV networks," IEEE Wireless Commun. Lett., vol. 12, no. 5, pp. 883–887, May 2023.

[10] N. Hosseini, H. Jamal, J. Haque, T. Magesacher, and D. W. Matolak, “UAV command and control, navigation and surveillance: A review of potential 5G and satellite systems," in Proc. IEEE Aerosp. Conf., Mar. 2019, pp. 1–10.

[11] T. Liang, J. Yang, and T. Zhang, "UAV aided vehicle positioning with imperfect data association," in Proc. IEEE 93rd Veh. Technol. Conf. (VTC-Spring), Jun. 2021, pp. 1–6.

[12] A. Nemra and N. Aouf, "Robust INS/GPS sensor fusion for UAV localization using SDRE nonlinear filtering," IEEE Sensors J., vol. 10, no. 4, pp. 789–798, Apr. 2010.

[13] Y. Liu, Y. Wang, X. Shen, J. Wang, and Y. Shen, "UAV-aided relative localization of terminals," IEEE Internet Things J., vol. 8, no. 16, pp. 12999–13013, Aug. 2021.

[14] J. Yang, T. Zhang, X. Wu, T. Liang, and Q. Zhang, "Efficient scheduling in space-air-ground-integrated localization networks," IEEE Internet Things J., vol. 9, no. 18, pp. 17689–17704, Sep. 2022.

[15] Q. Wu et al., “A comprehensive overview on 5G-and-beyond networks with UAVs: From communications to sensing and intelligence," IEEE J. Sel. Areas Commun., vol. 39, no. 10, pp. 2912–2945, Oct. 2021.

[16] Y. Zeng and R. Zhang, “Energy-efficient UAV communication with trajectory optimization," IEEE Trans. Wireless Commun., vol. 16, no. 6, pp. 3747–3760, Jun. 2017.

[17] A. M. Girgis, J. Park, M. Bennis, and M. Debbah, "Predictive control and communication co-design via two-way Gaussian process regression and AoI-aware scheduling," IEEE Trans. Commun., vol. 69, no. 10, pp. 7077–7093, Oct. 2021.

[18] H. Huang, S. Guo, W. Liang, K. Wang, and A. Y. Zomaya, "Green data-collection from geo-distributed IoT networks through low-Earthorbit satellites," IEEE Trans. Green Commun. Netw., vol. 3, no. 3, pp. 806–816, Sep. 2019.

[19] Z. Wei et al., “UAV-assisted data collection for Internet of Things: A survey," IEEE Internet Things J., vol. 9, no. 17, pp. 15460–15483, Sep. 2022.

[20] C. Han et al., “Satellite-assisted UAV trajectory control in hostile jamming environments," IEEE Trans. Veh. Technol., vol. 71, no. 4, pp. 3760–3775, Apr. 2022.

[21] Y. Wang et al., “Joint resource allocation and UAV trajectory optimization for space-air-ground Internet of Remote Things networks," IEEE Syst. J., vol. 15, no. 4, pp. 4745–4755, Dec. 2021.

[22] P. Wei, W. Feng, Y. Chen, N. Ge, W. Xiang, and S. Mao, "Taskoriented satellite-UAV networks with mobile-edge computing," IEEE Open J. Commun. Soc., vol. 5, pp. 202–220, 2024.

[23] J. Liu et al., “Joint UAV 3D trajectory design and resource scheduling for space-air-ground integrated power IoRT: A deep reinforcement learning approach," IEEE Trans. Netw. Sci. Eng., vol. 11, no. 3, pp. 2632–2646, May 2024.

[24] C. Lei et al., “Satellite-UAV networks for 6G control: A sensingcommunication-computing-control closed loop perspective," IEEE Netw., vol. 39, no. 4, pp. 62–69, Jul. 2025.

[25] T. Liang, T. Zhang, B. Cao, and Q. Zhang, "Sensing, communication, and control co-design for energy-efficient UAV-aided data collection," IEEE Wireless Commun. Lett., vol. 13, no. 10, pp. 2852–2856, Oct. 2024.

[26] P. Wei, W. Feng, Y. Chen, N. Ge, and W. Xiang, "Robot-oriented 6G satellite-UAV networks: Requirements, paradigm shifts, and case studies," China Commun., vol. 21, no. 2, pp. 74–84, Feb. 2024.

[27] Y. Zhou et al., “Integrated sensing, communication, and control driven multi-AGV closed-loop control," IEEE Trans. Veh. Technol., vol. 74, no. 7, pp. 1–16, Jul. 2025.

[28] M. Eisen, M. M. Rashid, K. Gatsis, D. Cavalcanti, N. Himayat, and A. Ribeiro, “Control aware radio resource allocation in low latency wireless control systems," IEEE Internet Things J., vol. 6, no. 5, pp. 7878–7890, Oct. 2019.

[29] K. Gatsis, A. Ribeiro, and G. J. Pappas, "State-based communication design for wireless control systems," in Proc. IEEE 55th Conf. Decis. Control (CDC), Dec. 2016, pp. 129–134.

[30] H. Jin et al., “OTFS-assisted wireless control in UAV networks with finite blocklength transmission," in Proc. IEEE Wireless Commun. Netw. Conf. (WCNC), Mar. 2025, pp. 01–06.

[31] K. Gatsis, M. Pajic, A. Ribeiro, and G. J. Pappas, "Opportunistic control over shared wireless channels," IEEE Trans. Autom. Control, vol. 60, no. 12, pp. 3140–3155, Dec. 2015.

[32] S. Cai and V. K. N. Lau, "Zero MAC latency sensor networking for cyber-physical systems," IEEE Trans. Signal Process., vol. 66, no. 14, pp. 3814–3823, Jul. 2018.

[33] Y. Wu, Q. Yang, H. Li, and K. S. Kwak, “"Optimal control-aware transmission for mission-critical M2M communications under bandwidth cost constraints," IEEE Trans. Commun., vol. 68, no. 9, pp. 5924–5937, Sep. 2020.

[34] V. Kostina and B. Hassibi, "Rate-cost tradeoffs in control," IEEE Trans. Autom. Control, vol. 64, no. 11, pp. 4525–4540, Nov. 2019.

[35] T. Nguyen, L. Y. Wang, G. Yin, H. Zhang, S. E. Li, and K. Li, "Impact of communication erasure channels on control performance of connected and automated vehicles," IEEE Trans. Veh. Technol., vol. 67, no. 1, pp. 29–43, Jan. 2018.

[36] B. Chang, L. Zhang, L. Li, G. Zhao, and Z. Chen, "Optimizing resource allocation in URLLC for real-time wireless control systems," IEEE Trans. Veh. Technol., vol. 68, no. 9, pp. 8916–8927, Sep. 2019.

[37] X. Wang, C. Chen, J. He, S. Zhu, and X. Guan, "“AoI-aware control and communication co-design for industrial IoT systems,"IEEE Internet Things J., vol. 8, no. 10, pp. 8464–8473, May 2021.

[38] S. Han, L. Jin, X. Xu, X. Tao, and P. Zhang, "R3C: Reliability and control cost co-aware in RIS-assisted wireless control systems for IIoT," IEEE Internet Things J., vol. 11, no. 8, pp. 13692–13707, Apr. 2024.

[39] Y. Ping, T. Liang, H. Ding, and T. Zhang, "Communication and control co-design for distributed UAV formation," in Proc. GLOBECOM - IEEE Global Commun. Conf., Dec. 2024, pp. 5006–5011.

[40] B. Chang, W. Tang, X. Yan, X. Tong, and Z. Chen, "Integrated scheduling of sensing, communication, and control for mmWave/THz communications in cellular connected UAV networks," IEEE J. Sel. Areas Commun., vol. 40, no. 7, pp. 2103–2113, Jul. 2022.

[41] M. Zhang, S. Wu, J. Jiao, N. Zhang, and Q. Zhang, "Energy- and costefficient transmission strategy for UAV trajectory tracking control: A deep reinforcement learning approach," IEEE Internet Things J., vol. 10, no. 10, pp. 8958–8970, May 2023.

[42] T. Liang, T. Zhang, J. Yang, D. Feng, and Q. Zhang, "UAVaided positioning systems for ground devices: Fundamental limits and algorithms," IEEE Internet Things J., vol. 9, no. 15, pp. 13470–13485, Aug. 2022.

[43] J. Wang, C. Jiang, Z. Wei, C. Pan, H. Zhang, and Y. Ren, "Joint UAV hovering altitude and power control for space-air-ground IoT networks," IEEE Internet Things J., vol. 6, no. 2, pp. 1741–1753, Apr. 2019.

[44] A. Al-Hourani, S. Kandeepan, and S. Lardner, "Optimal LAP altitude for maximum coverage," IEEE Wireless Commun. Lett., vol. 3, no. 6, pp. 569–572, Dec. 2014.

[45] M. Ilchenko, T. Narytnik, V. Prisyazhny, S. Kapshtyk, and S. Matvienko, “The solution of the problem of the delay determination in the information transmission and processing in the LEO satellite Internet of Things system," in Proc. IEEE Int. Sci.-Practical Conf. Problems Infocommunications, Sci. Technol. (PIC ST), Oct. 2019, pp. 419–425.

[46] T. Liang et al., “Age of information based scheduling for UAV aided localization and communication," IEEE Trans. Wireless Commun., vol. 23, no. 5, pp. 4610–4626, May 2024.

[47] S. Zhang, H. Zhang, B. Di, and L. Song, "Joint trajectory and power optimization for UAV sensing over cellular networks," IEEE Commun. Lett., vol. 22, no. 11, pp. 2382–2385, Nov. 2018.

![](images/1f525511bf249cc90fb8c066e0004e008bc2629da0aecaabaa9c5bbf4d9f9473.jpg)

Tianhao Liang (Member, IEEE) received the Ph.D. degree in information and communication engineering from Harbin Institute of Technology (Shenzhen), Shenzhen, China, in 2024.

From March 2023 to July 2023, he was a Visiting Student with the Department of Electronic Engineering and Beijing National Research Center for Information Science and Technology, Tsinghua University, Beijing, China. He is currently an Associate Research Fellow with Harbin Institute of Technology (Shenzhen). He is also a Visiting Scholar with the

Information System Technology and Design, Singapore University of Technology and Design, Singapore. His main research interests include low-altitude networks, integration of localization and communications, and multi-UAV control.

Dr. Liang was the Co-Chair of the IEEE VTC-2025 Fall Workshop. He was a recipient of Shenzhen Excellent Science and Technology Academic Paper. As a Team Leader, he received the Honorary Mention in the 2022 IEEE ComSoc Student Competition. He serves as a TPC Member for several conferences, such as IEEE Globecom, IEEE ICC, and IEEE WCNC. He is also a reviewer of several journals, such as IEEE TRANSACTIONS ON WIRELESS COMMUNICATIONS, IEEE TRANSACTIONS ON WIRELESS COM-MUNICATIONS, IEEE TRANSACTIONS ON INTELLIGENT TRANSPORTATION SYSTEMS, and IEEE WIRELESS COMMUNICATIONS LETTERS.

![](images/69bf1994b24773043b8f374235ab57288706be3bcde0ab6920a6093ac8107e89.jpg)

Huahao Ding received the B.S. degree in communication engineering from Harbin Institute of Technology (Shenzhen), Shenzhen, China, in 2023, where he is currently pursuing the M.S. degree in information and communication engineering with the School of Information Science and Technology.

His research interests include UAV remote control, reinforcement learning, and embodied intelligence.

![](images/ca1c7f12b636f52d1a27b6d462baa07ebb8d43e40d69bb726625b247678dfdd9.jpg)

Yuqi Ping received the B.S. degree in communication engineering from Harbin Institute of Technology, Weihai, China, in 2023. He is currently pursuing the Ph.D. degree in information and communication engineering with the School of Information Science and Technology, Harbin Institute of Technology (Shenzhen), Shenzhen, China.

His main research interests include UAV swarm control, low-altitude wireless networks, and embodied AI with UAVs.

![](images/1ea7cba4c41ebfb71a7b0e4f40d24ff55fdcc60d1089b58fb6d1f3a420722a26.jpg)

Tingting Zhang (Member, IEEE) received the B.S. (Hons.), M.S., and Ph.D. degrees in electronic engineering from Harbin Institute of Technology (HIT), Harbin, China, in 2003, 2005, and 2009, respectively.

From 2009 to 2012, he was a Post-Doctoral Research Fellow with the Communication Engineering Research Center, Shenzhen Graduate School HIT. From 2012 to 2014, he was a Visiting Scholar with the Department of Electronic Engineering, University of Southern California, Los Angeles, CA,

USA. He is currently a Professor with Harbin Institute of Technology (Shenzhen), Shenzhen, China. He is also a Professor with Peng Cheng Laboratory, Shenzhen. His main research interests include wireless localization, integration of sensing and communication, and autonomous vehicle navigation and control.

Dr. Zhang serves as an Organizer and a TPC Member for several international conferences, such as ICC, GLOBECOM, ICCC, and VTC. He received the Outstanding Postdoctoral Award of HIT, Shenzhen Graduate School in 2011, and also received Shenzhen High-Level Talent Program award in 2012. He serves as an Associate Editor for Frontiers in Communications and Networks, a Guest Editor for IEEE Communications Magazine and EURASIP Journal of Wireless Communications and Networks.

![](images/7f7dd0cd7fb5ea623cd252ce32129c5642aa7d86b9a694fee2c42b7aa055f380.jpg)

Longyu Zhou (Member, IEEE) received the integrated M.D. and Ph.D. degree from the School of Information and Communication Engineering from University of Electronic Science and Technology of China (UESTC), Chengdu, China, in 2023.

He was a Visiting Student with the Embedded Systems (ES) Group, Delft University of Technology (TU Delft), Delft, The Netherlands. He is currently a Research Manager (PI) with China Telecom Singapore Innovation Research Institute, Singapore, and a Project Coordinator at Singapore University of

Technology and Design, Singapore. His research interests include Internet of Things, AI-RAN, and digital twins.

Dr. Zhou was a recipient of the Best Paper Awards at multiple international conferences, such as 20th IEEE ICCT and IEEE IWCMC. He also received the Young Scientist Award at 10th IEEE ICCCS. He serves/has served as a TPC member for several conferences, such as the IEEE Global Communications Conference (Globecom) and the IEEE International Conference on Communications (ICC). He also serves as a reviewer for several Journals and conferences, such as IEEE TRANSACTIONS ON MOBILE COMPUTING and IEEE JOURNAL ON SELECTED AREAS IN COMMUNICATIONS.

![](images/382c7f03c44981570d858acbf57e75ac3e052b6e5ad37f9df3bad18e8554305a.jpg)

Qinyu Zhang (Senior Member, IEEE) received the bachelor's degree in communication engineering from Harbin Institute of Technology (HIT), Shenzhen, China, in 1994, and the Ph.D. degree in biomedical and electrical engineering from the University of Tokushima, Tokushima, Japan, in 2003.

From 1999 to 2003, he was an Assistant Professor at the University of Tokushima. From 2003 to 2005, he was an Associate Professor at HIT Shenzhen Graduate School, Shenzhen, and was the Founding Director of the Communication Engineering

Research Center, School of Electronic and Information Engineering (EIE), HIT. Since 2005, he has been a Full Professor and serves as the Dean of the EIE School. His research interests include aerospace communications and networks, wireless communications and networks, cognitive radios, signal processing, and biomedical engineering.

Dr. Zhang is on the Editorial-Board of some academic journals, such as Journal on Communications, KSII Transactions on Internet and Information Systems, and Science China: Information Sciences. He was the TPC Co-Chair of IEEE/CIC ICCC–15, the Symposium Co-Chair of IEEE VTC–16 Spring, the Associate Chair for Finance of ICMMT-12, and the Symposium Co-Chair of CHINACOM–11. He has been a TPC member of INFOCOM, ICC, GLOBECOM, WCNC, and other flagship conferences in communications. He was the Founding Chair of the IEEE Communications Society Shenzhen Chapter. He has been awarded the National Science Fund for Distinguished Young Scholars, the Young and Middle-Aged Leading Scientist of China, and Chinese New Century Excellent Talents in University. He obtained three scientific and technological awards from governments.

![](images/2ff288aa7522eac50af39c46abc7162de1540ce9c6b21f7a1f27e21a406e4758.jpg)

Tony Q. S. Quek (Fellow, IEEE) received the B.E. and M.E. degrees in electrical and electronics engineering from Tokyo Institute of Technology, Tokyo, Japan, in 1998 and 2000, respectively, and the Ph.D. degree in electrical engineering and computer science from Massachusetts Institute of Technology, Cambridge, MA, USA, in 2008.

He is currently an Associate Provost (AI and Digital Innovation) and the Cheng Tsang Man Chair Professor with Singapore University of Technology and Design (SUTD), Singapore. He is also the

Director of the Future Communications Research and Development Program, and a ST Engineering Distinguished Professor. He is a Co-Founder of Silence Laboratories, Singapore, and NeuroRAN, Singapore. His current research topics include wireless communications and networking, network intelligence, nonterrestrial networks, open radio access networks, AI-RAN, and 6G.

Dr. Quek was honored with the 2008 Philip Yeo Prize for Outstanding Achievement in Research, the 2012 IEEE William R. Bennett Prize, the 2015 SUTD Outstanding Education Awards-Excellence in Research, the 2016 IEEE Signal Processing Society Young Author Best Paper Award, the 2017 CTTC Early Achievement Award, the 2017 IEEE ComSoc AP Outstanding Paper Award, the 2020 IEEE Communications Society Young Author Best Paper Award, the 2020 IEEE Stephen O. Rice Prize, the 2020 Nokia Visiting Professor, the 2022 IEEE Signal Processing Society Best Paper Award, the 2024 IIT Bombay International Award For Excellence in Research in Engineering and Technology, the IEEE Communications Society WTC Recognition Award 2024, and the Public Administration Medal (Bronze). He is a WWRF Fellow, an AIAA Fellow, and a Fellow of the Academy of Engineering Singapore.
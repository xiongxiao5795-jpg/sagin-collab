# Packet Collision Probability of Direct-to-Satellite IoT Systems

Enrico Testi , Member, IEEE, and Enrico Paolini , Senior Member, IEEE

Abstract—We investigate the packet collision probability among uncoordinated devices, in the uplink of Direct-to-Satellite Internet of Things (DtS-IoT). Both the satellite spot shape and its motion along its orbital path are considered in the analysis. We analyze the probability of no uplink collision under two DtS-IoT settings: 1) unconfirmed ALOHA over a single channel, e.g., long-range wide-area network (LoRaWAN) class A with long-range chirp spread spectrum (LoRa-CSS) modulation and 2) unconfirmed ALOHA with frequency-hopping compliant with LoRaWAN class A with long-range frequency-hopping spread spectrum (LR-FHSS). A closed-form solution is derived for the former, while an upper bound is found for the latter. The analytical results are validated by comparison with the outcomes of extensive simulations, showing that the obtained closed-form expressions accurately predict the probability of no collision. Moreover, the upper bound for the frequency-hopping case is proven to be tighter when there are less than 35 hopping channels. Finally, we provide a concise performance comparison between LoRa-CSS and LR-FHSS in DtS-IoT, showing that LR-FHSS significantly increases the number of devices that can simultaneously transmit during a satellite pass, thereby enhancing uplink capacity.

Index Terms—Direct-to-Satellite Internet of Things (DtS-IoT), frequency-hopping spread spectrum, Internet of Remote Things, low-Earth orbit (LEO) satellite, machine-to-machine communications.

## I. INTRODUCTION

ECENTLY, Internet of Things (IoT) services based considerable interest from private companies, international standardization bodies, and the research community [2], [3], [4], [5], [6], [7]. Although terrestrial IoT is already playing a pivotal role in the evolution of next-generation wireless networks, there still are many use cases that require a more global, scalable, adaptable, and robust solution [8]. These use cases encompass monitoring of remote areas, connecting unserved or remote regions, and facilitating intelligent global transport management. A possible solution to address these needs lies in the “Internet of space things,” i.e., a network of cyber–physical systems that will enable global connectivity by exploiting satellite constellations [9], [10]. The Third Generation Partnership Project (3GPP) promotes its Narrowband IoT (NB-IoT)-based standard for nonterrestrial networks (NTNs), while numerous corporates, e.g., Lacuna Space and EchoStar Mobile, are sponsoring the use of lowpower wide-area networks (LPWANs) based on proprietary technologies (e.g., Semtech ones) for Direct-to-Satellite IoT (DtS-IoT) communications [11], [12], [13], [14].

A new communication scheme, long-range frequencyhopping spread spectrum (LR-FHSS), specifically designed for long distance and low data rate uplink communications, has recently been introduced [15], [16]. In essence, LR-FHSS exploits fast frequency hopping to maintain a radio link budget equivalent to that of long-range chirp spread spectrum (LoRa-CSS) while concurrently enhancing network capacity, which makes it a serious candidate for satellite communications. Concurrently, the well-established LoRa-CSS modulation has been updated with new operating frequencies, channel bandwidths, spreading factors (SFs), and data rates, available within the Long Range Wide Area Network (LoRaWAN) specifications.

Therefore, while LR-FHSS has been specifically tailored by Semtech for satellite use cases, the newly released LoRaWAN configurations may potentially unlock new services and use cases for the well-established LoRa-CSS modulation. In light of the above-reviewed recent updates, it is not yet fully clear which technology is the most suitable for DtS-IoTcommunications. Indeed, all the aforementioned protocols have different characteristics in terms of channel access strategy and receiver sensitivity, both playing a crucial role in link availability and quality of service. In IoT systems based on LEO satellites, the end devices (EDs) on ground wait for the satellite to be reachable and then send their uplink data without coordinating with each other. As such, each ED performs a random channel access during the satellite visibility time, experiencing a collision probability that depends on the number of neighboring EDs, the adopted uncoordinated access protocol, and its connection time. In addition, LPWANs are designed to operate with low transmission powers, which makes the link budget, and thus the receiver sensitivity, a critical issue for satellite communications with such technologies. This article introduces a robust and pragmatic framework for the performance analysis of DtS-IoT systems. The outcomes of this study hold valuable implications for practical applications, offering support to DtS-IoT system dimensioning.

## A. Prior Work

Since Abramson’s seminal work [17], random access (namely, ALOHA and its evolution, such as, e.g., slotted, framed, spread spectrum, diversity, and collision resolution ALOHA [18], [19], [20], [21]), has always been a vibrant research topic in several application domains, including radio frequency identification (RFID) [22], IoT [23], and satellite communications [4]. In the last years, a large volume of research has been conducted to study and assess the performance of the most prominent satellite IoT technologies, mostly random access based.

In [13], various medium access protocols for satellite communications are compared in terms of throughput and energy efficiency, focusing on IoT applications and the use of CubeSats. In [24] and [25], stochastic geometry tools are employed to measure the potential benefits drones may offer in bolstering connectivity within IoT networks. Building upon these works, in [26] and [27], a stochastic geometry framework is proposed to study the connectivity between IoT devices and a constellation of LEO satellites, encompassing both direct communication and communication relayed by a terrestrial gateway. One of the most interesting outcomes of this study is that direct-to-satellite (DtS) communications result in higher coverage probability but a lower average IoT battery lifetime compared to indirect communication.

In [6], several laboratory and outdoor experiments are presented to evaluate the resilience of LoRa-CSS modulation to Doppler shifts and Doppler rates typical of LEO satellites, emphasizing its robustness for altitudes exceeding 550 km. Sparse satellite constellations for DtS-IoT are investigated in [28], where the authors show how a tradeoff between in-orbit infrastructure and latency can be achieved. A LoRa-CSS-based LEO satellite IoT scheme is proposed in [29], where a closed-form expression for the connection probability, depending on the received signal strength indicator is also derived.

Different LoRa-CSS and LR-FHSS access schemes for DtS communications are compared in [6], where a theoretical mixed integer linear programming (MILP) model that provides an upper bound on network performance is proposed. A LEO satellite IoT scheme is proposed in [29] to study the uplink performance of LoRa-CSS. Furthermore, a closedform expression for the LoRa-CSS connection probability, depending on the received signal strength indicator under Rician fading, is derived. The authors consider a fixed satellite spot position and study the network interference assuming a Poisson-distributed number of transmitting users inside the spot.

In [30], an analytical approach is presented to derive the outage probability of an LR-FHSS satellite-based IoT network taking into account noise, channel fading impairments, and capture effect. Moreover, in [31], the packet delivery mechanisms of LR-FHSS for ground-to-LEO satellite communications are studied, developing analytical and simulation models. Works [30] and [31] assume that the interarrival times for successive packets follow an exponential distribution, and that the LR-FHSS packet fragments collision events are independent. The presented results highlight the feasibility of large-scale LR-FHSS networks and certain tradeoffs associated with the two novel data rate schemes available for the European regions. Furthermore, the investigation in [31] reveals that the primary cause of packet loss in an LR-FHSS communication link is represented by the loss of all the transmitted header replicas.

![](images/9679842fe6f392db216a80004f502aae1913b7ebeb934ac4a72114afc85250cd.jpg)  
Fig. 1. Satellite IoT scenario in which a set of active devices deployed in remote areas perform DtS uplink transmissions.

## B. Contribution

To the best of the authors’ knowledge, so far the probability of packet collision (i.e., mutual interference) among the nodes of a DtS-IoT network adopting random access, considering the satellite motion and its effect on the statistic of the packet arrivals, has not been investigated. For example, most of the above-mentioned works assume by default that packet arrivals at the satellite follow a time Poisson process of some rate ρ [packets/s] regardless of the geometrical configuration of the coverage area (which we refer to as “satellite spot”), its motion at a certain velocity, the distribution of nodes on ground, and the limited contact time between the nodes and the satellite. However, in the scenario under analysis, each device contends to deliver its packet within its short contact time, typically spanning a few tens of seconds. Moreover, the contention windows of devices located in the same geographic area, thus potentially interfering with each other, may be misaligned and have different sizes depending on their positions with respect to the spot trajectory. Therefore, in this article, we first formulate a contention-based problem that captures the above-mentioned features of a DtS-IoT system based on random access; then, we derive the analytical expression of the probability of no uplink collision for unconfirmed ALOHA over a single channel (representing, e.g., LoRaWAN class A with LoRa-CSS modulation) and an upper bound on the same probability for unconfirmed ALOHA with frequency-hopping compliant with LR-FHSS. In the process we show that, if users on ground are distributed according to a Poisson point process (PPP), the steady-state packet arrival process is indeed Poisson, and we obtain the explicit expression of the rate ρ as a function of the system parameters. The obtained closed-form solutions can be used to estimate the maximum number of IoT devices that can be served during the satellite pass ensuring a desired probability of no uplink collision.

The main contributions are summarized as follows.

1) Considering a DtS-IoT system, we derive the analytical expression of the probability of no uplink collision for unconfirmed ALOHA over a single channel and an upper bound on the same probability for unconfirmed ALOHA with frequency-hopping compliant with LR-FHSS. The expressions reveal the explicit dependence on system parameters as the satellite velocity, the spot size, the node density on ground, and the packet time-on-air.

2) We obtain the upper bound in the LR-FHSS case removing the assumptions that packet fragment collision events are independent.

3) We reveal that the obtained expressions are independent of the satellite spot shape, provided that it belongs to a specific set of shapes with certain properties.

4) We validate the analytical models through a comparison with the results obtained by Monte Carlo simulations. The upper bound reveals to be tight under certain conditions.

This article is organized as follows. Section II introduces the scenario and system model. Sections III and IV present the analysis for unconfirmed ALOHA over a single channel and with LR-FHSS, respectively. Considerations on the per-user packet decoding error probability are exposed in Section V. Numerical results are presented in Section VI. Conclusions are drawn in Section VII. This article was presented in part at the 2024 IEEE International Symposium on Personal, Indoor and Mobile Radio Communications [1].

Notation: Boldface and plain lower case letters denote vectors and scalars, respectively. The modulus of vector a is denoted by |a|. The interval between reals a and b, endpoints included, is indicated as [a, b]. The operations A ∪ B and A ∩ B denote the union and the intersection of the events A and B, respectively. The uniform distribution in the interval [a, b] is denoted by (a, b). We let · be the ceiling operator. Hereafter, “success” refers to the event of no uplink collision. The specific definition of a success event, in each of the two analyzed DtS-IoT settings, is addressed at the beginning of Sections III and IV, respectively.

## II. SYSTEM MODEL

We consider the uplink of a nonterrestrial IoT system in which devices on ground, hereafter also referred to as “users” or “nodes,” contend to transmit packets to a LEO satellite during its pass. The reference scenario is illustrated in Fig. 1. The satellite moves, parallel to the ground, with a constant velocity v such that $\nu ~ = ~ \left| \nu \right|$ . At every pass, each active node attempts transmission of one packet. We assume that all packets have the same transmission/reception time T, also referred to as the packet “time-on-air.” By Time of Arrival (ToA) of a packet we mean the start time of packet reception at the satellite; this equals the packet transmission start time plus the propagation time. We assume the existence of a downlink channel through which the satellite periodically broadcasts its updated orbital data to the nodes. This way, each node is aware of the start and end of the pass and can adjust the start time of its transmission to enforce a desired ToA of its packet at the satellite.

Definition 1 (Valid ToA Range): The valid ToA range of a packet is the interval of ToA values such that the packet is entirely received within the satellite pass, so that the onboard satellite receiver is potentially able to demodulate and decode it. The size of the valid ToA range equals the node-satellite contact time minus the packet transmission time.

The access protocol falls into the class of unconfirmed ALOHA protocols, i.e., unslotted ALOHA without acknowledgment messages, and works as follows. During the pass, the generic node sets the ToA of its packet by drawing a random variable uniformly distributed in the valid ToA range and starts its transmission accordingly. As such, transmissions from different nodes in the same area are asynchronous. The access protocol is uncoordinated, meaning that users act independently of each other with no coordination.

Since the shape of the satellite spot on Earth depends on the type and the number of onboard antennas, we identify a set of spot shapes for which the developed analysis is valid. We refer to it as the set of target spot shapes. Throughout this article, we neglect the Earth curvature, modeling the ground as a plane, and we assume that the satellite spot shape does not change over time.

Definition 2 (Target Spot Shape): A satellite spot shape is called a target one when: 1) it is convex and 2) it exhibits line symmetry about a line $\ell _ { 1 }$ and about a second line $\ell _ { 2 }$ orthogonal to $\ell _ { 1 }$

Examples of target spot shapes (regardless of their practical feasibility) are the square, the circle, and the ellipse. The analysis is carried out considering a single satellite pass and using a Cartesian coordinate system such that the symmetry line $\ell _ { 2 }$ coincides with the y-axis and the satellite velocity v is parallel to $\ell _ { 2 } .$ . Without loss of generality, we assume that time t = 0 corresponds to the time at which the symmetry line $\ell _ { 1 }$ overlaps with the x-axis. Letting $S ( t ) \subset \mathbb { R } ^ { 2 }$ be the satellite spot at time t and ∂ (t) be its boundary,<sup>1</sup> the above choice allows us to define the time-independent parameter

$$
L = \max \{x: (x, y) \in \partial \mathcal {S} (t) \}.\tag{1}
$$

The analysis is performed considering a reference node for which a valid ToA range exists. Without loss of generality, the reference node is in position (a, 0), for some a such that $- L < a < L$ . We denote by $\mathcal { R } \in \mathbb { R } ^ { 2 }$ the region, with boundary ∂ and area $A _ { \mathcal { R } }$ , that is swept by the satellite spot during the contact time with the reference node. An example is illustrated in Fig. 2. Note that another device can potentially interfere the reference one only if its spatial position belongs to region . The potential interferers of the reference node are assumed to be scattered in the x–y plane according to a PPP with spatial density λ, such that their number N in a measurable region is a Poisson distributed random variable.

![](images/cb99e711449aec555dbf437c0f7939f457bc56a6b2c301a284462ab8f4cf4db3.jpg)  
Fig. 2. Illustration of the region  defined by the translation of the satellite spot along the positive y-axis direction for a generic target spot shape. At time $t = 0 ,$ the center of the spot corresponds to the origin.

If a node is in position $( x , y )$ then, with the above choice of the $t = 0$ time, the valid ToA range of its packet is the interval

$$
W _ {\mathrm{ToA}} (x, y, T) = \left[ \frac {y - g (x)}{v}, \frac {y + g (x)}{v} - T \right]\tag{2}
$$

where $g ( x ) > 0$ is an invertible function of the node abscissa and depends on the spot shape. An example for the circular spot shape is $g ( x ) = \hat { \sqrt { L ^ { 2 } - x ^ { 2 } } }$ . In order for the contact time of a node to be sufficient for the transmission of one packet, we must have $2 g ( x ) / \nu - T \geq T$ , a condition that is verified if and only if

$$
g (x) \geq v T.\tag{3}
$$

Thus, from (3), the range of the abscissa of the reference node is reduced to $- a _ { \mathrm { m a x } } \le a \le a _ { \mathrm { m a x } }$ where $a _ { \mathrm { m a x } } = | g ^ { - 1 } ( \nu T ) |$ |. We also define $h ( x ) \ > \ 0$ as the positive ordinate such that $( x , h ( x ) ) \in \partial \mathcal { R }$ , noting that $h ( x ) = g ( 0 ) + g ( x )$ . An example for the circular spot shape is $h ( x ) = L + \sqrt { L ^ { 2 } - x ^ { 2 } }$

## III. PROBABILITY OF NO UPLINK COLLISION OVER SINGLE-FREQUENCY CHANNEL

In this section, we assume that, during the satellite pass, active nodes transmit their packets asynchronously over the same frequency channel through the unconfirmed ALOHA protocol introduced in Section II. Although the main result, expressed by Theorem 1 below, is valid regardless of the specific modulation, numerical results in Section VI will target LoRaWAN class A with LoRa-CSS modulation. We denote by S the event of no uplink collision, i.e., the event that no portion of the packet transmitted by the reference user is affected by interference, and we develop an analytical expression of the probability P(S). The obtained closed-form expression is valid for any spot shape belonging to the target spot shape set.

Theorem 1: Let the satellite spot shape be a target one and, during the satellite pass, each node on ground transmit one uplink packet over a single-frequency asynchronous channel. Then, the probability that no portion of the packet transmitted by the generic node is interfered, $P ( \mathsf { S } )$ , is given by

$$
P (\mathsf {S}) = e ^ {- 4 L T v \lambda}.\tag{4}
$$

Proof: Let N be the number of potential interferers of the reference user in the region and $\tau _ { \mathrm { r e f } }$ be the ToA of the reference packet. Recalling that the area of is $A _ { \mathcal { R } }$ , the probability $P ( \mathsf { S } )$ can be developed as

$$
\begin{array}{l} P (\mathsf {S}) = \sum_ {n = 0} ^ {\infty} P (N = n) P (\mathsf {S} | n) \\ = \sum_ {n = 0} ^ {\infty} \frac {(A _ {\mathcal {R}} \lambda) ^ {n}}{n !} e ^ {- A _ {\mathcal {R}} \lambda} P (\mathsf {S} | n) \\ \stackrel {{(\mathrm{a})}} {{=}} \frac {e ^ {- A _ {\mathcal {R}} \lambda}}{2 g (a) / v - T} \\ \cdot \sum_ {n = 0} ^ {\infty} \frac {(A _ {\mathcal {R}} \lambda) ^ {n}}{n !} \int_ {- g (a) / v} ^ {g (a) / v - T} P (\mathsf {S} | n, \tau_ {\mathrm{ref}})   \mathrm{d} \tau_ {\mathrm{ref}} \end{array}\tag{5}
$$

where (a) is due to $\tau _ { \mathrm { r e f } }$ being uniformly distributed in $W _ { \mathrm { T o A } } ( a , 0 , T )$ . This latter interval is given by (2) with $x =$ a and $y \ : = \ : 0$ . Next, given that in there are n potential interferers of the reference node, we have $\mathbf { S } = \mathbf { S } _ { 1 } \cap \ldots \cap \mathbf { S } _ { n }$ where $\mathsf { S } _ { i }$ is the event that the packet of the reference node is not interfered by the one of node i. Since any two events $\mathsf { S } _ { i }$ and $\mathsf { S } _ { j } , \boldsymbol { i } \ne j ,$ are independent and $P ( \mathbb { S } _ { i } | n , \tau _ { \mathrm { r e f } } ) = P ( \mathbb { S } _ { j } | n$ , τ<sub>ref</sub>) we can recast (5) as

$$
\begin{array}{l} P (\mathsf {S}) = \frac {e ^ {- A _ {\mathcal {R}} \lambda}}{2 g (a) / v - T} \\ \cdot \sum_ {n = 0} ^ {\infty} \frac {(A _ {\mathcal {R}} \lambda) ^ {n}}{n !} \int_ {- g (a) / v} ^ {g (a) / v - T} \left[ P \big (\mathsf {S} _ {1} | n, \tau_ {\mathrm{ref}} \big) \right] ^ {n} \text {d} \tau_ {\mathrm{ref}}. \end{array}\tag{7}
$$

Let ${ \sf C } _ { 1 } = \bar { \sf S } _ { 1 }$ be the event that the packet transmitted by node 1 has a time overlap with that of the reference node.

Recall that the potential interferers’ spatial positions follow a PPP so that, given that there are n of them in , the position of each of them is uniformly distributed in . Then, for any target spot shape (Definition 2), we can write

$$
\begin{array}{l} P \big (\mathsf {C} _ {1} | n, \tau_ {\text {ref}} \big) = \int_ {\mathbb {R} ^ {2}} P \big (\mathsf {C} _ {1} | n, \tau_ {\text {ref}}, x, y \big) f _ {X, Y} (x, y)   \mathrm{d} x \mathrm{d} y \\ = \frac {1}{A _ {\mathcal {R}}} \int_ {\mathcal {R}} P \big (\mathsf {C} _ {1} | n, \tau_ {\text {ref}}, x, y \big)   \mathrm{d} x \mathrm{d} y \\ = \frac {1}{A _ {\mathcal {R}}} \int_ {\mathcal {R}} P \big (\mathsf {C} _ {1} | \tau_ {\text {ref}}, x, y \big)   \mathrm{d} x \mathrm{d} y \end{array}\tag{8}
$$

where $f _ { X , Y } ( x , y )$ is the probability density function (PDF) of the position of node 1; given that there are n potential interferers, it is equal to $1 / A _ { \mathcal { R } }$ for all $( x , y ) \in \mathcal { R }$ and is null elsewhere. Note that conditioning on n can be omitted after specifying f<sub>X,Y</sub>(x, y).

Next, let us partition the interval [−L, L] on the x-axis into $2 L / \Delta x$ smaller intervals, each of size x. Let $x _ { i }$ be the center of the ith such interval and $\mathcal { R } _ { i }$ be the rectangular region $[ ( i - 1 ) \Delta x , i \Delta x ] ~ \times [ - h ( x _ { i } ) , h ( x _ { i } ) ]$ . This is depicted in Fig. 3. Then, we can write

![](images/166112a1486889a214d1009b275d32b0056597e830e3863f498c645d84614f4c.jpg)  
Fig. 3. Approximation of the region swept by the satellite (during the contact time with the reference node) as the union of rectangular regions.

$$
\begin{array}{l} P \big (\mathsf {C} _ {1} | n, \tau_ {\text { ref }} \big) = \frac {1}{A _ {\mathcal {R}}} \\ \cdot \lim _ {\Delta x \to 0} \sum_ {i = 1} ^ {2 L / \Delta x} \int_ {(i - 1) \Delta x} ^ {i \Delta x} \int_ {- h (x _ {i})} ^ {h (x _ {i})} P \big (\mathsf {C} _ {1} | \tau_ {\text { ref }}, x _ {i}, y \big)   \mathrm{d} y \mathrm{d} x. \end{array}\tag{9}
$$

The probability $P ( \mathsf { C } _ { 1 } | \tau _ { \mathrm { r e f } } , x _ { i } , y )$ can be obtained observing that it is the probability that the ToA of the interfering packet from a node in position $( x _ { i } , y )$ falls between $\tau _ { \mathrm { r e f } } - T$ and $\tau _ { \mathrm { r e f } } + T ,$ i.e., in the vulnerability time interval of the reference packet. Using the fact that the ToA of the interfering packet is uniformly distributed in $W _ { \mathrm { T o A } } ( x _ { i } , y , T )$ we obtain (6), shown at the bottom of the page. Regarded as a function of y, $P ( \mathbf { C } _ { 1 } | \tau _ { \mathrm { r e f } } , x _ { i } , y )$ has therefore a trapezoidal shape. It is immediate to verify that the area of the trapezoid is 2Tv. We then have

$$
\int_ {- h (x _ {i})} ^ {h (x _ {i})} P \big (\mathsf {C} _ {1} | \tau_ {\text { ref }}, x _ {i}, y \big)   \mathrm{d} y = 2 T v.\tag{10}
$$

Incorporating (10) into (9), we obtain

$$
\begin{array}{c} P \big (\mathsf {C} _ {1} | n, \tau_ {\mathrm{ref}} \big) = \frac {1}{A _ {\mathcal {R}}} \lim _ {\Delta x \to 0} \sum_ {i = 1} ^ {2 L / \Delta x} \int_ {(i - 1) \Delta x} ^ {i \Delta x} 2 T v   \mathrm{d} x \\ = \frac {4 L T v}{A _ {\mathcal {R}}}. \end{array}\tag{11}
$$

Using the fact that $P ( \mathsf { S } _ { 1 } | n , \tau _ { \mathrm { r e f } } ) = 1 - P ( \mathsf { C } _ { 1 } | n , \tau _ { \mathrm { r e f } } )$ and substituting into (7) yields the final expression

$$
\begin{array}{r l} & P (\mathsf {S}) = e ^ {- A _ {\mathcal {R}} \lambda} \sum_ {n = 0} ^ {\infty} \frac {1}{n !} \bigg [ A _ {\mathcal {R}} \lambda \bigg (1 - \frac {4 L T v}{A _ {\mathcal {R}}} \bigg) \bigg ] ^ {n} \\ & \quad = e ^ {- 4 L T v \lambda}. \end{array}\tag{12}
$$

The proof is completed by observing that, in (10), the whole area below the trapezoidal-shaped function (equal to 2Tv) must be taken since the integration interval $[ - h ( x _ { i } ) , h ( x _ { i } ) ]$ includes the major base of the trapezoid, that coincides with the interval $[ \tau _ { \mathrm { r e f } } \nu - g ( x _ { i } ) , ( \tau _ { \mathrm { r e f } } + T ) \nu + g ( x _ { i } ) ]$ ] from (6). This fact immediately follows from $\tau _ { \mathrm { r e f } } \ge - g ( 0 ) / \nu$ and $\tau _ { \mathrm { r e f } } \ \le \ g ( 0 ) / \nu - T$ , since $h ( x _ { i } ) = g ( 0 ) + g ( x _ { i } )$

Remark 1: In case B, orthogonal frequency channels are available and each node chooses one uniformly at random, Theorem 1 remains valid upon replacing λ with $\lambda / B$ (on invoking independent thinning of Poisson processes).

Remark 2: While the contact time of the reference node depends on $^ { a , }$ the probability $P ( \mathsf { S } )$ does not. This is because smaller or larger contact times correspond to smaller or larger areas $A \mathcal { R } .$ , decreasing or increasing the average number of potential interferers, respectively.

An alternative proof of Theorem 1 can be developed by analyzing the packet arrival process at the satellite. This alternative proof is proposed in Appendix B, where it is shown that if users on ground are distributed according to a PPP and the satellite spot does not initially contain any node, then the packet arrival process is an inhomogeneous Poisson process whose rate converges to a constant value $\rho =$ 2Lvλ [packets/s].

## IV. EXTENSION TO LR-FHSS PROTOCOL

In this section, we extend the analysis to an unconfirmed ALOHA protocol with frequency hopping that captures the essential features of LR-FHSS, a new scheme based on frequency-hopping spread spectrum and regarded as the “satellite counterpart” of LoRa-CSS. It features an intraframe frequency-hopping scheme with the goal of achieving better sensitivity, interference rejection, and uplink capacity with respect to traditional IoT modulation schemes [15], [16]. The LR-FHSS payload is preceded by a header. The header is replicated $N _ { H }$ times, where $N _ { H } ~ \in ~ \{ 2 , 3 \}$ , and each replica is sent over a specific occupied bandwidth (OBW), i.e., a different frequency subchannel. In the context of LR-FHSS we denote by $\tau _ { \mathrm { r e f } }$ the ToA of the first header replica of the reference device, referring to it simply as the reference device ToA. The header has fixed duration $T _ { H } ,$ , and at least one of its replicas needs to be correctly received to properly demodulate the payload. The payload is split into $N _ { F }$ fragments, all with the same time duration $T _ { F } ;$ each fragment is transmitted over a specific OBW. The sequence of OBWs used for the

$$
P \big (\mathbb {C} _ {1} | \tau_ {\text {ref}}, x _ {i}, y \big) = \left\{ \begin{array}{l l} 0, & \text {if} y <   \tau_ {\text {ref}} v - g (x _ {i}) \\ \frac {y + g (x _ {i}) - \tau_ {\text {ref}} v}{2 g (x _ {i}) - T v}, & \text {if} \tau_ {\text {ref}} v - g (x _ {i}) \leq y <   (\tau_ {\text {ref}} + 2 T) v - g (x _ {i}) \\ \frac {2 T v}{2 g (x _ {i}) - T v}, & \text {if} (\tau_ {\text {ref}} + 2 T) v - g (x _ {i}) \leq y <   (\tau_ {\text {ref}} - T) v + g (x _ {i}) \\ \frac {(\tau_ {\text {ref}} + T) v - y + g (x _ {i})}{2 g (x _ {i}) - T v}, & \text {if} (\tau_ {\text {ref}} - T) v + g (x _ {i}) \leq y <   (\tau_ {\text {ref}} + T) v + g (x _ {i}) \\ 0, & \text {if} y \geq (\tau_ {\text {ref}} + T) v + g (x _ {i}) \end{array} \right.\tag{6}
$$

transmission of header replicas and fragments is generated randomly. The scheme is structured in such a way that a user packet is successfully received when so are at least one copy of the header and γ payload fragments. The ideal value of $\gamma$ is $\gamma = \lceil N _ { F } \cdot { \bf C } { \bf R } \rceil$ , where CR is the code rate of the channel code protecting the payload. However, in practice, the number of fragments that must be received for a successful packet transmission has to be slightly higher.

Let B be the number of available OBW for frequency hopping, and ${ \mathsf { C } } _ { \mathrm { H } _ { j } }$ be the event that replica j of the header of the reference device is (even partially) interfered by a header replica or a payload fragment of another device. Moreover, let $\mathsf { S } _ { i \mathrm { H } }$ be the event that a header replica of the reference node is not interfered by potential interferer i, i.e., by none of its header replicas or payload fragments. We remark that any two events S<sub>iH</sub> and $\mathsf { S } _ { j \mathrm { H } } , \mathrm { \Delta } i \mathrm { \Omega } \ne j ,$ are independent and that $P ( \mathbb { S } _ { i \mathrm { H } } | n , \tau _ { \mathrm { r e f } } ) = P ( \mathbb { S } _ { j \mathrm { H } } | n , \tau _ { \mathrm { r e f } } )$ , n being the number of potential interferers.

We now analyze the probability that at least one header replica and at least γ payload fragments of the packet, transmitted by any node under LR-FHSS protocol, are not affected by interference when the satellite spot shape belongs to the target spot shape set. We denote this event by S and refer to it as “no uplink collision” event.

Theorem 2: Let the satellite spot shape be a target one and, during the satellite pass, each node on ground transmit one uplink packet adopting the LR-FHSS scheme. Let α be such that $P ( \mathsf { S } _ { i \mathrm { H } } | n , \tau _ { \mathrm { r e f } } ) \leq \alpha$ for all i. Moreover, let

$$
P \left(\bigcap_ {j = 1} ^ {N _ {H}} \mathbb {C} _ {\mathrm{H} _ {j}} | n, \tau_ {\text { ref }}\right) \geq \prod_ {j = 1} ^ {N _ {H}} P \left(\mathbb {C} _ {\mathrm{H} _ {j}} | n, \tau_ {\text { ref }}\right).\tag{14}
$$

Then, the probability of no uplink collision for the packet transmitted by the generic active node is upper bounded by (13), shown at the bottom of the page.

Remark 3: Inequality (14) represents the positive association between the interference events, i.e., $P ( \mathsf { C } _ { \mathrm { H } _ { j } } | \mathsf { C } _ { \mathrm { H } _ { j - 1 } } , \ldots , \mathsf { C } _ { \mathrm { H } _ { 1 } } ) \ \geq \ P ( \mathsf { C } _ { \mathrm { H } _ { j } } )$ for $1 ~ < ~ j ~ \le ~ N _ { H }$ . For the sake of clarity, this hypothesis means that the event of interference of header j increases the interference probability of header $j + 1$ . Intuitively, this comes from the fact that the vulnerability time windows of the two headers are partially overlapped. However, we show that this assumption holds by numerical simulations reported in Fig. 5 of Section VI.

Proof: Using the same notation adopted in Theorem 1, the expression (5) for $P ( \mathsf { S } )$ remains valid upon redefining $T$ as $T = N _ { H } T _ { H } + N _ { F } T _ { F }$ . The probability of no interference, given that there are n potential interferers and that $\tau _ { \mathrm { r e f } }$ is the reference device ToA, is expressed as

$$
P \big (\mathsf {S} | n, \tau_ {\mathrm{ref}} \big) = P (S _ {\mathrm{H}} | n, \tau_ {\mathrm{ref}}) P \big (S _ {\gamma \mathrm{F}} | n, \tau_ {\mathrm{ref}} \big)
$$

where $P ( \mathsf { S } _ { \mathrm { H } } | n , \tau _ { \mathrm { r e f } } )$ is the probability that at least one of the

(15)

$N _ { H }$ header replicas is not interfered, and $P ( \mathsf { S } _ { \gamma \mathrm { F } } | n , \tau _ { \mathrm { r e f } } )$ is the probability that at least γ payload fragments are not interfered. The probability of no interference of at least one of the $N _ { H }$ header replicas is

$$
\begin{array}{l} P \big (\mathbb {S} _ {\mathrm{H}} | n, \tau_ {\text {ref}} \big) = 1 - P \Big (\bigcap_ {j = 1} ^ {N _ {H}} \mathbb {C} _ {\mathrm{H} _ {j}} | n, \tau_ {\text {ref}} \Big) \\ \stackrel {{(\mathrm{a})}} {{\leq}} 1 - \prod_ {j = 1} ^ {N _ {H}} P \Big (\mathbb {C} _ {\mathrm{H} _ {j}} | n, \tau_ {\text {ref}} \Big) \\ = 1 - \Big (1 - P \big (\mathbb {S} _ {i \mathrm{H}} | n, \tau_ {\text {ref}} \big) ^ {n} \Big) ^ {N _ {H}} \end{array}\tag{16}
$$

where (a) follows directly from (14). We now substitute $P ( \mathsf { S } _ { i \mathrm { H } } | n , \tau _ { \mathrm { r e f } } )$ in (16) with the upper bound α, obtaining

$$
P \big (\mathbb {S} _ {\mathrm{H}} | n, \tau_ {\mathrm{ref}} \big) \leq 1 - \left(1 - \alpha^ {n}\right) ^ {N _ {H}}.\tag{17}
$$

Now, we can upper bound (15) as

$$
\begin{array}{l} P \big (\mathbb {S} | n, \tau_ {\mathrm{ref}} \big) \leq P \big (\mathbb {S} _ {\mathrm{H}} | n, \tau_ {\mathrm{ref}} \big) \\ \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \leq 1 - \left(1 - \alpha^ {n}\right) ^ {N _ {H}}. \end{array}\tag{18}
$$

We now incorporate (18) in (5) and obtain (13) for $N _ { H } = 2$ and $N _ { H } = 3$ , completing the proof.

Remark 4: Let us remark that it has been shown how, since LR-FHSS applies convolutional channel coding to the payload fragments and adopts frequency hopping, $P ( \mathsf { S } _ { \mathrm { H } } | n , \tau _ { \mathrm { r e f } } )$ is the driving factor in (15) [31].

In the next theorem, we derive a possible value of the upper bound α which can be used in (13). Let us define $\mathsf { Y } _ { j }$ as the event that the reference header is interfered by a header (i.e., $1 \le j \le N _ { H } )$ or a fragment (i.e., $N _ { H } + 1 \le j \le N _ { H } + N _ { F } )$ of the generic interferer, and $N = N _ { H } + N _ { F }$

Theorem 3: Let the satellite spot shape be a target one and, during the satellite pass, each node on ground transmit one uplink packet adopting LR-FHSS scheme. Then, we have

$$
\begin{array}{c} P \big (\mathsf {S} _ {i \mathrm{H}} | n, \tau_ {\mathrm{ref}} \big) \leq 1 - \frac {\theta S _ {1} ^ {2}}{(2 - \theta) S _ {1} + 2 S _ {2}} \\ - \frac {(1 - \theta) S _ {1} ^ {2}}{(1 - \theta) S _ {1} + 2 S _ {2}} \end{array}\tag{19}
$$

where

$$
S _ {1} = \frac {2 v L (T _ {H} (2 N _ {H} + N _ {F}) + T _ {F} N _ {F})}{A _ {\mathcal {R}} B}\tag{20}
$$

$$
S _ {2} = \frac {2 v L}{A _ {\mathcal {R}} B ^ {2}} \Big (T _ {H} (N _ {H} + 2 N _ {F} - 3) + T _ {F} (5 - 3 N _ {F}) \Big)\tag{21}
$$

$$
\theta = 2 \frac {S _ {2}}{S _ {1}} - \left\lfloor \frac {2 S _ {2}}{S _ {1}} \right\rfloor .\tag{22}
$$

$$
P (\mathsf {S}) \leq \left\{ \begin{array}{l l} e ^ {- A _ {\mathcal {R}} \lambda} \Big (- e ^ {A _ {\mathcal {R}} \lambda \alpha^ {2}} + 2 e ^ {A _ {\mathcal {R}} \lambda \alpha} \Big), & \text { if } N _ {H} = 2 \\ e ^ {- A _ {\mathcal {R}} \lambda} \Big (e ^ {A _ {\mathcal {R}} \lambda \alpha^ {3}} - 3 e ^ {A _ {\mathcal {R}} \lambda \alpha^ {2}} + 3 e ^ {A _ {\mathcal {R}} \lambda \alpha} \Big), & \text { if } N _ {H} = 3 \end{array} \right.\tag{13}
$$

Proof: Let us express $P ( \mathsf { S } _ { i \mathrm { H } } | n , \tau _ { \mathrm { r e f } } )$ as

$$
\begin{array}{l} P \big (\mathsf {S} _ {i \mathrm{H}} | n, \tau_ {\mathrm{ref}} \big) = 1 - P \bigg (\bigcup_ {j = 1} ^ {N} \Upsilon_ {j} | n, \tau_ {\mathrm{ref}} \bigg) \\ \qquad \leq 1 - \frac {\theta S _ {1} ^ {2}}{(2 - \theta) S _ {1} + 2 S _ {2}} - \frac {(1 - \theta) S _ {1} ^ {2}}{(1 - \theta) S _ {1} + 2 S _ {2}} \end{array}\tag{23}
$$

where the inequality follows from Dawson–Sankoff lower bound on the probability of union of the events [32], [33]; the lower bound exploits $S _ { 1 }$ and $S _ { 2 }$ defined as

$$
S _ {1} = \sum_ {j = 1} ^ {N} P \left(\Upsilon_ {j} | n, \tau_ {\text { ref }}\right)\tag{24}
$$

and

$$
S _ {2} = \sum_ {1 \leq j <   k \leq N} P \left(\Upsilon_ {j} \cap \Upsilon_ {k} | n, \tau_ {\text { ref }}\right).\tag{25}
$$

The probability $P ( \mathsf { Y } _ { j } | n , \tau _ { \mathrm { r e f } } )$ can be expressed as

$$
P \left(\Upsilon_ {j} | n, \tau_ {\text { ref }}\right) = \frac {1}{A _ {\mathcal {R}} B} \int_ {\mathcal {R}} P \left(\Upsilon_ {j} | n, \tau_ {\text { ref }}, x, y\right) d x d y.\tag{26}
$$

To develop the right-hand side of (26) for a target spot shape we can use the same procedure described in Section III. The function $f \mathsf { Y } _ { j | n , \tau _ { \mathrm { r e f } } } ( x _ { i } , y ) = P ( \mathsf { Y } _ { j } | n , \tau _ { \mathrm { r e f } } , x _ { i } , y )$ can be obtained observing that it represents the probability that the ToA of the interfering header or fragment falls in the vulnerability time interval of the header replica transmitted by the reference node. Repeating the same procedure that led to (11) in Section III, we directly obtain

$$
P \big (\Upsilon_ {j} | n, \tau_ {\text { ref }} \big) = \left\{ \begin{array}{l l} \frac {4 \nu L T _ {H}}{A _ {\mathcal {R}} B}, & \text { if } 1 \leq j \leq N _ {H} \\ \frac {2 \nu L (T _ {H} + T _ {F})}{A _ {\mathcal {R}} B}, & \text { if } N _ {H} + 1 \leq j \leq N. \end{array} \right.\tag{27}
$$

The result in (27) can be incorporated into (24) yielding (20). The probability $P ( \mathsf { Y } _ { j } \cap \mathsf { Y } _ { k } | n , \tau _ { \mathrm { r e f } } )$ can be calculated as in (6) but considering a reduced vulnerability time interval corresponding to the time for which the two headers or fragments (or a header and a fragment), j and k, are both overlapped in time with the reference header. Moreover, the event $\mathsf { Y } _ { j } \cap \mathsf { Y } _ { k }$ implies that the two fragments or headers are transmitted in the same frequency channel as the reference header. We have

$$
P \left(\Upsilon_ {j} \cap \Upsilon_ {j + 1} | n, \tau_ {\text { ref }}\right) = \frac {2 v L T _ {H}}{A _ {\mathcal {R}} B ^ {2}} \quad \forall 1 \leq j <   N\tag{28}
$$

$$
P \left(\Upsilon_ {j} \cap \Upsilon_ {j + 2} | n, \tau_ {\text { ref }}\right) = \frac {2 v L \left(T _ {H} - T _ {F}\right)}{A _ {\mathcal {R}} B ^ {2}} \quad \forall N _ {H} \leq j <   N - 1\tag{29}
$$

and

$$
P \big (\Upsilon_ {j} \cap \Upsilon_ {j + 3} | n, \tau_ {\mathrm{ref}} \big) = \frac {2 v L (T _ {H} - 2 T _ {F})}{A _ {\mathcal {R}} B ^ {2}} \quad \forall N _ {H} \leq j <   N - 2.\tag{30}
$$

Moreover, $P ( \mathsf { Y } _ { j } \cap \mathsf { Y } _ { k } | n , \tau _ { \mathrm { r e f } } ) \ = \ 0$ in all cases not covered by (28)–(30); this is due to the fact that the probability of simultaneous interference from two fragments or headers that are far apart of a time interval larger than $T _ { H }$ is zero. Substituting (28)–(30) into (25), we obtain (21), which completes the proof.

## V. UPPER BOUND ON THE PER-USER PACKET LOSS PROBABILITY

Let E be the event that the packet transmitted by the reference node during its contact time is not correctly demodulated and decoded, so that the corresponding message is not received. The probability $P ( \mathsf { E } )$ represents the per-user packet loss probability. Moreover, let S be the event of no uplink collision, as defined at the beginning of Sections III and IV, and ${ \mathsf { C } } = { \bar { \mathsf { S } } } .$ . Using $P ( \mathsf { S } )$ , we can develop a general upper bound on P(E) as

$$
\begin{array}{l} P (\mathsf {E}) = P \big (\mathsf {E} | \mathsf {C} \big) P \big (\mathsf {C} \big) + P \big (\mathsf {E} | \mathsf {S} \big) P \big (\mathsf {S} \big) \\ \leq P \big (\mathsf {C} \big) + P \big (\mathsf {E} | \mathsf {S} \big) P \big (\mathsf {S} \big) \\ = 1 - P \big (\mathsf {S} \big) \big (1 - P \big (\mathsf {E} | \mathsf {S} \big) \big) \end{array}\tag{31}
$$

where $P ( \mathsf { E } | \mathsf { S } )$ is the probability that a packet is not correctly demodulated and decoded in absence of uplink collision. This latter probability, which depends on the adopted coding and modulation scheme, is due to thermal noise, Doppler shift, and Doppler rate. The bound assumes that a packet suffering from a collision is never correctly received. Concerning the probability $P ( \mathsf { S } )$ , the exact expression (4) can be used over a single-frequency channel, while the upper bound (13) can be adopted in case of LR-FHSS protocol.

A simple channel model, often adopted to study random access, is the collision channel. We may define an “asynchronous single-frequency collision channel” as a channel where: if the reception time interval of a packet has no overlap with that of any other packet, then the packet is always correctly received; if the reception time intervals of multiple packets overlap with each other, then none of them is correctly received regardless of their interfered portions. Letting a packet slice be a header or a fragment, we may also define an “asynchronous frequency-hopping collision channel” as a channel where: if the reception time interval of a slice has no overlap with that of any other slice transmitted over the same frequency channel, then the slice is always correctly received; if the reception time intervals of multiple slices overlap with each other over the same frequency channel, then none of them is correctly received regardless of their interfered portions. Over these simple asynchronous collision channel models, we have $P ( \boldsymbol { \mathsf { E } } | \boldsymbol { \mathsf { S } } ) = 0$ and $P ( \mathsf { E } | \mathsf { C } ) = 1$ , hence

$$
P (\mathsf {E}) = 1 - P \bigl (\mathsf {S} \bigr).\tag{32}
$$

For this reason, throughout this article, we have sometimes referred to $P ( \mathsf { S } )$ as the “success probability.”

In Appendix A, Theorem 1 is used to obtain a closedform expression for the system sum-rate over the asynchronous single-frequency collision channel. Sum-rate optimization is also discussed.

## VI. NUMERICAL RESULTS

In this section, the validity of the proposed analytical models is first assessed. Then, the proposed models are employed to compare LoRa-CSS and LR-FHSS schemes in terms of the reliability versus scalability tradeoff. Validation of the analytical models was carried out by developing a Monte Carlo simulator for DtS IoT communications, which is available in [34]. The tool simulates random channel access by nodes distributed on ground willing to send a message to the satellite during its pass and employing either unconfirmed ALOHA over a single channel (covering LoRaWAN class A with LoRa-CSS modulation) or unconfirmed ALOHA with frequency-hopping compliant with LR-FHSS. The satellite’s pass over a reference node is simulated according to the model detailed in Section II. At each Monte Carlo iteration, the number of interferers inside the region spanned by the satellite during its contact with the reference node (see Fig. 2) is drawn from a Poisson distribution with density λ; given their number, the interferers are deployed according to a uniform distribution in . The simulator does not assume a Poisson packet arrival process; rather, it assumes that nodes are distributed on ground according to a PPP. For different device spatial distributions, the analysis would need to be adjusted to align with the selected distribution. Our work offers a general framework that can be adapted to various node distributions, making it applicable to typical IoT scenarios.

## A. Simulation Parameters

All tests were carried out considering that each node transmits a data payload of PL = 58 bytes, unless otherwise specified. Since the results of Section III apply to a LoRaWAN class A network that adopts LoRa-CSS modulation (although they are not limited to it), we considered a time-on-air for the uplink packets equal to the one of a LoRaWAN frame containing PL payload data bytes, evaluated as follows. According to [35], a specific frame format is used by LoRa-CSS devices to accommodate data: a LoRa-CSS frame begins with a preamble, that consists of a configurable number of pure upchirps, whose frequency linearly increases from $f _ { 0 } { - } ( \mathrm { B W } / 2 )$ to $f _ { 0 } + ( \mathbf { B } \mathbf { W } / 2 )$ , being $f _ { 0 }$ the carrier frequency and BW the bandwidth, followed by two and a quarter downchirps, and, optionally, a frame header. The remainder of the frame includes the payload with, possibly, the corresponding CRC.

The total time-on-air of a LoRa-CSS frame depends on the combination of SF, coding rate, and bandwidth. The symbol time, i.e., the duration of a single chirp, is defined as

$$
T _ {\mathrm{sym}} = \frac {2 ^ {\mathrm{SF}}}{\mathrm{BW}}.\tag{33}
$$

The number of symbols composing the payload is given by

$$
n _ {\text { pay }} = 8 + \max \left\{\left. \left\lceil \frac {8 \mathrm{PL} - 4 \mathrm{SF} + 1 6 \mathrm{CRC} + 2 0 \mathrm{H} + 8}{4 (\mathrm{SF} - 2 \mathrm{DE})} \right\rceil (R + 4), 0 \right\}\right.\tag{34}
$$

where PL is measured in bytes, CRC = 1 if the CRC is used and $\mathrm { C R C } = 0$ otherwise, $H = 1$ when the header is enabled (i.e., explicit mode) and $H = 0$ otherwise, $\mathrm { D E } = 1$ when the low data rate optimization mode is enabled and $\mathrm { D E } = 0$ otherwise, $R \in \{ 1 , 2 , 3 , 4 \}$ is the coding rate parameter $( R = x$ corresponds to x redundancy bit every 4 data bits). Finally, the total time-on-air of a LoRa-CSS frame is given by

$$
T = \left(n _ {\mathrm{pre}} + \beta + n _ {\mathrm{pay}}\right) T _ {\mathrm{sym}}\tag{35}
$$

TABLE I SIMULATION PARAMETERS

<table><tr><td>Parameters</td><td>Values</td></tr><tr><td>Satellite orbit height (h)</td><td>600 km</td></tr><tr><td>Minimum elevation angle (ε)</td><td>55°</td></tr><tr><td>Satellite velocity (v)</td><td>7.5 km/s</td></tr><tr><td>Spot shape parameter (L)</td><td>420.124 km</td></tr><tr><td>Payload size (PL)</td><td>58, 100 bytes</td></tr><tr><td>H</td><td>1</td></tr><tr><td>CRC</td><td>1</td></tr><tr><td>β</td><td>4.25</td></tr><tr><td>LoRa code rate (R)</td><td>1</td></tr><tr><td>LoRa bandwidth (BW)</td><td>125 kHz</td></tr><tr><td>LoRa spreading factor (SF)</td><td>7, 10</td></tr><tr><td>OBW Channels (B)</td><td>35, 60, 86</td></tr><tr><td>Header replicas (NH)</td><td>2 (CR 2/3), 3 (CR 1/3)</td></tr><tr><td>Header duration (TH)</td><td>233 ms</td></tr><tr><td>Fragment duration (TF)</td><td>102 ms</td></tr></table>

where $n _ { \mathrm { p r e } }$ and $\beta$ are the numbers of preamble symbols and of additional frame delimiter symbols used for synchronization. Let us remark that selecting the appropriate LoRa-CSS SF in DtS communications is influenced by various factors, including the Doppler effect. It was shown that the resilience of LoRa-CSS to the effects of Doppler rate and shift is closely tied to the combination of employed SF and bandwidth [36]. Specifically, SFs up to 10 have been found to offer sufficient robustness for packet demodulation during typical LEO satellite passes, while higher SFs often lack this robustness. Thus, numerical results in this section are presented for SFs 7 and 10 [11], [36].

Next, since the asynchronous frequency-hopping access model addressed in Section IV is built upon LR-FHSS transmission, we evaluated the time-on-air necessary for the transmission of an LR-FHSS frame containing PL payload data bytes as follows. The time-on-air for LR-FHSS depends on the number of header replicas and payload fragments and is $T = N _ { H } T _ { H } + N _ { F } T _ { F }$ . The number of fragments depends on the payload size and on the coding rate CR and is given by

$$
N _ {F} = \left\lceil \frac {\mathrm{PL} + 2}{M} \right\rceil\tag{36}
$$

where M = 2 with ${ \mathrm { C R } } = 1 / 3 { \mathrm { . } }$ , and $M = 4$ with CR = 2/3 [16]. A comprehensive list of the simulation parameters, which have been set consistently with [3], [16], [35], and [36] is given in Table I. In the following sections, the results of the simulations are compared to the analytical models proposed in Sections III and IV. We consider a circular spot shape such that the position of the reference node varies from (0, 0) to $( \boldsymbol { a } _ { \mathrm { m a x } } , 0 )$ , where $a _ { \mathrm { m a x } } = \sqrt { L ^ { 2 } - \nu ^ { 2 } T ^ { 2 } }$

## B. Probability of No Uplink Collision Over the Asynchronous Single-Frequency Channel

We start by verifying Theorem 1 by comparison with Monte Carlo simulations results. Fig. 4 shows the probability of no interference obtained by (4) versus the average number of interferers in the region for a DtS LoRaWAN-based network employing LoRa-CSS with $\mathrm { S F } ~ = ~ 7 , ~ \mathrm { B W } ~ = ~ 1 2 5 \mathrm { k H z } ,$ , and $R \ : = \ : 1$ ; it also shows the corresponding simulation results.

![](images/4fee07c099d7ec0b9a34c54a6b1c8db09c4a62adabca40564ea19adedc0178ed.jpg)  
Fig. 4. Simulated and analytical probability of no interference over the singlefrequency asynchronous channel (e.g., LoRa-CSS-based LoRaWAN) varying the average number of interferers.

The figure highlights perfect match between analysis and simulation. As expected, the probability of no interference decreases when moving the reference node toward the border of the spot shape. This is due to the fact that, when a increases, the valid ToA range for the reference node decreases, as well as the area of the region . For a given average number of interferers in , this makes the probability P(S) higher when the reference node is closer to the y-axis (a close to 0). It is noted that the success probability exceeds 0.9 only when the average number of interferers is less than 100.

## C. Probability of No Uplink Collision Over Asynchronous Frequency-Hopping Channel (LR-FHSS)

In this section, we assess the accuracy of the analytical model expressed by Theorem 2 and the tightness of the derived upper bound. Positive correlation between the different interference events, affecting the LR-FHSS headers transmitted by the reference node, is a necessary condition in Theorem 2. We now show via numerical simulations that this condition holds for the parameter configurations adopted in this work. Fig. 5 displays the joint probabilities of interference of the headers of the reference node and the products of the respective marginal probabilities, for $N _ { H } \in \{ 2 , 3 \}$ , as a function of the average number of interferers. It can be seen that (14) holds, since the joint probability is always larger than or equal to the product of the marginals. Moreover, when the average number of interferers is large the two probabilities tend to converge, which suggests that in that case the events can be considered as almost independent.

Figs. 6 and 7 show the simulated and analytical probabilities of no interference for DtS LR-FHSS-based networks with coding rates $\mathrm { C R } = 1 / 3$ and $\mathrm { C R } = 2 / 3$ , versus the average number of interferers in the region . The configurations foreseen by the LR-FHSS standard are also compared for different numbers of available OBW channels, $B \in \{ 3 5 , 6 0 , 8 6 \}$ , and for different positions of the reference node, for a payload size of 100 bytes. The figures illustrate how the analytical model bounds from above the results obtained via simulations, and how the bound is tighter when the number of available hopping channels is low (e.g., B = 35). Again, the probability P(S) decreases when moving the reference node toward the border of the spot shape, as expected. Moreover, increasing the number of OBW channels available for frequency hopping translates into a remarkable increase in the system uplink capacity, i.e., the number of devices simultaneously transmitting a packet during the satellite contact time for the same probability of no interference. For example, for a target $P ( \mathsf { S } ) = 0 . 8$ , LR-FHSS supports up to 600, 1000, and 1600 uplink devices transmitting 100 bytes with CR 2/3 and 35, 60, and 86 available OBWs, respectively.

![](images/0085c6e7f1949b24542b36cef5be3f6e79d08195fcf42436e6b806feaa7c10b2.jpg)

Fig. 5. Simulated joint probabilities of interference of the headers of the reference node and the products of the respective marginal probabilities, for $N _ { H } = 2 , 3 ,$ varying the average number of interferers.  
![](images/77df74b8da476c44cd7bba8ec43e7a31a3c0b93198a1a9051a8716765919ec56.jpg)  
Fig. 6. Simulated and analytical success probabilities for LR-FHSS access scheme varying the average number of interferers for CR 1/3.

## D. LoRa-CSS Versus LR-FHSS: A Comparison

This section provides a comparison between LoRa-CSS and LR-FHSS uplink capacities with the aim of highlighting their strengths and weaknesses in the context of LEO

![](images/e1de3d0dac1748f005ceef825b88bdd646ccee1dad257d4638f3c73791987be5.jpg)  
Fig. 7. Simulated and analytical success probabilities for LR-FHSS varying the average number of interferers for CR 2/3.

![](images/5f1823d2b770cbc5c9ba7a31197392bde740b07a7842825836fbf7b3cc360a4b.jpg)  
Fig. 8. Success probability for LoRa-CSS and LR-FHSS varying the density of interferers in the area.

satellite IoT applications. Fig. 8 shows the success probabilities evaluated through the analytical models proposed in Sections III and IV, varying the density of interferers in the area spanned by the satellite. The results are obtained with $\mathrm { P L } = 5 8 \mathrm { b y t e s } ,$ considering SFs 7 and 10, and bandwidths 125 and 500 kHz for LoRa-CSS, while CR 2/3 and $N _ { H } = 2$ for LR-FHSS. It is evident how LR-FHSS scheme shows better performance than traditional LoRa-CSS in terms of uplink capacity. In fact, the number of nodes that can concur in the transmission of their packets during a satellite pass is larger when adopting the frequency hopping and fragmentation characteristic of LR-FHSS. We also remark that such results are obtained considering a single LoRa-CSS channel and a single-frequency-hopping grid of an LR-FHSS channel. Thus, uplink capacity can be boosted by the use of a large number of orthogonal channels, forLoRa-CSS, and frequency grids, for LR-FHSS, which potentially add a multiplicative factor to the outcomes of our simulations [16], [37], [38]. Finally, a comparison between the two most promising parameter settings for LR-FHSS and LoRa-CSS in terms of success probability versus the average number of interferers in the area is provided in Fig. 9. As expected, LR-FHSS achieves the best performance even when the reference device is placed near the boundary of the spot $( \mathrm { e } . \mathrm { g } . , a = 3 L / 4 )$ .

![](images/f0dbb43f6723bdcf528194daf0de52a096c73bbcc80a9680fd693103b9e95b32.jpg)  
Fig. 9. Success probability for LoRa-CSS and LR-FHSS varying the average number of interferers.

## VII. CONCLUSION

We have investigated the probability of no uplink collision among uncoordinated devices in LEO satellite IoT. We have derived its analytical expression for unconfirmed ALOHA over a single channel (e.g., LoRaWAN class A with LoRa-CSS modulation), and an upper bound on it for unconfirmed ALOHA with frequency-hopping compliant with LR-FHSS. For this latter scheme, we have not assumed independence among collision events of packet fragments. The obtained expressions reveal the explicit dependence on the satellite velocity, the spot size, the node density on ground, and the packet time-on-air, and are independent of the satellite spot shape, provided it fulfills the explained conditions. Extensive numerical results have been performed to validate the analytical expressions. While there is perfect match in the single-frequency case, the LR-FHSS upper bound proves to be tighter when the number of channels available for frequency hopping is low (e.g., 35). A comparison between the uplink capacities of LoRa-CSS and LR-FHSS in the LEO DtS context has revealed how LR-FHSS can remarkably increase the number of devices simultaneously transmitting during the satellite pass.

## APPENDIX A

## SUM-RATE MAXIMIZATION OVER THE ASYNCHRONOUSSINGLE-FREQUENCY COLLISION CHANNEL

In this Appendix, a closed-form expression for the sumrate of DtS-IoT based on unconfirmed ALOHA over the asynchronous single-frequency collision channel is derived. Assume that each device transmits K information bits, such that the number of transmitted symbols can be expressed as $N _ { s } ~ = ~ K \delta + \mu$ , where δ depends on channel coding and modulation, and $\mu$ is the overhead due to physical header, preamble, and synchronization symbols. Each symbol has duration $T _ { s } .$ , such that $T = N _ { s } T _ { s } = ( K \delta + \mu ) T _ { s }$ . We can define the sum-rate $\eta = \eta ( \lambda , K )$ as the average number of information bits received by the satellite in a time window of size $2 g ( 0 ) / \nu , \mathrm { i . e }$

![](images/bf1f68bfb78a3618d05ed44dd4956615c84bbd738f9d62bd9bc5a6fcf3f63846.jpg)  
Fig. 10. Simulated and analytical sum-rate varying the number of transmitted information bits K for $\lambda = \dot { 7 } . 1 3 \cdot 1 0 ^ { - 1 0 }$ 0

$$
\eta (\lambda , K) = K \lambda A _ {\mathcal {R}} P (\mathsf {S}) = K \lambda A _ {\mathcal {R}} e ^ {- 4 L \nu \lambda (K \delta + \mu) T _ {s}}.\tag{37}
$$

The parameters $\lambda$ and K can be chosen to maximize η, i.e.,

$$
\{\lambda^ {\star}, K ^ {\star} \} = \underset {\lambda , K} {\arg \max} \eta (\lambda , K).\tag{38}
$$

From (38), it follows directly that

$$
\lambda^ {\star} K ^ {\star} = \frac {1}{4 L v \delta T _ {s}}.\tag{39}
$$

Incorporating (39) in (37) yields the maximum sum-rate

$$
\eta_ {\mathrm{max}} = \eta \big (\lambda^ {\star}, K ^ {\star} \big) = \frac {A _ {\mathcal {R}}}{4 L v \delta T _ {s} e} e ^ {- 4 L v \lambda^ {\star} \mu T _ {s}}.\tag{40}
$$

Fig. 10 shows the sum-rate varying the number of transmitted information bits for $\lambda \ : = \ : 7 . 1 3 \cdot 1 0 ^ { - 1 0 }$ , highlighting perfect match between analysis and simulation. The results are obtained considering a DtS LoRaWAN-based network with $\mathrm { S F } = 7 , \mathrm { B W } = 1 2 5 \mathrm { k H z }$ , and $R = 1$

## APPENDIX B ALTERNATIVE PROOF OF THEOREM 1

In the following, we provide an alternative proof for Theorem 1 showing that the packet arrival process at the satellite, when the nodes are distributed on ground according to a PPP and the satellite spot does not initially contain any node, is an inhomogeneous Poisson process that becomes homogeneous with rate $\rho = 2 L \nu \lambda$ [packets/s] when the system reaches steady state. Let us denote by $B \subset \mathbb { R } ^ { 2 }$ the region swept by the upper boundary of the satellite spot from $t = 0$ onward, as illustrated in $\mathrm { F i g . ~ } 1 1 . ^ { 2 }$ Let us partition the interval $[ - L , L ]$ on the x-axis into $2 L / \Delta x$ intervals, each of size $\Delta x$ . We take $\Delta x$ small and later we will let $\Delta x$ tend to zero. Let $x _ { i }$ be the center of the ith such interval and $\boldsymbol { B } _ { i }$ be the corresponding partition region. We order the nodes in $B _ { i } ,$ indexing them with $k \geq 1$ , based on their increasing distance from the boundary of the satellite spot at time $t = 0$ . We denote by $Z _ { k } ^ { ( i ) }$ the random variable representing the distance of node k in $B _ { i }$ from such a boundary $( Z _ { 1 } ^ { ( i ) }$ is shown in Fig. 11). We also denote by $B _ { i } ( z )$ the rectangular region $[ ( i - 1 ) \Delta x , i \Delta x ] ~ \times [ g ( x _ { i } ) , g ( x _ { i } ) + z ]$ and by $Q _ { i } ( z )$ the number of nodes in $B _ { i } ( z )$ . The cumulative distribution function (CDF) of $Z _ { k } ^ { ( i ) }$ is

![](images/e31e9fce34c8b421c72b3d22aed92bfb33567974b58202ce6c2572d164ad847d.jpg)  
Fig. 11. Illustration of the region $\boldsymbol { B }$ and its partition regions $B _ { i } .$ . The satellite spot moves along the positive y-axis direction with constant velocity v and is centered in the origin at t = 0.

$$
P \left(Z _ {k} ^ {(i)} \leq z\right) = P (Q _ {i} (z) \geq k) = \sum_ {l = k} ^ {\infty} \frac {(\lambda \Delta x z) ^ {l}}{l !} e ^ {- \lambda \Delta x z}.\tag{41}
$$

Thus, under the assumption that the spatial distribution of nodes is a PPP, $Z _ { k } ^ { ( i ) }$ is Erlang distributed, as Erlang(z; $k , \lambda \Delta x )$ Next, let us denote by $\Theta _ { k } ^ { \left( \bar { i } \right) }$ the start contact time of node $k ,$ i.e., $\Theta _ { k } ^ { ( i ) } = Z _ { k } ^ { ( i ) } / \nu \sim$ Erlang $( \theta ; k , \lambda \nu \Delta x )$ . Let us also denote: by $A _ { j } ^ { ( i ) }$ the jth packet arrival time from nodes in $B _ { i } ;$ by $N _ { i } ( t )$ the number of packet arrivals from the nodes in $\boldsymbol { B } _ { i }$ before time t; and by $M _ { i } ( t )$ the number of devices in $\boldsymbol { B } _ { i }$ entered into the satellite spot before time t. The CDF of $A _ { j } ^ { ( i ) }$ can be expressed as

$$
\begin{array}{l} P \Big (A _ {j} ^ {(i)} \leq t \Big) = P (N _ {i} (t) \geq j) \\ = \sum_ {n = j} ^ {\infty} P (N _ {i} (t) = n) \\ = \sum_ {n = j} ^ {\infty} \sum_ {m = n} ^ {\infty} P (N _ {i} (t) = n | M _ {i} (t) = m) P (M _ {i} (t) = m). \end{array}\tag{42}
$$

From basic properties of Poisson arrival processes, given that $M _ { i } ( t ) = m$ , the contact times are independent and uniformly distributed, i.e., given that $M _ { i } ( t ) = m$ we have $\Theta _ { k } ^ { ( i ) } \sim \mathcal { U } ( 0 , t ) ^ { \cdot }$

The ToA of the packet from the kth device in $B _ { i }$ is therefore $S _ { k } ^ { ( i ) } = \Theta _ { k } ^ { ( i ) } + D _ { k } ^ { ( i ) }$ where $D _ { k } ^ { ( i ) } \sim \mathcal { U } ( 0 , \delta _ { i } )$ and $\delta _ { i } = [ 2 g ( x _ { i } ) / \nu ] -$ $T . ^ { 3 }$ The conditional PDF of $S _ { k } ^ { ( i ) }$ given $M _ { i } ( t ) ~ = ~ m$ is the convolution of the two uniform distributions, namely

$$
\begin{array}{l} f _ {\S_ {k} ^ {(i)} | M _ {i} (t)} (z | m) = \int_ {- \infty} ^ {\infty} f _ {\Theta_ {k} ^ {(i)} | M _ {i} (t)} (\xi | m) f _ {D _ {k} ^ {(i)}} (z - \xi) \mathrm{d} \xi \\ = \left\{ \begin{array}{l l} 0, & \text {if z <   0} \\ \frac {z}{\delta_ {i} t}, & \text {if 0\leq z\leq\delta_{i}} \\ \frac {1}{t}, & \text {if \delta_{i} <  z\leq t} \\ \frac {t - (z - \delta_ {i})}{\delta_ {i} t}, & \text {if t <   z\leq t + \delta_{i}} \\ 0, & \text {if z > t + \delta_{i}} \end{array} \right. \end{array}\tag{43}
$$

from which we obtain

$$
P \left(\S_ {k} ^ {(i)} \leq t | M _ {i} (t) = m\right) = 1 - \frac {\delta_ {i}}{2 t}.\tag{44}
$$

Therefore, it follows that:

$$
P (N _ {i} (t) = n | M _ {i} (t) = m) = \binom {m} {n} \left(1 - \frac {\delta_ {i}}{2 t}\right) ^ {n} \left(\frac {\delta_ {i}}{2 t}\right) ^ {m - n}.\tag{45}
$$

Let us define $\mu _ { i } = \lambda \nu \Delta x .$ . Incorporating (45) into (42) yields

$$
\begin{array}{l} P \left(A _ {j} ^ {(i)} \leq t\right) = \sum_ {n = j} ^ {\infty} \sum_ {m = n} ^ {\infty} \binom {m} {n} \left(1 - \frac {\delta_ {i}}{2 t}\right) ^ {n} \left(\frac {\delta_ {i}}{2 t}\right) ^ {m - n} \frac {\left(\mu_ {i} t\right) ^ {m}}{m !} e ^ {- \mu_ {i} t} \\ = e ^ {- \mu_ {i} t} \sum_ {n = j} ^ {\infty} \frac {\left(\mu_ {i} t - \frac {\delta_ {i} \mu_ {i}}{2}\right) ^ {n}}{n !} \sum_ {m = n} ^ {\infty} \frac {\left(\frac {\delta_ {i} \mu_ {i}}{2}\right) ^ {m - n}}{(m - n) !} \\ = \sum_ {n = j} ^ {\infty} \frac {\left(\left(\mu_ {i} - \frac {\delta_ {i} \mu_ {i}}{2 t}\right) t\right) ^ {n}}{n !} e ^ {- \left(\mu_ {i} - \frac {\delta_ {i} \mu_ {i}}{2 t}\right) t}. \end{array} \tag {46}
$$

Recalling that $P ( A _ { j } ^ { ( i ) } \ \leq \ t ) = P ( N _ { i } ( t ) \ \geq \ j )$ , (46) shows that the process governing packet arrivals at the satellite is a nonhomogeneous Poisson process [39]. Nonetheless, as t increases, the process reaches a steady-state condition where it becomes homogeneous with rate $\mu _ { i }$ [packets/s]. Considering the steady state, the superposition of the $2 L / \Delta x$ independent packet arrival Poisson processes is a Poisson process whose rate is the sum of the rates of the merged processes. Letting $\Delta x  0$ (a regime under which the analysis is exact) we obtain

$$
\begin{array}{l} \rho = \lim _ {\Delta x \to 0} \sum_ {i = 1} ^ {2 L / \Delta x} \mu_ {i} = v \lambda \int_ {- L} ^ {L} 1 \mathrm{d} x \\ = 2 L v \lambda . \end{array}\tag{47}
$$

The proof is concluded by noting that (4) is the probability that no interfering packet arrives at the satellite in a time window of duration 2T (vulnerability period), yielding

$$
P (\mathsf {S}) = e ^ {- 2 T \rho} = e ^ {- 4 L T v \lambda}.\tag{48}
$$

## ACKNOWLEDGMENT

The authors would like to thank the anonymous reviewers and the associate editor for their comments which helped to improve this article.

## REFERENCES

[1] E. Testi and E. Paolini, “Packet collision probability analysis in contention-based direct-to-satellite IoT uplink,” presented at the IEEE Int. Symp. Pers. Indoor Mob. Radio Commun., Valencia, Spain, Sep. 2024.

[2] O. Kodheli, N. Maturo, S. Chatzinotas, S. Andrenacci, and F. Zimmer, “NB-IoT via LEO satellites: An efficient resource allocation strategy for uplink data transmission,” IEEE Internet Things J., vol. 9, no. 7, pp. 5094–5107, Aug. 2022.

[3] M. Centenaro, C. E. Costa, F. Granelli, C. Sacchi, and L. Vangelista, “A survey on technologies, standards and open challenges in satellite IoT,” IEEE Commun. Surveys Tuts., vol. 23, no. 3, pp. 1693–1720, 3rd Quart., 2021.

[4] J. Jiao, S. Wu, R. Lu, and Q. Zhang, “Massive access in space-based Internet of Things: Challenges, opportunities, and future directions,” IEEE Wireless Commun., vol. 28, no. 5, pp. 118–125, Oct. 2021.

[5] J. Fraire, S. Céspedes, and N. Accettura, “Direct-to-satellite IoT— A survey of the state of the art and future research perspectives: Backhauling the IoT through LEO satellites,” in Proc. 18th Int. Conf. Ad-Hoc Netw. Wireless, Oct. 2019, pp. 241–258.

[6] A. A. Doroshkin, A. M. Zadorozhny, O. N. Kus, V. Y. Prokopyev, and Y. M. Prokopyev, “Experimental study of lora modulation immunity to doppler effect in CubeSat radio communications,” IEEE Access, vol. 7, pp. 75721–75731, 2019.

[7] Z. Qu, G. Zhang, H. Cao, and J. Xie, “LEO satellite constellation for Internet of Things,” IEEE Access, vol. 5, pp. 18391–18401, 2017.

[8] S. K. Routray, R. Tengshe, A. Javali, S. Sarkar, L. Sharma, and A. D. Ghosh, “Satellite based IoT for mission critical applications,” in Proc. Int Conf. Data Sci. Commun., Mar. 2019, pp. 1–6.

[9] V. Almonacid and L. Franck, “Extending the coverage of the Internet of Things with low-cost nanosatellite networks,” Acta Astronautica, vol. 138, pp. 95–101, Sep. 2017.

[10] I. F. Akyildiz and A. Kak, “The Internet of Space Things/CubeSats,” IEEE Netw., vol. 33, no. 5, pp. 212–218, Sep. 2019.

[11] G. Álvarez, J. A. Fraire, K. A. Hassan, S. Céspedes, and D. Pesch, “Uplink transmission policies for LoRa-based direct-tosatellite IoT,” IEEE Access, vol. 10, pp. 72687–72701, 2022.

[12] M. A. Ullah, A. Yastrebova, K. Mikhaylov, M. Höyhtyä, and H. Alves, “Situational awareness for autonomous ships in the arctic: mMTC direct-to-satellite connectivity,” IEEE Commun. Mag., vol. 60, no. 6, pp. 32–38, Jun. 2022.

[13] T. Ferrer, S. Céspedes, and A. Becerra, “Review and evaluation of MAC protocols for satellite IoT systems using nanosatellites,” Sensors, vol. 19, no. 8, p. 1947, Apr. 2019.

[14] (Sigfox, Toulouse, France). Sigfox Connected Objects: Radio Specifications, Reference EPSPECS V1.7. May 2023. [Online]. Available: https://build.sigfox.com/sigfox-device-radio-specifications

[15] G. Boquet, P. Tuset-Peiró, F. Adelantado, T. Watteyne, and X. Vilajosana, “LR-FHSS: Overview and performance analysis,” IEEE Commun. Mag., vol. 59, no. 3, pp. 30–36, Mar. 2021.

<sub>[16] (LoRa Alliance, Fremont, CA, USA). RP002-1.0.2 LoRaWAN</sub>- Regional Parameters. 2020. [Online]. Available: https://loraalliance.org/resource\_hub/rp2-102-lorawan-regional-parameters/

[17] N. Abramson, “THE ALOHA SYSTEM: Another alternative for computer communications,” in Proc. Fall Joint Comput. Conf., Nov. 1970, pp. 281–285.

[18] L. Kleinrock and S. Lam, “Packet switching in a multiaccess broadcast channel: Performance evaluation,” IEEE Trans. Commun., vol. 23, no. 4, pp. 410–423, Apr. 1975.

[19] G. Choudhury and S. Rappaport, “Diversity ALOHA—A random access scheme for satellite communications,” IEEE Trans. Commun., vol. 31, no. 3, pp. 450–457, Mar. 1983.

[20] O. del Rio Herrero, G. Foti, and G. Gallinaro, “Spread-spectrum techniques for the provision of packet access on the reverse link of nextgeneration broadband multimedia satellite systems,” IEEE J. Sel. Areas Commun., vol. 22, no. 3, pp. 574–583, Apr. 2004.

[21] E. Casini, R. De Gaudenzi, and O. del Rio Herrero, “Contention resolution diversity slotted ALOHA (CRDSA): An enhanced random access scheme for satellite access packet networks,” Front. Space Technol. vol. 6, no. 4, pp. 1408–1419, Apr. 2007.

[22] J. B. Eom and T.-J. Lee, “Accurate tag estimation for dynamic framedslotted ALOHA in RFID systems,” IEEE Commun. Lett., vol. 14, no. 1, pp. 60–62, Jan. 2010.

[23] H. Jiang et al., “Enabling LPWAN massive access: Grant-free random access with massive MIMO,” IEEE Wireless Commun., vol. 29, no. 4, pp. 72–77, Aug. 2022.

[24] Y. Qin, M. A. Kishk, and M.-S. Alouini, “Stochastic-geometry-based analysis of multipurpose UAVs for package and data delivery,” IEEE Internet Things J., vol. 10, no. 5, pp. 4664–4676, Mar. 2023.

[25] Y. Qin, M. A. Kishk, and M.-S. Alouini, “On the peak AoI of UAVassisted IoT networks: A stochastic geometry approach,” IEEE Internet Things J., vol. 11, no. 5, pp. 8676–8689, Mar. 2024.

[26] A. Talgat, M. A. Kishk, and M.-S. Alouini, “Stochastic geometry-based analysis of LEO satellite communication systems,” IEEE Commun. Lett., vol. 25, no. 8, pp. 2458–2462, Oct. 2021.

[27] A. Talgat, M. A. Kishk, and M.-S. Alouini, “Stochastic geometry-based uplink performance analysis of IoT over LEO satellite communication,” IEEE Trans. Aerosp. Electron. Syst., vol. 60, no. 4, pp. 4198–4213, Aug. 2024.

[28] J. A. Fraire, S. Henn, F. Dovis, R. Garello, and G. Taricco, “Sparse satellite constellation design for LoRa-based direct-to-satellite Internet of Things,” in Proc. IEEE Global Commun. Conf., Dec. 2020, pp. 1–16.

[29] W. Zhou, T. Hong, X. Ding, and G. Zhang, “LoRa performance analysis for LEO satellite IoT networks,” in Proc. Int. Conf. Wireless Commun. Signal Process., Changsha, China, Oct. 2021, pp. 1–5.

[30] A. Maleki, H. H. Nguyen, and R. Barton, “Outage probability analysis of LR-FHSS in satellite IoT networks,” IEEE Commun. Lett., vol. 27, no. 3, pp. 946–950, Mar. 2023.

[31] M. A. Ullah, K. Mikhaylov, and H. Alves, “Analysis and simulation of LoRaWAN LR-FHSS for direct-to-satellite scenario,” IEEE Wireless Commun. Lett., vol. 11, no. 3, pp. 548–552, Mar. 2022.

[32] D. A. Dawson and D. Sankoff, “An inequality for probabilities,” Proc. Amer. Math. Soc., vol. 18, no. 3, pp. 504–507, Jun. 1967.

[33] C. Bonferroni, Teoria Statistica Delle Classi e Calcolo Delle Probabilità, (Pubblicazioni del R. Istituto Superiore di Scienze Economiche e Commerciali di Firenze), vol. 8. Firenze, Italy: Seeber, 1936.

[34] E. Testi and E. Paolini. “Monte Carlo simulator for packet collision probability of direct-to-satellite IoT systems.” GitHub. 2024. [Online]. Available: https://github.com/wilabcnit/wilablpwanntnsim

[35] N. Sornin and A. Yegin. “LoRaWAN specification.” Accessed: Jun. 17, 2022. [Online]. Available: https://https://lora-alliance.org/wpcontent/uploads/2020/11/lorawan1.0.3.pdf

[36] M. A. Ullah, G. Pasolini, K. Mikhaylov, and H. Alves, “Understanding the limits of LoRa direct-to-satellite: The Doppler perspectives,” IEEE Open J. Commun. Soc., vol. 5, pp. 51–63, 2024.

[37] M. Chiani and A. Elzanaty, “On the LoRa modulation for IoT: Waveform properties and spectral analysis,” IEEE Internet Things J., vol. 6, no. 5, pp. 8463–8470, Oct. 2019.

[38] D. Croce, M. Gucciardo, S. Mangione, G. Santaromita, and I. Tinnirello, “Impact of LoRa imperfect orthogonality: Analysis of link-level performance,” IEEE Commun. Lett. vol. 22, no. 4, pp. 796–799, Jan. 2018.

[39] J. F. C. Kingman, Poisson Processes. Oxford, U.K.: Clarendon Press, 1993.

![](images/c498095f07f03c0856e7ff84081575cc6760f180d98f705c5f06f61c44cb4da2.jpg)

Enrico Testi (Member, IEEE) received the M.S. degree (magna cum laude) in electronics and telecommunications engineering for energy and the Ph.D. degree in electronics, telecommunications, and information technologies engineering from the University of Bologna, Bologna, Italy, in 2018 and 2022, respectively.

He is currently a Junior Assistant Professor with the Department of Electrical, Electronic, and Information Engineering “Guglielmo Marconi,” University of Bologna, Cesena, Italy. He has been

affiliated with the National Laboratory of Wireless Communications (WiLab) of the Italian National Inter-University Consortium for Telecommunications since 2020. His research interests include artificial intelligence techniques for next-generation wireless networks, massive MIMO, and satellite IoT.

Dr. Testi is also the Secretary/Treasurer of the IEEE ITSoc Italy Section Chapter.

![](images/6271125d41a606344b64f1e36132565faf15c9f3bd9cf63f4b1330c626f3d832.jpg)

Enrico Paolini (Senior Member, IEEE) received the Dr.Ing. degree (summa cum laude) in telecommunications engineering and the Ph.D. degree in electrical engineering from the University of Bologna, Bologna, Italy, in 2003 and 2007, respectively.

While working toward the Ph.D. degree, he was a Visiting Research Scholar with the Department of Electrical Engineering, University of Hawai’i at Manoa, Honolulu, HI, USA. He was a Visiting Scientist with the Institute of Communications and

Navigation, German Aerospace Center, Wessling, Germany, in 2012 and 2014, under DLR-DAAD fellowships. He is currently an Associate Professor with the Department of Electrical, Electronic, and Information Engineering, University of Bologna, Cesena, Italy. His research interests include digital communication systems, error-correcting codes, massive multiple access protocols, joint sensing, and communications.

Dr. Paolini served as the Co-Chair for the ICC 2014, ICC 2015, and ICC 2016 Workshop on Massive Uncoordinated Access Protocols (MASSAP), the VTC 2019-Fall Workshop on Small Data Networks, the 2018 IEEE European School of Information Theory, and the 2020 IEEE Information Theory Workshop. He served as the TPC Co-Chair for the IEEE GLOBECOM 2022—Communication Theory Symposium and the IEEE GLOBECOM 2019—Communication Theory Symposium. He is a past Chair of the ITSoc Italy Section Chapter and the Vice-Chair of the IEEE ComSoc Radio Communications Committee. He was an Editor of IEEE COMMUNICATIONS LETTERS from 2012 to 2015 and the IEEE TRANSACTIONS ON COMMUNICATIONS (in coding and information theory) from 2015 to 2020.

Open Access funding provided by ‘Alma Mater Studiorum - Università di Bologna’ within the CRUI CARE Agreement
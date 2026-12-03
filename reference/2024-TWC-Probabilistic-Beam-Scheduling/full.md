# Joint Power Allocation and Beam Scheduling in Beam-Hopping Satellites: A Two-Stage Framework With a Probabilistic Perspective

Lin Chen , Member, IEEE, Linlong Wu , Senior Member, IEEE, Eva Lagunas , Senior Member, IEEE, Anyue Wang , Member, IEEE, Lei Lei , Senior Member, IEEE, Symeon Chatzinotas , Fellow, IEEE, and Björn Ottersten , Fellow, IEEE

Abstract— Beam-hopping (BH) technology, integral to multibeam satellite systems, adapts beam activation to the variable communication demands of terrestrial users. The optimization of power allocation and beam illumination scheduling constitutes the core design challenge in BH systems, especially under the constraint on a limited number of simultaneously active beams due to restricted radio frequency chain availability. This paper proposes a two-stage BH design solution, which minimizes energy consumption in BH satellite communications while accommodating the heterogeneous demands of users. The first stage addresses the coupling variables of power and beam status by recasting the allocation and scheduling problem through a statistical lens, thus breaking down the intricate relationship between variables. To manage the resulting non-convex challenge, we propose an iterative method that capitalizes on the optimality conditions inherent to this problem. This method is designed to procure a statistically-informed solution that aligns with our reformulated interpretation. Subsequently, the second stage maps this solution into a concrete beam illumination schedule, employing binary quadratic programming techniques. A penaltybased iterative method is applied, ensuring convergence to a locally optimal solution. Through numerical simulations, the proposed framework has been validated for its efficacy in improving energy efficiency and accurately matching demands.

Index Terms— Energy minimization, power control, beam hopping, binary quadratic programming.

Manuscript received 13 November 2023; revised 19 April 2024; accepted 10 June 2024. Date of publication 2 July 2024; date of current version 11 October 2024. This work was supported by Luxembourg National Research Fund (FNR) under the Project “FlexSAT: Resource Optimization for Next Generation of Flexible SATellite Payloads” under Grant C19/IS/13696663. The work of Linlong Wu was supported by the FNR CORE INTER Project SENCOM under Grant C20/IS/14799710/SENCOM. The work of Lei Lei was supported in part by the National Key Laboratory Foundation under Grant HTKJ2023KL504002 and Grant 2023-JCJQ-LB-007, in part by the Qin Chuangyuan Innovation and Talent Project QCYRCXM-2023-049, and in part by the Key Research and Development Program of Shaanxi under Grant 2024GX-YBXM-065. The associate editor coordinating the review of this article and approving it for publication was M. Giordani. (Corresponding author: Lin Chen.)

## I. INTRODUCTION

ATELLITE communications (SatCom) are widely Sacknowledged for their capability to offer pervasive connectivity and reliable data transfer, utilizing high-altitude satellites to encompass extensive geographic regions. Historically used for television broadcasting through singlebeam Geostationary (GEO) satellites, the technology has advanced significantly since the 2000s. The evolution has led to multi-beam high-throughput satellites that operate in the higher frequency ranges (i.e., Ku and Ka bands) and cater to the broadband market [1]. Nowadays, SatCom’s capabilities to connect anyone, anywhere, and anytime are considered a key feature to extend terrestrial 5G cellular connectivity to unreachable areas [2].

Current broadband satellite communication systems typically use a static beam configuration where the coverage is evenly divided into hundreds of spot-beam areas. To avoid interfering among beams, the operator schedules the active beams using an orthogonal frequency reuse strategy. However, this method is frequency-inefficient, which has motivated the development of more adaptable payload designs [3], [4].

To address this challenge, the concept of Beam-Hopping (BH)-enabled satellite communication systems has been introduced [5]. Unlike traditional fixed-beam systems, BH systems only activate a subset of spot beams within a designated period, known as “dwell time.” These active beams can be changed dynamically, following a beam illumination plan that responds to varying demands.

Beam-hopping offers numerous benefits, the most significant being the temporal flexibility it provides in distributing capacity to different beams as needed. Additionally, activating fewer beams at any given time requires fewer onboard Radio Frequency (RF) chains, which can reduce spacecraft weight and size. Ultimately, this reduction may result in decreased launch costs.

BH satellite communication technology has reached a level of maturity, significantly bolstered by industry support. This support has led to adaptations, such as the standardization of satellite air interfaces, to accommodate BH synchronization needs [6], [7]. An example of this technology in action is the Eutelsat Quantum satellite, which employs forward link

BH. While the technical capability for beam illumination and configuration exists, the effective management of these functions remains an active area of research and development. This is mainly because crafting an optimal beam timeactivation plan and allocating power effectively is complex. Specifically, it is challenging to properly allocate the limited satellite power across all active beams to meet the dynamic demands while satisfying the satellite payload hardware limitations.

SatCom systems should carefully manage energy consumption. Satellite payloads are equipped with solar panels that convert solar energy into electricity, which powers wireless transmission and other operations [8]. Given that these panels can only collect a limited amount of power, it is crucial for these systems to address the issue of energy efficiency. Additionally, excessive energy consumption can have adverse effects on the payload’s mass and lifespan [9]. As a consequence, the minimization of transmit power has become a significant area of research for general non-terrestrial communication platforms, e.g. [10].

In recent years, flexible resource allocation strategies for satellite communication systems have attracted considerable attention. For instance, [11] offers a design and analysis of the beam illumination pattern for BH systems, aiming to optimally match the traffic demands. In [12], [13], and [14] BH is combined with interference mitigation techniques to enable the simultaneous activation of adjacent beams, using the same spectral resources. Notably, [14] proposed to design the illumination pattern by penalizing the activation of adjacent beams, with the aim of reducing the usage of precoding techniques whenever possible. Other works, like [15], and [16], proposed to design the illumination pattern via deep learning techniques. These works focus only on exploring the flexibility in the time domain, which does not fully utilize the capabilities of onboard resources. Power allocation for non-BH satellite systems has also been evaluated. In [17], the authors propose allocating power based on traffic demands and channel conditions. An energy-aware power allocation problem for non-BH systems is formulated in the work [9], which aims to minimize both unmet system capacity and total radiated power. Both [9] and [17] consider only the flexibility of onboard resources in the power domain. Although [18] proposed jointly allocating power and frequency carriers to minimize the weighted objective of energy consumption and frequency occupation, the proposed design does not fully utilize the precious spectrum resources. The load coupling model, originally analyzed by [19], characterizes the coupling relationships among the temporal occupation of beams. The model has been employed, for instance, in [20], the work most closely related to ours, where the power and load of beams are studied for cellular networks to minimize the energy consumption. However, [20] does not consider the constraint on the maximal number of simultaneously active beams, an issue that is addressed in our work.

Based on the existing works, we consider the joint design of beam illumination patterns and power allocation to optimize the energy efficiency of the BH satellite system, which has a limit on the maximum number of simultaneously active beams. Intrinsically, the beam pattern and the corresponding power assignment are coupled, both of which contribute to the achievable capacity and therefore influence the overall energy consumption. To the best of our knowledge, this challenge has not been effectively addressed in the literature to date.

To address the challenge stated above, we propose a two-stage framework to solve the combinatorial nonconvex problem. In the first stage, utilizing the mean-field theory [21], [22], we reinterpret the beam illumination patterns with beam activation probabilities, consequent to which the corresponding power will be the average one for the whole time window. Accordingly, the original problem is reformulated into a new one, where the average powers and activation probabilities of the beams are the optimization variables. An iterative method is also proposed to solve this problem optimally. In the second stage, the activation probabilities of the solution obtained in the first stage are mapped into the discrete beam illumination patterns by solving a binary quadratic programming problem.

Our major contributions are summarized as follows:

• We propose a two-stage framework to jointly design power allocation and beam scheduling for BH satellite systems. Within the framework, by utilizing the meanfield theory, a probabilistic reformulation becomes available which paves the way for addressing the intrinsic coupling between beam power and beam illumination pattern. Besides, for the reformulated problem, we analyze the optimality conditions and develop an iterative method to yield a globally optimal solution.

• We also develop a systematic mapping scheme that converts the probabilistic solution obtained in the first stage into a deterministic one satisfying all constraints. To ensure the practicality of the solution, beam hopping latency is also integrated into the scheme.

• Numerical simulation results validate the theoretical findings: i) the system consumes minimal energy when all available beams are active during the time window; ii) increasing the maximal number of active beams could reduce energy consumption. Furthermore, given that our mathematical model is based on the Shannon formula, we acknowledge a potential performance loss due to coding modulation methods in real-world applications. To address this concern, our study includes a method specifically designed to compensate for such performance loss, ensuring the completeness and applicability of our approach in practical scenarios.

The remainder of the paper is organized as follows. In section II, we present the system model and formulate the energy minimization problem from a deterministic perspective. In section III, we reformulate the problem from a statistical perspective. Section IV, we focus on solving the statistical problem, and we simply introduce the method to convert the statistical solution to design the deterministic illumination pattern in Section V. In Section VI, we validate the proposed framework with numerical simulations. The conclusion is made in Section VII.

TABLE I  
GLOSSARY OF NOTATIONS

<table><tr><td>Notation</td><td>Definition</td></tr><tr><td> $B$ </td><td>Available full bandwidth</td></tr><tr><td> $K$ </td><td>Maximal number of simultaneously active beams</td></tr><tr><td> $M$ </td><td>Total number of TSs within the time window</td></tr><tr><td> $N$ </td><td>Total number of beams</td></tr><tr><td> $\mathbf{d}$ </td><td>Vector of demands in  $bps$ </td></tr><tr><td> $\hat{\mathbf{d}}$ </td><td>Vector of demands in [number of TSs]</td></tr><tr><td> $\mathbf{H}$ </td><td>The channel matrix</td></tr><tr><td> $p_{n,t}$ </td><td>Transmit power of beam  $n$  at TS  $t$ </td></tr><tr><td> $p_n$ </td><td>Average transmit power of beam  $n$ </td></tr><tr><td> $\mathbf{p}$ </td><td>Vector of the average transmit power</td></tr><tr><td> $\mathbf{P}$ </td><td>Penalty matrix</td></tr><tr><td> $x_{n,t}$ </td><td>Beam activation indicator  $n$  at TS  $t$ </td></tr><tr><td> $\mathbf{y}$ </td><td>Vector of consumed energy of beams</td></tr><tr><td> $\boldsymbol{\rho}$ </td><td>Vector of activation probability of beams</td></tr><tr><td> $\Delta T$ </td><td>Duration of TS</td></tr><tr><td> $\sigma(\cdot)$ </td><td>Spectral radius of the matrix</td></tr><tr><td> $\sigma_T^2$ </td><td>Power of thermal noise</td></tr><tr><td> $g(\rho_n)$ </td><td> $\rho_n(2^{\frac{d_n}{B\rho_n}} - 1)$ </td></tr><tr><td> $\mathbf{G}_i$ </td><td> $\text{Diag}(\mathbf{g}(\boldsymbol{\rho}_i)), \quad i = 0,1,2$ </td></tr><tr><td> $\tau$ </td><td>Latency trade-off factor</td></tr><tr><td> $\epsilon$ </td><td>Demand compensation coefficient</td></tr><tr><td> $\text{dim}(\cdot)$ </td><td>The dimension of the vector</td></tr><tr><td> $[\cdot]$ </td><td>The minimal integer of the value</td></tr></table>

## II. SYSTEM MODEL AND PROBLEM FORMULATION

In this section, we first introduce the system model for the considered beam-hopping satellite system and then formulate the problem of energy efficiency, which minimizes the total consumed energy while satisfying both the limited onboard resources and on-ground user demands.

## A. System Model for Beam-Hopping Satellite

A bent-pipe multi-beam geostationary orbit (GEO) satellite system is considered for the forward-link transmission. The system covers the area of service by N spot beams, each of which reuses the same spectrum of the bandwidth B. The BH time window for the system is composed of M consecutive time slots (TSs) with time-slot duration △T. The considered system configurations are compliant with the satellite DVB-S2(X) standard [23] air interface, where the superframes duration [24] corresponds to the minimum switching time $\triangle T$ defined above. For such a system, we aim to design the beam illumination pattern, which assigns these N beams over the M time slots within the time window.

Let $\mathbf { H } \in \mathbb { C } ^ { N \times N }$ be the channel matrix containing all the channel coefficients of the forward link. In particular, the channel coefficient corresponding to the n-th satellite beam to the user k is modeled following the approach in [25], and can be written as,

$$
H _ {n, k} = \sqrt {G _ {k} ^ {R x} G _ {n} ^ {T x} (x _ {k} , y _ {k})} e ^ {j \phi_ {n, k}} / (4 \pi \frac {D _ {k}}{\lambda})\tag{1}
$$

where $G _ { k } ^ { R x }$ denotes the receive antenna gain of the user $k ;$ $G _ { n } ^ { T x } ( x _ { k } , \ " y _ { k } )$ denotes the transmit antenna gain from the n-th satellite beam to the user $k ,$ which is located at the longitude $x _ { k }$ and latitude $y _ { k } ; \phi _ { n , k }$ is the phase component associated with the n-th satellite beam and the user k; λ denotes the wavelength of the carrier frequency band; $D _ { k }$ denotes the distance between the satellite and the user k.

Note that our main focus is on beam-demand satisfaction, concentrating on beam scheduling rather than ground user scheduling, which is beyond the scope of this work. Accordingly, a super-user terminal is modeled, which essentially aggregates all user’s demands and is served by one of the $N$ beams. This abstraction is compliant with the unicast transmission mode typically employed in the DVB-S2(X) air interface, where the multiplexing of users is done via Time-Division Multiple Access (TDMA). Thus given this oneto-one mapping between beam and super-user, the index n interchangeably refers to both the satellite beam and superuser terminal.

We denote the traffic demand for beam n as $d _ { n }$ with unit bps, and the vector of demands of all beams as ${ \textbf { d } } =$ $[ d _ { 1 } , \ldots , d _ { N } ] ^ { T }$ . We denote the transmit power for beam n at TS t by $p _ { n , t } , \forall n = 1 , \ldots , N , t = 1 \ldots , M$ . The activation of beam n at TS t is indicated by $x _ { n , t } \in \{ 0 , 1 \}$ with $x _ { n , t } = 1$ if the beam is activated and $x _ { n , t } = 0$ otherwise.

The achievable rate of the terminal in beam n at TS t is

$$
R _ {n} [ t ] = B \log_ {2} (1 + \frac {p _ {n , t} | H _ {n , n} | ^ {2}}{\sum_ {i \neq n} p _ {i , t} | H _ {i , n} | ^ {2} + \sigma_ {T} ^ {2}}),\tag{2}
$$

where $\sigma _ { T } ^ { 2 } = \tau T _ { R x } B$ represents the thermal noise power with $\tau$ being the Boltzmann constant, and $T _ { R x }$ being the clear sky noise temperature of the receiver [25].

Therefore, the demand constraint is

$$
\frac {1}{M} \sum_ {t = 1} ^ {M} R _ {n} [ t ] \geq d _ {n}, \quad \forall n,\tag{3}
$$

which ensures that the average achievable rate within the M TSs is no less than the requested traffic demand of the n-th beam.

## B. Problem Formulation of Energy Minimization

We formulate a resource allocation problem to jointly optimize power allocation and beam illumination to minimize the total consumed energy while satisfying uneven beam demands. Therefore, the problem, denoted as ${ \mathcal P } _ { 0 } .$ , is formulated as

$$
\mathcal {P} _ {0} \left\{ \begin{array}{l l} \underset {p _ {n, t}} {\text { minimize }} & \sum_ {t = 1} ^ {M} \sum_ {n = 1} ^ {N} p _ {n, t} \\ \text { subject   to } & (C _ {1}): \frac {1}{M} \sum_ {t = 1} ^ {M} R _ {n} [ t ] \geq d _ {n}, \forall n, \\ & (C _ {2}): \sum_ {n = 1} ^ {N} x _ {n, t} \leq K, \forall t, \\ & (C _ {3}): p _ {n, t} \geq 0, \forall n, t, \\ & (C _ {4}): x _ {n, t} = \mathsf {s i g n} (p _ {n, t}), \forall n, t, \end{array} \right.
$$

where $R _ { n } [ t ]$ is defined by Eq. (2), and $\mathsf { s i g n } ( \cdot )$ is the sign function. The problem is subject to four constraints: $C _ { 1 }$ , the demand constraint, $C _ { 2 } .$ , the maximum number of simultaneously active beams, $C _ { 3 }$ , the non-negativity of $\begin{array} { r } { p _ { n , t } , } \end{array}$ and $C _ { 4 }$ , the binarization of $x _ { n , t }$ . Among these constraints, $C _ { 2 }$ is incroporated. Due to the mass limit of the satellite payload, the maximum number of simultaneously active beams should not exceed the number of digital RF chains, denoted as $K ( K \ \leq \ N )$ . The constraint is a key feature of BHbased SatCom systems, as it enables a significant reduction in satellite mass. $\mathcal { P } _ { 0 }$ is a non-convex mixed-integer programming problem, which poses significant challenges in finding a solution.

## III. PROBLEM REFORMULATION VIA MEAN FIELD THEORY

For a conventional approach to mixed integer programming problems, it first relaxes the binary variable $x _ { n , t }$ to be continuous and linearizes the demand constraint with respect to $p _ { n , t }$ . Subsequently, the variables are alternatively updated with iterations.

However, the variables of $\mathcal { P } _ { 0 }$ are coupled, making this typical approach less suitable. Furthermore, popular learning methods such as deep learning often require a large dataset for model training. Given the aforementioned challenges, properly addressing the strong coupling relationship between $p _ { n , t }$ and $x _ { n , t }$ is crucial for efficiently solving the problem $\mathcal { P } _ { 0 }$ To achieve this, we employ the Mean Field Theory (MFT) [21], [22] to decouple the power and beam activation indicators.

In the mean-field method, the mutual influence between random variables is replaced by an effective field, which acts independently on each random variable [21]. Considering that the power variable $p _ { n , t }$ serves dual functions — representing both the power value and potentially indicating the status of the beam at a given instance of TS— these variables are mutually influenced in the time domain via the demand constraint $C _ { 1 }$ To simplify the problem, we apply the Mean Field Theory method, which replaces the power vector variable with its average power across all beams. This is followed by replacing the indicator vector variable with its activation probability. We summarize the reformulation progress graphically in Fig. 1.

Specifically, suppose that we have obtained the optimal solution to $\mathcal { P } _ { 0 }$ , denoted by $( p _ { n , t } , x _ { n , t } ) , \forall n , t$ . We define $p _ { n }$ and $\rho _ { n }$ as the average power and activation probability, respectively, over the entire time window for beam n across all beams. The variable $\rho _ { n }$ represents the probability that beam n is activated during the time window of the optimal solution, and is defined as $\begin{array} { r } { \rho _ { n } = \frac { \sum _ { t = 1 } ^ { M } x _ { n , t } } { M } \in ( 0 , 1 ] } \end{array}$

Accordingly, the total energy consumption can be reformulated as the total expected consumed energy, $\rho ^ { T } \mathbf { p } \cdot \triangle T$ where $\rho ~ = ~ \left[ \rho _ { 1 } , \ldots , \rho _ { N } \right] ^ { T }$ and $\textbf { p } = \ [ p _ { 1 } , \dots , p _ { N } ] ^ { T }$ . The number of simultaneously active beams can be expressed as the expected number of active beams, $\rho ^ { T } \mathbf { 1 }$ . Regarding the demand constraint $C _ { 1 }$ , it can be reformulated to ensure the expected capacity meets its demand as follows.

$$
\rho_ {n} B \log_ {2} (1 + \frac {p _ {n} | H _ {n , n} | ^ {2}}{\sum_ {i \neq n} \rho_ {i} p _ {i} | H _ {i , n} | ^ {2} + \sigma_ {T} ^ {2}}) \geq d _ {n}, \forall n.\tag{4}
$$

which can be further rewritten as

$$
\rho_ {n} \geq f _ {n} (\boldsymbol {\rho}, \mathbf {p}) \triangleq \frac {d _ {n}}{B \log_ {2} (1 + \frac {p _ {n} | H _ {n , n} | ^ {2}}{\sum_ {i \neq n} \rho_ {i} p _ {i} | H _ {i , n} | ^ {2} + \sigma_ {T} ^ {2}})},   \forall n.\tag{5}
$$

Therefore, $\mathcal { P } _ { 0 }$ can be reformulated as

$$
\mathcal {P} _ {1} \left\{ \begin{array}{l l} \underset {\boldsymbol {\rho}, \mathbf {p}} {\text {minimize}} & \boldsymbol {\rho} ^ {T} \mathbf {p} \\ \text {subject to} & (\hat {C} _ {1}): \boldsymbol {\rho} \succeq \mathbf {f} (\boldsymbol {\rho}, \mathbf {p}), \\ & (\hat {C} _ {2}): \boldsymbol {\rho} ^ {T} \mathbf {1} \leq K, \\ & (\hat {C} _ {3}): \mathbf {p} \succ \mathbf {0}, \\ & (\hat {C} _ {4}): \mathbf {0} \prec \boldsymbol {\rho} \preceq \mathbf {1}, \end{array} \right.
$$

where $\begin{array} { r c l } { \mathbf { f } ( \pmb \rho , \mathbf { p } ) } & { = } & { [ f _ { 1 } ( \pmb \rho , \mathbf { p } ) , \dots , f _ { N } ( \pmb \rho , \mathbf { p } ) ] ^ { T } } \end{array}$ . The curled inequality symbol ⪰ (and its strict form $\succ )$ is used to denote a generalized component-wise inequality between vectors. The vectors 0 and 1 are the ones with all elements being 0 and 1, respectively.

Note that the solution of $\mathcal { P } _ { 1 }$ is in terms of activation probabilities of the N beams, which need to be converted into a discrete illumination pattern. This conversion method will be developed in Section V. In the next section, we will focus on solving $\mathcal { P } _ { 1 }$

## IV. FIRST-STAGE: PROBABILISTIC BEAM HOPPING SOLUTION

In this section, our focus is on solving the non-convex problem $\mathcal { P } _ { 1 }$ . The conventional approach might involve linearizing constraint $\hat { C } _ { 1 }$ first and then updating the two variables through iterations [18]. However, this approach often leads to performance loss due to the approximation error between the original and linearized versions and is typically time-consuming. In this work, we propose a novel method that optimally solves the problem. Briefly, we first prove that the fixed point satisfying $\boldsymbol { \rho } = \mathbf { f } ( \boldsymbol { \rho } , \mathbf { p } )$ is a necessary condition for the optimum of $\mathcal { P } _ { 1 }$ . Based on this necessary condition, the optimal power can be expressed as a function of the optimal activation probability. Consequently, the objective of the problem boils down to an inverse matrix optimization problem, which we have further demonstrated is equivalent to a convex problem.

## A. Necessary Condition for the Feasible Problem $\mathcal { P } _ { I }$

According to [26], a fixed point of a function is a point that the function maps to itself, i.e. $x = 1$ is a fixed point of the function $f ( x ) = x ^ { 2 }$ because $f ( 1 ) = 1$ . In nonlinear programming, the characteristics of the fixed point can be utilized to devise iterative methods for finding solutions [27]. The following theorem indicates that the solution to $\mathcal { P } _ { 1 }$ is a fixed point.

Theorem 1: Given d, H, and $K ,$ , the solution to the problem $\mathcal { P } _ { 1 } .$ , if it exists, is the fixed point of the equations: $\pmb { \rho } = \mathbf { f } ( \pmb { \rho } , \mathbf { p } )$ Proof: The proof is in Appendix A.

Theorem 1 illustrates the coupling relationship between power and activation probability. Intuitively, a change in demand for one beam can strongly affect the solutions of adjacent beams and, consequently, the entire system. This observation validates the theorem and leads to the following corollary.

Corollary 1: Denoting the relationship between the optimal activation probability $\rho$ and the optimal power p as $\mathbf { p } = \hat { \mathbf { f } } \left( \rho \right)$ the function $\hat { \mathbf { f } } \left( \cdot \right)$ is a one-to-one mapping.

![](images/524f54a375e76138371cfd37a5af505f63b4aa0e42fcd9fd2c9a163d996befca.jpg)  
(a)  
(b)  
(c)  
Fig. 1. The formulation and reformulation of the problem. (a) the original problem $\mathcal { P } _ { 0 } ;$ (b) the intermediate status of the problem conversion; (c) the reformulated problem $\mathcal { P } _ { 1 }$

Proof: Theorem 1 states that the fixed point is the necessary condition of the solution to the $\mathcal { P } _ { 1 }$ . Given the fixed point equation $\rho _ { n } = f _ { n } ( \pmb { \rho } , \mathbf { p } ) , \forall n$ , we can derive the followings.

$$
d _ {n} = \rho_ {n} B \log_ {2} (1 + \frac {p _ {n} | H _ {n , n} | ^ {2}}{\sum_ {i \neq n} \rho_ {i} p _ {i} | H _ {i , n} | ^ {2} + \sigma_ {T} ^ {2}})\tag{6a}
$$

$$
\Rightarrow p _ {n} = (2 ^ {\frac {d _ {n}}{B \rho_ {n}}} - 1) (\sum_ {i \neq n} \rho_ {i} p _ {i} \frac {| H _ {i , n} | ^ {2}}{| H _ {n , n} | ^ {2}} + \frac {\sigma_ {T} ^ {2}}{| H _ {n , n} | ^ {2}})\tag{6b}
$$

$$
\Rightarrow \rho_ {n} p _ {n} = \rho_ {n} (2 ^ {\frac {d _ {n}}{B \rho_ {n}}} - 1) (\sum_ {i \neq n} \rho_ {i} p _ {i} \frac {| H _ {i , n} | ^ {2}}{| H _ {n , n} | ^ {2}} + \frac {\sigma_ {T} ^ {2}}{| H _ {n , n} | ^ {2}})\tag{6c}
$$

$$
\Rightarrow \quad y _ {n} = g (\rho_ {n}) (\sum_ {i \neq n} y _ {i} A _ {i, n} + b _ {n})\tag{6d}
$$

where we denote matrix A with elements $A _ { n , n } = 0$ , and $\forall i \neq$ $\begin{array} { r } { n , A _ { i , n } = \frac { | H _ { i , n } | ^ { 2 } } { | H _ { n , n } | ^ { 2 } } ; b _ { n } = \frac { \sigma _ { T } ^ { 2 } } { | H _ { n , n } | ^ { 2 } } ; g ( \rho _ { n } ) = \rho _ { n } ( 2 ^ { \frac { d _ { n } } { B \rho _ { n } } } - 1 ) ; } \end{array}$ ; and $y _ { n } ~ = ~ \rho _ { n } p _ { n }$ , representing the consumed energy of the n-th beam.

According to (6d), we denote the vector of all beams’ consumed energies by $\mathbf { y } ~ = ~ \left[ y _ { 1 } , \ldots , y _ { N } \right] ^ { T }$ and establish its relationship with the vector $\rho$ compactly as follows:

$$
\mathbf {y} = (\mathbf {I} - \mathbf {G A}) ^ {- 1} \mathbf {G b}\tag{7a}
$$

$$
\Rightarrow \mathbf {p} = \operatorname{Diag} (\boldsymbol {\rho} ^ {- 1}) (\mathbf {I} - \mathbf {G A}) ^ {- 1} \mathbf {G b}\tag{7b}
$$

where $\mathbf { G } = \mathtt { D i a g } ( \mathbf { g } ( \pmb { \rho } ) )$ , and $\mathbf { g } ( \pmb { \rho } ) = [ g ( \rho _ { 1 } ) , \dots , g ( \rho _ { N } ) ] ^ { T }$ Di $\mathsf { a g } ( \mathbf { x } )$ denotes the diagonal matrix with diagonal elements given by vector x, and I is the identity matrix. Finally, b = $[ b _ { 1 } , \ldots , b _ { N } ] ^ { T }$

Eq. (7b) indicates that the relationship between the optimal power and the activation probability is a one-to-one mapping and thereby completes the proof.

Based on Eq. (7a), $\mathcal { P } _ { 1 }$ is equivalent to

$$
\mathcal {P} _ {2} \left\{ \begin{array}{l l} \underset {\boldsymbol {\rho}} {\text {minimize}} & \mathbf {1} ^ {T} (\mathbf {I} - \mathbf {G} (\boldsymbol {\rho}) \mathbf {A}) ^ {- 1} \mathbf {G} (\boldsymbol {\rho}) \mathbf {b} \\ \text {subject to} & (\hat {C} _ {2}): \boldsymbol {\rho} ^ {T} \mathbf {1} \leq K \\ & (\tilde {C} _ {3}): \sigma (\mathbf {G} (\boldsymbol {\rho}) \mathbf {A}) <   1 \\ & (\hat {C} _ {4}): \mathbf {0} \prec \boldsymbol {\rho} \preceq \mathbf {1} \end{array} \right.
$$

where $\mathbf { G } ( \pmb { \rho } ) = \mathtt { D i a g } ( \mathbf { g } ( \pmb { \rho } ) )$ is a function of $\rho$ and will be denoted as G for simplicity. $\sigma ( { \mathbf { X } } )$ denotes the spectral radius of the matrix X – the largest absolute eigenvalue of X.

The constraint ${ \tilde { C } } _ { 3 }$ in $\mathcal { P } _ { 2 }$ corresponds to the constraint $\hat { C } _ { 3 }$ in $\mathcal { P } _ { 1 }$ . Note that $\forall \pmb { \rho } \succ \mathbf { 0 }$ , there holds $\mathbf G \succ \mathbf 0$ . Additionally, $\mathbf { b } \ \succ \ \mathbf { 0 } , \mathbf { A } \ \succ \ \mathbf { 0 }$ for all times. According to Eq. (7b), given $\mathbfrho \mathbf { \Sigma } ^ { } \mathbf { \Sigma } ^ { } \mathbf { \Sigma } ^ { } \mathbf { \Sigma } ^ { } \mathbf { \Sigma } ^ { } \mathbf { \Sigma } ^ { } \mathbf { \Sigma } ^ { } \mathbf { \Sigma } ^ { } \mathbf { \Sigma } ^ { } \mathbf { \Sigma } ^ { } \mathbf { \Sigma } ^ { } \mathbf { \Sigma } ^ { } \mathbf { \Sigma } ^ { } \mathbf { \Sigma } ^ { } \mathbf { \Sigma } ^ { } \mathbf { \Sigma } ^ { } \mathbf { \Sigma } ^ { } \mathbf { \Sigma } ^ { } \mathbf { \Sigma } ^ { } \mathbf { \Sigma } ^ { } \mathbf { \Sigma } ^ { } \mathbf { \Sigma } ^ { } \mathbf { \Sigma } ^ { } \mathbf { } \Sigma ^ { } \mathbf { } \Sigma ^ { } \mathbf { } \Sigma ^ { } \mathbf { } \Sigma ^ { } \mathbf { } \Sigma  \mathbf { \Sigma } ^ { } \mathbf { } \mathbf { \Sigma } \mathbf { \Sigma } ^ { } \mathbf { } \mathbf { \Sigma } \mathbf { \Sigma } ^ { } \mathbf { } \mathbf { \Sigma } \mathbf { \Sigma } \mathbf { \Sigma } ^ { } \mathbf { } \mathbf { \Sigma } \mathbf { \Sigma } \mathbf { \Sigma } \mathbf { \Sigma } \mathbf { \Sigma } \mathbf { \Sigma } \mathbf { \Sigma } \mathbf { \Sigma } \mathbf { \Sigma } \mathbf { \Sigma } \mathbf { \Sigma } \mathbf { \Sigma } \mathbf \Sigma { } \mathbf \Sigma \Sigma \Sigma { } \mathbf \Sigma \Sigma \Sigma \Sigma \Sigma $ , the positivity of p is equivalent to the positivity of the matrix $( \mathbf { I } - \mathbf { G } \mathbf { A } ) ^ { - 1 }$ which is determined by the spectral radius of the matrix GA. The following Theorem 2 provides a detailed explanation.

Theorem 2: Given d, H and K, a feasible positive solution of the Eq. (7b) exists if and only if there exists a $\rho$ such that the spectral radius of the matrix GA is less than 1, i.e. $\sigma ( \mathbf { G A } ) < 1$

Proof: The proof is given by the [28, Theorem 1]. Theorem 2 establishes the necessary condition for the feasibility of the solution to $\mathcal { P } _ { 2 }$

## B. Convexity Analysis of Problem $\mathcal { P } _ { 2 }$

$\mathcal { P } _ { 2 }$ involves matrix inverse and spectral radius, making it challenging to solve in general. However, by analyzing and exploiting the special structures of the constraints and the objective function, we demonstrate that solving $\mathcal { P } _ { 2 }$ is equivalent to solving a convex problem. This insight paves the way for obtaining the global optimal solution to $\mathcal { P } _ { 1 }$

Lemma 1: Given $B , d ,$ the function $g ( z ) ~ = ~ z ( 2 ^ { \frac { d } { B z } } ~ - ~ 1 )$ is monotonically decreasing and convex in the domain $z \in$ $( 0 , + \infty )$

Proof: The proof is in Appendix B.

Lemma 2: Given H, d, the set $\begin{array} { r } { \mathcal { Y } = \{ \pmb { \rho } | \sigma ( \mathbf { G } \mathbf { A } ) \leq 1 , \mathbf { 0 } \preceq } \end{array}$ $\pmb { \rho } \preceq \mathbf { 1 } \}$ is convex.

Proof: The proof is in Appendix C.

In the proof presented in Appendix C, we define the condition to determine whether the given parameters H, d are reasonable. When given reasonable parameters, the set $\mathcal { V }$ is non-empty.

Theorem 3: The solution to $\mathcal { P } _ { 2 }$ is equivalent to the solution to a convex problem, which is given by

$$
\mathcal {P} _ {3}: \underset {\boldsymbol {\rho} \in \hat {\mathcal {Y}}} {\text { minimize }} L (\boldsymbol {\rho})\tag{8}
$$

![](images/d3c2334aa0da0053451fffefd214ca3790945026a36c6980b704934b93f0a763.jpg)  
Fig. 2. The feasible zone for $\mathcal { P } _ { 3 }$ is indicated by the yellow shading. $\mathtt { B y }$ increasing the parameter K from $K _ { 1 }$ to $K _ { 2 }$ , the previously infeasible problem becomes feasible.

where $\hat { \mathcal { V } } = \mathcal { V } \cap \{ \rho | \rho ^ { T } \mathbf { 1 } \leq K \}$ , and

$$
L (\boldsymbol {\rho}) = \left\{ \begin{array}{l l} \mathbf {1} ^ {T} (\mathbf {I} - \mathbf {G A}) ^ {- 1} \mathbf {G b} & \boldsymbol {\rho} \in \hat {\mathcal {Y}} \setminus \{\boldsymbol {\rho} | \sigma (\mathbf {G A}) = 1 \} \\ + \infty & \boldsymbol {\rho} \in \{\boldsymbol {\rho} | \sigma (\mathbf {G A}) = 1 \} \end{array} \right.\tag{9}
$$

Proof: The proof is in Appendix D.

Previously, we explored the problem theoretically. Next, we will graphically illustrate the potential characteristics of the optimum, providing the basis for mapping the statistical solution to the deterministic one in Section $\mathrm { v . }$

Lemma 3: Given reasonable d, $\mathbf { H } , \mathrm { i . e . } \mathcal { N } \neq \emptyset$ , the feasibility of $\mathcal { P } _ { 3 }$ depends on the parameter $K ,$ which represents the maximum number of active beams. If K is small, the problem may be infeasible. However, increasing $K$ may render an initially infeasible problem feasible.

Proof: The feasible set of $\mathcal { P } _ { 3 }$ is the intersection of two convex sets, i.e. $\mathrm { , } \hat { \mathcal { V } } = \mathcal { V } \cap \{ \rho | \rho ^ { T } \mathbf { 1 } \leq K \}$ , thus it is convex.

According to Lemma 2, given reasonable H, d, the set $\mathcal { V }$ is convex and non-empty. Therefore, whether the set $\hat { \mathcal { V } }$ is empty is determined by the parameter K. Additionally, for $\forall \pmb { \rho } _ { 1 } ~ \succeq$ $\pmb { \rho } _ { 2 }$ , it holds that $\mathbf { G } _ { 1 } \mathbf { A } \leq \mathbf { G } _ { 2 } \mathbf { A }$ (The symbol $\geq$ is defined in Appendix C). Consequently, based on [29, Corollary $1 . 5 \mathrm { p } { - } 2 7 ]$ we have $\sigma ( \mathbf { G } _ { 1 } \mathbf { A } ) \leq \sigma ( \mathbf { G } _ { 2 } \mathbf { A } )$

Based on these two characteristics, we illustrate how K affects the set $\hat { \mathcal { V } }$ using Fig. 2. As seen in the figure, the left side displays the N dimensions of the variable $\rho$ and the right side illustrates the slice of set $\hat { \mathcal { V } }$ cut by the plane determined by any two dimensions of $\rho , \mathrm { i . e . } \ \rho _ { i } O \rho _ { j } , \forall i \neq j$ Given reasonable d, H, the zone EAQBCD is non-empty, which denotes the slice of the set Y. The dashed curve $E A Q B C$ denotes the boundary on which $\sigma ( \mathbf { G A } ) = 1$ . The line AB denotes the boundary on which $\pmb { \rho } ^ { T } \mathbf { 1 } = K$ . The yellow shadow with its boundaries, i.e. AQBP, is the slice of the set $\hat { \mathcal { V } } ,$ which denotes the slice of the feasible zone cut.

When K is small, i.e. $K \ = \ K _ { 1 }$ , the zone $A Q B P$ is $\varnothing ,$ denoting the infeasibility of $\mathcal { P } _ { 3 }$ . However, by increasing K to $K _ { 2 }$ , the line $A B$ will move parallel to the direction of vector $\vec { O D }$ , which would result in the feasibility of the problem. Thereby, we complete the proof.

Lemma 4: The total consumed energy $L ( \rho )$ is monotonically decreasing with respect to the variable $\pmb { \rho } \in \hat { \mathcal { V } }$

Proof: The proof is in Appendix E.

Theorem 4: The system achieves minimal energy consumption when all available beams are active within the time window; furthermore, increasing the maximum number of simultaneously active beams further reduces the energy consumed.

Proof: The proof is in Appendix F.

Theorem 4 demonstrates that the solution to ${ \mathcal { P } } _ { 3 } ^ { } ,$ , if it exists, will be located on the boundary where $\rho ^ { T } \mathbf { 1 } \ = \ K$ . This theorem also suggests that increasing the maximum number of active beams reduces energy consumption. It is important to note that there is an inherent constraint on K, which must not exceed the total number of beams due to the satellite hardware constraints. Choosing an appropriate value for K is a complex task that involves considerations such as size, weight, power (SWaP), and the distribution of traffic demands. However, these considerations are beyond the scope of this paper.

## C. Iterative Optimization of Problem $\mathcal { P } _ { 3 }$

For solving ${ \mathcal { P } } _ { 3 } ,$ we will start by rewriting the spectral radius constraint using its equivalent expression. Then, we will develop a method based on Successive Convex Approximation (SCA) [30] to tackle the resulting problem.

In general, the SCA method addresses a complicated problem by iteratively approximating the function value. When the original problem is convex, SCA can find the global optimum [30]. The objective function can be expressed as

$$
L (\boldsymbol {\rho}) = \operatorname{Tr} \left\{\left(\mathbf {I} - \mathbf {G A}\right) ^ {- 1} \mathbf {G B} \right\}\tag{10}
$$

where $\mathbf { B } = \mathbf { b } \cdot \mathbf { 1 } ^ { T }$ , and Tr · represents the trace of the matrix. Given $\rho _ { 0 }$ and subsequently defining $\mathbf { G } _ { 0 } ~ = ~ \mathtt { D i a g } ( \mathbf { g } ( \pmb { \rho } _ { 0 } ) )$ , we approximate inverse matrix $( \mathbf { I } - \mathbf { G } \mathbf { A } ) ^ { - 1 }$ using its firstorder Taylor expansion with respect to the variable G [31]. This allows us to approximate the total consumed energy as follows: (at the bottom of the next two pages).

Since Ω is a diagonal matrix of positive elements, the function $y ( \mathbf { z } ) = \mathbf { z } ^ { T }$ Ωz is convex and non-decreasing when $\mathbf { z { \ } } \succ \mathbf { 0 } . \ \mathrm { A s }$ the function $g ( \rho )$ is convex, and following the composition rules outlined in [32], the composite function $L ( \rho | \rho _ { 0 } )$ with respect to the variable $\rho$ is also convex. Furthermore, according to [33], $\sigma ( \mathbf { X } ) ~ \leq ~ t$ is equivalent to $\sigma ( \mathbf { X } ) \leq t , \ \sigma ( - \mathbf { X } ) \leq t .$ , which is further equivalent to

$$
\left( \begin{array}{c c} t \mathbf {I} & \mathbf {X} \\ \mathbf {X} ^ {T} & t \mathbf {I} \end{array} \right) \succeq 0.\tag{11}
$$

By substituting the equivalent expression into the constraint $\sigma ( \mathbf { G A } ) \leq 1$ in ${ \mathcal { P } } _ { 3 } ^ { } ,$ , we obtain the subproblem to be solved at each SCA iteration as follows:

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
$\mathcal{P}_4\left\{ \begin{array}{ll}\underset {\boldsymbol{\rho}}{\mathrm{minimize}} &amp; L(\boldsymbol {\rho}|\boldsymbol {\rho}_0)\\ \mathrm{subject to} &amp; (\hat{C}_2):\boldsymbol {\rho}^T\mathbf{1}\leq K,\\  &amp; (\tilde{C}_3):\left( \begin{array}{ll}\mathbf{I} &amp; \mathrm{Diag}(\mathbf{g}(\boldsymbol {\rho}))\mathbf{A}\\ \mathbf{A}^T\mathrm{Diag}(\mathbf{g}(\boldsymbol {\rho})) &amp; \mathbf{I} \end{array} \right)\succeq 0,\\  &amp; (C_4):\mathbf{0}\preceq \boldsymbol {\rho}\preceq \mathbf{1}, \end{array} \right.$
</div>

which is convex and can be efficiently solved using CVX [34]. An overview of the proposed approach for solving $\mathcal { P } _ { 3 }$ is provided in Algorithm 1.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 1 Inverse Matrix Optimization
1: Initialization $\rho_0 = 1, K, \mathbf{A}, \mathbf{d}, \mathbf{H}, k = 0$
2: repeat
3: if $\sigma(\mathbf{G}_k \mathbf{A}) &lt; 1$ then
4: Set $k = k + 1$, Update $\Omega, \hat{\mathbf{b}}$
5: Solve $\rho_{k+1} = \arg \underset{\rho \in \hat{\mathcal{Y}}}{\text{minimize}} L(\rho | \rho_k)$
6: else
7: Return: Infeasible
8: end if
9: until $\frac{\|\rho_{k+1} - \rho_k\|_2}{\dim(\rho_k)} \leq 10^{-3}$
</div>

## D. Computational Complexity

The overall computational complexity of Algorithm 1 scales linearly with the number of outer loop iterations. Given $\rho _ { 0 } ,$ the non-symmetric exponential cone optimization of $\mathcal { P } _ { 4 }$ is solved using CVX [35] with an advanced solver, which employs a primal-dual interior point method with a worst-case computational complexity of $\mathcal { O } ( ( M N ) ^ { 3 } )$ [36], [37].

## V. SECOND-STAGE: STATISTIC-TO-DETERMINISTIC SOLUTION MAPPING

In this section, we first introduce the method to convert the acquired activation probability into discrete demands. Subsequently, we design the illumination pattern, where beam hopping latency is also considered.

## A. Conversion to Discrete Demands

Recall that in the previous section, we obtained the optimal beam activation probability and power. To implement this resource allocation solution in a satellite system, we still need to convert them into deterministic illumination operations. This involves selecting time slots for beam activation and assigning the corresponding power.

We present a rounding scheme that converts the continuous probability into discrete demand in the number of TS. According to Theorem 4, the optimum is located on the boundary where $\pmb { \rho } ^ { T } \mathbf { 1 } = K$ . Therefore, the rounding algorithm aims to find an integer point, i.e. the number of selected active TS for all beams, that is not only close to $M \rho$ but also sums up to MK. The rounding scheme is detailed in the Algorithm 2.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 2 Rounding
1: Input: $\pmb{\rho}^{\star}$, $M$, $K$
2: The lower bound of the demands $\hat{\mathbf{d}} = \lfloor \pmb{\rho}^{\star} \cdot M \rfloor$
3: The residual $\mathbf{o} = \pmb{\rho}^{\star} \cdot M - \hat{\mathbf{d}}$
4: Sort the residual $\mathbf{o}$ in descending order and find the index of its first $KM - \mathbf{1}^{T} \hat{\mathbf{d}}$ elements.
5: Modify the demands $\hat{\mathbf{d}}$ by adding 1 to the selected indexes of beams.
</div>

Recall that the relationship between the optimal power and the corresponding activation probability is a one-to-one mapping. Consequently, by applying the rounding algorithm, the power also needs to be modified given that the beam activation probability changes. Specifically, the modification is expressed as

$$
\hat {\rho} = \frac {\hat {\mathbf {d}}}{M}, \quad \hat {\mathbf {p}} = \mathrm{Diag} (\hat {\rho} ^ {- 1}) (\mathbf {I} - \hat {\mathbf {G}} \mathbf {A}) ^ {- 1} \hat {\mathbf {G}} \mathbf {b}\tag{13}
$$

where $\hat { \mathbf { d } }$ is the vector of converted discrete demands and $\hat { \mathbf { G } } = \mathrm { D i a g } ( \mathbf { g } ( \hat { \pmb { \rho } } ) )$

## B. Mapping to Deterministic Illumination Pattern

With the required power and discrete demand for all beams, the next step is to design the illumination pattern. This involves choosing specific TS from the entire time window to meet the required number of TS for each beam and assigning the necessary power to them. In a prior study [38], a heuristic method was proposed to randomly assign the demands while satisfying the constraints.

However, as discussed in Section III, the problem reformulation is based on the assumption that we have obtained the optimal solution. In other words, the activation probability denotes the probability of a beam being activated during the BH window of the optimal solution, which minimizes consumed energy while meeting the constraints. We follow the optimal assumption to design the deterministic solution $\scriptstyle x _ { n , t } .$ , ∀n, t. Given $( \hat { \bf p } , \hat { \pmb \rho } )$ , the consumed energy is determinate. In this context, we propose focusing on demand-matching performance while satisfying the constraint of a maximum number of active beams. Specifically, our proposed method penalizes the activation of any two beams simultaneously, aiming to minimize the total penalty while adhering to the constraints.

The penalty $\hat { \mathbf { P } } \in \mathbb { R } ^ { N \times N }$ defines the relative accumulated interference from one beam to the other. Specifically, the interference from the i-th beam to the j-th beam is defined as

$$
\hat {P} _ {i, j} = \frac {\iint_ {\mathbf {S _ {j}}} | H _ {i , k} | ^ {2} p _ {i} d x _ {k} d y _ {k}}{\iint_ {\mathbf {S _ {j}}} | H _ {j , k} | ^ {2} p _ {j} d x _ {k} d y _ {k}}\tag{14}
$$

where $( x _ { k } , y _ { k } )$ represents the longitude and latitude of user k which is in the beam $j ;$ and $\mathbf { S } _ { j }$ stands for the coverage of beam $j$ which is defined by the beam contour at −3dB from the maximum gain.

Moreover, the operator must also take into account the minimization of the beam-hopping latency when designing the illumination pattern in practice. In the context of the considered system, beam-hopping latency of the beam refers to the number of times the beam switches from on to off and from off to on in a given time window. Given the required number of active time slots for the beam within a specific time window, latency increases more when the frequency of the switch turning on and off is higher. This increase in latency is due to the multiple operations required across various layers, including but not limited to the physical and MAC layers, which result in additional time consumption.

Based on the above illustration, the goal to avoid the latency increase is equivalent to reducing the total number of switching times of the designed beam pattern, which can be expressed as

$$
\sum_ {n = 1} ^ {N} \sum_ {t = 1} ^ {M - 1} \parallel x _ {n, t} - x _ {n, t + 1} \parallel^ {2}\tag{15a}
$$

$$
= \sum_ {n = 1} ^ {N} \{2 \hat {d} _ {n} - x _ {n, 1} ^ {2} - x _ {n, M} ^ {2} - \sum_ {t = 1} ^ {M - 1} 2 x _ {n, t} x _ {n, t + 1} \}\tag{15b}
$$

$$
= - \mathbf {x} ^ {T} \tilde {\mathbf {P}} \mathbf {x} + \mathbf {C o n s t}\tag{15c}
$$

where $\mathbf { x } _ { t } = [ x _ { 1 , t } , \ldots , x _ { N , t } ] ^ { T }$ is the binary vector indicating the status of all beams at TS t, and $\mathbf { x } = [ \dot { \mathbf { x } } _ { 1 } ^ { T } , \hdots , \mathbf { x } _ { M } ^ { T } ] ^ { T }$ . The matrix P<sup>˜</sup> is characterized as a block tridiagonal matrix. When $M = 2$ and $M \geq 3$ , its expressions can be given respectively by

$$
\tilde {\mathbf {P}} = \left[ \begin{array}{c c} \mathbf {I} _ {N} & \mathbf {I} _ {N} \\ \mathbf {I} _ {N} & \mathbf {I} _ {N} \end{array} \right] _ {2 N \times 2 N}\tag{16a}
$$

$$
\tilde {\mathbf {P}} = \left[ \begin{array}{c c c c c c} \mathbf {I} _ {N} & \mathbf {I} _ {N} & \mathbf {0} _ {N} & \dots & \mathbf {0} _ {N} & \mathbf {0} _ {N} \\ \mathbf {I} _ {N} & \mathbf {0} _ {N} & \mathbf {I} _ {N} & \dots & \mathbf {0} _ {N} & \mathbf {0} _ {N} \\ \mathbf {0} _ {N} & \mathbf {I} _ {N} & \mathbf {0} _ {N} & \ddots & \vdots & \vdots \\ \vdots & \vdots & \ddots & \ddots & \mathbf {I} _ {N} & \mathbf {0} _ {N} \\ \mathbf {0} _ {N} & \mathbf {0} _ {N} & \dots & \mathbf {I} _ {N} & \mathbf {0} _ {N} & \mathbf {I} _ {N} \\ \mathbf {0} _ {N} & \mathbf {0} _ {N} & \dots & \mathbf {0} _ {N} & \mathbf {I} _ {N} & \mathbf {I} _ {N} \end{array} \right] _ {M N \times M N}\tag{16b}
$$

where ${ \mathbf { I } } _ { N }$ signifies the identity matrix and ${ \mathbf { 0 } } _ { N }$ represents the zero matrix, both of which are of dimensions $N \times N .$ 9

Therefore, the mapping problem is defined as follows:

$$
\mathcal {P} _ {m} \left\{ \begin{array}{l l} \underset {\mathbf {x}} {\text {minimize}} & \mathbf {x} ^ {T} (\mathbf {P} - \iota \tilde {\mathbf {P}}) \mathbf {x} \\ \text {subject to} & (C _ {5}): \mathbf {E} _ {t} \mathbf {x} \preceq K \cdot \mathbf {1} _ {M} \\ & (C _ {6}): \mathbf {E} _ {b} \mathbf {x} = \hat {\mathbf {d}} \\ & (C _ {7}): \mathbf {x} \in \{0, 1 \} ^ {M N} \end{array} \right.
$$

where $\mathbf { P } ~ = ~ \mathbb { D } \mathrm { i } \mathsf { a g } ( \hat { \mathbf { P } } , \ldots , \hat { \mathbf { P } } ) ~ \in ~ \mathbb { R } ^ { M N \times M N }$ is the block diagonal penalty matrix and ι is the trade-off factor between the interference penalty and the operation cost.

The matrix $\begin{array} { l l l } { \mathbf { E } _ { t } } & { = } & { \mathbf { I } _ { M } \otimes \mathbf { 1 } _ { N } ^ { T } } \end{array}$ serves as the selective matrix, with each row selecting all the active beams at TS t, where $\otimes$ denotes the Kronecker product; and ${ \bf 1 } _ { N }$ denotes a column vector of dimension N with all elements equal to 1. Additionally, $\mathbf { E } _ { b } = \mathbf { 1 } _ { M } ^ { T } \otimes \mathbf { I } _ { N }$ is another selective matrix, with each row selecting all the active TS for the beam. Lastly, d<sup>ˆ</sup> is the converted discrete demands in terms of the number of TS. $\mathcal { P } _ { m }$ is a binary quadratic programming (BQP) task, efficiently addressed using the multiplier penalty and majorization-minimization (MPMM) method proposed in our previous work [14].

In summary, Fig. 3 illustrates the procedures of the proposed framework. Given the request demands d, the framework provides the designed illumination pattern x and the corresponding power of beams $\hat { \bf p }$ such that the provided capacity c matches the demands as closely as possible. The preprocessing demand compensation part will be explained in Section VI-C.

## VI. NUMERICAL RESULTS

In this section, we conduct various simulations to evaluate the proposed framework. First, we demonstrate the influence of system parameters on the final performance. Specifically, we show the convergence of the proposed solving method and validate the theoretical findings. Second, the ideal capacity given by the Shannon formula [39] is undermined in practical implementations, we propose a preprocessing scheme to compensate in advance the difference between the ideal and practical capacities. Third, we analyze the impact of different latency trade-off factors on systemlevel performance. Lastly, to assess the performance of the proposed framework, we compare it with state-of-the-art alternatives in terms of energy consumption and demandmatching performance, also providing computational time complexity.

## A. Simulation Setup

The parameter settings of the GEO satellite are summarized in TABLE II. The traffic demands of all beams are randomly generated and follow a uniform distribution between 400r and 1500r (Mbps), that is, $4 0 0 r \leq d _ { n } \leq 1 5 0 0 r$ ∀n. Herein r stands for the demand density factor, selected from the set {0.1, 0.2, 0.3, 0.4, 0.5}. For each selected r, 50 demand instances are generated for testing. A single user in the beam center is assumed. To the best of our knowledge, the method described in [14] represents the state-of-the-art and is thus

$$
\begin{array}{r l} & L (\boldsymbol {\rho} | \boldsymbol {\rho} _ {0}) \approx \mathrm{Tr} \{\underbrace {(\mathbf {I} - \mathbf {G} _ {0} \mathbf {A}) ^ {- 1}} _ {\mathbf {T}} \mathbf {G B} + (\mathbf {I} - \mathbf {G} _ {0} \mathbf {A}) ^ {- 1} \mathbf {A} (\mathbf {I} - \mathbf {G} _ {0} \mathbf {A}) ^ {- 1} \mathbf {G B} (\mathbf {G} - \mathbf {G} _ {0}) \} \\ & \qquad = \mathbf {g} ^ {T} (\boldsymbol {\rho}) \underbrace {\mathrm{Diag} (\mathbf {1} ^ {T} \mathbf {T A T B})} _ {\boldsymbol {\Omega}} \mathbf {g} (\boldsymbol {\rho}) + \underbrace {[ \mathbf {1} ^ {T} \mathbf {T B} - \mathbf {1} ^ {T} \mathbf {T A T G} _ {0} \mathbf {B} ]} _ {\hat {\mathbf {b}} ^ {T}} \mathbf {g} (\boldsymbol {\rho}) = \mathbf {g} ^ {T} (\boldsymbol {\rho}) \boldsymbol {\Omega} \mathbf {g} (\boldsymbol {\rho}) + \mathbf {g} ^ {T} (\boldsymbol {\rho}) \hat {\mathbf {b}} ^ {T}. \end{array}\tag{12a}
$$

(12b)

![](images/19e6aea1e6e425df5365c5cb41c9182b7252588ce9319c2e5cd7ed226c105d8a.jpg)  
Fig. 3. The proposed framework.

TABLE II  
SUMMARY OF SYSTEM PARAMETERS

<table><tr><td>Satellite orbit</td><td>13°E (GEO)</td></tr><tr><td>Additional payload loss</td><td>2 dB</td></tr><tr><td>Number of virtual beams (N)</td><td>67</td></tr><tr><td>Beam radiation pattern ( $G_{n}^{Tx}(x_{k},y_{k})e^{j\phi_{n,k}}$ )</td><td>Provided by ESA</td></tr><tr><td>Downlink carrier frequency</td><td>19.5 GHz</td></tr><tr><td>User link bandwidth, (B)</td><td>500 MHz</td></tr><tr><td>Roll-off factor</td><td>20%</td></tr><tr><td>Temperature</td><td>50 K</td></tr><tr><td>Number of TSs (M)</td><td>20</td></tr></table>

![](images/593585d9c96d398e8d46aa4828c614000ae48f1a4bb29104aeead607051209ad.jpg)  
Fig. 4. The convergence of the proposed method. The maximal number of simultaneously active beams $K = 2 { \bar { 6 } } .$ , and consumed energy is calculated by 10 log $1 0 ( \rho ^ { T } \mathbf { p } )$

chosen as the baseline. For the baseline, we set the power of each beam as 60 W with 3 dB output back-off (OBO).<sup>1</sup> Unless stated otherwise, all the parameter settings are applied to simulations.

## B. Performance of the Proposed Method

1) Convergence of Algorithm 1: Fig. 4 shows the convergence of the proposed Inverse Matrix Optimization Algorithm 1 at different demand densities. As observed, the algorithm converges to the optimum within approximately two to three iterations across all demand densities. We set the initial point to $\begin{array} { r l r } { \rho _ { 0 } } & { { } = } & { { \bf 1 } } \end{array}$ , representing the largest value of $\rho ,$ which results in the minimal objective value and the spectral radius of the matrix. However, this initial point falls outside the feasible zone unless K = N. Consequently, the consumed energy initially increases due to the objective function’s monotonically decreasing nature.

TABLE III  
INFLUENCE OF K ON ENERGY

<table><tr><td></td><td>r = 0.1</td><td>r = 0.2</td><td>r = 0.3</td><td>r = 0.4</td><td>r = 0.5</td></tr><tr><td>K = 10</td><td>14.89</td><td>24.43</td><td>NaN</td><td>NaN</td><td>NaN</td></tr><tr><td>K = 15</td><td>13.69</td><td>20.34</td><td>27.46</td><td>NaN</td><td>NaN</td></tr><tr><td>K = 20</td><td>13.12</td><td>18.77</td><td>23.43</td><td>39.74</td><td>NaN</td></tr><tr><td>K = 25</td><td>12.80</td><td>17.91</td><td>21.71</td><td>27.87</td><td>NaN</td></tr><tr><td>K = 30</td><td>12.58</td><td>17.37</td><td>20.72</td><td>25.34</td><td>30.80</td></tr><tr><td>K = 35</td><td>12.43</td><td>17.00</td><td>20.07</td><td>23.96</td><td>27.55</td></tr><tr><td>K = 40</td><td>12.32</td><td>16.73</td><td>19.60</td><td>23.07</td><td>25.93</td></tr><tr><td>K = 45</td><td>12.23</td><td>16.52</td><td>19.25</td><td>22.44</td><td>24.90</td></tr><tr><td>K = 50</td><td>12.16</td><td>16.36</td><td>19.00</td><td>21.97</td><td>24.21</td></tr></table>

1 NaN represents that there is no optimal solution in the case.  
2 The energy is given by 10 log $1 0 \hat { ( } \rho ^ { T } \mathbf { p } )$

TABLE IV  
INFLUENCE OF K ON SPECTRAL RADIUS

<table><tr><td></td><td>r = 0.1</td><td>r = 0.2</td><td>r = 0.3</td><td>r = 0.4</td><td>r = 0.5</td></tr><tr><td>K = 10</td><td>0.097</td><td>0.477</td><td>NaN</td><td>NaN</td><td>NaN</td></tr><tr><td>K = 15</td><td>0.075</td><td>0.265</td><td>0.644</td><td>NaN</td><td>NaN</td></tr><tr><td>K = 20</td><td>0.066</td><td>0.201</td><td>0.417</td><td>0.970</td><td>NaN</td></tr><tr><td>K = 25</td><td>0.062</td><td>0.171</td><td>0.326</td><td>0.669</td><td>NaN</td></tr><tr><td>K = 30</td><td>0.059</td><td>0.155</td><td>0.278</td><td>0.530</td><td>0.801</td></tr><tr><td>K = 35</td><td>0.057</td><td>0.144</td><td>0.249</td><td>0.452</td><td>0.655</td></tr><tr><td>K = 40</td><td>0.056</td><td>0.136</td><td>0.230</td><td>0.402</td><td>0.567</td></tr><tr><td>K = 45</td><td>0.055</td><td>0.131</td><td>0.216</td><td>0.369</td><td>0.511</td></tr><tr><td>K = 50</td><td>0.054</td><td>0.128</td><td>0.207</td><td>0.346</td><td>0.474</td></tr></table>

1 NaN represents that there is no optimal solution in the case.  
2 The spectral radius is $\sigma ( \mathbf { G A } )$ of the optimal solution.

2) Impact of the Maximum Number of Simultaneously Active Beams: TABLE III and IV illustrate the influence of the maximum number of simultaneously active beams, denoted as $K ,$ , on the total consumed energy and the corresponding optimal spectral radius of the matrix GA, respectively.

![](images/94ea82328fed66a222afb44e2c03494497b69ce2d6ba1c78f9a08c0d74caea8f.jpg)  
Fig. 5. Density distribution of parameters of an instance. The demand density is at r = 0.3.

The results yield the following findings and corresponding analysis: As shown in TABLE III, the total consumed energy decreases with an increase in the maximum number of simultaneously active beams across all demand densities. This observation validates Theorem 4. Furthermore, we confirm Lemma 3. Specifically, $\mathcal { P } _ { 3 }$ becomes feasible when the value of K surpasses a certain threshold. For instance, at a demand density of $r = 0 . 4 , \mathcal { P } _ { 3 }$ is infeasible with the initially set $K ,$ but becomes feasible when K is increased to 20. Lastly, comparing TABLE III with TABLE IV, we find that energy consumption has a positive correlation with the spectral radius of the matrix.

3) Correlation Among Parameters Density Distribution: We define the parameter density distribution as the normalized distribution of the parameter of the beam across all beams. Fig. 5 intuitively demonstrates the correlation among the density distribution of parameters such as demands, power, activation probability, and consumed energy.

Initially, the given demands are decomposed into power and activation probability with the proposed framework. Subsequently, the consumed energy can be calculated by multiplying the power by the activation probability. As expected, the resulting energy density distribution has great similarity with the given demands density distribution, which validates our proposed framework. Surprisingly, we also find that the probability density distribution has a positive correlation with that of the demands, which suggests an efficient heuristic approach to allocate the limited maximal number of simultaneously active beams.

## C. Demand Precompensation

As illustrated in Fig. 3, the proposed two-stage framework aims to design power pˆ and illumination pattern x for the satellite communication system such that the satellite’s capacities (outputs, c) for the ground users match correspondingly the required traffic demands (inputs, d) of these users. In the first stage of the proposed framework, the formulated problem is conditioned on the Shannon Formula, which indicates that the capacity y and the SINR (x) are related by $y = \log _ { 2 } ( 1 + x )$ as shown in the blue curve in Fig. 6(a).

![](images/ada2d752c6e71856ed3482df07c16a5d9e0d431df627f31823a2628ef21f89b5.jpg)

(a)  
![](images/f95835e834ec1dd931910ea25e4a36fca5f3342ab9bc4d4fca36ce175b7d171b.jpg)  
(b)  
Fig. 6. The comparison between Shannon and DVB-S2X standard in terms of spectral efficiency. (a) the spectral efficiency of DVB-S2X standard and Shannon capacity; (b) the ratio of DVB-S2X standard output to Shannon capacity.

However, in practice, the operator modulates the signal based on the range of the SINR following the DVB-S2X standard [23] when transmitting the information. Due to these modulations, there is a gap between the Shannon capacity and the DVB-S2X actual output, as seen clearly in Fig. 6(a). Taking a step further, we plot the ratio of DVB-S2X output to Shannon capacity along with SINR, which is the blue curve in Fig. 6(b). It is observed that the information transmission can be conducted well only when the SINR exceeds a particular level. Specifically, when the SINR exceeds 5 dB, the observed ratio surpasses 0.8. However, as long as the ratio is not 1, there is always a transmission loss systematically.

To compensate for the gap, a straightforward approach is to increase the input demands. This adjustment can be expressed as $\tilde { \mathbf { d } } = \mathbf { d } / \epsilon ,$ , where ϵ is the chosen compensation coefficient. With a smaller coefficient, the required demands become higher, resulting in increased energy consumption.

For performance comparison of energy consumption and demand-matching, we choose three different coefficients. The performance metric of energy ratio is defined as

$$
\mathrm{ER} _ {1} = \frac {\pmb {\rho} _ {\epsilon} ^ {\star T} \mathbf {p} _ {\epsilon} ^ {\star}}{\pmb {\rho} _ {1} ^ {\star T} \mathbf {p} _ {1} ^ {\star}}\tag{17}
$$

where $\rho _ { 1 } ^ { \star }$ and $\mathbf { p } _ { 1 } ^ { \star }$ are the optimal solutions to $\mathcal { P } _ { 3 } ; ~ \boldsymbol { \rho } _ { \epsilon } ^ { \star }$ and $\mathbf { p } _ { \epsilon } ^ { \star }$ are the compensated ones with the parameter ϵ. While the performance metric of demand matching is illustrated by the cumulative distribution function (CDF) of the ratio of the provided capacity to the required demand (C/D) of the beam.

![](images/1f8aa64ce8995211c64f98fa34ca992f22d211f6d34cf36da3b1e46eae049b72.jpg)

(a)  
![](images/19f729e34395f48b99883029c2c1f1cb7d2b60731db240f2501bd2d92df07817.jpg)  
(b)  
Fig. 7. Performance comparison with different compensation coefficients for the experiment on 50 instance with r = 0.3 and the value of K decided via the baseline [14]. (a) energy consumption performance; (b) demand matching performance.

In Fig. 7(a), the performance of energy ratio is provided. It is observed that the proposed system would necessitate approximately 2.2 times the energy of the ideal system when $\epsilon = 0 . 8 0$ , whereas it is around 1.8 times when $\epsilon = 0 . 8 4$

Fig. 7(b) demonstrates demand matching performance with different compensation coefficients. The red dashed line indicates the ideal situation where the provided capacity perfectly matches the demand for all beams. It is observed that when $\epsilon = 0 . 8 0$ , the demands of almost all beams are satisfied. However, with $\epsilon = 0 . 8 4$ , more than 10% of the beams remain unsatisfied. Additionally, at $\epsilon = 0 . 8 2$ , less than 5% of the beams are unsatisfied, with the satisfaction ratio ranging between 0.95 and 1. Based on the performance metrics shown in Fig. 7, we conclude that the selection of ϵ represents a trade-off between energy consumption and demand-matching performance. For all subsequent simulations, we will use $\epsilon = 0 . 8 2$

## D. Influence on Latency Trade-off Factor

Fig. 8 demonstrates the influence of the trade-off factor ι on the BH pattern design. Fig. 8(a) examines its impact of three factors on total latency at a demand density $r = 0 . 3$ across 50 instances. It is shown a significant reduction in latency when the trade-off factor exceeds 0. Moreover, as expected, the larger the factor, the lower the latency. Fig. 8(b) highlights the corresponding demand-matching performance. It is evident that, despite a latency penalty, all three curves of the demandmatching ratio fall within the range of 0.95 and 1.15, demonstrating the superior demand-matching performance of the proposed method. Additionally, as expected, the curve without latency penalties outperforms the latency-penalized curves. Specifically, fewer than 3% of the beams represented by the non-latency-penalized curve fail to meet the criteria, compared to over 6% of the beams depicted by the latencypenalized curve.

![](images/24bc981a9d69c917a298e1cb5478edff2a1508d250f63ed3e7b5207405a20810.jpg)

(a)  
![](images/6bc2ddc382318ef327709bedc050c59cb680400e3bf83be90ee38d21e334568b.jpg)  
(b)  
Fig. 8. The influence of trade-off factor on the performance. The demand density is at $r \ = \ 0 . 3 .$ (a) the total latency per instance; (b) the demand matching ratio per beam.

## E. Designed Illumination Pattern

Fig. 9 shows an example of an illumination pattern designed by the proposed method at a particular demand instance obtained by $r \ = \ 0 . 3$ . In Fig. 9(a), the white block refers to the corresponding active beams while the dark ones are passive. Moreover, the beam pattern corresponding to the first TS of the illumination pattern is illustrated in Fig. 9(b), where the green circle refers to the illuminated spot-beam.

## F. Influence of Length of Time Window

The influence of the length of time window on the performance is also provided. We define the energy consumption

TABLE V  
PERFORMANCE COMPARISON ON RESOURCE ALLOCATION FAIRNESS AND TOTAL CONSUMED ENERGY

<table><tr><td></td><td>Number of Variables</td><td>200</td><td>400</td><td>600</td><td>800</td><td>1000</td><td>1200</td><td>1340</td></tr><tr><td rowspan="2">Jain&#x27;s Fairness Index</td><td>Proposed</td><td>0.9994</td><td>0.9992</td><td>0.9992</td><td>0.9992</td><td>0.9991</td><td>0.9991</td><td>0.9990</td></tr><tr><td>Baseline</td><td>0.9898</td><td>0.9904</td><td>0.9909</td><td>0.9920</td><td>0.9925</td><td>0.9930</td><td>0.9922</td></tr><tr><td rowspan="3">Consumed Energy</td><td>Mean</td><td>0.5119</td><td>0.6333</td><td>0.6159</td><td>0.6444</td><td>0.6647</td><td>0.6739</td><td>0.6766</td></tr><tr><td>Min</td><td>0.3744</td><td>0.4839</td><td>0.5295</td><td>0.5608</td><td>0.5730</td><td>0.6125</td><td>0.6073</td></tr><tr><td>Max</td><td>0.7931</td><td>0.8026</td><td>0.7801</td><td>0.7535</td><td>0.7564</td><td>0.7602</td><td>0.7583</td></tr></table>

a "Consumed Energy" denotes the ratio of energy consumption of the proposed framework to that of the baseline.

![](images/08a39bfdfc3b7e44b3cea4bccdf27b183028e2f5a3ef4d8638687698b6453231.jpg)

(a)  
![](images/2fa10e5c3dd791972f00533db091461bb6850c33e1d456ec0edf28f0e93cfc45.jpg)  
(b)  
Fig. 9. The designed illumination pattern. (a) illumination pattern; (b) the specific beam pattern at one TS.

performance metric as

$$
\mathrm{ER} _ {2} = \frac {\hat {\rho} ^ {T} \hat {\mathbf {p}}}{\rho^ {\star T} \mathbf {p} ^ {\star}}\tag{18}
$$

where $\rho ^ { \star }$ and $\mathbf { p } ^ { \star }$ denotes the optimal solution to ${ \mathcal { P } } _ { 3 } ,$ , and $\hat { \pmb \rho }$ and pˆ are the modified solutions obtained after rounding, defined by Eq. (13).

In Fig. 10(a), we can find that the higher the number of time slots (M) in the time window, the closer the distance between the approximated solution and the optimum. For instance, when M is small, i.e. $\begin{array} { r l r } { M } & { { } = } & { 1 0 . } \end{array}$ , the total consumed energy increases by a maximum of 8% compared to the optimum. However, when M exceeds 20, the extra required energy stabilizes at less than 1.5% of the optimum. Notably, this amount drops to less than 0.5% when M exceeds 40. Fig. 10(b) illustrates the demand-matching performance. As observed in the figure, almost 10% of beams are not satisfied when $M = 1 0$ , but more than 97% of beams are satisfied when M exceeds 20. Furthermore, the higher the M is, the better the demand-matching performance.

![](images/133925d56c72030e505be7a36415546778ea0a66fbb5cd9071486ba6d80ddedc.jpg)

(a)  
![](images/ac6570ece49236bffecc7c6b483b327f888e1261e51fde88c008af24cd06ef15.jpg)  
(b)  
Fig. 10. The influence of M on the performance for the experiments on 50 instances with $r = 0 . 3 , K = 2 1$ and ϵ = 0.82. (a) the energy consumption ratio; (b) the demand matching.

## G. Comparison With the Baseline on Energy Efficiency and Demand Matching

Fig. 11 demonstrates the performance comparison with the baseline on energy consumption and demand matching across three different demand densities. The performance metric of energy consumption is $\mathrm { E R _ { 2 } }$ defined by Eq. (18) and the demand matching is by illustrating the CDF of the ratio of the provided capacity to the required demand of the beam. To ensure a fair comparison, both methods are constrained by the same value of K, determined by the method in baseline.

The left-hand side of the figures depict the energy consumption performance. It is evident that the baseline method incurs significantly higher energy costs in all instances, amounting to approximately 2.5 times, 1.5 times, and 1.2 times the energy consumed by the proposed framework at demand densities $\begin{array} { r c l } { r } & { = } & { 0 . 1 , 0 . 3 , 0 . 5 } \end{array}$ , respectively. The right-hand side figures illustrate the demand-matching performance. Although the baseline successfully fulfills the requirements for nearly all beams, it tends to exceed the necessary capacity. In contrast, the proposed method demonstrates greater stability in its performance. The demand-matching ratio generally falls within the range of 0.95 to 1.1 across all demand densities.

![](images/990340a73cc26503d42e15733a8e03ba2ac1e014b7812ec96ae5b8ffd218f380.jpg)  
(a) $r = 0 . 1$

![](images/b2a7e110e77bf1bcb2f591a979666a5ea571437a71f672c01d4afc96bbb51fcf.jpg)

![](images/ba239e70a2c8b1bc0afb9bfe6867fab52eff6d7e31417905743a26bf578ed4bb.jpg)

(b) $r = 0 . 1$  
(c) $r = 0 . 3$  
![](images/338ebaaf2068b028283ae84fe09df9d06d0df0c140ada07c45abe329607e8219.jpg)  
(d) $r = 0 . 3$

![](images/28a92a3c6d9464e59935af1ead401cfd90187cab8c3ec18dc1b91630c4b894e7.jpg)  
(e) r = 0.5

![](images/ca82509d255a8c62096eba1877215f6c392dcc668b91a483dad778309cf15738.jpg)  
(f) $r = 0 . 5$  
Fig. 11. The performance comparison between the proposed method with the baseline.

## H. Comparison With Baseline on Computational Complexity

Fig. 12 presents the time consumption of the proposed framework relative to the baseline at the different number of variables. The y-axis value is the ratio of the time consumption of the proposed framework to that of the baseline, which is averaged over 50 instances at $r = 0 . 3 , \ M = 2 0$ . The number of variables is MN, where $N \in \{ 1 0 , 2 0 , 3 0 , 4 0 , 5 0 , 6 0 , 6 7 \}$ is the number of beams and M is the number of TS in the time window. The convergence conditions of the iterative algorithms are given by $\frac { \| \mathbf { x } _ { k + 1 } - \mathbf { x } _ { k } \| _ { 2 } } { \mathrm { d i m } ( \mathbf { x } _ { k } ) } \leq 1 0 ^ { - 3 }$ , where dim(x) denotes the dimension of the vector x.

![](images/8643bfba33a036f7a0eb670193e6f4765ad9455ab8fda9ae32abe0d039032e54.jpg)  
Fig. 12. The relative time-consumption comparison.

We also provide Table V, which compares the system performances of the proposed framework and the baseline. The Jain’s Fairness Index is used to measure the satisfaction coverage of the users’ demands and is defined as $f ( \mathbf { y } ) =$ $\frac { ( \sum _ { i } \breve { y } _ { i } ) ^ { 2 } } { \mathsf { d i m } ( \mathbf { y } ) \sum _ { i } y _ { i } ^ { 2 } ) }$ , where the merit function $\begin{array} { l c l } { y _ { i } } & { = } & { { \frac { c _ { i } } { d _ { i } } } } \end{array}$ is the ratio of the provided capacity to the request traffic demand of the beam [40]. The higher the index is, the better the scheme of the resource allocation would be. In addition, statistical parameters for the energy consumption ratio of the proposed framework to that of the baseline across 50 instances are also provided. Based on the results, we can see that, although the running time of the proposed framework is around 1.3 times that of the baseline, the system gets a notable performance improvement. Specifically, the proposed solution consumes only 65% of the energy by the baseline while still providing slightly better demand-matching performance.

## VII. CONCLUSION

In this paper, we propose a novel two-stage framework for optimizing energy consumption through the joint design of power and time slot allocation. The framework is designed to achieve optimal performance by addressing various challenges. In the first stage, we utilize mean-field theory to extract the activation probability and reformulate the mathematical model into an inverse matrix optimization problem. This reformulation enables us to convert the problem into a convex form, which has been thoughtfully analyzed and solved efficiently using a proposed iterative method. In the second stage, we employ the MPMM method to map the activation probability into the illumination pattern. Additionally, we introduce a compensation method to mitigate the performance loss resulting from the discrepancy between practical adaptive coding modulation and the ideal Shannon formula. Overall, this step yields a deterministic and practical solution for the considered beam-hopping satellite system. To validate our theoretical findings, we conduct numerical simulations. The results demonstrate that our proposed method surpasses the benchmark in terms of energy consumption and demand-matching performance.

## APPENDIX A

Proof: Given d, H, and K, assume that the optimal solution to $\mathcal { P } _ { 1 }$ is $( \rho ^ { \star } , \mathbf { p } ^ { \star } )$ . Consequently, this solution satisfies the demand constraint $\hat { C } _ { 2 }$

Suppose $( \rho ^ { \star } , \mathbf { p } ^ { \star } )$ is not the fixed point, taking into account that it is the solution to the problem into account, then there ∃n such that $\begin{array} { r l r } { \rho _ { n } ^ { \star } } & { { } > } & { f _ { n } ( \rho ^ { \star } , \mathbf { p } ^ { \star } ) } \end{array}$ and $\rho _ { i } ^ { \star } \quad \geq$ $f _ { i } ( \pmb { \rho } ^ { \star } , \mathbf { p } ^ { \star } )$ $\forall i \ne n$ . Consequently, there exists another point $( \hat { \rho } , \mathbf { p } ^ { \star } )$ such that $\begin{array} { r l r } { \hat { \rho } _ { n } } & { { } = } & { f _ { n } ( \pmb { \rho } ^ { \star } , \mathbf { p } ^ { \star } ) } \end{array}$ and $\begin{array} { r l } { \hat { \rho } _ { i } } & { { } = } \end{array}$ $\rho _ { i } ^ { \star } , ~ \forall i ~ \neq ~ n$ . Subsequently, according to the definition at Eq. (5), there would have $\hat { \rho } _ { i } > f _ { i } ( \hat { \rho } , \mathbf { p } ) , \forall i \neq n$ which proves that it is the feasible solution to the problem. Moreover, it consumes less energy than the supposed optimal solution, which contradicts the optimal assumption. Thus the optimal solution to $\mathcal { P } _ { 1 }$ should be the fixed point of the equations.

## APPENDIX B

Proof: The first-order and second-order derivatives of the function $g ( z )$ are given by $\begin{array} { r } { g ^ { \prime } ( z ) = 2 ^ { \frac { d } { B z } } ( 1 - \frac { d \ln { 2 } } { B z } ) - 1 } \end{array}$ and $\begin{array} { r } { g ^ { \prime \prime } ( z ) = \frac { 1 } { z ^ { 3 } } \frac { ( d \ln 2 ) ^ { 2 } } { B ^ { 2 } } 2 ^ { \frac { d } { B z } } } \end{array}$ respectively. There always holds that $g ^ { \prime \prime } ( z ) > 0 , \forall z > 0 .$ so the first-order derivative of the function is monotonically increasing on the zone $( 0 , + \infty )$ . Taking $g ^ { \prime } ( + \infty ) = 0$ into account, we would have $g ^ { \prime } ( z ) < 0 , \forall z > 0$ and thereby completes the proof. ■

## APPENDIX C

Proof: We define the given parameters are reasonable if the minimal spectral radius of the matrix is no greater than 1. If the condition is not met, the parameters are irreasonable. When given irreasonable parameters H, d, the set is empty, i.e. $\mathscr { y } = \emptyset$ , thus it is convex. In the following, we will first give the condition to check if the given parameters are reasonable, and then prove the convexity of the set when given reasonable parameters.

Firstly, we define $\textbf { A } \geq \textbf { B }$ if $A _ { i , j } ~ \geq ~ B _ { i , j } , ~ \forall i , j .$ , and $\mathbf A > \mathbf B$ if $\mathbf A \ge \mathbf B$ , A ̸= B. According to [29, Corollary 1.5 on $\mathrm { p } . 2 7 ]$ , given matrix $\mathbf { A } , \mathbf { B } ,$ if $\mathbf { A } > \mathbf { B } > \mathbf { 0 } ,$ there would have $\sigma ( \mathbf { A } ) > \sigma ( \mathbf { B } )$ , where 0 is the matrix all of whose elements are 0. Moreover, based on the Lemma 4, the function $g ( z )$ is monotonically decreasing, thus the minimal spectral radius of the matrix $\mathbf { G A } = \mathbb { D i a g } ( \mathbf { g } ( \pmb { \rho } ) ) \mathbf { A }$ is at the point $\pmb { \rho } = \mathbf { 1 }$ as ${ \mathbf { 1 } } \succeq \rho \in \mathcal { V }$ . According to the previous definition, the condition is to check if the spectral radius of the matrix $\mathtt { D i a g } ( \mathbf { g } ( \mathbf { 1 } ) ) \mathbf { A }$ is less than 1.

Secondly, when given reasonable parameters, the set Y is non-empty. Suppose $\rho _ { 1 } , \rho _ { 2 } \in \mathcal { D }$ , then there have $\sigma ( \mathbf { G } _ { 1 } \mathbf { A } ) \leq$ $1 , \sigma ( \mathbf { G } _ { 2 } \mathbf { A } ) \leq 1$ , where $\mathbf { G } _ { i } = \mathrm { D i a g } ( \mathbf { g } ( \pmb { \rho } _ { i } ) ) , i = 1 , 2$

Assume that $\pmb { \rho } = \theta \pmb { \rho } _ { 1 } + ( 1 - \theta ) \pmb { \rho } _ { 2 } , \forall \theta \in [ 0 \ 1 ]$ . According to [41, Remark 1.3], if the function $g ( z )$ is log-convex, there would have $\sigma ( \mathbf { G A } ) \leq \sigma ( \mathbf { G } _ { 1 } \mathbf { A } ) ^ { \theta } \cdot \sigma ( \mathbf { \bar { G } } _ { 2 } \mathbf { A } ) ^ { ( 1 - \theta ) } \leq 1$ , which proves that the convexity of the set is conditioned on the logconvex of the function $g ( z )$ . In the following, we will prove the log-convex of the function $g ( z )$

According to [35], that a function is log-convex is equivalent to the positivity of the function $h ( z ) = g ( z ) \cdot g ( z ) ^ { \prime \prime } - ( g ( z ) ^ { \prime } ) ^ { 2 }$ The function $h ( z )$ and its first-order derivative can be given by $\begin{array} { r } { h ( z ) = ( t ^ { 2 } - t ) \frac { m ^ { 2 } } { z ^ { 2 } } - [ t ( 1 - m ) - 1 ] ^ { 2 } } \end{array}$ and $\begin{array} { r } { h ^ { \prime } ( z ) = \frac { m ^ { 2 } } { z ^ { 3 } } \{ 2 t ^ { 2 } m ( z ^ { 2 } - } \end{array}$ $1 ) + t ( m - 4 t ) + z ^ { 2 } ( 2 t - 2 t ^ { 2 } ) \}$ respectively, where $t = 2 ^ { \frac { d } { B z } } , m =$ $\acute { a \ln 2 }$ . Considering that there would have $( z ^ { 2 } - 1 ) \leq 0 .$ , (m − $\tilde { 4 t ) \big ( } 0 , ( 2 t - 2 t ^ { 2 } ) < 0 , \forall 0 < z \leq 1$ , subsequently $h ^ { \prime } ( z ) <$ 0, which proves that the function $h ( z )$ is strictly decreasing. Taking into account that $h ( \infty ) = 0 .$ , thus $\forall z > 0 , h ( z ) > 0$ According to [35], the function $g ( z )$ is log convex, which thereby completes the proof.

## APPENDIX D

Proof: According to Lemma 2, the set $\hat { \mathcal { V } }$ is the intersection of two convex sets, thus it is convex [35]. In the following, we will first prove the convexity of $\mathcal { P } _ { 3 }$ and then demonstrate that the solutions to $\mathcal { P } _ { 2 }$ and $\mathcal { P } _ { 3 }$ are equivalent.

The total derivatives of the objective function $L ( \rho )$ is given by

$$
\mathrm{d} L (\boldsymbol {\rho}) = \operatorname{Tr} \left\{\mathrm{d} \left[ (\mathbf {I} - \mathbf {G A}) ^ {- 1} \right] \mathbf {G B} + (\mathbf {I} - \mathbf {G A}) ^ {- 1} \mathrm{d} [ \mathbf {G} ] \mathbf {B} \right\}\tag{19a}
$$

$$
= \operatorname{Tr} \{\underbrace {(\mathbf {A} (\mathbf {I} - \mathbf {G A}) ^ {- 1} \mathbf {G B} + \mathbf {B}) ((\mathbf {I} - \mathbf {G A}) ^ {- 1}} _ {\mathbf {Z}} \mathrm{d} [ \mathbf {G} ] \}\tag{19b}
$$

where ${ \bf B } = { \bf b } \cdot { \bf 1 } ^ { T }$

Note that $\mathbf { G } = \mathrm { D i a g } ( \mathbf { g } ( \pmb { \rho } ) )$ is a diagonal matrix, thus

$$
\mathrm{d} [ \mathbf {G} ] = \mathrm{Diag} ([ g ^ {\prime} (\rho_ {1}) d \rho_ {1}, \ldots , g ^ {\prime} (\rho_ {N}) d \rho_ {N} ] ^ {T})\tag{20}
$$

According to [42] and Eq. (19b, 20), the first-order derivative of the objective $L ( \rho )$ is

$$
\frac {\partial L}{\partial \rho_ {i}} = Z _ {i, i} g ^ {\prime} (\rho_ {i}), \quad \forall i\tag{21}
$$

Subsequently the Hessian matrix of the objective is given by $\begin{array} { r } { \frac { \partial L ^ { 2 } } { \partial \rho _ { i } \partial \rho _ { j } } = \left\{ \begin{array} { l l } { 0 \quad i \neq j } \\ { Z _ { i , i } g ^ { \prime \prime } ( \rho _ { i } ) \quad i = j } \end{array} \right. } \end{array}$ , which is a diagonal matrix.

In the following, we will prove the positive of the elements in the diagonal of the matrix. First, according to Lemma 1, we have $g ^ { \prime \prime } ( \rho _ { i } ) \ > \ 0 , \forall \rho _ { i } \ > \ 0$ . Second, when $\boldsymbol { \rho } ~ \in ~ \hat { \mathcal { V } } \mathrm { ~ \backslash ~ }$ $\{ \pmb { \rho } | \sigma ( \mathbf { G A } ) = 1 \}$ , there have $( \mathbf { I } - \mathbf { G } \mathbf { A } ) ^ { - 1 } \succ \mathbf { 0 }$ because of $\sigma ( \mathbf { G A } ) < 1$ . Then, according to the definition of Z in (19b), there have $Z _ { i , i } > 0 \ \forall i$ . Taking these two parts into account, the Hessian matrix of the objective is positive definite at the domain $\pmb { \rho } \in \hat { \mathcal { V } } \setminus \{ \pmb { \rho } | \sigma ( \mathbf { G A } ) = 1 \}$ . In addition, when $\pmb { \rho } \in \{ \pmb { \rho } | \sigma ( \mathbf { G A } ) = 1 \}$ , there would have lim $\operatorname { 1 } _ { \sigma ( \mathbf { G A } ) \to 1 } L ( \pmb { \rho } ) =$ +∞. To summarize, $\mathcal { P } _ { 3 }$ is convex.

The difference between $\mathcal { P } _ { 2 }$ and $\mathcal { P } _ { 3 }$ is that the feasible set of $\mathcal { P } _ { 3 }$ contains the boundary points, i.e. $\rho \in \{ \pmb { \rho } | \sigma ( \mathbf { G } \mathbf { A } ) = $ $1 \} \cup \{ { \mathbf { 0 } } \}$ , while $\mathcal { P } _ { 2 }$ does not. However, the optimum would not be located at these boundaries as $\begin{array} { r } { \operatorname* { l i m } _ { \sigma ( \mathbf { G A } ) \to 1 } L ( \pmb { \rho } ) = + \infty . } \end{array}$ Thereby we complete the proof.

## APPENDIX E

Proof: According to the Appendix D, the first order derivative of $L ( \rho )$ is $\begin{array} { r c l } { \frac { \partial L } { \partial \rho _ { i } } } & { = } & { Z _ { i , i } g ^ { \prime } ( \rho _ { i } ) } \end{array}$ , where $\begin{array} { r l } { \mathbf { Z } } & { { } = } \end{array}$ $( \mathbf { A } ( \mathbf { I } - \mathbf { G } \mathbf { A } ) ^ { - 1 } \mathbf { G } \mathbf { B } + \mathbf { B } ) ( ( \mathbf { I } - \mathbf { G } \mathbf { A } ) ^ { - 1 }$ . For $\forall \pmb { \rho } \in \hat { \mathcal { V } }$ , there would have $\sigma ( \mathbf { G A } ) \leq 1$ , and thus $Z _ { i , i } > 0$ , ∀i. In addition, according to Lemma 1, $g ^ { \prime } ( z ) ~ < ~ 0 , \forall z ~ > ~ 0 .$ . To sum up, the first-order derivative of the objective is negative, so the total consumed energy is monotonically decreasing within the feasible zone.

## APPENDIX F

Proof: Suppose $\rho ^ { \star }$ , the solution to $\mathcal { P } _ { 3 }$ , is not on the boundary, i.e. $( \pmb { \rho } ^ { \star } ) ^ { T } \mathbf { 1 } \ < \ K$ . Consequently, without losing generality, we can always construct a point $\rho ^ { + }$ in the following manner: given any index $n ,$ the set $\rho _ { j } ^ { + } = \rho _ { j } ^ { \star }$ , for all $j \neq n ,$ and $\rho _ { n } ^ { + } > \rho _ { n } ^ { \star }$ . This configuration also satisfies the condition $( \pmb { \rho } ^ { + } ) ^ { T } \mathbf { 1 } = K$

Because of the monotonically decreasing of the function $g ( z )$ and the corollary in [29, Corollary $1 . 5 \ \mathsf { p } { - } 2 7 $ , there would have $\sigma ( { \mathrm { D i a g } } ( \mathbf { g } ( \rho ^ { \star } ) ) ) > \sigma ( { \mathrm { D i a g } } ( \mathbf { g } ( \rho ^ { + } ) ) )$ . In addition, taking the constraint $\sigma ( \tt D i a g ( g ( \pmb { \rho } ^ { \star } ) ) ) \leq 1$ into account, there has $\sigma ( \mathtt { D i a g } ( \mathbf { g } ( \pmb { \rho } ^ { + } ) ) ) < 1$ . Consequently, the constructed point is in the feasible set, i.e. $\pmb { \rho } ^ { + } \in \hat { \mathcal { V } }$

However, according to the Lemma 4, the objective $L ( \rho )$ is monotonically decreasing. Thus there would have

$L ( \rho ^ { \star } ) > L ( \rho ^ { + } )$ as $\rho ^ { \star } \preceq \rho ^ { + }$ . This contradicts the optimal assumption. Therefore, if a solution to $\mathcal { P } _ { 3 }$ exists, it would be located on the boundary. This implies that the system achieves minimal energy consumption when all available beams are activated simultaneously. With this, we complete the first part of the theorem.

As seen in Fig. 2, the line $A B$ would move parallel to the direction of vector $\vec { O D }$ when K is increased, resulting in the solution of the former preceding the latter, i.e. $\rho _ { f o r m e r } ^ { \star } \prec \rho _ { l a t t e r } ^ { \star }$ . Considering that the objective function is monotonically decreasing, we deduce that $L ( \rho _ { f o r m e r } ^ { \star } ) >$ $L ( \rho _ { l a t t e r } ^ { \star } )$ . This indicates that increasing the maximum number of active beams reduces the consumed energy, thereby completing the proof.

## ACKNOWLEDGMENT

For the purpose of open access and in fulfilment of the obligations arising from the grant agreement, the author has applied a creative commons attribution 4.0 international (CC BY 4.0) license to any author accepted manuscript version arising from this submission.

## REFERENCES

[1] O. Kodheli et al., “Satellite communications in the new space era: A survey and future challenges,” IEEE Commun. Surveys Tuts., vol. 23, no. 1, pp. 70–109, 1st Quart., 2020.

[2] G. Araniti, A. Iera, S. Pizzi, and F. Rinaldi, “Toward 6G non-terrestrial networks,” IEEE Netw., vol. 36, no. 1, pp. 113–120, Feb. 2022.

[3] G. Cocco, T. de Cola, M. Angelone, Z. Katona, and S. Erl, “Radio resource management optimization of flexible satellite payloads for DVB-S2 systems,” IEEE Trans. Broadcast., vol. 64, no. 2, pp. 266–280, Jun. 2018.

[4] G. Taricco and A. Ginesi, “Precoding for flexible high throughput satellites: Hot-spot scenario,” IEEE Trans. Broadcast., vol. 65, no. 1, pp. 65–72, Mar. 2019.

[5] A. Freedman, D. Rainish, and Y. Gat, “Beam hopping how to make it possible,” in Proc. Ka Broadband Commun. Conf., Bologna, Italy, Oct. 2015, pp. 1–6.

[6] A. Morello and N. Alagha, “DVB-S2X air interface supporting beam hopping systems,” in Proc. 25th Ka Broadband Commun. Conf. (Ka), Sorrento, Italy, Oct. 2019, pp. 1–5.

[7] C. Rohde et al., “Beam-hopping system configuration and terminal synchronization schemes,” in Proc. 37th Int. Commun. Satell. Syst. Conf. (ICSSC), 2019, pp. 1–13.

[8] T. Posielek, “An energy management approach for satellites,” in Proc. 69th Int. Astron. Congr., Bremen, Germany, Oct. 2018, pp. 1–5.

[9] C. N. Efrem and A. D. Panagopoulos, “Dynamic energy-efficient power allocation in multibeam satellite systems,” IEEE Wireless Commun. Lett., vol. 9, no. 2, pp. 228–231, Feb. 2020.

[10] Y. Yang, M. Xu, D. Wang, and Y. Wang, “Towards energy-efficient routing in satellite networks,” IEEE J. Sel. Areas Commun., vol. 34, no. 12, pp. 3869–3886, Dec. 2016.

[11] P. Angeletti, D. F. Prim, and R. Rinaldo, “Beam hopping in multibeam broadband satellite systems: System performance and payload architecture analysis,” in Proc. 24th AIAA Int. Commun. Satell. Syst Conf., Jun. 2006, pp. 5376–5385, doi: 10.2514/6.2006-5376.

[12] A. Ginesi, E. Re, and P. Arapoglou, “Joint beam hopping and precoding in HTS systems,” in Proc. 9th Int. Conf. Wireless Satell. Syst. (WiSATS), 2017, pp. 43–51.

[13] M. G. Kibria, E. Lagunas, N. Maturo, D. Spano, and S. Chatzinotas, “Precoded cluster hopping in multi-beam high throughput satellite systems,” in Proc. IEEE Global Commun. Conf. (GLOBECOM), Feb. 2019, pp. 1–6.

[14] L. Chen, V. N. Ha, E. Lagunas, L. Wu, S. Chatzinotas, and B. Ottersten, “The next generation of beam hopping satellite systems: Dynamic beam illumination with selective precoding,” IEEE Trans. Wireless Commun., vol. 22, no. 4, pp. 2666–2682, Apr. 2023.

[15] L. Lei, E. Lagunas, Y. Yuan, M. G. Kibria, S. Chatzinotas, and B. Ottersten, “Beam illumination pattern design in satellite networks: Learning and optimization for efficient beam hopping,” IEEE Access, vol. 8, pp. 136655–136667, 2020.

[16] Z. Lin, Z. Ni, L. Kuang, C. Jiang, and Z. Huang, “Satelliteterrestrial coordinated multi-satellite beam hopping scheduling based on multi-agent deep reinforcement learning,” IEEE Trans. Wireless Commun., early access, 2024. [Online]. Available: https://ieeexplore. ieee.org/abstract/document/10456554

[17] J. P. Choi and V. W. S. Chan, “Optimum power and beam allocation based on traffic demands and channel conditions over satellite downlinks,” IEEE Trans. Wireless Commun., vol. 4, no. 6, pp. 2983–2993, Nov. 2005.

[18] T. S. Abdu, S. Kisseleff, E. Lagunas, and S. Chatzinotas, “Flexible resource optimization for GEO multibeam satellite communication system,” IEEE Trans. Wireless Commun., vol. 20, no. 12, pp. 7888–7902, Dec. 2021.

[19] I. Siomina and D. Yuan, “Analysis of cell load coupling for LTE network planning and optimization,” IEEE Trans. Wireless Commun., vol. 11, no. 6, pp. 2287–2297, Jun. 2012.

[20] C. K. Ho, D. Yuan, L. Lei, and S. Sun, “Power and load coupling in cellular networks for energy optimization,” IEEE Trans. Wireless Commun., vol. 14, no. 1, pp. 509–519, Jan. 2015.

[21] M. Opper and D. Saad, Advanced Mean Field Methods: Theory and Practice. Cambridge, MA, USA: MIT Press, 2001.

[22] C. M. Bishop and N. M. Nasrabadi, Pattern Recognition and Machine Learning, vol. 4. Cham, Switzerland: Springer, 2006.

[23] Digital Video Broadcasting(DVB); Second Generation DVB Interactive Satellite System (DVB-S2X), Standard ETSI EN 302 307 V1.4.1, D. V. Broadcasting(DVB)Project, 2019.

[24] C. Rohde et al., “Beam-hopping over-the-air tests using DVB-S2X super-framing,” in Proc. 36th Int. Commun. Satell. Syst. Conf. (ICSSC), Oct. 2018, pp. 1–7.

[25] A. I. Perez-Neira, M. A. Vazquez, M. R. B. Shankar, S. Maleki, and S. Chatzinotas, “Signal processing for high-throughput satellites: Challenges in new interference-limited scenarios,” IEEE Signal Process. Mag., vol. 36, no. 4, pp. 112–131, Jul. 2019.

[26] A. Granas and J. Dugundji, Fixed Point Theory, vol. 14. Cham, Switzerland: Springer, 2003.

[27] W. I. Zangwill, Nonlinear Programming: A Unified Approach, vol. 52. Englewood Cliffs, NJ, USA: Prentice-Hall, 1969.

[28] C. K. Ho, D. Yuan, and S. Sun, “Data offloading in load coupled networks: A utility maximization framework,” IEEE Trans. Wireless Commun., vol. 13, no. 4, pp. 1921–1931, Apr. 2014.

[29] A. Berman and R. J. Plemmons, Nonnegative Matrices in the Mathematical Sciences. Philadelphia, PA, USA: SIAM, 1994.

[30] M. Razaviyayn, M. Hong, and Z.-Q. Luo, “A unified convergence analysis of block successive minimization methods for nonsmooth optimization,” SIAM J. Optim., vol. 23, no. 2, pp. 1126–1153, Jan. 2013.

[31] K. B. Petersen et al., “The matrix cookbook,” Tech. Univ. Denmark, vol. 7, no. 15, p. 510, 2008.

[32] M. Grant, S. Boyd, and Y. Ye, “Chapter in global optimization: From theory to implementation,” in Nonconvex Optimization and its Applications, L. Liberti and N. Maculan, Eds. Springer, 2006, pp. 155–210. [Online]. Available: https://link.springer.com/book/10.1007/0-387-30528-9

[33] A. Ben-Tal and A. Nemirovski, Lectures on Modern Convex Optimization: Analysis, Algorithms, and Engineering Applications. Philadelphia, PA, USA: SIAM, 2001.

[34] M. Grant and S. Boyd. (2014). CVX: MATLAB Software for Disciplined Convex Programming, Version 2.1. [Online]. Available: https://cvxr.com/cvx/

[35] S. Boyd, S. P. Boyd, and L. Vandenberghe, Convex optimization. Cambridge, U.K.: Cambridge Univ. Press, 2004.

[36] F. Curtis and J. Nocedal, “Steplength selection in interior-point methods for quadratic programming,” Appl. Math. Lett., vol. 20, no. 5, pp. 516–523, May 2007.

[37] J. Dahl and E. D. Andersen, “A primal-dual interior-point algorithm for nonsymmetric exponential-cone optimization,” Math. Program., vol. 194, nos. 1–2, pp. 341–370, Jul. 2022.

[38] L. Chen, E. Lagunas, L. Lei, S. Chatzinotas, and B. Ottersten, “Adaptive resource allocation for satellite illumination pattern design,” in Proc. IEEE 96th Veh. Technol. Conf. (VTC-Fall), Sep. 2022, pp. 1–6.

[39] C. E. Shannon, “A mathematical theory of communication,” ACM SIGMOBILE Mobile Comput. Commun. Rev., vol. 5, no. 1, pp. 3–55, Jan. 2001.

[40] R. K. Jain et al., “A quantitative measure of fairness and discrimination,” in Eastern Research Laboratory, vol. 21. Hudson, MA, USA: Digital Equipment Corporation, 1984, p. 1.

[41] R. D. Nussbaum, “Convexity and log convexity for the spectral radius,” Linear Algebra Appl., vol. 73, pp. 59–122, Jan. 1986.

[42] X.-D. Zhang, Matrix Analysis and Applications. Cambridge, U.K.: Cambridge Univ. Press, 2017.

![](images/a7e9ecb13d046906bc8bf45fd60965d8f6b15b378e0162be62769d5afd5de60c.jpg)

Lin Chen (Member, IEEE) received the B.E. degree (Hons.) in acoustics and the M.E. degree (Hons.) in acoustic signal processing from Northwestern Polytechnical University (NPU), Xi’an, China, in 2014 and 2017, respectively. He is currently pursuing the Ph.D. degree in telecommunication engineering with the Interdisciplinary Centre for Security, Reliability and Trust (SnT), University of Luxembourg. He was with the Samsung Research and Development Institute China-Shenzhen as an Algorithm Engineer working on designing transmit

chain of base station from 2017 to 2019. His research interests are in general areas of signal processing, optimization, and machine learning-based solution for radio resource management.

![](images/7f4e1f2b48a62143ad037d188c9b806a34058538be53e8c4c66e5f6cdfd8767a.jpg)

Linlong Wu (Senior Member, IEEE) received the B.E. degree in electronic information from Xi’an Jiaotong University (XJTU), Xi’an, China, in 2014, and the Ph.D. degree in electronic and computer engineering from The Hong Kong University of Science and Technology (HKUST), Hong Kong, in 2018. From November 2018 to October 2020, he was with the Wireless Network Group of Alibaba Cloud as a Research Engineer working on designing and building commercial RFID-based localization systems. Since November 2020, he has been with the

Interdisciplinary Centre for Security, Reliability and Trust (SnT), University of Luxembourg. He is currently a Research Scientist with the Signal Processing Applications in Radar and Communications (SPARC) Group. His research interests include signal processing, optimization, machine learning with applications in waveform design, integrated sensing and communication, and the IoT networks.

![](images/e3059dda5d43063c94388d2af19dd4399abf2c6d86b821ccc28169b7df97e522.jpg)

Eva Lagunas (Senior Member, IEEE) received the M.Sc. and Ph.D. degrees in telecommunications engineering from the Polytechnic University of Catalonia (UPC), Barcelona, Spain, in 2010 and 2014, respectively. She was a Research Assistant with the Department of Signal Theory and Communications, UPC, from 2009 to 2013. In 2009, she was a Guest Research Assistant with the Department of Information Engineering, University of Pisa, Italy. From November 2011 to May 2012, she held a visiting research appointment with the Center for

Advanced Communications (CAC), Villanova University, PA, USA. In 2014, she joined the Interdisciplinary Centre for Security, Reliability and Trust (SnT), University of Luxembourg, where she is currently a Research Scientist. Her research interests include radio resource management and general wireless networks optimization.

![](images/5c25908ab6aaea3c510a6d6f8902156a931795859e572e5e9cc8c25322cbd2a6.jpg)

Anyue Wang (Member, IEEE) received the bachelor’s and master’s degrees in communication engineering from Beijing University of Posts and Telecommunications (BUPT), Beijing, China, in 2015 and 2018, respectively, and the Ph.D. degree from the Interdisciplinary Center for Security, Reliability and Trust (SnT), University of Luxembourg, Luxembourg, in 2022. From 2022 to 2023, he continued as a Research Associate with SnT, University of Luxembourg. His research interests include optimization and machine learning for resource management in wireless communication systems.

![](images/d87e11f9529202b671154be41750e8a7a64a76c4b52c44dd53ad0797d426cc12.jpg)

Lei Lei (Senior Member, IEEE) received the B.Eng. and M.Eng. degrees from Northwestern Polytechnic University, Xi’an, China, and the Ph.D. degree from the Department of Science and Technology, Linköping University, Sweden, in 2016. He was a Research Assistant with the Institute for Infocomm Research (I2R), A\*STAR, Singapore, in 2013. He was with the Interdisciplinary Centre for Security, Reliability and Trust (SnT), University of Luxembourg, as a Research Associate and a Research Scientist from 2016 to 2021. He is

currently an Associate Professor with the School of Information and Communications Engineering, Xi’an Jiaotong University. His current research interests include resource allocation and optimization in terrestrial-satellite networks, energy-efficient communications, and deep learning in wireless communications. He has coauthored the IEEE ComSoc Best Readings in Satellite Mega Constellations and Non-Orthogonal Multiple Access. He received the IEEE Sweden Vehicular Technology-Communications-Information Theory (VT-COM-IT) Joint Chapter Best Student Journal Paper Award in 2014. He was a co-recipient of the IEEE SigTelCom 2019 Best Paper Award.

![](images/bbea54f576b03665e2ebd72755c8c8437f40d47bc9e937104a87c1759f0afcad.jpg)

Symeon Chatzinotas (Fellow, IEEE) received the M.Eng. degree in telecommunications from the Aristotle University of Thessaloniki, Thessaloniki, Greece, in 2003, and the M.Sc. and Ph.D. degrees in electronic engineering from the University of Surrey, Surrey, U.K., in 2006 and 2009, respectively. He is currently a Full Professor/Chief Scientist I and the Co-Head of the SIGCOM Research Group, SnT, University of Luxembourg. In the past, he has been a Visiting Professor with the University of Parma, Italy, and he was involved in numerous

research and development projects for the National Center for Scientific Research Demokritos, the Center of Research and Technology Hellas, and the Center of Communication Systems Research, University of Surrey. He was a co-recipient of the 2014 IEEE Distinguished Contributions to Satellite Communications Award, the CROWNCOM 2015 Best Paper Award, and the 2018 EURASIP JWCN Best Paper Award. He has coauthored more than 400 technical papers in refereed international journals, conferences, and scientific books. He is currently in the editorial board of the IEEE OPEN JOURNAL OF VEHICULAR TECHNOLOGY and the INTERNATIONAL JOURNAL OF SATELLITE COMMUNICATIONS AND NETWORKING.

![](images/87486e0fce09d915a1f36178d7e5b6df1ca7fba29fdda2ad710f763d7e928546.jpg)

Björn Ottersten (Fellow, IEEE) received the M.S. degree in electrical engineering and in applied physics from Linköping University, Linköping, Sweden, in 1986, and the Ph.D. degree in electrical engineering from Stanford University, Stanford, CA, USA, in 1990. He has held research positions with the Department of Electrical Engineering, Linköping University, the Information Systems Laboratory, Stanford University, Katholieke Universiteit Leuven, Leuven, Belgium, and the University of Luxembourg, Luxembourg. From 1996 to 1997,

he was the Director of Research with ArrayComm Inc., a start-up in San Jose, CA, USA, based on his patented technology. In 1991, he was appointed a Professor in signal processing with the Royal Institute of Technology (KTH), Stockholm, Sweden, where he has been the Head of the Department for Signals, Sensors, and Systems and the Dean of the School of Electrical Engineering. He is currently the Director of the Interdisciplinary Centre for Security, Reliability and Trust, University of Luxembourg. He is a fellow of EURASIP. He was a recipient of the IEEE Signal Processing Society Technical Achievement Award, the EURASIP Group Technical Achievement Award, and European Research Council advanced research grant twice. He has coauthored journal articles that received the IEEE Signal Processing Society Best Paper Award in 1993, 2001, 2006, 2013, and 2019, and eight IEEE conference papers best paper awards. He has been a Board Member of IEEE Signal Processing Society and the Swedish Research Council. Currently, he serves of the boards of EURASIP and the Swedish Foundation for Strategic Research. He has served as the Editor-in-Chief of EURASIP Journal on Advances in Signal Processing and acted on the editorial boards of IEEE TRANSACTIONS ON SIGNAL PROCESSING, IEEE Signal Processing Magazine, IEEE OPEN JOURNAL FOR SIGNAL PROCESSING, EURASIP Journal of Advances in Signal Processing, and Foundations and Trends in Signal Processing.
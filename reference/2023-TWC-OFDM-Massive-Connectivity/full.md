# OFDM-Based Massive Connectivity for LEO Satellite Internet of Things

Yong Zuo , Mingyang Yue , Mingchen Zhang , Sixian Li , Shaojie Ni, and Xiaojun Yuan , Senior Member, IEEE

Abstract— Low earth orbit (LEO) satellite has been considered as a potential supplement for the terrestrial Internet of Things (IoT). In this paper, we consider grant-free non-orthogonal random access (GF-NORA) in the orthogonal frequency division multiplexing (OFDM) system to increase access capacity and reduce access latency for LEO satellite-IoT. We focus on the joint device activity detection (DAD) and channel estimation (CE) problem at the satellite access point. The delay and the Doppler effect of the LEO satellite channel are assumed to be partially compensated. We propose an OFDM-symbol repetition technique to better distinguish the residual Doppler frequency shifts, and present a grid-based parametric probability model to characterize channel sparsity in the delay-Doppler-user domain, as well as to characterize the relationship between the channel states and the device activity. Based on that, we develop a robust Bayesian message-passing algorithm named modified variance state propagation (MVSP) for joint DAD and CE. Moreover, to tackle the mismatch between the real channel and its on-grid representation, an expectation–maximization (EM) framework is proposed to learn the grid parameters. Simulation results demonstrate that our proposed algorithms significantly outperform the existing approaches in both activity detection probability and channel estimation accuracy.

Index Terms— GF-NORA, LEO satellite-IoT, joint DAD and CE, Bayesian message passing, expectation–maximization.

## I. INTRODUCTION

N recent years, the Internet of Things (IoT) has I attracted much attention, and is expected to support

Manuscript received 2 June 2022; revised 24 November 2022 and 15 February 2023; accepted 12 March 2023. Date of publication 30 March 2023; date of current version 13 November 2023. The work of Yong Zuo was supported by the National Key Research and Development Program of China under Grant 2020YFB1804800. The work of Mingyang Yue, Mingchen Zhang, Sixian Li, and Xiaojun Yuan was supported in part by the National Natural Science Foundation of China under Grant 62071090 and in part by the Sichuan Science and Technology Program under Grant 2022ZYD0120. The associate editor coordinating the review of this article and approving it for publication was M. Ding. (Corresponding author: Xiaojun Yuan.)

Yong Zuo is with the College of Electronic Science and Technology, National University of Defense Technology, Changsha 410073, China, and also with the Zhejiang Laboratory, Hangzhou 311121, China (e-mail: zuoyong@nudt.edu.cn).

Mingyang Yue, Mingchen Zhang, Sixian Li, and Xiaojun Yuan are with the National Key Laboratory on Wireless Communications, University of Electronic Science and Technology of China, Chengdu 611731, China (e-mail: myyue@std.uestc.edu.cn; zhangmingchen@std.uestc.edu.cn; sxli@std.uestc.edu.cn; xjyuan@uestc.edu.cn).

Shaojie Ni is with the College of Electronic Science and Technology, National University of Defense Technology, Changsha 410073, China (e-mail: nishaojie123@126.com).

Color versions of one or more figures in this article are available at https://doi.org/10.1109/TWC.2023.3261362.

Digital Object Identifier 10.1109/TWC.2023.3261362 different applications such as smart homes, smart gateways, environmental monitoring, and smart cities [1], [2]. Different from human-type communications, the IoT spawns a new communication scenario named massive connectivity, where a huge number of devices can access a single base station (BS) in a sporadic manner. In this scenario, the conventional grant-based random access solutions designed for human-type communications become very inefficient due to severe latency caused by device collisions [3].

Grant-free non-orthogonal random access (GF-NORA) has been considered as a promising technique for massive connectivity [3], [4], where active devices are allowed to directly transmit pilots and data to the BS without waiting for a grant. As such, in each transmission frame, the BS needs to conduct device activity detection (DAD), channel estimation (CE), and data detection (DD). A possible solution to this problem is to divide each transmission frame into a pilot phase and a data phase. The pilot phase is for pilot transmission at the devices and joint DAD and CE at the BS, and the data phase is for data transmission at the devices and DD at the BS. Since the device activity patterns are sporadic, at any given time, only a small and random fraction of all devices are active. Joint DAD and CE can be cast into a compressed sensing (CS) problem, where advanced compressed sensing algorithms, such as approximate message passing (AMP) [5], sparse Bayesian learning (SBL) [6], turbo compressed sensing (Turbo-CS) [7], and variance state propagation (VSP) [8], can be used to solve the problem. For example, the authors in [9] formulated the joint DAD and CE problem as a compressed sensing multiple measurement vector (MMV) problem by assuming multiple receive antennas and used the AMP algorithm to solve the formulated problem. In [10], the turbo generalized MMV (GMMV) algorithm was proposed to solve the joint DAD and CE problem in a MIMO system with mixed analog-to-digital converters. In addition to user sparsity, the channel sparsity in the angle domain of the receiver antenna array can also help with joint DAD and CE. For example, [11] exploited user-angledomain sparsity in a massive MIMO grant-free system and proposed a Turbo-GMMV-AMP algorithm for the problem. Moreover, machine learning technologies have been applied to further improve performance. In [12], the authors used a deep neural network to learn the weights involved in message passing to improve the convergence performance. In contrast to the two-phase approach, another line of research proposed a one-phase approach [13], [14], where the BS is required to conduct joint DAD, CE, and DD. As compared to the two-phase approach, the more challenging one-phase approach generally increases the computational complexity, but can achieve significant performance improvement by efficiently exploiting the structure (such as sparsity and low rank) inherent in the channels and the signals.

Due to the limited coverage of terrestrial BSs, the development of terrestrial IoT is highly restricted in extreme environments such as deserts, forests, and oceans. Recently, the satellite is considered as a potential solution for global IoT services [15], [16], [17]. In particular, low earth orbit (LEO) satellites supplement and extend terrestrial IoT systems, which can effectively solve the environmental constraints faced by terrestrial networks. In addition, the LEO satellite-IoT system has the ability to be immune to natural disasters and to guarantee all-weather communication. Compared with the geostationary orbit (GEO) satellites, LEO satellites operate in low-earth orbits with a height typically lower than 2000 km. A shorter communication distance provides a more real-time IoT service. Yet, the LEO satellite raises new features due to the high speed and the wide coverage:

• Large delay spread: Due to the wide coverage, the delay spread of the LEO satellite channel is quite large compared with that in terrestrial networks. For example, for a LEO satellite system that operates in an orbit of 500 km and with a coverage radius of 50 km, the delay spread between the devices at the center and the border of the coverage area is over 8 µs. Ref. [18] and Ref. [19] proposed to use global navigation satellite system (GNSS) based techniques to synchronize the devices and the satellite, and the delay spread of each device can be largely precompensated based on the positions of the device and the LEO satellite. In this paper, we use orthogonal frequency division multiplexing (OFDM) and cyclic prefix (CP) to handle the residual delay spread.

• Severe Doppler effect: It has been reported in [20] that in a LEO satellite communication system with a carrier frequency of Ku band, the maximum Doppler shift can be over 200 kHz. In [21], the authors considered GF-NORA in LEO satellite-IoT, and assumed that with the help of terrestrial BSs, the Doppler shifts are completely compensated. But this method is not applicable in remote areas without terrestrial BSs. In addition, with GNSS, the devices can acquire their position information and calculate the Doppler shifts. However, the compensation of the Doppler shifts at the terrestrial device is incomplete, since there is typically more than one path, and a terrestrial device can only compensate the Doppler shift of one path. The residual Doppler shifts of Ku-band signals can be over several thousand Hertz. As such, it is of pressing interest to design a grant-free random access scheme that can reliably handle the severe Doppler effect of the LEO satellite-IoT channel.

In this paper, we assume that with the aid of GNSS, the delay spread of the satellite channel can be largely compensated. Then we adopt the OFDM technique to deal with the residual delay spread, providing that the residual delays do not exceed the length of CP. Besides, since the Doppler shift compensation at the IoT devices is expensive and inaccurate, we propose to deal with the Doppler effect at the satellite by assuming that the average Doppler shift of the devices in a beam is estimated and then compensated. We focus on the joint DAD and CE problem in a GF-NORA for LEO satellite-IoT, where active devices suffer from the residual Doppler effect.

To distinguish the Doppler components with high precision, we adopt the OFDM-symbol repetition technique for the pilot design, where a super OFDM symbol is constructed by concatenating repeated regular OFDM symbols. In [22] and [23], the authors designed the long preamble sequence by concatenating the circularly shifted replicas of a short Zadoff–Chu (ZC) sequence, for random access in satellite communication. In addition, similar repetition techniques have been used for carrier frequency offset estimation for a single user, while the receiver carries out the maximum Likelihood (ML) estimation of the carrier frequency offset [24], [25], [26], [27]. The problem considered in this paper is more challenging. On one hand, due to the multi-path effect, each IoT device generally has more than one Doppler component. On the other hand, there are a large number of devices in the satellite-IoT system. As such, the ML-based estimation methods, if applied directly, may incur a prohibitively high computational complexity.

To estimate the time-varying channel of satellite-IoT, we represent the channel with a grid-based parametric model, and point out that the time-varying channel exhibits block sparsity in the delay-Doppler domain. Then, together with the sparsity in the user domain (due to sporadic transmission of the terrestrial devices), we formulate the joint DAD and CE problem for OFDM-based GF-NORA in LEO satellite-IoT as a sparse signal recovery problem. Many existing compressed sensing algorithms [5], [6], [7], [8], [28], [29], [30], [31] can be applied to provide approximate solutions to the problem. It is known that Bayesian CS algorithms, such as AMP and Turbo-CS, can achieve significant performance improvement over non-Bayesian methods in sparse signal reconstruction. But AMP and Turbo-CS generally rely on a certain randomness property of the measurement matrix to ensure convergence, and the recovery performance of these algorithms may degrade seriously when such randomness is not met.

As inspired by the robustness of the VSP algorithm to a broad family of measurement matrices, we extend the VSP algorithm to the massive connectivity scenario by appropriately handling the user sparsity prior, with the resulting algorithm termed modified VSP (MVSP). Specifically, we characterize the channel sparsity structure in the delay-Doppler-user domain with a probability model, which consists of a CE module and a DAD module. The CE module handles the linear constraint between the received signal and the unknown vector, and the DAD module handles the block-sparse prior in the delay-Doppler domain as well as the sparse prior in the user domain. Different from the original Ising model [32], we introduce an auxiliary variable in the DAD module to characterize the relationship between the channel states and the device activity. The two modules are iterated until convergence. The proposed approach generally suffers from the energy leakage problem since the employed parametric channel model is based on a two-dimensional grid in the delay-Doppler domain. To reduce the mismatch between the actual channel and its ongrid representation, an expectation-maximization (EM) based learning method, named EM-MVSP, is proposed to update the delay-Doppler grid parameters. The contributions of this paper are summarised as follows.

• We develop a grid-based parametric system model for the OFDM-based satellite-IoT, and formulate the joint DAD and CE problem as a sparse signal recovery problem. Interestingly, we show that the measurement matrix in our considered problem can only be partially manipulated by the design of pilots, and exhibits a special correlation structure caused by the Doppler effect. Our experiments show that most existing compressed sensing algorithms including AMP and Turbo-CS behave poorly in the considered problem.

• To distinguish the Doppler components, we adopt the OFDM-symbol repetition technique to increase the frequency resolution of the OFDM system. We show that this OFDM-symbol repetition technique can efficiently improve the DAD and CE performance of the OFDMbased satellite-IoT system.

• We propose the MVSP algorithm for the joint DAD and CE problem, which is robust to the measurement matrix in our problem. Different from the original VSP algorithm, we introduce an auxiliary variable in the DAD module to characterize the relationship between the channel state and the device activity. To alleviate the mismatch of the grid-base model, we further propose the EM-MVSP algorithm to update the grid parameters using the EM method. We show that significant performance improvement can be achieved by the EM-MVSP algorithm, as compared to the counterpart algorithms including AMP, SBL, Turbo-CS, and MVSP.

The rest of the paper is organized as follows. Section II introduces the time-varying satellite- IoT channel and the GF-NORA satellite-IoT system model, and then transforms them into a parametric form. Section III formulates the DAD and CE problem, constructs a probability model, and presents the MVSP algorithm. In Section IV, the MVSP algorithm is extended to the mismatch scenario with the EM framework. Numerical results are given in Section V, and Section VI concludes this paper. The frequently used abbreviations in this paper are summarized in Table I.

Notation: We use a bold symbol lowercase letter and a bold symbol capital letter to denote a vector and a matrix, respectively. The trace, transpose, conjugate transpose, inverse, vectorization, and Frobenius norm of a matrix are denoted by ${ \mathrm { T r } } ( \cdot ) , ~ ( \cdot ) ^ { \mathrm { T } } , ~ ( \cdot ) ^ { \mathrm { H } } , ~ ( \cdot ) ^ { - 1 }$ , vec(·) and $\| \cdot \| _ { \mathrm { F } }$ , respectively; ∝ represents both sides of the equation are multiplicatively connected to a constant; diag(a) forms a diagonal matrix with the diagonal elements in $a ; | \cdot |$ denotes the modulus of a complex number; ∥ · ∥ denotes the $\ell ^ { 2 }$ norm; $\mathbb { E } _ { p } [ \pmb { x } ]$ denotes the expectation of x with respect to distribution p; ⊗ denotes the Kronecker product; [N] denotes the set $\{ 1 , 2 , \ldots , N \} ; \delta ( \cdot )$ denotes the Dirac delta function; The Gaussian and complex Gaussian distribution of x with mean m¯ and covariance matrix Σ is denoted by $\mathcal { N } ( \pmb { x } ; \bar { \pmb { m } } , \pmb { \Sigma } )$ and $\mathscr { C N } ( \pmb { x } ; \bar { \pmb { m } } , \pmb { \Sigma } )$ , respectively.

TABLE I  
ABBREVIATION TABLE

<table><tr><td>Abbreviation</td><td>Explanation</td></tr><tr><td>AMP</td><td>Approximate message passing</td></tr><tr><td>CE</td><td>Channel estimation</td></tr><tr><td>CP</td><td>Cyclic prefix</td></tr><tr><td>CS</td><td>Compressed sensing</td></tr><tr><td>DAD</td><td>Device activity detection</td></tr><tr><td>EM</td><td>Expectation-maximization</td></tr><tr><td>GAMP</td><td>Generalized approximate message passing</td></tr><tr><td>GF-NORA</td><td>Grant-free non-orthogonal random access</td></tr><tr><td>GNSS</td><td>Global navigation satellite system</td></tr><tr><td>IoT</td><td>Internet of Things</td></tr><tr><td>LEO</td><td>Low earth orbit</td></tr><tr><td>ML</td><td>Maximum Likelihood</td></tr><tr><td>MRF</td><td>Markov random field</td></tr><tr><td>MVSP</td><td>Modified variance state propagation</td></tr><tr><td>NMSE</td><td>normalized mean-squared error</td></tr><tr><td>OFDM</td><td>Orthogonal frequency division multiplexing</td></tr><tr><td>OMP</td><td>Orthogonal matching pursuit</td></tr><tr><td>PCSBL</td><td>Pattern-coupled sparse Bayesian learning</td></tr><tr><td>SBL</td><td>Sparse Bayesian learning</td></tr><tr><td>SNR</td><td>Signal-noise-ratio</td></tr><tr><td>STCS</td><td>Structured turbo compressed sensing</td></tr><tr><td>VSP</td><td>Variance state propagation</td></tr></table>

![](images/1c733d842358ee6359dc729b7c8fb65e989fc939b5752430cb30d3f1330a2153.jpg)  
Fig. 1. The LEO satellite-IoT model.

## II. SYSTEM MODEL

## A. Time-Varying Satellite-IoT Channel

As illustrated in Fig. 1, we consider a multi-beam LEOsatellite system where there exists K potential devices within a beam coverage. We assume that the signals in different beams are orthogonal, i.e., the inter-beam interference is ignored. Then, within a beam, the noiseless baseband received scalar signal from device k at the satellite can be expressed as

$$
r _ {k} (t) = \int_ {- \infty} ^ {\infty} \int_ {- \infty} ^ {\infty} \bar {h} _ {k} (\tau , \nu) s _ {k} (t - \tau) e ^ {j 2 \pi \nu t} \mathrm{d} \tau \mathrm{d} \nu ,\tag{1}
$$

where $\bar { h } _ { k } ( \tau , \nu )$ is the channel impulse response at delay τ and Doppler frequency ν, and $s _ { k } ( t )$ is the signal from the k-th device. As different devices are usually geographically separated, we assume that the channel realizations between the satellite and different devices are uncorrelated. We also assume that with the help of GNSS, the delay spread can be partially pre-compensated at the device, and the satellite uses the Doppler frequency shift at the beam center to compensate all the devices in the beam. As such, the impact of the delay spread and Doppler frequency shift can be largely eliminated, or in other words, only the residual delay spread and the residual Doppler frequency shift need to be taken into account. Without loss of generality, we assume that there exist $P _ { k }$ paths for each device k, where $P _ { k }$ is a small positive integer since the satellite communication is typically in a weak multipath transmission environment. The residual delay and the residual Doppler shift of the p-th path of device k are denoted as $\bar { \tau } _ { k , p }$ and $\bar { \nu } _ { k , p } ,$ respectively. We assume that $\bar { \tau } _ { k , p }$ and $\bar { \nu } _ { k , p }$ are constant during a transmission frame. The corresponding attenuation including path loss, reflection, and processing gains of each device in the p-th path is characterized by a complex coefficient $\bar { h } _ { k , p } .$ . Therefore, ${ \bar { h } } _ { k } ( \tau , \nu )$ can be approximated by

$$
\bar {h} _ {k} (\tau , \nu) = \sum_ {p = 0} ^ {P _ {k} - 1} \bar {h} _ {k, p} \delta (\tau - \bar {\tau} _ {k, p}) \delta (\nu - \bar {\nu} _ {k, p}).\tag{2}
$$

Substituting (2) into (1) yields

$$
r _ {k} (t) = \sum_ {p = 0} ^ {P _ {k} - 1} \bar {h} _ {k, p} s _ {k} (t - \bar {\tau} _ {k, p}) e ^ {j 2 \pi \bar {\nu} _ {k, p} t}.\tag{3}
$$

## B. Grant-Free Satellite-IoT System Model

In this paper, we adopt the grant-free non-orthogonal random access (GF-NORA) scheme, in which the devices share the physical channel resource and directly transmit their signals without requiring the permission of the satellite. Following [3], we assume that each transmission frame in GF-NORA consists of two phases, namely, the pilot phase and the data phase. Each device is preassigned with a unique nonorthogonal pilot sequence. In the pilot phase, the active devices transmit their pilots, based on which the satellite detects the active devices and estimates their channels. In the data phase, the devices transmit data without the grant from the satellite, and the satellite decodes the data based on the estimated channel of the active devices. Orthogonal frequency division multiplexing (OFDM) is employed for both the pilot and data transmission phases. In this work, we focus on device activity detection (DAD) and channel estimation (CE) in the pilot phase. The system model of the pilot phase is described as follows.

In the pilot phase, we construct a super-symbol by concatenating N repetitions of an OFDM symbol, and a cyclic prefix (CP) is applied to eliminate the inter-symbol interference, as shown in Fig. 2. The duration of such a supersymbol with a CP is $\bar { T } = N T + T _ { \mathrm { c p } } ,$ where T is the length of a regular OFDM symbol, $T _ { \mathrm { c p } } > \tau _ { \mathrm { m a x } }$ is the length of the CP, and $\tau _ { \mathrm { m a x } }$ is the maximal residual delay for all devices. We note that the above repetitions of an OFDM symbol improve the frequency resolution of the receiver, so that the Doppler frequency shifts can be identified more clearly, and thus its adverse effect can be more efficiently mitigated. Without loss of generality, we assume that the pilot sequence of a device contains U consecutive super-symbols. The frequency spacing between any two adjacent subcarriers is set to $\Delta f = 1 / T$

In the u-th super-symbol, the baseband modulated signal at the k-th device is given by

$$
d _ {k, u} (t) = \sum_ {m = 0} ^ {M - 1} x _ {k, m, u} e ^ {j 2 \pi m \Delta f t} \xi (t - u \bar {T}) \quad \forall k \forall u,\tag{4a}
$$

where $x _ { k , m , u }$ is the pilot on the m-th subcarrier in the u-th super-symbol of the k-th device, and

$$
\xi (t) = \left\{ \begin{array}{l l} 1, & t \in [ - T _ {\mathrm{cp}}, N T ], \\ 0, & \text { otherwise }, \end{array} \right.\tag{4b}
$$

is the transmitted rectangular pulse. The baseband pilot signal of device k is given by

$$
s _ {k} (t) = \sum_ {u = 0} ^ {U - 1} d _ {k, u} (t) \quad \forall k,\tag{4c}
$$

where U is the number of super-symbols in a pilot sequence. In each transmission frame, only a small subset of devices are active. To characterize such sporadic transmission, the device activity is represented by an indicator function $\alpha _ { k }$ as

$$
\alpha_ {k} = \left\{ \begin{array}{l l} 1, & \text { if   device   } k \text {   is   active }, \\ 0, & \text { if   device   } k \text {   is   inactive }, \end{array} \right. \quad k = 1, \dots , K,\tag{5}
$$

with a probability $p ( \alpha _ { k } = 1 ) = \rho$ where $\rho \ll 1$ . Combining (3), (4a), (4c) and (5), the received baseband signal of all devices at the satellite can be expressed as

$$
\begin{array}{l} r (t) = \sum_ {k = 1} ^ {K} r _ {k} (t) + w (t) \\ = \sum_ {k = 1} ^ {K} \alpha_ {k} \sum_ {p = 0} ^ {P _ {k} - 1} e ^ {j 2 \pi \bar {\nu} _ {k, p} t} \bar {h} _ {k, p} \sum_ {u = 0} ^ {U - 1} \sum_ {m = 0} ^ {M - 1} x _ {k, m, u} \\ \qquad \times e ^ {j 2 \pi m \Delta f (t - \bar {\tau} _ {k, p})} \xi (t - \bar {\tau} _ {k, p} - u \bar {T}) + w (t), \end{array}\tag{6}
$$

where w(t) is an additive white Gaussian noise (AWGN).

In a conventional OFDM system with symbol duration $T ,$ any two subcarriers with minimum frequency shift $\Delta f = 1 / T$ are orthogonal to each other, i.e., the frequency resolution is the subcarrier spacing $1 / T$ . In our super-symbol system, since each super-symbol consists of N repeated regular OFDM symbols, the frequency resolution is $1 / ( N T )$ . In other words, N-time oversampling in the frequency domain can be applied in our system. In the u-th super-symbol interval, the demodulated signals with N-time oversampling is given by

$$
\begin{array}{c} y _ {n, u} = \frac {1}{N T} \int_ {u \bar {T}} ^ {u \bar {T} + N T} r (t) e ^ {- j 2 \pi \frac {n}{N} \Delta f t} \mathrm{d} t, \\ \text {for n\in\{0,1,\ldots,NM - 1\}}, \end{array}\tag{7}
$$

where the boundary of the observation window of the $u \cdot$ th super-symbol specifies the upper and lower limits of the integral. By plugging (6) into $( 7 ) , y _ { n , u }$ can be expressed as

![](images/ad20267c427239f71e7de2eb5cc09e7e48aaecc48479c9477136d0a56a77587a.jpg)  
Fig. 2. The structure of a pilot sequence in the pilot phase.

$$
\begin{array}{l} y _ {n, u} = \sum_ {k = 1} ^ {K} \frac {\alpha_ {k}}{N T} \sum_ {m = 0} ^ {M - 1} x _ {k, m, u} \sum_ {p = 0} ^ {P _ {k} - 1} e ^ {- j 2 \pi m \Delta f \bar {\tau} _ {k, p}} \bar {h} _ {k, p} \\ \times \int_ {u \bar {T}} ^ {u \bar {T} + N T} e ^ {j 2 \pi \bar {\nu} _ {k, p} t} e ^ {j 2 \pi (m - \frac {n}{N}) \Delta f t} d t + w _ {n, u} \\ = \sum_ {m = 0} ^ {M - 1} \sum_ {k = 1} ^ {K} x _ {k, m, u} g _ {m, n, k, u} + w _ {n, u}, \end{array} \tag {8}\tag{8a}
$$

where $\begin{array} { r } { w _ { n , u } = \int _ { u \bar { T } } ^ { u \bar { T } + N T } e ^ { j 2 \pi \frac { n } { N } \Delta f t } w ( t ) \mathrm { d } t , \mathrm { a n d } } \end{array}$

$$
\begin{array}{r} g _ {m, n, k, u} = \frac {\alpha_ {k}}{N T} \sum_ {p = 0} ^ {P _ {k} - 1} e ^ {- j 2 \pi m \Delta f \bar {\tau} _ {k, p}} \bar {h} _ {k, p} \\ \times \int_ {u \bar {T}} ^ {u \bar {T} + N T} e ^ {j 2 \pi \bar {\nu} _ {k, p} t} e ^ {j 2 \pi (m - \frac {n}{N}) \Delta f t} \mathrm{d} t. \end{array}\tag{8b}
$$

Let $\begin{array} { r l r } { \pmb { x } _ { m , u } } & { { } = } & { \left[ x _ { 1 , m , u } , \cdots , x _ { K , m , u } \right] ^ { T } } \end{array}$ and $\begin{array} { r l } { { \bf { \mathcal { g } } } _ { m , n , u } } & { { } = } \end{array}$ $\left[ g _ { m , n , 1 , u } , \cdot \cdot \cdot , g _ { m , n , K , u } \right] ^ { T }$ . We can rewrite $y _ { n , u }$ as

$$
y _ {n, u} = \sum_ {m = 0} ^ {M - 1} \boldsymbol {x} _ {m, u} ^ {T} \boldsymbol {g} _ {m, n, u} + w _ {n, u}.\tag{9}
$$

Let $\pmb { y } _ { u } = [ y _ { 0 , u } , \cdot \cdot \cdot , y _ { N M - 1 , u } ] ^ { T }$ . We have

$$
\boldsymbol {y} _ {u} = \boldsymbol {G} _ {u} \boldsymbol {x} _ {u} + \boldsymbol {w} _ {u},\tag{10a}
$$

where $\begin{array} { c c l } { { { \pmb w } _ { u } } } & { { = } } & { { \left[ w _ { 0 , u } , . . . , w _ { N M - 1 , u } \right] ^ { \mathrm { T } } } } \end{array}$ is the AWGN with variance $\sigma ^ { 2 } , \pmb { x } _ { u } \triangleq \left[ \pmb { x } _ { 0 , u } ^ { T } , \cdots , \pmb { x } _ { M - 1 , u } ^ { T } \right] ^ { T } \in \mathbb { C } ^ { M K \times 1 }$ , and

$$
\boldsymbol {G} _ {u} \triangleq \left[ \begin{array}{c c c} \boldsymbol {g} _ {0, 0, u} ^ {T} & \dots & \boldsymbol {g} _ {M - 1, 0, u} ^ {T} \\ & \vdots \\ \boldsymbol {g} _ {0, N M - 1, u} ^ {T} & \dots & \boldsymbol {g} _ {M - 1, N M - 1, u} ^ {T} \end{array} \right] \in \mathbb {C} ^ {N M \times M K}.\tag{10b}
$$

$G _ { u }$ characterizes the channels of all the M subcarriers in the u-th super-symbol. Our goal is to estimate $\{ G _ { u } \} _ { u = 0 } ^ { U - 1 }$ based on $\{ y _ { u } \} _ { u = 0 } ^ { U - \mathrm { i } }$ and $\{ \pmb { x } _ { u } \} _ { u = 0 } ^ { U - 1 }$ . A brute-force approach to this problem is infeasible since the number of observations in $\stackrel { \cdot } { \{ } y _ { u } \} _ { u = 0 } ^ { U - 1 }$ is only UMK, which is far less than that of the unknown variables in $\{ G _ { u } \} _ { u = 0 } ^ { U - 1 } , \ \mathrm { i . e . , } \ U N M _ { \ldots } ^ { 2 } K$ . As such, we need a more elegant representation of $\{ G _ { u } \} _ { u = 0 } ^ { U - 1 }$ with fewer unknowns, as detailed in the next subsection.

## C. Grid-Based Parametric System Model

We now present a grid-based parametric model for the channel $G _ { u }$ . From (8b) and (10b), the unknown parameters in $G _ { u }$ include each device’s path delays $\{ \bar { \tau } _ { k , p } \} _ { p = 0 } ^ { \bar { P } _ { k } - 1 }$ , path

Doppler shifts $\{ \bar { \nu } _ { k , p } \} _ { p = 0 } ^ { P _ { k } - 1 }$ and channel gains $\{ \bar { h } _ { k , p } \} _ { p = 0 } ^ { P _ { k } - 1 }$ In practical wireless communication scenarios, each channel path may consist of many sub-paths, and the parameters of all these sub-paths are usually difficult to distinguish. The exact identification of these parameters is therefore very challenging.

To address this issue, we discretize the delay domain and the Doppler domain into a two-dimensional grid. Instead of estimating the equivalent channel matrix $G _ { u } ,$ we estimate the representation of the channel on the grid. Then $G _ { u }$ can be recovered based on the grid parameters and the corresponding channel representation. This approach avoids the estimation of each physical path or sub-path separately, but considers the overall representation of the physical channel on the delay-Doppler grid. In specific, for each device k, the grid parameters of the delay domain and the Doppler domain are defined as

$$
\begin{array}{l} \boldsymbol {\tau} _ {k} = \{\tau_ {l, k} \} _ {l = 0} ^ {L - 1}, \tau_ {l, k} \in [ 0, \tau_ {\max})  , \\ \boldsymbol {\nu} _ {k} = \{\nu_ {j, k} \} _ {j = 0} ^ {J - 1}, \nu_ {j, k} \in [ - \nu_ {\max} / 2, \nu_ {\max} / 2)  . \end{array}
$$

As such, the channel ${ \bar { h } } _ { k } ( \tau , \nu )$ can be approximated as

$$
\bar {h} _ {k} (\tau , \nu) = \sum_ {l = 0} ^ {L - 1} \sum_ {j = 0} ^ {J - 1} h _ {k, l, j} \delta (\tau - \tau_ {k, l}) \delta (\nu - \nu_ {k, j}),\tag{11}
$$

where $h _ { k , l , j }$ is device k’s channel representation at grid $( \tau _ { k , l } , \nu _ { k , j } )$ . We rewrite $y _ { n , u }$ in (8a) as

$$
\begin{array}{l} y _ {n, u} = \frac {1}{N T} \int_ {u \bar {T}} ^ {u \bar {T} + N T} r (t) e ^ {- j 2 \pi \frac {n}{N} \Delta f t} \mathrm{d} t \\ = \sum_ {k = 1} ^ {K} \frac {\alpha_ {k}}{N T} \sum_ {m = 0} ^ {M - 1} x _ {k, m, u} \sum_ {j = 0} ^ {J - 1} \int_ {u \bar {T}} ^ {u \bar {T} + N T} e ^ {j 2 \pi (m - \frac {n}{N}) \Delta f t} \\ \times e ^ {j 2 \pi \nu_ {k, j} t} \mathrm{d} t \sum_ {l = 0} ^ {L - 1} e ^ {- j 2 \pi m \Delta f \tau_ {k, l}} h _ {k, l, j} + w _ {n, u}. \end{array}\tag{12}
$$

Let $\pmb { b } _ { k , m } = \left[ e ^ { - j 2 \pi m \Delta f \tau _ { k , 0 } } , \cdot \cdot \cdot , e ^ { - j 2 \pi m \Delta f \tau _ { k , L - 1 } } \right] ^ { \mathrm { T } } \in \mathbb { C } ^ { L \times 1 }$ $\pmb { h } _ { k , j } ~ = ~ \left[ h _ { k , 0 , j } , \cdot \cdot \cdot ~ , h _ { k , L - 1 , j } \right] ^ { T } ~ \in ~ \mathbb { C } ^ { L \times 1 }$ , and $c _ { k , m , n , j , u } ~ =$ $\begin{array} { r } { \frac { 1 } { N T } \int _ { u \bar { T } } ^ { u \bar { T } + N T } e ^ { j 2 \pi \nu _ { k , j } t } e ^ { j 2 \pi ( m - \frac { n } { N } ) \Delta f t } \mathrm { d } t . } \end{array}$ We rewrite (12) as

$$
\begin{array}{l} y _ {n, u} = \sum_ {k = 1} ^ {K} \alpha_ {k} \sum_ {m = 0} ^ {M - 1} x _ {k, m, u} \sum_ {j = 0} ^ {J - 1} c _ {k, m, n, j, u} \boldsymbol {b} _ {k, m} ^ {T} \boldsymbol {h} _ {k, j} + w _ {n, u} \\ = \sum_ {k = 1} ^ {K} \alpha_ {k} \left[ \sum_ {m = 0} ^ {M - 1} x _ {k, m, u} \left(\boldsymbol {b} _ {k, m} ^ {T} \otimes \boldsymbol {c} _ {k, m, n, u} ^ {T}\right) \right] \operatorname{vec} \left(\boldsymbol {H} _ {k} ^ {T}\right) \\ + w _ {n, u} \\ = \sum_ {k = 1} ^ {K} \alpha_ {k} \boldsymbol {a} _ {k, n, u} \operatorname{vec} \left(\boldsymbol {H} _ {k} ^ {T}\right) + w _ {n, u}, \end{array} \tag {13a}
$$

wh $\begin{array} { r } { \mathsf { l e r e } \ c _ { k , m , n , u } \ = \ \left[ c _ { k , m , n , 0 , u } , \cdots , c _ { k , m , n , J - 1 , u } \right] ^ { T } \ \in \ \mathbb { C } ^ { J \times 1 } } \end{array}$ $H _ { k } = [ h _ { k , 0 } , \cdot \cdot \cdot , h _ { k , J - 1 } ] \in \mathbb { C } ^ { L \times J }$ , and

$$
\boldsymbol {a} _ {k, n, u} = \sum_ {m = 0} ^ {M - 1} x _ {k, m, u} \left(\boldsymbol {b} _ {k, m} ^ {T} \otimes \boldsymbol {c} _ {k, m, n, u} ^ {T}\right) \in \mathbb {C} ^ {1 \times L J}.\tag{13b}
$$

Then we have

$$
\boldsymbol {y} _ {u} = \boldsymbol {A} _ {u} \boldsymbol {h} + \boldsymbol {w} _ {u},\tag{14a}
$$

where $\begin{array} { r l r } { \pmb { h } _ { u } } & { \triangleq } & { \left[ \alpha _ { 1 } \mathrm { v e c } \left( \pmb { H } _ { 1 } ^ { T } \right) ^ { T } , \cdots , \alpha _ { K } \mathrm { v e c } \left( \pmb { H } _ { K } ^ { T } \right) ^ { T } \right] ^ { T } } \end{array}$ ∈ $\mathbb { C } ^ { Q \times 1 }$

$$
\boldsymbol {A} _ {u} \triangleq \left[ \begin{array}{c c c} \boldsymbol {a} _ {1, 0, u} & \dots & \boldsymbol {a} _ {K, 0, u} \\ & \vdots \\ \boldsymbol {a} _ {1, N M - 1, u} & \dots & \boldsymbol {a} _ {K, N M - 1, u} \end{array} \right] \in \mathbb {C} ^ {N M \times Q},\tag{14b}
$$

$R = N M U$ and $Q = K L J .$ . h combines the device activity and delay-Doppler grid parameters. Note that h is a sparse vector since the channel is sparse in the user-delay-Doppler domain, as elaborated in Section II-D.

Denote by $\pmb { y } \triangleq \left[ \pmb { y } _ { 0 } ^ { T } , \cdots , \pmb { y } _ { U - 1 } ^ { T } \right] ^ { T } \in \mathbb { C } ^ { R \times 1 }$ the collection of all the U demodulated super-symbols in the pilot phase. From (14a), we obtain

$$
\boldsymbol {y} = \boldsymbol {A h} + \boldsymbol {w},\tag{15}
$$

where $\begin{array} { r l r } { A } & { { } = } & { \left\lceil A _ { 0 } ^ { T } , \cdots , A _ { U - 1 } ^ { T } \right\rceil ^ { T } \quad \in \quad \mathbb { C } ^ { R \times Q } , } \end{array}$ $\pmb { w } = \mathopen { } \mathclose \bgroup \mathopen { } \mathclose \bgroup \mathopen { } \mathclose \bgroup \mathopen { } \mathclose \bgroup \mathopen { } \mathclose \bgroup \mathopen { } \mathclose \bgroup \mathopen { } \mathclose \bgroup \mathopen { } \mathclose \bgroup \mathopen { } \mathclose \bgroup \mathopen { } \mathclose \bgroup \mathopen { } \mathclose \bgroup \mathopen { } \mathclose \bgroup \left[ \pmb { w } _ { 0 } ^ { T } , \cdots \aftergroup \egroup \aftergroup \egroup \aftergroup \egroup \aftergroup \egroup \aftergroup \egroup \aftergroup \egroup \aftergroup \egroup \aftergroup \egroup \aftergroup \egroup \aftergroup \egroup \aftergroup \egroup \aftergroup \egroup \right] ^ { T } \in \mathbb { C } ^ { R \times 1 }$

We emphasize that h contains all the unknown channel parameters for the reconstruction of the channels $\{ G _ { u } \} _ { u = 0 } ^ { U - 1 }$ To be specific, we use model (10a) to generate channels and signals in simulation, and use the discretized model (15) to design DAD and CE algorithms. We then reconstruct the channel $G _ { u }$ by the estimated h. Suppose that h<sup>ˆ</sup> is an estimate of $h , \ \hat { h } _ { k , l , j }$ is the estimate corresponding to the $( k , l , j )$ -th grid point, and $\hat { \alpha } _ { k }$ is an estimate of $\alpha _ { k }$ . Then the recovered channel is given by

$$
\hat {\boldsymbol {G}} _ {u} \triangleq \left[ \begin{array}{c c c} \hat {\boldsymbol {g}} _ {0, 0, u} ^ {T} & \dots & \hat {\boldsymbol {g}} _ {M - 1, 0, u} ^ {T} \\ & \vdots \\ \hat {\boldsymbol {g}} _ {0, N M - 1, u} ^ {T} & \dots & \hat {\boldsymbol {g}} _ {M - 1, N M - 1, u} ^ {T} \end{array} \right],\tag{16a}
$$

where $\begin{array} { r } { \hat { \pmb { g } } _ { m , n , u } = [ \hat { g } _ { m , n , 1 , u } , \hat { g } _ { m , n , 2 , u } , \cdot \cdot \cdot , \hat { g } _ { m , n , K , u } ] ^ { T } , } \end{array}$ and

$$
\begin{array}{r l r} & & {\hat {g} _ {m, n, k, u} = \frac {\hat {\alpha} _ {k}}{N T} \sum_ {l = 0} ^ {L - 1} \sum_ {j = 0} ^ {J - 1} e ^ {- j 2 \pi m \Delta f \tau_ {k, l}} \hat {h} _ {k, l, j}} \\ & & {\times \int_ {u \bar {T}} ^ {u \bar {T} + N T} e ^ {j 2 \pi \nu_ {k, j} t} e ^ {j 2 \pi (m - \frac {n}{N}) \Delta f t} \mathrm{d} t.} \end{array}\tag{16b}
$$

The normalized mean-squared error (NMSE) of the channel estimation is defined by

$$
\mathrm{NMSE} = \frac {1}{U} \sum_ {u = 0} ^ {U - 1} \frac {\mathbb {E} \left[ \| \hat {\boldsymbol {G}} _ {u} - \boldsymbol {G} _ {u} \| _ {\mathrm{F}} ^ {2} \right]}{\mathbb {E} \left[ \| \boldsymbol {G} _ {u} \| _ {\mathrm{F}} ^ {2} \right]}.\tag{17}
$$

![](images/a1ddeba924cf9518ecd9b16de031d9734597337445165e9af4bd93a1ffac141f.jpg)  
Fig. 3. An illustration of the channel sparsity structure.

## D. Channel Sparsity

It is well known that channel sparsity can be exploited to significantly reduce the number of pilots required in channel estimation. In this regard, the channel in our considered satellite-IoT scenario exhibits the following sparsity structure:

1) Sparsity in the user domain: Most of the devices are inactive at any given time, i.e., most of $\{ \alpha _ { k } \}$ are zero.

2) Sparsity in the delay-Doppler domain: Since satellite communication is in a weak multi-path transmission environment, the number of dominant paths between the satellite and the devices is limited.

3) Block-sparsity in the delay-Doppler domain: The scattering effect of the electromagnetic waves causes delay and Doppler spread in wireless channels. Besides, the grid mismatch causes additional spreading in the delay-Doppler domain. These effects make the channel coefficients appear in clusters in the delay-Doppler domain.

Fig. 3 illustrates the sparsity structure of h in the delay-Doppler-user domain. This sparsity structure is exploited in the design of the receiver.

## E. Problem Description

Recall that the receiver of the considered grant-free satellite-IoT system carries out joint DAD and CE. With (15) and the discussions in Subsection D, the joint DAD and CE problem is to estimate a sparse vector h given the observation y. Various compressed sensing algorithms have been proposed to solve the linear-inverse problem in the form of (15). However, popular Bayesian algorithms, such as AMP and Turbo-CS, suffer from significant performance degradation when applied to our problem. This is because AMP and Turbo-CS generally rely on the randomness of the measurement matrix A to ensure convergence. For example, the recovery performance of AMP is guaranteed only when the elements of A are independently and identically distributed (i.i.d.) Gaussian; as for Turbo-CS, A is required to be right-rotationally invariant. When the randomness requirement of A is not met, the recovery performance of the corresponding algorithms will be seriously degraded. In this work, the structure of A cannot be arbitrarily designed. From (13b) and (14b), each row of A is the sum of a series of Kronecker products. This introduces a correlation between the elements in the same row of A.

Fig. 4(a) shows the local thermogram of A in a random experiment, which reflects the amplitude of the elements in A. It is clear that the amplitudes of the elements in the same row are correlated, rather than independent and identically distributed. As a comparison, Fig. 4(b) shows the thermogram of a matrix of the same size with each element randomly drawn from the standard complex Gaussian distribution. Fig. 4(c) shows the local thermogram of AF where F is a discrete Fourier transform (DFT) matrix (which is unitary). Clearly, $A F$ and A show different patterns. Therefore A is not a right-rotationally invariant matrix, and thus does not meet the randomness requirements of both AMP and Turbo-CS. We will see that AMP and Turbo-CS perform poorly for this task in simulations.

Considering the special structure of A in (15), we follow the variance state propagation (VSP) framework proposed in [8] and propose the MVSP algorithm to solve this sparse signal recovery problem. Compared with AMP and Turbo-CS, the MVSP algorithm is more robust to the structure of the measurement matrix, which is derived in the next section.

## III. RECEIVER DESIGN FOR JOINT DAD AND CE

In this section, we first introduce the probability model and the problem formulation, and then derive the MVSP algorithm based on a factor-graph representation of the probability model.

## A. Probability Model

For notational convenience, we rewrite h as

$$
\boldsymbol {h} = \left[ h _ {1, 1}, h _ {1, 2}, \dots , h _ {1, L J}, \dots , h _ {K, 1}, h _ {K, 2}, \dots , h _ {K, L J} \right] ^ {T}.
$$

Similarly to [33], we assign the sparse channel $^ { h }$ with a conditional Gaussian prior as

$$
p \left(\boldsymbol {h} | \boldsymbol {v}\right) = \prod_ {k = 1} ^ {K} \prod_ {i = 1} ^ {L J} p \left(h _ {k, i} | v _ {k, i}\right),\tag{18}
$$

where $\begin{array} { r c l } { \pmb { v } } & { = } & { \left[ v _ { 1 , 1 } , v _ { 1 , 2 } , \cdots , v _ { K , L J } \right] } \end{array}$ , and $\begin{array} { r l } { p \left( h _ { k , i } | v _ { k , i } \right) } & { { } = } \end{array}$ $\mathcal { C N } \left( h _ { k , i } ; 0 , v _ { k , i } \right)$ is a circularly symmetric complex Gaussian (CSCG) distribution with zero mean and variance $v _ { k , i } , k \in$ $\{ 1 , \cdot \cdot \cdot , K \} , i \in \{ 1 , \cdot \cdot \cdot , L J \}$ . Each $v _ { k , i }$ is assigned with a conditionally independent distribution given by

$$
\begin{array}{c} p \left(v _ {k, i} | s _ {k, i}\right) = \text {Gamma} \left(v _ {k, i}; \gamma_ {k, 1}, \gamma_ {k, 2}\right) \delta (s _ {k, i} - 1) \\ + \delta (v _ {k, i}) \delta (s _ {k, i} + 1), \end{array}\tag{19}
$$

where $s _ { k , i } \in \{ - 1 , 1 \}$ is a hidden binary state; Gamma $( v _ { k , i } ; \gamma _ { k , 1 } , \gamma _ { k , 2 } )$ is the Gamma distribution

$$
\begin{array}{l} \text { Gamma } (v _ {k, i}; \gamma_ {k, 1}, \gamma_ {k, 2}) \\ = \left\{ \begin{array}{l l} \frac {\gamma_ {k , 2} ^ {\gamma_ {k , 1}} v _ {k , i} ^ {\gamma_ {k , 1} - 1} e ^ {- \gamma_ {k , 2} v _ {k , i}}}{\Gamma (\gamma_ {k , 1})}, & v _ {k, i} > 0, \\ 0, & \text { otherwise }, \end{array} \right. \end{array}\tag{20}
$$

with $\begin{array} { r } { \Gamma \left( \gamma _ { k , 1 } \right) = \int _ { 0 } ^ { \infty } t ^ { \gamma _ { k , 1 } - 1 } e ^ { - t } \mathrm { d } t } \end{array}$ t being the Gamma function.

Then, a Markov random field (MRF) prior is used to characterize the sparse structure of v. The joint probability of the hidden state and device activity variables is modeled as

$$
p \left(\boldsymbol {s} _ {k}, \alpha_ {k}\right) \propto \prod_ {i = 1} ^ {L J} \prod_ {z \in \mathcal {D} _ {i}} \left(\varphi \left(s _ {k, z}, s _ {k, i}\right)\right) ^ {\frac {1}{2}} \psi \left(\ell_ {k}, \alpha_ {k}\right) p (\alpha_ {k}),\tag{21}
$$

where $\begin{array} { r l r l r l } { s _ { k } } & { { } = } & { [ s _ { k , 1 } , s _ { k , 2 } , \cdot \cdot \cdot , s _ { k , L J } ] , } & { \varphi \left( s _ { k , z } , s _ { k , i } \right) } & { { } = } & { } \end{array}$ exp $( \beta s _ { k , z } s _ { k , i } )$ , and $\begin{array} { r } { \ell _ { k } = \sum _ { i } ^ { L J } s _ { k , i } ; \mathcal { D } _ { i } } \end{array}$ denotes the set includes the indexes of the left, right, top and bottom neighbors of $s _ { k , i } , \mathrm { i . e . , } \ \{ i - 1 , i + 1 , i - J , i + J \} ; \beta$ is the parameter of the MRF, corresponding to the average size of non-zero blocks. Different from the original Ising model [32], we add the constraint ψ $( \ell _ { k } , \alpha _ { k } )$ that represents the conditional probability density of $\ell _ { k }$ given $\alpha _ { k }$ . Note that $\ell _ { k }$ is discrete since each $s _ { k , i }$ is binary. However, since $L J$ is large, $\ell _ { k }$ for an active device k $( \mathrm { i . e . , ~ } \alpha _ { k } \ = \ 1 )$ can be well approximated by a Gaussian random variable according to the central limit theorem [34]. Thus, we have

$$
\psi \left(\ell_ {k}, \alpha_ {k}\right) = \mathcal {N} (\ell_ {k}; m _ {\psi}, \sigma_ {\psi} ^ {2}) \delta (\alpha_ {k} - 1) + \delta (l _ {k} + L J) \delta (\alpha_ {k}),\tag{22a}
$$

where $m _ { \psi }$ and $\sigma _ { \psi } ^ { 2 }$ are the mean and variance of $\ell _ { k }$ conditioned on $\alpha _ { k } = 1$ , respectively given by $m _ { \psi } = L J ( 2 \rho _ { s } - 1 )$ and $\sigma _ { \psi } ^ { 2 } = 4 L J \rho _ { s } ( 1 - \rho _ { s } )$ , and $\rho _ { s }$ is the sparsity rate of $\{ v _ { k , i } \} _ { i = 1 } ^ { L J }$ i.e., $p ( s _ { k , i } = 1 ) = \rho _ { s }$ . The joint probability of $p \left( \boldsymbol { \mathsf { y } } , \boldsymbol { h } , \boldsymbol { v } , \boldsymbol { s } , \alpha \right)$ can be decomposed as

$$
\begin{array}{l} p (\boldsymbol {y}, \boldsymbol {h}, \boldsymbol {v}, \boldsymbol {s}, \boldsymbol {\alpha}) = p (\boldsymbol {y} | \boldsymbol {h}) p (\boldsymbol {h} | \boldsymbol {v}) p (\boldsymbol {v} | \boldsymbol {s}) p (\boldsymbol {s}, \boldsymbol {\alpha}) \\ = p (\boldsymbol {y} | \boldsymbol {h}) \prod_ {k = 1} ^ {K} \prod_ {i = 1} ^ {L J} p (h _ {k, i} | v _ {k, i}) p (v _ {k, i} | s _ {k, i}) \\ \times \prod_ {k = 1} ^ {K} p (\boldsymbol {s} _ {k}, \alpha_ {k}), \end{array} \tag {23}\tag{23}
$$

where $\begin{array} { c c l } { { { \pmb s } } } & { { = } } & { { \left[ { \pmb s } _ { 1 } , \cdots , { \pmb s } _ { K } \right] } } \end{array}$ and $\begin{array} { l l l } { { { \bf { \alpha } } } } & { { = } } & { { \left[ { \alpha _ { 1 } } , \cdots , { \alpha _ { K } } \right] } } \end{array}$ . The dependencies of the random variables in the factorization (23) can be shown by a factor graph as depicted in Fig. 5, where circles represent variable nodes and squares represent factor nodes. The factor nodes in Fig. 5 are defined as

$$
\zeta_ {k, i}: p \left(v _ {k, i} | s _ {k, i}\right),\tag{24a}
$$

$$
\eta_ {k, i}: p \left(h _ {k, i} | v _ {k, i}\right) = \mathcal {C N} \left(h _ {k, i}; 0, v _ {k, i}\right),\tag{24b}
$$

$$
\iota : p (\boldsymbol {y} | \boldsymbol {h}) = \mathcal {C N} (\boldsymbol {y} - \boldsymbol {A x}; \boldsymbol {0}, \sigma^ {2} \boldsymbol {I}),\tag{24c}
$$

$$
\chi_ {k}: \delta \left(\ell_ {k} - \sum_ {i} s _ {k, i}\right),\tag{24d}
$$

$$
\psi_ {k}: \psi (\ell_ {k}, \alpha_ {k}).\tag{24e}
$$

The factor graph in Fig. 5 includes two modules, namely, the CE module that handles the linear constraint in (15) and the DAD module that handles the MRF prior in (21).

## B. MVSP Algorithm

The MVSP algorithm is a sum-product message passing algorithm defined in Fig. 5. A major difference between MVSP and the original VSP in [8] is that variable nodes $\{ \ell _ { k } \}$ and $\{ \alpha _ { k } \}$ are added to the factor graph for device activity detection, which involves more sophisticated message updates in the DAD module. The details of the MVSP are presented in the following.

![](images/c736d8b0273a2603cb474739bff89f815e3a69901b615ce4f7419877093d7813.jpg)

![](images/6cdacde31ee4b4dc5f05a23b835e1a1d8cfd60d3c80b398121f6a13eb048726e.jpg)  
(a)  
(b)

![](images/fbdcf340dbd0cd2b1d94a3de02e5e6026d5e34324f82972543d1b42634c3fdd6.jpg)  
(c)

Fig. 4. Thermograms of random matrices. (a) local (the first 100 rows and the first 100 columns) thermogram of A in (15) in a random experiment. (b) Thermogram of a matrix with each entry randomly drawn from a standard complex Gaussian distribution. (c) local (the first 100 rows and the first 100 columns) thermogram of AF where $\pmb { F }$ is a unitary DFT matrix.  
CE Module  
DAD Module  
![](images/8f5cc5309335fd8877e7a565ab2117d2aaf852e1587ee3408fb85b96c2c86250.jpg)  
Fig. 5. The factor graph characterizing the hierarchical probability model for sparse signals.

Let $\varpi _ { a \to b }$ denote the message passing from node a to node b. In Fig. 5, node $v _ { k , i }$ receives a message $\varpi _ { \eta _ { k , i } \longrightarrow v _ { k , \pm } }$ ,i from node $\eta _ { k , i }$ . From the sum-product rule, the message from $v _ { k , i }$ to $\zeta _ { k , i }$ is still given by $\varpi _ { \eta _ { k , i } \to v _ { k , i } }$ . Then the message from $\zeta _ { k , i }$ to $s _ { k , i }$ is a Bernoulli distribution given by

$$
\begin{array}{l} \varpi_ {\zeta_ {k, i} \to s _ {k, i}} \propto \int_ {v _ {k, i}} p \left(v _ {k, i} | s _ {k, i}\right) \varpi_ {\eta_ {k, i} \to v _ {k, i}} \\ \qquad = \pi_ {\zeta_ {k, i} \to s _ {k, i}} \delta \left(s _ {k, i} - 1\right) \\ \qquad + \left(1 - \pi_ {\zeta_ {k, i} \to s _ {k, i}}\right) \delta \left(s _ {k, i} + 1\right), \end{array}\tag{25}
$$

where $\pi _ { \zeta _ { k , i } \to s _ { k , i } }$ is the probability of $s _ { k , i } = 1$ specified in the message $\varpi _ { \zeta _ { k , i } \to s _ { k , i } } .$

We now describe the message passing involved in the MRF (21). A 4-connected MRF is used in MVSP to leverage the block sparsity of each $\scriptstyle { \pmb { s } } _ { k }$ in the delay-Doppler domain. The detailed factor graph characterizing the 4-connected DAD module is given in Fig. 6. For clarity, the left, right, top, and bottom neighbors to $s _ { k , i }$ are reindexed by ${ \mathcal { T } } _ { i } = \{ i _ { \mathrm { L } } , i _ { \mathrm { R } } , i _ { \mathrm { T } } , i _ { \mathrm { B } } \}$ $( \mathrm { i . e . , ~ } s _ { k , i _ { \mathrm { L } } } = s _ { k , i - 1 } , ~ s _ { k , i _ { \mathrm { R } } } = s _ { k , i + 1 } , ~ s _ { k , i _ { \mathrm { T } } } = s _ { k , i - J } , ~ s _ { k , i _ { \mathrm { B } } } =$ $s _ { k , i + J } )$ . The left, right, top, and bottom incoming messages of $s _ { k , i } ,$ , denoted as $\bar { \varpi } _ { k , i } ^ { \mathrm { L } } , \bar { \varpi } _ { k , i } ^ { \mathrm { R } } , \varpi _ { k , i } ^ { \mathrm { T } } ,$ and $\varpi _ { k , i } ^ { \mathrm { B } }$ , are Bernoulli distributions. By defining $\mathcal { I } ~ = ~ \{ \mathrm { L } , \mathrm { R } , \mathrm { T } , \mathbf { B } \}$ , the incoming message of $s _ { k , i }$ <sub>i</sub> from the left is given by

![](images/65e0c296d3d09c1ffdbfc8e58bfc02b69608607e1a058364e70bd821f3c12bdc.jpg)  
Fig. 6. Illustration of the DAD module in MVSP.

$$
\begin{array}{l}\varpi_ {k, i} ^ {\mathrm{L}} \propto \int_ {s _ {k, i _ {\mathrm{L}}}} \varpi_ {\zeta_ {k, i _ {\mathrm{L}}} \rightarrow s _ {k, i _ {\mathrm{L}}}} \prod_ {\jmath \in \mathcal {J} \backslash \mathrm{R}} \varpi_ {k, i _ {\mathrm{L}}} ^ {\jmath} \varphi (s _ {k, i}, s _ {k, i _ {\mathrm{L}}}) \varpi_ {\chi_ {k} \rightarrow s _ {k, i _ {\mathrm{L}}}}\\= \lambda_ {k, i} ^ {\mathrm{L}} \delta (s _ {k, i} - 1) + (1 - \lambda_ {k, i} ^ {\mathrm{L}}) \delta (s _ {k, i} + 1),\end{array}\tag {26a}
$$

where $\mathcal { I } \backslash \mathbf { R }$ denotes the set $\mathcal { I }$ by excluding the element $\mathbf { \ddot { \rho } } _ { \mathrm { \mathbf { R } } } ^ { \mathrm { , 5 } } ,$ $\varpi _ { \boldsymbol { X } _ { k }  s _ { k , i _ { \mathrm { L } } } }$ is the message from $\chi _ { k }$ to $s _ { k , i _ { \mathrm { L } } } .$ , denoted as

$$
\begin{array}{r l} \varpi_ {\chi_ {k} \to s _ {k, i _ {\mathrm{L}}}} = & \pi_ {\chi_ {k} \to s _ {k, i _ {\mathrm{L}}}} \delta (s _ {k, i _ {\mathrm{L}}} - 1) \\ & + (1 - \pi_ {\chi_ {k} \to s _ {k, i _ {\mathrm{L}}}}) \delta (s _ {k, i _ {\mathrm{L}}} + 1), \end{array}\tag{26b}
$$

and $\lambda _ { k , i } ^ { \mathrm { L } }$ is given by (27), shown at the bottom of the next page.

The incoming messages of $s _ { k , i }$ from the right, top, and bottom, i.e., $\varpi _ { k , i } ^ { \mathrm { R } } , \varpi _ { k , i } ^ { \mathrm { T } } ,$ , and $\varpi _ { k , i } ^ { \mathrm { B } }$ , have a form similar to $\varpi _ { k , i } ^ { \mathrm { L } } .$

The message from $\chi _ { k }$ to $\ell _ { k }$ is expressed as

$$
\varpi_ {\chi_ {k} \to \ell_ {k}} \propto \int_ {\boldsymbol {s} _ {k}} \delta \left(\ell_ {k} - \sum_ {i} s _ {k, i}\right) \prod_ {i} \left(\varpi_ {\zeta_ {k, i} \to s _ {k, i}} \prod_ {\jmath \in \mathcal {J}} \varpi_ {k, i} ^ {\jmath}\right).\tag{28}
$$

Similarly to (22a), we approximate (28) with a Gaussian distribution:

$$
\varpi_ {\chi_ {k} \to \ell_ {k}} = \mathcal {N} (\ell_ {k}; m _ {\chi_ {k} \to \ell_ {k}}, \sigma_ {\chi_ {k} \to \ell_ {k}} ^ {2}),\tag{29a}
$$

where $m _ { \chi _ { k } \to \ell _ { k } }$ and $\sigma _ { \chi _ { k }  \ell _ { k } } ^ { 2 }$ are the mean and variance, respectively given by $\begin{array} { r } { \tilde { m } _ { \chi _ { k } \to \ell _ { k } } ~ = ~ \sum _ { i } ( 2 \pi _ { s _ { k , i } \to \chi _ { k } } ~ - ~ 1 ) } \end{array}$ and $\begin{array} { r } { \sigma _ { \chi _ { k } \to \ell _ { k } } ^ { 2 } = 4 \sum _ { i } \pi _ { s _ { k , i } } ( 1 - \overline { { \pi } } _ { s _ { k , i } } ) } \end{array}$ , and

$$
\pi_ {s _ {k, i} \to \chi_ {k}} = \frac {\pi_ {\zeta_ {k , i} \to s _ {k , i}} \prod_ {\jmath \in \mathcal {J}} \lambda_ {k , i} ^ {\jmath}}{\pi_ {\zeta_ {k , i} \to s _ {k , i}} \prod_ {\jmath \in \mathcal {J}} \lambda_ {k , i} ^ {\jmath} + (1 - \pi_ {\zeta_ {k , i} \to s _ {k , i}}) \prod_ {\jmath \in \mathcal {J}} (1 - \lambda_ {k , i} ^ {\jmath})}.\tag{29b}
$$

The message from $\psi _ { k }$ to $\alpha _ { k }$ is given by

$$
\begin{array}{l} \varpi_ {\psi_ {k} \to \alpha_ {k}} \propto \int_ {\ell_ {k}} \psi (\ell_ {k}, \alpha_ {k}) \varpi_ {\chi_ {k} \to \ell_ {k}} \\ = \pi_ {\psi_ {k} \to \alpha_ {k}} \delta (\alpha_ {k} - 1) + (1 - \pi_ {\psi_ {k} \to \alpha_ {k}}) \delta (\alpha_ {k}), \end{array}\tag{30a}
$$

with $\varpi _ { \ell _ { k } \longrightarrow \psi _ { k } } = \varpi _ { \chi _ { k } \longrightarrow \ell _ { k } }$ , where

(30b)

$$
\begin{array}{r l} & {\pi_ {\psi_ {k} \to \alpha_ {k}} = \frac {\pi_ {\psi_ {k} \to \alpha_ {k} , 1}}{\pi_ {\psi_ {k} \to \alpha_ {k} , 1} + \pi_ {\psi_ {k} \to \alpha_ {k} , 0}},} \\ & {\pi_ {\psi_ {k} \to \alpha_ {k}, 1} = \frac {e ^ {- (m _ {\chi_ {k} \to \ell_ {k}} - m _ {\psi}) ^ {2} / (2 \sigma_ {\chi_ {k} \to \ell_ {k}} ^ {2} + 2 \sigma_ {\psi} ^ {2})}}{\sqrt {2 \pi (\sigma_ {\chi_ {k} \to \ell_ {k}} ^ {2} + \sigma_ {\psi} ^ {2})}},} \\ & {\pi_ {\psi_ {k} \to \alpha_ {k}, 0} = \frac {e ^ {- (- L J - m _ {\chi_ {k} \to \ell_ {k}}) ^ {2} / 2 \sigma_ {\chi_ {k} \to \ell_ {k}} ^ {2}}}{\sqrt {2 \pi \sigma_ {\chi_ {k} \to \ell_ {k}} ^ {2}}}.} \end{array}\tag{30c}
$$

(30d)

The message from $\psi _ { k }$ to $\ell _ { k }$ is constant and given by

$$
\begin{array}{l} \varpi_ {\psi_ {k} \to \ell_ {k}} = \int_ {\alpha_ {k}} p (\alpha_ {k}) \psi (\ell_ {k}, \alpha_ {k}) \\ \qquad = \rho \mathcal {N} (\ell_ {k}; m _ {\psi}, \sigma_ {\psi} ^ {2}) + (1 - \rho) \delta (\ell_ {k} + L J). \end{array}\tag{31}
$$

Then we calculate the message from $\chi _ { k }$ to $s _ { k , i }$ with a similar form of (26b). To obtain $\pi _ { \chi _ { k } \longrightarrow s _ { k , i } }$ , we first calculate $\lambda _ { \chi _ { k }  s _ { k } , }$ based on the sum-product rule:

$$
\begin{array}{l}\lambda_ {\chi_ {k} \rightarrow s _ {k, i}} = \int_ {\boldsymbol {s} _ {k} \backslash s _ {k, i}, \ell_ {k}} \prod_ {i ^ {\prime} \neq i} \left(\varpi_ {\zeta_ {k, i ^ {\prime}} \rightarrow s _ {k, i ^ {\prime}}} \prod_ {\jmath \in \mathcal {J}} \varpi_ {k, i ^ {\prime}} ^ {\jmath}\right)\\\times \varpi_ {\psi_ {k} \rightarrow \ell_ {k}} \delta \left(\ell_ {k} - \sum_ {i} s _ {k, i}\right)\\= \int_ {\ell_ {k}} \varpi_ {\psi_ {k} \rightarrow \ell_ {k}} \int_ {\boldsymbol {s} _ {k} \backslash s _ {k, i}} \prod_ {i ^ {\prime} \neq i} \left(\varpi_ {\zeta_ {k, i ^ {\prime}} \rightarrow s _ {k, i ^ {\prime}}} \prod_ {\jmath \in \mathcal {J}} \varpi_ {k, i ^ {\prime}} ^ {\jmath}\right)\\\times \delta \left(\ell_ {k} - s _ {k, i} - \sum_ {i ^ {\prime} \neq i} s _ {k, i ^ {\prime}}\right),\end{array}\tag {32}
$$

where $s _ { k } \setminus s _ { k , i }$ denotes all the entries of $\scriptstyle { \pmb { s } } _ { k }$ expect $s _ { k , i }$ . The inner integral is approximated by

$$
\mathcal {N} (\ell_ {k} - s _ {k, i}; m _ {\chi_ {k} \to s _ {k, i}}, \sigma_ {\chi_ {k} \to s _ {k, i}} ^ {2}),\tag{33a}
$$

where $m _ { \chi _ { k } \to s _ { k , i } }$ and $\sigma _ { \chi _ { k }  s _ { k , i } } ^ { 2 }$ are respectively given by

$$
m _ {\chi_ {k} \to s _ {k, i}} = \sum_ {i ^ {\prime} \neq i} (2 \pi_ {s _ {k, i} \to \chi_ {k}} - 1),\tag{33b}
$$

$$
\sigma_ {\chi_ {k} \to s _ {k, i}} ^ {2} = 4 \sum_ {i ^ {\prime} \neq i} \pi_ {s _ {k, i} \to \chi_ {k}} (1 - \pi_ {s _ {k, i} \to \chi_ {k}}).\tag{33c}
$$

As such, $\lambda _ { \chi _ { k }  s _ { k , i } }$ can be given by

$$
\begin{array}{r l} & {\lambda_ {\chi_ {k} \to s _ {k, i}} = (1 - \rho) \mathcal {N} (s _ {k, i}; - L J - m _ {\chi_ {k} \to s _ {k, i}}, \sigma_ {\chi_ {k} \to s _ {k, i}} ^ {2})} \\ & {\qquad + \rho \mathcal {N} (s _ {k, i}; m _ {\psi} - m _ {\chi_ {k} \to s _ {k, i}}, \sigma_ {\chi_ {k} \to s _ {k, i}} ^ {2} + \sigma_ {\psi} ^ {2}).} \end{array}\tag{34}
$$

Then, $\pi _ { \chi _ { k }  s _ { k , i } }$ is given by

$$
\pi_ {\chi_ {k} \rightarrow s _ {k, i}} = \frac {\lambda_ {\chi_ {k} \rightarrow s _ {k , i}} (s _ {k , i} = 1)}{\lambda_ {\chi_ {k} \rightarrow s _ {k , i}} (s _ {k , i} = 1) + \lambda_ {\chi_ {k} \rightarrow s _ {k , i}} (s _ {k , i} = - 1)}.\tag{35}
$$

The output message of $s _ { k , i }$ can be calculated as

$$
\begin{array}{c} \varpi_ {s _ {k, i} \to \zeta_ {k, i}} = \pi_ {s _ {k, i} \to \zeta_ {k, i}} \delta (s _ {k, i} - 1) \\ + (1 - \pi_ {s _ {k, i} \to \zeta_ {k, i}}) \delta (s _ {k, i} + 1), \end{array}\tag{36a}
$$

where

$$
\pi_ {s _ {k, i} \to \zeta_ {k, i}} = \frac {\pi_ {\chi_ {k} \to s _ {k , i}} \prod_ {\jmath \in \mathcal {J}} \lambda_ {k , i} ^ {\jmath}}{\pi_ {\chi_ {k} \to s _ {k , i}} \prod_ {\jmath \in \mathcal {J}} \lambda_ {k , i} ^ {\jmath} + (1 - \pi_ {\chi_ {k} \to s _ {k , i}}) \prod_ {\jmath \in \mathcal {J}} (1 - \lambda_ {k , i} ^ {\jmath})}.\tag{36b}
$$

With $\varpi _ { s _ { k , i } \to \zeta _ { k , i } } ,$ the message from $\zeta _ { k , i }$ to $v _ { k , i }$ is a Bernoulli-Gamma distribution given by

$$
\begin{array}{r l} & {\varpi_ {\zeta_ {k, i} \to v _ {k, i}} \propto \int_ {s _ {k, i}} p (v _ {k, i} | s _ {k, i}) \varpi_ {s _ {k, i} \to \zeta_ {k, i}}} \\ & {\qquad = \pi_ {s _ {k, i} \to \zeta_ {k, i}} \mathbf {G a m m a} (v _ {k, i}; \gamma_ {k, 1}, \gamma_ {k, 2})} \\ & {\qquad + (1 - \pi_ {s _ {k, i} \to \zeta_ {k, i}}) \delta (v _ {k, i}).} \end{array}\tag{37}
$$

$$
\lambda_ {k, i} ^ {\mathrm{L}} = \frac {e ^ {\beta} \pi_ {\zeta_ {k , i _ {\mathrm{L}}} \to s _ {k , i _ {\mathrm{L}}}} \pi_ {\chi_ {k} \to s _ {k , i _ {\mathrm{L}}}} \prod_ {\jmath \in \mathcal {J} \backslash R} \lambda_ {k , i _ {\mathrm{L}}} ^ {\jmath} + e ^ {- \beta} \left(1 - \pi_ {\zeta_ {k , i _ {\mathrm{L}}} \to s _ {k , i _ {\mathrm{L}}}}\right) \left(1 - \pi_ {\chi_ {k} \to s _ {k , i _ {\mathrm{L}}}}\right) \prod_ {\jmath \in \mathcal {J} \backslash R} \left(1 - \lambda_ {k , i _ {\mathrm{L}}} ^ {\jmath}\right)}{(e ^ {\beta} + e ^ {- \beta}) \Bigg (\pi_ {\zeta_ {k , i _ {\mathrm{L}}} \to s _ {k , i _ {\mathrm{L}}}} \pi_ {\chi_ {k} \to s _ {k , i _ {\mathrm{L}}}} \prod_ {\jmath \in \mathcal {J} \backslash R} \lambda_ {k , i _ {\mathrm{L}}} ^ {\jmath} + \left(1 - \pi_ {f _ {k , i _ {\mathrm{L}}} \to s _ {k , i _ {\mathrm{L}}}}\right) \left(1 - \pi_ {\chi_ {k} \to s _ {k , i _ {\mathrm{L}}}}\right) \prod_ {\jmath \in \mathcal {J} \backslash R} \left(1 - \lambda_ {k , i _ {\mathrm{L}}} ^ {\mathcal {J}}\right) \Bigg)}
$$

(27)

With $\varpi _ { v _ { k , i } \to \eta _ { k , i } } = \varpi _ { \zeta _ { k , i } \to v _ { k , i } } ,$ , the message from $\eta _ { k , \ast }$ <sub>i</sub> to $h _ { k , \cdot }$ i is given by

$$
\varpi_ {\eta_ {k, i} \to h _ {k, i}} \propto \int_ {v _ {k, i}} p (h _ {k, i} | v _ {k, i}) \varpi_ {v _ {k, i} \to \eta_ {k, i}}.\tag{38}
$$

The message from $h _ { k , i }$ to ι is $\varpi _ { h _ { k , i } \to \iota } \ : = \ : \varpi _ { \eta _ { k , i } \to h _ { k , i } }$ . The message from ι to $h _ { k , i }$ <sub>i</sub> is

$$
\begin{array}{l} \varpi_ {\iota \to h _ {k, i}} \propto \int_ {\boldsymbol {h} \setminus h _ {k, i}} p (\boldsymbol {y} | \boldsymbol {h}) \prod_ {i ^ {\prime} \neq i} \varpi_ {\eta_ {k, i ^ {\prime}} \to \iota} \prod_ {k ^ {\prime} \neq k} \prod_ {i ^ {\prime \prime}} \varpi_ {\eta_ {k ^ {\prime}, i ^ {\prime \prime}} \to \iota} \\ = \int_ {\boldsymbol {h} \setminus h _ {k, i}} p (\boldsymbol {y} | \boldsymbol {h}) \prod_ {i ^ {\prime} \neq i} \int_ {v _ {k, i ^ {\prime}}} p (x _ {k, i ^ {\prime}} | v _ {k, i ^ {\prime}}) \varpi_ {v _ {k, i ^ {\prime}} \to \eta_ {k, i ^ {\prime}}} \\ \times \prod_ {k ^ {\prime} \neq k} \prod_ {i ^ {\prime \prime}} \int_ {v _ {k ^ {\prime}, i ^ {\prime \prime}}} p (x _ {k ^ {\prime}, i ^ {\prime \prime}} | v _ {k ^ {\prime}, i ^ {\prime \prime}}) \varpi_ {v _ {k ^ {\prime}, i ^ {\prime \prime}} \to \eta_ {k ^ {\prime}, i ^ {\prime \prime}}}, \end{array}\tag{39}
$$

where $\mathbf { \delta } _ { h \backslash h _ { k , i } }$ denotes all the entries of h except $h _ { k , i }$ . Clearly, $\varpi _ { h _ { k , i } \to \eta _ { k , i } } \ = \ \varpi _ { \iota \to h _ { k , i } }$ . Then, the messages $\varpi _ { \eta _ { k , i } \longrightarrow v _ { k , \ell } }$ ,i and $\varpi _ { v _ { k , i } \to \zeta _ { k , i } }$ can be computed as

$$
\varpi_ {v _ {k, i} \to \zeta_ {k, i}} = \varpi_ {\eta_ {k, i} \to v _ {k, i}} \propto \int_ {h _ {k, i}} p (h _ {k, i} | v _ {k, i}) \varpi_ {h _ {k, i} \to \eta_ {k, i}}.\tag{40}
$$

Note that the integrals involved in (39) and (40) are difficult to evaluate. From [8], we can replace the output of the CE module for node $v _ { k , i }$ by the mean $\mu _ { \eta _ { k , i } \to v _ { k , i } } ~ = ~ \mathbb { E } _ { \varpi _ { \eta _ { k , i } \to v _ { k , i } } } \left[ v _ { k , i } \right]$ Then $\varpi _ { \eta _ { k , i } \to v _ { k , i } }$ is approximated by

$$
\mu_ {\eta_ {k, i} \rightarrow v _ {k, i}} = \arg \max _ {v _ {k, i}} p (\boldsymbol {y} | \boldsymbol {v}) | _ {v _ {k, i ^ {\prime}} = \mu_ {v _ {k, i ^ {\prime}} \rightarrow \eta_ {k, i ^ {\prime}}} \quad \forall i ^ {\prime} \neq i},\tag{41}
$$

where $\mu _ { v _ { k , i }  \eta _ { k , i } }$ is the incoming mean of $v _ { k , i }$ for the CE module, $\begin{array} { r l r } { \mathrm { i . e . , } \mu _ { v _ { k , i }  \eta _ { k , i } } } & { { } = } & { \mathbb { E } _ { \varpi _ { v _ { k , i }  \eta _ { k , i } } } [ v _ { k , i } ] } \end{array}$ . Note that $p \left( h | y , v \right) \ \propto \ p \left( y | h \right) p \left( h | v \right)$ is a complex Gaussian distribution with the mean m and the covariance Φ given by

$$
\boldsymbol {m} = \boldsymbol {D} \boldsymbol {A} ^ {H} (\sigma^ {- 2} \boldsymbol {I} + \boldsymbol {A} \boldsymbol {D} \boldsymbol {A} ^ {H}) ^ {- 1} \boldsymbol {y},\tag{42}
$$

$$
\boldsymbol {\Phi} = \boldsymbol {D} - \boldsymbol {D} \boldsymbol {A} ^ {H} (\sigma^ {- 2} \boldsymbol {I} + \boldsymbol {A} \boldsymbol {D} \boldsymbol {A} ^ {H}) ^ {- 1} \boldsymbol {A} \boldsymbol {D},\tag{43}
$$

where D is a diagonal matrix with the $( ( k - 1 ) L J + i ) \cdot$ th diagonal element equals to $\mu _ { v _ { k , i }  \eta _ { k , i } }$ . Hence, by using the ELBO-based method in [8], the solution of (41) can be obtained by

$$
\mu_ {\eta_ {k, i} \to v _ {k, i}} = | m _ {(k - 1) L J + i} | ^ {2} + \phi_ {(k - 1) L J + i},\tag{44}
$$

where $m _ { ( k - 1 ) L J + i }$ and $\phi _ { ( k - 1 ) L J + i }$ are the $\{ ( k - 1 ) L J + i \} { - \ t h }$ entry of m and the $\{ ( k \stackrel { \cdot } { - } 1 ) \stackrel { \cdot } { L } J + i \}$ -th diagonal element of Φ, respectively. Then $\pi _ { \zeta _ { k , i } \to s _ { k , i } }$ is approximated as

$$
\pi_ {\zeta_ {k, i} \to s _ {k, i}} = \min \left(\frac {\mu_ {\eta_ {k , i} \to v _ {k , i}}}{\gamma_ {k , 1} / \gamma_ {k , 2}}, 1\right),\tag{45}
$$

Similarly, $\varpi _ { v _ { k , i } \to \eta _ { k , i } }$ can be approximated as

$$
\mu_ {v _ {k, i} \to \eta_ {k, i}} = \mathbb {E} _ {\varpi_ {v _ {k, i} \to \eta_ {k, i}}} [ v _ {k, i} ] = \frac {\gamma_ {k , 1}}{\gamma_ {k , 2}} \pi_ {s _ {k, i} \to \zeta_ {k, i}}.\tag{46}
$$

Then, we approximate the mean of the Gamma distribution $\gamma _ { k , 1 } / \gamma _ { k , 2 }$ by $\kappa _ { k }$ , where $\kappa _ { k }$ is the mean of the largest $\lfloor 3 L J \rho _ { s } \rceil$ elements in $\{ \mu _ { \eta _ { k , i } \to v _ { k , i } } \} _ { i = 1 } ^ { L J }$ . For inactive devices, this approximation is not accurate because $\{ \mu _ { \eta _ { k , i } \to v _ { k , i } } \} _ { i = 1 } ^ { L J }$ has no information about the Gamma distribution. To address this problem, we use the information of detected active devices in the last iteration to help inactive devices. Let $\kappa _ { 1 } ^ { \prime } \geq . . . \geq \kappa _ { K } ^ { \prime }$ be the reordered sequence of $\kappa _ { 1 } , \ldots , \kappa _ { K }$ , and $\begin{array} { r } { K ^ { + } = \sum _ { k } \hat { \alpha } _ { k } } \end{array}$ the number of detected active devices, where $\hat { \alpha } _ { k }$ is given by (47) in the last iteration. We suppose that in the current iteration, the devices corresponding to the largest $\theta _ { 1 } K ^ { + } ~ \kappa _ { k } ^ { \prime } s$ are active, and their $\kappa _ { k } \mathbf { S }$ are calculated by $\lfloor 3 L J \rho _ { s } \rceil$ , where $0 <$ $\theta _ { 1 } < 1$ . The left $K - \theta _ { 1 } K ^ { + }$ devices’ $\kappa _ { k }$ is approximated by $1 / ( \theta _ { 2 } K ^ { + } ) \textstyle \sum _ { k = 1 } ^ { \theta _ { 2 } K ^ { + } } \kappa _ { k } ^ { \prime }$ , where $\theta _ { 2 } \geq 1$ .The detailed derivation of the approximations in (41)-(46) can be found in [8].

The above messages are updated iteratively until the algorithm converges. Then, we use the estimate $\hat { h } = m$ to recover the channel $\hat { G } _ { u }$ based on (16a), and estimate the device activity as

$$
\hat {\alpha} _ {k} = \left\{ \begin{array}{l l} 1, & \text { if } \rho \pi_ {\psi_ {k} \to \alpha_ {k}} > (1 - \rho) (1 - \pi_ {\psi_ {k} \to \alpha_ {k}}), \\ 0, & \text { if } \rho \pi_ {\psi_ {k} \to \alpha_ {k}} \leq (1 - \rho) (1 - \pi_ {\psi_ {k} \to \alpha_ {k}}), \end{array} \right. \quad \forall k.\tag{47}
$$

## C. Overall Algorithm and Complexity

The overall MVSP algorithm is summarized in Algorithm 1. We now analyze the computational complexity of the MVSP algorithm. The complexity in step 5 is $\mathsf { \tilde { O } } ( R ^ { \bar { 3 } } + R ^ { 2 } Q )$ . The complexities in steps 8, 10, and 11 are all $\mathcal { O } ( Q )$ . The complexity in step 13 is ${ \mathcal { O } } ( Q + K )$ . Thus, the computational complexity of the MVSP algorithm is dominated by step 6, and is given by $\mathcal { O } \left( T _ { \mathrm { o u t } } ( T _ { \mathrm { i n 1 } } ( R ^ { 3 } + R ^ { 2 } Q + Q ) + K ) \right)$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 1 MVSP Algorithm
Input: y, A,  $T_{out}$ ,  $T_{in1}$ ,  $T_{in2}$ 
for  $t_{out} = 1$  to  $T_{out}$  do
    $\hat{\mu} = [\mu_{v_{1,1} \to \eta_{1,1}}, \ldots, \mu_{v_{K,LK} \to \eta_{K,LJ}}]^{\mathrm{T}};$ 
    for  $t_{in1} = 1$  to  $T_{in1}$  do
    D = diag( $\hat{\mu}$ );
    Compute m and  $\Phi$  by using (42) and (43);
    Update  $\hat{\mu} = [\hat{\mu}_{\eta_{1,1} \to v_{1,1}}, \ldots, \hat{\mu}_{\eta_{K,LJ} \to v_{K,LJ}}]^{\mathrm{T}}$  with (44);
    end
    Compute  $\{\pi_{\zeta_{k,i} \to s_{k,i}}\}$  based on (45) and
    $[\mu_{\eta_{1,1} \to v_{1,1}}, \ldots, \mu_{\eta_{K,LJ} \to v_{K,LJ}}]^{\mathrm{T}} = \hat{\mu};$ 
    for  $t_{in2} = 1$  to  $T_{in2}$  do
    Compute  $\{\varpi_{k,i}^{j}\}$  based on (26a);
    Compute  $\{\pi_{\chi_{k} \to s_{k,i}}\}$  based on (33)-(35);
    end
    Compute  $\{\pi_{\chi_{k} \to \alpha_{k}}\}, \{\hat{\alpha}_{k}\}$ , and  $\{\mu_{v_{k,i} \to \eta_{k,i}}\}$  by (30b), (47) and (46), respectively;
end
Output:  $\hat{h} = m$ ,  $\hat{\alpha}_{k}, \forall k$ .
</div>

## IV. EM-MVSP ALGORITHM

## A. Model Mismatch Problem

It is worth noting that the true delay and Doppler frequency shift of each path may not fall onto the given grid $\tau _ { k }$ and $\nu _ { k }$ which results in the model mismatch problem. To tackle this, we treat $\tau _ { k }$ and $\nu _ { k }$ involved in A as unknown parameters and consider a parametric dictionary learning method to improve the performance of the MVSP. To this end, we denote A as $\pmb { A } ( \omega )$ where $\omega = \{ \tau _ { 1 } , \dots , \tau _ { K } , \pmb { \nu } _ { 1 } , \dots , \pmb { \nu } _ { K } \}$ . We learn the parameter set ω through the EM method.

![](images/9d936466970cb7e98fe92e56433a5472ee48f8405bec737f7c97e5ae5fffd074.jpg)  
Fig. 7. The block diagram of the MVSP and the EM-MVSP. In the MVSP, the CE and DAD are conducted by two modules, respectively. In the EM-MVSP, the E-step obtains the posterior distribution $p ( \boldsymbol { h } | \boldsymbol { \dot { y } } , \boldsymbol { \omega } ^ { ( i ) } )$ by using the MVSP, and the M-step updates the parameters by maximizing the objective function $\mathcal { G } ( \omega , \omega ^ { ( i ) } )$ . The workflows of the MVSP and the EM-MVSP are given by Algorithm 1 and Algorithm 2, respectively.

## B. EM Framework

Each iteration of the EM method consists of two steps:

• E-step: To calculate the posterior distribution of hidden variables based on the estimates obtained in the previous iteration, and then formulate a function Q which is the posterior mean of the log-likelihood function with respect to the hidden variables;

• M-step: To maximize Q with respect to the hidden variables to update parameters.

E-Step and M-step iterate until converge. In our problem, the observed variables are the received signal y in (15), the hidden variables are the channel representation vector h, and the parameters to be estimated are ω. Note that the MVSP algorithm can provide approximate posterior distributions of h in the iteration. Therefore, in this problem, the key to updating ω is the M-step, i.e., to maximize the posterior mean of the log-likelihood function Q. Denote by $\boldsymbol { \omega } ^ { ( i ) }$ the parameter update obtained in the i-th iteration. Then the Q function is formulated as

$$
\begin{array}{r l} & {\mathcal {Q} (\pmb {\omega}, \pmb {\omega} ^ {(i)}) = \int_ {\pmb {h}} \ln p (\pmb {y}, \pmb {h} | \pmb {\omega}) p (\pmb {h} | \pmb {y}, \pmb {\omega} ^ {(i)})} \\ & {\qquad = \int_ {\pmb {h}} \ln p (\pmb {y} | \pmb {h}, \pmb {\omega}) p (\pmb {h} | \pmb {y}, \pmb {\omega} ^ {(i)})} \\ & {\qquad \times \int_ {\pmb {h}} \ln p (\pmb {h}) p (\pmb {h} | \pmb {y}, \pmb {\omega} ^ {(i)}).} \end{array}\tag{48}
$$

Note that the second term in (48) is irrelevant to ω. Therefore, M-step is equivalent to minimizing

$$
\mathcal {F} (\boldsymbol {\omega}, \boldsymbol {\omega} ^ {(i)}) = - \int_ {\boldsymbol {h}} \ln p (\boldsymbol {y} | \boldsymbol {h}, \boldsymbol {\omega}) p (\boldsymbol {h} | \boldsymbol {y}, \boldsymbol {\omega} ^ {(i)}).\tag{49}
$$

From the additive CSCG noise model in (15), we have

$$
p \left(\boldsymbol {y} | \boldsymbol {h}, \boldsymbol {\omega}\right) = \mathcal {C N} \left(\boldsymbol {y} - \boldsymbol {A} (\boldsymbol {\omega}) \boldsymbol {h}; \boldsymbol {0}, \sigma^ {2} \boldsymbol {I}\right).\tag{50}
$$

In each outer iteration of the MVSP algorithm, the posterior distribution of the channel representation h given by the CE module is approximated by

$$
p \left(\boldsymbol {h} | \boldsymbol {y}, \boldsymbol {\omega} ^ {(i)}\right) = \mathcal {C N} \left(\boldsymbol {h} - \boldsymbol {m} \left(\boldsymbol {\omega} ^ {(i)}\right); \boldsymbol {0}, \boldsymbol {\Phi} \left(\boldsymbol {\omega} ^ {(i)}\right)\right),\tag{51}
$$

where m $\left( \boldsymbol { \omega } ^ { ( i ) } \right)$ and $\Phi \left( \omega ^ { ( i ) } \right)$ are the posterior mean and the covariance matrix of h calculated based on y and $\pmb { A } \left( \omega ^ { ( i ) } \right)$ Plugging (50) and (51) into (49), we have

$$
\begin{array}{l} \mathcal {F} (\boldsymbol {\omega}, \boldsymbol {\omega} ^ {(i)}) = \frac {1}{\sigma^ {2}} \int_ {\boldsymbol {h}} \left(\boldsymbol {y} ^ {\mathrm{H}} \boldsymbol {y} - \boldsymbol {y} ^ {\mathrm{H}} \boldsymbol {A} (\boldsymbol {\omega}) \boldsymbol {h} - \boldsymbol {y} ^ {\mathrm{H}} \boldsymbol {A} ^ {\mathrm{H}} (\boldsymbol {\omega}) \boldsymbol {y} + \boldsymbol {h} ^ {\mathrm{H}} \boldsymbol {A} ^ {\mathrm{H}} (\boldsymbol {\omega}) \boldsymbol {A} (\boldsymbol {\omega}) \boldsymbol {h}\right) p (\boldsymbol {h} | \boldsymbol {y}, \boldsymbol {\omega} ^ {(i)}) \\ + \ln (\pi \sigma^ {2}). \end{array} \tag {5}\tag{52}
$$

Remove the irrelevant terms in (52) and define a new objective function

$$
\begin{array}{l} \mathcal {G} (\boldsymbol {\omega}, \boldsymbol {\omega} ^ {(i)}) = \int_ {\boldsymbol {h}} \left(- \boldsymbol {y} ^ {\mathrm{H}} \boldsymbol {A} (\boldsymbol {\omega}) \boldsymbol {h} - \boldsymbol {h} ^ {\mathrm{H}} \boldsymbol {A} ^ {\mathrm{H}} (\boldsymbol {\omega}) \boldsymbol {y} + \boldsymbol {h} ^ {\mathrm{H}} \boldsymbol {A} ^ {\mathrm{H}} (\boldsymbol {\omega}) \boldsymbol {A} (\boldsymbol {\omega}) \boldsymbol {h}\right) p \left(\boldsymbol {h} | \boldsymbol {y}, \boldsymbol {\omega} ^ {(i)}\right) \\ = - 2 \mathcal {R} \left(\boldsymbol {y} ^ {\mathrm{H}} \boldsymbol {A} (\boldsymbol {\omega}) \boldsymbol {m} \left(\boldsymbol {\omega} ^ {(i)}\right)\right) \\ + \operatorname{Tr} \left(\boldsymbol {A} ^ {\mathrm{H}} (\boldsymbol {\omega}) \boldsymbol {A} (\boldsymbol {\omega}) \int_ {\boldsymbol {h}} h h ^ {\mathrm{H}} p \left(\boldsymbol {h} | \boldsymbol {y}, \boldsymbol {\omega} ^ {(i)}\right)\right) \\ = - 2 \mathcal {R} \left(\boldsymbol {y} ^ {\mathrm{H}} \boldsymbol {A} (\boldsymbol {\omega}) \boldsymbol {m} \left(\boldsymbol {\omega} ^ {(i)}\right)\right) \\ + \operatorname{Tr} \left(\boldsymbol {A} ^ {\mathrm{H}} (\boldsymbol {\omega}) \boldsymbol {A} (\boldsymbol{\omega}) \boldsymbol{\Omega} ^ {(i)}\right), \end{array} \tag {53}
$$

where $\Omega ^ { ( i ) } = \Phi \left( { \omega ^ { ( i ) } } \right) + m \left( { \omega ^ { ( i ) } } \right) m ^ { \mathrm { H } } \left( { \omega ^ { ( i ) } } \right)$

In summary, in each update of ω through EM, our method is to calculate the posterior distribution of h and construct the objective function $\mathcal { G } \left( \omega , \omega ^ { ( i ) } \right)$ based on y and $\Omega ^ { ( i ) }$ . It is not easy to obtain an analytical solution to this problem with respect to both $\tau _ { k }$ and $\nu _ { k }$ . Therefore, we use the gradient descent method to minimize $\mathcal { G } \left( \omega , \omega ^ { ( i ) } \right)$ and then update ω in each iteration.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 2 EM-MVSP Algorithm
Input: y,  $\{x_{u}\}$ ,  $T_{out}$ ,  $T_{in}$ ,  $i_{max}$ .
1 Initialization:
 $i = 0, \omega^{(0)} = \{\tau_{1}^{(0)}, \ldots, \tau_{K}^{(0)}, \nu_{1}^{(0)}, \ldots, \nu_{K}^{(0)}\}$ ;
2 while the stopping criterion is not met do
3 Generate A ( $\omega^{(i)}$ ) based on  $\omega^{(i)}$  and  $\{x_{u}\}$ ;
4 With y and A ( $\omega^{(i)}$ ), calculate m ( $\omega^{(i)}$ ),  $\Phi(\omega^{(i)})$  and  $\hat{\alpha}_{k}(\omega^{(i)})$  by Algorithm 1;
5 Minimize (53) with respect to  $\tau_{k}$ , and obtain the updated  $\tau_{k}^{(i+1)}, \forall k$ ;
6 Minimize (53) with respect to  $\nu_{k}$ , and obtain the updated  $\nu_{k}^{(i+1)}, \forall k$ ;
7  $\omega^{(i+1)} = \{\tau_{1}^{(i+1)}, \ldots, \tau_{K}^{(i+1)}, \nu_{1}^{(i+1)}, \ldots, \nu_{K}^{(i+1)}\}, i = i + 1;$ 
8 end
Output:  $\hat{h} = m(\omega^{(i)})$ ,  $\hat{\alpha}_{k} = \hat{\alpha}_{k}(\omega^{(i)})$ .
</div>

![](images/acbd55cc8bf383a317a9e76f472fbb4010fbbc14e398fc040dccb6bd5fb5c8e4.jpg)

Fig. 8. Illustration of the simulated satellite-IoT system.  
![](images/53d635b54c5c8522a6ad93831f262a294460412b744a69eb1ec98bebf60b02f4.jpg)  
(a) CE performance

![](images/21fedb6d7e85e44c6474670b586e519d31952d6bb6985139967991dadb6ff463.jpg)  
(b) DAD performance  
Fig. 9. CE and DAD performances under various SNR and on-grid settings. Related parameters are K = 200, $\rho \ : = \ : 0 . 1$ , N = 4, L = 4, J = 24, $M = 3 2$ and $\alpha _ { e } = 5 0 ^ { \circ }$

## C. Overall Algorithm and Complexity

Algorithm 2 summarizes the EM-MVSP algorithm. The stopping criterion of the iteration is generally set t $0 ^ { 6 + } \| \omega ^ { ( i + 1 ) } -$ ${ \omega } ^ { ( \bar { i } ) } \bar { | | } ^ { 2 }$ is less than a small positive threshold or $i \geq i _ { \mathrm { m a x } } \mathrm { \stackrel { , } { } { } }$ where $i _ { \mathrm { m a x } }$ is the maximal number of iterations of the EM. The block diagram of the MVSP and the EM-MVSP is illustrated in Fig. 7.

We now analyze the computational complexity of the EM-MVSP algorithm. The complexity in step 3 is $\mathcal { O } \left( R Q \left( M + L J \right) \right)$ . The complexities in step 5 and step 6 are both $\mathcal { O } \left( Q ^ { 3 } + Q ^ { 2 } R \right)$ . As mentioned in Section IV-C, the complexity in step 4 is $\mathcal { O } ( T _ { \mathrm { o u t } } T _ { \mathrm { i n 1 } } ( R ^ { 3 } + R ^ { 2 } Q ) )$ . Thus, the computational complexity of the EM-MVSP algorithm is given by $\bar { \mathcal { O } } \big ( i _ { \mathrm { m a x } } \big ( Q ^ { 3 } + Q ^ { 2 } R + T _ { \mathrm { o u t } } \big ( T _ { \mathrm { i n 1 } } \big ( R ^ { 3 } + R ^ { 2 } Q + Q \big ) + K \big ) \big ) \big )$ ).

![](images/b09d93019116d13620379520e814fcca0faf16101fb2d93a72810fbf6348c3cb.jpg)  
(a) CE performance

![](images/967a8c04bd51cdfed3c30ce21d6d4f1ba4ff96edb3e505999696aecbdc302bc9.jpg)  
(b) DAD performance  
Fig. 10. CE and DAD performances under various numbers of cascaded OFDM symbols N and off-grid settings. Related parameters are $K = 1 0 0$ ρ = 0.2, L = 6, J = 20, SNR=20 dB, M = 16 and $\alpha _ { e } = 7 0 ^ { \circ }$

## V. SIMULATION RESULTS

In this section, we carry out simulations to demonstrate the effectiveness of the proposed algorithms. The CE and DAD performance are respectively measured in terms of NMSE and detection error probability $\begin{array} { r } { P _ { e } = \mathbb { E } [ 1 / K \sum _ { k } ( p ( \hat { \alpha } _ { k } = 0 | \alpha _ { k } = } \end{array}$ $1 ) + p ( \hat { \alpha } _ { k } = 1 | \alpha _ { k } = 0 ) ) ]$ over 100 independent trials. The signal-noise-ratio (SNR) is defined as $\begin{array} { r } { \sum _ { u } \| G _ { u } \pmb { x } _ { u } \| ^ { 2 } / ( R \sigma ^ { 2 } ) } \end{array}$ The baseline methods used for comparison include OMP [28], GAMP [29], structured TCS (STCS) [30], SBL [6], and pattern-coupled SBL (PCSBL) [31]. The iteration number of EM in EM-MVSP is 4. $\{ x _ { k , m , u } \}$ are generated from the standard complex Gaussian distribution. The parameters in the simulation are listed as follows. The satellite operates at a speed of 7 km/s in an orbit of 600 km, and the coverage of the beam is a circle with a diameter of 50 km. As shown in Fig. 8, device A and device B are at the border of the beam coverage, and the elevation angle between the satellite and device A is $\alpha _ { e }$ . The velocity of devices follows the uniform distribution with [0, 120] km/h, the delay spreading is 0.5 µs, the length of CP is $T _ { \mathrm { c p } } = 2 ~ \mu \mathrm { s }$ . We adopt the TDL-A channel model in [35]. The large-scale fading is compensated since it changes slightly over the devices in a beam. The total number of OFDM symbols in a transmission frame is $U N = 1 2$ , and the subcarrier spacing is $\Delta f = 1 5 ~ \mathrm { k H z }$

We first consider the scenario when there is no mismatch between the real channel and the grid-based model, that is, the delay and the Doppler frequency shift of each channel path fall onto the delay-Doppler grid. In Fig. 9(a) we show the CE NMSE versus the SNR. The proposed MVSP outperforms other baseline methods as SNR increases. In particular, due to the special structure of the measurement matrix discussed in Section II-E, we notice that GAMP and STCS behave poorly in this task, with an NMSE of 0 dB. PCSBL outperforms SBL but still has a large performance gap with the proposed MVSP algorithm. In the SNR range of [16, 24] dB, the MVSP algorithm is at least 5 dB better than other baseline methods in NMSE. Fig. 9(b) shows the detection error probability versus the SNR. We see that as the SNR increases, the P of GAMP, STCS, OMP, and SBL can hardly be improved. MVSP obviously outperforms the baseline methods, especially when the SNR is over 16 dB.

![](images/09dc71f02ee5418c90d024b459242226312794a69ad38b3d9a26345582f4eb2a.jpg)  
(a) CE performance

![](images/d46912064f927485f1bf187543844f6572f1c7e07d07c9cb2bf2d9207422b4cc.jpg)  
(b) DAD performance  
Fig. 11. CE and DAD performances under various SNR and off-grid settings, and $\alpha _ { e } = 5 0 ^ { \circ }$ . Related parameters are $K = 2 0 0 , \rho = 0 . 1 , \tilde { N } \stackrel { - } { = } 4 , \ L = \bar { 4 } ,$ $J = 2 4$ and $M = 3 2$

We further consider the mismatch between the real channel and the grid-based model, namely, the off-grid scenario. Fig. 10(a) shows the NMSE against the number of repeated OFDM symbols N in a super-symbol. As N increases, it is interesting that different methods have different trends since more repeated OFDM symbols can improve the frequency resolution, but also results in the correlation of measurement matrix. The NMSEs of GAMP and OMP increase because they are sensitive to measurement matrix, and repeated OFMD symbols result in performance degradation. As for PCSBL and SBL, their NMSEs first slightly decrease and then increase. Then, MVSP is more robust to the measurement matrix, with significant performance gain as N increases. We see that for MVSP more than 4 dB gain can be obtained from repeated OFDM symbols. When $N \ > \ 4 .$ almost all the algorithms have a performance degradation due to the measurement matrix correlation. In Fig. 11(a), we show detection error probability against N. The trade-off between frequency resolution improvement and measurement matrix correlation is also obvious, which demonstrates the effectiveness of cascaded OFDM symbols.

![](images/a60e28b864884f8c1f06bcc026ababb1604642eb8426d562c70fda50c7c074b3.jpg)  
(a) CE performance

![](images/a82a0c827473ef76ad4e1a078cd66bb3ded0ab1f8b077622501639d03398704a.jpg)  
(b) DAD performance  
Fig. 12. CE and DAD performances under various SNR and off-grid settings, and $\alpha _ { e } = 9 0 ^ { \circ }$ . Related parameters are $K = 2 0 0 , \rho = 0 . 1 , \tilde { N } \stackrel {  } { = } 4 , \ L = \bar { 4 } ,$ $J = 2 4$ and $M = 3 2$

Then we show the NMSE performance against the SNR with $\alpha _ { e } ~ = ~ 5 0 ^ { \circ }$ in Fig. 11(a). As the SNR increases, MVSP and EM-MVSP are at least 4 and 6 dB better than other baseline methods in NMSE, respectively. The proposed algorithms also behave well in DAD as shown in Fig. 11(b). We notice that PCSBL, MVSP, and EM-MVSP have a significant performance gap compared with other methods in the considered SNR range, and their performance is similar at a lower SNR. This is because these three methods all consider the channel block-sparsity structure, but one-dimension blocksparsity in PCSBL and two-dimension block-sparsity in MVSP and EM-MVSP. In Fig. 12, we further consider the scenario with elevation angle $\alpha _ { e } ~ = ~ 9 0 ^ { \circ }$ , where the Doppler effect is more severe. We see that MVSP and EM-MVSP still outperform the baselines. Compared with PCSBL, EM-MVSP have a performance gain of more than 3 dB in NMSE and one order of magnitude in $P _ { e }$ . Thus, the proposed MVSP and

![](images/6f1957452db1337a6ce60750f881344e9faa3e37b98a5f5ff3be15b33352ac07.jpg)  
(a) CE performance

![](images/c18975c90f3d66f0c0c11197710fe51a9f297c9b8c85927bad294d291adf4f9f.jpg)  
(b) DAD performance  
Fig. 13. CE and DAD performances under various sparsity ρ and off-grid settings. Related parameters are $K = 2 0 0$ , N = 4, L = 4, J = 20, SNR = 24 dB, $M = 3 2$ and $\alpha _ { e } = 5 0 ^ { \circ }$

EM-MVSP algorithms show performance advantages under different Doppler effects.

Fig. 13 shows the CE and DAD performances of all the algorithms under varying sparsity $\rho .$ The proposed MVSP and EM-MVSP have a considerable performance gap within the considered sparsity range. Even at $\rho = 0 . 2 , \ \mathrm { i . e . }$ , about 40 active devices access to the satellite, $P _ { e }$ of EM-MVSP can reach $1 0 ^ { - 2 }$ , which demonstrates the advantage of the proposed algorithms for massive connectivity in satellite-IoT systems.

## VI. CONCLUSION

In this paper, we studied the joint DAD and CE for GF-NORA in LEO satellite-IoT. We developed an OFDM-symbol repetition technique to better distinguish the Doppler shifts of the LEO satellite channel. We established a grid-based parametric system model, and showed that joint DAD and CE can be formulated as a CS problem. However, we pointed out that the measurement matrix of the problem exhibits a special correlation structure, so that existing Bayesian CS algorithms such as AMP and Turbo-CS do not behave well. To address this issue, we proposed the MVSP algorithm which is robust to the sensing matrix and can efficiently exploit the channel sparsity in the delay-Doppler-user domain. We then used the EM method to learn the grid parameters and further improve the performance of MVSP. Simulation results demonstrated that the proposed algorithms significantly outperform the counterparts’ methods.

## REFERENCES

[1] L. Atzori, I. A. Iera, and M. Giacomo, “The Internet of Things: A survey,” Comput. Netw., vol. 54, pp. 2787–2805, May 2010.

[2] J. Chen, K. Hu, Q. Wang, Y. Sun, Z. Shi, and S. He, “Narrowband Internet of Things: Implementations and applications,” IEEE Internet Things J., vol. 4, no. 6, pp. 2309–2314, Dec. 2017.

[3] L. Liu, E. G. Larsson, W. Yu, P. Popovski, C. Stefanovic, and E. de Carvalho, “Sparse signal processing for grant-free massive connectivity: A future paradigm for random access protocols in the Internet of Things,” IEEE Signal Process. Mag., vol. 35, no. 5, pp. 88–99, Sep. 2018.

[4] J. Ding, M. Nemati, C. Ranaweera, and J. Choi, “IoT connectivity technologies and applications: A survey,” IEEE Access, vol. 8, pp. 67646–67673, 2020.

[5] D. L. Donoho, A. Maleki, and A. Montanari, “Message-passing algorithms for compressed sensing,” Proc. Nat. Acad. Sci. USA, vol. 106, no. 45, pp. 18914–18919, 2009.

[6] M. E. Tipping, “Sparse Bayesian learning and the relevance vector machine,” J. Mach. Learn. Res., vol. 1, pp. 211–244, Sep. 2001.

[7] J. Ma, X. Yuan, and L. Ping, “Turbo compressed sensing with partial DFT sensing matrix,” IEEE Signal Process. Lett., vol. 22, no. 2, pp. 158–161, Feb. 2015.

[8] M. Zhang, X. Yuan, and Z.-Q. He, “Variance state propagation for structured sparse Bayesian learning,” IEEE Trans. Signal Process., vol. 68, pp. 2386–2400, 2020.

[9] Z. Chen, F. Sohrabi, and W. Yu, “Sparse activity detection for massive connectivity,” IEEE Trans. Signal Process., vol. 66, no. 11, pp. 1890–1904, Apr. 2018.

[10] T. Liu, S. Jin, C.-K. Wen, M. Matthaiou, and X. You, “Generalized channel estimation and user detection for massive connectivity with mixed-ADC massive MIMO,” IEEE Trans. Wireless Commun., vol. 18, no. 6, pp. 3236–3250, Jun. 2019.

[11] M. Ke, Z. Gao, Y. Wu, X. Gao, and R. Schober, “Compressive sensingbased adaptive active user detection and channel estimation: Massive access meets massive MIMO,” IEEE Trans. Signal Process., vol. 68, pp. 764–779, 2020.

[12] Z. Zhang, Y. Li, C. Huang, Q. Guo, C. Yuen, and Y. L. Guan, “DNNaided block sparse Bayesian learning for user activity detection and channel estimation in grant-free non-orthogonal random access,” IEEE Trans. Veh. Technol., vol. 68, no. 12, pp. 12000–12012, Dec. 2019.

[13] Q. Zou, H. Zhang, D. Cai, and H. Yang, “A low-complexity joint user activity, channel and data estimation for grant-free massive MIMO systems,” IEEE Signal Process. Lett., vol. 27, pp. 1290–1294, 2020.

[14] T. Ding, X. Yuan, and S. C. Liew, “Sparsity learning-based multiuser detection in grant-free massive-device multiple access,” IEEE Trans. Wireless Commun., vol. 18, no. 7, pp. 3569–3582, Jul. 2019.

[15] M. de Sanctis, E. Cianca, G. Araniti, I. Bisio, and R. Prasad, “Satellite communications supporting internet of remote things,” IEEE Internet Things J., vol. 3, no. 1, pp. 113–123, Feb. 2016.

[16] M. Asad Ullah, K. Mikhaylov, and H. Alves, “Massive machine-type communication and satellite integration for remote areas,” IEEE Wireless Commun., vol. 28, no. 4, pp. 74–80, Aug. 2021.

[17] M. Centenaro, C. E. Costa, F. Granelli, C. Sacchi, and L. Vangelista, “A survey on technologies, standards and open challenges in satellite IoT,” IEEE Commun. Surveys Tuts., vol. 23, no. 3, pp. 1693–1720, May 2021.

[18] X. Lin et al., “5G new radio evolution meets satellite communications: Opportunities, challenges, and solutions,” in 5G and Beyond. Cham, Switzerland: Springer, 2021, pp. 517–531.

[19] A. Gaber, M. A. ElBahaay, A. Maher Mohamed, M. M. Zaki, A. Samir Abdo, and N. AbdelBaki, “5G and satellite network convergence: Survey for opportunities, challenges and enabler technologies,” in Proc. 2nd Novel Intell. Lead. Emerg. Sci. Conf. (NILES), Giza, Egypt, Oct. 2020, pp. 366–373.

[20] O. Kodheli, A. Guidotti, and A. Vanelli-Coralli, “Integration of satellites in 5G through LEO constellations,” in Proc. IEEE Global Commun. Conf. (GLOBECOM), Singapore, Dec. 2017, pp. 1–6.

[21] Z. Zhang et al., “User activity detection and channel estimation for grantfree random access in LEO satellite-enabled Internet of Things,” IEEE Internet Things J., vol. 7, no. 9, pp. 8811–8825, Sep. 2020.

[22] L. Zhen, H. Qin, B. Song, R. Ding, X. Du, and M. Guizani, “Random access preamble design and detection for mobile satellite communication systems,” IEEE J. Sel. Areas Commun., vol. 36, no. 2, pp. 280–291, Feb. 2018.

[23] L. Zhen, A. K. Bashir, K. Yu, Y. D. Al-Otaibi, C. H. Foh, and P. Xiao, “Energy-efficient random access for LEO satellite-assisted 6G internet of remote things,” IEEE Internet Things J., vol. 8, no. 7, pp. 5114–5128, Apr. 2021.

[24] Y. Liu and Z. Tan, “Carrier frequency offset estimation for OFDM systems using repetitive patterns,” Radioengineering, vol. 21, no. 3, pp. 823–830, 2012.

[25] M. Morelli and U. Mengali, “Carrier-frequency estimation for transmissions over selective channels,” IEEE Trans. Commun., vol. 48, no. 9, pp. 1580–1589, Sep. 2000.

[26] J.-W. Choi, J. Lee, Q. Zhao, and H.-L. Lou, “Joint ML estimation of frame timing and carrier frequency offset for OFDM systems employing time-domain repeated preamble,” IEEE Trans. Wireless Commun., vol. 9, no. 1, pp. 311–317, Jan. 2010.

[27] H. Minn, V. K. Bhargava, and K. B. Letaief, “A robust timing and frequency synchronization for OFDM systems,” IEEE Trans. Wireless Commun., vol. 2, no. 4, pp. 822–839, Jul. 2003.

[28] J. A. Tropp and A. C. Gilbert, “Signal recovery from random measurements via orthogonal matching pursuit,” IEEE Trans. Inf. Theory, vol. 53, no. 12, pp. 4655–4666, Jan. 2007.

[29] Z.-Q. He, X. Yuan, and L. Chen, “Super-resolution channel estimation for massive MIMO via clustered sparse Bayesian learning,” IEEE Trans. Veh. Technol., vol. 68, no. 6, pp. 6156–6160, Jun. 2019.

[30] L. Chen, A. Liu, and X. Yuan, “Structured turbo compressed sensing for massive MIMO channel estimation using a Markov prior,” IEEE Trans. Veh. Technol., vol. 67, no. 5, pp. 4635–4639, May 2018.

[31] J. Fang, Y. Shen, H. Li, and P. Wang, “Pattern-coupled sparse Bayesian learning for recovery of block-sparse signals,” IEEE Trans. Signal Process., vol. 63, no. 2, pp. 360–372, Jan. 2015.

[32] S. Som and P. Schniter, “Approximate message passing for recovery of sparse signals with Markov-random-field support structure,” IN Proc. Int. Conf. Mach. Learn., Washington, DC, USA, Jul. 2011, pp. 1–15.

[33] M. Zhang, X. Kuai, F. Wang, and X. Yuan, “Variance state propagation for channel estimation in underwater acoustic massive MIMO-OFDM with clustered channel sparsity,” in Proc. IEEE/CIC Int. Conf. Commun. China (ICCC Workshops), Xiamen, China, Jul. 2021, pp. 233–238.

[34] D. Bertsekas and J. N. Tsitsiklis, Introduction to Probability. Nashua, NH, USA: Athena Scientific, 2008.

[35] Study on New Radio (NR) to Support Non-Terrestrial Networks, document TR 38.811 V15.4.0 Release 15, 3Gpp, Sep. 2020.

![](images/eef3fea4fd49a70c82a018e12bc5c5ea3bec84cd236fa4a6c1c9b73c019b90b7.jpg)

Yong Zuo received the B.E. degree in communication engineering from Zhejiang University, China, in 2007, and the Ph.D. degree in communication engineering from the Chinese Academy of Sciences (CAS), China, in 2012. From 2012 to 2015, he was a Research Scientist with the ALU Bell Laboratories, where he worked in 5G standardization, network optimization algorithm design, and machine learning fields. He is currently an Associate Professor with the College of Electronic Science and Technology, National University of Defense Technology, China.

He is also an Adjunct Professor with the Zhejiang Laboratory, Institute of Intelligent Network. His research interests include machine learning, satellite communications, the Internet of Things, and wireless communications, including but not limited to distributed learning, intelligent communications, and Bayesian approximate inference.

![](images/a092820cb362750cdf633eb65f3070b34ce58ff6fbe1de17299c6ca9164227d3.jpg)

Mingyang Yue received the B.S. degree in communication engineering from the School of Information and Communication Engineering, University of Electronic Science and Technology of China, in 2020. He is currently pursuing the Ph.D. degree in electrical and information engineering with the National Key Laboratory on Wireless Communications, University of Electronic Science and Technology of China. His research interests include wireless communications, compressed sensing, and machine learning.

![](images/0aec8f55854592136eab0770a649e7198fa95fc01789a0337995b44106836a78.jpg)

Mingchen Zhang received the B.S. degree in communication engineering from Harbin Engineering University, Harbin, China, in 2017. He is currently pursuing the Ph.D. degree in information and communication engineering with the University of Electronic Science and Technology of China, Chengdu, China.

![](images/001869a8edac9c14e4d8f6ed119b2b9cc3910bb22ee5411b3d6f952a1733278b.jpg)

Sixian Li received the B.S. degree from the School of Communication and Information Engineering, Chongqing University of Posts and Telecommunications, Chongqing, China, in 2018, and the M.S. degree in communication and information system from the University of Electronic Science and Technology of China, Chengdu, China, in 2021.

![](images/05dfbacd5d4569a94b61ddd495053dc342dd3f52060ee360c27e7808057153a1.jpg)

Shaojie Ni received the Ph.D. degree from the National University of Defense Technology. He is currently a Professor with the Department of Electronic Science, National University of Defense Technology, and also the Satellite Navigation Expert. He has long been involved in BeiDou navigation satellite system construction and application promotion work. He is also responsible for more than ten projects as the main director.

![](images/095c679b32fe17e2995ac6dd1f06e9555b29a59be44abfcb6c6c071d55b1a28b.jpg)

Xiaojun Yuan (Senior Member, IEEE) received the Ph.D. degree in electrical engineering from the City University of Hong Kong in 2009. From 2009 to 2011, he was a Research Fellow with the Department of Electronic Engineering, City University of Hong Kong. He was also a Visiting Scholar with the Department of Electrical Engineering, University of Hawaii at Manoa, in Spring 2009 and Summer 2009 and 2010. From 2011 to 2014, he was a Research Assistant Professor with the Institute of Network Coding,

The Chinese University of Hong Kong. From 2014 to 2017, he was an Assistant Professor with the School of Information Science and Technology, ShanghaiTech University. He is currently a state-specially-recruited Professor with the National Key Laboratory on Wireless Communications, Universit of Electronic Science and Technology of China. His research interests cover a broad range of signal processing, machine learning, and wireless communications, including but not limited to intelligent communications, structured signal reconstruction, Bayesian approximate inference, and distributed learning. He has published over 220 peer-reviewed research papers in the leading international journals and conferences in the related areas. He has served on several technical programs for international conferences.

He was a co-recipient of the Best Paper Award of IEEE International Conference on Communications (ICC) 2014, a co-recipient of the Best Journal Paper Award of IEEE Technical Committee on Green Communications and Computing (TCGCC) 2017, and a co-recipient of IEEE Heinrich Hertz Award for Best Communication Letter 2022. He was an Editor of IEEE LEADING JOURNALS, including IEEE TRANSACTIONS ON WIRELESS COMMUNICATIONS and IEEE TRANSACTIONS ON COMMUNICATIONS.
# OTFS-SDMA for Massive Grant-Free Random Access in LEO Satellite Internet of Things

Qiqi Ren , Ying Li , Member, IEEE, Zhaoji Zhang , Member, IEEE, and Shan Lu , Member, IEEE

Abstract—Low earth orbit (LEO) satellite-based Internet of Things (IoT) has great potential to provide seamless global coverage, but the large propagation delay and severe Doppler shift in terrestrial-satellite link (TSL) will become the most challenging problem. To handle these challenges and facilitate massive grant-free random access, we propose an orthogonal time frequency space-based scramble-division multiple access (OTFS-SDMA) scheme, where the scrambling technique is used to tackle the correlated TSL channels between neighboring devices. At the receiver, we first propose a user activity detection (UAD) method based on capturing the dominant line-of-sight (LoS) path, without relying on the assumption of a static TSL. To facilitate accurate channel estimation (CE) against severe Doppler shifts, we exploit prior information about satellite velocity to detect the angles of arrival (AoAs) of active devices with the two-dimensional multiple signal classification (2D-MUSIC) algorithm, and further estimate the Doppler shifts. Building on the Doppler estimation, the orthogonal matching pursuit (OMP) algorithm is used to estimate the sparse TSL channel in the time-delay (TD) domain. In accordance with the OTFS-SDMA scheme, we propose a crossdomain elementary signal estimator (CD-ESE) for multi-user detection (MUD). In the CD-ESE MUD structure, both bitlevel and symbol-level scrambling sequences help to distinguish neighboring active devices with correlated TSL channels, and the channel decoder works in conjunction with the CD-ESE to enhance MUD accuracy. Simulation results are provided to demonstrate the superior performance of the proposed OTFS-SDMA scheme over the state-of-the-art solutions.

Index Terms—Internet of Things (IoT), low earth orbit (LEO) satellite, grant-free random access (GF-RA), orthogonal time frequency space (OTFS), scramble-division multiple access (SDMA).

## I. INTRODUCTION

ATELLITE communications are expected to play a pivotal S role in the future sixth generation (6G) wireless systems [1], [2], [3]. Numerous projects have been launched to incorporate satellite communications into future Internet of Things (IoT), such as SpaceX’s Starlink, Amazon’s Project Kuiper, and China Satellite Network Hongyan [4]. Among various IoT applications, there is an increasing demand for services in the remote areas, such as deserts, islands, forests, and marine regions [5]. However, due to the uneven infrastructure deployment and unstable wireless environment, the traditional terrestrial networks struggle to achieve the seamless global coverage and flexible network access [6]. In this regard, the low-earth-orbit (LEO) satellite communications provide a promising solution for enabling IoT services [7].

Different from the terrestrial communication networks, LEO satellite communications typically suffer from a large propagation delay caused by the extremely long terrestrial-satellite link (TSL) [8]. The traditional grant-based random access (GB-RA) mechanism with a tedious handshake procedure will further aggravate access latency, and is thus not suitable for satellite communications. As an alternative, the grant-free random access (GF-RA) mechanism has recently emerged as a promising random access solution for LEO satellite IoT [9], [10], [11], [12], [13]. In GF-RA systems, each active device directly transmits its pilots and data to the LEO satellite without waiting for permission. Also, due to the lack of coordination between satellites and IoT devices, the received signal at the receiver is often a superposition of signals from multiple active devices. In addition, the high-speed motion of LEO satellites causes severe Doppler shifts, which lead to the rapid time variations in the TSL [14]. This poses a greater challenge in addressing critical problems for GF-RA such as user activity detection (UAD), channel estimation (CE), and multi-user detection (MUD). Confronted with these challenges, how to design an efficient and reliable transceiver in the LEO satellite IoT has attracted a lot of attention.

## A. Related Works

In the framework of GF-RA, the UAD and CE problems have been extensively studied in terrestrial communication networks, and addressed by various compressed sensing (CS) algorithms, such as the block orthogonal matching pursuit (BOMP) algorithm [15], the approximate message passing (AMP) algorithm [16], the orthogonal AMP algorithm [17], a bilinear Bayesian inference algorithm [18], and some deep learning-based solutions [19], [20]. Furthermore, several schemes [21], [22] have been proposed to jointly tackle the UAD, CE, and MUD problems.

In contrast to the terrestrial networks, the LEO satellite communication systems exhibit some distinctive characteristics, including the long propagation delay, severe Doppler shift, and multi-path propagation with a dominant line-ofsight (LoS) path. Due to these features, it is hard to apply the aforementioned terrestrial GF-RA schemes [15], [16], [17], [18], [19], [20], [21], [22] to LEO satellite communications, and several works dedicated to LEO satellite IoT have been recently proposed. In [10], the authors propose a typical channel model based on Rician distribution for the TSL, and introduce a Bernoulli-Rician message passing with expectation-maximization algorithm to address the UAD and CE problems. For multiple-input multiple-output (MIMO) systems, [11] further proposes a Bayesian learning framework structured with tensors to tackle the joint UAD and CE problem. Furthermore, [12] designs a low latency and small overhead GF-RA scheme using the predetermined codebook of each device in LEO satellite IoT. To leverage the additional degrees of freedom in LEO satellite constellations, [13] proposes a multi-satellite cooperative processing mechanism to enhance overall system performance.

It is noted that these GF-RA schemes [10], [11], [12], [13] for LEO satellite IoT assume that the severe Doppler shifts caused by the high mobility of satellites can be perfectly compensated in advance. However, compensating for Doppler shifts imposes excessively stringent requirements on low-cost IoT devices [23]. In other words, for practical considerations, the Doppler shift is another unavoidable challenge for LEO satellite IoT. To combat the severe Doppler shifts in highmobility scenarios, a promising modulation technique called orthogonal time frequency space (OTFS) has been proposed [24], [25], [26], [27]. Different from the traditional orthogonal frequency division multiplexing (OFDM) technique, OTFS is a two-dimensional modulation, which effectively converts a time-varying channel in the time-frequency (TF) domain into an almost static channel in the delay-Doppler (DD) domain [28], [29], [30], [31]. Therefore, OTFS is inherently robust against Doppler shift and well-suited for transmission over the TSL. In addition, due to the lack of scatterers around the LEO satellite, the TSL channel exhibits significant sparsity in the DD domain, which is also beneficial for low-complexity transceiver design.

Recently, a few research works [32], [33], [34], [35], [36] have been proposed to incorporate OTFS modulation for GF-RA in LEO satellite-based IoT. These schemes can be categorized into two main types. The first category inserts pilots and guard intervals in the DD domain for the UAD and CE [32], [33], [34], which fully exploits the three-dimensional (3D) sparse channel structure in the delay-Doppler-angle domain with massive MIMO-OTFS. Nevertheless, due to channel spreading caused by fractional Doppler shifts, the compactness of the DD-domain channel could be destroyed, which gives rise to a significant increase in guard intervals. Alternatively, [35] and [36] utilize the time-delay (TD) domain training sequences (TS) to replace pilots and guard intervals in the DD domain, and introduce a TS-aided OTFS architecture. In this architecture, the authors propose a two-stage successive UAD and CE method, and design a parallel MUD algorithm. These OTFS-based GF-RA schemes [32], [33], [34], [35], [36] designed for LEO satellite IoT generally involve some ideal assumptions regarding TSL channel. For example, the phase compensation matrix caused by Doppler shifts is approximated as an all-ones matrix to simplify the UAD and CE problems in [32], [33], and [34], while the TSL channel is assumed to be unchanged at the UAD stage [35], [36].

## B. Motivation and Contributions

Although incorporating OTFS modulation in LEO satellite communications offers numerous benefits, the current works [32], [33], [34], [35], [36] typically rely on sufficiently static TSL to ensure reliable UAD and CE. However, this assumption is generally infeasible in practice due to the high mobility of LEO satellites. Additionally, with the dense deployment of IoT devices, neighboring terrestrial devices will experience strongly correlated TSL channels, while these channel correlation problems could seriously undermine the MUD accuracy. The traditional multiple access (MA) schemes, such as code division multiple access (CDMA) [37] and sparse code multiple access (SCMA) [38], can utilize different codewords to distinguish IoT devices, thereby mitigating the multi-user interference caused by channel correlations. Nevertheless, these schemes generally require the precise timing synchronization to align codewords across active devices in the received signal. It is difficult to realize in LEO satellite IoT networks due to the massive connectivity and sporadic access.

Therefore, in order to facilitate massive GF-RA under practical LEO satellite IoT, we propose an OTFS-based scramble-division multiple access (OTFS-SDMA) scheme. The main contributions of this paper are summarized as follows.

1) An OTFS-SDMA for massive grant-free random access scheme is proposed in LEO satellite IoT, where each device scrambles its OTFS signals using the specific bit-level and symbol-level scrambling sequences. In this way, SDMA enables an efficient multiplexing and mitigates the interference among devices, without the sophisticated channel scheduling and stringent timing synchronization.

2) We propose a separate UAD and CE strategy that is robust against Doppler shifts. Specifically, we provide a UAD method based on capturing the dominant LoS path, which does not depend on the assumption of a static TSL. To facilitate accurate CE against severe Doppler shifts, we propose an angle of arrival (AoA) aided CE method. By leveraging the prior information about satellite velocity, the Doppler shifts of active devices are directly related to their AoAs. In this way, we detect the AoAs of active devices with the two-dimensional multiple signal classification (2D-MUSIC) algorithm and then estimate their Doppler shifts, thereby eliminating temporal variations in the TSL channel. Building on the accurate Doppler estimation, the orthogonal matching pursuit (OMP) algorithm is further used to estimate the sparse TSL channel in the TD domain.

3) A cross-domain elementary signal estimator (CD-ESE) MUD structure is designed for OTFS-SDMA demodulation, where the original DD-domain information is recovered from the TD-domain received signal. This structure utilizes scrambling sequences to help separate multi-user data, and simulation results demonstrate its superior detection accuracy compared to the other stateof-the-art solutions.

## C. Organization

The remainder of this paper is organized as follows. Sec. II investigates the TSL channel model. In Sec. III, we introduce the transmitter and receiver structure of the proposed OTFS-SDMA scheme. In Sec. IV, we propose a separate UAD and CE strategy for the GF-RA paradigm. Then, in Sec. V, we design a cross-domain MUD algorithm based on the previous UAD and CE results. Simulation results are provided in Sec. VI. Finally, we conclude this paper in Sec. VII.

## D. Notations

The operators  and ⊗ represent the Hadamard product and Kronecker product, respectively. The transpose, conjugate transpose, inversion, and pseudo-inversion operations of a matrix are denoted by $( \cdot ) ^ { \mathrm { T } } , ( \cdot ) ^ { \mathrm { H } } , ( \cdot ) ^ { - 1 }$ , and $( \cdot ) ^ { \dagger }$ , respectively. $\bar { \jmath } = \sqrt { - 1 }$ denotes the imaginary unit. Besides, |·| and $\left\| \cdot \right\| _ { 2 }$ represent modulus and $\ell _ { 2 } { \mathrm { - n o r m } }$ , respectively. Let $| \mathcal { X } | _ { c }$ denote the cardinality of the set X. vec(X) is the column-wise vectorization of the matrix $\mathbf { X } ,$ and $v e c _ { M , N } ^ { - 1 } ( \mathbf { x } )$ is the matrix formed by folding a vector x into a $M \times N$ matrix by filling it column wise. x[m] is the m-th element of vector $\mathbf { x } ,$ and x[m : n] denotes the sub-vector of x that starts from x[m] and ends at x[n]. X[:, I] denotes the sub-matrix consisting of the columns of matrix X indexed by the ordered set I. The notation diag(x) denotes a diagonal matrix with the elements of x as its diagonal elements. $\langle \mathbf { x } _ { 1 } , \mathbf { x } _ { 2 } \rangle$ represents the inner product between $\mathbf { x } _ { 1 }$ and $\mathbf { x } _ { 2 }$ . dxe denotes the smallest integer satisfying dxe > x. The complex Gaussian random distribution with mean $\mu$ and variance $\sigma ^ { 2 }$ is denoted as $\mathcal { C N } ( \mu , \sigma ^ { 2 } )$ , and $U ( a , b )$ denotes the uniform distribution within the interval $( a , b )$ . Finally, ${ \mathbf I } _ { n }$ is the identity matrix of size $n \times n , \mathbf { 1 } _ { n \times m }$ is the $n \times m$ matrix of all ones, ${ \bf 0 } _ { n \times m }$ is the $n \times m$ zero matrix, $\varnothing$ denotes the empty set, and $\delta ( x )$ is the Dirac function.

## II. TERRESTRIAL SATELLITE LINK

As illustrated in Fig. 1, we consider a LEO satellite communication system, where the satellite simultaneously provides services to a number of single-antenna IoT devices. The LEO satellite is equipped with a uniform planar array (UPA) composed of $J = J _ { x } \times J _ { y }$ antennas, where $J _ { x }$ and $J _ { y }$ are the numbers of antennas along the x-axis and y-axis of the UPA, respectively. It is noted that IoT applications are commonly characterized by the bursty data transmission from randomly activated devices. In other words, within a given time interval, the number of active IoT devices $K _ { a }$ is smaller than the total number of IoT devices $K .$

The DD-domain channel from the k-th IoT device to the LEO satellite can be expressed as [36] and [40]

$$
\mathbf {h} _ {k} ^ {\mathrm{DD}} (\tau , \nu) = \sqrt {\frac {\gamma_ {k}}{\gamma_ {k} + 1}} h _ {k} ^ {\mathrm{LoS}} \delta \left(\tau - \tau_ {k} ^ {\mathrm{LoS}}\right) \delta \left(\nu - \nu_ {k} ^ {\mathrm{LoS}}\right) \mathbf {a} _ {k}
$$

![](images/929b7a13a1b103fae39c5b6b101d13bb7a8e1f1123bd3061017c5ef5b809da37.jpg)  
Fig. 1. Illustration of the LEO satellite-based IoT communication system.

$$
\begin{array}{c} + \sqrt {\frac {1}{\gamma_ {k} + 1}} \sum_ {q = 1} ^ {Q _ {k}} h _ {k, q} ^ {\mathrm{NLoS}} \delta \left(\tau - \tau_ {k, q} ^ {\mathrm{NLoS}}\right) \\ \delta \left(\nu - \nu_ {k, q} ^ {\mathrm{NLoS}}\right) \mathbf {a} _ {k}, \end{array}\tag{1}
$$

where $h _ { k } ^ { \mathrm { L o S } } , \tau _ { k } ^ { \mathrm { L o S } }$ , and $\nu _ { k } ^ { \mathrm { L o S } }$ denote the path gain, propagation delay, and Doppler shift of the LoS path, respectively. $\bar { h } _ { k , q } ^ { \mathrm { N L o S } }$ $\tau _ { k , q } ^ { \mathrm { N L o S } }$ , and $\nu _ { k , q } ^ { \mathrm { { \bar { N L o S } } } }$ denote the path gain, propagation delay, and Doppler shift of the q-th non-line of sight (NLoS) path, respectively. $\gamma _ { k }$ is the Rician factor, $Q _ { k }$ denotes the total number of NLoS paths, and $\mathbf { a } _ { k } \in \mathbb { C } ^ { J \times 1 }$ is the UPA’s steering vector for the LEO satellite. Further explanations of these parameters are detailed as follows.

## A. Path Gain

In the TSL, the transmitted signal from each active device would only experience a few propagation scatterers. Therefore, the LoS component in the TSL is dominant in power, while the NLoS components are much weaker. In other words, the TSL is commonly characterized by a large Rician factor $\gamma _ { k }$ . Meanwhile, the LoS path gain $h _ { k } ^ { \mathrm { L o S } }$ is expressed as $h _ { k } ^ { \mathrm { L o S } } = e ^ { \bar { \jmath } \varphi _ { k } }$ where the phase $\varphi _ { k }$ follows $U ( 0 , 2 \pi )$ . The NLoS components are commonly caused by signal scattering in the TSL, so that the NLoS path gain $h _ { k , q } ^ { \mathrm { N L o S } }$ follows $\mathcal { C N } ( 0 , \sigma _ { k , q } ^ { 2 } )$ , where $\sigma _ { k , q } ^ { 2 }$ is the variance of the q-th NLoS path.

## B. Propagation Delay and Delay Offset

The delay offset is defined as the propagation-delay difference between different IoT devices. It is noted that the coverage radius of the LEO satellite usually reaches tens or even hundreds of kilometers [8]. Such a vast coverage area implies that signals from different active devices may experience significantly different propagation delays. Consequently, the delay offset at the receiver is quite large. We assume that the major part of the delay offset can be compensated by configuring the timing advance information for each device [39]. In this way, the remnant part of the delay offset is only on the symbol level.

![](images/19890ed253436431b5d9928f2e0d0174a9847eea2daf7b5e87f2ea67d78e56dc.jpg)  
Fig. 2. The transmitter structure of the proposed OTFS-SDMA scheme for the GF-RA paradigm.

## C. Array Steering Vector

Since the satellite’s altitude is significantly higher than that of the terrestrial scatterers around IoT devices, we assume that the LoS and NLoS paths from the k-th device share the same AoAs [40]. Therefore, the UPA’s steering vector for the LEO satellite is written as

$$
\mathbf {a} _ {k} = \frac {1}{\sqrt {J}} \left[ e ^ {- \bar {\jmath} 2 \pi \frac {d}{\lambda} \cos (\theta_ {k} ^ {x}) \mathbf {j} _ {x}} \right] \otimes \left[ e ^ {- \bar {\jmath} 2 \pi \frac {d}{\lambda} \cos (\theta_ {k} ^ {y}) \mathbf {j} _ {y}} \right],\tag{2}
$$

where AoAs $\theta _ { k } ^ { x }$ and $\theta _ { k } ^ { y }$ are measured from the x-axis and yaxis of the UPA, respectively. $\mathbf { j } _ { x } = [ 0 , 1 , \cdots , J _ { x } - 1 ] ^ { \mathrm { T } } , \mathbf { j } _ { y } =$ $\left[ 0 , 1 , \cdots , J _ { y } - 1 \right] ^ { \mathrm { T } }$ , λ is the wavelength of carrier, and the antenna spacing d is assumed as $d = \lambda / 2$

## D. Doppler Shift

The Doppler shift of the k-th device $\nu _ { k } ^ { \mathrm { L o S } }$ is composed of two components, i.e., $\nu _ { k } ^ { \mathrm { L o S } } = \nu _ { k } ^ { \mathrm { L o S - S } } + \nu _ { k } ^ { \mathrm { L o S - T } }$ , where $\nu _ { k } ^ { \mathrm { L o S - S } }$ and $\nu _ { k } ^ { \mathrm { L o S - T } }$ are Doppler shifts caused by the mobility of the LEO satellite and terrestrial IoT device, respectively. Since the LEO satellite moves much faster than IoT devices, $\nu _ { k } ^ { \mathrm { L o S } }$ is mainly dominated by the mobility of the LEO satellite, $\mathrm { i . e . , }$ $\nu _ { k } ^ { \mathrm { L o S } } \approx \bar { \nu } _ { k } ^ { \mathrm { L o S - S } }$ . Similarly, for each NLoS path, we have $\nu _ { k , q } ^ { \mathrm { N L o S } } \approx$ $\nu _ { k , q } ^ { \mathrm { N L o S - S } }$ . Besides, the AoAs of the LoS and NLoS paths from the k-th device are almost identical. Therefore, it is reasonable to assume that the Doppler shift of the k-th device is simply characterized by one variable, i.e., $\nu _ { k } \approx \nu _ { k , q } ^ { \mathrm { N L o S } } \approx \nu _ { k } ^ { \mathrm { L o S } }$ [41], [42].

For notational convenience, we treat the LoS path as the 0-th propagation path, so that the terms $\begin{array} { r } { \sqrt { \frac { \gamma _ { k } } { \gamma _ { k } + 1 } } h _ { k } ^ { \mathrm { L o S } } } \end{array}$ and $\tau _ { k } ^ { \mathrm { L o S } }$ are denoted as $h _ { k , 0 }$ and $\tau _ { k , 0 }$ respectively. Similarly, for the NLoS paths, $\sqrt { \frac { 1 } { \gamma _ { k } + 1 } } h _ { k , q } ^ { \mathrm { N L o S } }$ and $\tau _ { k , q } ^ { \mathrm { N L o S } }$ are denoted as $h _ { k , q }$ and $\tau _ { k , q }$ with $q = \dot { 1 } , 2 , \cdots , Q _ { k }$ , respectively. In this way, the DDdomain TSL channel from the k-th device is simplified as

$$
\mathbf {h} _ {k} ^ {\mathrm{DD}} (\tau , \nu) = \sum_ {q = 0} ^ {Q _ {k}} h _ {k, q} \delta (\tau - \tau_ {k, q}) \delta (\nu - \nu_ {k}) \mathbf {a} _ {k}.\tag{3}
$$

Meanwhile, the time-varying channel impulse response (CIR) ${ \bf h } _ { k } ^ { \mathrm { T D } } ( t , \tau )$ can be obtained by performing the inverse Fourier transform (IFT) along the Doppler domain to $\mathbf { h } _ { k } ^ { \mathrm { D D } } ( \tau , \nu )$ , i.e.,

$$
\mathbf {h} _ {k} ^ {\mathrm{TD}} (t, \tau) = \int \mathbf {h} _ {k} ^ {\mathrm{DD}} (\tau , \nu) e ^ {\bar {\jmath} 2 \pi \nu (t - \tau)} d \nu ,\tag{4}
$$

where the superscript $\mathbf { \tilde { \Sigma } } ^ { 6 6 } \mathbf { T } \mathbf { D } ^ { 5 }$ refers to time-delay (TD) domain.

## III. OTFS-SDMA GRANT-FREE RANDOM ACCESS

In this section, we propose the following OTFS-SDMA scheme to facilitate the sharing of limited uplink resources among randomly activated devices in LEO satellite IoT. The transmitter and receiver designs under this OTFS-SDMA GF-RA scheme are explained as follows.

## A. Transmitter

The transmitter structure of the proposed OTFS-SDMA scheme is illustrated in Fig. 2. For the k-th active device, the input data sequence $\mathbf { b } _ { k }$ is first encoded into a codeword d . Then, the codeword ${ \bf d } _ { k }$ is input into an OTFS-SDMA modulation module, where $\mathbf { d } _ { k }$ is scrambled by a bit-level scrambling sequence $\tilde { \mathbf { u } } _ { k }$ in the bit scrambler. The bit-scrambled output is obtained as $\tilde { \mathbf { d } } _ { k } = \tilde { \mathbf { u } } _ { k }$ ⊕ d , where ⊕ denotes modulo-2 addition, and each device is assigned a unique bit-level scrambling sequence $\tilde { \mathbf { u } } _ { k }$ . Without loss of generality, the bitscrambled sequence $\tilde { \mathbf { d } } _ { k }$ is mapped to symbol vector $\mathbf { x } _ { k } ^ { \mathrm { { D D } } }$ via quadrature amplitude modulation (QAM). Subsequently, we rearrange the symbol vector $\mathbf { x } _ { k } ^ { \mathrm { { D D } } }$ into a DD-domain data matrix $\mathbf { X } _ { k } ^ { \mathrm { { D D } } } = v e c _ { M , N } ^ { \mathsf { { - 1 } } } ( \mathbf { x } _ { k } ^ { \mathrm { { D D } } } )$ by the multiplexer, where M and N are the resource dimensions of the delay domain and the Doppler domain, respectively. Denote $L _ { e n c }$ as the length of $\mathbf { d } _ { k } .$ , and $| \mathbb { X } | _ { c }$ as the cardinality of the QAM constellation set X. Then, we have $L _ { e n c } =  M N \mathrm { l o g } _ { 2 } | \mathbb { X } | _ { c }$ . Using the inverse symplectic finite Fourier transform (ISFFT), the DD-domain data matrix $\mathbf { X } _ { k } ^ { \mathrm { D D } } \in \mathbb { C } ^ { M \times N }$ is transformed into a TF-domain data matrix $\mathbf { X } _ { k } ^ { \mathrm { T F } } \in \mathbb { C } ^ { M \times N }$ , i.e.,

$$
\mathbf {X} _ {k} ^ {\mathrm{TF}} = \mathbf {F} _ {M} \mathbf {X} _ {k} ^ {\mathrm{DD}} \mathbf {F} _ {N} ^ {\mathrm{H}},\tag{5}
$$

![](images/6feca1af4b24d5ad8e30455e00a4521b958555459b497c5dc993947b5b25a755.jpg)

Fig. 3. Transmitted and received signal structures of the proposed OTFS-SDMA scheme [36].  
![](images/751e02efc59c8aeb62e7d2f2b94d864bf051d169f2f3cdff675c5c8d40758d0c.jpg)  
Fig. 4. The receiver structure of the OTFS-SDMA scheme for the GF-RA paradigm.

where $\mathbf { F } _ { M } \in \mathbb { C } ^ { M \times M }$ and $\mathbf { F } _ { N } \in \mathbb { C } ^ { N \times N }$ are discrete Fourier transform (DFT) matrices. Then, a scrambling matrix ${ \mathbf U } _ { k } \in \mathbb { \mathbf \Lambda }$ $\mathbb { C } ^ { M \times N }$ is imposed on the TF-domain data matrix $\mathbf { X } _ { k } ^ { \mathrm { T F } }$ , i.e.,

$$
\tilde {\mathbf {X}} _ {k} ^ {\mathrm{TF}} = \mathbf {U} _ {k} \odot \mathbf {X} _ {k} ^ {\mathrm{TF}}.\tag{6}
$$

Each IoT device is assigned a unique symbol-level scrambling matrix $\mathbf { U } _ { k }$ , where ${ \bf U } _ { k } [ m , n ] = e ^ { \bar { \jmath } \phi _ { k , m , n } }$ , and the phase $\phi _ { k , m , n }$ is independent and identically distributed (IID) for ∀k, m, n with $\phi _ { k , m , n } \sim U ( 0 , 2 \pi )$ . Furthermore, the Heisenberg transform is applied to convert the TF-domain data matrix $\tilde { \mathbf { X } } _ { k } ^ { \mathrm { T F } }$ into a TD-domain data matrix $ { \tilde { \mathbf { S } } } _ { k } \in \mathbb { C } ^ { M \times N }$ , i.e.,

$$
\tilde {\mathbf {S}} _ {k} = \mathbf {W} ^ {\mathrm{tx}} \odot (\mathbf {F} _ {M} ^ {\mathrm{H}} \tilde {\mathbf {X}} _ {k} ^ {\mathrm{TF}}).\tag{7}
$$

Without loss of generality, a rectangular window is adopted in this paper, i.e., we have ${ \bf W } ^ { \mathrm { t x } } = { \bf 1 } _ { M \times N }$ . In this case, the Heisenberg transform simplifies to the Fourier transform. To facilitate the identification of active devices and CIR estimation at the receiver, we insert a pilot matrix $\mathbf { C } _ { k } \in \mathbb { C } ^ { M _ { t } \times N }$ in front of $\tilde { \mathbf { S } } _ { k }$ , i.e., T

$$
\mathbf {S} _ {k} = \left[ \begin{array}{c c} \mathbf {C} _ {k} ^ {\mathrm{T}} & \tilde {\mathbf {S}} _ {k} ^ {\mathrm{T}} \end{array} \right] ^ {\mathrm{T}},\tag{8}
$$

where $\mathbf { S } _ { k } \in \mathbb { C } ^ { ( M + M _ { t } ) \times N }$ is the TD-domain matrix after inserting the pilot. Through the parallel-to-serial (P/S) converter, the OTFS frame vector $\begin{array} { r } { \begin{array} { r c l } { \mathbf { s } _ { k } } & { \in } & { \mathbb { C } ^ { ( N M + N M _ { t } ) \times 1 } } \end{array} } \end{array}$ is obtained as

$$
\mathbf {s} _ {k} = v e c (\mathbf {S} _ {k}) = \left[ \mathbf {c} _ {k, 1} ^ {\mathrm{T}}, \tilde {\mathbf {s}} _ {k, 1} ^ {\mathrm{T}}, \mathbf {c} _ {k, 2} ^ {\mathrm{T}}, \tilde {\mathbf {s}} _ {k, 2} ^ {\mathrm{T}}, \dots , \mathbf {c} _ {k, N} ^ {\mathrm{T}}, \tilde {\mathbf {s}} _ {k, N} ^ {\mathrm{T}} \right] ^ {\mathrm{T}},\tag{9}
$$

where $\widetilde { \mathbf { s } } _ { k , n }$ is referred to as an OTFS data symbol. The pilot vector ${ \bf c } _ { k , n }$ and OTFS data symbol $\widetilde { \mathbf { s } } _ { k , n }$ are taken from the nth column of $\mathbf { C } _ { k }$ and $\tilde { \mathbf { S } } _ { k }$ , respectively. In this way, the OTFS frame vector is structured as in Fig. 3. Finally, the vector $\mathbf { s } _ { k }$ is converted into a continuous-time signal $s _ { k } ( t )$ through the digital-to-analog converter (DAC), and transmitted over the TSL to the satellite.

## B. LEO Satellite Receiver

As illustrated in Fig. 4, the LEO satellite receiver consists of four cascaded modules, i.e., the analog-to-digital converter (ADC), the LoS capture (LoS-Cap) based UAD, the AoAaided CE, and the CD-ESE based MUD module. In the ADC, the received continuous-time signal $\mathbf { r } ( t )$ is sampled into discrete-time signals $\{ \mathbf { r } _ { 1 } , \mathbf { r } _ { 2 } , \cdots , \mathbf { r } _ { J } \}$ , where $\mathbf { r } _ { j }$ is the sampled output vector from the j-th received antenna. Then, the LoS-Cap UAD module identifies active devices by capturing the LoS component. Specifically, an IoT device is detected as active if its LoS-path power is large enough to be captured by the receiver with a matching pursuit method. Otherwise, it is inactive. Given the identified active devices, the AoA-aided CE module first detects the AoAs of active devices with the 2D-MUSIC method [43], and then estimates CIR via the OMP algorithm. Finally, we propose a CD-ESE MUD to facilitate multi-user data recovery and tackle the channel correlation problems between neighboring IoT devices. More details about these modules are provided in Sec. IV and Sec. V. Before that, we first consider the sampling operation at the ADC, which is elaborated as follows.

The ADC input $\mathbf { r } ( t ) = \{ r _ { 1 } ( t ) , r _ { 2 } ( t ) , \cdot \cdot \cdot , r _ { J } ( t ) \}$ contains the received continuous-time signal from J antennas. For the j-th antenna, the continuous-time signal $r _ { j } ( t )$ is written as

$$
r _ {j} (t) = \sum_ {k = 1} ^ {K} \int \alpha_ {k} \sqrt {P _ {k} g _ {k}} h _ {k, j} ^ {\mathrm{TD}} (t, \tau) s _ {k} (t - \tau) d \tau + w _ {j} (t),\tag{10}
$$

where $h _ { k , j } ^ { \mathrm { T D } } ( t , \tau )$ is the j-th element of ${ \bf h } _ { k } ^ { \mathrm { T D } } ( t , \tau )$ , and it represents the time-varying CIR from the k-th device to the j-th received antenna. $w _ { j } ( t )$ denotes the additive white Gaussian noise (AWGN), $g _ { k }$ is the large-scale fading factor, $P _ { k }$ is the transmission power of the k-th device. Without loss of generality,<sup>1</sup> we assume power compensation at each device, i.e., $P _ { k } g _ { k } = 1$ . For the activity indicator $\alpha _ { k }$ , we have $\alpha _ { k } = 1$ if the k-th device is active. Otherwise, $\alpha _ { k } = 0$ . In the ADC, we set the temporal sampling interval $T _ { s } = 1 / M \Delta f .$ , where $\Delta f$ is the frequency spacing between adjacent sub-carriers. In this way, the sampling interval $T _ { s }$ is equal to the symbol period in the transmitted continuous-time signal $s _ { k } ( t )$ , so that the discrete form of the sampled output $\mathbf { r } _ { j }$ can be obtained as

$$
\mathbf {r} _ {j} [ i ] = r _ {j} (t) \mid_ {t = i T _ {s}} = \sum_ {k = 1} ^ {K} \sum_ {l = 0} ^ {L} \alpha_ {k} h _ {k, j} ^ {\mathrm{TD}} [ i, l ] \mathbf {s} _ {k} [ i - l ] + \mathbf {w} _ {j} [ i ],\tag{11}
$$

where $0 \leq i \leq M _ { t } N + M N - 1 , { \bf r } _ { j } [ i ]$ represents the i-th element of the vector $\mathbf { r } _ { j } ,$ and the length of $\mathbf { r } _ { j }$ is $\left( M _ { t } N { + } M N \right)$ To ensure the validity of (11), we set $\begin{array} { r } { { \bf s } _ { k } [ i ^ { \prime } ] = 0 \mathrm { f o r } i ^ { \prime } < 0 . { \cal L } = } \end{array}$ $\left\lceil \operatorname* { m a x } _ { k , q } \frac { \tau _ { k , q } } { T _ { s } } \right\rceil$ , the sampled AWGN $\mathbf { w } _ { j } [ i ]$ follows $\mathcal { C N } ( 0 , \sigma _ { w } ^ { 2 } )$ and $h _ { k , j } ^ { \mathrm { T D } } [ i , l ]$ is the discrete form of the time-varying CIR $h _ { k , j } ^ { \mathrm { T D } } ( t , \tau )$ . The expression for $h _ { k , j } ^ { \mathrm { T D } } [ i , l ]$ is derived as [44]

$$
\begin{array}{r l} & h _ {k, j} ^ {\mathrm{TD}} [ i, l ] = h _ {k, j} ^ {\mathrm{TD}} (t, \tau) \mid_ {t = i T _ {s}, \tau = l T _ {s}} \\ & \qquad = \mathbf {a} _ {k} [ j ] \sum_ {q = 0} ^ {Q _ {k}} h _ {k, q} z ^ {\kappa_ {k} (i - l)} \mathrm{sinc} (l - \ell_ {k, q}), \end{array}\tag{12}
$$

where sin $: \mathrm { ( x ) } = \sin ( \pi \mathrm { x ) / ( \pi x ) }$ and $z = e ^ { \frac { \bar { \jmath } ^ { 2 \pi } } { ( M + M _ { t } ) N } } . \ell _ { k , q } =$ $M \Delta f \tau _ { k , q }$ and $\kappa _ { k } = N T \nu _ { k }$ are respectively the normalized delay and normalized Doppler shift, where $T = ( M + M _ { t } ) T _ { s }$ It is noted that $\ell _ { k , q }$ and $\kappa _ { k }$ are not necessarily integers. Here, we assume wide-band transmission for the OTFS-SDMA scheme, so that the symbol period is sufficiently small, and the channel delay $\tau _ { k , q }$ is divisible by the sampling interval $T _ { s } = 1 / M \Delta f$ [30], [31]. In this case, the normalized delays $\ell _ { k , q } , \forall k , q$ are integers, and $h _ { k , j } ^ { \mathrm { T D } } [ i , l ]$ can be further simplified as

$$
h _ {k, j} ^ {\mathrm{TD}} [ i, l ] = \mathbf {a} _ {k} [ j ] h _ {k} ^ {\mathrm{TD}} [ i, l ] = \mathbf {a} _ {k} [ j ] \sum_ {q = 0} ^ {Q _ {k}} h _ {k, q} z ^ {\kappa_ {k} (i - l)} \delta (l - \ell_ {k, q}).\tag{13}
$$

## IV. USER ACTIVITY DETECTION AND CHANNEL ESTIMATION

In current GF-RA schemes designed for LEO satellite IoT [10], [11], [34], [36], the UAD and CE problems are jointly formulated as a sparse signal recovery problem. These schemes assume the TSL channel to be static, and the impact of the Doppler shift is commonly ignored to simplify the problem. However, it is generally infeasible to put the assumptions of static TSL into practice due to the severe Doppler shifts in LEO communications. To address this problem, we propose a separate UAD and CE strategy. First, a Doppler shift-tolerant UAD method is presented. Then, we propose an

AoA-aided CE method, where the AoAs of active devices are estimated with the 2D-MUSIC algorithm [43], and further used to estimate the Doppler shifts and improve the CE accuracy.

## A. LoS-Cap UAD

As illustrated at the bottom of Fig. 3, the received signal $\mathbf { r } _ { j }$ at the j-th antenna consists of alternating data segments and pilot segments. We define the n-th received pilot segment $\mathbf { r } _ { j , n } ^ { \mathrm { p i l o t } } \in \mathbb { C } ^ { ( M _ { t } + L ) \times 1 }$ at the j-th antenna as $\mathbf { r } _ { j , n } ^ { \mathrm { p i l o t } } { = } \grave { \mathbf { r } } _ { j } [ ( n { - } 1 ) ( M { + }$ $M _ { t } ) : ( n - 1 ) ( M + M _ { t } ) + M _ { t } + L - 1 ]$ . In other words, $\mathbf { r } _ { j , n } ^ { \mathrm { p i l o t } }$ potentially contains the received signals of all the pilot vectors $\mathbf { c } _ { k , n } , \forall k$ , from the device with the smallest delay offset to the device with the largest delay offset. According to Eq. (11), the i-th element of the received pilot segment $\mathbf { r } _ { j , n } ^ { \mathrm { { p i l o t } } }$ is expressed as

$$
\begin{array}{l} \mathbf {r} _ {j, n} ^ {\text {pilot}} [ i ] = \mathbf {r} _ {j} [ i + (n - 1) (M _ {t} + M) ] \\ \qquad = \sum_ {k = 1} ^ {K} \sum_ {q = 0} ^ {Q _ {k}} \alpha_ {k} h _ {k, j} ^ {\mathrm{TD}} [ i ^ {\prime}, \ell_ {k, q} ] \widetilde {\mathbf {c}} _ {k, n} [ i - \ell_ {k, q} ] + \mathbf {w} _ {j} [ i ^ {\prime} ], \end{array}\tag{14}
$$

where $0 \leqslant i \leqslant M _ { t } + L - 1 , i ^ { \prime } = i + ( n - 1 ) ( M _ { t } + M )$ , and we denote $\widetilde { \mathbf { c } } _ { k , n }$ as the extended pilot vector to simplify notations. As shown in Fig. 3, the received pilot segment $\mathbf { r } _ { j , n } ^ { \mathrm { { p i l o t } } }$ is interfered by the trailing part of the $( n - 1 )$ -th OTFS data symbol and the beginning part of the n-th OTFS data symbol. In this way, the i-th element of $\widetilde { \mathbf { c } } _ { k , n }$ is written as

$$
\tilde {\mathbf {c}} _ {k, n} [ i ] = \left\{ \begin{array}{l l} \tilde {\mathbf {s}} _ {k, n - 1} [ M + i ], & i <   0 \\ \mathbf {c} _ {k, n} [ i ], & 0 \leqslant i <   M _ {t}. \\ \tilde {\mathbf {s}} _ {k, n} [ i - M _ {t} ], & M _ {t} \leqslant i \end{array} \right.\tag{15}
$$

To handle the complicated channel distribution of the TSL, the OMP algorithm, which does not require any prior channeldistribution information, is commonly used for UAD in [36]. However, this OMP-based approach still assumes static TSL within each pilot segment, and updates the channel estimates with the least squares (LS) method, which is vulnerable to the channel noise. Considering that the LoS component in the TSL is dominant in power, we propose an UAD method which only captures the LoS path to detect the activity of each device. Specifically, we assume that the k-th device is active, and its LoS path is indexed as $l = \ell _ { k , 0 }$ with $0 \le l \le L$ . Then, the pilot vector $\mathbf { c } _ { k , n }$ propagated through its LoS path is received in the subvector $\bar { \mathbf { r } _ { j , n , l } ^ { \mathrm { p i l o t } } } = \mathbf { r } _ { j , n } ^ { \mathrm { p i l o t } } [ l : l + M _ { t } - 1 ]$ . Considering that the LoS path has dominant power over the NLoS components, this case will produce a large correlation value $\rho _ { k , j , n } ( l ) \ =$ $\left. \mathbf { c } _ { k , n } , \mathbf { r } _ { j , n , l } ^ { \mathrm { p i l o t } } \right.$ for $\forall 1 \leqslant j \leqslant J$ and ∀1 $\leqslant n \leqslant N$ . Following this heuristic method, we detect the device activity and capture its LoS path as follows. Based on the calculated correlation coefficients, the activity of the k-th device can be identified by detecting the presence of its pilot vector in the received signal, i.e.,

$$
\hat {\alpha} _ {k} = \left\{ \begin{array}{l l} 1, & \quad \text { if } \max _ {0 \leqslant l \leqslant L} \frac {1}{N J} \sum_ {j = 1} ^ {J} \sum_ {n = 1} ^ {N} | \rho_ {k, j, n} (l) | \geqslant \eta \\ 0, & \quad \text { otherwise } \end{array} \right.
$$

(16)

where the power threshold is set as $\eta ~ = ~ \sqrt { \beta P _ { c } ^ { 2 } + \sigma _ { w } ^ { 2 } P _ { c } }$ $\begin{array} { r } { P _ { c } = \frac { 1 } { K N } \sum _ { k = 1 } ^ { K } \sum _ { n = 1 } ^ { N } \left. \mathbf { c } _ { k , n } \right. _ { 2 } ^ { 2 } . } \end{array}$ and $\beta = 0 . 5$ is the threshold factor<sup>2</sup> The identified active device set is denoted as $\hat { \boldsymbol A } =$ $\{ k | \hat { \alpha } _ { k } = 1 , 1 \leqslant k \leqslant K \}$ , and the estimated number of active devices is $\hat { K } _ { a } = \left| \hat { \mathcal { A } } \right| _ { c }$ . Then, the LoS-path index of each active

$$
\hat {\ell} _ {k, 0} = \arg \max _ {0 \leqslant l \leqslant L} \frac {1}{N J} \sum_ {j = 1} ^ {J} \sum_ {n = 1} ^ {N} | \rho_ {k, j, n} (l) |, \quad \forall k \in \hat {\mathcal {A}}.\tag{17}
$$

Despite that this LoS-Cap UAD method is heuristic, the computation of the correlation coefficients in Eq. (16) does not require the TSL channel to be static, which indicates better tolerance to Doppler shifts.

## B. AoA-Aided CE

Considering the sparsity of the TSL in the TD domain, the CE problem can be formulated as a sparse-signal recovery problem. However, due to the unknown Doppler shifts, the sensing matrix in this CE problem becomes non-deterministic, which impedes the direct application of existing solutions for sparse-signal recovery. To address this problem, we first employ the 2D-MUSIC algorithm to estimate the AoAs of active devices, so that the uncertainty of the sensing matrix can be eliminated. After that, the OMP algorithm is adopted to recover the sparse CIR.

1) Problem Formulation: To facilitate channel estimation, the length $M _ { t }$ of each pilot vector should be longer than the maximum normalized delay L, i.e., ${ M } _ { t } > L$ . In this way, as shown in Fig. 3, there is an inter-symbol-interference (ISI) free region located at the rear part of the received pilot signal, which is not interfered by the previous OTFS data symbol. According to Eq. (11), the ISI-free region $\mathbf { r } _ { j , n } ^ { \mathrm { f r e e } }$ of the n-th received pilot segment can be expressed as

$$
\mathbf {r} _ {j, n} ^ {\text {free}} = \sum_ {k \in \mathcal {A}} \boldsymbol {\Omega} _ {k, j, n} \mathbf {h} _ {k} + \mathbf {w} _ {j, n} ^ {\text {free}},\tag{18}
$$

where the length of $\mathbf { r } _ { j , n } ^ { \mathrm { f r e e } }$ is $G = M _ { t } - L ,$ , the sensing matrix $\Omega _ { k , j , n }$ has size $G \times ( \stackrel { \cdot \cdot } { L } + 1 )$ , and $\mathbf { w } _ { j , n } ^ { \mathrm { f r e e } }$ is the AWGN vector. The CIR vector $\mathbf { h } _ { k }$ has length $L + 1$ , and it consists of the LoS and NLoS components of the k-th device. Due to the severe path loss of TSL, the number of non-negligible NLoS paths is limited, $\mathrm { i } . \mathrm { e } . , Q _ { k } \ll L$ . Therefore, the CIR vector $\mathbf { h } _ { k }$ is sparse, which can be represented as

$$
\mathbf {h} _ {k} [ l ] = \left\{ \begin{array}{l l} h _ {k, q}, & \text { if } \quad l = \ell_ {k, q} \\ 0, & \text { otherwise }, \end{array} \right.\tag{19}
$$

where the path gain $h _ { k , q }$ and normalized delay $\ell _ { k , q }$ of the q-th propagation path are respectively described in Eq. (3) and Eq. (12) for $0 \leqslant l \leqslant L$ and $0 \leqslant q \leqslant Q _ { k }$ . It is noted that the Doppler shift of each active device is unknown, which further leads to a non-deterministic sensing matrix $\Omega _ { k , j , n }$ . Specifically, the sensing matrix $\Omega _ { k , j , n }$ is written as

$$
\boldsymbol {\Omega} _ {k, j, n} = \boldsymbol {\Delta} _ {k, n} \boldsymbol {\Psi} _ {k, n} \boldsymbol {\Gamma} _ {k, j},\tag{20}
$$

where both $\Delta _ { k , n } ~ \in ~ \mathbb { C } ^ { G \times G }$ and $\Gamma _ { k , j } ~ \in ~ \mathbb { C } ^ { ( L + 1 ) \times ( L + 1 ) }$ are non-deterministic diagonal matrices, i.e.,

$$
\boldsymbol {\Delta} _ {k, n} = z ^ {(n - 1) (M + M _ {t}) \kappa_ {k}} \cdot d i a g \left\{z ^ {0}, z ^ {\kappa_ {k}}, \dots , z ^ {\kappa_ {k} (M _ {t} - L - 1)} \right\},\tag{21a}
$$

$$
\boldsymbol {\Gamma} _ {k, j} = \mathbf {a} _ {k} [ j ] \cdot d i a g \left\{z ^ {\kappa_ {k} L}, z ^ {\kappa_ {k} (L - 1)}, \dots , z ^ {0} \right\}.\tag{21b}
$$

The matrix $\Psi _ { k , n } \in \mathbb { C } ^ { G \times ( L + 1 ) }$ is a Toeplitz matrix composed of the elements $\mathbf { c } _ { k , n } \left[ l \right] , 0 \leqslant l \leqslant M _ { t } - 1$ in pilot vector $\mathbf { c } _ { k , n }$ i.e.,

$$
\boldsymbol {\Psi} _ {k, n} = \left[ \begin{array}{c c c c} \mathbf {c} _ {k, n} [ L ] & \mathbf {c} _ {k, n} [ L - 1 ] & \dots & \mathbf {c} _ {k, n} [ 0 ] \\ \mathbf {c} _ {k, n} [ L + 1 ] & \mathbf {c} _ {k, n} [ L ] & \dots & \mathbf {c} _ {k, n} [ 1 ] \\ \vdots & \vdots & \ddots & \vdots \\ \mathbf {c} _ {k, n} [ M _ {t} - 1 ] & \mathbf {c} _ {k, n} [ M _ {t} - 2 ] & \dots & \mathbf {c} _ {k, n} [ M _ {t} - L - 1 ] \end{array} \right].\tag{22}
$$

Existing CE solutions [34], [36] for LEO satellites generally neglect the Doppler shift, i.e., κ<sub>k</sub> is approximated as $\kappa _ { k } = 0$ to bypass the uncertainty of the sensing matrix. However, this approximation may become inaccurate for the high-mobility LEO satellites. To achieve reliable CE in the presence of severe Doppler shifts, we point out the following observations, and further propose an AoA-aided CE method. Specifically, recall from Eq. (21b) that both matrices $\Delta _ { k , n }$ and $\Gamma _ { k , j }$ are associated with the normalized Doppler shift $\kappa _ { k }$ , which can be written as

$$
\kappa_ {k} = N T \frac {\mathrm{v} ^ {\mathrm{Sat}}}{\lambda} \cos \theta_ {k} ^ {x},\tag{23}
$$

where we assume that the satellite moves along the x-axis of the UPA, and the satellite velocity $\mathrm { v } ^ { \mathrm { S a t } }$ is known to the receiver. In this way, the normalized Doppler shift $\kappa _ { k }$ is uniquely determined by the AoA $\theta _ { k } ^ { x } .$ . Furthermore, the unknown matrix $\Gamma _ { k , j }$ is also associated with the steering vector ${ \bf a } _ { k }$ , and according to Eq. (2), we can determine this steering vector with the given AoAs $( \theta _ { k } ^ { x } , \theta _ { k } ^ { y } )$ . In summary, both matrices $\Delta _ { k , n }$ and $\Gamma _ { k , j }$ will be determined if we can estimate the AoAs $( \theta _ { k } ^ { x } , \theta _ { k } ^ { y } )$ accurately, which further eliminates the uncertainty of the sensing matrix $\Omega _ { k , j , n }$ and facilitates reliable CE. Detailed estimation method of the AoA is explained as follows.

2) AoA Estimation: In the received signal, the signal subspace is orthogonal to the noise subspace, and this feature is exploited by the following 2D-MUSIC algorithm to estimate the AoAs of active devices. For simplicity, we assume that the active devices are re-indexed as $k = 1 , 2 , \ldots , K _ { a } .$ . Then, the AoA estimation procedure is described as follows.

First, we organize the received signals from different antennas into a matrix $\mathbf { R } { = } [ \mathbf { r } _ { 1 } , \mathbf { r } _ { 2 } , . . . , \mathbf { r } _ { J } ] ^ { T } { \in } \mathbb { C } ^ { J \times ( M _ { t } N { + } M N ) }$ , and $\mathbf { r } _ { j }$ is given in Eq. (11). Then, the matrix R is written as

$$
\mathbf {R} = \mathbf {A} \bar {\mathbf {S}} + \mathbf {W},\tag{24}
$$

where $\mathbf { A } { = } [ \mathbf { a } _ { 1 } , \mathbf { a } _ { 2 } , \ldots . . . , \mathbf { a } _ { K _ { a } } ]$ with size $J \times K _ { a }$ is the matrix composed of steering vectors from all the active devices. $\mathbf { W } = [ \mathbf { w } _ { 1 } , \mathbf { w } _ { 2 } , . . . , \mathbf { w } _ { J } ] ^ { T }$ is an AWGN matrix, and $\bar { \bf S }$ is a signal matrix with size $K _ { a } \times ( M _ { t } N + M N )$ . Specifically, $\bar { \bf S } = [ \bar { \bf s } _ { 1 } , \bar { \bf s } _ { 2 } , \cdot \cdot \cdot , \bar { \bf s } _ { K _ { a } } ] ^ { T }$ contains the transmitted signals from all active devices, and the i-th element of $\overline { { \mathbf { s } } } _ { k }$ is written as

$$
\overline {{\mathbf {s}}} _ {k} [ i ] = \sum_ {l = 0} ^ {L} h _ {k} ^ {\mathrm{TD}} [ i, l ] \mathbf {s} _ {k} [ i - l ],\tag{25}
$$

where $1 \le k \le K _ { a }$ and $0 \le i \le M _ { t } N + M N - 1$ . The OTFS frame vector $\mathbf { s } _ { k }$ and discrete CIR $h _ { k } ^ { \mathrm { T D } } [ i , l ]$ are given in Eq. (9) and Eq. (13), respectively. The column-wise covariance matrix $\mathbf { C } _ { R }$ of the received signal matrix R is derived as

$$
\begin{array}{c} \mathbf {C} _ {R} = \operatorname{E} \left\{\mathbf {R} [:, i ] \mathbf {R} ^ {H} [:, i ] \right\} \\ = \mathbf {A E} \left\{\bar {\mathbf {S}} [:, i ] \bar {\mathbf {S}} ^ {H} [:, i ] \right\} \mathbf {A} ^ {H} + \sigma_ {w} ^ {2} \mathbf {I} _ {J} \\ \stackrel {(a)} {=} \sigma_ {s} ^ {2} \mathbf {A} \mathbf {A} ^ {H} + \sigma_ {w} ^ {2} \mathbf {I} _ {J}, \end{array}\tag{26}
$$

where E $\left\{ \bar { \bf S } [ : , i ] \bar { \bf S } ^ { H } [ : , i ] \right\} = \sigma _ { s } ^ { 2 } { \bf I } _ { K _ { a } }$ , and $\sigma _ { s } ^ { 2 }$ is the signal power. Subsequently, we perform eigenvalue decomposition (EVD) on equation (a) in Eq. (26), i.e.,

$$
\begin{array}{l} \mathbf {C} _ {R} \stackrel {(b)} {=} \mathbf {D} \boldsymbol {\Lambda} \mathbf {D} ^ {H} + \sigma_ {w} ^ {2} \mathbf {D} \mathbf {D} ^ {H} \\ = [ \mathbf {D} _ {\bar {s}} \mathbf {D} _ {w} ] \left[ \begin{array}{c c} \boldsymbol {\Lambda} _ {\bar {s}} & \\ & \mathbf {0} _ {J - K _ {a}} \end{array} \right] \left[ \begin{array}{c} \mathbf {D} _ {\bar {s}} ^ {H} \\ \mathbf {D} _ {w} ^ {H} \end{array} \right] + \sigma_ {w} ^ {2} [ \mathbf {D} _ {\bar {s}} \mathbf {D} _ {w} ] \left[ \begin{array}{c} \mathbf {D} _ {\bar {s}} ^ {H} \\ \mathbf {D} _ {w} ^ {H} \end{array} \right] \\ = [ \mathbf {D} _ {\bar {s}} \mathbf {D} _ {w} ] \left[ \begin{array}{c c} \boldsymbol {\Lambda} _ {\bar {s}} + \sigma_ {w} ^ {2} \mathbf {I} _ {K _ {a}} & \\ & \sigma_ {w} ^ {2} \mathbf {I} _ {J - K _ {a}} \end{array} \right] \left[ \begin{array}{c} \mathbf {D} _ {\bar {s}} ^ {H} \\ \mathbf {D} _ {w} ^ {H} \end{array} \right] \\ = \mathbf {D} _ {\bar {s}} \boldsymbol {\Sigma} _ {\bar {s}} \mathbf {D} _ {\bar {s}} ^ {H} + \mathbf {D} _ {w} \boldsymbol {\Sigma} _ {w} \mathbf {D} _ {w} ^ {H}, \end{array} \tag {2}\tag{27}
$$

where $\sigma _ { s } ^ { 2 } \mathbf { A } \mathbf { A } ^ { H }$ and $\sigma _ { w } ^ { 2 } \mathbf { I } _ { J }$ in equation (a) of Eq. (26) are decomposed as $\mathbf Ḋ \mathbf Ḋ \mathbf Ḋ \mathbf Ḋ \mathbf Ḋ \mathbf Ḋ \mathbf Ḋ \mathbf Ḋ \mathbf Ḍ Ḍ Ḍ  ^ { H }$ and $\sigma _ { w } ^ { 2 } \bar { \mathbf { D D } ^ { H } }$ in equation (b), respectively. The matrices $\mathbf { A } , ~ \mathbf { A } _ { \bar { s } } , ~ \pmb { \Sigma } _ { \bar { s } }$ and $\Sigma _ { w }$ are all diagonal matrices. We have $\mathbf { D } = [ \mathbf { D } _ { \bar { s } } \ \mathbf { D } _ { w } ]$ , where D<sub>s¯</sub> has size $J \times K _ { a }$ and its columns compose the signal subspace, while $\mathbf { D } _ { w }$ has size $J \times \left( J - K _ { a } \right)$ and its columns compose the noise subspace. Then, $\pmb { \Sigma } _ { \bar { s } } = \pmb { \Lambda } _ { \bar { s } } + \sigma _ { w } ^ { 2 } \mathbf { I } _ { K _ { a } }$ and $\pmb { \Sigma } _ { w } = \sigma _ { w } ^ { 2 } \mathbf { I } _ { J - K _ { a } }$ , i.e., the largest $K _ { a }$ eigenvalues of $\mathbf { C } _ { R }$ belong to the signal subspace, while the other $J - K _ { a }$ eigenvalues of $\mathbf { C } _ { R }$ belong to the noise subspace.

As shown in Eq. (2), the steering vector $\mathbf { a } _ { k } ( \theta _ { k } ^ { x } , \theta _ { k } ^ { y } )$ of each device is a function of the AoA $( \theta _ { k } ^ { x } , \theta _ { k } ^ { y } )$ , and each steering vector ${ \bf a } _ { k } ( \theta _ { k } ^ { x } , \theta _ { k } ^ { y } )$ is included in matrix A, which belongs to the signal subspace. Therefore, the steering vector ${ \bf a } _ { k } ( \theta _ { k } ^ { x } , \theta _ { k } ^ { y } )$ is orthogonal to the noise subspace $\mathbf { D } _ { w }$ [45], i.e.,

$$
\left\| \mathbf {a} _ {k} ^ {H} (\theta_ {k} ^ {x}, \theta_ {k} ^ {y}) \mathbf {D} _ {w} \right\| _ {2} ^ {2} = 0.\tag{28}
$$

According to the descriptions above, the estimation of AoA $( \theta _ { k } ^ { x } , \theta _ { k } ^ { y } )$ is feasible via finding the solution of Eq. (28). However, the statistical covariance matrix $\mathbf { C } _ { R }$ and noise subspace $\mathbf { D } _ { w }$ are usually unavailable. As an alternative, we use the sample covariance matrix $\begin{array} { r } { \hat { \bf C } _ { R } = \frac { 1 } { ( M + M _ { t } ) N } { \bf R } { \bf R } ^ { H } } \end{array}$ to approximate $\mathbf { C } _ { R } ,$ , and obtain the noise subspace matrix $\hat { \mathbf { D } } _ { w }$ via EVD on $\hat { \mathbf { C } } _ { R } .$ . After that, we construct the following 2D-MUSIC spatial spectrum function for each pair of potential AoA $( \theta ^ { x } , \theta ^ { y } )$ , i.e.,

$$
f (\theta^ {x}, \theta^ {y}) = \frac {1}{\left\| \mathbf {a} ^ {H} (\theta^ {x} , \theta^ {y}) \hat {\mathbf {D}} _ {w} \right\| _ {2} ^ {2}}, 0 \leqslant \theta^ {x}, \theta^ {y} \leqslant \pi .\tag{29}
$$

The spatial spectrum function $f ( \theta ^ { x } , \theta ^ { y } )$ will exhibit a spectrum peak (a large function value) at any valid AoA point $( \theta ^ { x } , \theta ^ { y } ) \ : = \ : ( \theta _ { k } ^ { x } , \theta _ { k } ^ { y } )$ for $1 \le k \le K _ { a }$ . In this way, we can obtain a set $\hat { \Theta }$ of $K _ { a }$ estimated AoAs by searching for $K _ { a }$ spectrum peaks of the function $f ( \theta ^ { x } , \theta ^ { y } )$

Despite that the set $\hat { \Theta }$ of the estimated AoAs can be obtained, we still need to associate each pair of estimated AoA $( \hat { \theta } ^ { x } , \hat { \theta } ^ { y } ) \ \in \ \hat { \Theta }$ with each device k, and this problem is addressed via correlating the received pilot signal with an AoA-compensated pilot vector. Specifically, when the n-th pilot vector $\mathbf { c } _ { k , n }$ from device k is received at the j-th satellite antenna, it will be affected by two AoA-related terms. The first term is the $j -$ th element $\mathbf { a } _ { k } [ j ]$ of the steering vector $\mathbf { a } _ { k } ( \theta _ { k } ^ { x } , \theta _ { k } ^ { y } )$ and the second one is the normalized Doppler shift $\kappa _ { k }$ . Then, we construct an AoA-compensated pilot vector $\overline { { \mathbf { c } } } _ { k , n , j } ^ { \mathrm { A o A } } ( \theta _ { k } ^ { x } , \theta _ { k } ^ { y } )$ as

$$
\mathbf {\bar {c}} _ {k, n, j} ^ {\mathrm{AoA}} (\theta_ {k} ^ {x}, \theta_ {k} ^ {y}) = \mathbf {a} _ {k} [ j ] \mathbf {c} _ {k, n} \odot \bar {\kappa} _ {k, n},\tag{30}
$$

where

$$
\bar {\kappa} _ {k, n} = z ^ {(n - 1) (M _ {t} + M) \kappa_ {k}} [ z ^ {0}, z ^ {\kappa_ {k}}, \dots , z ^ {(M _ {t} - 1) \kappa_ {k}} ] ^ {T}.\tag{31}
$$

At the j-th satellite antenna, the received pilot vector ${ \bf r } _ { j , n , \ell _ { k , 0 } } ^ { \mathrm { p i l o t } } = { \bf r } _ { j , n } ^ { \mathrm { p i l o t } } [ \ell _ { k , 0 } : \ell _ { k , 0 } + M _ { t } - 1 ]$ through the LoS path<sup>3</sup> of device k can be written as

$$
\mathbf {r} _ {j, n, \ell_ {k, 0}} ^ {\mathrm{pilot}} = h _ {k, 0} \overline {{\mathbf {c}}} _ {k, n, j} ^ {\mathrm{AoA}} (\theta_ {k} ^ {x}, \theta_ {k} ^ {y}) + \boldsymbol {\xi} _ {k, n, j, \ell_ {k, 0}} ^ {\mathrm{MUI}} + \mathbf {w} _ {j, n, \ell_ {k, 0}},\tag{32}
$$

where $\mathbf { w } _ { j , n , \ell _ { k , 0 } }$ is the AWGN vector, $\xi _ { k , n , j , \ell _ { k , 0 } } ^ { \mathrm { M U I } }$ represents the multi-user interference (MUI) from the other devices,<sup>4</sup> and $\overline { { \mathbf { c } } } _ { k , n , j } ^ { \mathrm { A o A } } ( \theta _ { k } ^ { x } , \theta _ { k } ^ { y } )$ is the only term in Eq. (32) related with the $\mathrm { A o A } ^ { \prime \prime } ( \theta _ { k } ^ { x } , \theta _ { k } ^ { y } )$ of device k. Obviously, if compensated with the actual AoA $( \theta _ { k } ^ { x } , \theta _ { k } ^ { y } )$ of device $k ,$ the vector $\bar { \mathbf { c } } _ { k , n , j } ^ { \mathrm { A o A } } ( \theta _ { k } ^ { x } , \theta _ { k } ^ { y } )$ will produce the largest correlation value $\bar { \rho } _ { k , j , n } ^ { \mathrm { A o A } } ( \theta _ { k } ^ { x } , \theta _ { k } ^ { y } )$ with the received pilot vector $\mathbf { r } _ { j , n , \ell _ { k , 0 } } ^ { \mathrm { p i l o t } }$ , where

$$
\bar {\rho} _ {k, j, n} ^ {\mathrm{AoA}} \left(\theta_ {k} ^ {x}, \theta_ {k} ^ {y}\right) = \left\langle \overline {{\mathbf {c}}} _ {k, n, j} ^ {\mathrm{AoA}} \left(\theta_ {k} ^ {x}, \theta_ {k} ^ {y}\right), \mathbf {r} _ {j, n, \ell_ {k, 0}} ^ {\text { pilot }} \right\rangle .\tag{33}
$$

Following this observation, we can determine the AoA $( \hat { \theta } _ { k } ^ { x } , \hat { \theta } _ { k } ^ { y } )$ of each device via finding the AoA in $\hat { \Theta }$ that produces the largest correlation value,<sup>5</sup> i.e.,

$$
(\hat {\theta} _ {k} ^ {x}, \hat {\theta} _ {k} ^ {y}) = \arg \max _ {(\theta^ {x}, \theta^ {y}) \in \hat {\Theta}} \sum_ {j = 1} ^ {J} \sum_ {n = 1} ^ {N} \left| \bar {\rho} _ {k, j, n} ^ {\mathrm{AoA}} (\theta^ {x}, \theta^ {y}) \right|.\tag{34}
$$

Given this estimated AoA $( \hat { \theta } _ { k } ^ { x } , \hat { \theta } _ { k } ^ { y } )$ of each active device, we can further determine the steering vector $\hat { \mathbf { a } } _ { k }$ and normalized Doppler shift $\hat { \kappa } _ { k }$ according to Eq. (2) and Eq. (23), as well as the non-deterministic matrices $\Delta _ { k , n }$ and $\Gamma _ { k , j }$ according to >Eq. (21b). In this way, we can eliminate the uncertainty of the sensing matrix $\Omega _ { k , j , n }$ in Eq. (18), which facilitates the following CE solution.

3) OMP-Based CE: Given the active-device set A obtained from Sec. IV-A and the sensing matrices $\{ \Omega _ { k , j , n } , k \in \mathcal { A } \}$ determined with AoA estimation, we can re-write Eq. (18) in a more compact form, i.e.,

$$
\mathbf {r} _ {j, n} ^ {\text {free}} = \boldsymbol {\Omega} _ {j, n} \mathbf {h} + \mathbf {w} _ {j, n} ^ {\text {free}},\tag{35}
$$

where $\Omega _ { j , n } = [ \Omega _ { 1 , j , n } , \cdot \cdot \cdot , \Omega _ { K _ { a } , j , n } ]$ and $\mathbf { h } = [ \mathbf { h } _ { 1 } ^ { T } , \cdot \cdot \cdot , \mathbf { h } _ { K _ { a } } ^ { T } ] ^ { T }$ are the collection of sensing matrices and CIR vectors from all active IoT devices, respectively. The size of the sensing matrix $\Omega _ { j , n } \mathrm { \ i s \ } G \times ( K _ { a } + L \bar { K } _ { a } ) , G = M _ { t } - L$ is the length of each ISI-free region, and the CIR vector h has length $K _ { a } + L K _ { a } .$ By further collecting the ISI-free received signals $\mathbf { r } _ { j , n } ^ { \mathrm { f r e e } }$ from different antennas $1 \leq j \leq J$ and different segments $\stackrel { \cdot } { 1 } \leq n \leq$ $N ,$ we have

$$
\mathbf {r} ^ {\text { free }} = \boldsymbol {\Omega} \mathbf {h} + \mathbf {w} ^ {\text { free }},\tag{36}
$$

where $\mathbf { r } ^ { \mathrm { f r e e } } = [ \mathbf { r } _ { 1 } ^ { \mathrm { f r e e } ^ { T } } , \cdot \cdot \cdot , \mathbf { r } _ { J } ^ { \mathrm { f r e e } ^ { T } } ] ^ { T } , \mathbf { r } _ { j } ^ { \mathrm { f r e e } } = [ \mathbf { r } _ { j , 1 } ^ { \mathrm { f r e e } ^ { T } } , \cdot \cdot \cdot , \mathbf { r } _ { j , N } ^ { \mathrm { f r e e } ^ { T } } ] ^ { T } ,$ $\Omega = [ \Omega _ { 1 } ^ { T } , . . . , \Omega _ { J } ^ { T } ] ^ { T } , \Omega _ { j } = [ \Omega _ { j , 1 } ^ { T } , . . . , \Omega _ { j , N } ^ { T } ] ^ { T }$ , and $\mathbf { w } ^ { \mathrm { f r e e } }$ is the collected noise vector. The lengths of $\mathbf { r } _ { j } ^ { \mathrm { f r e e } }$ and $\mathbf { r } ^ { \mathrm { f r e e } }$ are NG and JNG, respectively. The sizes of $\Omega _ { j }$ and Ω are $N G \times ( K _ { a } +$ $L K _ { a } )$ and $J N G \times ( K _ { a } + L K _ { a } )$ , respectively.

According to the CE model in Eq. (36), we can readily adopt the OMP algorithm to recover the sparse CIR vector h. Note that the CIR vector $\mathbf { h } _ { k }$ has length $L ,$ while we capture its LoS path index $\widehat { \ell } _ { k , 0 }$ as in Eq. (17). The CIR elements before the LoS path are all zeroes, i.e., $\mathbf { h } _ { k } [ l ] = 0 , 0 \leq l <$ $\hat { \ell } _ { k , 0 } ,$ and they should be excluded from the iterative matching procedure in the OMP algorithm. To address this constraint, we initialize the valid-index set for the OMP algorithm ${ \mathcal { L } } =$ $\left\{ l | ( k - 1 ) ( L + 1 ) + \hat { \ell } _ { k , 0 } \leq l \leq k ( L + 1 ) - 1 , 1 \leq k \leq \hat { K } _ { a } \right\}$

## C. Algorithm Summary and Complexity Analysis

According to the above-mentioned descriptions, the proposed LoS-Cap UAD and AoA-aided CE algorithms are summarized in Algorithm 1. Specifically, at the t-th iteration of the OMP-based CE, the notations $\hat { \mathbf { h } } _ { \mathcal { T } } ^ { t } , \mathbf { r } ^ { t }$ , and ${ \mathcal { T } } ^ { t }$ represent the estimate of non-zero channel coefficients, the residual signal, and the index set of detected nonzero elements in the CIR vector $\mathbf { h } ,$ respectively.

Assuming that the surrounding environment of each device is relatively static, the total number of propagation paths is fixed. In other words, the sparse CIR vector h has $\hat { K } _ { a }$ LoS-path related nonzero elements, and $\sum _ { k = 1 } ^ { \hat { K } _ { a } } Q _ { k }$ NLoS-path related nonzero elements. Denote T<sub>OMP</sub> as the total OMP iteration number, so we have $\begin{array} { r } { T _ { \mathrm { O M P } } = \hat { K } _ { a } + \sum _ { k = 1 } ^ { \hat { K } _ { a } } Q _ { k } } \end{array}$ . Note that we can also use power-based stopping criterion for the OMP iteration, i.e., the iteration will stop if the power of the latest element in $\hat { \mathbf { h } } _ { \mathcal { T } } ^ { t }$ falls below a power threshold.

Finally, using the OMP-based CE result $\hat { \mathbf { h } } _ { \mathcal { T } } ^ { T _ { 0 \mathrm { M P } } }$ , the timevarying CIR $\hat { h } _ { k , j } ^ { \mathrm { T D } } [ i , l ]$ is reconstructed as

$$
\hat {h} _ {k, j} ^ {\mathrm{TD}} [ i, l ] = \sum_ {q = 0} ^ {Q _ {k}} \hat {\mathbf {a}} _ {k} [ j ] \hat {h} _ {k, q} z ^ {\hat {\kappa} _ {k} (i - l)} \delta (l - \hat {\ell} _ {k, q}),\tag{37}
$$

where $\hat { h } _ { k , q } = \hat { \mathbf { h } } _ { \mathcal { T } } ^ { T _ { 0 \mathrm { M P } } } \left[ i _ { k , q } \right]$ and $i _ { k , q } = q + \sum _ { k ^ { \prime } = 1 } ^ { k - 1 } \left( Q _ { k ^ { \prime } } + 1 \right)$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 1 Proposed LoS-Cap UAD and AoA-Aided CE
Input: Received signal matrix R and pilot matrix  $C_{k}$ .
Output: Detected activity  $\hat{\alpha}_{k}, \forall k$ , active-device set  $\hat{A}$ , and CIR of active devices  $\hat{h}_{k,j}^{TD}[i, l], k \in \hat{A}, \forall j$ .

1 % Part 1: LoS-Cap UAD
2 Detect activity  $\hat{\alpha}_{k}$  and set  $\hat{A}$  with Eq. (16).
3 Capture LoS-path index  $\hat{\ell}_{k,0}$  with Eq. (17).
4 % Part 2: AoA-Aided CE
5 % AoA Estimation
6 Detect AoA set  $\hat{\Theta}$  by 2D-MUSIC with Eq. (24)-(29).
7 AoA estimation  $(\hat{\theta}_{k}^{x}, \hat{\theta}_{k}^{y})$  by associating each device k with an element in  $\hat{\Theta}$  according to Eq. (30)-(34).
8 Determine CE sensing matrix  $\Omega$  with estimated AoA.
9 % OMP-Based CE
10 Initialize t = 0,  $r^{0} = r^{free}$ ,  $I^{0} = \emptyset$ , L.
11 for  $t = 1 : T_{OMP}$  do
12    $l = \arg\max_{l' \in L} |\langle\Omega[:, l'], r^{t-1}\rangle|$ 
13    $I^{t} = I^{t-1} \cup l$ 
14    $\hat{\mathbf{h}}_{I}^{t} = (\boldsymbol{\Omega}[:, I^{t}])^{\dagger} r^{free}$ 
15    $r^{t} = r^{free} - \boldsymbol{\Omega}[:, I^{t}] h_{I}^{t}$ 
16 end
17  $\hat{\mathbf{h}}[I^{T_{OMP}}] = \hat{\mathbf{h}}_{I}^{T_{OMP}}$  and  $\hat{\mathbf{h}}[i] = 0$  for  $i \notin I^{T_{OMP}}$ .
18 Reconstruct time-varying CIR  $\hat{h}_{k,j}^{TD}[i, l]$  with Eq. (37).
</div>

We further analyze the computational complexity of the proposed LoS-Cap UAD and AoA-aided CE algorithm, and compare it with the two-stage successive UAD and CE algorithm [36]. The analytical results are summarized in Table I. It is shown that the computational complexity of the proposed algorithm is mainly incurred by the AoA-aided CE part, while that of the LoS-Cap UAD part is almost negligible. The twodimensional search for the AoA set Θ<sup>ˆ</sup> has the computational complexity $\begin{array} { r } { \mathcal { O } \left( \left( \frac { \pi } { \Delta _ { \theta } ^ { \mathrm { A o A } } } \right) ^ { 2 } ( J + 1 ) ( J - K _ { a } ) \right) } \end{array}$ , where $\Delta _ { \theta } ^ { \mathrm { A o A } }$ is the resolution of angle search for the spectral peak identification, and we usually set $\Delta _ { \theta } ^ { \mathrm { A o A } } = \frac { \pi } { 1 0 0 0 }$ in the simulation. Furthermore, the computational complexity of the OMP-based CE is $\mathcal { O } \Big ( J N G \tau _ { \mathrm { O M P } } + 2 t ^ { 2 } J N G + t ^ { 3 } + 2 t J N G \Big )$ , where t is the iteration index, and $\tau _ { \mathrm { O M P } } = | \mathcal { L } | _ { c }$ is the number of valid indices for the OMP algorithm. Due to the proposed separate UAD and CE strategy, we estimate the channel parameters only for the devices detected as active, thereby ensuring a low total computational complexity of the proposed algorithm.

## V. CROSS-DOMAIN MULTI-USER DETECTION

Given the UAD and CE results from Algorithm 1, we can further recover the multi-user data from the received signal. Note that the modulated data symbols are in the DD domain, while the received discrete-time signal resides in the TD domain. Therefore, we are motivated to develop an iterative cross-domain MUD solution in Fig. 5 to improve the data-recovery accuracy. In addition, to handle the channel correlation problems among neighboring IoT devices, both bitlevel and symbol-level scrambling sequences are exploited at the receiver to distinguish different devices.

TABLE I  
ANALYTICAL COMPLEXITY RESULT

<table><tr><td>Algorithm</td><td>Part</td><td>Complexity</td></tr><tr><td rowspan="3">Proposed algorithm</td><td>LoS-Cap UAD</td><td> $O\left(NJKM_t(L+1)\right)$ </td></tr><tr><td>AoA Estimation</td><td> $O\left(NJ^2(M+M_t)+J^3+(\frac{\pi}{\Delta_{\theta}^{AoA}})^2(J+1)(J-K_a)+2NJM_tK_a\right)$ </td></tr><tr><td>OMP-Based CE</td><td> $O\left(JN\tau_{\text{OMP}}+2t^2JNG+t^3+2tJNG\right)$ </td></tr><tr><td rowspan="2">Two-stage algorithm [36]</td><td>Stage 1</td><td> $O\left(2KNJ(L+1)(G+1)+2t^2G+t^3+tGNJ\right)$ </td></tr><tr><td>Stage 2</td><td> $O\left(K_a(2NJ+(2N)^3+N)+J(T_{\text{OMP}}^3+GT_{\text{OMP}}^2+2T_{\text{OMP}})\right)$ </td></tr></table>

![](images/0d8709269300cf010398c6b7a2778be0a9d4695d0d56489611b2ef2c6abbf711.jpg)  
Fig. 5. The proposed CD-ESE MUD structure for the OTFS-SDMA scheme.

## A. TD-Domain Pilot Interference Cancellation and Cross-Domain Channel Construction

To facilitate the cross-domain MUD, we first pre-process the received signal by canceling the interference from pilot symbols. It is noted that the pilot vectors are inserted in the TD domain. Accordingly, the cancellation of pilot interference should also be conducted in the TD domain. The details are explained as follows.

As shown in Fig. 3, each received OTFS data symbol is interfered by the trailing part of its preceding pilot vector. Given the CE result from Algorithm 1, we can readily cancel this interference from the pilot vector. For simplicity, we assume that the UAD and CE results are accurate, and the active devices are indexed from 1 to $K _ { a }$ . Then, at the j-th received antenna, the received signal $\mathbf { r } _ { j }$ in Eq. (11) can be re-written in the following vector form, i.e.,

$$
\mathbf {r} _ {j} = \mathbf {H} _ {j} ^ {\mathrm{TD}} \mathbf {s} + \mathbf {w} _ {j},\tag{38}
$$

where $\mathbf { H } _ { j } ^ { \mathrm { T D } } = [ \mathbf { H } _ { 1 , j } ^ { \mathrm { T D } } , \ldots , \mathbf { H } _ { K _ { a } , j } ^ { \mathrm { T D } } ]$ is the TD-domain channel matrix at the j-th satellite antenna, $\mathbf s = [ \mathbf s _ { 1 } ^ { T } , \cdot \cdot \cdot , \mathbf s _ { K _ { a } } ^ { T } ] ^ { T }$ denotes the collection of OTFS frame vectors from different active devices, and ${ \bf w } _ { j }$ is the noise vector. The k-th component of the TD-domain channel matrix $\mathbf { H } _ { \mathit { i } } ^ { \mathrm { T D } }$ , i.e., the matrix $\mathbf { \widetilde { H } } _ { k , j } ^ { \mathrm { T D } }$ has size $( N M + N M _ { t } ) \times ( N M + N \bar { M } _ { t } )$ , and $\mathbf { H } _ { k , j } ^ { \mathrm { T D } }$ is represented as

$$
\mathbf {H} _ {k, j} ^ {\mathrm{TD}} [ i, l ] = \left\{ \begin{array}{c c} h _ {k, j} ^ {\mathrm{TD}} [ i, i - l ], & \text { if } \quad 0 \leqslant l \leqslant i \leqslant N (M + M _ {t}) \\ 0, & \text { otherwise } \end{array} \right.\tag{39}
$$

where the time-varying CIR $h _ { k , j } ^ { \mathrm { T D } } [ i , l ]$ is given in Eq. (12), and it can be estimated in Algorithm 1.<sup>6</sup> Then, we can cancel the pilot interference from the received signal $\mathbf { r } _ { j }$ , i.e.,

$$
\mathbf {r} _ {j} ^ {\text { data }} = \mathbf {r} _ {j} - \mathbf {H} _ {j} ^ {\text { pilot }} \mathbf {c} = \mathbf {H} _ {j} ^ {\text { data }} \tilde {\mathbf {s}} + \mathbf {w} _ {j},\tag{40}
$$

where $\mathbf { r } _ { i } ^ { \mathrm { { d a t a } } }$ is the received data signal in the TD domain. $\mathbf { c } = [ \mathbf { c } _ { 1 } ^ { T } , . . . , \mathbf { c } _ { K _ { a } } ^ { T } ] ^ { T }$ and $\widetilde { \mathbf { s } } = [ \widetilde { \mathbf { s } } _ { 1 } ^ { T } , . . . , \widetilde { \mathbf { s } } _ { K _ { a } } ^ { T } ] ^ { T }$ denote the collections of pilot vectors and OTFS data symbols from all active devices, respectively. Furthermore, $\mathbf { \tilde { s } } _ { k } = v e c ( \mathbf { \tilde { S } } _ { k } ) \in \mathbb { C } ^ { M N \times 1 }$ and $\mathbf { c } _ { k } = v \overline { { e c } } ( \mathbf { C } _ { k } ) \dot { \in } \mathbb { C } ^ { M _ { t } N \times 1 }$ denote the column-wise vectorization of the TD-domain data matrix $\tilde { \mathbf { S } } _ { k }$ in Eq. (7) and pilot matrix $\mathbf { C } _ { k }$ in Eq. (8), respectively. The matrices $\mathbf { H } _ { j } ^ { \mathrm { p i l o t } }$ and $\mathbf { H } _ { j } ^ { \mathrm { d a t a } }$ are structured as $\mathbf { H } _ { j } ^ { \mathrm { p i l o t } } = [ \mathbf { H } _ { 1 , j } ^ { \mathrm { p i l o t } } , \dots , \mathbf { H } _ { K _ { a } , j } ^ { \mathrm { p i l o t } } ]$ and $\mathbf { H } _ { j } ^ { \mathrm { d a t a } } { = } [ \mathbf { H } _ { 1 , j } ^ { \mathrm { d a t a } } , \dots , \mathbf { H } _ { K _ { a } , j } ^ { \mathrm { d a t a } } ]$ . The sub-matrices $\mathbf { H } _ { k , j } ^ { \mathrm { p i l o t } }$ and $\mathbf { H } _ { k , j } ^ { \mathrm { d a t a } }$ are respectively written as

$$
\mathbf {H} _ {k, j} ^ {\text { pilot }} = \mathbf {H} _ {k, j} ^ {\text { TD }} (\mathbf {I} _ {N} \otimes [ \mathbf {I} _ {M _ {t}}, \mathbf {0} _ {M _ {t} \times M} ] ^ {T}),
$$

$$
\mathbf {H} _ {k, j} ^ {\mathrm{data}} = \mathbf {H} _ {k, j} ^ {\mathrm{TD}} (\mathbf {I} _ {N} \otimes [ \mathbf {0} _ {M \times M _ {t}}, \mathbf {I} _ {M} ] ^ {T}).\tag{41a}
$$

(41b)

It is noted that in Eq. (40), the symbols in ˜s reside in the TD domain, while the modulated data of each device is in the DD domain. To facilitate MUD, we further construct the cross-domain channel matrix. Specifically, the transformation $\mathbf { T } _ { k } ^ { \mathrm { D D  T D } }$ from the DD-domain vector $\mathbf { \bar { x } } _ { k } ^ { \mathrm { { D D } } }$ to TD-domain vector $ { \widetilde { \mathbf { s } } } _ { k }$ is derived as

$$
\tilde {\mathbf {s}} _ {k} = \underbrace {((\mathbf {I} _ {N} \otimes \mathbf {F} _ {M} ^ {\mathrm{H}}) d i a g (v e c (\mathbf {U} _ {k})) (\mathbf {F} _ {N} ^ {\mathrm{H}} \otimes \mathbf {F} _ {M}))} _ {\mathbf {T} _ {k} ^ {\mathrm{DD} \to \mathrm{TD}}} \mathbf {x} _ {k} ^ {\mathrm{DD}},\tag{42}
$$

where ${ \bf U } _ { k }$ is the symbol-level scrambling matrix in Eq. (6), and $\mathbf { T } _ { k } ^ { \mathrm { D D  T D } }$ is the transformation matrix of the k-th device. The cross-domain channel is expressed as $\mathbf { H } _ { i } ^ { \mathrm { C D } } =$ $[ \mathbf { H } _ { 1 , j } ^ { \mathrm { C D } } , \ldots , \mathbf { H } _ { K _ { a } , j } ^ { \mathrm { C D } } ]$ for the j-th antenna, where $\begin{array} { r l } { \mathbf { H } _ { k , j } ^ { \mathrm { C D } } } & { { } = } \end{array}$ $\mathbf { H } _ { k , j } ^ { \mathrm { d a t a } } \mathbf { T } _ { k } ^ { \mathrm { D D  T D } }$ . Then, Eq. (40) can be re-written as

$$
\mathbf {r} _ {j} ^ {\text { data }} = \mathbf {H} _ {j} ^ {\text { CD }} \mathbf {x} ^ {\text { DD }} + \mathbf {w} _ {j},\tag{43}
$$

where the length of $\mathbf { x } ^ { \mathrm { { D D } } } = [ \mathbf { x } _ { 1 } ^ { \mathrm { { D D } } ^ { T } } , \dots , \mathbf { x } _ { K _ { a } } ^ { \mathrm { { D D } } ^ { T } } ] ^ { T }$ is $K _ { a } N M .$ As explained in Sec. III-A, the sub-vector $\mathbf { x } _ { k } ^ { \mathrm { { D D } } }$ represents the QAM-modulated symbol vector in the DD domain for the k-th device. In this way, the cross-domain MUD problem is formulated as in Eq. (43), and the iterative MUD solution is elaborated as follows.

## B. Multi-User Detection

To address the channel correlation problems among neighboring IoT devices, we adopt both symbol-level and bit-level scrambling sequences to distinguish different devices. As shown in Eq. (42), the symbol-level scrambling sequence ${ \bf U } _ { k }$ is incorporated into the transformation matrix $\mathbf { T } _ { k } ^ { \mathrm { D D  T D } }$ and cross-domain channel matrix $\mathbf { H } _ { \mathit { j } } ^ { \mathrm { C D } }$ . In addition, the bit-level scrambling sequence is exploited in each MUD iteration to help separate multi-user data.

For simplicity of description, we take the MUD iteration at the j-th received antenna as an example, and omit the antenna index j on the notation for channel matrix $\mathbf { H } _ { \mathit { j } } ^ { \mathrm { C D } }$ and received signal $\mathbf { r } _ { j } ^ { \mathrm { d a t a } } . \mathcal { T } ( i )$ and $\mathcal { I } ( l )$ are denoted as the index set of nonzero elements in the i-th row and l-th column of matrix $\mathbf { H } ^ { \mathrm { C D } }$ respectively. Subsequently, the i-th element of the received signal $\mathbf { r } ^ { \mathrm { d a t a } }$ in Eq. (43) can be written as

$$
\mathbf {r} ^ {\text {data}} [ i ] = \mathbf {H} ^ {\text {CD}} [ i, l ] \mathbf {x} ^ {\text {DD}} [ l ] + \underbrace {\sum_ {l ^ {\prime} \in \mathcal {I} (i) , l ^ {\prime} \neq l} \mathbf {H} ^ {\text {CD}} [ i , l ^ {\prime} ] \mathbf {x} ^ {\text {DD}} [ l ^ {\prime} ] + \mathbf {w} [ i ]} _ {\zeta_ {i, l}},\tag{44}
$$

where the interference $\zeta _ { i , l }$ is approximated as an equivalent Gaussian noise $\zeta _ { i , l } { \sim } \mathcal { C N } ( \mu _ { i , l } , \sigma _ { i , l } ^ { 2 } )$ . The mean $\mu _ { i , l }$ and variance $\sigma _ { i , l } ^ { 2 }$ are respectively calculated as

$$
\mu_ {i, l} = \sum_ {l ^ {\prime} \in \mathcal {I} (i), l ^ {\prime} \neq l} \mathbf {H} ^ {\mathrm{CD}} [ i, l ^ {\prime} ] \mathrm{E} \left\{\mathbf {x} ^ {\mathrm{DD}} [ l ^ {\prime} ] \right\},\tag{45a}
$$

$$
\sigma_ {i, l} ^ {2} = \sum_ {l ^ {\prime} \in \mathcal {I} (i), l ^ {\prime} \neq l} \left| \mathbf {H} ^ {\mathrm{CD}} [ i, l ^ {\prime} ] \right| ^ {2} \mathrm{Var} \left\{\mathbf {x} ^ {\mathrm{DD}} [ l ^ {\prime} ] \right\} + \sigma_ {w} ^ {2},\tag{45b}
$$

where the calculation of mean $\mathrm { E } \left\{ \mathbf { x } ^ { \mathrm { { D D } } } [ l ] \right\}$ and variance Var $\{ { \bf x } ^ { \mathrm { D D } } [ l ] \}$ will be later explained in Eq. (49b).<sup>7</sup> We assume that the DD-domain symbol $\mathbf { x } ^ { \mathrm { { D D } } } [ l ]$ is modulated from a QAM constellation set $\mathbb { X } = \{ x _ { 0 } , x _ { 1 } , \cdot \cdot \cdot , x _ { | \mathbb { X } | _ { c } - 1 } \}$ . Then, the signal $\mathbf { r } ^ { \mathrm { d a t a } } [ i ]$ can be characterized by a conditional Gaussian probability density function:

$$
\begin{array}{l} p _ {i, l, m} = p (\mathbf {r} ^ {\mathrm{data}} [ i ] | \mathbf {x} ^ {\mathrm{DD}} [ l ] = x _ {m} \in \mathbb {X}) \\ = \frac {1}{\pi \sigma_ {i , l} ^ {2}} \exp \left(- \frac {| \mathbf {r} ^ {\mathrm{data}} [ i ] - (\mathbf {H} ^ {\mathrm{CD}} [ i , l ] x _ {m} + \mu_ {i , l}) | ^ {2}}{\sigma_ {i , l} ^ {2}}\right) \end{array}\tag{46}
$$

Accordingly, the log-likelihood ratio (LLR) of the b-th bit for the DD-domain symbol $\mathbf { x } ^ { \mathrm { { D D } } } [ l ]$ can be calculated as

$$
L _ {l, b} = \sum_ {i \in \mathcal {J} (l)} \ln \left(\frac {\sum_ {x _ {m} \in \mathbb {X} _ {b} ^ {(0)}} p _ {i , l , m}}{\sum_ {x _ {m} \in \mathbb {X} _ {b} ^ {(1)}} p _ {i , l , m}}\right),\tag{47}
$$

where $0 \leqslant l \leqslant K _ { a } M N$ and $0 \leqslant b \leqslant \log _ { 2 } \lvert \mathbb { X } \rvert _ { c } - 1 . \mathbb { X } _ { b } ^ { ( 0 ) }$ and $\mathbb { X } _ { b } ^ { ( 1 ) }$ are subsets of the QAM constellation set X with the b-th bit being 0 and 1, respectively. Considering the J received antennas at the satellite, we calculate the LLR independently from the received signal at each antenna. Then, the multi-antenna LLR $\tilde { L } _ { l , b }$ is obtained by adding the LLR $L _ { l , b }$ from J antennas. The LLR vector of the DD-domain symbol $\mathbf { x } ^ { \mathrm { { D D } } } [ l ]$ is defined as $\tilde { \bf L } _ { l } ^ { \prime } = [ \tilde { L } _ { l , 0 } , \cdot \cdot \cdot , \tilde { L } _ { l , \mathrm { l o g } _ { 2 } | \mathbb { X } | _ { c } - 1 } ] ,$ and we further obtain the a priori LLR vector of the k-th device as $\tilde { \bf L } _ { k } ^ { a } = [ \tilde { \bf L } _ { ( k - 1 ) M N } ^ { \prime } , \tilde { \bf \Delta } ^ { \prime } \cdot \cdot ~ , \tilde { \bf L } _ { k M N - 1 } ^ { \prime } ]$ . Using $\tilde { \mathbf { L } } _ { k } ^ { a }$ as inputs, the descrambler k performs a bit-descrambling with the sequence $\tilde { \mathbf { u } } _ { k }$ described in Sec. III-A. The i-th element of the descrambled LLR vector ${ \bf L } _ { k } ^ { a }$ is expressed as

$$
\mathbf {L} _ {k} ^ {a} [ i ] = (1 - 2 \tilde {\mathbf {u}} _ {k} [ i ]) \tilde {\mathbf {L}} _ {k} ^ {a} [ i ],\tag{48}
$$

<sup>7</sup>Initially, we set E $\{ { \bf x } ^ { \mathrm { D D } } [ l ] \} = 0$ and Var $\{ \mathbf { x } ^ { \mathrm { { D D } } } [ l ] \} = 1$ for ∀l.

where $0 \leqslant i \leqslant L _ { e n c } - 1$ , and $L _ { e n c }$ is the length of the encoded sequence. After that, the decoder performs a soft decoding and outputs the extrinsic LLR vector $\mathbf { L } _ { k } ^ { e }$ . The decoded LLR vector $\mathbf { L } _ { k } ^ { e }$ is bit-scrambled again to generate the vector $\tilde { \bf L } _ { k } ^ { e }$ for the ESE processing that updates the prior mean E $\{ \mathbf { x } ^ { \mathrm { { D D } } } [ l ] \}$ and variance E $\{ \mathbf { x } ^ { \mathrm { { D D } } } [ l ] \}$ in the next iteration. Specifically, the mean $\mathrm { E } \left\{ \mathbf { x } ^ { \mathrm { { D D } } } [ l ] \right\}$ and variance Var $\{ \mathbf { x } ^ { \mathrm { { D D } } } [ l ] \}$ in Eq. (45b) are respectively updated as

$$
\operatorname{E} \left\{\mathbf {x} ^ {\mathrm{DD}} [ l ] \right\} = \sum_ {x _ {m} \in \mathbb {X}} P _ {l, m} ^ {\mathrm{post}} x _ {m},\tag{49a}
$$

$$
\mathrm{Var} \left\{\mathbf {x} ^ {\mathrm{DD}} [ l ] \right\} = \sum_ {x _ {m} \in \mathbb {X}} P _ {l, m} ^ {\mathrm{post}} \big | x _ {m} - \mathrm{E} \left\{\mathbf {x} ^ {\mathrm{DD}} [ l ] \right\} \big | ^ {2},\tag{49b}
$$

where $P _ { l , m } ^ { \mathrm { p o s t } }$ is a posterior probability calculated from the LLR returned by the scrambler. The probability $P _ { l , m } ^ { \mathrm { p o s t } }$ is given by

$$
P _ {l, m} ^ {\mathrm{post}} = \prod_ {b = 0} ^ {\log_ {2} | \mathbb {X} | _ {c} - 1} P _ {l, b} ^ {(x _ {m}, b)},\tag{50a}
$$

$$
P _ {l, b} ^ {(x _ {m}, b)} = \left\{ \begin{array}{l l} \frac {1}{\exp (- \tilde {L} _ {l , b} ^ {e}) + 1}, & \quad \text {if} x _ {m} \in \mathbb {X} _ {b} ^ {(0)} \\ \frac {1}{\exp (\tilde {L} _ {l , b} ^ {e}) + 1}, & \quad \text {otherwise} \end{array} \right.\tag{50b}
$$

where $\tilde { L } _ { l . b } ^ { e }$ is the $( ( l - 1 ) \mathrm { l o g } _ { 2 } | \mathbb { X } | _ { c } + b )$ -th element of $\tilde { \bf L } ^ { e }$ , and $\tilde { \bf L } ^ { e } = [ \tilde { \bf L } _ { 1 } ^ { e } , \cdot \cdot \cdot , \tilde { \bf L } _ { K _ { a } } ^ { e } ]$ is the collection of the bit-scrambled LLR vector from all active devices. After a preset maximum number of the ESE iterations, a hard decision is made upon the decoder output, and we can determine the messages of all active devices $\{ \hat { \bf b } _ { 1 } , \hat { \bf b } _ { 2 } , \dots , \hat { \bf b } _ { K _ { a } } \}$

Finally, we analyze the computational complexity of the proposed cross-domain MUD and compare it with the LS-based parallel detection algorithm in [36]. The computational complexity of the LS-based detection algorithm is given by $\mathcal { O } \left( \bar { 2 } J K _ { a } ^ { 2 } M ^ { 3 } N + K _ { a } ^ { 3 } M ^ { 3 } N + K _ { a } M \bar { N } \right)$ which scales cubically with the delay-domain dimension. In contrast, the computational complexity of our proposed algorithm is $\mathcal { O } \left( J K _ { a } \overline { { { M N ^ { 2 } } } } ( M _ { t } + \bar { M } ) ( 2 + \vert \mathbb { X } \vert _ { c } ) \right)$ . By employing an elementary signal detection, the proposed cross-domain MUD achieves a significantly low overall computational complexity.

## VI. SIMULATION RESULTS

In this section, simulation results are provided to verify the effectiveness of our proposed scheme. The detailed system parameters are summarized in Table II. Each device employs a rate-1/2 repeat-accumulate (RA) code [46] followed by 4 repetitions as the channel code. In addition, the pilot matrices for all IoT devices are known to the receiver in advance, and the elements in pilot matrix $\mathbf { C } _ { k }$ are generated by the distribution $\mathcal { C N } ( 0 , 1 )$ . The AoAs $\theta _ { k } ^ { x }$ and $\theta _ { k } ^ { y }$ are IID with distribution $U ( - \pi , \pi )$ for all IoT devices. Following the notations in [36], we define the signal-to-noise ratio (SNR) as $\mathrm { S N R } = 1 0 { { \log } _ { 1 0 } } ( K _ { a } / { \sigma } _ { w } ^ { 2 } )$ . Finally, three performance metrics are considered in the following simulations, i.e., the activity detection error rate (AER) for UAD, the normalized mean square error (NMSE) for CE, and the bit error rate (BER) for MUD, which are defined as follows:

TABLE II  
SIMULATION PARAMETERS

<table><tr><td>Parameters</td><td>Values</td></tr><tr><td>Orbit altitude of LEO satellite</td><td>500 km</td></tr><tr><td>Velocity of LEO satellite</td><td>7.58 km/s</td></tr><tr><td>Service coverage radius</td><td>494.8 km</td></tr><tr><td>Carrier frequency</td><td>7.6 GHz</td></tr><tr><td>Number of LEO satellite antennas</td><td>64</td></tr><tr><td>Sub-carrier spacing</td><td>480 KHz</td></tr><tr><td>Bandwidth</td><td>128.88 MHz</td></tr><tr><td>Size of OTFS symbol (M,N)</td><td>(256, 8)</td></tr><tr><td>Channel code</td><td>rate-1/2 RA code</td></tr><tr><td>Modulation scheme</td><td>4QAM</td></tr><tr><td>Number of NLoS paths</td><td>2</td></tr><tr><td>AoA range</td><td> $-\pi \leqslant \theta_{k}^{x}, \theta_{k}^{y} \leqslant \pi$ </td></tr><tr><td>Remnant delay offset range</td><td>0 ~ 0.26μs</td></tr><tr><td>Doppler shift range</td><td>-192.0 ~ 192.0KHz</td></tr><tr><td>Rician factor</td><td>10 dB</td></tr></table>

![](images/7b6ee23da5d8bca84354d944159025fa53206391b87efd1425bd2a2fce265743.jpg)

![](images/407977c755881f43373291e9053bbc1fb1e3348d93f338244568b7d7f02db50a.jpg)  
(a)  
(b)  
Fig. 6. Impacts of Rician factor under (a) different pilot length $M _ { t }$ with $J = 6 4 ,$ , and (b) different antenna number J with $M _ { t } = 6 0$ . The settings are SNR = 10 dB, $K = 1 0 0 .$ $K _ { a } = 1 0$ and $Q _ { k } = 2$ for ∀k.

$$
\mathrm{AER} = \frac {1}{K} \sum_ {k = 1} ^ {K} | \alpha_ {k} - \hat {\alpha} _ {k} |,\tag{51a}
$$

$$
\mathrm{NMSE} = \frac {\sum_ {k = 1} ^ {K} \sum_ {j = 1} ^ {J} \left\| \alpha_ {k} \mathbf {H} _ {k , j} ^ {\mathrm{TD}} - \hat {\alpha} _ {k} \hat {\mathbf {H}} _ {k , j} ^ {\mathrm{TD}} \right\| _ {2} ^ {2}}{\sum_ {k = 1} ^ {K} \sum_ {j = 1} ^ {J} \left\| \alpha_ {k} \mathbf {H} _ {k , j} ^ {\mathrm{TD}} \right\| _ {2} ^ {2}},\tag{51b}
$$

$$
\mathrm{BER} = \frac {E _ {a} L _ {\text { info }} + B _ {a}}{K _ {a} L _ {\text { info }}},\tag{51c}
$$

where $E _ { a }$ is the number of falsely identified devices, $L _ { \mathrm { i n f o } }$ is the information length of original data sequence $\mathbf { b } _ { k }$ , and $B _ { a }$ is the total error bits of the correctly identified active devices.

## A. AER of User Activity Detection

Our proposed UAD method is based on the capture of the LoS path, and hereby we investigate the AER performance with different LoS-path powers (i.e., Rician factors). The simulation results are illustrated with various pilot length $M _ { t }$ in Fig. 6(a) and various antenna number J in Fig. 6(b). It is shown that, even with a small Rician factor $\gamma _ { k } = 3 \mathrm { d B }$ , the proposed LoS-Cap UAD method can still work effectively. In addition, increasing the antenna number J or the pilot length $M _ { t }$ can further enhance the UAD accuracy.

![](images/9b9e092ecafbbb601b3e830a8cabae478fd76076cbc9b23d856cd2b36a945ad1.jpg)

![](images/bcd63cb6c9a73225f4bf3b1ac02e1d4625d11657dc4a359677928e1e7a9ad52c.jpg)  
(b)

(a)  
Fig. 7. Impacts of NLoS-path number under (a) different pilot length $M _ { t }$ with $J = 6 \bar { 4 } ,$ and (b) different antenna number J with $M _ { t } = 6 0 .$ . The settings are SNR = 10 dB, K = 100, $K _ { a } = 1 0$ , and $\gamma _ { k } = 1 0$ dB for ∀k.  
![](images/aa5e7803bba51bf30c4d37e065316b072e1ae8acd1ba781f63e670141f3d5a32.jpg)

![](images/a73f827e7461093299e1a67e879cbbba455820ae03064e88de2a17c0557308ac.jpg)  
(a)  
(b)  
$\mathrm { F i g } .$ . 8. Impacts of active-device number under (a) different pilot length M<sub>t</sub> with $J = { \bar { 6 4 } } .$ , and (b) different antenna number J with $M _ { t } = 6 0$ . The settings are SNR = 10 dB, K = 100, $\gamma _ { k } = 1 0$ dB and $Q _ { k } = 2$ for ∀k.

The number of NLoS paths $Q _ { k }$ is also an important factor that affects the performance of the proposed LoS-Cap UAD algorithm. Fig. 7 shows the AER performance of UAD with different number of NLoS paths. It can be observed that with an increasing number of NLoS paths, there is a rise of the pilot overheads to maintain UAD accuracy. This could be attributed to the fact that a greater number of NLoS paths usually results in stronger interference for capturing the LoS path.

Moreover, due to the bursty nature of data transmission in IoT applications, the number of active devices is continuously varying. We also investigate the AER performance under different number of active devices, and the numerical results are illustrated in Fig. 8. It is shown that the proposed LoS-Cap UAD algorithm can support a wide range of active devices.

For comparison, we simulate the AER performance of the training sequence-aided OTFS (TS-OTFS) scheme [36]. Fig. 9 illustrates the impact of Doppler shift $\kappa _ { k }$ and NLoS-path number $Q _ { k }$ for different pilot lengths. It can be observed that to guarantee the same AER performance, the proposed LoS-Cap UAD method requires fewer pilot overheads compared to the joint UAD and CE method in the TS-OTFS scheme. The proposed LoS-Cap UAD method can utilize the entire received pilot segment for activity detection. In contrast, the TS-OTFS scheme strongly depends on the ISI-free region in the received pilot segment, which leads to a low transmission efficiency. Additionally, we observe that the proposed LoS-Cap UAD method has better robustness to the Doppler shift and NLoS-path number than the TS-OTFS scheme. This is because our algorithm only captures the LoS path to detect the activity of each device, and does not require the TSL channel to be static within each received pilot segment.

![](images/c4e53d195a139c4b159f410ad3dce7ac64d4f84344bd6ca71153b82f37baeff9.jpg)  
Fig. 9. Comparison of AER performance under different TSL channel parameters. The settings are $\mathrm { S N R } = 2 0$ dB, J = 64, $K = 1 0 0 .$ $K _ { a } = 1 0 .$ and $\gamma _ { k } = 1 0$ dB for ∀k.

![](images/11837335a863c28bbdc72e56e37ba138310c5d3797e9c54f058db8f45382b840.jpg)

![](images/3e703259dbad480c1d4b5aaa3177d752e74ec15423842636095618748b95ee26.jpg)  
(a)  
(b)  
Fig. 10. NMSE performance under (a) different Rician factor $\gamma _ { k }$ with $Q _ { k } = 2$ and (b) different NLoS-path number $Q _ { k }$ with $\gamma _ { k } = 1 0 ~ \mathrm { d B }$ . The settings are $\mathrm { S N R } = 1 0 ~ \mathrm { d B }$ $J = 6 4$ $K = 1 0 0$ , and $K _ { a } = 1 0$

## B. NMSE of Channel Estimation

This subsection further investigates the NMSE performance of the proposed AoA-aided CE algorithm. Fig. 10(a) and Fig. 10(b) show the NMSE performance under different Rician factor $\gamma _ { k }$ and different NLoS-path number $Q _ { k } ,$ , respectively. If we further fix the pilot length $M _ { t }$ , increasing the Rician factor $\gamma _ { k }$ will also help improve the CE accuracy. This is due to the fact that the proposed AoA-aided CE method depends on the detection accuracy of UAD. As shown in Fig. 6, a larger Rician factor can effectively improve the UAD accuracy. On the other hand, the simulation results in Fig. 10(b) show that a smaller number of NLoS paths implies more accurate CE. This is because the CE target h in Eq. (36) will become more sparse with a smaller $Q _ { k }$ , which improves the accuracy of the OMP-based CE in Algorithm 1.

To verify the effectiveness of our proposed AoA-aided CE method, we compare it with several state-of-the-art solutions, including the 2D off-grid sparse Bayesian learning (SBL) algorithm [28], the generalized approximate message passing algorithm combined with the sparse Bayesian learning and two-dimensional convolution (Conv-SBL GAMP) algorithm [34], and the two-stage CE method in the TS-OTFS scheme [36]. The simulation results are illustrated in Fig. 11.

![](images/639841bf9517fe14cb67a8327e3fa17829503ae0bc29497cbd6537dc100212b0.jpg)

![](images/b6b6a5215e5cdecbbffc142e7d50886a5f1aba151eef464c3a54e595ba622fe1.jpg)  
(b)

(a)  
Fig. 11. Comparison of NMSE performance for different algorithms under (a) varying pilot length with SNR = 20 dB and (b) varying SNR with $M _ { t } = 8 0 .$ The settings are ${ \bar { \boldsymbol { J } } } = 6 4 .$ $K = 1 0 0 .$ , and $K _ { a } = 1 0$  
![](images/d5ea4d47c50487e16841632d5b646c75f70c3157234e0d74a32188d9481ab6a6.jpg)  
Fig. 12. BER performance comparison with known CIR scheme under different QAM constellations. The settings are $J = 6 4 ,$ , K = 100, $K _ { a } = 8 ,$ $M _ { t } = 6 0$ $\gamma _ { k } = 1 0$ dB and $Q _ { k } = 2$ for ∀k.

As shown in Fig. 11(a), with different pilot length $M _ { t } ,$ the proposed AoA-aided CE method always outperforms the other solutions. This performance gap is especially obvious in the low pilot-length regime. The superior performance of our proposed AoA-aided CE method is attributed to the 2D-MUSIC algorithm, which can efficiently exploit both the received data segment and pilot segment for AoA estimation. Therefore, the 2D-MUSIC algorithm helps to combat the Doppler shift with lower pilot overhead. Fig. 11(b) compares the NMSE performance of different algorithms under varying SNR. It is shown that the proposed AoA-aided CE method can work in a wide SNR regime.

## C. BER of Multi-User Detection

In this subsection, we investigate the efficiency of the proposed CD-ESE MUD algorithm. Fig. 12 shows the BER performance of the proposed MUD under different QAM constellations. The BER performance of the known CIR-based scheme is also provided as the baseline. It can be observed that as the SNR increases, the BER performance of our proposed method progressively approaches that of the known CIR-based scheme. This can be attributed to the fact that in the relatively high SNR regime, the residual errors caused by the AoA-aided

![](images/5e314126dea659845419ee15212d49101ce4904078b83f93f3b60131b65a5ad1.jpg)  
Fig. 13. Comparison of BER performance for different schemes under the spatially correlated TSL channels. The settings are $J = 6 4 , K = 1 0 0 , K _ { a } =$ $4 , M _ { t } = 6 0 , \gamma _ { k } = 1 0$ dB and $Q _ { k } = 2$ for ∀k with 4QAM modulation.

CE would become smaller, and thus the effect of the imperfect CE on the accuracy of MUD can be neglected.

As shown in Fig. 13, we simulate the BER performance of the proposed OTFS-SDMA scheme under the spatially correlated TSL channel scenarios, and compare it with existing schemes, including the TS-OTFS scheme [36], the OTFS scheme with the code-division multiple access (OTFS-CDMA) [37], and the OTFS scheme with the interleave-division multiple access (OTFS-IDMA) [47]. In the correlated channel scenarios, active IoT devices are in close proximity to each other, resulting in minor differences in their AoAs. It is shown that the BER performance of the proposed OTFS-SDMA significantly outperforms that of the TS-OTFS and OTFS-CDMA schemes. This is because the proposed CD-ESE MUD algorithm can effectively utilize the bit-level and symbollevel scrambling sequences to distinguish different devices. In contrast, the traditional CDMA scheme fails to ensure codeword orthogonality in the received signal due to the delay offset between active devices. Additionally, we observe from Fig. 13 that in the high SNR regime, the OTFS-SDMA scheme outperforms the OTFS-IDMA scheme. This observation can be attributed to the fact that the bit-level and symbol-level scrambling can transform the OTFS-modulated symbols into Gaussian-like sources [48], [49], thereby facilitating higher transmission rate.

## VII. CONCLUSION

In this article, we investigate an OTFS-SDMA scheme for GF-RA in LEO satellite IoT. On this basis, to handle the problems of UAD, CE, and MUD, we first propose a Doppler shift-tolerant LoS-Cap UAD method without depending on the assumption of a static TSL. Then, we detect the AoAs of active devices with the 2D-MUSIC algorithm and further estimate the Doppler shifts. After that, the OMP algorithm is adopted to recover the sparse CIR. With the UAD and CE results, we propose a low-complexity CD-ESE MUD structure to separate multi-user data. Finally, simulation results demonstrate the effectiveness and superiority of our proposed scheme, particularly for LEO satellite-based massive access.

## REFERENCES

[1] P. Yue et al., “Low Earth orbit satellite security and reliability: Issues, solutions, and the road ahead,” IEEE Commun. Surveys Tuts., vol. 25, no. 3, pp. 1604–1652, 3rd Quart., 2023.

[2] M. M. Azari et al., “Evolution of non-terrestrial networks from 5G to 6G: A survey,” IEEE Commun. Surveys Tuts., vol. 24, no. 4, pp. 2633–2672, 4th Quart., 2022.

[3] O. Kodheli et al., “Satellite communications in the new space era: A survey and future challenges,” IEEE Commun. Surveys Tuts., vol. 23, no. 1, pp. 70–109, 1st Quart., 2021.

[4] G. Zeng, Y. Zhan, and H. Xie, “Channel allocation for mega LEO satellite constellations in the MEO-LEO networked telemetry system,” IEEE Internet Things J., vol. 10, no. 3, pp. 2545–2556, Feb. 2023.

[5] X. Fang, W. Feng, T. Wei, Y. Chen, N. Ge, and C.-X. Wang, “5G embraces satellites for 6G ubiquitous IoT: Basic models for integrated satellite terrestrial networks,” IEEE Internet Things J., vol. 8, no. 18, pp. 14399–14417, Sep. 2021.

[6] R. Deng, B. Di, H. Zhang, L. Kuang, and L. Song, “Ultra-dense LEO satellite constellations: How many LEO satellites do we need?,” IEEE Trans. Wireless Commun., vol. 20, no. 8, pp. 4843–4857, Aug. 2021.

[7] M. Centenaro, C. E. Costa, F. Granelli, C. Sacchi, and L. Vangelista, “A survey on technologies, standards and open challenges in satellite IoT,” IEEE Commun. Surveys Tuts., vol. 23, no. 3, pp. 1693–1720, 3rd Quart., 2021.

[8] J. Heo, S. Sung, H. Lee, I. Hwang, and D. Hong, “MIMO satellite communication systems: A survey from the PHY layer perspective,” IEEE Commun. Surveys Tuts., vol. 25, no. 3, pp. 1543–1570, 3rd Quart., 2023.

[9] Y. Zuo, M. Yue, M. Zhang, S. Li, S. Ni, and X. Yuan, “OFDM-based massive connectivity for LEO satellite Internet of Things,” IEEE Trans. Wireless Commun., vol. 22, no. 11, pp. 8244–8258, Nov. 2023.

[10] Z. Zhang et al., “User activity detection and channel estimation for grantfree random access in LEO satellite-enabled Internet of Things,” IEEE Internet Things J., vol. 7, no. 9, pp. 8811–8825, Sep. 2020.

[11] M. Ying, X. Chen, and X. Shao, “Exploiting tensor-based Bayesian learning for massive grant-free random access in LEO satellite Internet of Things,” IEEE Trans. Commun., vol. 71, no. 2, pp. 1141–1152, Feb. 2023.

[12] C. Guo, X. Chen, J. Yu, and Z. Xu, “Design of joint device and data detection for massive grant-free random access in LEO satellite Internet of Things,” IEEE Internet Things J., vol. 10, no. 8, pp. 7090–7099, Apr. 2023.

[13] K. Ying et al., “Quasi-synchronous random access for massive MIMObased LEO satellite constellations,” IEEE J. Sel. Areas Commun., vol. 41, no. 6, pp. 1702–1722, Jun. 2023.

[14] X. Wang, W. Shen, C. Xing, J. An, and L. Hanzo, “Joint Bayesian channel estimation and data detection for OTFS systems in LEO satellite communications,” IEEE Trans. Commun., vol. 70, no. 7, pp. 4386–4399, Jul. 2022.

[15] Y. Zhang, Q. Guo, Z. Wang, J. Xi, and N. Wu, “Block sparse Bayesian learning based joint user activity detection and channel estimation for grant-free NOMA systems,” IEEE Trans. Veh. Technol., vol. 67, no. 10, pp. 9631–9640, Oct. 2018.

[16] L. Liu and W. Yu, “Massive connectivity with massive MIMO—Part I: Device activity detection and channel estimation,” IEEE Trans. Signal Process., vol. 66, no. 11, pp. 2933–2946, Jun. 2018.

[17] Y. Cheng, L. Liu, and L. Ping, “Orthogonal AMP for massive access in channels with spatial and temporal correlations,” IEEE J. Sel. Areas Commun., vol. 39, no. 3, pp. 726–740, Mar. 2021.

[18] H. Iimori, T. Takahashi, K. Ishibashi, G. T. F. de Abreu, D. Gonzalez,´ and O. Gonsa, “Joint activity and channel estimation for extra-large MIMO systems,” IEEE Trans. Wireless Commun., vol. 21, no. 9, pp. 7253–7270, Sep. 2022.

[19] Z. Zhang, Y. Li, C. Huang, Q. Guo, C. Yuen, and Y. L. Guan, “DNNaided block sparse Bayesian learning for user activity detection and channel estimation in grant-free non-orthogonal random access,” IEEE Trans. Veh. Technol., vol. 68, no. 12, pp. 12000–12012, Dec. 2019.

[20] Y. Cui, S. Li, and W. Zhang, “Jointly sparse signal recovery and support recovery via deep learning with applications in MIMO-based grant-free random access,” IEEE J. Sel. Areas Commun., vol. 39, no. 3, pp. 788–803, Mar. 2021.

[21] X. Bian, Y. Mao, and J. Zhang, “Joint activity detection, channel estimation, and data decoding for grant-free massive random access,” IEEE Internet Things J., vol. 10, no. 16, pp. 14042–14057, Aug. 2023.

[22] Y. Zhang, G. Song, Y. Li, Z. Zhang, Y. L. Guan, and C. Yuen, “Signal scrambling based joint blind channel estimation, activity detection, and decoding for massive random access,” IEEE Trans. Wireless Commun., vol. 23, no. 8, pp. 9629–9642, Aug. 2024.

[23] J. Shi et al., “OTFS enabled LEO satellite communications: A promising solution to severe Doppler effects,” IEEE Netw., vol. 38, no. 1, pp. 203–209, Jan. 2024.

[24] R. Hadani et al., “Orthogonal time frequency space modulation,” in Proc. IEEE Wireless Commun. Netw. Conf. (WCNC), San Francisco, CA, USA, Mar. 2017, pp. 1–6.

[25] P. Raviteja et al., “Embedded pilot-aided channel estimation for OTFS in delay-Doppler channels,” IEEE Trans. Veh. Technol., vol. 68, no. 5, pp. 4906–4917, May 2019.

[26] T. Thaj and E. Viterbo, “Low complexity iterative rake decision feedback equalizer for zero-padded OTFS systems,” IEEE Trans. Veh. Technol., vol. 69, no. 12, pp. 15606–15622, Dec. 2020.

[27] W. Yuan, Z. Wei, J. Yuan, and D. W. K. Ng, “A simple variational Bayes detector for orthogonal time frequency space (OTFS) modulation,” IEEE Trans. Veh. Technol., vol. 69, no. 7, pp. 7976–7980, Jul. 2020.

[28] Z. Wei et al., “Off-grid channel estimation with sparse Bayesian learning for OTFS systems,” IEEE Trans. Wireless Commun., vol. 21, no. 9, pp. 7407–7426, Sep. 2022.

[29] S. Li, W. Yuan, Z. Wei, and J. Yuan, “Cross domain iterative detection for orthogonal time frequency space modulation,” IEEE Trans. Wireless Commun., vol. 21, no. 4, pp. 2227–2242, Apr. 2022.

[30] P. Raviteja, K. T. Phan, Y. Hong, and E. Viterbo, “Interference cancellation and iterative detection for orthogonal time frequency space modulation,” IEEE Trans. Wireless Commun., vol. 17, no. 10, pp. 6501–6515, Oct. 2018.

[31] C. Liu, S. Li, W. Yuan, X. Liu, and D. W. K. Ng, “Predictive precoder design for OTFS-enabled URLLC: A deep learning approach,” IEEE J. Sel. Areas Commun., vol. 41, no. 7, pp. 2245–2260, Jul. 2023.

[32] B. Shen, Y. Wu, W. Zhang, G. Y. Li, J. An, and C. Xing, “LEO satellite-enabled grant-free random access with MIMO-OTFS,” in Proc. IEEE Global Commun. Conf., Rio de Janeiro, Brazil, Dec. 2022, pp. 3308–3313.

[33] B. Shen, Y. Wu, W. Zhang, S. Chatzinotas, and B. Ottersten, “Joint device identification, channel estimation, and signal detection for LEO satellite-enabled random access,” in Proc. IEEE Global Commun. Conf., Kuala Lumpur, Malaysia, Dec. 2023, pp. 679–684.

[34] B. Shen, Y. Wu, J. An, C. Xing, L. Zhao, and W. Zhang, “Random access with massive MIMO-OTFS in LEO satellite communications,” IEEE J. Sel. Areas Commun., vol. 40, no. 10, pp. 2865–2881, Oct. 2022.

[35] Z. Gao et al., “Grant-free NOMA-OTFS paradigm: Enabling efficient ubiquitous access for LEO satellite Internet-of-Things,” IEEE Netw., vol. 37, no. 1, pp. 18–26, Jan. 2023.

[36] X. Zhou et al., “Active terminal identification, channel estimation, and signal detection for grant-free NOMA-OTFS in LEO satellite Internet-of-Things,” IEEE Trans. Wireless Commun., vol. 22, no. 4, pp. 2847–2866, Apr. 2023.

[37] N. S. Weerasinghe and T. Hasimoto, “Convolutional spreading CDMA and comparison with the DS-CDMA with RAKE receiver,” IEEE Trans. Commun., vol. 54, no. 11, pp. 1918–1922, Nov. 2006.

[38] K. Deka, A. Thomas, and S. Sharma, “OTFS-SCMA: A code-domain NOMA approach for orthogonal time frequency space modulation,” IEEE Trans. Commun., vol. 69, no. 8, pp. 5043–5058, Aug. 2021.

[39] Technical Specification Group Radio Access Network; Study on New Radio (NR) to Support Non-Terrestrial Networks, document TR 38.811, Version 15.4.0, 3GPP, Sep. 2020.

[40] L. You, K.-X. Li, J. Wang, X. Gao, X.-G. Xia, and B. Ottersten, “Massive MIMO transmission for LEO satellite communications,” IEEE J. Sel. Areas Commun., vol. 38, no. 8, pp. 1851–1865, Aug. 2020.

[41] F. P. Fontan, M. Vazquez-Castro, C. E. Cabado, J. P. Garcia, and E. Kubista, “Statistical modeling of the LMS channel,” IEEE Trans. Veh. Technol., vol. 50, no. 6, pp. 1549–1567, Nov. 2001.

[42] H. Chougrani, S. Kisseleff, W. A. Martins, and S. Chatzinotas, “NB-IoT random access for nonterrestrial networks: Preamble detection and uplink synchronization,” IEEE Internet Things J., vol. 9, no. 16, pp. 14913–14927, Aug. 2022.

[43] Y. Zhang, Y. Wang, Z. Tian, G. Leus, and G. Zhang, “Efficient angle estimation for MIMO systems via redundancy reduction representation,” IEEE Signal Process. Lett., vol. 29, pp. 1052–1056, 2022.

[44] D. Tse and P. Viswanath, Fundamentals ofWireless Communication, 3rd ed., Oxford, U.K.: Cambridge Univ. Press, 2005.

[45] P. Zhu, H. Lin, J. Li, D. Wang, and X. You, “High-performance channel estimation for mmWave wideband systems with hybrid structures,” IEEE Trans. Commun., vol. 71, no. 4, pp. 2503–2516, Apr. 2023.

[46] G. Song, J. Cheng, and Y. Watanabe, “Maximum sum rate of repeataccumulate interleave-division system by fixed-point analysis,” IEEE Trans. Commun., vol. 60, no. 10, pp. 3011–3022, Oct. 2012.

[47] L. Ping, L. Liu, K. Wu, and W. K. Leung, “Interleave division multipleaccess,” IEEE Trans. Wireless Commun., vol. 5, no. 4, pp. 938–947, Apr. 2006.

[48] L. Liu, C. Yuen, Y. L. Guan, Y. Li, and Y. Su, “Convergence analysis and assurance for Gaussian message passing iterative detector in massive MU-MIMO systems,” IEEE Trans. Wireless Commun., vol. 15, no. 9, pp. 6487–6501, Sep. 2016.

[49] M. Eroz, N. Becker, R. I. Seshadri, and L.-N. Lee, “New results in asynchronous scrambled coded multiple access: Multi-stream transmission and application to 5G small data networks,” in Proc. IEEE 90th Veh. Technol. Conf. (VTC-Fall), Honolulu, HI, USA, Sep. 2019, pp. 1–6.

![](images/939166d4076a5a88fcf8cb298ecaa3a57a41c56e120951372ff4115c6646c303.jpg)  
Qiqi Ren received the B.Eng. degree in electronic and information engineering from Xi’an Shiyou University, Xi’an, China, in 2020. He is currently pursuing the Ph.D. degree in communication and information systems with the State Key Laboratory of Integrated Services Networks, Xidian University, Xi’an. His research interests include satellite communications, random access, message-passing algorithms, and multi-user systems.

![](images/8985b0ff33ed0451acd58231280ea8c5c25525efc167ba95dac11ea9d861c443.jpg)  
and MIMO techniques.

Ying Li (Member, IEEE) received the B.S. degree in telecommunication engineering and the Ph.D. degree in communication and information systems from Xidian University, Xi’an, China, in 1995 and 2005, respectively. From 2011 to 2012, she was with the University of California at Davis, Davis, CA, USA, as a Visiting Scholar. She is currently a Professor with Xidian University. Her current research interests include design and analysis for wireless systems, including channel coding, wireless network communications, interference processing,

![](images/b1543630639ecd1b684bd0516e9658e200b596a5b2ee989d3a719aba9064fee7.jpg)

Zhaoji Zhang (Member, IEEE) received the B.Eng. degree in telecommunication engineering from the Ocean University of China, Qingdao, China, in 2015, and the Ph.D. degree in communication and information systems from Xidian University, Xi’an, China, in 2020. From 2018 to 2019, he was with the School of Electrical and Electronic Engineering, Nanyang Technological University, Singapore, as a Visiting Ph.D. Student. He is currently with Xidian University. His research interests include channel coding, message passing algorithms, deep neural networks, and random access in M2M communications.

![](images/522aa22b8d3a3343cfb27b34c7ace16d70504ee3cdc9005851256a45c21ba87d.jpg)

Shan Lu (Member, IEEE) received the B.S. and M.S. degrees in telecommunications engineering from Xidian University, Xi’an, China, in 2007 and 2010, respectively, and the Ph.D. degree in information and computer science from Doshisha University, Kyoto, Japan, in 2014. From 2014 to 2016, she was a Research Assistant at Doshisha University. From 2016 to 2023, she was an Assistant Professor at Gifu University. She is currently a Lecturer with the Department of Information and Communication Engineering, Graduate School of Engineering,

Nagoya University, Nagoya, Japan. Her research interests include visible light communications, machine learning applications in communications, multiuser coding, and coding theory. She received the IEEE Information Theory Society Japan Chapter Young Researcher Best Paper Award in 2020.
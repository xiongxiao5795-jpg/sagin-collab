# LEO Satellite-Enabled Random Access With Large Differential Delay and Doppler Shift

Boxiao Shen , Student Member, IEEE, Yongpeng Wu , Senior Member, IEEE, Wenjun Zhang , Fellow, IEEE, Symeon Chatzinotas , Fellow, IEEE, and Bjorn Ottersten¨ , Fellow, IEEE

Abstract— This paper investigates joint device identification, channel estimation, and symbol detection for LEO satelliteenabled grant-free random access systems, specifically targeting scenarios where remote Internet-of-Things (IoT) devices operate without global navigation satellite system (GNSS) assistance. Considering the constrained power consumption of these devices, the large differential delay and Doppler shift are handled at the satellite receiver. We firstly propose a spreading-based multiframe transmission scheme with orthogonal time-frequency space (OTFS) modulation to mitigate the doubly dispersive effect in time and frequency, and then analyze the input-output relationship of the system. Next, we propose a receiver structure based on three modules: a linear module for identifying active devices that leverages the generalized approximate message passing algorithm to eliminate inter-user and inter-carrier interference; a non-linear module that employs the message passing algorithm to jointly estimate the channel and detect the transmitted symbols; and a third module that aims to exploit the three dimensional block channel sparsity in the delay-Doppler-angle domain. Soft information is exchanged among the three modules by careful message scheduling. Furthermore, the expectation-maximization algorithm is integrated to adjust phase rotation caused by the fractional Doppler and to learn the hyperparameters in the priors. Finally, the convolutional neural network is incorporated to enhance the symbol detection. Simulation results demonstrate that the proposed transmission scheme boosts the system performance, and the designed algorithms outperform the conventional methods significantly in terms of the device identification, channel estimation, and symbol detection.

Index Terms— Satellite communications, random access, OTFS, message passing, doubly dispersive effect.

## I. INTRODUCTION

NTERNET-OF-THINGS (IoT) is one of the most important scenarios for the next-generation communications [2]. A considerable part of IoT devices is distributed in remote areas to support applications, such as smart agriculture, climate monitoring, and intelligent transportation systems [3]. However, existing cellular networks, mainly located in densely populated regions, struggle to provide the ubiquitous connectivity required by these diverse IoT applications. Recently, low earth orbit (LEO) satellites have gained substantial interest, positioned to complement and expand existing terrestrial networks to achieve global connectivity [4]. The commercial interest in LEO satellite-enabled access first surged in the 1990s. Unfortunately, most of these early attempts failed, and only a few, such as Iridium, Globalstar, and Orbcomm, have had varying degrees of success [5]. Nowadays, the advancements in aerospace, production, and communication technologies have renewed the LEO satellite market, where systems like Starlink and OneWeb have deployed extensively [6]. These developments pave the way for LEO satellite communications to offer seamless global coverage. In contrast to traditional human-centric communications, IoT primarily relies on machine-type communications (MTC), which are often delay-tolerant, low data-rate and in some cases periodic [7]. In this scenario, the random access protocol is crucial for enabling efficient connectivity.

Grant-free random access (GFRA) preferred in MTC has been proposed to reduce signaling overhead and enhance access capability [8]. Over the past few years, the extensive research has been conducted for joint device identification and channel estimation (JDICE) in terrestrial GFRA systems [9], [10], [11], [12], [13], [14], [15]. Specifically, [9], [10], [11] treated JDICE as a sparse signal recovery problem within the framework of compressed sensing. Here, the device pilots serve as a sensing matrix, and the problem is tackled using the approximate message passing (AMP) algorithm. The authors in [12] employed block sparse Bayesian learning to develop a low-complexity message passing (MP) solution. By exploiting the sparse feature and low-rank structure of the device state matrix, Shao et al. [13] proposed a dimension reduction to decrease the computational complexity and developed a Riemannian trust-region algorithm for JDICE. The integration of orthogonal frequency division multiplexing (OFDM) into GFRA systems was investigated in [14] and [15]. The authors in [14] proposed the generalized multiple measurement vector AMP algorithm to exploit the channel sparsity in the angular domain, with the state evolution framework provided to predict performance. The authors in [15] further addressed the challenges of timing and frequency offsets by modeling their effects as phase shifts on the pilot matrix, leading to a multiple measurement vector recovery problem for JDICE. Then, to effectively exploit the structured sparsity resulting from this model, a structured generalized approximate message passing (GAMP) algorithm was developed. To further improve system performance, Jiang et al. [16] and Huang et al. [17] adopted spreading-based transmission schemes and designed an MP-based algorithm to perform joint device identification, channel estimation, and symbol detection (JDICESD). It should be noted that the schemes in [9], [10], [11], [12], [13], [14], [15], [16], and [17] are designed for block fading channels, which are assumed to remain constant during one block transmission. Meanwhile, [15] does not take the significant Doppler shift into account and assumes that the frequency offset tends to zero. However, the inherent high mobility of LEO satellites introduces significant Doppler shifts, leading to rapid time variability on the terrestrial-satellite links (TSLs), probably resulting in outdated channel state information [18]. Moreover, the long distance between the ground devices and satellites induces a larger propagation delay as compared to terrestrial systems. These issues may also cause severe inter-symbol and inter-carrier interference, degrading the performance of existing algorithms. Consequently, current terrestrial GFRA frameworks, without adjustments or new designs, cannot be directly applied to the highly dynamic LEO satellite IoT communications.

The 3rd generation partnership project (3GPP) recommendations for non-terrestrial networks (NTN) address large delays and Doppler shifts depending on whether the terrestrial device is equipped with a built-in global navigation satellite system (GNSS) or not [19], [20]. Devices with GNSS pre-compensate for Doppler shift and propagation delay before uplink transmission, utilizing the knowledge of satellite ephemeris and device’s location. Conversely, for devices without GNSS, the satellite broadcasts a common delay during the initial cell-search procedure. Following this, the differential delay and Doppler shift are either pre-compensated at the device side or managed by the satellite during uplink transmission. This particular scenario is a critical focus in ongoing 3GPP NTN standardization efforts, with several work items actively seeking solutions [21], [22]. Notably, most existing traditional LEO satellite-enabled GFRA schemes [23], [24], [25], [26] are tailored primarily for the first scenario, where the residual delay and Doppler shift remain within a small range. Specifically, [23] and [24] assumed a perfect compensation: In [23], the authors transformed the received signal to a tensor decomposition form and proposed a Bayesian learning algorithm for JDICE. Meanwhile, Guo et al. [24] investigated the joint device identification and data detection, where the active device maps the data to a codeword from a predetermined and unique codebook. Then, the active devices and the transmitted codewords were detected by maximizing the likelihood function of the received signal. Additionally, the authors in [25] proposed a OFDM-symbol repetition technique combined with a grid-based parametric model to address the residual delay and Doppler shift. Based on this model, a modified variance state propagation algorithm was designed for JDICE. Furthermore, Li et al. [26] focused on the line-ofsight path, assuming asynchronous signals at the frame level but synchronous at the slot level, and developed an AMP-based algorithm for joint active device, delay, and Doppler detection.

However, as indicated in [21] and [22], the GNSS-assisted schemes pose additional problems. Firstly, the procedure for updating satellite ephemeris at the device level remains ambiguous. Secondly, frequent estimation and compensation for Doppler and delay could dramatically reduce battery life time of the terrestrial devices. Remote IoT devices, specifically designed to be smaller, lighter, more powerful, and lower in cost, face particular challenges. For instance, devices in low-power wide-area networks (LPWANs) are expected to operate autonomously for about ten years with just two AA batteries [27]. Consequently, GNSS-based solutions may be impractical for these remote IoT applications. In scenario without GNSS, a significant issue is the persistence of large differential delay and Doppler shift, with the differential delay potentially exceeding one symbol duration and the Doppler shift surpassing one subcarrier spacing. To tackle this issue, the authors in [21] proposed to pre-compensate the Doppler shift at the terrestrial device level using the initial cell-search procedure in the grant-based random access. For the differential delay problem, the inherent phase ambiguity problem is solved using a discrimination criterion based on the estimation of Doppler rate. Building on this, Xu et al. [22] introduced a refinement estimation stage utilizing change point detection. However, both schemes proposed in [21] and [22] still require terrestrial devices to pre-compensate for a major portion of Doppler shift, adversely affecting their energy efficiency. Orthogonal time frequency space (OTFS) modulation has emerged as a promising solution to ensure reliable communications in LEO satellite-enabled GRFA systems [28], [29], [30], which converts the time-frequency channels into quasi-static delay-Doppler channels [31], [32]. In [28], OTFS is combined with tandem spreading multiple access to accom modate the differential Doppler shift characteristics in LEO satellite-enabled GFRA. To exploit the spatial diversity, the integration of massive multiple-input multiple-output (MIMO) with OTFS-based GFRA has been explored in [29] and [30]. Specifically, Shen et al. [29] introduced a two-dimensiona (2D) pattern coupled hierarchical prior within sparse Bayesian learning for JDICE, exploiting channel sparsity in the delay Doppler-angle domain. Zhou et al. [30] investigated OTFS aided by training sequences and proposed a two-stage JDICE scheme alongside a streamlined multi-user symbol detection method. It is worth noting that techniques in [28], [29], and [30] require terrestrial devices to pre-compensate for a substantial part of the propagation delay, introducing additional complexity for remote IoT devices.

Overall, previous studies have primarily focused on GNSSbased solutions, which are unsuitable for power-limited remote IoT applications due to their high energy demands. Even non-GNSS solutions, such as those in [21] and [22], and recent OTFS-based GFRA systems, require terrestrial devices to pre-compensate for significant Doppler shift or delay, increasing their complexity and energy consumption. In this paper, we investigate LEO satellite-enabled GFRA systems where devices operate without GNSS. To further reduce energy consumption, we eliminate the need for terrestrial devices to pre-compensate for the large differential delay and Doppler shift. Instead, we propose a spreading-based multiframe OTFS transmission scheme, combined with a MP-based JDICESD algorithm to mitigate these negative effects at the satellite receiver. Our main contributions are summarized as follows:

• We propose a spreading-based multi-frame OTFS transmission scheme to mitigate the doubly dispersive effect and increase the undersampling ratio by exploiting the quasi-static properties of the channel in the delay-Doppler domain. Subsequently, we conduct a detailed analysis of the symbol-level input-output relationship within the system.

• Based on the proposed transmission scheme, a MPbased algorithm is designed for JDICESD. We divide the receiver structure into three modules: Delay-wise device activity identification (DDAI) module handles the received signal along the delay dimension in parallel and employs the GAMP algorithm to eliminate the inter-user and inter-carrier interference; Joint channel estimation and symbol detection (JCESD) module addresses the nonlinear coupling of the activity state, channel coefficient, and transmit symbols of each device, where an MP algorithm is derived in a symbol-by-symbol fashion for JCESD; and the 3D sparsity exploitation (TSE) module aided by Markov random field aims to exploit the 3D block sparsity of channel in the delay-Doppler-angle domain. The soft information is exchanged among the three modules by carefully message scheduling. Furthermore, the expectation-maximization (EM) algorithm is embedded to accommodate the phase rotation caused by the fractional Doppler and to learn the hyperparameters in priors.

The convolutional neural network (CNN) detector is specifically designed to exploit the statistical information provided by the proposed MP-based algorithm, thereby enhancing symbol detection. Particularly, the statistical information for each transmitted symbols can be extracted individually from the outputs of the MP-based algorithm. This capability enables the CNN detector to efficiently estimate all the transmitted symbols in parallel and adapt to the dynamic number of active devices.

• Comprehensive experiments are conducted to evaluate the performance of the proposed schemes. The results demonstrate that the proposed transmission scheme boosts system performance significantly. Notably, in the absence of fractional Doppler, the greater the number of transmitted frames, the better the performance. On the other hand, when the fractional Doppler is present, a moderate number of frames yields the best performance. Moreover, the simulation results indicate that the proposed MP-based algorithms outperform existing methods significantly in terms of device identification, channel estimation, and symbol detection; The CNN-enhanced detector further improves the symbol detection performance of the MP-based algorithm.

![](images/16b8816102e4ecec1ec4cfe705d541092a5cfe22e283e6117a9b20483f27631f.jpg)  
Fig. 1. LEO satellite-enabled IoT network.

The rest of this paper is organized as follows. Section II introduces the transmission scheme and formulates the problem. Section III proposes the MP-based algorithm for JDICESD. Section IV design the CNN-enhanced detector. Section V evaluates the performance of the proposed schemes, followed by the conclusions in Section VI.

Notations: The superscripts $( \cdot ) ^ { * }$ and $( \cdot ) ^ { \mathrm { H } }$ denote the conjugate and conjugated-transpose operations, respectively. The boldface letters denote matrices or vectors. $\bar { \jmath } = \sqrt { - 1 }$ denotes the imaginary unit. $\mathrm { d i a g } ( \mathbf { x } )$ denotes the diagonal matrix with the elements of x on the main diagonal, and $\operatorname { v e c } _ { \mathrm { d } } ( \mathbf { X } )$ returns the main diagonal elements of a square matrix X. $\lVert \bf { X } \rVert _ { F }$ denotes the Frobenius norm of X. ⌈x⌉ denotes the smallest integer that is not less than x. ⊙ is the Hadamard product operator and ⊗ denotes Kronecker product. $( \cdot ) _ { M }$ denotes mod M, and $\langle x \rangle _ { N }$ denotes $\begin{array} { r } { \left( x + \left\lfloor \frac { N } { 2 } \right\rfloor \right) _ { N } ^ { \bullet } - \left\lfloor \frac { N } { 2 } \right\rfloor } \end{array}$ . The notation <sup>≜</sup> is used for definitions. $\delta ( \cdot )$ denotes the Dirac delta function. ${ \bf X } [ a , : ]$ denotes the a-th row of X, wihle $\mathbf { X } [ : , b ]$ denotes the b-th column of X. $X [ a , b ]$ and $x _ { a , b }$ denote the $( a , b )$ -th element of ${ \mathbf { X } } , x _ { a }$ denotes the a-th element of x.

## II. SYSTEM MODEL

We consider a LEO satellite-enabled grant-free random access system with the fixed beam as illustrated in Fig. 1, where OTFS is adopted to mitigate the doubly dispersive effect [18] inherent in TSLs. The system comprises U singleantenna terrestrial devices that communicate with a LEO satellite equipped with a uniform planar array (UPA) consisting of $N _ { a } ~ = ~ N _ { z } \times N _ { y }$ antennas and a regenerative payload for on-board baseband signal processing. During each time interval, active devices share the same time-frequency resources to transmit their signals to the satellite. Additionally, to minimize energy consumption, we assume that these terrestrial devices operate without GNSS capabilities and do not pre-compensate for delay and Doppler shifts. Following 3GPP recommendations [19], [20], the satellite initially broadcasts a common delay for all devices, and subsequently handles the differential delay and Doppler shift observed in the uplink transmission.

## A. Terrestrial-Satellite Link Model

The TSLs will experience fast variations due to the high mobility of the LEO satellite. Hence, this time variation and multipath propagation require a doubly dispersive channel model for accurate TSLs characterization. Then, the delay-Doppler-space domain channel from the u-th device to the $( n _ { z } + n _ { y } N _ { z } ) \mathbf { - t h }$ antenna at the satellite can be represented as [18]

$$
\begin{array}{r} h _ {u} ^ {n _ {z}, n _ {y}} (\tau , \nu) = \sum_ {i = 1} ^ {P} h _ {i, u} \delta (\tau - \tau_ {i, u}) \delta (\nu - \nu_ {i, u}) \\ \times e ^ {\bar {\jmath} \pi n _ {z} \Theta_ {u} ^ {z}} e ^ {\bar {\jmath} \pi n _ {y} \Theta_ {u} ^ {y}}. \end{array}\tag{1}
$$

where $u = 0 , \ldots , U - 1 , n _ { z } = 0 , \ldots , N _ { z } - 1 , n _ { y } = 0 , \ldots ,$ $N _ { y } - 1$ , and $P$ is the number of physical paths. As shown in Fig. 1, $\tau _ { i , u } = \tilde { \tau } _ { i , u } - \tau ^ { \mathrm { c } }$ represents the differential delay for the i-th path from the u-th device to the satellite, where $\tilde { \tau } _ { i , u }$ and $\tau ^ { \mathrm { c } }$ are denoted as propagation delay and common delay, respectively. The common delay corresponds to the propagation time between the satellite and the closest point on earth within the beam coverage [21]. Additionally, the notations $h _ { i , u }$ and $\nu _ { i , u }$ are the path gain and Doppler shift of the i-th path from u-th device to the satellite, respectively. The directional cosines $\Theta _ { u } ^ { z } = \cos \vartheta _ { u } ^ { z }$ and $\Theta _ { u } ^ { y } = \sin \vartheta _ { u } ^ { \mathrm { z } } \sin \vartheta _ { u } ^ { \mathrm { a } } ,$ along the z-axis and y-axis, depend on the zenith angle $\vartheta _ { u } ^ { \mathrm { z } }$ and azimuth angle $\vartheta _ { u } ^ { \mathrm { a } } .$ , respectively.

Note that previous schemes based on the OTFS [28], [29], [30], [31], [32], [33], [34] generally require the subcarrier spacing $\Delta f > 2 \nu _ { \mathrm { m a x } }$ and the symbol duration $T \ > \ \tau _ { \mathrm { m a x } }$ with $\Delta f ~ = ~ 1 / T$ , where $\tau _ { \operatorname* { m a x } } ~ = ~ \operatorname* { m a x } \{ \tau _ { i , u } \}$ and $\nu _ { \operatorname* { m a x } } =$ max $\{ | \nu _ { i , u } | \}$ . In other words, these schemes are only suitable for the underspread channel that $\tau _ { \operatorname* { m a x } } \nu _ { \operatorname* { m a x } } \ < \ 1$ , which may not be satisfied in our considered scenario. For example, as computed in [21], the differential delay and Doppler shift can be up to 698.62 $\mu \textbf { s }$ and ±41 kHz for the 3GPP Set-2, resulting in $\tau _ { \mathrm { m a x } } \nu _ { \mathrm { m a x } } \approx 2 8 . 6 4$ . As established in Proposition 1, the effective channel in this case is the 3D tensor at each antenna, which requires more observations to facilitate the channel estimation. This limitation motivates the development of our proposed transmission scheme.

## B. Transmission Scheme

The spreading-based multi-frame OTFS transmission scheme is proposed to handle the large differential delay and Doppler shift. In this scheme, each device is assigned an unique spreading code and its transmitted data symbols are spread into Q consecutive frames during once transmission, where these frames are experienced OTFS modulation and demodulation independently, and are collected for further joint processing at the receiver. Specifically, in the q-th OTFS frame, $q ~ = ~ 0 , \ldots , Q \ - \ 1$ , the u-th device is assigned a spreading code $C _ { u , q } [ k , l ] , \ k \ = \ \lceil - N / 2 \rceil , \ldots , \lceil N / 2 \rceil - 1 .$ $l ~ = ~ 0 , \ldots , M - 1 .$ , where M and N are the number of subcarriers and OFDM symbols within one OTFS frame, respectively. Then, the transmitted signal in the delay-Doppler domain is given by $X _ { u , q } ^ { \mathrm { D D } } [ k , l ] = \check { C } _ { u , q } [ k , l ] t _ { u } ^ { \mathrm { d } } [ l ]$ , where $t _ { u } ^ { \mathrm { d } } [ l ]$ represents the data symbol selected from a predefined alphabet $\mathcal { A } = \{ a _ { 1 } , \ldots , a _ { | \mathcal { A } | } \}$ with cardinality |A|. Through the inverse symplectic finite Fourier transform (ISFFT) [31], $X _ { u , q } ^ { \mathrm { D D } } [ k , l ]$ is mapped to $X _ { u , q } ^ { \mathrm { T F } } [ n , m ]$ in the time-frequency domain given by

$$
X _ {u, q} ^ {\mathrm{TF}} [ n, m ] = \frac {1}{\sqrt {M N}} \sum_ {k = \lceil - N / 2 \rceil} ^ {\lceil N / 2 \rceil - 1} \sum_ {l = 0} ^ {M - 1} X _ {u, q} ^ {\mathrm{DD}} [ k, l ] e ^ {- \bar {\jmath} 2 \pi \left(\frac {m l}{M} - \frac {n k}{N}\right)},\tag{2}
$$

where $k = \lceil - N / 2 \rceil , \ldots , \lceil N / 2 \rceil - 1 , l = 0 , \ldots , M - 1$ . Next, the OFDM modulator converts $X _ { u , q } ^ { \mathrm { T F } } [ n , m ]$ to a continuous signal $s _ { u } ( t )$ using a transmit waveform $g _ { \mathrm { t x } } ( t )$ as

$$
\begin{array}{l} s _ {u} (t) = \sum_ {q = 0} ^ {Q - 1} \sum_ {m = 0} ^ {M - 1} \sum_ {n = 0} ^ {N - 1} X _ {u, q} ^ {\mathrm{TF}} [ n, m ] e ^ {\bar {\jmath} 2 \pi m \Delta f (t - T _ {\mathrm{cp}} - (n + q N) T _ {\mathrm{sym}})} \\ \times g _ {\mathrm{tx}} (t - (n + q N) T _ {\mathrm{sym}}), \end{array} \tag {3}
$$

where $T _ { \mathrm { c p } }$ is the time duration of the cyclic prefix (CP), and $T _ { \mathrm { s y m } } ~ { = } ~ \mathsf { \tilde { T } } + T _ { \mathrm { c p } }$ is the time duration of a OFDM symbol with CP. Note that the CP is added in this step.

Then, the signal $s _ { u } ( t )$ is transmitted over the TSL defined in (1), and the received signal at the $( n _ { z } + N _ { z } n _ { y } )$ -th antenna is given by

$$
r _ {u} ^ {n _ {z}, n _ {y}} (t) = \iint h _ {u} ^ {n _ {z}, n _ {y}} (\tau , \nu) s _ {u} (t - \tau) e ^ {j 2 \pi \nu (t - \tau)} d \tau d \nu ,\tag{4}
$$

where the noise is omitted to simplify notation. The received symbol $Y _ { n _ { z } , n _ { y } , u } ^ { \mathrm { T F S , q } } [ n , m ]$ in the time-frequency-space domain are sampled from the cross-ambiguity function $\bar { A } _ { g _ { \mathrm { r x } } , r } ^ { n _ { z } , n _ { y } , u } ( t , f )$ as

$$
Y _ {n _ {z}, n _ {y}, u} ^ {\mathrm{TFS,q}} [ n, m ] = \left. A _ {g _ {\mathrm{rx}}, r} ^ {n _ {z}, n _ {y}, u} (t, f) \right| _ {t = (n + q N) T _ {\mathrm{sym}}, f = m \Delta f},\tag{5}
$$

where $g _ { \mathrm { r x } } ( t )$ is denoted as the received waveform and $\begin{array} { r l } & { A _ { g _ { \mathrm { r x } } , r } ^ { n _ { z } , n _ { y } , \ddot { u } } ( t , f ) = \int g _ { \mathrm { r x } } ^ { * } \left( t ^ { \prime } - t \right) r _ { u } ^ { n _ { z } , n _ { y } } \left( t ^ { \prime } \right) e ^ { - \bar { \jmath } 2 \pi f \left( t ^ { \prime } - T _ { \mathrm { c p } } - t \right) } d t ^ { \prime } . } \end{array}$ Finally, the symplectic finite Fourier transform (SFFT) [31] maps the symbols into the delay-Doppler-space domain as

$$
Y _ {n _ {z}, n _ {y}, u} ^ {\mathrm{DDS,q}} [ k, l ] = \frac {1}{\sqrt {M N}} \sum_ {n = 0} ^ {N - 1} \sum_ {m = 0} ^ {M - 1} Y _ {n _ {z}, n _ {y}, u} ^ {\mathrm{TFS,q}} [ n, m ] e ^ {\mathcal {I} 2 \pi \left(\frac {m l}{M} - \frac {n k}{N}\right)}.\tag{6}
$$

We denote the delay and Doppler taps for the i-th path of the u-th device as follows

$$
\tau_ {i, u} = \frac {l _ {i , u} + b _ {i , u} M}{M \Delta f}, \nu_ {i, u} = \frac {k _ {i , u} + \tilde {k} _ {i , u} + d _ {i , u} N}{N T _ {\mathrm{sym}}},\tag{7}
$$

where $l _ { i , u } ~ = ~ 0 , \ldots , M - 1$ and $k _ { i , u } ~ = ~ \lceil - N / 2 \rceil , \ldots , \lceil$ $N / 2 ] \textrm { - } 1$ represent the indexes of the delay and Doppler tap, respectively. $b _ { i , u }$ and $d _ { i , u }$ are the integers accounting for the parts beyond $T$ and $\Delta f _ { : }$ , respectively. $\tilde { k } _ { i , u } \in \left( - \frac { 1 } { 2 } , \frac { 1 } { 2 } \right]$ is the fractional Doppler shift. In addition, we denote the delay tap index set as $\mathcal { L } _ { u } = [ l _ { 1 , u } , \ldots , l _ { P , u } ]$ . The fractional delay is not considered here since the resolution of the sampling time is sufficient to approximate the path delays to the nearest sampling points in typical wide-band systems [34]. Based on $( 1 ) ‐ ( 7 )$ , we can derive the input-output relationship of the system, as given in the following proposition.

Proposition 1: Given $T _ { \mathrm { c p } } \geq \tau _ { \mathrm { m a x } }$ and rectangular waveform $g _ { \mathrm { t x } } ( t )$ and $g _ { \mathrm { r x } } ( t )$ , the input-output relationship in the delay-Doppler-space domain of this spreading-based multi-frame OTFS transmission scheme is represented as

$$
\begin{array}{l} Y _ {n _ {z}, n _ {y}, u} ^ {\mathrm{DDS}, q} [ k, l ] = \sum_ {l ^ {\prime} = 0} ^ {M - 1} \sum_ {k ^ {\prime} = \lceil - N / 2 \rceil} ^ {\lceil N / 2 \rceil - 1} H _ {n _ {z}, n _ {y}, u} ^ {\mathrm{DDS}} \left[ k ^ {\prime}, l ^ {\prime}, l \right] t _ {u} ^ {\mathrm{d}} \left[ (l - l ^ {\prime}) _ {M} \right] \\ \times \phi_ {u, q} [ l ^ {\prime} ] C _ {u, q} \left[ \langle k - k ^ {\prime} \rangle_ {N}, (l - l ^ {\prime}) _ {M} \right], \end{array} \tag {8}
$$

where

$$
\begin{array}{l} H _ {n _ {z}, n _ {y}, u} ^ {\mathrm{DDS}} [ k ^ {\prime}, l ^ {\prime}, l ] \\ = \frac {1}{\sqrt {N}} \sum_ {i = 1} ^ {P} h _ {i, u} e ^ {\bar {\jmath} 2 \pi \nu_ {i, u} l T _ {s}} e ^ {\bar {\jmath} \pi n _ {z} \Theta_ {u} ^ {z}} e ^ {\bar {\jmath} \pi n _ {y} \Theta_ {u} ^ {y}} \\ \times \Pi_ {N} (k ^ {\prime} - N T _ {\mathrm{sym}} \nu_ {i, u}) \delta (l ^ {\prime} T _ {\mathrm{s}} - (\tau_ {i, u}) _ {T}), \end{array}\tag{9}
$$

$$
\phi_ {u, q} [ l ^ {\prime} ] = \left\{ \begin{array}{l l} e ^ {\overline {{\jmath}} 2 \pi \tilde {k} _ {i, u} q}, & l ^ {\prime} \in \mathcal {L} _ {u}, l ^ {\prime} = l _ {i, u} \\ 0, & l ^ {\prime} \notin \mathcal {L} _ {u}, \end{array} \right.\tag{10}
$$

$\begin{array} { r } { \Pi _ { N } ( x ) \triangleq \frac { 1 } { \sqrt { N } } \sum _ { i = 0 } ^ { N - 1 } e ^ { - \bar { \jmath } 2 \pi \frac { x } { N } i } , T _ { \mathrm { s } } = \frac { 1 } { M \Delta f } } \end{array}$ is the sampling interval, and $\ddot { l } _ { i , u }$ is selected from $\mathcal { L } _ { u } .$

Proof : Please see Appendix A.

Note that the relationship (8) aligns with those in [30] and [34] when adopting a single-frame OTFS transmission with replacing $C _ { u , q } [ k , l ] t _ { u } ^ { \mathrm { d } } [ l ]$ for $X _ { u , q } ^ { \mathrm { D D } } [ k , l ]$ , provided $\Delta f >$ $2 \nu _ { \mathrm { m a x } }$ and $T \ > \ \tau _ { \mathrm { m a x } }$ . It is observed in (9) that the effective channel $H _ { n _ { z } , n _ { y } , u } ^ { \mathrm { D D S } } \left[ k ^ { \prime } , l ^ { \prime } , l \right]$ from the u-th device to the $\left( n _ { z } + n _ { y } N _ { z } \right)$ -th antenna is represented as a 3D tensor related to l, which is the received symbol position along the delay dimension. However, the condition $\tau _ { \operatorname* { m a x } } \nu _ { \operatorname* { m a x } } > 1$ precludes simplifications via methods similar to those in [33] and [34], which poses the significant challenges to the conventional pilot-based single OTFS frame transmission scheme [28], [29], [30], [31], [32], [33], [34], particularly in achieving accurate channel estimation and symbol detection. Fortunately, $H _ { n _ { z } , n _ { y } , u } ^ { \mathrm { D D S } } \left[ k ^ { \prime } , l ^ { \prime } , l \right]$ remains approximately constant over Q consecutive frames, benefited by the quasi-static property of (1) in the delay-Doppler domain. This characteristic allows the proposed scheme to gather more observations, thereby facilitating the joint design of channel estimation and symbol detection. In practice, the quasi-static property may be disrupted when the number of transmitted frames becomes large. For instance, based on the simulation parameters in Sec. V, the Doppler resolution is approximately 195 Hz and the delay resolution is around 2.1 µ s. Given an initial elevation angle $5 0 ^ { \mathrm { o } }$ and $Q = 8$ frames, the absolute variations of the Doppler shift and delay can be computed as $\Delta \nu \approx 1 1 . 7$ Hz and $\Delta \tau \approx 0 . 6 ~ \mu \mathrm { ~ s ~ } ,$ which are less than the one-tenth and one-third of the Doppler and delay resolutions, respectively. This indicates that the channel in the delay-Doppler domain remains approximately quasi-static during the transmission of $Q = 8$ frames. When $Q$ increases to 25, we find that ∆ν ≈ 36.5 Hz and $\Delta \tau \approx$ $1 . 9 ~ \mu \mathrm { ~ s . ~ }$ In this case, $\Delta \nu$ is still less than the one-fifth of the Doppler resolution, while $\Delta \tau$ is below but approaches the delay resolution, indicating that the quasi-static nature of the channel may start to degrade. Therefore, in practical communications, smaller $Q$ values are preferred to maintain the quasi-static property of the channel. Furthermore, the phase rotation $\phi _ { u , q } [ l ^ { \prime } ]$ caused by fractional Doppler accumulates across multiple frames and will be addressed carefully in our algorithm design.

To exploit the sparsity in the angular domain, the two-dimensional discrete Fourier transform is applied along the space dimension to obtain the input-output relationship in the delay-Doppler-angle domain as

$$
\begin{array}{l} Y _ {a _ {z}, a _ {y}, u} ^ {\mathrm{DDA}, q} [ k, l ] \\ = \frac {1}{\sqrt {N _ {z} N _ {y}}} \sum_ {n _ {z} = 0} ^ {N _ {z} - 1} \sum_ {n _ {y} = 0} ^ {N _ {y} - 1} Y _ {n _ {z}, n _ {y}, u} ^ {\mathrm{DDS}, q} [ k, l ] e ^ {- \bar {\jmath} 2 \pi (\frac {a _ {z} n _ {z}}{N _ {z}} + \frac {a _ {y} n _ {y}}{N _ {y}})} \\ = \sum_ {l ^ {\prime} = 0} ^ {M - 1} \sum_ {k ^ {\prime} = \lceil - N / 2 \rceil} ^ {\lceil N / 2 \rceil - 1} H _ {a _ {z}, a _ {y}, u} ^ {\mathrm{DDA}} \left[ k ^ {\prime}, l ^ {\prime}, l \right] t _ {u} ^ {\mathrm{d}} \left[ (l - l ^ {\prime}) _ {M} \right] \\ \times \phi_ {u, q} [ l ^ {\prime} ] C _ {u, q} \left[ \langle k - k ^ {\prime} \rangle_ {N}, (l - l ^ {\prime}) _ {M} \right], \end{array}\tag{11}
$$

where $H _ { a _ { z } , a _ { y } , u } ^ { \mathrm { D D A } } [ k ^ { \prime } , l ^ { \prime } , l ]$ represents the effective channel in the delay-Doppler-angle domain given by

$$
\begin{array}{l} H _ {a _ {z}, a _ {y}, u} ^ {\mathrm{DDA}} [ k ^ {\prime}, l ^ {\prime}, l ] \\ = \frac {1}{\sqrt {N}} \sum_ {i = 1} ^ {P} h _ {i, u} e ^ {\bar {\jmath} 2 \pi \nu_ {i, u} l T _ {s}} \delta (l ^ {\prime} T _ {\mathrm{s}} - (\tau_ {i, u}) _ {T}) \\ \quad \times \Pi_ {N} (k ^ {\prime} - N T _ {\mathrm{sym}} \nu_ {i, u}) \\ \quad \times \Pi_ {N _ {z}} (a _ {z} - N _ {z} \Theta_ {u} ^ {z} / 2) \Pi_ {N _ {y}} (a _ {y} - N _ {y} \Theta_ {u} ^ {y} / 2), \end{array}\tag{12}
$$

where $a _ { y } ~ = ~ 0 , \ldots , N _ { y } - 1$ and $a _ { z } ~ = ~ 0 , \ldots , N _ { z } - 1$ are indexes along the angular domain. Therefore, we can find in (12) that $\mathsf { \bar { \Pi } } _ { H _ { a _ { z } , a _ { u } , u } ^ { \mathrm { D D A } } } ^ { \mathrm { U D A } } \left[ k ^ { \prime } , l ^ { \prime } , l \right]$ has dominant elements only if $k ^ { \prime } \approx N T _ { \mathrm { s y m } } \nu _ { i , u } - \dot { b } _ { i , u } N , l ^ { \prime } \approx ( \tau _ { i , u } ) _ { T } M \Delta f , a _ { y } \approx N _ { y } \Theta _ { u } ^ { y } / 2$ and $a _ { z } \approx N _ { z } \Theta _ { u } ^ { z } / 2$ , which indicates the channel sparsity in the delay-Doppler-angle domain.

## C. Problem Formulation

According to the superposition principle, the q-th received frame in the delay-Doppler-angle domain is given by

$$
Y _ {a _ {z}, a _ {y}, q} ^ {\mathrm{DDA}} [ k, l ] = \sum_ {u = 0} ^ {U - 1} \lambda_ {u} Y _ {a _ {z}, a _ {y}, u} ^ {\mathrm{DDA}, q} [ k, l ] + Z _ {a _ {z}, a _ {y}, q} ^ {\mathrm{DDA}} [ k, l ],\tag{13}
$$

where $\lambda _ { u } \in \{ 0 , 1 \}$ is the activity indicator of the u-th device and $Z _ { a _ { z } , a _ { u } , q } ^ { \mathrm { D D A } } [ \dot { k } , l ] \sim \mathcal { C N } ( 0 , \sigma ^ { 2 } )$ is the noise. To facilitate the following analysis, we rewrite (13) into the matrix form for each q and l as

$$
\mathbf {Y} _ {q} ^ {l} = \mathbf {C} _ {q} ^ {l} (\boldsymbol {\Phi} _ {q} \otimes \mathbf {I} _ {N}) (\mathbf {T} ^ {l} \otimes \mathbf {I} _ {N}) (\boldsymbol {\Lambda} \otimes \mathbf {I} _ {M N}) \tilde {\mathbf {H}} ^ {l} + \mathbf {Z} _ {q} ^ {l},\tag{14}
$$

where ${ \bf Y } _ { a } ^ { l }$ and $\mathbf { Z } _ { q } ^ { l }$ are with the $( k , a _ { z } \ + \ N _ { z } a _ { y } )$ -th element $Y _ { a _ { z } , a _ { u } , q } ^ { \mathrm { D A } } [ k , l ]$ and $Z _ { a _ { z } , a _ { u } , q } ^ { \mathrm { D D A } } [ k , l ]$ , respectively. ${ \bf C } _ { q } ^ { l } { \mathrm {  ~ \sigma ~ } } = { \mathrm {  ~ \sigma ~ } }$ $[ \mathbf { C } _ { 0 , q } ^ { l } , \dots , \overset { \partial ^ { l } } { \mathbf { C } _ { U - 1 , q } ^ { l } } ]$ , where $\tilde { \mathbf { C } } _ { u , q } ^ { l } \in \mathbb { C } ^ { N \times M N }$ is the spreading code matrix of the u-th device at the delay dimension $l ; \mathbf { C } _ { u , q } ^ { l }$ is a block circulant matrix due to the 2D circular convolution in (11), and its sub-matrix is the circulant matrix defined by $[ C _ { u , q } [ 0 , ( l - l ^ { \prime } ) _ { M } ] , C _ { u , q } [ 1 , ( l - l ^ { \prime } ) _ { M } ] , \dots , C _ { u , q } [ - 1 , ( l - l ^ { \prime } ) _ { M } ] ]$ $\Phi _ { q } = \mathrm { d i a g } \{ \phi _ { q } \}$ , where $\dot { \phi } _ { q } ~ \in \mathbb { C } ^ { \dot { U } M }$ with the $( u M + l ^ { \prime } ) .$ th element $\phi _ { u , q } [ l ^ { \prime } ]$ , and ${ \bf I } _ { N } \doteq \mathbb { R } ^ { N \times N }$ is the identity matrix.

$\mathbf { T } ^ { l } = \mathrm { d i a g } ( [ \mathbf { t } _ { 0 } ^ { l } , \dots , \mathbf { t } _ { U - 1 } ^ { l } ] )$ , where $\mathbf { t } _ { u } ^ { l } = [ t _ { u } ^ { \mathrm { d } } [ ( l ) _ { M } ] , \dots , t _ { u } ^ { \mathrm { d } } [ ( l -$ $M + 1 ) _ { M } ] ] . \ \Lambda \ = \ \mathrm { d i a g } ( \lambda )$ , where $\lambda ~ = ~ \left[ \lambda _ { 0 } , \cdot \cdot \cdot , \lambda _ { U - 1 } \right]$ $\tilde { \mathbf { H } } ^ { l } \in \tilde { \mathrm { C } } ^ { \tilde { U } \tilde { M } N \times N _ { a } }$ is with the $( u M N + l ^ { \prime } N + k ^ { \prime } , a _ { z } + N _ { z } a _ { y } ) \ –$ th element $H _ { a _ { z } , a _ { y } , u } ^ { \mathrm { D D A } } \left[ k ^ { \prime } , l ^ { \prime } , l \right]$ . Next, we collect the $Q$ received frames into a single matrix as

$$
\mathbf {Y} ^ {l} = \mathbf {C} ^ {\phi , l} (\mathbf {T} ^ {l} \otimes \mathbf {I} _ {N}) \mathbf {H} ^ {l} + \mathbf {Z} ^ {l},\tag{15}
$$

where $\mathbf { Y } ^ { l } = \bigl [ ( \mathbf { Y } _ { 0 } ^ { l } ) ^ { \mathrm { T } } , \ldots , ( \mathbf { Y } _ { Q - 1 } ^ { l } ) ^ { \mathrm { T } } \bigr ] ^ { \mathrm { T } } , \mathbf { H } ^ { l } = ( \Lambda \otimes \mathbf { I } _ { M N } ) \tilde { \mathbf { H } } ^ { l }$ $\begin{array} { r l r } { { \bf C } ^ { \phi , l } } & { = } & { \left[ ( { \bf C } _ { 0 } ^ { l } ( \Phi _ { 0 } \otimes { \bf I } _ { N } ) ) ^ { \mathrm { T } } , \ldots , ( { \bf C } _ { Q - 1 } ^ { l } ( \Phi _ { Q - 1 } \otimes { \bf I } _ { N } ) ) ^ { \mathrm { T } } \right] ^ { \mathrm { T } } } \end{array}$ Compared to the single OTFS frame transmission scheme, $\mathbf { C } ^ { \phi , l }$ with undersampling ratio $\frac { Q } { U M }$ allows for more observations to enhance the algorithm performance. We aim to estimate (H, t) through the maximum a posterior probability (MAP) principle given as

$$
(\hat {\mathbf {H}}, \hat {\mathbf {t}}) = \arg \max _ {(\mathbf {H}, \mathbf {t})} p (\mathbf {H}, \mathbf {t} \mid \mathbf {Y}),\tag{16}
$$

where $\mathbf { Y } = [ \mathbf { Y } ^ { 0 } , \ldots , \mathbf { Y } ^ { M - 1 } ] , \mathbf { H } = [ \mathbf { H } ^ { 0 } , \ldots , \mathbf { H } ^ { M - 1 } ]$ $\textrm { \textbf { t } } =$ $[ \mathbf { t } _ { 0 } , \dots , \mathbf { t } _ { U - 1 } ]$ , and $\mathbf { t } _ { u } = [ t _ { u } ^ { \mathrm { d } } [ 0 ] , \dots , t _ { u } ^ { \mathrm { d } } [ M - 1 ] ]$

Problem (16) is generally non-convex and difficult to solve. MP algorithms could provide possible solutions. However, the sensing matrix $\mathbf { C } ^ { \phi , \bar { l } }$ is underdetermined due to the phase rotation caused by the fractional Doppler, and the variables to be estimated in (16) are all coupled together to form a bilinear function. Hence, the exact MP based on the sum-product rule is difficult to implement and the existing low complexity AMP-type algorithms cannot be applied directly. To address this issue, we are developing an iterative algorithm with a carefully designed receiver structure and sophisticated message updates. Additionally, the phase ambiguity problem [16] inevitably arise in (16) since both channel and data symbols are unknown in the receiver. Common methods for combating this problem include differential coding or asymmetric constellation [35]. In this work, we assume that the asymmetric constellation is adopted by ground devices. The coding-related technique is worth investigating in the future work.

## III. JDICESD ALGORITHM

In this section, we resort to Bayesian method for designing JDICESD algorithm, where the receiver structure is divided into three modules and the soft information is exchanged iteratively among them by careful scheduling. In addition, EM algorithm is embedded to adjust the phase rotation caused by fractional Doppler and to learn hyperparameters in priors.

## A. Factor Graph Representation

Firstly, H<sup>l</sup> is partitioned as sub-matrices ${ \bf { H } } ^ { l , u } = { \bf { H } } ^ { l } [ u M N$ $( u + 1 ) \mathbf { \dot { \cal M } } N - \bar { 1 } , : ] \in \mathbb { C } ^ { M N \times N _ { a } }$ corresponding to the channel of the u-th device. Those sub-matrices are further split as $\mathbf { H } ^ { l , u , l ^ { \prime } } \ = \ \mathbf { H } ^ { l , u } [ l ^ { \prime } N \ : \ ( l ^ { \prime } + 1 ) N - 1 , : ] \ \in \ \mathbb { C } ^ { N \times N a } , \ l ^ { \prime } \ =$ $0 , \ldots , M - 1$ , which is the channel of the l<sup>′</sup>-th grid in the delay dimension of the u-th device. We denote the (i, j)-th element of $\mathbf { H } ^ { l , u , l ^ { \prime } }$ as $h _ { i , j } ^ { l , u , l ^ { \prime } } , i = 0 , \cdots , N - 1 , j = 0 , \cdots$ $N _ { a } \mathrm { ~ - ~ } 1$ . Then, K-components Bernoulli-Gaussian-mixture (BGM) distribution is assigned for modeling $h _ { i , j } ^ { l , u , l ^ { \prime } }$ , which is a general and accurate distribution for the practical scenarios with the antenna array [36], i.e,

$$
\begin{array}{r l} & p (h _ {i, j} ^ {l, u, l ^ {\prime}} \mid s _ {i, j} ^ {l, u, l ^ {\prime}}) \\ & \quad = \delta (s _ {i, j} ^ {l, u, l ^ {\prime}} + 1) \delta (h _ {i, j} ^ {l, u, l ^ {\prime}}) \\ & \qquad + \delta (s _ {i, j} ^ {l, u, l ^ {\prime}} - 1) \sum_ {k = 1} ^ {K} \omega_ {k} ^ {u} \mathcal {C N} (h _ {i, j} ^ {l, u, l ^ {\prime}} \mid \mu_ {k} ^ {u}, \eta_ {k} ^ {u}), \end{array}\tag{17}
$$

where K and $\left( \omega _ { k } ^ { u } , \mu _ { k } ^ { u } , \eta _ { k } ^ { u } \right)$ are the number of components and parameters of BGM, respectively, and $s _ { i , j } ^ { l , u , l ^ { \prime } } \in \bar { \{ + 1 , - 1 \} }$ is the support of $h _ { i , j } ^ { l , u , l ^ { \prime } }$ . According to (12), the matrices $\{ \mathbf { H } ^ { l , u , l ^ { \prime } } \}$ share the common support for each l, and hence we can let $s _ { i , j } ^ { u , l ^ { \prime } } = s _ { i , j } ^ { l , u , l ^ { \prime } }$ . In addition, the channel sparsity in the delay-Doppler-angle domain turns into the 2D block sparsity in the matrix $\mathbf { \bar { H } } ^ { l , u , l ^ { \prime } }$ . Then, we adopt the Markov random field (MRF) prior to describe the sparsity of $\mathbf { H } ^ { l , u , l ^ { \prime } }$ , and the support can be characterized by the classic Ising model as

$$
p (\mathbf {S} ^ {u, l ^ {\prime}})
$$

$$
\begin{array}{l} \propto \exp \left(\sum_ {i = 0} ^ {N - 1} \sum_ {j = 0} ^ {N _ {a} - 1} \left(\frac {1}{2} \sum_ {s _ {i ^ {\prime}, j ^ {\prime}} ^ {u, l ^ {\prime}} \in \mathcal {D} _ {i, j} ^ {u, l ^ {\prime}}} \beta s _ {i ^ {\prime}, j ^ {\prime}} ^ {u, l ^ {\prime}} - \alpha\right) s _ {i, j} ^ {u, l ^ {\prime}}\right) \\ = \left[ \prod_ {i, j} \prod_ {s _ {i ^ {\prime}, j ^ {\prime}} \in \mathcal {D} _ {i, j}} \psi (s _ {i, j} ^ {u, l ^ {\prime}}, s _ {i ^ {\prime}, j ^ {\prime}} ^ {u, l ^ {\prime}}) \right] ^ {\frac {1}{2}} \prod_ {i, j} \gamma (s _ {i, j} ^ {u, l ^ {\prime}}), \end{array}\tag{18}
$$

where $\begin{array} { r l r } { \psi ( s _ { i , j } ^ { u , l ^ { \prime } } , s _ { i ^ { \prime } , j ^ { \prime } } ^ { u , l ^ { \prime } } ) } & { { } = } & { \exp ( \beta s _ { i , j } ^ { u , l ^ { \prime } } s _ { i ^ { \prime } , j ^ { \prime } } ^ { u , l ^ { \prime } } ) , \gamma ( s _ { i , j } ^ { u , l ^ { \prime } } ) = } \end{array}$ exp $\big ( - \alpha s _ { i , j } ^ { u , l ^ { \prime } } \big ) , \mathbf { S } ^ { u , l ^ { \prime } }$ is a support matrix with $( i , j ) \ – \mathrm { t h }$ element $s _ { i , j } ^ { u , l ^ { \prime } } , \mathcal { D } _ { i , j } ^ { u , \bar { l } ^ { \prime } } = \{ s _ { i - 1 , j } ^ { u , l ^ { \prime } } , s _ { i + 1 , j } ^ { u , l ^ { \prime } } , s _ { i , j - 1 } ^ { u , l ^ { \prime } } , s _ { i , j + 1 } ^ { u , l ^ { \prime } } \}$ is the set containing the neighbors of $s _ { i , j } ^ { u , l ^ { \prime } }$ , and α and $\beta$ are the parameters of MRF prior; a larger β implies a larger size of each block of nonzeros, and a larger α encourages a sparser $\mathbf { H } ^ { l , u , l ^ { \prime } }$ To facilitate the algorithm design, we introduce the auxiliary variables

$$
\mathbf {W} ^ {l} = (\mathbf {T} ^ {l} \otimes \mathbf {I} _ {N}) \mathbf {H} ^ {l}, \quad \mathbf {R} ^ {l} = \mathbf {C} ^ {\phi , l} \mathbf {W} ^ {l}.\tag{19}
$$

The similar splitting method can be adopted to get $\mathbf { W } ^ { l , u }$ $\mathbf { W } ^ { l , u , l ^ { \prime } }$ , and $\mathbf { \bar { \rho } } _ { w _ { i , i } ^ { l , u , l ^ { \prime } } } ^ { l , u , l ^ { \prime } }$ . We define $\textbf { W } = \mathbf { \bar { \Psi } } [ \mathbf { W } ^ { 0 } , \dots , \mathbf { W } ^ { M - 1 } ]$ and $\textbf { S } = \ | \mathbf { S } ^ { 0 , 0 } , \ldots , \mathbf { S } ^ { U - 1 , M - 1 } |$ . Then, the joint posterior distribution is given by

$$
\begin{array}{l} p (\mathbf {W}, \mathbf {H}, \mathbf {t}, \mathbf {S} \mid \mathbf {Y}) \\ \propto \prod_ {l} p (\mathbf {Y} ^ {l} \mid \mathbf {W} ^ {l}) p (\mathbf {W} ^ {l} \mid \mathbf {H} ^ {l}, \mathbf {t}) p (\mathbf {t}) p (\mathbf {H} ^ {l} \mid \mathbf {S}) p (\mathbf {S}) \\ \propto \prod_ {l} \{\prod_ {o, j} p (y _ {o, j} ^ {l} | r _ {o, j} ^ {l}) \prod_ {u, l ^ {\prime}, i, j} [ p (w _ {i, j} ^ {l, u, l ^ {\prime}} | h _ {i, j} ^ {l, u, l ^ {\prime}}, t _ {(l - l ^ {\prime}) _ {M + u M}})) \\ \times p (h _ {i, j} ^ {l, u, l ^ {\prime}} \mid s _ {i, j} ^ {u, l ^ {\prime}}) ] \} \prod_ {u, l} p (t _ {l + u M})) \prod_ {u, l ^ {\prime}} p (\mathbf {S} ^ {u, l ^ {\prime}}), \end{array} \tag {20}
$$

where $p ( w _ { i , j } ^ { l , u , l ^ { \prime } } | h _ { i , j } ^ { l , u , l ^ { \prime } } , t _ { ( l - l ^ { \prime } ) _ { M } + u M } ) \qquad = \qquad \delta ( w _ { i , j } ^ { l , u , l ^ { \prime } } \quad - \qquad $ $h _ { i , j } ^ { l , u , l ^ { \prime } } t _ { ( l - l ^ { \prime } ) _ { M } + u M } )$ according to the equality constraint in (19) and $\begin{array} { r l r } { p ( y _ { o , j } ^ { l } | r _ { o , j } ^ { l } ) } & { { } = } & { \mathcal { C N } ( y _ { o , j } ^ { l } | r _ { o , j } ^ { l } , \sigma ^ { 2 } ) } \end{array}$ due to the Gaussian noise. In addition, we assign the uniform distribution for the transmitted data symbols, i.e., $\begin{array} { r } { p ( t _ { l + u M } ) = \frac { 1 } { | A | } \sum _ { m = 1 } ^ { | A | } \delta ( t _ { l + u M } - a _ { m } ) } \end{array}$

![](images/80f6d7c2f1e64e778ef6e3320313828d2df6f64864c8e720b001fa88fa9ee42d.jpg)  
Fig. 2. Factor graph representation.

The factor graph representation of (20) is shown in $\mathrm { F i g . ~ } 2 .$ where the factor nodes $\mathbf { e } ^ { l }$ with element $e _ { i , j } ^ { l , u , l ^ { \prime } } , \mathbf { g } ^ { l }$ with element $g _ { i , j } ^ { l , u , l ^ { \prime } }$ , and $\mathbf { f } ^ { l }$ with element $f _ { o , j } ^ { l }$ correspond to the distributions $p ( h _ { i , j } ^ { l , u , l ^ { \prime } } \mid s _ { i , j } ^ { l , u , l ^ { \prime } } ) , p ( w _ { i , j } ^ { l , u , l ^ { \prime } } | h _ { i , j } ^ { l , u , l ^ { \prime } } , t _ { ( l - l ^ { \prime } ) _ { M } + u M } )$ , and $p ( y _ { o , j } ^ { l } | r _ { o , j } ^ { l } )$ , respectively. As shown in Fig. 2, the receiver structure is divided into three modules, with the communication flow illustrated in Fig. 3. Firstly, the soft message $\Delta _ { w _ { i , j } ^ { l , u , l ^ { \prime } } } ^ { g _ { i , j } ^ { l , u , l ^ { \prime } } }$ from the JCESD module is initialized and serves as the prior for $\mathbf { W } ^ { l }$ in the DDAI module. The DDAI module, accounting for the factor $\mathbf { f } ^ { l } ,$ processes the received signal Y along with this soft message. It utilizes the GAMP algorithm to eliminate the inter-user interference in the delay-Doppler domain. This process yields the soft message $\Delta _ { g _ { i , j } ^ { l , u , l ^ { \prime } } } ^ { w _ { i , j } ^ { l , u , l ^ { \prime } } }$ , which is returned to the JCESD module as the likelihood for $\mathbf { W } ^ { l }$ Next, the JCESD module handles the non-linear factor $\mathbf { g } _ { , i } ^ { l }$ It takes $\Delta _ { g _ { i , j } ^ { l , u , l ^ { \prime } } } ^ { w _ { i , j } ^ { l , u , l ^ { \prime } } }$ as input and produces the soft message $\Delta _ { e _ { i , i } ^ { l , u , l ^ { \prime } } } ^ { h _ { i , j } ^ { \iota , u , \iota } }$ as the likelihood for $\mathbf { H } ^ { l }$ . Leveraging the MRF modeling $p ( \mathbf { S } )$ the TSE module combines $\Delta _ { e _ { i , u , l ^ { \prime } } ^ { l , u , l ^ { \prime } } } ^ { h _ { i , j } ^ { l , u , l ^ { \prime } } }$ with the factor $\mathbf { e } ^ { l }$ to exploit the 3D sparsity in H. The refined prior $\Delta _ { h _ { i . . i } ^ { l , u , l ^ { \prime } } } ^ { e _ { i , j } ^ { l , u , l ^ { \prime } } }$ for $\mathbf { H } ^ { l }$ is then fed back to the JCESD module, which updates and provides the soft message $\Delta _ { w _ { i , i } ^ { l , u , l ^ { \prime } } } ^ { g _ { i , j } ^ { l , u , l ^ { \prime } } }$ for the DDAI module. Subsequently, the DDAI module derives the estimated posterior distribution $\Delta _ { w _ { i , i } ^ { l , u , l ^ { \prime } } }$ for W by combining $\Delta _ { w _ { i , j } ^ { l , u , l ^ { \prime } } } ^ { g _ { i , j } ^ { l , u , l ^ { \prime } } }$ and $\Delta _ { g _ { i , j } ^ { l , u , l ^ { \prime } } } ^ { w _ { i , j } ^ { l , u , l ^ { \prime } } }$ . These soft messages are iteratively exchanged among the three modules until convergence is achieved. Ultimately, the JCESD module integrates the soft messages $\Delta _ { g _ { i , j } ^ { l , u , l ^ { \prime } } } ^ { w _ { i , j } ^ { l , u , l ^ { \prime } } } , \ \overline { { \Delta } } _ { e _ { i , j } ^ { l , u , l ^ { \prime } } } ^ { h _ { i , j } ^ { l , u , l ^ { \prime } } }$ , and $\Delta _ { h _ { i , j } ^ { l , u , l ^ { \prime } } } ^ { e _ { i , j } ^ { l , u , l ^ { \prime } } }$ to obtain the estimated posterior distributions $\Delta _ { h _ { i , i } ^ { l , u , l ^ { \prime } } }$ for H and $\Delta _ { t _ { ( l - l ^ { \prime } ) _ { M } + u M } }$ for transmitted symbols t. Simultaneously, the approximated MMSE estimations for H and W are obtained as the means of their respective estimated posterior distributions. Then, the active devices are identified using the

energy detector, given by

$$
\hat {\lambda} _ {u} = \mathbb {I} \left\{\sum_ {l = 0} ^ {M - 1} \| \mathbf {W} ^ {l, u} \| _ {\mathrm{F}} ^ {2} > \mathcal {T} \right\},\tag{21}
$$

where $\mathbb { I } \{ \cdot \}$ is the indicator function and $\tau$ is the empirical predefined threshold. Moreover, the transmitted symbols are detected separately using $\Delta { _ { t _ { ( l - l ^ { \prime } ) } } } _ { M ^ { + u M } }$ based on the MAP rule. In the following subsection, we will derive the soft messages within the receiver in detail.

## B. Message Scheduling

In this subsection, we assume that the phase rotation caused by fractional Doppler, the noise variance, and the parameters of BGM are known, which will be updated later. In addition, $\Delta _ { x ^ { \prime } } ^ { x }$ and $\Delta _ { x } ^ { x ^ { \prime } }$ are denoted as the message passed from node x to $x ^ { \prime }$ and $x ^ { \prime }$ to $x ,$ respectively. Now, we describe how the messages iterate among the three modules to get the final estimation. Firstly, the DDAI module aims to estimate $\mathbf { W } ^ { l }$ in the linear model, and hence the output message can be approximated by the GAMP [37], given as

$$
\Delta_ {g _ {i, j} ^ {l, u, l ^ {\prime}}} ^ {w _ {i, j} ^ {l, u, l ^ {\prime}}} = \mathcal {C N} (w _ {i, j} ^ {l, u, l ^ {\prime}} \mid \hat {r} _ {i, j} ^ {w ^ {l, u, l ^ {\prime}}}, \tau_ {i, j} ^ {w ^ {l, u, l ^ {\prime}}}),\tag{22}
$$

where the mean $\hat { r } _ { i , j } ^ { w ^ { l , u , l ^ { \prime } } }$ and the variance $\tau _ { i , j } ^ { w ^ { l , u , l ^ { \prime } } }$ are updated iteratively by GAMP (see line 9 and 10 of Algorithm 1). Next, we focus on the messages scheduling of the JCESD and the TSE module. Combined with the output of DDAI module and the message from variable node t to check node $\mathbf { g } ^ { l } .$ , the message from $\mathbf { \bar { g } } ^ { l }$ to $\mathbf { H } ^ { l }$ will be a BGM distribution, given as

$$
\begin{array}{r l} & {\Delta_ {h _ {i, j} ^ {l, u, l ^ {\prime}}} ^ {g _ {i, j} ^ {l, u, l ^ {\prime}}} \propto \int_ {\sim h _ {i, j} ^ {l, u, l ^ {\prime}}} \Delta_ {g _ {i, j} ^ {l, u, l ^ {\prime}}} ^ {t _ {(l - l ^ {\prime}) _ {M} + u M}} \Delta_ {g _ {i, j} ^ {l, u, l ^ {\prime}}} ^ {w _ {i, j} ^ {l, u, l ^ {\prime}}}} \\ & {\qquad \times \delta (w _ {i, j} ^ {l, u, l ^ {\prime}} - h _ {i, j} ^ {l, u, l ^ {\prime}} t _ {(l - l ^ {\prime}) _ {M} + u M})} \\ & {= \sum_ {m = 1} ^ {| \mathcal {A} |} \overleftarrow {p} _ {m, i, j} ^ {l, u, l ^ {\prime}} \mathcal {C N} (h _ {i, j} ^ {l, u, l ^ {\prime}} a _ {m} \mid \hat {r} _ {i, j} ^ {w ^ {l, u, l ^ {\prime}}}, \tau_ {i, j} ^ {w ^ {l, u, l ^ {\prime}}}),} \end{array}\tag{23}
$$

where $\begin{array} { r } { \Delta _ { g _ { \dot { \sigma } } ^ { l , u , l ^ { \prime } } } ^ { t _ { ( l - l ^ { \prime } ) _ { M } + u M } } = \sum _ { m = 1 } ^ { | A | } \overleftarrow { p } _ { m , i , j } ^ { l , u , l ^ { \prime } } \delta ( t _ { ( l - l ^ { \prime } ) _ { M } + u M } - a _ { m } ) } \end{array}$ is initialized as the uniform distribution over A and updated later. Combining $\Delta _ { e _ { i , j } ^ { l , u , l ^ { \prime } } } ^ { h _ { i , j } ^ { l , u , l ^ { \prime } } } = \Delta _ { h _ { i , j } ^ { l , u , l ^ { \prime } } } ^ { g _ { i , j } ^ { l , u , l ^ { \prime } } }$ with the conditional PDF of $h _ { i , j } ^ { l , u , l ^ { \prime } }$ in (17), the message from check node ${ \mathbf e } ^ { l }$ to variable node $\mathbf { \check { S } } ^ { u , l ^ { \prime } }$ is the Bernoulli distribution, given as

$$
\begin{array}{l} \Delta_ {s _ {i, j} ^ {u, l ^ {\prime}}} ^ {e _ {i, j} ^ {l, u, l ^ {\prime}}} \propto \int_ {\sim s _ {i, j} ^ {u, l ^ {\prime}}} p \left(h _ {i, j} ^ {l, u, l ^ {\prime}} \mid s _ {i, j} ^ {u, l ^ {\prime}}\right) \Delta_ {h _ {i, j} ^ {l, u, l ^ {\prime}}} ^ {g _ {i, j} ^ {l, u, l ^ {\prime}}} \\ = \rho_ {i, j} ^ {l, u, l ^ {\prime}} \delta \left(s _ {i, j} ^ {u, l ^ {\prime}} - 1\right) + (1 - \rho_ {i, j} ^ {l, u, l ^ {\prime}}) \delta \left(s _ {i, j} ^ {u, l ^ {\prime}} + 1\right), \end{array}\tag{24}
$$

where $\begin{array} { r } { \rho _ { i , j } ^ { l , u , l ^ { \prime } } = \frac { \rho _ { i , j } ^ { \mathrm { A } ^ { l , u , l ^ { \prime } } } } { \mathcal { C N } ( 0 | \hat { r } _ { i , j } ^ { w ^ { l , u , l ^ { \prime } } } , \tau _ { i , j } ^ { w ^ { l , u , l ^ { \prime } } } ) + \rho _ { i , j } ^ { \mathrm { A } ^ { l , u , l ^ { \prime } } } } } \end{array}$ , and the auxiliary variable $\rho _ { i , j } ^ { \mathrm { A } ^ { l , u , l ^ { \prime } } }$ is defined as

$$
\rho_ {i, j} ^ {\mathbf {A} ^ {l, u, l ^ {\prime}}} = \sum_ {k = 1} ^ {K} \sum_ {m = 1} ^ {| \mathcal {A} |} \omega_ {k} ^ {u} \overleftarrow {p} _ {m, i, j} ^ {l, u, l ^ {\prime}}
$$

![](images/081346ddf5a76a0489aa88d2e166d2ab52bf382c74ef45b3e22eda6a47c548a6.jpg)  
Fig. 3. The block diagram of the inter-module communications.

$$
\times \mathcal {C N} \left(0 \mid \hat {r} _ {i, j} ^ {w ^ {l, u, l ^ {\prime}}} - \mu_ {k} ^ {u} a _ {m}, \tau_ {i, j} ^ {w ^ {l, u, l ^ {\prime}}} + \eta_ {k} ^ {u} | a _ {m} | ^ {2}\right).\tag{25}
$$

With the inputs $\Delta _ { s _ { i } ^ { u , l ^ { \prime } } } ^ { e _ { i , j } ^ { l , u , l ^ { \prime } } } ( s _ { i , j } ^ { u , l ^ { \prime } } )$ , we are now ready to describe the messages involved in the TSE module. To clearly characterize the relative position, the left, right, top, and bottom neighbors of $s _ { i , j } ^ { u , l ^ { \prime } }$ are reindexed by $\{ s _ { i , j _ { \mathrm { L } } } ^ { u , l ^ { \prime } } , s _ { i , j _ { \mathrm { R } } } ^ { u , l ^ { \prime } } , s _ { i , j _ { \mathrm { T } } } ^ { u , l ^ { \prime } } , s _ { i , j _ { \mathrm { B } } } ^ { u , l ^ { \prime } } \}$ corresponding to $\mathcal { D } _ { i , j } ^ { u , l ^ { \prime } }$ . The left, right, top, and bottom input messages of $s _ { i , j } ^ { u , l ^ { \prime } }$ , denoted as $\Omega _ { i , j } ^ { \mathrm { L } ^ { u , l ^ { \prime } } } , \Omega _ { i , j } ^ { \mathrm { R } ^ { u , l ^ { \prime } } } , \Omega _ { i , j } ^ { \mathrm { T } ^ { u , l ^ { \prime } } }$ , and $\Omega _ { i , j } ^ { \mathrm { B } ^ { u , l ^ { \prime } } }$ are Bernoulli distributions. $\Omega _ { i , j } ^ { \mathrm { L } ^ { u , l ^ { \prime } } }$ is given by

$$
\begin{array}{l} \Omega_ {i, j} ^ {\mathrm{L} ^ {u, l ^ {\prime}}} \propto \int_ {\sim s _ {i, j} ^ {u, l ^ {\prime}}} \prod_ {l = 0} ^ {M - 1} \Delta_ {s _ {i, j} ^ {u, l ^ {\prime}}} ^ {e _ {i, j} ^ {l, u, l ^ {\prime}}} (s _ {i, j} ^ {u, l ^ {\prime}}) \\ \qquad \times \prod_ {p \in \{\mathrm{L}, \mathrm{T}, \mathrm{B} \}} \Omega_ {i, j _ {\mathrm{L}}} ^ {p ^ {u, l ^ {\prime}}} \gamma (s _ {i, j _ {\mathrm{L}}} ^ {u, l ^ {\prime}}) \psi (s _ {i, j} ^ {u, l ^ {\prime}}, s _ {i, j _ {\mathrm{L}}} ^ {u, l ^ {\prime}}) \\ \qquad = \xi_ {i, j} ^ {\mathrm{L} ^ {u, l ^ {\prime}}} \delta \left(s _ {i, j} ^ {u, l ^ {\prime}} - 1\right) + (1 - \xi_ {i, j} ^ {\mathrm{L} ^ {u, l ^ {\prime}}}) \delta \left(s _ {i, j} ^ {u, l ^ {\prime}} + 1\right), \end{array}\tag{26}
$$

where $\xi _ { i , j } ^ { \mathrm { L } ^ { u , l ^ { \prime } } }$ is given in (27), shown at the bottom of the next page. The input messages of $s _ { i , j } ^ { u , l ^ { \prime } }$ from right, top, and bottom have a similar form to $\Omega _ { i , j } ^ { \mathrm { L } ^ { u , l ^ { \prime } } }$ . Then, the output message from $s _ { i , j } ^ { u , l ^ { \prime } }$ is given by

$$
\begin{array}{c} \Delta_ {e _ {i, j} ^ {l, u, l ^ {\prime}}} ^ {s _ {i, j} ^ {u, l ^ {\prime}}} \propto \gamma (s _ {i, j} ^ {u, l ^ {\prime}}) \prod_ {\hat {l} \neq l} \Delta_ {s _ {i, j} ^ {u, l ^ {\prime}}} ^ {e _ {i, j} ^ {l, u, l ^ {\prime}}} \prod_ {p \in \{\mathrm{L,R,T,B} \}} \Omega_ {i, j} ^ {p ^ {u, l ^ {\prime}}} \\ = \zeta_ {i, j} ^ {l, u, l ^ {\prime}} \delta \left(s _ {i, j} ^ {u, l ^ {\prime}} - 1\right) + (1 - \zeta_ {i, j} ^ {l, u, l ^ {\prime}}) \delta \left(s _ {i, j} ^ {u, l ^ {\prime}} + 1\right), \end{array}\tag{28}
$$

where $\zeta _ { i , j } ^ { l , u , l ^ { \prime } }$ is given in (29), shown at the bottom of the next page. The refined messages of H<sup>l</sup> after exploiting sparsity will be fed back to the JCESD module, given as

$$
\begin{array}{r l} & {\Delta_ {h _ {i, j} ^ {l, u, l ^ {\prime}}} ^ {e _ {i, j} ^ {l, u, l ^ {\prime}}} \propto \int_ {s _ {i, j} ^ {u, l ^ {\prime}}} \Delta_ {e _ {i, j} ^ {l, u, l ^ {\prime}}} ^ {s _ {i, j} ^ {u, l ^ {\prime}}} p (h _ {i, j} ^ {l, u, l ^ {\prime}} \mid s _ {i, j} ^ {u, l ^ {\prime}})} \\ & {\qquad = (1 - \zeta_ {i, j} ^ {l, u, l ^ {\prime}}) \delta (h _ {i, j} ^ {l, u, l ^ {\prime}})} \\ & {\qquad + \zeta_ {i, j} ^ {l, u, l ^ {\prime}} \sum_ {k = 1} ^ {K} \omega_ {k} ^ {u} \mathcal {C N} \left(h _ {i, j} ^ {l, u, l ^ {\prime}} \mid \mu_ {k} ^ {u}, \eta_ {k} ^ {u}\right),} \end{array}\tag{30}
$$

Since $\Delta _ { h _ { i , j } ^ { l , u , l ^ { \prime } } } ^ { e _ { i , j } ^ { l , u , l ^ { \prime } } } = \Delta _ { g _ { i , j } ^ { l , u , l ^ { \prime } } } ^ { h _ { i , j } ^ { l , u , l ^ { \prime } } } ,$ the messages from g to t is given by

$$
\begin{array}{l} \Delta_ {t _ {(l - l ^ {\prime}) _ {M} + u M}} ^ {g _ {i, j} ^ {l, u, l ^ {\prime}}} \propto \int_ {h _ {i, j} ^ {l, u, l ^ {\prime}}, w _ {i, j} ^ {l, u, l ^ {\prime}}} \Delta_ {g _ {i, j} ^ {l, u, l ^ {\prime}}} ^ {h _ {i, j} ^ {l, u, l ^ {\prime}}} \Delta_ {g _ {i, j} ^ {l, u, l ^ {\prime}}} ^ {w _ {i, j} ^ {l, u, l ^ {\prime}}} \\ \qquad \times \delta (w _ {i, j} ^ {l, u, l ^ {\prime}} - h _ {i, j} ^ {l, u, l ^ {\prime}} t _ {(l - l ^ {\prime}) _ {M} + u M}) \\ = \sum_ {m = 1} ^ {| \mathcal {A} |} \overrightarrow {p} _ {m, i, j} ^ {l, u, l ^ {\prime}} \delta (t _ {(l - l ^ {\prime}) _ {M} + u M} - a _ {m}), \end{array}\tag{31}
$$

where $\overrightarrow { p } _ { m , i , j } ^ { l , u , l ^ { \prime } }$ is given as

$$
\begin{array}{l} \overrightarrow {p} _ {m, i, j} ^ {l, u, l ^ {\prime}} \\ \propto (1 - \zeta_ {i, j} ^ {l, u, l ^ {\prime}}) \mathcal {C N} \left(0 \mid \hat {r} _ {i, j} ^ {w ^ {l, u, l ^ {\prime}}}, \tau_ {i, j} ^ {w ^ {l, u, l ^ {\prime}}}\right) \\ + \zeta_ {i, j} ^ {l, u, l ^ {\prime}} \sum_ {k = 1} ^ {K} \omega_ {k} ^ {u} \mathcal {C N} \left(0 \mid \hat {r} _ {i, j} ^ {w ^ {l, u, l ^ {\prime}}} - \mu_ {k} ^ {u} a _ {m}, \tau_ {i, j} ^ {w ^ {l, u, l ^ {\prime}}} + \eta_ {k} ^ {u} | a _ {m} | ^ {2}\right). \end{array}
$$

Combined with the input messages to $t _ { \left( l - l ^ { \prime } \right) _ { M } + u M } .$ , the output message from $t _ { \left( l - l ^ { \prime } \right) _ { M } + u M }$ is given by

$$
\begin{array}{l}\Delta_{g_{i,j}^{l,u,l^{\prime}}}^{t_{(l - l^{\prime})_{M} + uM}}\propto (\prod_{\substack{0\leq b <   (l - l^{\prime})_{M}\\ b\neq l}}\prod_{i^{\prime} = 0}^{N - 1}\prod_{j^{\prime} = 0}^{N_{a} - 1}\Delta_{t_{(l - l^{\prime})_{M} + uM}}^{g_{i^{\prime},j^{\prime}}^{b,u,b + M - (l - l^{\prime})_{M}}})\\ \times (\prod_{\substack{(l - l^{\prime})_{M}\leq b <   M\\ b\neq l}}\prod_{i^{\prime} = 0}^{N - 1}\prod_{j^{\prime} = 0}^{N_{a} - 1}\Delta_{t_{(l - l^{\prime})_{M} + uM}}^{g_{i^{\prime},j^{\prime}}^{b,u,b - (l - l^{\prime})_{M}}})\\ \times (\prod_{i^{\prime}\neq i}\prod_{j^{\prime} = 0}^{N_{a} - 1}\Delta_{t_{(l - l^{\prime})_{M} + uM}}^{g_{i^{\prime},j^{\prime}}^{l,u,l^{\prime}}})(\prod_{j^{\prime}\neq j}\Delta_{t_{(l - l^{\prime})_{M} + uM}}^{g_{i,j^{\prime}}^{l,u,l^{\prime}}})\\ = \sum_{m = 1}^{|\mathcal{A}|}\overleftarrow{p}_{m,i,j}^{l,u,l^{\prime}}\delta (t_{(l - l^{\prime})_{M} + uM} - a _{m}). \end{array} \tag{32}
$$

Then, $ p _ { m , i , j } ^ { l , u , l ^ { \prime } }$ can be updated by

$$
\begin{aligned} \overleftarrow{p}_{m,i,j}^{l,u,l^{\prime}} = & \frac{1}{F_{i,j}^{l,u,l^{\prime}}} (\prod_{\substack{0\leq b <   (l - l^{\prime})_{M}\\ b\neq l}}\prod_{i^{\prime} = 0}^{N - 1}\prod_{j^{\prime} = 0}^{N_{a} - 1}\overrightarrow{p}_{m,i^{\prime},j^{\prime}}^{b,u,b + M - (l - l^{\prime})_{M}})\\ & \times (\prod_{\substack{(l - l^{\prime})_{M}\leq b\leq M\\ b\neq l}}\prod_{i^{\prime} = 0}^{N - 1}\prod_{j^{\prime} = 0}^{N_{a} - 1}\overrightarrow{p}_{m,i^{\prime},j^{\prime}}^{b,u,b - (l - l^{\prime})_{M}})\\ & \times (\prod_{i^{\prime}\neq i}\prod_{j^{\prime} = 0}^{N_{a} - 1}\overrightarrow{p}_{m,i^{\prime},j^{\prime}}^{l,u,l^{\prime}})(\prod_{j^{\prime}\neq j}\overrightarrow{p}_{m,i,j^{\prime}}^{l,u,l^{\prime}}) \end{aligned} \tag{33}
$$

where $F _ { i , j } ^ { l , u , l ^ { \prime } }$ is the normalization constant such that $\begin{array} { r } { \sum _ { m = 1 } ^ { | A | } { \overleftarrow { p } } _ { m , i , j } ^ { l , u , l ^ { \prime } } = 1 } \end{array}$ . Next, given $\Delta _ { g _ { i , j } ^ { l , u , l ^ { \prime } } } ^ { h _ { i , j } ^ { l , u , l ^ { \prime } } }$ and $\Delta _ { g _ { i , j } ^ { l , u , l ^ { \prime } } } ^ { t _ { ( l - l ^ { \prime } ) _ { M } + u M } }$ the message of feedback from JCESD module to DDAI is the BGM distribution, given by

$$
\begin{array}{l} \Delta_ {w _ {i, j} ^ {l, u, l ^ {\prime}}} ^ {g _ {i, j} ^ {l, u, l ^ {\prime}}} \\ \propto \int_ {\sim w _ {i, j} ^ {l, u, l ^ {\prime}}} \delta (w _ {i, j} ^ {l, u, l ^ {\prime}} - h _ {i, j} ^ {l, u, l ^ {\prime}} t _ {(l - l ^ {\prime}) _ {M} + u M}) \Delta_ {g _ {i, j} ^ {l, u, l ^ {\prime}}} ^ {h _ {i, j} ^ {l, u, l ^ {\prime}}} \Delta_ {g _ {i, j} ^ {l, u, l ^ {\prime}}} ^ {t _ {(l - l ^ {\prime}) _ {M} + u M}} \\ = (1 - \zeta_ {i, j} ^ {l, u, l ^ {\prime}}) \delta (w _ {i, j} ^ {l, u, l ^ {\prime}}) + \zeta_ {i, j} ^ {l, u, l ^ {\prime}} \\ \times \sum_ {k = 1} ^ {K} \sum_ {m = 1} ^ {| \mathcal {A} |} \omega_ {k} ^ {u} \overleftarrow {p} _ {m, i, j} ^ {l, u, l ^ {\prime}} \mathcal {C N} \left(w _ {i, j} ^ {l, u, l ^ {\prime}} | \mu_ {k} ^ {u} a _ {m}, \eta_ {k} ^ {u} | a _ {m} | ^ {2}\right), \end{array}\tag{34}
$$

Now, the posterior distribution of $w _ { i , j } ^ { l , u , l ^ { \prime } }$ is approximated as a BGM distribution by combing all the input messages to it, given by

$$
\begin{array}{r l} & {\Delta_ {w _ {i, j} ^ {l, u, l ^ {\prime}}} \propto \Delta_ {w _ {i, j} ^ {l, u, l ^ {\prime}}} ^ {g _ {i, j} ^ {l, u, l ^ {\prime}}} \Delta_ {g _ {i, j} ^ {l, u, l ^ {\prime}}} ^ {w _ {i, j} ^ {l, u, l ^ {\prime}}}} \\ & {\quad = (1 - \chi_ {i, j} ^ {l, u, l ^ {\prime}}) \delta (w _ {i, j} ^ {l, u, l ^ {\prime}}) + \chi_ {i, j} ^ {l, u, l ^ {\prime}}} \\ & {\qquad \times \sum_ {k = 1} ^ {K} \sum_ {m = 1} ^ {| A |} \bar {\omega} _ {k, m, i, j} ^ {l, u, l ^ {\prime}} \mathcal {C N} (w _ {i, j} ^ {l, u, l ^ {\prime}} \mid \bar {\theta} _ {k, m, i, j} ^ {l, u, l ^ {\prime}}, \bar {\varphi} _ {k, m, i, j} ^ {l, u, l ^ {\prime}}),} \end{array}\tag{35}
$$

where

$$
\begin{array}{l} \chi_ {i, j} ^ {l, u, l ^ {\prime}} = \frac {\zeta_ {i , j} ^ {l , u , l ^ {\prime}} \rho_ {i , j} ^ {\mathrm{A} ^ {l , u , l ^ {\prime}}}}{(1 - \zeta_ {i , j} ^ {l , u , l ^ {\prime}}) \mathcal {C N} (0 \mid \hat {r} _ {i , j} ^ {w ^ {l , u , l ^ {\prime}}} , \tau_ {i , j} ^ {w ^ {l , u , l ^ {\prime}}}) + \zeta_ {i , j} ^ {l , u , l ^ {\prime}} \rho_ {i , j} ^ {\mathrm{A} ^ {l , u , l ^ {\prime}}}} \\ \bar {\omega} _ {k, m, i, j} ^ {l, u, l ^ {\prime}} = \frac {\omega_ {k} ^ {u} \overline {{p}} _ {m , i , j} ^ {l , u , l ^ {\prime}} \mathcal {C N} \left(\hat {r} _ {i , j} ^ {w ^ {l , u , l ^ {\prime}}} \mid \mu_ {k} ^ {u} a _ {m} , \tau_ {i , j} ^ {w ^ {l , u , l ^ {\prime}}} + \eta_ {k} ^ {u} | a _ {m} | ^ {2}\right)}{\rho_ {i , j} ^ {\mathrm{A} ^ {l , u , l ^ {\prime}}}} \\ \bar {\varphi} _ {k, m, i, j} ^ {l, u, l ^ {\prime}} = (\frac {1}{\eta_ {k} ^ {u} | a _ {m} | ^ {2}} + \frac {1}{\tau_ {i , j} ^ {w ^ {l , u , l ^ {\prime}}}}) ^ {- 1} \\ \bar {\theta} _ {k, m, i, j} ^ {l, u, l ^ {\prime}} = \bar {\varphi} _ {k, m, i, j} ^ {l, u, l ^ {\prime}} (\frac {\mu_ {k} ^ {u}}{\eta_ {k} ^ {u} a _ {m} ^ {*}} + \frac {\hat {r} _ {i , j} ^ {w ^ {l , u , l ^ {\prime}}}}{\tau_ {i , j} ^ {w ^ {l , u , l ^ {\prime}}}}). \end{array} \tag {36}
$$

The mean and variance with respect to (35) are given as

$$
\hat {w} _ {i, j} ^ {l, u, l ^ {\prime}} = \chi_ {i, j} ^ {l, u, l ^ {\prime}} \sum_ {k = 1} ^ {K} \sum_ {m = 1} ^ {| A |} \bar {\omega} _ {k, m, i, j} ^ {l, u, l ^ {\prime}} \bar {\theta} _ {k, m, i, j} ^ {l, u, l ^ {\prime}},
$$

$$
\hat {\tau} _ {i, j} ^ {w ^ {l, u, l ^ {\prime}}} = \bar {\tau} _ {i, j} ^ {w ^ {l, u, l ^ {\prime}}} - \left| \hat {w} _ {i, j} ^ {l, u, l ^ {\prime}} \right| ^ {2},\tag{37}
$$

(38)

where $\begin{array} { r l r } { \bar { \tau } _ { i , j } ^ { w ^ { l , u , l ^ { \prime } } } } & { { } = } & { \chi _ { i , j } ^ { l , u , l ^ { \prime } } \sum _ { k = 1 } ^ { K } \sum _ { m = 1 } ^ { \left| A \right| } \bar { \omega } _ { k , m , i , j } ^ { l , u , l ^ { \prime } } ( \left| \bar { \theta } _ { k , m , i , j } ^ { l , u , l ^ { \prime } } \right| ^ { 2 } + } \end{array}$ $\bar { \varphi } _ { k , m , i , j } ^ { l , u , l ^ { \prime } } )$ . Similarly, the posterior distribution of ${ h } _ { i , j } ^ { l , u , l ^ { \prime } }$ is also approximated as a BGM distribution, given by

$$
\begin{array}{r l} & {\Delta_ {h _ {i, j} ^ {l, u, l ^ {\prime}}} \propto \Delta_ {g _ {i, j} ^ {l, u, l ^ {\prime}}} ^ {h _ {i, j} ^ {l, u, l ^ {\prime}}} \Delta_ {h _ {i, j} ^ {l, u, l ^ {\prime}}} ^ {g _ {i, j} ^ {l, u, l ^ {\prime}}}} \\ & {\qquad = (1 - \chi_ {i, j} ^ {l, u, l ^ {\prime}}) \delta (h _ {i, j} ^ {l, u, l ^ {\prime}}) + \chi_ {i, j} ^ {l, u, l ^ {\prime}}} \\ & {\qquad \times \sum_ {k = 1} ^ {K} \sum_ {m = 1} ^ {| A |} \bar {\omega} _ {k, m, i, j} ^ {l, u, l ^ {\prime}} \mathcal {C N} (w _ {i, j} ^ {l, u, l ^ {\prime}} \mid \theta_ {k, m, i, j} ^ {l, u, l ^ {\prime}}, \varphi_ {k, m, i, j} ^ {l, u, l ^ {\prime}}),} \end{array}\tag{39}
$$

where

$$
\varphi_ {k, m, i, j} ^ {l, u, l ^ {\prime}} = (\frac {1}{\eta_ {k} ^ {u}} + \frac {| a _ {m} | ^ {2}}{\tau_ {i , j} ^ {w ^ {l , u , l ^ {\prime}}}}) ^ {- 1},\tag{40}
$$

$$
\theta_ {k, m, i, j} ^ {l, u, l ^ {\prime}} = \varphi_ {k, m, i, j} ^ {l, u, l ^ {\prime}} (\frac {\mu_ {k} ^ {u}}{\eta_ {k} ^ {u}} + \frac {\hat {r} _ {i , j} ^ {w ^ {l , u , l ^ {\prime}}} a _ {m} ^ {*}}{\tau_ {i , j} ^ {w ^ {l , u , l ^ {\prime}}}}).\tag{41}
$$

Then, the mean and variance with respect to (39) are given as

$$
\hat {h} _ {i, j} ^ {l, u, l ^ {\prime}} = \chi_ {i, j} ^ {l, u, l ^ {\prime}} \sum_ {k = 1} ^ {K} \sum_ {m = 1} ^ {| A |} \bar {\omega} _ {k, m, i, j} ^ {l, u, l ^ {\prime}} \theta_ {k, m, i, j} ^ {l, u, l ^ {\prime}},\tag{42}
$$

$$
\hat {\tau} _ {i, j} ^ {h ^ {l, u, l ^ {\prime}}} = \bar {\tau} _ {i, j} ^ {h ^ {l, u, l ^ {\prime}}} - \left| \hat {h} _ {i, j} ^ {l, u, l ^ {\prime}} \right| ^ {2},\tag{43}
$$

where $\begin{array} { r l r } { \bar { \tau } _ { i , j } ^ { h ^ { l , u , l ^ { \prime } } } } & { { } = } & { \chi _ { i , j } ^ { l , u , l ^ { \prime } } \sum _ { k = 1 } ^ { K } \sum _ { m = 1 } ^ { \left| A \right| } \bar { \omega } _ { k , m , i , j } ^ { l , u , l ^ { \prime } } ( \left| \theta _ { k , m , i , j } ^ { l , u , l ^ { \prime } } \right| ^ { 2 } + } \end{array}$ $\varphi _ { k , m , i , j } ^ { l , u , l ^ { \prime } } )$ . After the algorithm convergence, the estimation of $h _ { i , j } ^ { l , \bar { u } , l ^ { \prime } }$ is given by (42). In addition, the approximated posterior distribution of data symbols is given by

$$
\Delta_ {t _ {(l - l ^ {\prime}) _ {M} + u M}} = \sum_ {m = 1} ^ {| \mathcal {A} |} p _ {m} ^ {l, u, l ^ {\prime}} \delta (t _ {(l - l ^ {\prime}) _ {M} + u M} - a _ {m})\tag{44}
$$

where

$$
p _ {m} ^ {l, u, l ^ {\prime}} \propto \overrightarrow {p} _ {m, i, j} ^ {l, u, l ^ {\prime}} \overleftarrow {p} _ {m, i, j} ^ {l, u, l ^ {\prime}}.\tag{45}
$$

Based on (44), we perform the symbol-by-symbol MAP estimation for data symbols as

$$
\hat {t} _ {(l - l ^ {\prime}) _ {M} + u M} = \arg \max _ {a \in \mathcal {A}} \Delta_ {t _ {(l - l ^ {\prime}) _ {M} + u M}} (a).\tag{46}
$$

## C. Learning Hyperparameters

EM algorithm is an iterative technique that increases a lower bound on the likelihood at each iteration, thus guaranteeing that the likelihood converges to a local maximum or at

$$
\xi_ {i, j} ^ {\mathrm{L} ^ {u, l ^ {\prime}}} = \frac {e ^ {- \alpha + \beta} \prod_ {l = 0} ^ {M - 1} \eta_ {i , j _ {\mathrm{L}}} ^ {l , u , l ^ {\prime}} \prod_ {p \in \{\mathrm{L,T,B} \}} \xi_ {i , j _ {\mathrm{L}}} ^ {p ^ {u , l ^ {\prime}}} + e ^ {\alpha - \beta} \prod_ {l = 0} ^ {M - 1} (1 - \eta_ {i , j _ {\mathrm{L}}} ^ {l , u , l ^ {\prime}}) \prod_ {p \in \{\mathrm{L,T,B} \}} (1 - \xi_ {i , j _ {\mathrm{L}}} ^ {p ^ {u , l ^ {\prime}}})}{(e ^ {\beta} + e ^ {- \beta}) \left(e ^ {- \alpha} \prod_ {l = 0} ^ {M - 1} \eta_ {i , j _ {\mathrm{L}}} ^ {l , u , l ^ {\prime}} \prod_ {p \in \{\mathrm{L,T,B} \}} \xi_ {i , j _ {\mathrm{L}}} ^ {p ^ {u , l ^ {\prime}}} + e ^ {\alpha} \prod_ {l = 0} ^ {M - 1} (1 - \eta_ {i , j _ {\mathrm{L}}} ^ {l , u , l ^ {\prime}}) \prod_ {p \in \{\mathrm{L,T,B} \}} (1 - \xi_ {i , j _ {\mathrm{L}}} ^ {p ^ {u , l ^ {\prime}}})\right)}\tag{27}
$$

$$
\zeta_ {i, j} ^ {l, u, l ^ {\prime}} = \frac {e ^ {- \alpha} \prod_ {\hat {l} \neq l} \eta_ {i , j} ^ {\hat {l} , u , l ^ {\prime}} \prod_ {p \in \{\mathrm{L,R,T,B} \}} \xi_ {i , j} ^ {p ^ {u , l ^ {\prime}}}}{e ^ {- \alpha} \prod_ {\hat {l} \neq l} \eta_ {i , j} ^ {\hat {l} , u , l ^ {\prime}} \prod_ {p \in \{\mathrm{L,R,T,B} \}} \xi_ {i , j} ^ {p ^ {u , l ^ {\prime}}} + e ^ {\alpha} \prod_ {\hat {l} \neq l} (1 - \eta_ {i , j} ^ {\hat {l} , u , l ^ {\prime}}) \prod_ {p \in \{\mathrm{L,R,T,B} \}} (1 - \xi_ {i , j} ^ {p ^ {u , l ^ {\prime}}})}\tag{29}
$$

least a saddle point [38]. Based on the previous approximated posterior distributions, the EM algorithm is adopted to learn the phase rotation $\phi \triangleq \{ \phi _ { q } , \forall q \}$ and parameter $\bar { \textbf { p } } \triangleq$ $\{ \sigma ^ { 2 } , \omega _ { k } ^ { u } , \mu _ { k } ^ { u } , \eta _ { k } ^ { u } , \forall u , k \}$ . Firstly, we assign the i.i.d. Gaussian distribution prior for the elements of $\phi _ { q } , \ \mathrm { i . e . , } \ \phi _ { u , q } [ l ^ { \prime } ] \ \sim$ $\mathcal { C N } ( 0 , 1 )$ , and treat W as the hidden variable. Then, the update of $\phi _ { q }$ in the (t + 1)-th iteration is given by

$$
\phi_ {q} ^ {t + 1} = \arg \max _ {\phi_ {q}} \mathrm{E} _ {\mathbf {W}} [ \log p (\mathbf {W}, \mathbf {Y}, \phi_ {q}) \mid \mathbf {Y}, \phi^ {t} ]\tag{47}
$$

$$
= \arg \min _ {\phi_ {q}} \phi_ {q} ^ {\mathrm{H}} \mathbf {A} _ {q} \phi_ {q} - 2 \Re \{\mathbf {b} _ {q} ^ {\mathrm{H}} \phi_ {q} \}\tag{48}
$$

where

$$
\mathbf {A} _ {q} = \mathbf {D} ^ {\mathrm{T}} [ \sum_ {l} (\mathbf {C} _ {q} ^ {l}) ^ {\mathrm{H}} \mathbf {C} _ {q} ^ {l} \odot (\mathbf {V} _ {\mathbf {W}} ^ {l}) ^ {\mathrm{T}} ] \mathbf {D} + \sigma^ {2} \mathbf {I} _ {U M},\tag{49}
$$

$$
\mathbf {b} _ {q} = \mathbf {D} ^ {\mathrm{T}} \mathrm{vec} _ {\mathrm{d}} (\sum_ {l} (\mathbf {C} _ {q} ^ {l}) ^ {\mathrm{H}} \mathbf {Y} _ {q} ^ {l} (\hat {\mathbf {W}} ^ {l}) ^ {\mathrm{H}}),\tag{50}
$$

$$
\mathbf {V} _ {\mathbf {W}} ^ {l} = \mathrm{diag} (\sum_ {j} \mathrm{Var} [ \mathbf {w} _ {j} ^ {l} ]) + \hat {\mathbf {W}} ^ {l} (\hat {\mathbf {W}} ^ {l}) ^ {\mathrm{H}},\tag{51}
$$

$$
\mathbf {D} = \mathbf {I} _ {U M} \otimes \mathbf {1} _ {N},\tag{52}
$$

$\mathbf { w } _ { j } ^ { l }$ is the j-th column of $\mathbf { W } ^ { l } , \ \mathrm { V a r } [ \mathbf { w } _ { \ i } ^ { l } ]$ is the posterior variance of $\mathbf { w } _ { j } ^ { l }$ given in (38), and $\mathbf { 1 } _ { N } \in \mathbb { R } ^ { N }$ is the all-one vector. In addition, the optimization problem (48) is subject to $| \phi _ { u , q } [ l ^ { \prime } ] | = 1$ . Although the gradient-based algorithm can achieve a stationary point [39], it involves large computations. Alternatively, we propose to adopt the following analytical rule, i.e.,

$$
\phi_ {q} ^ {t + 1} = \mathrm{Proj} (\mathbf {A} _ {q} ^ {- 1} \mathbf {b} _ {q}),\tag{53}
$$

where the n-th element of $\mathrm { P r o j } ( \mathbf { x } )$ is $x _ { n } / \left| x _ { n } \right|$ . The motivation behind (53) is that the optimal solution of (48), when not constrained, is projected onto the unit circle in the complex plane, ensuring that $\vert \phi _ { u , q } [ l ^ { \prime } ] \vert ~ = ~ 1$ . However, the matrix inversion required by (53) typically entails substantial computational efforts, with a complexity of $\mathcal { O } ( U ^ { 3 } M ^ { 3 } )$ . Fortunately, as observed in (10), $\phi _ { u , q } [ l ^ { \prime } ]$ is nonzero only in the presence of a physical path corresponding to a delay of approximately $\frac { l ^ { \prime } } { M \Delta f } .$ . This sparsity can be exploited to truncate $\mathbf { A } _ { q }$ and ${ \bf b } _ { q } ,$ thereby reducing the complexity involved in updating $\phi _ { q } .$ In practical scenarios, the exact number of active physical paths $p _ { \lambda } U P _ { \lambda }$ , i.e., the number of nonzero elements in $\phi _ { q }$ is typically unknown. To address this, we retain $\bar { P } ( \bar { P } \geq $ $p _ { \lambda } U P )$ elements of $\phi _ { q } ,$ , selecting those corresponding to the indices of delay taps with the highest energies in W. Initially, we calculate the energy of each delay tap as $\pmb { \iota } = \{ \iota _ { u } ^ { l ^ { \prime } } \ | \ \iota _ { u } ^ { l ^ { \prime } } \ =$ $\begin{array} { r } { \sum _ { l = 0 } ^ { M - 1 } \| \hat { \mathbf { W } } ^ { l , u , l ^ { \prime } } \| _ { \mathrm { F } } ^ { 2 } , \forall u , l ^ { \prime } \} } \end{array}$ . We then form the set E containing the indices of the $\bar { P }$ largest elements in ι. Using $\mathcal { E } ,$ we select elements from $\mathbf { A } _ { q }$ and ${ \mathbf { b } } _ { q }$ to construct $\bar { \mathbf { A } } _ { q } \in \mathbb { C } ^ { \bar { P } \times \bar { P } }$ and $\bar { \mathbf { b } } _ { q } \in \mathbb { C } ^ { \bar { P } }$ , respectively. We denote the selected sub-vector of $\phi _ { q }$ according to $\mathcal { E }$ as $\phi _ { q }$ , which can be updated as

$$
\bar {\phi} _ {q} ^ {t + 1} = \mathrm{Proj} (\bar {\mathbf {A}} _ {q} ^ {- 1} \bar {\mathbf {b}} _ {q}).\tag{54}
$$

Besides, the parameter $\bar { \bf p }$ is updated in the (t + 1)-th iteration as

$$
\bar {\mathbf {p}} ^ {t + 1} = \arg \max _ {\bar {\mathbf {p}}} \mathrm{E} _ {\mathbf {R}, \mathbf {H}} [ \log p (\mathbf {R}, \mathbf {H}, \mathbf {Y} \mid \bar {\mathbf {p}}) \mid \mathbf {Y}, \bar {\mathbf {p}} ^ {t} ],\tag{55}
$$

where ${ \bf R } = [ { \bf R } ^ { 0 } , \ldots , { \bf R } ^ { M - 1 } ]$ . By examining the first derivative of the objective function with respect to the variables, the updates of parameters can be derived as

$$
\begin{array}{l} (\sigma^ {2}) ^ {t + 1} \\ = \frac {1}{Q M N N _ {a}} \sum_ {l, o, j} \left| y _ {o, j} ^ {l} - \hat {r} _ {o, j} ^ {l} \right| ^ {2} + \tau_ {o, j} ^ {r ^ {l}} \end{array}\tag{56}
$$

$$
(\mu_ {k} ^ {u}) ^ {t + 1}
$$

$$
= \frac {\sum_ {l , l ^ {\prime} , i , j} \chi_ {i , j} ^ {l , u , l ^ {\prime}} \sum_ {m = 0} ^ {| \mathcal {A} |} \bar {\omega} _ {k , m , i , j} ^ {l , u , l ^ {\prime}} \theta_ {k , m , i , j} ^ {l , u , l ^ {\prime}}}{\sum_ {l , l ^ {\prime} , i , j} \chi_ {i , j} ^ {l , u , l ^ {\prime}} \sum_ {m = 0} ^ {| \mathcal {A} |} \bar {\omega} _ {k , m , i , j} ^ {l , u , l ^ {\prime}}}\tag{57}
$$

$$
\left(\eta_ {k} ^ {u}\right) ^ {t + 1}
$$

$$
\sum_ {l, l ^ {\prime}, i, j} \chi_ {i, j} ^ {l, u, l ^ {\prime}} \sum_ {m = 0} ^ {| \mathcal {A} |} \bar {\omega} _ {k, m, i, j} ^ {l, u, l ^ {\prime}} \left(\left| \theta_ {k, m, i, j} ^ {l, u, l ^ {\prime}} - \mu_ {k} ^ {u ^ {t}} \right| ^ {2} + \varphi_ {k, m, i, j} ^ {l, u, l ^ {\prime}}\right)
$$

$$
- \frac {}{\sum_ {l , l ^ {\prime} , i , j} \chi_ {i , j} ^ {l , u , l ^ {\prime}} \sum_ {m = 0} ^ {| \mathcal {A} |} \bar {\omega} _ {k , m , i , j} ^ {l , u , l ^ {\prime}}}\tag{58}
$$

$$
(\omega_ {k} ^ {u}) ^ {t + 1}
$$

$$
= \frac {\sum_ {l , l ^ {\prime} , i , j} \chi_ {i , j} ^ {l , u , l ^ {\prime}} \sum_ {m = 0} ^ {| \mathcal {A} |} \bar {\omega} _ {k , m , i , j} ^ {l , u , l ^ {\prime}}}{\sum_ {l , l ^ {\prime} , i , j} \chi_ {i , j} ^ {l , u , l ^ {\prime}}}\tag{59}
$$

where $\hat { r } _ { o , j } ^ { l }$ and $\boldsymbol { \tau _ { o , j } ^ { r ^ { l } } }$ are updated by GAMP (see line 5 and 6 of Algorithm 1).

Building upon the message expressions and EM update rules, we propose the MRF-MP-GAMP algorithm for JDICESD as summarized in Algorithm 1, where we denote the index $u M N + l ^ { \prime } N + i { \mathrm { a s } } v$ . The lines 3-10 represent the GAMP algorithm, which can be executed in parallel for each l and j. lines 11-18 are expressions derived using MP rules, and the lines 20 and 21 correspond to the EM update. Proper initialization of the hyperparameters is crucial for EM update which refers to [38], and the damping is leveraged in the GAMP part to help the convergence of the algorithm [40].

The computational complexity of the proposed algorithm is analyzed as follows: The computational complexity of the proposed receiver structure is primarily determined by the operations in the DDAI, JCESD, TSE modules, and the EM update. Specifically, the dominant computational task in the DDAI module is the matrix multiplication involved in the GAMP algorithm. For each iteration, this involves operations of complexity $\mathcal { O } ( Q U M ^ { 2 } N ^ { 2 } N _ { a } )$ . In the JCESD and TSE module, the complexity is governed by the element-wise product operations, which require $\mathcal { O } ( \vert \mathcal { A } \vert Q M ^ { 2 } N N _ { a } )$ and $\mathcal { O } ( U M N N _ { a } )$ per iteration, respectively. For the EM update, the matrix inversion in (54) of our manuscript dominates the computations, with a complexity $\mathcal { O } ( \bar { P } ^ { 3 } )$ . Theoretically, $\bar { P }$ can be set to the number of active paths, i.e., $\bar { P } = p _ { \lambda } U P$ . In this case, the number of active paths is sufficiently small, $\mathrm { e . g . }$ $p _ { \lambda } U P ~ = ~ 1 2$ , following the simulation parameters of our manuscript. As a result, the computational burden for the matrix inversion is negligible. In practical implementations, the exact number of active paths may be unknown. To handle this uncertainty, we recommend selecting a sufficiently large $\bar { P }$ to ensure that $\bar { P } \ge p _ { \lambda } U P$ . However, given the sparsity of active devices and physical paths in satellite channels, this should not pose a significant computational challenge. Overall, the total complexity of the MRF-MP-GAMP algorithm is in the order of $\bar { \mathcal { O } } ( Q \bar { U } M ^ { 2 } N ^ { 2 } N _ { a } + | A | Q M ^ { 2 } N N _ { a } + \bar { P } ^ { 3 } )$

Despite the iterative nature of the algorithm, these operations are well-suited for parallelization, as many tasks can be processed independently for each device or resource block. The parallelizable nature of the matrix multiplication and element-wise products in the DDAI, JCESD, and TSE modules allows for significant acceleration when implemented on graphics processing units (GPUs). Additionally, GPUs are also especially well-suited for the highly parallel structure of the DDAI module, where the GAMP algorithm can estimate $\mathbf { W } ^ { l }$ in parallel for each l. In particular, matrix operations can be distributed across multiple cores to achieve faster computation times. Addtionally, field-programmable gate arrays (FPGAs) can also be employed to further accelerate the proposed algorithms by implementing customized data paths for matrix operations and element-wise computations, enabling real-time processing with low latency.

## IV. CNN-ENHANCED DETECTOR

CNNs are widely being used in many DL applications due to their remarkable ability to combine feature extraction and detection tasks. In this section, we adopt CNNs to efficiently exploit the statistical information provided by the MRF-MP-GAMP algorithm, enhancing symbol detection performance.

## A. CNN Framework

1) Preprocessing: We denote the estimated set of active devices as $\mathcal { \hat { U } } = \{ u | \hat { \lambda } _ { u } = 1 , u = 0 , \cdot \cdot \cdot , U - 1 \}$ . According to the equality constraint in (19), for each $u \in \mathcal { U } ,$ a simple data detection rule can be represented as $\hat { t } _ { \left( l - l ^ { \prime } \right) _ { M , } + u M } =$ $w _ { i , j } ^ { l , u , l ^ { \prime } } / h _ { i , j } ^ { l , u , l ^ { \prime } }$ given the perfect $w _ { i , j } ^ { l , u , l ^ { \prime } }$ and $h _ { i , j } ^ { l , u , l ^ { \prime } }$ . However, the perfect channel information is hard to get directly in the practical scenarios. Fortunately, the proposed MRF-MP-GAMP algorithm can output the approximated MMSE estimations $\hat { w } _ { i , j } ^ { l , u , l ^ { \prime } }$ and $\hat { h } _ { i , j } ^ { l , u , l ^ { \prime } }$ , and the corresponding estimation uncertainty $\hat { \tau } _ { i , j } ^ { w ^ { l , u , l ^ { \prime } } }$ and $\hat { \tau } _ { i , j } ^ { h ^ { l , u , l ^ { \prime } } }$ . We expect that CNNs exploit this statistical information to learn an efficient detection rule. Specifically, we collect all the effective channel elements related to the data symbol $t _ { l + u M }$ into the 3D tensor $\check { \mathbf { H } } ^ { l , u } \ \in \ \mathbb { C } ^ { N \times N _ { a } \times M }$ with $\check { \mathbf { H } } ^ { l , u } [ : , : , \hat { l } ] = \hat { \mathbf { H } } ^ { \hat { l } , u , ( \hat { l } - l ) _ { M } }$ , $\hat { l } \ : = \ : 0 , \cdots , M - 1$ . Similarly, we can get $\check { \mathbf { W } } ^ { l , u } , \check { \mathbf { T } } _ { w } ^ { l , u }$ , and $\check { \mathbf { T } } _ { h } ^ { l , u }$ , where $\begin{array} { r } { \check { \mathbf { W } } ^ { l , u } [ : , : , \hat { l } ] = \hat { \mathbf { W } } ^ { \hat { l } , u , ( \hat { l } - l ) _ { M } } , \check { \mathbf { T } } _ { w } ^ { l , u } [ : , : , \hat { l } ] } \end{array}$ is with the (i, j)-th element $\hat { \tau } _ { i , j } ^ { w ^ { \hat { l } , u , ( \hat { l } - l ) } M }$ , and $\check { \mathbf { T } } _ { h } ^ { l , u } [ : , : , \hat { l } ]$ is with the $( i , j )$ -th element $\hat { \tau } _ { i , j } ^ { h ^ { \hat { l } , u , ( \hat { l } ^ { - } l ) } M }$ . Then, we stack the four tensors along the last dimension to get the input of the CNN as $\check { \mathbf { I } } _ { c } ^ { l , u } \overset { \smile } { = } [ [ \check { \mathbf { W } } ^ { l , u } ] , [ \check { \mathbf { T } } _ { w } ^ { l , u } ] , [ \check { \mathbf { H } } ^ { l , u } ] , [ \check { \mathbf { T } } _ { h } ^ { l , u } ] ] \ \in \ \mathbb { C } ^ { N \times N _ { a } \times 4 M }$ . Note that the statistical information for each transmitted symbols is extracted individually from the outputs of the Algorithm 1. Then, the CNN could efficiently estimate all transmitted symbols in parallel and accommodate the dynamic number of active devices.

2) Training Phase: In this phase, by adjusting the weights of the adopted CNN, we aim to make the output of the CNN as close as possible to the true posterior distribution of the transmitted symbols. The dataset $\Theta = \cup \Theta _ { n }$ is firstly constructed, where $\Theta _ { n } \ = \ \{ ( \check { \mathbf { I } } _ { c _ { n } } ^ { l , u } , \mathbf { p } _ { t _ { n } } ^ { l , u } ) | u \ \in \ \mathcal { U } _ { n } \cap \hat { \mathcal { U } } _ { n } , l \ =$ $0 , \ldots , M - 1 \}$ is generated from the n-th sample $( { \bf Y } _ { n } , { \bf t } _ { n } )$ Here, ${ \bf Y } _ { n }$ and $\mathbf { t } _ { n } = [ \mathbf { t } _ { n _ { 0 } } , \ldots , \mathbf { t } _ { n _ { U - 1 } } ]$ represent the received signal and the transmitted symbols of all devices, respectively. $\check { \mathbf { I } } _ { c _ { n } } ^ { l , u }$ is the input to the CNN, while $\mathbf { p } _ { t _ { n } } ^ { l , u }$ is the true posterior distribution of the transmitted symbols and serves as the target of CNN. In addition, $\mathcal { U } _ { n } = \{ u | \lambda _ { n _ { u } } = 1 , u = 0 , \dots , U - 1 \}$ is denoted as the set of true active devices.

```txt
Algorithm 1 MRF-MP-GAMP
Require: Received signals Y, spreading code matrix  \( C^{l} \) ,  \( \forall l \) ; the maximum number of iterations  \( I_{out} \)  and  \( I_{mrf} \) , and the termination threshold  \( T_{out} \) 
Ensure: The estimated activity indicator  \( \hat{\lambda} \) , effective channel  \( \hat{H} \) , and data symbols  \( \hat{t} \) .
1: Initialization:  \( \forall u, l', i, j \) : Initialize  \( \xi_{i,j}^{L^{u,l'}} = \xi_{i,j}^{R^{u,l'}} = \xi_{i,j}^{T^{u,l'}} = \xi_{i,j}^{B^{u,l'}} = 0.5 \) ;  \( \forall l, o, j \) : Initialize  \( \hat{g}_{o,j}^{l} = 0 \) ;  \( \forall l \) : Initialize  \( C^{\phi,l} = C^{l} \) ;  \( \forall l, u, l', i, j, m \) :  \( \overleftarrow{p}_{m,i,j}^{l,u,l'} = 1/|\mathcal{A}| \) ;  \( \forall l, v, j \) : choose  \( \hat{\tau}_{v,j}^{w^{l}} \) ,  \( \hat{w}_{v,j}^{l} \) , and  \( \bar{p} \) .
2: for  \( t_{I} = 1 \)  to  \( I_{out} \)  do
3:  \( \forall l, o, j \) :  \( \tau_{o,j}^{p^{l}} = \sum_{v} |c_{o,v}^{\phi,l}|^{2} \hat{\tau}_{v,j}^{w^{l}} \) 
4:  \( \forall l, o, j \) :  \( \hat{p}_{o,j}^{l} = \sum_{v} c_{o,v}^{\phi,l} \hat{w}_{v,j}^{l} - \tau_{o,j}^{p^{l}} \hat{g}_{o,j}^{l} \) .
5:  \( \forall l, o, j \) :  \( \tau_{o,j}^{r^{l}} = \tau_{o,j}^{p^{l}} \sigma^{2}/(\tau_{o,j}^{p^{l}} + \sigma^{2}) \) 
6:  \( \forall l, o, j \) :  \( \hat{r}_{o,j}^{l} = (\tau_{o,j}^{p^{l}} y_{o,j}^{l} + \sigma^{2} \hat{p}_{o,j}^{l})/(\tau_{o,j}^{p^{l}} + \sigma^{2}) \) 
7:  \( \forall l, o, j \) :  \( \tau_{o,j}^{g} = (\tau_{o,j}^{p^{l}} - \tau_{o,j}^{r^{l}})/(\tau_{o,j}^{p})^{2} \) 
8:  \( \forall l, o, j \) :  \( \hat{g}_{o,j}^{l} = (\hat{r}_{o,j}^{l} - \hat{p}_{o,j}^{l})/\tau_{o,j}^{p^{l}} \) 
9:  \( \forall l, v, j \) :  \( \tau_{v,j}^{w^{l}} = (\sum_{o} |c_{o,v}^{\phi,l}|^{2} \tau_{o,j}^{g})^{-1} \) 
10:  \( \forall l, v, j \) :  \( \hat{r}_{v,j}^{w^{l}} = \hat{w}_{v,j}^{l} + \tau_{v,j}^{w^{l}} \sum_{o} c_{o,v}^{\phi,l*}\hat{g}_{o,j}^{l} \) 
11:  \( \forall l, u, l', i, j \) : Compute  \( \rho_{i,j}^{l,u,l'} \)  via (24)
12: for  \( t_{mrf} = 1 \)  to  \( I_{mrf} \)  do
13:    \( \forall u, l', i, j \) : Update  \( \xi_{i,j}^{L^{u,l'},}\xi_{i,j}^{R^{u,l'},}\xi_{i,j}^{T^{u,l'},}\xi_{i,j}^{B^{u,l'}} \)  via (27)
14: end for
15:  \( \forall l, u, l', i, j \) : Update  \( \zeta_{i,j}^{l,u,l'} \)  via (29)
16:  \( \forall l, u, l', i, j, m \) : Update  \( \overline{p}_{m,i,j}^{l,u,l'} \)  and  \( \overleftarrow{p}_{m,i,j}^{l,u,l'} \)  via (31) and (33)
17:  \( \forall l, u, l', i, j, m \) : Compute  \( \chi_{i,j}^{l,u,l'},\bar{\omega}_{k,m,i,j}^{l,u,l'},\bar{\varphi}_{k,m,i,j}' \) , and  \( \bar{\theta}_{k,m,i,j}^{l,u,l'} \)  via (36)
18:  \( \forall l, u, l', i, j \) : Update  \( \hat{w}_{i,j}^{l,u,l'},\hat{\tau}_{i,j}^{w^{l,u,l'},} \) , and  \( h_{i,j}^{l,u,l'}(t_{I}+1) \)  via (37), (38), and (42)
19: if  \( \sum_{l}\left\|\hat{H}^{l}(t_{I}+1)-\hat{H}^{l}(t_{I})\right\|_{F}^{2}\leq T_{out}\sum_{l}\left\|\hat{H}^{l}(t_{I})\right\|_{F}^{2} \) : break end if
20:  \( \forall q: Update\bar{\phi}_{q}\text{ via (54)}
21: Update p̄ via (56)-(59)
22:  \( \forall l: Reconstruct C^{\phi,l}\text{ via (15)}
23: end for
24:  \( \forall u: Compute\hat{\lambda}_{u}\text{ via (21)} \) 
25:  \( \forall l, l', u:Compute\hat{t}_{(l-l')M+uM}\text{ via (46)} \)
```

To construct the sub-dataset $\Theta _ { n } , \mathcal { U } _ { n }$ is initially determined based on the device activity $p _ { \lambda }$ . Then, the transmitted symbols $\mathbf { t } _ { n }$ are generated, with symbols for active devices randomly selected from the predefined alphabet A and those for inactive devices set to zero. Subsequently, received signal ${ \bf Y } _ { n }$ is obtained by transmitting $\mathbf { t } _ { n }$ over a randomly time-varying TSL using the transmission scheme proposed in Sec. II-B. By feeding ${ \bf Y } _ { n }$ into Algorithm 1, the set of estimated active devices $\hat { \mathcal { U } } _ { n }$ , the MMSE estimations $\hat { w } _ { n _ { i , j } } ^ { l , u , l ^ { \prime } }$ and $\hat { h } _ { n _ { i , j } } ^ { l , u , l ^ { \prime } }$ , and the corresponding estimation uncertainties $\hat { \tau } _ { n _ { i , j } } ^ { w ^ { l , u , l ^ { \prime } } }$ and $\hat { \tau } _ { n _ { i , j } } ^ { h ^ { l , u , l ^ { \prime } } }$ are obtained. Following the preprocessing module, $\check { \mathbf { I } } _ { c _ { n } } ^ { l , u }$ is derived for $u \ \in \ { \mathcal { U } } _ { n } \cap { \hat { \mathcal { U } } } _ { n }$ and $l ~ = ~ 0 , \ldots , M - 1$ . Furthermore, the one-hot encoding is adopted to represent the true posterior distribution for the transmitted symbols, i.e., $\mathbf { p } _ { t _ { n } } ^ { l , \bar { u } } \ =$ $[ \mathbb { I } \{ t _ { n _ { l + u M } } = a _ { 1 } \} , \cdot \cdot \cdot , \mathbb { I } \{ t _ { n _ { l + u M } } = a _ { | A | } \} ]$ for $u \in \mathcal { U } _ { n } \cap \hat { \mathcal { U } } _ { n } ,$ and $l = 0 , \ldots , M - 1$ , where $t _ { n _ { l + u M } }$ denotes the $( l + u M )$ -th element of $\mathbf { t } _ { n }$

The CNN, parameterized by weights ϱ, defines the non-linear function $f ( \cdot ; \varrho )$ , which maps $\check { \mathbf { I } } _ { c _ { n } } ^ { l , u }$ to the estimated posterior distribution $\hat { \mathbf { p } } _ { t _ { n } } ^ { l , u }$ for the transmitted symbol $t _ { n _ { l + u M } }$ i.e.,

$$
\hat {\mathbf {p}} _ {t _ {n}} ^ {l, u} = f (\check {\mathbf {I}} _ {c _ {n}} ^ {l, u}; \boldsymbol {\varrho}).\tag{60}
$$

To optimize the weights of CNN, the cross entropy is utilized as the loss function, i.e.,

$$
\varrho^ {*} = \arg \min _ {\varrho} \mathrm{E} [ - \sum_ {m} p _ {t _ {n _ {m}}} ^ {l, u} \log \hat {p} _ {t _ {n _ {m}}} ^ {l, u} ],\tag{61}
$$

where $p _ { t _ { n m } } ^ { l , u }$ and $\hat { p } _ { t _ { n m } } ^ { l , u }$ are the m-th element of $\mathbf { p } _ { t _ { n } } ^ { l , u }$ and $\hat { \mathbf { p } } _ { t _ { n } } ^ { l , u }$ , respectively, and the expectation is calculated over Θ. In the simulations, the weights are updated iteratively using the Adam optimizer [41]. During each iteration, only a small batch of elements from Θ are adopted to calculate the expectation in (61).

3) Testing Phase: In this phase, the received signal Y is firstly processed by Algorithm 1, yielding outputs U<sup>ˆ</sup>, $\hat { w } _ { i , j } ^ { l , u , l ^ { \prime } }$ $\hat { h } _ { i , j } ^ { l , u , l ^ { \prime } } , \hat { \tau } _ { i , j } ^ { w ^ { l , u , l ^ { \prime } } }$ , and $\hat { \tau } _ { i , j } ^ { h ^ { l , u , l ^ { \prime } } }$ . Subsequently, $\check { \mathbf { I } } _ { c } ^ { l , u }$ is constructed for $u \in \ddot { \mathcal { U } }$ and $l = 0 , \ldots , M - 1$ , which is then fed into the trained CNN to get the estimated posterior distribution $\hat { \mathbf { p } } _ { t } ^ { l , u }$ for the transmitted symbol $t _ { l + u M }$ . Finally, the detection of symbol $t _ { l + u M }$ is performed by choosing $\hat { t } _ { l + u M } = a _ { m ^ { * } }$ with

$$
m ^ {*} = \arg \max _ {m} \hat {p} _ {t _ {m}} ^ {l, u}.\tag{62}
$$

Further, the estimated effective channel is refined by the more precise data symbols, as given by

$$
\hat {h} _ {i, j} ^ {\hat {l}, u, (\hat {l} - l) _ {M}} = \hat {w} _ {i, j} ^ {\hat {l}, u, (\hat {l} - l) _ {M}} / \hat {t} _ {l + u M}.\tag{63}
$$

## B. Architecture of MRF-MP-GAMP-CNN

As illustrated in Fig. 4, the proposed MRF-MP-GAMP-CNN framework comprises three main modules. Initially, the MRF-MP-GAMP module produces the set of estimated active devices, and the posterior means and variances for W and H of active devices. Subsequently, these outputs are combined in the preprocessing module to form the input for the CNN module. This module leveraging statistical information to improve symbol detection, involves a convolutional layer, batch normalization, and the ReLU activation function as its foundational elements. Additionally, residual learning [42] is incorporated to facilitate the optimization for CNN weights.

![](images/b95f8a665efed62aff33c82fe257102c397d73847a40e142c5ac0739e8ac5bb1.jpg)  
Fig. 4. The architecture of MRF-MP-GAMP-CNN.

The output layer employs a Softmax function to estimate the posterior distribution of the data symbols. Finally, the refined data symbols and effective channel are represented by (62) and (63), respectively. It is worth noting that this model utilizes a complex neural network [43], which defines the operations in the complex plane, such as complex convolution. Unlike traditional methods, this approach allows the algorithm to process complex numbers directly, eliminating the need to convert input signals into the real domain.

## C. Practical Deployment Considerations

1) Impact on Satellite Payload: The proposed receiver structure, despite its iterative nature, can be accelerated using modern hardware like GPUs and FPGAs, which offer high computational performance with minimal physical footprint. Advances in miniaturization allow powerful units to be integrated into satellites without significantly increasing payload mass. Furthermore, the hardware can be scaled according to mission requirements, with fewer processing units for lower communication demands and more for higher demands.

2) Power Consumption: Power consumption is critical for LEO satellites with limited onboard resources. While GPUs and FPGAs offer computational advantages, they also introduce power considerations. However, modern versions are energy-efficient, and power management techniques like dynamic voltage and frequency scaling (DVFS) [44] can reduce power usage during low-demand periods. Low-power FPGAs designed for space applications could further minimize power consumption. Another factor mitigating power concerns is that, in practice, the data from active devices may be sent over $k Q$ frames, where $k \in \mathbb N$ . Once the device states (active or inactive) are identified after the first Q frames, the remaining $( k - 1 ) Q$ frames are only used for joint channel estimation and symbol detection for active devices. In this case, the received signal and spreading code of the active devices are input into the MRF-MP-GAMP-CNN, which then performs computations only for the active devices, rather than for all potential devices. This optimization ensures that the full computational power is not required throughout the entire transmission, helping to conserve energy.

TABLE I  
SIMULATION PARAMETERS

<table><tr><td>Parameter</td><td>Values</td></tr><tr><td>Operating band</td><td>S-band</td></tr><tr><td>Power delay profile</td><td>NTN-TDL-D</td></tr><tr><td>Modulation Scheme</td><td>4NPAM</td></tr><tr><td>Frame size (M, N)</td><td>(16, 7)</td></tr><tr><td>Subcarrier spacing Δf</td><td>30 kHz</td></tr><tr><td>Orbit altitude</td><td>600 km</td></tr><tr><td>Spot beam radius</td><td>128 km</td></tr><tr><td>Minimum elevation angle</td><td>30°</td></tr><tr><td>Differential delay</td><td>[0, 699] μs</td></tr><tr><td>Doppler shift</td><td>[-41, 41] kHz</td></tr><tr><td>Zenith angle</td><td>[-π/2, π/2)</td></tr><tr><td>Azimuth angle</td><td>[0, 2π)</td></tr><tr><td>Rician factor</td><td>11.707 dB</td></tr></table>

3) Feasibility of Integration With Existing Satellite Infrastructure: As indicated in [21] and [22], current 3GPP NTN protocols do not fully support IoT devices without GNSS, while this is a focus of ongoing standardization efforts. Fortunately, only minor changes to satellite infrastructure are needed, such as extending CP length to exceed maximum differential delay and adding ISFFT and SFFT modules to support OTFS-based transmissions. Regarding the integration of the proposed algorithm, especially given the ongoing evolution of satellite technology. Many modern LEO satellite platforms already support advanced onboard processing, including hardware-accelerated systems.

Overall, while challenges related to payload, power consumption, and integration exist, they are manageable with current technology and design optimizations. The proposed system is scalable and suitable for future satellite deployments supporting remote IoT applications.

## V. NUMERICAL RESULTS

This section presents simulation results to demonstrate the effectiveness of the proposed algorithms. We consider a typical random access scenario in the non-terrestrial networks without GNSS, where $U = 4 0$ potential devices are randomly distributed within the coverage area of the satellite. This area is defined as a circle with the radius of 128 km. The satellite is equipped with $4 \times 4 ~ \mathrm { U P A }$ and the device activity is set as $p _ { \lambda } ~ = ~ 0 . 1$ unless otherwise specified. The power delay profile of TSL follows the NTN-TDL-D [20]. The nonnegative pulse amplitude modulation (NPAM) is adopted to alleviate the phase ambiguity problem, which has been applied broadly in the non-coherent communications [45]. Since large-scale propagation effects vary over relatively long distances, we assume that these effects can be effectively compensated [18]. The main parameters are summarized in Table I. In addition, the elements of each device’s spreading code follow the i.i.d. Gaussian distributions, i.e., $C _ { u , q } [ k , l ] \sim$ $\begin{array} { r } { { \mathcal { C N } } ( 0 , \frac { 1 } { Q N } ) } \end{array}$ . The received signal-to-noise ratio is defined as $\begin{array} { r l r } { \mathrm { S N R } } & { { } = } & { 1 0 \log _ { 1 0 } \frac { \sum _ { l = 0 } ^ { M - 1 } \| { \bf R } ^ { l } \| _ { F } ^ { 2 } } { Q M N N _ { a } \sigma ^ { 2 } } } \end{array}$ . For the MRF-MP-GAMP-CNN, datasets are generated with 8,000 samples for training, 2,000 for validation, and 2,000 for testing. The CNN architecture consists of 8 residual blocks and the Adam optimizer [41] is utilized to update the weights at a learning rate of 0.0001 and a batch size of 128. All the basic parameters of CNN are given in Table II, where $( \mathcal { C } , \mathcal { W } \times \mathcal { W } )$ indicates that the number of output channels is C and the filter size is $\mathcal { W } \times \mathcal { W }$

TABLE II  
BASIC PARAMETERS OF CNN

<table><tr><td>Layer</td><td>Parameters of filter</td><td>Activation function</td></tr><tr><td>Convolutional layer</td><td>(64, 3 × 3)</td><td>ReLU</td></tr><tr><td>Residual block 1</td><td>(64, 3 × 3)</td><td>ReLU</td></tr><tr><td>Residual block 2</td><td>(64, 3 × 3)</td><td>ReLU</td></tr><tr><td>Residual block 3</td><td>(128, 3 × 3)</td><td>ReLU</td></tr><tr><td>Residual block 4</td><td>(128, 3 × 3)</td><td>ReLU</td></tr><tr><td>Residual block 5</td><td>(256, 3 × 3)</td><td>ReLU</td></tr><tr><td>Residual block 6</td><td>(256, 3 × 3)</td><td>ReLU</td></tr><tr><td>Residual block 7</td><td>(512, 3 × 3)</td><td>ReLU</td></tr><tr><td>Residual block 8</td><td>(512, 3 × 3)</td><td>ReLU</td></tr><tr><td>Average pooling</td><td>(512, N × NyNz)</td><td></td></tr><tr><td>Output layer</td><td>(|A|,)</td><td>Softmax</td></tr></table>

![](images/1d0c7c1db78500466441daf589473cdaca15adc1f82551aa861a50f7e2b3e8cf.jpg)  
$\mathrm { F i g . } \ 5 .$ The convergence of MRF-MP-GAMP, where $\mathrm { S N R \ = \ 2 \ d B }$ and $Q = 8 .$

The activity error rate (AER), normalized mean-squarederror (NMSE), and symbol error rate (SER) are adopted as metrics for device identification, channel estimation, and symbol detection, respectively, given by AER = $\begin{array} { r } { \frac { 1 } { U } \sum _ { u = 0 } ^ { \tilde { U _ { - 1 } } } \Bigl | \lambda _ { u } - \hat { \lambda } _ { u } \Bigr | , \ : \mathrm { N M S E } = \frac { \sum _ { l = 0 } ^ { M - \tilde { 1 } } \bigl \| \boldsymbol { \mathrm { \\tilde { H } } } ^ { \tilde { l } } - \boldsymbol { \hat { \mathrm { H } } } ^ { l } \bigr \| _ { \mathrm { F } } ^ { 2 } } { \sum _ { l = 0 } ^ { M - 1 } \mathopen { } \mathclose \bgroup \left\| \boldsymbol { \mathrm { H } } ^ { l } \aftergroup \egroup \right\| _ { \mathrm { F } } ^ { 2 } } } \end{array}$ , and $\operatorname { S E R } =$ $\begin{array} { r } { \frac { 1 } { U M } \sum _ { i = 0 } ^ { U \dot { M } - 1 } \mathbb { I } \{ t _ { i } \stackrel { . } { \neq } \hat { t } _ { i } \} } \end{array}$ , where we assume inactive devices transmit zero for computing the SER. The two-phase OTFS scheme is adopted for performance comparison, incorporating three benchmarks. The first benchmark, ConvSBL-GAMP+MP, utilizes the ConvSBL-GAMP [29] for JDICE, followed by symbol detection using the MP algorithm [31]. The second, GMMV-AMP+GAMP, employs the GMMV-AMP [14] for similar purposes, with symbol detection conducted via the GAMP algorithm [37]. The third, Oracle-LMMSE, leverages perfect channel state information to detect data symbols using the LMMSE equalizer [46]. We evaluate the proposed algorithms in two distinct scenarios: (i) The on-grid case, where the fractional Doppler ${ \tilde { k } } _ { i , u } \ = \ 0 ;$ , does not involve the extra phase rotation. (ii) The off-grid case, where $\tilde { k } _ { i , u } \in \left( - \frac { 1 } { 2 } , \frac { 1 } { 2 } \right]$ , requires to update the phase rotation by the proposed algorithm. Note that conventional algorithms are not directly applicable to multi-frame transmission scenarios affected by fractional Doppler shifts, and thus they are evaluated solely in the on-grid case.

Fig. 5 shows the convergence of the proposed MRF-MP-GAMP, which plots NMSE versus the number of iterations at SNR = 2 dB and $Q = 8 .$ This figure also illustrates the impact of varying the number of BGM components K on the algorithms performance. It is observed that the proposed algorithms tends to be stable after approximately 100 iterations, and its convergence rate appears to be relatively insensitive to changes in K. Besides, the marginal gain can be achieved by increasing K from 1 to 2. However, increasing K to 4 results in performance degradation, likely due to overfitting effects associated with a larger K. Based on these observations, subsequent simulations are conducted with K = 2 and the number of iterations $\mathcal { T } _ { \mathrm { o u t } } = 1 5 0$

![](images/b08bb15ee384288fc451ef7c0083fc1e09c2ec5c774a42535eb915966d5f25b6.jpg)

(a) Channel estimation performance.  
![](images/e7363f45812b491d0fa940afc87787185ba0efd6c4fda69bcdcfdd40a0df405e.jpg)  
(b) Symbol detection performance,  
Fig. 6. Performance comparison among different schemes given different number of frames, where SNR = 2 dB.  
Fig. 7. Performance comparison among different schemes given different SNR values, where $Q = 8 .$  
(b) Symbol detection performance.

(a) Channel estimation performance.  
![](images/628d07f798577b622e3e3d869d131a7675e6afa059c9257ee92dcddd9bd5acd9.jpg)

Fig. 6 illustrates the influence of the number of frames $Q$ on the performance of the proposed algorithms, presenting both NMSE and SER as functions of Q. Notably, the single-frame transmission scheme $\mathbf { \Phi } \left( Q \ \mathbf { \Phi } = \ 1 \right)$ performs inadequately in scenarios with large differential delay and Doppler shift. In the on-grid case, as $Q$ increases, it is observed that the NMSE and SER of all the schemes continually decrease, and the proposed algorithms always perform much better than the benchmarks. This indicates the effectiveness the proposed multi-frame transmission scheme and the JDICESD algorithms. For example, at $Q = 1 2$ , the SER of the MRF-MP-GAMP is lower than 0.01 and is one-fifth that of the

![](images/f29cd8566cbe1b6423eef0c749745bf0539d172e406d0cd962bf1e59c9328915.jpg)

ConvSBL-GAMP+MP; the NMSE of the MRF-MP-GAMP is about 0.5 and 2 dB lower than the ConvSBL-GAMP+MP and GMMV-AMP+GAMP, respectively. Additionally, the MRF-MP-GAMP-CNN benefits from further exploiting statistical information, achieving additional gains over its counterparts. In the off-grid case, while increased $Q$ values initially reduce NMSE and SER for proposed algorithms approximately up to $Q = 1 2$ , further increases in $Q$ degrade performance due to the rising number of unknown phase rotations, which pose a significant estimation challenge. In practical communications, smaller $Q$ values are preferred to maintain the quasi-static properties of the channel in the delay-Doppler domain. Despite performance declines, the MRF-MP-GAMP-CNN still outperforms the Oracle-LMMSE in scenarios where $6 \leq Q \leq 1 8$ In subsequent simulations, we will fix $Q \ = \ 8$ to ensure performance and computational efficiency.

Fig. 7 depicts the performance of various algorithms in terms of NMSE and SER as functions of SNR. It is observed that the proposed algorithms significantly outperform the benchmarks in the on-grid case. Specifically, Fig. 7(a) shows that at 0 dB SNR, the proposed MRF-MP-GAMP improves upon ConvSBL-GAMP+MP and GMMV-AMP+GAMP by approximately 1.2 dB and 2.2 dB in NMSE, respectively;

![](images/68c32156e547e90122a3062fe4b2add12a825bf41d85c60f4d6a15fed8bf5cfe.jpg)

(a) Channel estimation performance.  
![](images/9845c93e52402a61f5c17233ec7c80fb320b8d5829fc84ffb2956e27ea299837.jpg)  
(b) Symbol detection performance.  
Fig. 8. Performance comparison among different schemes given different device activities, where SNR = 2 dB and Q = 8.

Fig. 7(b) reveals that at an SER of 0.01, MRF-MP-GAMP surpasses Oracle-LMMSE by about 2 dB in terms of SNR. Conventional schemes that operate separately have high error floors for SER, limiting their ability to support a large number of devices. In contrast, the proposed algorithms, benefited by JDICESD design, exhibit robust performance. Furthermore, Fig. 7 indicates that in the offgrid case, the NMSE for MRF-MP-GAMP is lower than that for on-grid GMMV-AMP+GAMP and comparable to on-grid ConvSBL-GAMP+MP. Additionally, the SER for off-grid MRF-MP-GAMP is lower than that of both GMMV-AMP+GAMP and ConvSBL-GAMP+MP when the SNR exceeds -2 dB, validating the effectiveness of the proposed scheme for LEO satellite-based uplink transmission in the presence of large differential delay and Doppler shift. Moreover, the SER for off-grid MRF-MP-GAMP-CNN outperforms Oracle-LMMSE at SNRs above -2 dB, which demonstrates the capability of the CNN-enhanced symbol detector.

Fig. 8 plots the NMSE and SER as the functions of the device activity, given SNR = 2 dB. It is observed that the ongrid MRF-MP-GAMP-CNN achieves the best performance. Notably, the off-grid MRF-MP-GAMP-CNN outperforms the three on-grid benchmarks when device activity exceeds 0.1, which indicates the proposed schemes are capable of supporting more active devices access. Note that the performance of all the schemes deteriorates obviously when the device activity increases. This degradation is primarily due to the limited size of the receiving antenna array, which results in decreased spatial separation as the number of active devices grows. Consequently, inter-user interference intensifies in the spatial domain, further impacting performance.

![](images/86bead04ed47f2dc72ba82c326570c66568537d92b76ca154589630cecdd9fd7.jpg)  
SNR (dB)

(a) Device identification performance under different SNR values, where pλ = 0.1.  
![](images/67474a8cf372ae0ec958068a64ba274de5a3f147758435362d26c8fa9092292b.jpg)  
(b) Device identification performance under different deivce activities, where SNR = 2 dB.  
Fig. 9. Performance comparison for device identification among different schemes.

Finally, we show the performance comparison for device identification across various schemes in Fig. 9, which plots the AER versus SNR and device activity, respectively. It is observed that the on-grid MRF-MP-GAMP and MRF-MP-GAMP-CNN deliver the best performance. Notably, when device activity exceeds 0.1, the off-grid MRF-MP-GAMP achieves performance comparable to that of the on-grid ConvSBL-GAMP+MP. This demonstrates the effectiveness of the proposed schemes.

## VI. CONCLUSION

This paper investigated grant-free random access tailored for LEO satellite communications in the absence of GNSS assistance. Exploiting the quasi-static property of the channel in the delay-Doppler domain, we proposed a spreading-based multi-frame OTFS transmission scheme to handle the large differential delay and Doppler shift. Then, the MP-based algorithm was designed for joint device identification, channel estimation, and signal detection, which is capable of eliminating the inter-user and inter-carrier interference and exploiting the 3D sparsity of the channel in the delay-Doppler-angle domain. Additionally, based on the statistical information provided by the receiver, the CNN detector was incorporated to improve the symbol detection performance for active devices. Simulation results demonstrated that the proposed multi-frame transmission scheme enhances system performance, and the designed algorithms outperform the conventional methods significantly in terms of the device identification, channel estimation, and symbol detection.

## APPENDIX A PROOF OF PROPOSITION 1

We firstly focus on the input-output relationship for the single-input single-out (SISO), and hence omit the index of devices and antennas. The relationship for MIMO can be extended directly. According to (1)-(5), we can derive the I/O in the time-frequency domain as

$$
\begin{array}{l} Y _ {q} ^ {\mathrm{TF}} [ n, m ] \\ \quad = A _ {g _ {r x}, r} (t, f) \mid_ {t = (n + q N) T _ {\mathrm{sym}}, f = m \Delta f} \\ \quad = \sum_ {q ^ {\prime} = 0} ^ {Q - 1} \sum_ {n ^ {\prime} = 0} ^ {N - 1} \sum_ {m ^ {\prime} = 0} ^ {M - 1} X _ {q ^ {\prime}} ^ {\mathrm{TF}} [ n ^ {\prime}, m ^ {\prime} ] H _ {q, n, m, q ^ {\prime}} [ n ^ {\prime}, m ^ {\prime} ], \end{array}\tag{64}
$$

where

$$
\begin{array}{l} H _ {q, n, m, q ^ {\prime}} \left[ n ^ {\prime}, m ^ {\prime} \right] \\ = \sum_ {i = 1} ^ {P} h _ {i} e ^ {\bar {\jmath} 2 \pi m ^ {\prime} \Delta f \left(\left[ (n - n ^ {\prime}) + \left(q - q ^ {\prime}\right) _ {N} \right] T _ {\text {sym}} - \tau_ {i}\right)} e ^ {\bar {\jmath} 2 \pi \left(m - m ^ {\prime}\right) \Delta f T _ {\text {sym}}} \\ \times A _ {g _ {r x}, g _ {t x}} \left(\left[ (n - n ^ {\prime}) + \left(q - q ^ {\prime}\right) _ {N} \right] T _ {\text {sym}} - \tau_ {i}, (m - m ^ {\prime}) \Delta f - \nu_ {i}\right) \\ \times e ^ {\bar {\jmath} 2 \pi \nu_ {i} \left((n + q N) T _ {\text {sym}} - \tau_ {i}\right)}. \end{array} \tag {65}
$$

Since the $T _ { \mathrm { c p } } > \tau _ { i }$ and the adoption of rectangular waveform, $A _ { g _ { r x } , g _ { t x } } ( [ ( \boldsymbol { n } - \boldsymbol { n ^ { \prime } } ) + ( \boldsymbol { q } - \boldsymbol { q ^ { \prime } } ) _ { N } ] T _ { \mathrm { s y m } } - \tau _ { i } , ( \boldsymbol { m } - \boldsymbol { m ^ { \prime } } ) \Delta f - \nu _ { i } ) \neq$ 0 only if $n = n ^ { \prime }$ and $q = q ^ { \prime }$ , i.e., there is no inter-symbol and inter-frame interference. Then, (64) can be simplified as

$$
Y _ {q} ^ {\mathrm{TF}} [ n, m ] = \sum_ {m ^ {\prime} = 0} ^ {M - 1} X _ {q} ^ {\mathrm{TF}} [ n, m ^ {\prime} ] H _ {q, n, m} [ n, m ^ {\prime} ],\tag{66}
$$

where

$$
\begin{array}{l} H _ {q, n, m} [ n, m ^ {\prime} ] = \frac {1}{T} \sum_ {i = 1} ^ {P} h _ {i} \int_ {T _ {\mathrm{cp}} - \tau_ {i}} ^ {T _ {\mathrm{sym}} - \tau_ {i}} e ^ {\overline {{j}} 2 \pi \nu_ {i} (t + (n + q N) T _ {\mathrm{sym}})} \\ \times e ^ {- \overline {{j}} 2 \pi m \Delta f (t + \tau_ {i} - T _ {\mathrm{cp}})} e ^ {\overline {{j}} 2 \pi m ^ {\prime} \Delta f (t - T _ {\mathrm{cp}})} d t. \end{array}\tag{67}
$$

We denote the length of CP as $M _ { \mathrm { c p } } = T _ { \mathrm { c p } } M \Delta f$ . By substituting (2) and (67) into (66) and then applying the SFFT for $Y _ { q } ^ { \mathrm { T F } } [ \bar { n } , m ]$ , we can get the I/O in the delay-Doppler domain as

$$
Y _ {q} ^ {\mathrm{DD}} [ k, l ]
$$

$$
\begin{array}{l} = \frac {1}{\sqrt {N M}} \sum_ {n = 0} ^ {N - 1} \sum_ {m = 0} ^ {M - 1} Y _ {q} ^ {\mathrm{TF}} [ n, m ] e ^ {\bar {\jmath} 2 \pi \left(\frac {m l}{M} - \frac {n k}{N}\right)} \\ \stackrel {(a)} {=} \frac {1}{N M ^ {2}} \sum_ {i = 1} ^ {P} h _ {i} \sum_ {k ^ {\prime}} \sum_ {l ^ {\prime}} X _ {q} ^ {\mathrm{DD}} [ k ^ {\prime}, l ^ {\prime} ] \sum_ {p = M _ {\mathrm{cp}} - (l _ {i} + b _ {i} M)} ^ {M + M _ {\mathrm{cp}} - 1 - (l _ {i} + b _ {i} M)} \\ \mathcal {J} ^ {\bar {\jmath} 2 \pi \tilde {k} _ {i q}} e ^ {\bar {\jmath} 2 \pi \frac {p (k _ {i} + \tilde {k} _ {i} + d _ {i} N)}{(M + M _ {\mathrm{cp}}) N}} \sum_ {m = 0} ^ {M - 1} e ^ {- \bar {\jmath} 2 \pi \frac {m (p - l + (l _ {i} + b _ {i} M) - M _ {\mathrm{cp}})}{M}} \\ \sum_ {m ^ {\prime} = 0} ^ {M - 1} e ^ {\bar {\jmath} 2 \pi \frac {m ^ {\prime} (p - l ^ {\prime} - M _ {\mathrm{cp}})}{M}} \sum_ {n = 0} ^ {N - 1} e ^ {- \bar {\jmath} 2 \pi \frac {n (k - k ^ {\prime} - k _ {i} - \tilde {k} _ {i} - d _ {i} N)}{N}} \\ = \frac {1}{\sqrt {N}} \sum_ {i = 1} ^ {P} h _ {i} \sum_ {k ^ {\prime}} \sum_ {l ^ {\prime}} X _ {q} ^ {\mathrm{DD}} [ k ^ {\prime}, l ^ {\prime} ] \Pi_ {N} (k - k ^ {\prime} - k _ {i} - \tilde {k} _ {i}) \\ \sum_ {p = M _ {\mathrm{cp}} - (l _ {i} + b _ {i} M)} ^ {M + M _ {\mathrm{cp}} - 1 - (l _ {i} + b _ {i} M)} e ^ {\bar {\jmath} 2 \pi \frac {p (k _ {i} + \tilde {k} _ {i} + d _ {i} N)}{(M + M _ {\mathrm{cp}}) N}} \delta ((p - l ^ {\prime} - M _ {\mathrm{cp}}) _ {M}) \\ \times \delta ((p - l + l _ {i} + b _ {i} M - M _ {\mathrm{cp}}) _ {M}) e ^ {\bar {\jmath} 2 \pi \tilde {k} _ {i q}} \\ = \frac {1}{\sqrt {N}} \sum_ {i = 1} ^ {P} h _ {i} \sum_ {k ^ {\prime}} \sum_ {l ^ {\prime}} X _ {q} ^ {\mathrm{DD}} [ \langle k - k ^ {\prime} \rangle_ {N}, (l - l ^ {\prime}) _ {M} ] e ^ {\bar {\jmath} 2 \pi \tilde {k} _ {i q}} \\ \times \Pi_ {N} (k ^ {\prime} - k _ {i} - \tilde {k} _ {i}) e ^ {\bar {\jmath} 2 \pi \frac {(k _ {i} + \tilde {k} _ {i} + d _ {i} N)}{(M + M _ {\mathrm{cp}}) N}} (M _ {\mathrm{cp}} + l - l _ {i} - b _ {i} M) \\ = \sum_ {l ^ {\prime} = 0} ^ {M - 1} \sum_ {k ^ {\prime} = \lceil - N / 2 \rceil} ^ {\lceil N / 2 \rceil - 1} H ^ {\mathrm{DD}} [ k ^ {\prime}, l ^ {\prime}, l ] \phi_ {q} [ l ^ {\prime} ] \\ \times X _ {q} ^ {\mathrm{DD}} [ \langle k - k ^ {\prime} \rangle_ {N}, (l - l ^ {\prime}) _ {M} ], \end{array}\tag{68}
$$

where (a) is obtained by utilizing (7) and $\phi _ { q } [ l ^ { \prime } ]$ has the similar form as (10). Let $\bar { h } _ { i } = \stackrel { \cdot } { h } _ { i } e ^ { \bar { \jmath } 2 \pi \nu _ { i } ( \bar { M } _ { \mathrm { c p } } T _ { s } - \tau _ { i } ) }$ , and then we have

$$
\begin{array}{r l r} & & {H ^ {\mathrm{DD}} \left[ k ^ {\prime}, l ^ {\prime}, l \right] = \frac {1}{\sqrt {N}} \sum_ {i = 1} ^ {P} \bar {h} _ {i} e ^ {\bar {\jmath} 2 \pi \nu_ {i} l T _ {s}} \delta \left(l ^ {\prime} T _ {\mathrm{s}} - (\tau_ {i}) _ {T}\right)} \\ & & {\times \Pi_ {N} (k ^ {\prime} - N T _ {\mathrm{sym}} \nu_ {i}).} \end{array}\tag{69}
$$

Multiplying (69) by the antenna phase rotation $e ^ { \bar { \jmath } \pi n _ { z } \Theta _ { u } ^ { z } }$ and $e ^ { \bar { \jmath } \pi n _ { y } \tilde { \Theta } _ { u } ^ { \bar { y } } }$ , we get the result in Proposition 1.

## REFERENCES

[1] B. Shen, Y. Wu, W. Zhang, S. Chatzinotas, and B. Ottersten, “Joint device identification, channel estimation, and signal detection for LEO satellite-enabled random access,” in Proc. IEEE Global Commun. Conf., Kuala Lumpur, Malaysia, Dec. 2023, pp. 679–684.

[2] Y. Mehmood, F. Ahmad, I. Yaqoob, A. Adnane, M. Imran, and S. Guizani, “Internet-of-Things-based smart cities: Recent advances and challenges,” IEEE Commun. Mag., vol. 55, no. 9, pp. 16–24, Sep. 2017.

[3] M. De Sanctis, E. Cianca, G. Araniti, I. Bisio, and R. Prasad, “Satellite communications supporting Internet of Remote Things,” IEEE Internet Things J., vol. 3, no. 1, pp. 113–123, Feb. 2016.

[4] J. Jiao, S. Wu, R. Lu, and Q. Zhang, “Massive access in space-based Internet of Things: Challenges, opportunities, and future directions,” IEEE Wireless Commun., vol. 28, no. 5, pp. 118–125, Oct. 2021.

[5] X. Lin, S. Cioni, G. Charbit, N. Chuberre, S. Hellsten, and J. Boutillon, “On the path to 6G: Embracing the next wave of low earth orbit satellite access,” IEEE Commun. Mag., vol. 59, no. 12, pp. 36–42, Dec. 2021.

[6] S. Liu et al., “LEO satellite constellations for 5G and beyond: How will they reshape vertical domains?” IEEE Commun. Mag., vol. 59, no. 7, pp. 30–36, Jul. 2021.

[7] J. Choi, J. Ding, N.-P. Le, and Z. Ding, “Grant-free random access in machine-type communication: Approaches and challenges,” IEEE Wireless Commun., vol. 29, no. 1, pp. 151–158, Feb. 2022.

[8] L. Liu, E. G. Larsson, W. Yu, P. Popovski, C. Stefanovic, and E. de Carvalh, “Sparse signal processing for grant-free massive connectivity: A future paradigm for random access protocols in the Internet of Things,” IEEE Signal Process. Mag., vol. 35, no. 5, pp. 88–99, Sep. 2018.

[9] Z. Chen and W. Yu, “Massive device activity detection by approximate message passing,” in Proc. IEEE Int. Conf. Acoust., Speech Signal Process. (ICASSP), New Orleans, LA, USA, Mar. 2017, pp. 3514–3518.

[10] Z. Chen, F. Sohrabi, and W. Yu, “Sparse activity detection for massive connectivity,” IEEE Trans. Signal Process., vol. 66, no. 7, pp. 1890–1904, Apr. 2018.

[11] L. Liu and W. Yu, “Massive connectivity with massive MIMO—Part I: Device activity detection and channel estimation,” IEEE Trans. Signal Process., vol. 66, no. 11, pp. 2933–2946, Jun. 2018.

[12] Y. Zhang, Q. Guo, Z. Wang, J. Xi, and N. Wu, “Block sparse Bayesian learning based joint user activity detection and channel estimation for grant-free NOMA systems,” IEEE Trans. Veh. Technol., vol. 67, no. 10, pp. 9631–9640, Oct. 2018.

[13] X. Shao, X. Chen, and R. Jia, “A dimension reduction-based joint activity detection and channel estimation algorithm for massive access,” IEEE Trans. Signal Process., vol. 68, pp. 420–435, 2020.

[14] M. Ke, Z. Gao, Y. Wu, X. Gao, and R. Schober, “Compressive sensingbased adaptive active user detection and channel estimation: Massive access meets massive MIMO,” IEEE Trans. Signal Process., vol. 68, pp. 764–779, 2020.

[15] G. Sun et al., “Massive grant-free OFDMA with timing and frequency offsets,” IEEE Trans. Wireless Commun., vol. 21, no. 5, pp. 3365–3380, May 2022.

[16] S. Jiang, X. Yuan, X. Wang, C. Xu, and W. Yu, “Joint user identification, channel estimation, and signal detection for grant-free NOMA,” IEEE Trans. Wireless Commun., vol. 19, no. 10, pp. 6960–6976, Oct. 2020.

[17] J. Huang, H. Zhang, C. Huang, L. Yang, and W. Zhang, “Noncoherent massive random access for inhomogeneous networks: From message passing to deep learning,” IEEE J. Sel. Areas Commun., vol. 40, no. 5, pp. 1457–1472, May 2022.

[18] L. You, K.-X. Li, J. Wang, X. Gao, X.-G. Xia, and B. Ottersten, “Massive MIMO transmission for LEO satellite communications,” IEEE J. Sel. Areas Commun., vol. 38, no. 8, pp. 1851–1865, Aug. 2020.

[19] Technical Specification Group Radio Access Network; Solutions for NR To Support Non-Terrestrial Networks (NTN) (Release 16), document TR 38.821, V1600, 3GPP, Dec. 2019.

[20] Technical Specification Group Radio Access Network; Study on New Radio (NR) To Support Non-Terrestrial Networks (Release 15), document TR 38.811, V15.4.0, 3GPP, Sep. 2020.

[21] H. Chougrani, S. Kisseleff, W. A. Martins, and S. Chatzinotas, “NB-IoT random access for nonterrestrial networks: Preamble detection and uplink synchronization,” IEEE Internet Things J., vol. 9, no. 16, pp. 14913–14927, Aug. 2022.

[22] Y. Xu, J. Jiang, D. He, and W. Zhang, “A NB-IoT random access scheme based on change point detection in NTNs,” IEEE Open J. Commun. Soc., vol. 4, pp. 2176–2185, 2023.

[23] M. Ying, X. Chen, and X. Shao, “Exploiting tensor-based Bayesian learning for massive grant-free random access in LEO satellite Internet of Things,” IEEE Trans. Commun., vol. 71, no. 2, pp. 1141–1152, Feb. 2023.

[24] C. Guo, X. Chen, J. Yu, and Z. Xu, “Design of joint device and data detection for massive grant-free random access in LEO satellite Internet of Things,” IEEE Internet Things J., vol. 10, no. 8, pp. 7090–7099, Apr. 2023.

[25] Y. Zuo, M. Yue, M. Zhang, S. Li, S. Ni, and X. Yuan, “OFDM-based massive connectivity for LEO satellite Internet of Things,” IEEE Trans. Wireless Commun., vol. 22, no. 11, pp. 8244–8258, Nov. 2023.

[26] Y. Li, S. Chen, and W. Meng, “Asynchronous grant-free massive access with Doppler frequency offset in NTN,” IEEE Wireless Commun. Lett., vol. 13, no. 2, pp. 367–371, Feb. 2024.

[27] S. Cluzel et al., “3GPP NB-IoT coverage extension using LEO satellites,” in Proc. IEEE 87th Veh. Technol. Conf. (VTC Spring), Porto, Portugal, Jun. 2018, pp. 1–5.

[28] Y. Ma, G. Ma, N. Wang, Z. Zhong, J. Yuan, and B. Ai, “Enabling OTFS-TSMA for smart railways mMTC over LEO satellite: A differential Doppler shift perspective,” IEEE Internet Things J., vol. 10, no. 6, pp. 4799–4814, Mar. 2023.

[29] B. Shen, Y. Wu, J. An, C. Xing, L. Zhao, and W. Zhang, “Random access with massive MIMO-OTFS in LEO satellite communications,” IEEE J. Sel. Areas Commun., vol. 40, no. 10, pp. 2865–2881, Oct. 2022.

[30] X. Zhou et al., “Active terminal identification, channel estimation, and signal detection for grant-free NOMA-OTFS in LEO satellite Internet-of-Things,” IEEE Trans. Wireless Commun., vol. 22, no. 4, pp. 2847–2866, Apr. 2023.

[31] P. Raviteja, K. T. Phan, Y. Hong, and E. Viterbo, “Interference cancellation and iterative detection for orthogonal time frequency space modulation,” IEEE Trans. Wireless Commun., vol. 17, no. 10, pp. 6501–6515, Oct. 2018.

[32] X. Wang, W. Shen, C. Xing, J. An, and L. Hanzo, “Joint Bayesian channel estimation and data detection for OTFS systems in LEO satellite communications,” IEEE Trans. Commun., vol. 70, no. 7, pp. 4386–4399, Jul. 2022.

[33] W. Shen, L. Dai, J. An, P. Fan, and R. W. Heath, “Channel estimation for orthogonal time frequency space (OTFS) massive MIMO,” IEEE Trans. Signal Process., vol. 67, no. 16, pp. 4204–4217, Aug. 2019.

[34] D. Shi et al., “Deterministic pilot design and channel estimation for downlink massive MIMO-OTFS systems in presence of the fractional Doppler,” IEEE Trans. Wireless Commun., vol. 20, no. 11, pp. 7151–7165, Nov. 2021.

[35] S.-H. Wu, U. Mitra, and C.-C.-J. Kuo, “Iterative joint channel estimation and multiuser detection for DS-CDMA in frequency-selective fading channels,” IEEE Trans. Signal Process., vol. 56, no. 7, pp. 3261–3277, Jul. 2008.

[36] X. Shao, X. Chen, Y. Qiang, C. Zhong, and Z. Zhang, “Feature-aided adaptive-tuning deep learning for massive device detection,” IEEE J. Sel. Areas Commun., vol. 39, no. 7, pp. 1899–1914, Jul. 2021.

[37] S. Rangan, “Generalized approximate message passing for estimation with random linear mixing,” in Proc. IEEE Int. Symp. Inf. Theory, St. Petersburg, Russia, Jul. 2011, pp. 2168–2172.

[38] J. P. Vila and P. Schniter, “Expectation-maximization Gaussian-mixture approximate message passing,” IEEE Trans. Signal Process., vol. 61, no. 19, pp. 4658–4672, Oct. 2013.

[39] L. You, J. Xiong, D. W. K. Ng, C. Yuen, W. Wang, and X. Gao, “Energy efficiency and spectral efficiency tradeoff in RIS-aided multiuser MIMO uplink transmission,” IEEE Trans. Signal Process., vol. 69, pp. 1407–1421, 2020.

[40] S. Rangan, P. Schniter, A. K. Fletcher, and S. Sarkar, “On the convergence of approximate message passing with arbitrary matrices,” IEEE Trans. Inf. Theory, vol. 65, no. 9, pp. 5339–5351, Sep. 2019.

[41] D. P. Kingma and J. Ba, “Adam: A method for stochastic optimization,” 2014, arXiv:1412.6980.

[42] K. He, X. Zhang, S. Ren, and J. Sun, “Deep residual learning for image recognition,” in Proc. IEEE Conf. Comput. Vis. Pattern Recognit. (CVPR), Las Vegas, NV, USA, Jun. 2016, pp. 770–778.

[43] C. Trabelsi, “Deep complex networks,” in Proc. Int. Conf. Learn. Represent., Vancouver, BC, Canada, Feb. 2018, pp. 1–19.

[44] E. Le Sueur and G. Heiser, “Dynamic voltage and frequency scaling: The laws of diminishing returns,” in Proc. Int. Conf. Power Aware Comput. Syst., 2010, pp. 1–8.

[45] L. Jing, E. De Carvalho, P. Popovski, and À. O. Martínez, “Design and performance analysis of noncoherent detection systems with massive receiver arrays,” IEEE Trans. Signal Process., vol. 64, no. 19, pp. 5000–5010, Oct. 2016.

[46] G. D. Surabhi and A. Chockalingam, “Low-complexity linear equalization for OTFS modulation,” IEEE Commun. Lett., vol. 24, no. 2, pp. 330–334, Feb. 2020.

![](images/86a6038b1164f30ea15916ba14a18f0fe69c17aba8c91ca2c178839e3dc9032d.jpg)

Boxiao Shen (Student Member, IEEE) received the B.E. degree in communication engineering from Chongqing University of Posts and Telecommunications (CQUPT), Chongqing, China, in 2018, and the M.E. degree in communication and information systems from the University of Electronic Science and Technology of China (UESTC), Chengdu, China, in 2021. He is currently pursuing the Ph.D. degree with the Department of Electronic Engineering, Shanghai Jiao Tong University (SJTU). From 2019 to 2021, he was a Visiting Scholar at the Future Network of Intelligence Institute (FNii), The Chinese University of Hong Kong, Shenzhen, China. His research interests include satellite communications, integrated sensing and communications, and the application of artificial intelligence on wireless communications.

![](images/b7522d54e6e959f943ac90d6e0de1799a68dc3ebadf7b1d2d5e8f5b5138dc3f5.jpg)

Yongpeng Wu (Senior Member, IEEE) received the B.S. degree in telecommunication engineering from Wuhan University, Wuhan, China, in July 2007, and the Ph.D. degree in communication and signal processing with the National Mobile Communications Research Laboratory, Southeast University, Nanjing, China, in November 2013.

He is currently a Professor with the Department of Electronic Engineering, Shanghai Jiao Tong University, China. Previously, he was Senior Research Fellow with the Institute for Communications Engi-

neering, Technical University of Munich, Germany, and the Humboldt Research Fellow and the Senior Research Fellow with the Institute for Digital Communications, University Erlangen-N¨urnberg, Germany. During the Ph.D. studies, he conducted cooperative research at the Department of Electrical Engineering, Missouri University of Science and Technology, USA. His research interests include massive MIMO/MIMO systems, massive machine type communication, physical layer security, and signal processing for wireless communications.

Dr. Wu was a recipient of the IEEE Student Travel Grants for IEEE International Conference on Communications (ICC) in 2010, the Alexander von Humboldt Fellowship in 2014, the Travel Grants for IEEE Communication Theory Workshop in 2016, the Excellent Doctoral Thesis Awards of China Communications Society in 2016, the Exemplary Editor Award of IEEE COMMUNICATION LETTERS in 2017, the Young Elite Scientist Sponsorship Program by CAST in 2017, and the Excellent Youth Science Fund Project of National Natural Science Foundation of China in 2021. He has been the Symposium Chair of various conferences, including Globecom, ICC, VTC, and PIMRC. He has been the Lead Guest Editor of IEEE JOURNAL OF SELECTED TOPICS IN SIGNAL PROCESSING, IEEE JOURNAL ON SELECTED AREAS IN COMMUNICATIONS, and IEEE WIRELESS COMMUNICATIONS. He was an Editor of IEEE TRANSACTIONS ON COMMUNICATIONS and IEEE COMMUNICATIONS LETTERS. He is currently an Editor of IEEE WIRELESS COMMUNICATIONS.

![](images/460368a9d2a5b6c381a5f182b7003005bd53e5aa32e38f69d8007dbee2b81edd.jpg)

Wenjun Zhang (Fellow, IEEE) received the B.S., M.S., and Ph.D. degrees in electronic engineering from Shanghai Jiao Tong University, Shanghai, China, in 1984, 1987, and 1989, respectively. After three years’ working as an Engineer with Philips, Nuremberg, Germany, he went back to his Alma Mater in 1993, and became a Full Professor of electronic engineering in 1995. He was one of the main contributors of Chinese DTTB Standard (DTMB) issued in 2006. He is the Chief Scientist of Chinese Digital TV Engineering Research Centre (NERC-

DTV), an industry/government consortium in DTV technology research and standardization, and the Director of the Cooperative MediaNet Innovation Center (CMIC), an excellence research cluster affirmed by Chinese Government. He holds 142 patents and published 110 papers in international journals and conferences. His main research interests include video coding and wireless transmission, multimedia semantic analysis, and broadcast/broadband network convergence.

![](images/2de23f5436914b9ae9dd4cfc8a491db21059a28a5c58c773cc3adef4d357acf2.jpg)

Symeon Chatzinotas (Fellow, IEEE) received the M.Eng. degree in telecommunications from the Aristotle University of Thessaloniki, Greece, in 2003, and the M.Sc. and Ph.D. degrees in electronic engineering from the University of Surrey, U.K., in 2006 and 2009, respectively.

He is currently a Full Professor/the Chief Scientist I and the Head of the Research Group SIGCOM, Interdisciplinary Centre for Security, Reliability and Trust, University of Luxembourg. In parallel, he is an Adjunct Professor with the Department of Electronic

Systems, Norwegian University of Science and Technology, an Eminent Scholar at Kyung Hee University, South Korea, and a Collaborating Scholar at the Institute of Informatics and Telecommunications, National Center for Scientific Research “Demokritos.” In the past, he has lectured as a Visiting Professor at the University of Parma, Italy, and contributed in numerous Research and Development Projects for the Institute of Telematics and Informatics, Center of Research and Technology Hellas, and the Mobile Communications Research Group, Center of Communication Systems Research, University of Surrey. He has authored more than 800 technical papers in refereed international journals, conferences, and scientific books. He received numerous awards and recognitions, including the IEEE Fellowship and the IEEE Distinguished Contributions Award. He has served on the Editorial Board of IEEE TRANSACTIONS ON COMMUNICATIONS, IEEE OPEN JOUR-NAL OF VEHICULAR TECHNOLOGY, and the International Journal ofSatellite Communications and Networking.

![](images/cd3492395b9feed57c84e759420d8a5b4c8e67831d470d658b955be67192a808.jpg)

Bj¨orn Ottersten (Fellow, IEEE) received the M.S. degree in electrical engineering and applied physics from Link¨oping University, Link¨oping, Sweden, in 1986, and the Ph.D. degree in electrical engineering from Stanford University, Stanford, CA, USA, in 1990. He has held research positions with the Department of Electrical Engineering, Link¨oping University; the Information Systems Laboratory, Stanford University; Katholieke Universiteit Leuven, Leuven, Belgium; and the University of Luxembourg, Luxembourg. From 1996 to 1997,

he was the Director of research with ArrayComm, Inc., a start-up in San Jose, CA, USA, based on his patented technology. In 1991, he was appointed as a Professor of signal processing with the Royal Institute of Technology (KTH), Stockholm, Sweden. He has been the Head of the Department for Signals, Sensors, and Systems, KTH, and the Dean of the School of Electrical Engineering, KTH. He is the Founding Director of the Interdisciplinary Centre for Security, Reliability and Trust, University of Luxembourg. He is a fellow of EURASIP, AAIA, and the Royal Swedish Academy of Engineering Sciences. He was a recipient of the IEEE Fourier Technical Field Award, the IEEE Signal Processing Society Technical Achievement Award, the EURASIP Group Technical Achievement Award, and European Research Council (ERC) advanced research grant twice. He has co-authored journal papers that received the IEEE Signal Processing Society Best Paper Award in 1993, 2001, 2006, 2013, and 2019, and nine IEEE conference papers best paper awards. He has been a board member of IEEE Signal Processing Society, Swedish Research Council and currently serves of the boards of EURASIP and Swedish Foundation for Strategic Research as well as on the ERC Scientific Council. He has served as the Editor in Chief of EURASIP Signal Processing, and acted on the Editorial Boards of IEEE TRANSACTIONS ON SIGNAL PROCESSING, IEEE SIGNAL PROCESSING MAGAZINE, IEEE OPEN JOURNAL FOR SIGNAL PROCESSING, EURASIP Journal on Advances in Signal Processing, and Foundations and Trends in Signal Processing.
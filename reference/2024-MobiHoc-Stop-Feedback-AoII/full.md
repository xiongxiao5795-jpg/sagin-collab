# Variable-Length Stop-Feedback Coding for Minimum Age of Incorrect Information

Konstantinos Bountrogiannis University of Crete Heraklion, Greece kbountrogiannis@csd.uoc.gr

Ioannis Papoutsidakis University of Bristol Bristol, UK ioannis.papoutsidakis@bristol.ac.uk

Panagiotis Tsakalides   
University of Crete   
Heraklion, Greece   
tsakalid@csd.uoc.gr

Anthony Ephremides University of Maryland College Park, MD, USA etony@umd.edu

George Tzagkarakis   
FORTH   
Heraklion, Greece   
gtzag@ics.forth.gr

## Abstract

The Age of Incorrect Information (AoII) is studied within the context of remote monitoring a Markov source using variable-length stop-feedback (VLSF) coding. Leveraging recent results on the nonasymptotic channel coding rate, we consider sources with small cardinality, where feedback is non-instantaneous as the transmitted information and feedback message have comparable lengths. We focus on the feedback sequence, i.e. the times of feedback transmissions, and derive AoII-optimal and delay-optimal feedback sequences. Our results showcase the impact of the feedback sequence on the AoII, revealing that a lower average delay does not necessarily correspond to a lower average AoII. We discuss the implications of our findings and suggest directions for coding scheme design.

## CCS Concepts

• Networks → Network performance analysis; Network performance modeling; • Mathematics of computing → Coding theory; Information theory; Mathematical optimization.

## Keywords

Age of Incorrect Information (AoII), Finite Blocklength, Feedback Sequence

## ACM Reference Format:

Konstantinos Bountrogiannis, Ioannis Papoutsidakis, Anthony Ephremides, Panagiotis Tsakalides, and George Tzagkarakis. 2024. Variable-Length Stop-Feedback Coding for Minimum Age of Incorrect Information. In The Twentyfifth International Symposium on Theory, Algorithmic Foundations, and Protocol Design for Mobile Networks and Mobile Computing (MOBIHOC '24), October 14–17, 2024, Athens, Greece. ACM, New York, NY, USA, 6 pages. https://doi.org/10.1145/3641512.3690165

## 1 Introduction

A noteworthy portion of the recent literature has been devoted to low-latency communications and their impact on modern applications. Even though the holy grail of this family of problems is the

![](images/7daa57f732ee402181b883d1f35c1e769a1f232da530762893d27f26be888f21.jpg)

This work is licensed under a Creative Commons Attribution International 4.0 License. MobiHoc '24, October 14–17, 2024, Athens, Greece   
© 2024 Copyright held by the owner/author(s).   
ACM ISBN 979-8-4007-0521-2/24/10   
https://doi.org/10.1145/3641512.3690165

delay characterization of a network [2], there are special applications where the timeliness of the data is the main requirement. The increasing list of examples includes autonomous driving, critical infrastructure monitoring, emerging augmented reality network applications, and haptic communications. This aspect of communication is captured by the Age of Information (AoI) metric, which evaluates the freshness of the status updates received at a monitor from a remote source [9]. More specifically, the instantaneous AoI at time t is defined as the difference $t - u _ { t }$ , where $u _ { t }$ is the time-stamp of the most recent update.

Since its introduction, AoI has attracted the interest of researchers and engineers from many fields [20]. Nevertheless, a shortcoming of the conventional AoI metric is that it quantifies the information freshness but omits the dynamics of the data source. For example, consider a source that changes rapidly and another that changes slowly. After some time, the samples generated simultaneously from the two sources will have the same AoI, yet the sample of the rapidly changing source is possibly less useful for decision-making.

This observation led to the proposal of the Age of Incorrect Information (AoII) metric, which is the main focus of this work. AoII is a content-aware metric that measures the time that information at the monitor is incorrect, weighted by the magnitude of this incorrectness as measured by an error function [13]. More precisely, let $g ( X _ { t } , \hat { X _ { t } } )$ denote an error function at time t between the source $X _ { t }$ and its estimation $\hat { X _ { t } }$ at the receiver. Moreover, define the age function,

$$
\Delta _ { t } \triangleq t - h _ { t } ,\tag{1}
$$

where $h _ { t }$ is the last time instant when the error g $( X _ { h _ { t } } , \hat { X _ { h _ { t } } } )$ was zero. The instantaneous AoII at time t is simply the product

$$
\delta _ { t } \triangleq \Delta _ { t } \cdot g ( X _ { t } , \hat { X _ { t } } ) .\tag{2}
$$

An example of the AoII metric is shown in Fig. 1.

The AoII has been studied in a system with a Markov source, a constant transmission delay and a resource constraint in [13], and with task-oriented age functions in [12]. In [3], the setup is extended with HARQ for error correction. In [10], the authors consider the case where the Markov source parameters are unknown. In [5], a system with arbitrarily distributed transmission delay is considered.

The above works assume communication over an erroneous channel, where the probability of error and transmission time are taken as fixed parameters. However, these two parameters are correlated since a lower probability of error requires a longer blocklength.

![](images/4251bbe693e44d065a4162dbfbcdf30e07cbb03ea5e9d1786614fa9b02a2874f.jpg)  
Figure 1: An example where a binary source is sampled and transmitted at every time slot. Successful decodings occur at time slots $d _ { i } , i = 1 , 2 , 3 ,$ whereas the respective samples were generated at slots $s _ { i } = d _ { i } - 1$ . The error describes the mismatch between the source and the received values at the monitor. The AoII measures the time the error has been positive.

Moreover, these parameters are channel- and source-dependent. Combining information-theoretic results and timeliness metrics has been a major challenge since most classical results are asymptotic, assuming infinite blocklength. Recently, non-asymptotic achievability and converse bounds were proved for fixed blocklength codes in [16] and their variable-length counterparts in [17].

Our work analyzes the minimum achievable average AolI in the non-asymptotic regime, where we investigate the impact of feedback time instances for variable-length stop-feedback (VLSF) codes With VLSF coding, information is encoded into a theoretically infinite codeword, which is then segmented into packets. These packets are sequentially transmitted over the channel. Upon receiving a packet, the receiver attempts to decode the information, taking into consideration all previously received packets. Suppose the decoding is successful, meaning that the probability of error is less than or equal to a specified constant e. In that case, the receiver notifies the transmitter with an acknowledgement (ACK) feedback message. Otherwise, a negative acknowledgement (NACK) is sent to request more channel outputs. Noticeably, this communication setting is very similar to hybrid automatic repeat request with incremental redundancy (HARQ-IR).

We consider sources with small cardinality, which implies that the transmitted information and feedback message may have similar lengths. Hence, we assume that feedback is not instantaneous, thus delaying the transmission of additional coding symbols when needed by the decoder. We are interested in optimizing the feedback sequence, i.e. the time slots where decoding occurs and feedback is generated. Essentially, the feedback sequence determines the length of the individual packets that a codeword is segmented into.

To derive optimal feedback sequences, it is necessary to use the probability mass function of the required blocklength for successful decoding. Since there is no closed-form result for VLSF codes, we approximate it. More precisely, we use Monte Carlo methods that simulate variable-length transmissions by calculating a bound on the probability of error and terminating the transmission when the probability of error achieves a threshold e. This method was introduced in [17] for the binary symmetric channel and later iterated for the Gaussian channel in [15]. Our approach works with any preferred probability mass function, but we utilize the approximation for the Gaussian channel since it is a highly important model for wireless communications.

Several works have dealt with variable-length coding with finite blocklength in the context of the AoI metric. Yet, most of them utilize the fixed-blocklength results of [16] in a simple ARQ setting assuming the decoder has perfect knowledge of decoding errors. Examples of such works include [18] which analyzes variable-length codes, the paper [21] that approximates the optimal blocklength for vehicular networks, the paper [19] for multicast networks under energy constraints, and [7] that demonstrates the effect of blocklength on the violation probabilities of delay and peak AoI. Notably, the latter is extended for VLSF coding in [6]. All of the above works assume instantaneous feedback. Moreover, they focus on equi-length packets, with the exception of [6] which also considers the average blocklength in VLSF coding.

Very few papers consider the feedback sequence in retransmission schemes. We note [1], which draws the AoI-optimal feedback sequence for stationary policies with instantaneous feedback. In [14], the presence of feedback incurs a reduction in the number of transmissions, leading to insightful results. Our work differentiates itself by directly considering the feedback delay.

To the best of our knowledge, this is the first work to analyze the AoII with VLSF coding. It is also the first to optimize the AolI with positive feedback delay when monitoring sources with small cardinality. Additionally, this is the first time in the AolI research that the feedback sequence is included as part of the optimization problem.

The main contributions of this paper are summarized as follows:

• The average AoII of a Markov source is studied in a VLSF channel coding scheme, where feedback is considered to have a constant (possibly positive) delay.

• The optimization problem for the feedback sequence is formulated as a Markov decision process (MDP). We develop MDPs for both AolII-optimal and delay-optimal feedback sequences of VLSF codes. As a baseline reference, we also compute the delay-minimal periodic feedback sequences.

• The selected feedback sequences are compared for varying SNR figures. It is demonstrated that a lower average delay does not necessarily correspond to a lower average AoII. On the other hand, the structure of the feedback sequence plays a significant role, exemplified by the surprisingly good performance of the periodic feedback sequences.

In Section 2, the key elements of the system are described. Section 3 presents the mathematical formulation and algorithmic solution of the problem. Numerical results are produced in Section 4 and in Section 5 conclusions are made.

## 2 Problem Definition

## 2.1 Communication model

We consider a discrete-time communication model over a Gaussian channel, where the SNR is denoted by γ. The duration of one time slot is constant and equal to the transmission time of a single coding symbol, i.e. one channel use. The transmitter monitors a data source and samples it at every time slot. Let the sample at time t be denoted with Xt. Note that the samples $X _ { t }$ and $X _ { t ^ { \prime } }$ might be identical, where we say they carry the same information. $\mathrm { A t }$ each time-slot t, the transmitter takes an action yt $\in \{ 0 , 1 \}$ , where $y _ { t } = 0$ denotes the wait action and $y _ { t } = 1$ denotes the transmit action.

We employ variable-length stop-feedback codes, denoted as (l,M,e) VLSF codes, where l is the average blocklength, M is the codebook size, and ε is the average probability of error [17]. More precisely, l is the average number of coding symbols needed for decoding when the decoder makes a decision that can be incorrect with probability e. We assume an incorrect decision outputs a uniformly distributed value over the residual source values.

We focus on the zero-tolerance policy, i.e. transmissions with fresh samples occur as long as the AoII is positive. This policy is a special case of a threshold-based policy where the threshold is equal to zero, and aligns with the results of related works. For example, the works [3, 10, 12, 13] prove that the optimal transmission policies in various systems with resource constraints are threshold-based, where it can be seen that they become the zero-tolerance policies when the resource constraints are taken away.

## 2.2 Feedback Sequence

The transmitter sends a predefined number of codeword symbols before receiving a feedback signal. We refer to this group of symbols as a packet, where the first packet is transmitted before the first feedback signal, and so on. The length of the r-th packet is fixed and equal to $\nu _ { r }$ for all source values. The sequence $\{ \nu _ { r } \}$ is referred to as the feedback sequence, as it specifies the times of feedback transmissions.

Taking into account the transmission time of the feedback signal, an additional delay is incurred which equals a constant $\beta$ number of time slots. A total number of $\nu _ { r } + \beta$ time slots are required for the transmission r-th packet and its feedback reception. If the transmitter decides to transmit, the entire $\nu _ { r }$ symbols must be transmitted without interruptions. Accordingly, $\beta$ time slots are required for the feedback signal after transmitting those $\nu _ { r }$ symbols, where the transmitter must stay idle.

Let $p _ { c } ( m ) \in [ 0 , 1 )$ denote the probability that the decoder stops (succeeds) at the m-th received symbol if decoding is attempted at every symbol. The probability function for the Gaussian channel is estimated according to [15]. When decodings are attempted at each packet, the probability that the decoder succeeds at the r-th packet is

$$
p _ { s } ( r ) \triangleq \sum _ { m = L _ { r - 1 } + 1 } ^ { L _ { r } } \ d p _ { c } ( m ) ,\tag{3}
$$

where $L _ { r } \triangleq \sum _ { i = 1 } ^ { r } \nu _ { i }$ is the total number of symbols received up to the r-th packet. Then, the conditional probability $p ( r ) \in [ 0 , 1 )$ that the decoder succeeds at the r-th packet, given it had failed up to the previous packet is

![](images/05cf10c8d94c0e4d1bbcf09e3f542567c75effc5fb01cf68f496da5b2c3c2258.jpg)  
Figure 2: The symmetric Markov source under consideration.

$$
p ( r ) = \frac { { p } _ { s } ( r ) } { 1 - \sum _ { i = 1 } ^ { r - 1 } { p } _ { s } ( i ) } .\tag{4}
$$

In practical communication systems, the maximum number of packets or channel uses is constrained [8]. We achieve this by requiring the following equality,

$$
\sum _ { i } \nu _ { i } = L ,\tag{5}
$$

where L is the maximum number of coding symbols per sample. As L increases, the probability of successful decoding after receiving all packets approaches 1. For our numerical analysis, we experimentally define L as the maximum number of symbols required for successful decoding in $1 0 ^ { 6 }$ iterations (sample transmissions) of the simulation described in [15].

## 2.3 Source Model

This work focuses on symmetric Markov sources, as illustrated in Figure 2. In this context, $ P ( X _ { t + 1 } = X _ { t } \mid X _ { t } ) = \alpha$ , and $P ( X _ { t + 1 } =$ $x \ | \ X _ { t } ) = \mu \ \forall \ x \ \in \ \left\{ 1 , \ldots , M \right\} \ \backslash \ X _ { t }$ . This model represents the situation where the source changes every Y time slots, where Y is geometrically distributed with parameter $1 - \alpha$ and the source changes uniformly over the residual source values.

Since the cardinality of the source is M, each sample requires k bits for its representation, where

$$
k = \lceil \log _ { 2 } M \rceil .\tag{6}
$$

Let P denote the (single-step) transition probability matrix of the Markov source in Fig. 2,

$$
\begin{array} { r l } { { \underline { { { 1 } } } } } & { { { \underline { { { 2 } } } } } } & { { { \cdots } } } \\ { { { \underline { { { 1 } } } } } } & { { { } } } \\ { { { \mathbf { P } } \triangleq { \begin{array} { l } { { \underline { { { 2 } } } } } \\ { { \cdot } } \\ { { \cdot } } \\ { { \cdot } } \\ { { M } } \end{array} } } } & { { \left( \begin{array} { l l l l } { \alpha } & { \mu } & { { \cdots } } & { { M } } \\ { \mu } & { \alpha } & { \cdots } & { \mu } \\ { \mu } & { \alpha } & { \cdots } & { \mu } \\ { \vdots } & { } & { \ddots } & { \vdots } \\ { \mu } & { \mu } & { \cdots } & { \alpha } \end{array} \right) } } \end{array}\tag{7}
$$

The probability of the t-th step transition from the state i to the state j is given by the (i, j)-th element of $\mathbf { P } ^ { t }$ , denoted by $\mathbf { P } _ { i j } ^ { t }$ . Due to the symmetry of the Markov chain, $\mathbf { P } _ { i j } ^ { t }$ is constant and equal for all $i = j$ and $\mathbf { P } _ { i j } ^ { t }$ is constant and equal for all $i \neq j .$

We assume the following inequality

$$
\mathbf { P } _ { i i } ^ { t } > \mathbf { P } _ { i j } ^ { t } , \quad \forall i \neq j , t \in \mathbb { N } ,\tag{8}
$$

which is equivalent to

$$
\alpha > \mu .\tag{9}
$$

The inequality in (8) implies two important remarks.

![](images/8e0a096fe6c35ef9241a635e81e199ceed3176a9957efb4c3a6c414c207a8c2b.jpg)  
Figure 3: The AoII process in the absence of successful decodings.

REMARK 1. The most likely source value during decoding is the transmitted one. Hence, the transmitter sends only the most recent value of the source. Accordingly, if a NACK is received and the source has changed, the transmitter discards the previous sample and sends the most recent.

REMARK 2. The optimal estimator at the receiver outputs the freshest sample available.

For the error function, we employ an indicator function,

$$
g ( X _ { t } , \hat { X _ { t } } ) = \mathbb { 1 } _ { \{ X _ { t } \neq \hat { X _ { t } } \} } .\tag{10}
$$

This error function penalizes any information mismatch between the source and the monitor equally. This function can also arise by truncating more complex error functions. In this case, some information is sacrificed in exchange for the tractability of the optimization problem.

## 3 Mathematical Formulation

This work aims to optimize the feedback sequence {vr} for the average AoII. A feedback sequence can be represented as an $L -$ length binary sequence, with a 1 at the j-th position indicating feedback after the reception of the j-th symbol. Hence, the brute force method for finding the optimal feedback sequence scales in $O ( 2 ^ { L } )$ . To address this, we utilize an MDP formulation. We assume that an ACK always corresponds to decoding the transmitted value. In practice, this assumption approximates the solution for an € that is near zero and allows for simpler mathematical derivations. We define an MDP for AoII-optimal and then derive an MDP for delay-optimal feedback sequences. Further details are available in the extended manuscript [4].

It can be shown that the AoI process is influenced only by successful decodings, while at all other time slots, it progresses as the Markov chain in Fig. 3. In addition, only decodings of correct values decrease the AolI. Thus, the optimization problem pertains to the minimization of the time elapsed from the initiation of a transmission until the next successful decoding of a correct value.

In the context of the optimization problem, since the transmitter cannot initiate a new transmission during feedback transmission, an additional penalty is paid, which is the average AolI between the time of the previous correct value decoding and the subsequent feedback reception. This penalty can be computed utilizing the Markov chain in Fig. 3. Since the feedback delay is equal to $\beta ,$ it suffices to constrict the length of the Markov chain up to state numbered as $\beta .$ Let B denote the $\left( \beta + 1 \right) \times \left( \beta + 1 \right)$ transition matrix of this Markov chain. The additional penalty due to the feedback

delay equals

$$
d _ { \mathrm { f e e d b a c k } } = \sum _ { t = 1 } ^ { \beta } \sum _ { \delta = 1 } ^ { t } \delta \cdot \mathbf { B } _ { 0 \delta } ^ { t } .\tag{11}
$$

DEFINITION 1 (AOII-OPTIMAL FEEDBACK SEQUENCE MDP). The process is an infinite-horizon average-cost MDP, defined as follows.

• The state of the MDP at time t is the variable set $S _ { t } = ( d _ { t } , b _ { t } , l _ { t } ) \in$ $s ,$ where $d _ { t }$ is the time spent transmitting without successful decoding, $b _ { t }$ is the total number of symbols sent for the current sample and $l _ { t }$ is the number of symbols sent since the last feedback.

• The actions $f _ { t } \in \mathcal { F }$ , where the action space $\mathcal { F } = \{ 0 , 1 \}$ specifies whether feedback is generated $\scriptstyle ( f _ { t } = 1 )$ or not (ft=0).

• The cost of state St i $s c ( S _ { t } ) = d _ { t } + d _ { f e e d b a c k } .$

• The transition probability function $\breve { P } ( S _ { t + 1 } \mid S _ { t } , f _ { t } )$ is defined as

$$
P ( ( d _ { t } + 1 , b _ { t } + 1 , l _ { t } + 1 ) | ( d _ { t } , b _ { t } , l _ { t } ) , 0 ) = 1 ,
$$

$$
\begin{array} { r l } & { P ( ( d _ { t } + \beta , b _ { t } , 0 ) | ( d _ { t } , b _ { t } , l _ { t } ) , 1 ) = ( 1 - \gamma ( b _ { t } ) ) \mathbf { P } _ { i i } ^ { l _ { t } + \beta } , } \\ & { P ( ( d _ { t } + \beta , 0 , 0 ) | ( d _ { t } , b _ { t } , l _ { t } ) , 1 ) = p ( b _ { t } ) ( 1 - \mathbf { P } _ { i i } ^ { l _ { t } } ) + ( 1 - p ( b _ { t } ) ) ( 1 - \mathbf { P } _ { i i } ^ { l _ { t } + \beta } ) , } \\ & { P ( ( 0 , 0 , 0 ) | ( d _ { t } , b _ { t } , l _ { t } ) , 1 ) = p ( b _ { t } ) \mathbf { P } _ { i i } ^ { l _ { t } } . } \end{array}
$$

Concerning the delay-optimal MDP, we track the transmission time of a single sample. That is, we penalize the time spent until decoding when packets are transmitted without discarding the old sample for a fresher one. For this reason, we do not penalize the delay incurred by the feedback of a previous sample transmission. It can be seen that the delay-optimal MDP is a special case of the AoII-optimal MDP, as follows.

DEFINITION 2 (DELAY-OPTIMAL FEEDBACK SEQUENCE MDP). The MDP is similar to the AoII-optimal MDP (Def. 1), with the exception that $\mathbf { P } _ { i i } ^ { l } \doteq 1 \forall l \in \mathbb { N }$ and $d _ { f e e d b a c k } \doteq 0$

Notice that the MDPs in Def. 1 and Def. 2 are unichain, i.e. there exists a single recurrent class. Hence, by [11, Thm. 6.5.2], the optimal actions can be found by solving the corresponding Bellman equations, which can be performed iteratively with the relative value iteration (RVI) algorithm [11].

Since the RVI encompasses multiple iterations over the state space, it is important to discuss the computational effort due to the matrix power operations. Firstly, the operation $\mathbf { B } ^ { t } , t = 1 , . . . , \beta$ is commonly easy to compute since B is $( \beta + 1 ) \times ( \beta + 1 )$ and $\beta$ is typically a small figure. On the other hand, the computation of $\mathbf { P } ^ { l }$ $l = 1 , \ldots , L + \beta$ can be very expensive as P is $2 ^ { k } \times 2 ^ { k }$ To tackle this issue, we develop an efficient version of this operation. The main idea is to split the source states into two groups: the first contains only the current source state, and the second contains the rest. Due to the symmetry of the source model, we do not lose any information by considering the transitions between those two groups. To this end, define the simplified transition matrix

$$
\mathcal { P } \triangleq \left( \begin{array} { l l } { \alpha } & { 1 - \alpha } \\ { \mu } & { 1 - \mu } \end{array} \right) ,\tag{12}
$$

and notice that $\mathbf { P } _ { i i } ^ { s } = \mathcal { P } _ { 1 1 } ^ { s }$ for any power s, reducing dramatically the computational complexity of the power operator.

Having derived the optimal feedback policy for each $( d _ { t } , b _ { t } , l _ { t } )$ MDP state, we shall extract the feedback sequence $\{ \nu _ { r } \}$ . To this end, beginning at the state (0, 0, 0), we transit to the next state based on the feedback policy assuming that the source does not change and the decoding fails. This process is repeated until a state with parameter $b _ { t } = L$ is reached. The algorithm is detailed in the extended version of the paper [4].

![](images/62b27d25f2787dda7b2aa780664d27457537864f1efbb5b3e602dff4e2cb1055.jpg)  
Figure 4: AoII as a function of SNR for $\beta = 1$ and $k = 1 0$ bits.

![](images/37662991a3b7008f890e5458c860ea8883d251e954d1e824dec28deccadc9360.jpg)  
Figure 5: AoII as a function of SNR for $\beta = 1$ and $k = 1 0 0$ bits.

Lastly, as a baseline reference, we compare the above feedback sequences with a minimum-delay periodic feedback sequence. A periodic feedback sequence has the property that $\nu _ { r } = \nu ^ { \prime } \forall r .$ Due to the periodic property, the brute force method scales in $O ( L )$ , so an exact solution is easy to find.

DEFINITION 3 (MINIMUM-DELAY PERIODIC FEEDBACK SEQUENCE). Feedback is transmitted periodically, i.e $\nu _ { r } = \nu ^ { \prime } \forall r ,$ where

$$
\nu ^ { \prime } = \underset { \nu \in \{ 1 , \ldots , L \} } { \mathrm { a r g m i n } } \sum _ { r = 1 } ^ { \lceil \frac { L } { \nu } \rceil } r ( \nu + \beta ) p _ { s } ( r ) ,\tag{13}
$$

with the convention that $\begin{array} { r } { \ p _ { s } ( r ) = \sum _ { m = L _ { r - 1 } + 1 } ^ { L } \ p _ { c } ( m ) \ f o r r > \frac { L } { \nu } } \end{array}$

The last sentence in Def. 3 implies that when L is not divisible by v, the transmitter stops transmitting the final packet at the L-th symbol, whilst feedback is generated when the period ends at the $L _ { r - 1 } + \nu$ slot. Thus, the constraint on the maximum number of transmitted symbols per sample applies without limiting the search space to the periods that divide L.

![](images/3804697453414c4ac2a01d7f60a64a93050e93b3baca1d8fe1562d2f79a86bc7.jpg)  
Figure 6: Delay as a function of SNR for $\beta = 1$ and $k = 1 0$ bits.

![](images/3b7cd41311c53af05974e721153b06048a0bd9b7abfb301d97f2c3c61c3e6c37.jpg)  
Figure 7: Delay as a function of SNR for $\beta = 1$ and $k = 1 0 0$ bits.

## 4 Numerical Results

In this section, numerical results are obtained by performing 1000 Monte Carlo experiments of horizon equal to $T = 1 0 ^ { 5 }$ . The chosen parameters for the experiments are α = 0.995, k ∈ {10, 100} (bits), average probability of error $\epsilon = 1 0 ^ { - 3 }$ , feedback delay $\beta = 1$ , and SNR $\gamma \in \{ 0 , 5 , 1 0 , 1 5 , 2 0 \}$ (dB). More results are reported in [4]. Note that α is seemingly large because each time slot equals the transmission time of one coding symbol, which is typically very short. Figures 4-5 illustrate the average AoII for $k = 1 0$ and $k = 1 0 0$ respectively, and Figures 6-7 illustrate the corresponding delay.

We observe that the delay-optimal and AolI optimal feedback sequences do not coincide, while their performance difference increases with k. Notably, the delay-optimal feedback does not always perform better than the conventional periodic feedback. This is apparent for $k = 1 0 0$ and $\gamma < 1 0 . \mathrm { A }$ potential explanation for this can be given by examining the feedback sequences, shown in Fig. 8 for $\gamma \in \{ 0 , 5 , 1 5 \}$ . We conjecture that since decisions are made only after the reception of feedback, the content of a sufficiently long packet becomes obsolete with a high probability before it is attempted to be decoded, while the transmitter does not have the chance to discard the obsolete sample early. However, this is not the case in high SNRs or small sources because packets are generally short.

![](images/08463ab6455cd69eb0534372af55b1e4bd1ec7c7502c5093f388a3fe1d2d6f48.jpg)  
Figure 8: Feedback sequences for k = 100. A spike at the m-th symbol indicates that feedback is generated after its reception.

## 5 Conclusions

This paper focuses on the minimization of the AoII using VLSF coding, where we studied the role of the time instances of feedback generation, i.e. the feedback sequence, when feedback delay is positive. Assuming a Markov source, we formulated the problem as an MDP and derived AoII-optimal and delay-optimal feedback sequences. As a baseline reference, we employed delay-minimal periodic feedback sequences. Numerical results illustrate that delayoptimality does not necessarily imply AoII-optimality. Significantly, periodic feedback sequences perform consistently close to the AoIoptimal. In contrast, the delay-optimal sequences may deviate substantially, showing that the structure of the feedback sequence plays a significant role as it allows the scheduler to not only stop the transmission early but also make a new decision. Following this observation, future work could explore efficient methods for deriving AoII-minimal periodic sequences. Notably, periodic feedback is easy to implement in general networks, rendering it attractive for various applications.

## Acknowledgments

This work was partially funded by the project POLAR (FORTH Synergy Grant 2021) and by the European Union – NextGenerationEU under the framework of the National Recovery and Resilience Plan Greece 2.0, grant (Project: Smart Cities, TAEDR-0536642), and partially by the Engineering and Physical Sciences Research Council (EP/L016656/1) and the University of Bristol.

## References

[1] A. Arafa, K. Banawan, K. G. Seddik, and H. V. Poor. 2019. On Timely Channel Coding with Hybrid ARQ. In 2019 IEEE GLOBECOM. 1-6. https://doi.org/10. 1109/GLOBECOM38437.2019.9013381

[2] D. Bertsekas and R. Gallager. 1992. Data Networks (2nd Ed.). Prentice-Hall, Inc., USA.

[3] K. Bountrogiannis, A. Ephremides, P. Tsakalides, and G. Tzagkarakis. 2023. Age of Incorrect Information With Hybrid ARQ Under a Resource Constraint for N-ary Symmetric Markov Sources. arXiv:2303.18128 (2023).

[4] K. Bountrogiannis, I. Papoutsidakis, A. Ephremides, P. Tsakalides, and G. Tzagkarakis. 2024. Variable-Length Stop-Feedback Coding for Minimum Age of Incorrect Information. arXiv:2404.01276 (2024)

[5] Y. Chen and A. Ephremides. 2023. Analysis of Age of Incorrect Information Under Generic Transmission Delay. In IEEE INFOCOM 2023 (INFOCOM WKSHPS) 1-8. https://doi.org/10.1109/INFOCOMWKSHPS57453.2023.10225853

[6] R. Devassy, G. Durisi, G. C. Ferrante, O. Simeone, and E. Uysal. 2019. Reliable Transmission of Short Packets Through Queues and Noisy Channels Under Latency and Peak-Age Violation Guarantees. IEEE J. Sel. Areas Commun. 37, 4 (2019), 721-734. https://doi.org/10.1109/JSAC.2019.2898760

[7] R. Devassy, G. Durisi, G. C. Ferrante, O. Simeone, and E. Uysal-Biyikoglu. 2018. Delay and Peak-Age Violation Probability in Short-Packet Transmissions. In 2018 IEEE ISIT. 2471-2475. https://doi.org/10.1109/ISIT.2018.8437671

[8] A. Ahmed et al. 2021. Hybrid Automatic Repeat Request (HARQ) in Wireless Communications Systems and Standards: A Contemporary Survey. IEEE Commun Surv. Tutor. 23, 4 (2021), 2711-2752. https://doi.org/10.1109/COMST.2021.3094401

[9] S. Kaul, R. Yates, and M. Gruteser. 2012. Real-time status: How often should one update?. In 2012 Proc. IEEE INFOCOM. 2731-2735. https://doi.org/10.1109/ INFCOM.2012.6195689

[10] S. Kriouile and M. Assaad. 2022. Minimizing the Age of Incorrect Information for Unknown Markovian Source. arXiv:2210.09681 (2022).

[11] V. Krishnamurthy. 2016. Partially Observed Markov Decision Processes: From Filtering to Controlled Sensing. Cambridge University Press. https://doi.org/10. 1017/CBO9781316471104

[12] A. Maatouk, M. Assaad, and A. Ephremides. 2022. Semantics-Empowered Communications Through the Age of Incorrect Information. In IEEE ICC 2022. 3995–4000. https://doi.org/10.1109/ICC45855.2022.9838737

[13] A. Maatouk, S. Kriouile, M. Assaad, and A. Ephremides. 2020. The Age of Incorrect Information: A New Performance Metric for Status Updates. IEEE/ACM Trans. Netw. 28, 5 (2020), 2215-2228. https://doi.org/10.1109/TNET.2020.3005549

[14] A. Munari and L. Badia. 2022. The Role of Feedback in AoI Optimization Under Limited Transmission Opportunities. In IEEE GLOBECOM 2022. 1972-1977. https: //doi.org/10.1109/GLOBECOM48099.2022.10001535

[15] I. Papoutsidakis, R. J. Piechocki, and A. Doufexi. 2024. An Achievability Bound for Variable-Length Stop-Feedback Coding over the Gaussian Channel. arXiv:2403.14360 (2024).

[16] Y. Polyanskiy, H. V. Poor, and S. Verdu. 2010. Channel Coding Rate in the Finite Blocklength Regime. IEEE Trans. Inf. Theory 56, 5 (May 2010), 2307–2359.

[17] Y. Polyanskiy, H. V. Poor, and S. Verdu. 2011. Feedback in the Non-Asymptotic Regime. IEEE Trans. Inf. Theory 57, 8 (2011), 4903–4925. https://doi.org/10.1109/ TIT.2011.2158476

[18] H. Sac, T. Bacinoglu, E. Uysal-Biyikoglu, and G. Durisi. 2018. Age-Optimal Channel Coding Blocklength for an M/G/1 Queue with HARQ. In 2018 IEEE SPAWC. 1-5. https://doi.org/10.1109/SPAWC.2018.8445909

[19] M. Xie, J. Gong, X. Jia, and X. Ma. 2021. Age and Energy Tradeoff for Multicast Networks With Short Packet Transmissions. IEEE Trans. Commun. 69, 9 (2021), 6106-6119. https://doi.org/10.1109/TCOMM.2021.3092758

[20] R. D. Yates, Y. Sun, D. R. Brown, S. K. Kaul, E. Modiano, and S. Ulukus. 2021. Age of Information: An Introduction and Survey. IEEE 7. Sel. Areas Commun. 39, 5 (2021), 1183-1210. https://doi.org/10.1109/JSAC.2021.3065072

[21] B. Yu, Y. Cai, D. Wu, and Z. Xiang. 2020. Average Age of Information in Short Packet Based Machine Type Communication. IEEE Trans. Veh. Technol. 69, 9 (2020), 10306-10319. https://doi.org/10.1109/TVT.2020.3004828
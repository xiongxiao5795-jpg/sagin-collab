# Evaluating SCHC Under Intermittent Connectivity: Insights From Satellite IoT

Rodrigo Munoz-Lara , Graduate Student Member, IEEE, Marcos D´ıaz , Senior Member, IEEE, and Sandra Cespedes´ , Senior Member, IEEE

Abstract—Low-power wide area network (LPWAN) technologies have accelerated the growth of the Internet of Things (IoT) by enabling low-power operation and wide area coverage for constrained devices. However, limitations such as small maximum transfer unit (MTU) sizes and a lack of fragmentation support restrict the use of standard IP-based protocols. The static context header compression and fragmentation (SCHC) standard addresses these constraints, allowing the transmission of large packets, including $\mathbf { I P v 6 } ,$ over LPWANs. Nonetheless, SCHC faces performance challenges in networks with long delays and intermittent connectivity, such as Direct-to-Satellite IoT (DtS-IoT), where devices connect directly to sparse low Earth orbit (LEO) satellite constellations. This work analyzes SCHC confirmed delivery modes under delay- and disruptionprone conditions. We introduce a model that estimates the total packet transfer delay and the energy consumption of three SCHC acknowledgment mechanisms used in reliable fragmentation, including the recently added Compound ACK procedure. The model is validated in a LoRaWAN-based DtS-IoT scenario that integrates satellite visibility forecasts for the Swarm constellation, SCHC profile parameters for LoRaWAN (RFC 9011), and realistic link characteristics such as frame loss rate (FLR) and time-on-air for LoRa and LR-FHSS modulations. Our results identify the acknowledgment mechanism with the shortest transmission time and quantify its impact on energy usage. The model and validation approach support the choice of the most energy-eficient SCHC fragmentation mode for constrained IoT devices operating under intermittent connectivity, helping advance sustainable DtS-IoT deployments.

Index Terms—Compound ACK, intermittent connectivity, lowpower wide area network (LPWAN), reliable delivery, satellite Internet of Things (IoT), static context header compression and fragmentation (SCHC).

## NOMENCLATURE

L Packet size (bytes). $T$ Total tiles in the packet (excludes final tile in all-1).

Received 27 January 2026; revised 31 March 2026; accepted 15 April 2026. Date of publication 30 April 2026; date of current version 9 July 2026. This work was supported in part by the Natural Sciences and Engineering Research Council of Canada (NSERC) under Discovery Grant RGPIN-2024- 05730, in part by the Agencia Nacional de Investigacion y Desarrollo de´ Chile (ANID) Basal under Grant CIA250006, in part by ANID-ANILLO under Grant ATE220057, and in part by ANID-FONDEF IDeA under Grant ID23I10360. The work of Rodrigo Munoz-Lara was supported by the ANID Chile (Becas/Doctorado Nacional) under Grant 21221482. (Corresponding author: Sandra C´espedes.)

Rodrigo Munoz-Lara is with the Department of Electrical Engineering, Universidad de Chile, Santiago 8370451, Chile, and also with the School of Computer Science and Telecommunications, Universidad Diego Portales, Santiago 8370191, Chile.

Marcos D´ıaz is with the Department of Electrical Engineering, Universidad de Chile, Santiago 8370451, Chile.

Sandra Cespedes is with the Department of Computer Science and Software´ Engineering, Concordia University, Montreal, QC H3G 1M8, Canada (e-mail: sandra.cespedes@concordia.ca).

Digital Object Identifier 10.1109/JIOT.2026.3689441

S Tile size (bytes). $W$ Number of SCHC windows in the packet. $t _ { w }$ Tiles per SCHC window (profile specific). $t _ { f }$ Tiles per regular fragment (MTU specific). $m _ { i } ^ { \mathrm { w i n } }$ Full regular fragments in window i. $n _ { i } ^ { \mathrm { w i n } }$ Partial regular fragments in window i. $\rho _ { i } ^ { \mathrm { w i n } }$ Tiles in the partial fragment of window i. $R _ { i } ^ { \mathrm { w i n } }$ Retransmission windows for window i. $\tau _ { W } ^ { \mathrm { w i n } }$ Transmission time of all transmission windows. $\tau _ { R } ^ { \mathrm { w i n } }$ Transmission time of all retransmission windows. $m _ { i } ^ { \mathrm { s e s } }$ Full regular fragments in window i. $n _ { i } ^ { \mathrm { { p r e v } } }$ Previous partial fragments in window i. $n _ { i } ^ { \mathrm { { \dot { s u b } } } }$ Subsequent partial fragments in window i. $\rho _ { i } ^ { \mathrm { { \dot { p r e v } } } }$ Tiles in the previous partial fragment of window i. $\rho _ { i } ^ { \mathrm { s u b } }$ Tiles in the subsequent partial fragment of window i. $R _ { i } ^ { \mathrm { s e s } }$ Retransmission windows for window i. $\boldsymbol { R } _ { i } ^ { \mathrm { c o m p } }$ Retransmission windows for window i (compound). $\tau _ { W } ^ { \mathrm { s e s } }$ Transmission time of all transmission windows. $\tau _ { R } ^ { \mathrm { s e s } }$ Transmission time of all retransmission windows $\tau _ { R } ^ { \mathrm { { ^ { c o m p } } } }$ Transmission time of all retransmission windows (compound). $\tau _ { \mathrm { f r f } }$ Transmission time of a full regular fragment. $\tau _ { \mathrm { p r f } }$ Transmission time of a partial regular fragment. $\tau _ { \mathrm { a c k r e q } }$ Transmission time of an ACK-REQ message. $\tau _ { \mathrm { a l l 1 } }$ Transmission time of an all-1 fragment. $D ^ { \mathrm { w i n } }$ Packet transfer delay per-window ACK (no disruptions). $D _ { \mathrm { i n t } } ^ { \mathrm { w i n } }$ Packet transfer delay per-window ACK (with disruptions). $D ^ { \mathrm { s e s } }$ Packet transfer delay session-end ACK (no disruptions). $D _ { \mathrm { i n t } } ^ { \mathrm { s e s } }$ Packet transfer delay session-end ACK (with disruptions). $D ^ { \mathrm { c o m p } }$ Packet transfer delay session-end Compound ACK (no disruptions). $D _ { \mathrm { i n t } } ^ { \mathrm { c o m p } }$ Packet transfer delay session-end Compound ACK (with disruptions).

## I. INTRODUCTION

L <sup>OW-POWER</sup> <sup>wide</sup> <sup>area</sup> <sup>network</sup> <sup>(LPWAN)</sup> <sup>technologies</sup>like LoRaWAN, NB-Internet of Things (IoT), and Sigfox have driven the expansion of IoT applications, thanks to their low energy use (enabling years of autonomy), broad coverage, and support for high device density. However, these benefits come with tradeofs: LPWAN devices typically lack endto-end IP reachability, maximum transfer units (MTUs) are limited to a few dozen bytes, and fragmentation is not natively supported. As a result, running standard IoT protocols such as MQTT, CoAP, ICMP, and IPv6 on end devices is nontrivial.

The Internet Engineering Task Force (IETF) developed a standard framework called SCHC [1] to compress and fragment protocol headers from IPv6, UDP, and CoAP for transmission over LPWAN. Subsequent specifications broadened SCHC profiles to specific access technologies, including LoRaWAN [2], and introduced the Compound ACK procedure to reduce downlink messages in challenged networks [3]. In 2023, a new working group was created to extend the benefits of SCHC beyond LPWAN, including low-power devices such as zero-energy/scavenging devices, other upper layer protocols and access technologies, and deployments that operate under delays and disruptions.

Among such emerging deployments, networks that experience frequent disruptions are particularly relevant in IoT. Disruptions may occur when an end device traverses a tunnel or loses line of sight to a gateway due to terrain (e.g., hills or ridges). A prominent case is Direct-to-Satellite IoT (DtS-IoT), where devices communicate directly with LEO satellites without terrestrial relays [4]. With sparse constellations and short visibility windows, links between IoT nodes and the infrastructure are frequently interrupted.

SCHC has demonstrated clear value in IoT networks by enabling IPv6/UDP/CoAP over LPWAN and thus interoperability with IP networks [1], [2]. What remains uncertain is SCHC’s behavior—and that of its reliability mechanisms—when IoT deployments face long delays, intermittent connectivity, or both [5]. This gap leads to two practical limitations examined in this work. First, there is no model that quantifies packet transfer delay and the deviceside energy cost of SCHC sessions when connectivity is intermittent or delays are long. Because SCHC relies on acknowledgments for correct reassembly, short or infrequent contacts can further amplify delay. Second, disruptions can cause SCHC timers to expire, wasting contact opportunities and increasing energy use on constrained devices; repeated expirations may ultimately abort sessions. Although SCHC includes both compression and fragmentation, this work focuses exclusively on fragmentation due to its direct impact on delay and energy.

In our preliminary results presented in [6], we introduced an initial model to estimate packet transfer delays for SCHC over DtS-IoT. In this work, we generalize those models to links prone to interruptions or delays, making them applicable across access technologies. The contributions are twofold: 1) generalizable models to quantify the packet transfer delay and energy consumption introduced by SCHC acknowledgment mechanisms (including Compound ACK [3]) when fragmentation is used over links prone to interruptions or delays and 2) an exhaustive evaluation to identify the acknowledgment mechanism that minimizes transfer delay using a LoRa-based DtS-IoT scenario as a representative use case. Our findings show how the choice of acknowledgment mechanism, the link conditions, and the available MTU sizes shape the resulting delay and energy cost. The analysis highlights which mechanisms are better suited to intermittently connected environments and clarifies the conditions under which their performance diverges.

![](images/7160c62196871ae80ac23e4773a799c709a136cd8840430dacc85fb89f6a91c8.jpg)  
Fig. 1. Compressed IPv6 packet encapsulated in an SCHC packet, then divided into tiles, and grouped into windows (sender side).

The remainder of this article is organized as follows. Section II presents background on SCHC and related work on IPv6 over LPWAN and IoT under delay/disruptions. Section III details the problem of using SCHC with intermittent connectivity. Section IV describes the transfer delay and energy models. Section V reports numerical evaluation results.

## II. RELATED WORK

This section briefly reviews the SCHC standard fragmentation operation, summarizes ongoing IETF eforts, and reviews related work that addresses packet transfer delays in terrestrial IoT and in scenarios with communications prone to interruptions or delays.

## A. Background

The SCHC framework is defined in RFC 8724 [1]. It is an adaptation layer between a network-layer protocol such as IPv6 and a data link layer, particularly for LPWAN technologies. SCHC comprises two sublayers: compression and fragmentation.

First, the IPv6 packet is compressed using fixed rules; the compression sublayer delivers an SCHC packet (i.e., a compressed IPv6 packet). If the size of the SCHC packet is less than or equal to the LPWAN MTU, it is transmitted without fragmentation; otherwise, the packet is delivered to the fragmentation sublayer.

In the fragmentation sublayer, an SCHC packet is split into fixed-size tiles grouped into windows (see Fig. 1). Tiles are carried in SCHC regular fragments (hereafter, regular fragments). ACK-on-Error is one of SCHC’s reliable fragmentation modes. After the sender finishes sending a window’s tiles, the receiver sends feedback only if some tiles are missing; otherwise, no feedback is sent. This mode provides reliability with limited downlink trafic and is the recommended choice in several SCHC profiles [2], [7], [8]. The three mechanisms below, illustrated in Fig. 2, specify when the receiver sends that feedback.

![](images/2bd8f776b0d79b82ab1f4ad98b7a48f6d095f69e545ec06bdd43fdf19e9dec6c.jpg)  
Fig. 2. Acknowledgment mechanisms in the SCHC standard. (a) Per-window ACK. (b) Session-end ACK. (c) Session-end with Compound ACK.

ACK at the End of Each Window: The receiver sends feedback immediately after each window completes [1].

ACK for Each Window at the End of the Session: The sender proceeds with transmission of window i+1 without waiting for the feedback of window i. The receiver defers feedback until the end of the session and then sends one feedback message per window [1].

Compound ACK: The receiver aggregates per-window feed back into a single message sent at session end [3].

Within the IETF, the SCHC Working Group is extending SCHC beyond LPWA networks as defined in RFC 8724, with specifications for operation over various underlying layers (e.g., UDP tunnels, IP, PPP, and Ethernet) and for upper layer protocols such as CoAP and ESP. In this context, a recent Internet-Draft [5] explores how SCHC can support low-power and zero-energy devices under delayor disruption-tolerant conditions, signaling growing interest in intermittent-connectivity scenarios. Similarly, the growing interest in exploring the deployment of IP networks on the surfaces of celestial bodies, such as the Moon or Mars, led to the recent creation of the TIPTOP (Taking IP To Other Planets) working group [9].

## B. State of the Art

Evaluating SCHC in intermittent or long-delay settings is relatively recent, so the literature remains limited. In such environments, latency depends both on protocol behavior (e.g., fragmentation/ACK policy) and on contact modeling (i.e., visibility windows between end device and the network) that determines transmission opportunities. To provide a structured overview, this section organizes prior work along two axes: 1) studies that evaluate the performance of SCHC fragmentation mechanisms and 2) studies that model latency in disrupted scenarios without specifically using SCHC.

1) Performance of SCHC Fragmentation Mechanism: Most prior work on SCHC fragmentation has focused on continuously connected LPWAN settings. Moons et al. [10] ofer an early comparison between SCHC and 6LoWPAN, looking at overhead and the number of fragments needed for fixed packet sizes. The analysis is simulation-based, yet it sets the stage for later evaluations that dive deeper into mode selection and parameter tuning. Aguilar et al. [11] compare SCHC fragmentation modes and make the tradeofs explicit: the No-ACK mode minimizes channel occupancy and delay and achieves the highest goodput, but it provides no reliability; ACK-Always and ACK-on-Error attain similar delay to No-ACK, with ACK-on-Error typically delivering higher goodput. A follow-up model [12] quantifies the cost of acknowledgments and shows how tile size and window size strongly influence channel usage. Together, these results point to the importance of choosing feedback frequency and granularity in line with the link budget and trafic profile. Munoz-Lara et al. [13] provide an empirical study with a channel-occupancy eficiency model for SCHC over LoRaWAN that accounts for time-on-air, spreading factor, and message loss probability, and then compares model predictions against real measurements. Aguilar et al. [14] later present a performance evaluation of SCHC over Sigfox, with emphasis on the ACK-on-Error mode. They analyze transfer times and the number of uplink and downlink transmissions, showing that even small payload changes can substantially shift completion time, particularly when duty-cycle constraints are relaxed.

Across these studies, connectivity is assumed to be available on demand. What remains less understood is how the timing of feedback (per-window, end-of-session, or aggregated as Compound ACK), window sizing, and retransmissions interact with intermittent contacts and long round-trip times.

2) Latency Models in Scenarios with Disruptions: Beyond SCHC, latency under disrupted, store-and-forward operation has been examined in the context of satellite IoT. Heine et al. [15] develop an end-to-end latency model for LEO constellations that separates propagation, processing, and store-and-forward components and validate it with simulations and measurements on the Swarm system. Their results show wide variability—from seconds to hours—driven largely by satellite availability and access to ground infrastructure, which makes strict low-latency targets dificult to meet with current deployments. Adreadis et al. [16] study LEO connectivity for remote IoT deployments without terrestrial coverage, focusing on store-and-forward behavior for Kepler and Swarm. They find that delivery delay depends strongly on node position and the minimum elevation angle, with some Kepler configurations yielding latencies on the order of hundreds of minutes. These findings underline the role of visibility windows and contact geometry in shaping delay.

![](images/8cc56d06f8bedc33662602ba5027355930f0087824cb21c9014ae105c97e1e74.jpg)  
Fig. 3. Communications diagram in an SCHC environment with disruptions and delays.

While these models characterize delay under intermittent contact patterns, they do not incorporate SCHC or its fragmentation feedback cycles. Our contribution connects these two threads by modeling how SCHC fragmentation—and the choice among feedback mechanisms—maps onto contactlimited opportunities, yielding delay and energy estimates tailored to disrupted environments.

## III. PROBLEM DEFINITION

In networks with intermittent connectivity, disruptions occur between hops and an end-to-end path is not guaranteed at any given time. Fig. 3 illustrates a worst case scenario where an SCHC session occurs over a path involving multiple links prone to interruptions or long delays between the SCHC Node and the SCHC Gateway.

When communication is intermittent, the transmission of an SCHC window may proceed in three phases [5].

Phase 1: The end device sends tiles as regular fragments to the nearest node, which stores them while awaiting connectivity opportunities.

Phase 2: The nearest node forwards the stored tiles toward the SCHC gateway through disrupted links; the SCHC gateway generates an SCHC ACK upon reception of the SCHC window.

Phase 3: The nearest node delivers the acknowledgment to the end device when connectivity resumes.

Fig. 4 depicts the operation details of SCHC over such intermittent conditions. The key time intervals that influence the aforementioned operation are given as follows.

1) Visibility Window: The period during which the IoT device can communicate with the network.

2) Revisit Window: The time between the end of one visibility window and the start of the next one for the same IoT device.

Two regimes arise from the relation between the reliable transmission of an SCHC window and a visibility window.

1) The SCHC Window Transmission Time Is Smaller Than the Visibility Window: When using per-window ACKs under this regime, the ACK mechanism may help recover faster from losses but increase downlink listening time at the device. Deferring feedback to the session end (or using a Compound ACK) keeps the contact busy with uplink fragments and minimizes downlink/control trafic during the contact, but any loss defers repairs to the end of the window (or the next one), lengthening completion time and requiring the device to retain tiles longer. 2) The SCHC Window Transmission Time Is Larger Than the Visibility Window: Crossing contact boundaries can desynchronize sender timers from contact opportunities; retransmission timers may expire out of contact, causing futile feedback requests and, after MAX\_ACK\_REQUESTS, session aborts. Default timer behavior can therefore lead to unnecessary retries and premature aborts under intermittent connectivity. Also, per-window acknowledgments enable earlier repairs but require the device to open downlink listening during a subsequent visibility window to receive the ACK; misaligned timers waste retries and contact time. Session-end acknowledgments (including Compound ACK) avoid downlink listening between contacts and instead schedule a single feedback at session end (often a later contact); however, losses in early windows are only addressed after that feedback, pushing completion to another contact.

In both regimes, when the device knows the visibility window duration, it should plan transmissions and select the acknowledgment mechanism to use each contact eficiently and reduce total transfer time; otherwise, transmission opportunities are wasted, delays increase, device energy use rises, and sessions may abort prematurely under intermittent connectivity.

## IV. MODELS FOR SCHC ACK MECHANISMS

This section presents analytical models to evaluate SCHC acknowledgment mechanisms under intermittent connectivity.

The focus is on the ACK-on-Error fragmentation mode; the models estimate the transfer delay of SCHC packets using the number of retransmitted fragments in [12], time-on-air calculations in [13], and SCHC behavior per RFC 8724 [1] and RFC 9441 [3]. To incorporate visibility and revisit windows in the analysis, we employ the use case of a DtS-IoT scenario and assume LEO satellites visibility/revisit intervals. In addition to transfer delay, we model device energy consumption to compare the cost of diferent acknowledgment choices.

The list of symbols used hereinafter is given in Nomenclature.

## A. Calculating SCHC Parameters

We define SCHC packet transfer delay as the time from sending the first message of an SCHC session (for one fragmented packet) to receiving the last SCHC ACK for that session. To calculate the SCHC packet transfer delay, we first determine the SCHC parameters from RFC 8724 [1] that impact delay.

![](images/725b19f7d60e74b3b04724a99384323aa3396cbbaec97914742666a0bcee642c.jpg)

Fig. 4. Message flow for an SCHC window transmission in an environment prone to interruptions or delays  
![](images/38092480b9efa8ed4d614d14a65290a1fe1dce998eaf79c23aca2ef7c5d48f11.jpg)  
Fig. 5. Example of an SCHC window with full and partial regular fragments.

1) Number of Regular Tiles (T): The sender divides an SCHC packet into fixed-size data blocks called regular tiles. RFC 8724 indicates that all regular tiles, except for the last two, must be of equal size. The last tile must be smaller than or equal to the regular tile size; the penultimate tile must be either equal to the regular tile size or the regular tile size minus one Layer 2 word. For tractability, we assume the penultimate tile equals the regular tile size and the last tile is carried in the SCHC All-1 fragment. Thus, the number of regular tiles sent as payload in SCHC regular fragments is $T = \lceil L / S \rceil - 1$ where L is the SCHC packet size (bytes) and S is the regular tile size (bytes).

2) Number of Windows (W): Tiles are grouped into SCHC windows. The number of windows for a packet of length L is $W = \lceil L / ( S \cdot t _ { w } ) \rceil$ , where $t _ { w }$ is the maximum number of tiles per SCHC window defined by the profile. Each window is indexed by $i \in \{ 0 , 1 , . . . , W - 1 \}$

3) Tiles Per Regular Fragment (t ) and Per Window $( t _ { w } ) .$ When an SCHC packet exceeds the Layer 2 MTU, it is split into tiles of fixed size S . The maximum number of tiles that an SCHC regular fragment can carry is $t _ { f } = \lfloor ( M T U - 1 ) / S \rfloor$ where MTU is the Layer 2 maximum transmission unit in bytes. Tiles are grouped into SCHC windows of size WINDOW\_SIZE (denoted $t _ { w }$ in this work), a profile parameter; for example, the LoRaWAN profile specifies $t _ { w } = 6 3$ tiles.

4) Number of SCHC Regular Fragments to Transmit a Window: Tiles are transported in SCHC regular fragments, each carrying up to $t _ { f }$ tiles depending on the MTU (for instance, with a 10-byte tile and an MTU of 51 bytes, a regular fragment can carry 5 tiles plus a 1-byte header). Because $t _ { w }$ is not necessarily a multiple of $t _ { f } ,$ a window is typically sent using several $f u l l$ regular fragments (each with $t _ { f }$ tiles) and, if needed, one partial regular fragment (with the remaining tiles). For illustration purposes, Fig. 5 shows a window $t _ { w } = 7$ when each regular fragment can carry three tiles $( t _ { f } = 3 )$ : two full regular fragments carry three tiles each, and one partial regular fragment carries one tile.<sup>1</sup>

## Per-Window ACK:

5) Full Regular Fragments in a Window $( m _ { i } ^ { W i n } ) { \mathrm { : } }$ The number of full regular fragments to transmit window i depends on whether i is the last window. $m _ { i } ^ { \mathrm { w i n } }$ is a non-negative integer and is computed as

$$
m _ {i} ^ {\text {win}} = \left\{ \begin{array}{l l} \left\lfloor \frac {t _ {w}}{t _ {f}} \right\rfloor , & i <   W - 1 \\ \left\lfloor \frac {T - (W - 1) \cdot t _ {w}}{t _ {f}} \right\rfloor , & i = W - 1. \end{array} \right.\tag{1}
$$

A full regular fragment always carries exactly $t _ { f }$ tiles, regardless of whether it belongs to the last window.

6) Partial Regular Fragments in a Window $( n _ { i } ^ { W i n } ) \colon$ The number of partial regular fragments to transmit window i is either 0 or 1 and depends on whether i is the last window

$$
n _ {i} ^ {\text {win}} = \left\{\begin{array}{l l}\left\lceil \frac {t _ {w} - m _ {i} ^ {\text {win}} \cdot t _ {f}}{t _ {f}} \right\rceil ,&i <   W - 1\\\left\lceil \frac {T - (W - 1) \cdot t _ {w} - m _ {i} ^ {\text {win}} \cdot t _ {f}}{t _ {f}} \right\rceil ,&i = W - 1.\end{array}\right.\tag{2}
$$

If a partial fragment exists $\begin{array} { r l r } { ( n _ { i } ^ { \mathrm { w i n } } } & { { } = } & { 1 ) . } \end{array}$ , it carries the remaining tiles $\rho _ { i }$ of that window, where $\rho _ { i }$ is defined as

$$
\rho_ {i} ^ {\mathrm{win}} = \left\{ \begin{array}{l l} t _ {w} - m _ {i} ^ {\mathrm{win}} \cdot t _ {f}, & i <   W - 1 \\ T - (W - 1) \cdot t _ {w} - m _ {i} ^ {\mathrm{win}} \cdot t _ {f}, & i = W - 1. \end{array} \right.\tag{3}
$$

Session-End ACK and Session-End With Compound ACK: With ACK at the end of the session, the partial regular fragment that carries the last tiles of window i may also carry tiles of window i + 1 upon availability of space in the payload field. Fig. 6(a) shows windows 0 and 1 with their tiles mixed in a partial regular fragment. Fig. 6(b) shows windows 1 and 2 with their tiles mixed in another partial regular fragment. Therefore, tiles of window 1 are carried in a previous partial regular fragment, a full regular fragment, and a subsequent partial regular fragment.

![](images/5fef03b9181f44fb062f18f0dbc0f4569d8b2edef9cc3daf4c204c7582223c70.jpg)  
(a)

![](images/1a5e069d6d3c0f65375722f773f584b32eee1bbee58c28b2fafcf432fc4d6a52.jpg)  
(b)  
Fig. 6. Tiles being carried on partial regular fragments for session-end ACK and SCHC Compound ACK. (a) Windows 0 and 1. (b) Windows 1 and 2.

7) Number of Tiles in a Previous Partial Regular Fragment $( \rho _ { i } ^ { P r e \nu } ) \colon$ In the first SCHC window (i.e., $i ~ = ~ 0 )$ , the value of $\rho _ { 0 } ^ { \mathrm { p r e v } }$ is zero. For subsequent windows, $\rho _ { i } ^ { \mathrm { p r e v } }$ depends on whether window i is the last one

$$
\rho_ {i} ^ {\text { prev}} = \left\{ \begin{array}{l l} 0, & i = 0 \\ t _ {f} - \rho_ {i - 1} ^ {\text { sub }}, & i <   W - 1 \\ \min \left\{t _ {f} - \rho_ {i - 1} ^ {\text { sub }}, T - (W - 1)   t _ {w} \right\}, & i = W - 1. \end{array} \right.\tag{4}
$$

where $\rho _ { i - 1 } ^ { \mathrm { s u b } }$ is the number of tiles in the subsequent partial regular fragment of the (i − 1)th SCHC window.

8) Number of Tiles in a Subsequent Partial Regular Fragment $( \rho _ { i } ^ { S u b } ) .$

$$
\rho_ {i} ^ {\mathrm{sub}} = \left\{ \begin{array}{l l} t _ {w} - \rho_ {i} ^ {\mathrm{prev}} - m _ {i} ^ {\mathrm{ses}} \cdot t _ {f}, & i <   W - 1 \\ T \mod t _ {f}, & i = W - 1 \end{array} \right.\tag{5}
$$

where $\rho _ { i } ^ { \mathrm { p r e v } }$ is the number of tiles in the previous partial regular fragment of window i and $m _ { i } ^ { \mathrm { s e s } }$ is the number of full regular fragments in window i under session-end ACK.

9) Full Regular Fragments $( m _ { i } ^ { S e s } ) .$ : The number of full regular fragments required to carry the ith SCHC window depends on whether i is the last window. $m _ { i } ^ { \mathrm { s e s } }$ takes nonnegative integer values and is given by

$$
m _ {i} ^ {\text { ses }} = \left\{ \begin{array}{l l} \left\lfloor \frac {t _ {w} - \rho_ {i} ^ {\text { prev }}}{t _ {f}} \right\rfloor , & i <   W - 1 \\ \left\lfloor \frac {T - (W - 1) \cdot t _ {w} - \rho_ {i} ^ {\text { prev }}}{t _ {f}} \right\rfloor , & i = W - 1. \end{array} \right.\tag{6}
$$

Here, $\rho _ { i } ^ { \mathrm { p r e v } }$ is the number of tiles in the previous partial regular fragment preceding window i.

10) Previous Partial Regular Fragments $( n _ { i } ^ { P r e \nu } ) .$ In the first SCHC window $( i = 0 ) , n _ { 0 } ^ { \mathrm { \bar { p r e v } } } = 0$ . For subsequent windows, $n _ { i } ^ { \mathrm { p r e v } } \in \{ 0 , 1 \}$ and

$$
n _ {i} ^ {\mathrm{prev}} = \left\lceil \frac {\rho_ {i} ^ {\mathrm{prev}}}{t _ {f}} \right\rceil .\tag{7}
$$

11) Subsequent Partial Regular Fragments $( n _ { i } ^ { S u b } ) .$ : The number of subsequent partial regular fragments in window i takes values in {0 1} and is defined as

$$
n _ {i} ^ {\mathrm{sub}} = \left\lceil \frac {\rho_ {i} ^ {\mathrm{sub}}}{t _ {f}} \right\rceil\tag{8}
$$

where $\rho _ { i } ^ { \mathrm { s u b } }$ is the number of tiles in the subsequent partial regular fragment of window i.

## B. Calculating Retransmission Windows $( R _ { i } )$

If fragments are lost, the sender retransmits the missing ones in a retransmission window. Losses may recur, so multiple retransmission windows can be required. Let the number of fragments sent for transmission of a window be n, and let $p$ be the fragment loss probability. The number of lost fragments carrying a window can be modeled as a binomial random variable $X \sim \mathrm { B i n } ( n , p ) $ , with mean $n p$ . The first retransmission of a window resends $n p$ fragments and, on average, loses $( n p ) p ;$ the second retransmission of the window resends $( n p ) p$ and, on average, loses $( ( n p ) p ) p ,$ , and so on. The expected number of fragments retransmitted in the kth retransmission of a window is

$$
n f r _ {k} = n p ^ {k}, \quad k > 0\tag{9}
$$

where $k$ is the retransmission window index $( k = 1$ for the first retransmission window).

Equation (9) shows that the expected missing fragments decay geometrically with k. To avoid an unbounded number of retransmission windows, we follow RFC 8724 [1] and assume that when the expected number of fragments to retransmit falls to one or fewer, the sender allows at most $r t x _ { m a x }$ additional retransmission windows before terminating the session. Solving (9) for k with $n f r _ { k } = 1$ yields

$$
k = \left\lceil \frac {- \log (n)}{\log (p)} \right\rceil + r t x _ {m a x}.\tag{10}
$$

In the following, we instantiate n for each acknowledgment mechanism.

1) Per-Window ACK: In this case, the number of fragments sent in the ith transmission window is $n = m _ { i } ^ { \mathrm { w i n } } + n _ { i } ^ { \mathrm { w i n } }$ (full plus optional partial regular fragments). The resulting number of retransmission windows is

$$
R _ {i} ^ {\mathrm{win}} = \left\lceil \frac {- \log \left(m _ {i} ^ {\mathrm{win}} + n _ {i} ^ {\mathrm{win}}\right)}{\log (p)} \right\rceil + r t x _ {m a x}\tag{11}
$$

where $m _ { i } ^ { \mathrm { w i n } }$ and $n _ { i } ^ { \mathrm { w i n } }$ are given by (1) and (2), respectively, and $p$ is the fragment loss probability.

2) Session-End ACK: With session-end feedback, the ith window may contain up to two partial regular fragments (previous and subsequent). The total fragments sent for window i are $n = m _ { i } ^ { \mathrm { s e s } } + n _ { i } ^ { \mathrm { p r e v } } + n _ { i } ^ { \mathrm { s u b } }$ , which gives

$$
R _ {i} ^ {\text { ses }} = \left\lceil \frac {- \log \left(m _ {i} ^ {\text { ses }} + n _ {i} ^ {\text { prev }} + n _ {i} ^ {\text { sub }}\right)}{\log (p)} \right\rceil + r t x _ {\max}\tag{12}
$$

where $m _ { i } ^ { \mathrm { s e s } }$ is defined in (6).

3) Session-End With Compound ACK: For the Compound ACK variant, the retransmission windows depend on the total number of regular fragments sent for the packet; using T (total regular tiles, excluding the final All-1 tile) and $t _ { f }$ (tiles per regular fragment), we have

$$
R _ {i} ^ {\text { comp }} = \left\lceil \frac {- \log \left(\left\lfloor \frac {T}{t _ {f}} \right\rfloor\right)}{\log (p)} \right\rceil + r t x _ {\max}.\tag{13}
$$

![](images/89dbae9ae60b998d7fa387fb02b75cf9314670afa3f98e2cc2f76517647e1cae.jpg)  
(a)

![](images/f992eacced8a6876524feddf23e7035e59d2ee183f3a0904920b94d8c337f58d.jpg)  
(b)

![](images/6a60bd1b7216867991113f456282c34e32741581d770bea05a837fb22d7701ed.jpg)  
(c)  
Fig. 7. Message-flow examples for the three acknowledgment mechanisms in a DtS-IoT scenario (LEO), illustrating visibility windows $( V _ { \ell } )$ and revisit windows $\left( G _ { \ell } \right)$ . (a) Per-window ACK. (b) Session-end ACK. (c) Session-end with Compound ACK.

In the following, we describe a model for calculating the transfer delay of an SCHC packet when the communication between the end device and the SCHC gateway is uninterrupted.

## C. Calculating SCHC Packet Transfer Delay Without Disruptions

1) Per-Window ACK: The SCHC packet transfer delay accounts for the time to transmit the original windows $\tau _ { W } ^ { \mathrm { w i n } }$ and all the retransmission windows $\tau _ { R } ^ { \mathrm { w i n } }$ due to fragment losses. Therefore, $D ^ { \mathrm { w i n } }$ is calculated as

$$
D ^ {\mathrm{win}} = \tau_ {W} ^ {\mathrm{win}} + \tau_ {R} ^ {\mathrm{win}}\tag{14}
$$

$$
\tau_ {W} ^ {\text { win }} = \sum_ {i = 0} ^ {W - 1} \left(m _ {i} ^ {\text { win }} \tau_ {\text { frf }} + n _ {i} ^ {\text { win }} \tau_ {\text { prf }} + \tau_ {\text { ackreq }}\right)\tag{15}
$$

$$
\begin{array}{r l} \tau_ {R} ^ {\text { win }} = & \sum_ {i = 0} ^ {W - 1} \sum_ {j = 1} ^ {R _ {i} ^ {\text { win }}} \left(\lceil m _ {i} ^ {\text { win }} p ^ {j} \rceil \tau_ {\text { frf }} \right. \\ & \left. + \lceil n _ {i} ^ {\text { win }} p ^ {j} \rceil \tau_ {\text { prf }} + \tau_ {\text { ackreq }}\right) \end{array}\tag{16}
$$

where $\tau _ { \mathrm { f r f } }$ is the transmission time of a full regular fragment, $\tau _ { \mathrm { p r f } }$ is the transmission time of a partial regular fragment, τ is the transmission time of an ACK-REQ message, $R _ { i } ^ { \mathrm { w i n } }$ is the number of retransmission windows for the ith transmission window [given by (11)], and $p$ is the fragment loss probability during the jth attempt of retransmission of window i.

2) Session-End ACK: The SCHC packet transfer delay sums the time to send all original fragments $( \tau _ { W } ^ { \mathrm { s e s } } )$ and all retransmissions $( \tau _ { R } ^ { \mathrm { s e s } } )$ . Therefore,

$$
\begin{array}{l}D ^ {\text { ses }} = \tau_ {W} ^ {\text { ses }} + \tau_ {R} ^ {\text { ses }}\\\tau_ {W} ^ {\text { ses }} = \left\lfloor \frac {T}{t _ {f}} \right\rfloor \tau_ {\text { frf }}\\\qquad + \left\lceil \frac {T - \left\lfloor T / t _ {f} \right\rfloor t _ {f}}{t _ {f}} \right\rceil \tau_ {\text { prf }} + \tau_ {\text { all1 }} + \tau_ {\text { ackreq }}\end{array}\tag{17}
$$

(18)

$$
\begin{array}{l}\tau_ {R} ^ {\text { ses }} = \sum_ {i = 0} ^ {W - 1} \sum_ {j = 1} ^ {R _ {i} ^ {\text { ses }}} \left(\left\lceil m _ {i} ^ {\text { ses}} p ^ {j} \right\rceil \tau_ {\text { frf }} \right.\\\quad \left. + \left\lceil n _ {i} ^ {\text { prev }} p ^ {j} \right\rceil \tau_ {\text { prf }} + \left\lceil n _ {i} ^ {\text { sub }} p ^ {j} \right\rceil \tau_ {\text { prf }} + \tau_ {\text { ackreq }}\right)\end{array}\tag{19}
$$

where $R _ { i } ^ { \mathrm { s e s } }$ is given by (12), $m _ { i } ^ { \mathrm { s e s } }$ by $( 6 ) , n _ { i } ^ { \mathrm { p r e v } }$ by $( 7 )$ , and $n _ { i } ^ { \mathrm { s u b } }$ by $( 8 ) ; \tau _ { \mathrm { a l l 1 } }$ and $\tau _ { \mathrm { a c k r e q } }$ are the transmission times of the All-1 fragment and the ACK-REQ message, respectively; and $p$ is the fragment loss probability.

3) Session-End With Compound ACK: The SCHC packet transfer delay under Compound ACK is given by the sum of the original transmission time (as in session-end ACK) and the total time spent in retransmissions

$$
\begin{array}{l}D ^ {\text { comp }} = \tau_ {W} ^ {\text { ses }} + \tau_ {R} ^ {\text { comp }}\\\tau_ {R} ^ {\text { comp }} = \sum_ {j = 1} ^ {R _ {i} ^ {\text { comp }}} \left(\left\lceil \left\lfloor \frac {T}{t _ {f}} \right\rfloor p ^ {j} \right\rceil \tau_ {\mathrm{frf}} \right.\\\left. + \left\lceil \left\lceil \frac {T - \left\lfloor T / t _ {f} \right\rfloor t _ {f}}{t _ {f}} \right\rceil p ^ {j} \right\rceil \tau_ {\mathrm{prf}} + \tau_ {\mathrm{ackreq}}\right)\end{array}\tag{20}
$$

(21)

where $\tau _ { W } ^ { \mathrm { s e s } }$ is given by (18), $\boldsymbol { R } _ { i } ^ { \mathrm { c o m p } }$ is given by (13), and $p$ is the fragment loss probability.

## D. Calculating SCHC Packet Transfer Delay With Disruptions

The following describes the model for calculating the transfer delay of an SCHC packet when communication between the end device and the SCHC gateway has disruptions. Fig. 7 uses a DtS-IoT use case with LEO satellites to illustrate visibility windows and revisit (gap) windows. We index satellite contacts by \` and denote the duration of the \`th visibility window by $V _ { \ell }$ and the subsequent gap by $G _ { \ell } .$ To calculate the transfer delay, we assume the following.

1) The end device knows the durations of the visibility windows $V _ { \ell }$ and the revisit windows $G _ { \ell }$ . While the method for determining visibility window durations is beyond the scope of this work, it has been shown to be feasible in existing literature [17], [18].

2) The SCHC window fits within one visibility window (as constrained by the profile’s $t _ { w } )$

3) If an upcoming visibility window is shorter than required to complete the current SCHC window, the device defers transmission to the next contact.

1) Per-Window ACK: In a scenario with communications prone to interruptions or delays, the reliable transfer of an

SCHC window (transmission and confirmation) spans a visibility window (uplink to the nearest node), a revisit gap (store-and-forward to the SCHC gateway and feedback back to the node), and a subsequent visibility window (feedback to the device and, if needed, retransmissions). Retransmission cycles follow the same pattern. Because the device must wait for feedback before starting the next SCHC window, some visibility time may remain unused. Fig. 7(a) shows an example of this behavior assuming no losses. The packet transfer delay for per-window ACK with disruptions is

$$
D _ {\text { int }} ^ {\text { win }} = \left[ \sum_ {\ell = 1} ^ {W + \sum_ {i = 0} ^ {W - 1} R _ {i} ^ {\text { win }}} (V _ {\ell} + G _ {\ell}) \right] + \tau_ {\text { ackreq }}\tag{22}
$$

where W is the number of SCHC windows, $R _ { i } ^ { \mathrm { w i n } }$ is given by (11), $V _ { \ell }$ and $G _ { \ell }$ are the \`th visibility and revisit durations, and $\tau _ { \mathrm { a c k r e q } }$ is the time of an ACK-REQ message.

2) Session-End ACK: Because acknowledgments per window are deferred to the end of the session, the device can send tiles of window i + 1 without waiting for feedback on window i. Transmission thus has two phases: 1) sending all original tiles across as many visibility windows as needed and 2) retransmitting lost tiles once feedback arrives. The packet transfer delay with disruptions is

$$
D _ {\text { int }} ^ {\text { ses }} = \left[ \sum_ {\ell = 1} ^ {N _ {V} + \sum_ {i = 0} ^ {W - 1} R _ {i} ^ {\text { ses }}} (V _ {\ell} + G _ {\ell}) \right] + \tau_ {\text { ackreq }}\tag{23}
$$

where $R _ { i } ^ { \mathrm { s e s } }$ is given by (12) and $N _ { V }$ is the number of visibility windows needed to complete the original transmissions (Phase 1), defined as

$$
N _ {V} = \min \left\{n \in \mathbb {N}: \sum_ {\ell = 1} ^ {n} V _ {\ell} \geq \tau_ {W} ^ {\text { ses }} \right\}.\tag{24}
$$

Fig. 7(b) illustrates the two-phase progression across contacts.

3) Session-End With Compound ACK: With Compound ACK, the device also proceeds to send window $i + 1$ without waiting for intermediate feedback. The receiver aggregates per-window feedback into one Compound ACK [3], and the device can retransmit all missing tiles at once, regardless of window. The packet transfer delay with disruptions in this case is

$$
D _ {\text { int }} ^ {\text { comp }} = \left[ \sum_ {\ell = 1} ^ {N _ {V} + \sum_ {i = 0} ^ {W - 1} R _ {i} ^ {\text { comp }}} (V _ {\ell} + G _ {\ell}) \right] + \tau_ {\text { ackreq }}\tag{25}
$$

where $\boldsymbol { R } _ { i } ^ { \mathrm { c o m p } }$ is given by (13) and $N _ { V }$ is as in (24). Fig. 7(c) shows the resulting contact usage.

## E. Estimating Energy Consumption

Energy consumption is estimated using the model by Bouguera et al. [19]. The node operates cyclically with two states: active and sleep. During the active state, it goes through six substates (wake-up, measure, processing, transceiver wakeup, transmit, and receive). Here, we account only for the substates relevant to SCHC operation: transmit, receive, and sleep. The transmit-state energy $E _ { \mathrm { t x } }$ is

![](images/9d312eccc9d754e045b2aa8518d7bb988ec395dc4f78ad614cc49df97f5eca5b.jpg)  
Fig. 8. Concept map illustrating the relationship between SCHC parameters and transfer delay for the transmission phase and retransmission phase.

$$
E _ {\mathrm{tx}} = (P _ {\mathrm{on}} + P _ {\mathrm{tx}}) \tau_ {\mathrm{tx}}\tag{26}
$$

where $P _ { \mathrm { o n } }$ is the microcontroller baseline power, $P _ { \mathrm { t x } }$ is the radio power in transmit mode, and $\tau _ { \mathrm { t x } }$ is the total transmit duration.

The receive-state energy $E _ { \mathrm { r x } }$ is

$$
E _ {\mathrm{rx}} = \left(P _ {\mathrm{on}} + P _ {\mathrm{rx}}\right) \tau_ {\mathrm{rx}}\tag{27}
$$

where $P _ { \mathrm { r x } }$ is the radio power in receive mode and $\tau _ { \mathrm { r x } }$ is the total receive (downlink listening) duration.

The sleep-state energy $\scriptstyle { E _ { \mathrm { s l e e p } } }$ is

$$
E _ {\mathrm{sleep}} = P _ {\mathrm{sleep}} \tau_ {\mathrm{sleep}}\tag{28}
$$

where $P _ { \mathrm { { s l e e p } } }$ and $\tau _ { \mathrm { s l e e p } }$ are the sleep-mode power and duration, respectively.

For each acknowledgment mechanism, $\tau _ { \mathrm { t x } }$ and $\tau _ { \mathrm { r x } }$ follow from the timing models in Section IV-C. In particular, $\tau _ { \mathrm { t x } }$ equals the sum of transmit durations for original and retransmitted fragments $( \mathrm { e . g . , ~ } \tau _ { W } ^ { ( \cdot ) } + \tau _ { R } ^ { ( \cdot ) }$ in the no-disruption case), while $\tau _ { \mathrm { r x } }$ aggregates the downlink listening time for feedback messages (per-window ACKs, session-end ACKs, or a single Compound ACK). The sleep duration $\tau _ { \mathrm { s l e e p } }$ is the remainder of the cycle outside transmit/receive activity and may include revisit gaps between visibility windows in DtS-IoT.

TABLE I  
LIST OF PARAMETERS

<table><tr><td>Parameter</td><td>Value</td></tr><tr><td>Technology</td><td>LoRaWAN</td></tr><tr><td>Frequency band</td><td>AU915–928 [22]</td></tr><tr><td>LoRaWAN data rates</td><td>DR0, DR1, DR2, DR3, DR4, DR5, DR7 [22]</td></tr><tr><td> $t_w$ </td><td>63 tiles (RFC 9011 [2])</td></tr><tr><td>S</td><td>10 bytes (RFC 9011 [2])</td></tr><tr><td>L</td><td>2520 bytes</td></tr><tr><td> $rtx_{max}$ </td><td>5</td></tr><tr><td> $V_\ell$ </td><td>Swarm constellation forecast [23]</td></tr><tr><td> $G_\ell$ </td><td>Swarm constellation forecast [23]</td></tr><tr><td> $p_{max}$ </td><td>50% [20], [21]</td></tr></table>

![](images/9ee3fc5aa3df84161939925cdfe3d6d4ef95d1677909fab770a6a426318da711.jpg)  
(a)

![](images/26d07f13e63c2d79f39695c0f217161294b2e7de1cfce0b2280359b8a7af6556.jpg)  
(b)  
Fig. 9. Transfer delay versus packet length for each acknowledgment mechanism (without disruptions). (a) Data rate 5 (DR5)—LoRa modulation. (b) Data rate 7 (DR7)—LR-FHSS modulation.

## V. MODEL EVALUATION AND RESULTS

Fig. 8 consolidates all parameters of the proposed model and their dependencies for both continuous links and intermittently connected (with disruptions) scenarios such as DtS-IoT. It maps how SCHC profile and link parameters $( t _ { w } , ~ S$ , MTU, and $L ) .$ fragment counts $( m _ { i } ^ { ( \cdot ) }$ and $n _ { i } ^ { ( \cdot ) } )$ , time-on-air terms $( \tau _ { \mathrm { f r f } } ,$ τ<sub>prf</sub>, τ<sub>all1</sub>, and $\tau _ { \mathrm { a c k r e q } } )$ , loss $p ,$ and (when applicable) contact timing $( V _ { \ell }$ and $G _ { \ell } )$ feed the equations in Section IV to yield the packet transfer delays $D ^ { ( \cdot ) }$ and $D _ { \mathrm { i n t } } ^ { ( \cdot ) }$ . Table I summarizes the model inputs and scenario settings used in the numerical evaluation. Symbols follow Nomenclature; contact durations $( V _ { \ell }$ and $G _ { \ell } )$ come from a real LEO constellation forecast, and the fragment loss probability $p$ is varied up to $p _ { \mathrm { m a x } } ~ = ~ 0 . 5$ [20], [21].

![](images/23d7873a722b7ac20686b46d84aa49909ce3774f43f70c820a2b5fb6c2815170.jpg)  
(a)

![](images/92de9d1ad1bfc83440951995c3fe8337e54e78569f6046e2d878d9a0c0d58a89.jpg)  
(b)

Fig. 10. Transfer delay versus fragment loss probability p for each acknowledgment mechanism (no disruptions). $L ~ = ~ 2 5 2 0$ bytes. (a) Data rate 5 (DR5)—LoRa modulation. (b) Data rate 7 (DR7)—LR-FHSS modulation.  
![](images/5c9d6370a535ac1311470d38cb5dcfa3abfe29131d88b3b0ebbdf7b83cccfca6.jpg)  
Fig. 11. Use case for SCHC transmissions over a sparse LEO constellation (DtS-IoT). Visibility windows $( V _ { \ell } )$ and revisit gaps (G<sub>\`</sub>) are driven by satellite passes.

## A. Evaluation of SCHC Packet Transfer Delay Without Disruptions

This section reports the packet transfer delay for an SCHC node (end device) sending to an SCHC gateway over

![](images/5c27a3760bed6f81bce542f30868f0e906c68fb65550af873a5ce7c86abeb6d5.jpg)  
(a)

![](images/513c0d3885338d7a9637c8ce6b0c2139ef0b81e5ba375795910d23851e189f11.jpg)

![](images/c255efa0e3aebf2e816373f9d26a42415160bc0e7484738edab9f5b5d147a49a.jpg)  
(b)

![](images/ddff5783e7d8e6f530e571f31ea1a1a6ab4de65f4085d734bb4ae4bcadc04a54.jpg)  
(c)  
(d)  
Fig. 12. Transfer delay (first row) and summation limit N (second row) according to Table II versus fragment loss probability (p). L = 2520 bytes. (a) Data rate 5 (DR5)—LoRa. (b) Data rate 7 (DR7)—LR-FHSS. (c) Data rate 5 (DR5)—LoRa. (d) Data rate 7 (DR7)—LR-FHSS.

LoRaWAN without disruptions. The numerical evaluation uses (14), (17), and (20) for the three ACK-on-Error mechanisms. Inputs include the Layer-2 MTU per data rate (LoRaWAN AU915), the packet size L, and the frame loss rate (FLR) $p$ varied from 0 to 0.5 (see Table I).

Fig. 9 shows the transfer delay versus packet size for DR5 and DR7 at $p \in \{ 0 , 0 . 5 \}$ . Larger packets increase delay since they require more regular fragments and thus more retransmissions as $p$ grows. Across mechanisms, Compound ACK yields the lowest delay because a single feedback covers all windows; per-window and session-end ACKs incur additional feedback per window. At $p = 0$ , session-end and Compound have identical delay (no retransmissions). Across data rates, DR5 is faster than DR7 due to a larger MTU, which increases $t _ { f } ,$ reduces fragment counts per window $( m _ { i } ^ { ( \cdot ) }$ and $n _ { i } ^ { ( \cdot ) } )$ , and shortens the total on-air time.

For L = 2520 bytes, Fig. 10 shows that DR5 yields the lowest delays and DR7 the highest, with other data rates lying between these bounds. Delay increases with $p$ because expected retransmissions grow with loss. For both DR5 and DR7, Compound ACK further reduces delay. Relative to per-window ACK, the average reduction is 1.72 min (55.17%) for DR5 and 4.22 min (29.7%) for DR7.

Fig. 10 shows a stepped transfer delay trend as the fragment loss probability $p$ increases. In the per-window ACK case, the delay depends on $\tau _ { R } ^ { \mathrm { w i n } }$ as shown in (14) and (16). In turn, $\tau _ { R } ^ { \mathrm { w i n } }$ depends on the number of retransmission windows $R _ { i } ^ { \mathrm { w i n } }$ which grows with $p$ according to (11). Because (11) involves the ceiling operator d·e, a linear increase in $p$ produces discrete increments in $R _ { i } ^ { \mathrm { w i n } }$ , yielding the observed steps. The same efect appears for session-end and Compound ACK, where $R _ { i } ^ { \mathrm { s e s } }$ and $\bar { R } _ { i } ^ { \mathrm { c o m p } }$ are given by (12) and (13), respectively.

Recall that the total packet transfer delay is the sum of the transmission-phase and retransmission-phase delays. The insets at the top right of each panel in Fig. 10 isolate the transmission phase; they are identical across the three acknowledgment mechanisms because the set of original fragments is the same. Consequently, the diferences observed in Fig. 10 stem from the retransmission phase. Compound ACK reduces this component by consolidating per-window bitmaps into a single feedback message, lowering feedback trafic and shortening completion time.

TABLE II  
SUMMATION LIMITS FOR DETERMINING TRANSFER DELAY UNDER DISRUPTIONS

<table><tr><td>Acknowledgement mechanism</td><td>Summation limit N</td></tr><tr><td>Per-window ACK</td><td> $W + \sum_{i=0}^{W-1} R_i^{\text{win}}$ </td></tr><tr><td>Session-end ACK</td><td> $N_V + \sum_{i=0}^{W-1} R_i^{\text{ses}}$ </td></tr><tr><td>Session-end with Compound ACK</td><td> $N_V + \sum_{i=0}^{W-1} R_i^{\text{comp}}$ </td></tr></table>

## B. Evaluation of SCHC Packet Transfer Delay With Disruptions

This section reports the packet transfer delay for an SCHC node (end device) communicating over a network with intermittent connectivity or long delays. We instantiate the model using a DtS-IoT use case: satellite pass forecasts provide the actual contact schedule—visibility windows V and revisit gaps $G _ { \ell } { \mathrm { - } } \mathrm { f o r }$ a fixed ground location (see Fig. 11). Visibility/revisit durations (V and $G _ { \ell } )$ are taken from Swarm pass forecasts at 33.4867<sup>◦</sup>S and 70.5720<sup>◦</sup> W [23]. With these contact times, we numerically evaluate the delay expressions in (22), (23), and (25) for the three ACK-on-Error mechanisms.

Fig. 12(a) and (b) reports transfer delay versus fragment loss probability p for DR5 and DR7 across the three acknowledgment mechanisms. DR5 yields the lowest delays and DR7 the highest; other data rates lie between these bounds due to their MTU. Per-window ACK consistently exhibits the largest delay. When MTUs are small (e.g., DR7 and DR0–DR3), Compound ACK achieves the lowest delay. As p increases, the number of retransmission windows grows in integers, so delay increases in steps; each step reflects a discrete increment in $R _ { i } ^ { ( \cdot ) }$

Equations (22)–(25) share a common structure. The general form is

$$
t = \left[ \sum_ {\ell = 1} ^ {N} \left(V _ {\ell} + G _ {\ell}\right) \right] + \tau_ {\text { ackreq }}\tag{29}
$$

where N is the summation limit specific to each ACK mechanism. Table II lists the corresponding N for per-window, session-end, and Compound ACK.

Fig. 12(c) and (d) plots the summation limit N versus the fragment loss probability p for DR5 and DR7. The stepped behavior in transfer delay [see Fig. 12(a) and (b)] directly follows the staircase in N. As p increases, the ceiling operations in (11)—(13) cause discrete increments in $R _ { i } ^ { ( \cdot ) }$ which increase N. Compound ACK achieves the smallest N because feedback is aggregated, yielding fewer retransmission windows and lower delay.

## C. Evaluation of Energy Consumption

This section presents the energy consumption associated with the three SCHC acknowledgment mechanisms when the protocol runs on a RAK4631 WisBlock Core LoRaWAN module [24]. The RAK4631 integrates an nRF52840 MCU and an SX1262 LoRa transceiver. Energy is estimated using the model in Section V-C, the RAK4631 power specifications [25], the transmit/receive durations of each SCHC message, and the message sequences of each acknowledgment mechanism.

TABLE III  
POWER CONSUMPTION OF THE RAK4631 IN DIFFERENT STATES

<table><tr><td>Parameter</td><td>Value</td><td>Note</td></tr><tr><td> $P_{\text{on}} + P_{\text{tx}}$ </td><td>125 mA·3.3 V = 412 mW</td><td>Tx mode LoRa @ 20 dBm</td></tr><tr><td> $P_{\text{on}} + P_{\text{rx}}$ </td><td>17 mA·3.3 V = 56.1 mW</td><td>Rx mode LoRa @ 37.5 kbps</td></tr><tr><td> $P_{\text{sleep}}$ </td><td>0.002 mA · 3.3 V = 6.6 μW</td><td>Sleep mode</td></tr></table>

![](images/1262d815f0d3d8a15e1412f28ba40ecab3eb256eab72deb4deae7f3268edf5d2.jpg)

(a)  
![](images/f5423ed539c2eebf4de02de8b2bb5d718cd4384b2b5fccceaa7acc26ede08b36.jpg)  
(b)  
Fig. 13. Consumption versus FLR for each acknowledgment mechanism (with disruptions). (a) Data rate 5 (DR5)—LoRa modulation. (b) Data rate 7 (DR7)—LR-FHSS modulation.

The values for $P _ { \mathrm { o n } } + P _ { \mathrm { t x } }$ in (26), $P _ { \mathrm { o n } } + P _ { \mathrm { r x } }$ in (27), and $P _ { \mathrm { { s l e e p } } }$ are taken from the module’s datasheet. The RAK4631 integrates the MCU and radio in a single chipset. Table III lists the power values for transmit, receive, and sleep. The total transmit duration $\tau _ { \mathrm { t x } }$ is computed as the sum of the on-air times of all SCHC messages sent (original plus retransmissions). The total receive duration $\tau _ { \mathrm { r x } }$ is the sum of downlink listening times (e.g., Class A receive windows used to capture feedback). The sleep duration $\tau _ { \mathrm { s l e e p } }$ is the remainder of the session: $\tau _ { \mathrm { s l e e p } } =$ $D ^ { ( \cdot ) } - ( \tau _ { \mathrm { t x } } + \tau _ { \mathrm { r x } } )$ for the no-disruption case or $\tau _ { \mathrm { s l e e p } } = D _ { \mathrm { i n t } } ^ { \left( \cdot \right) } -$ $( \tau _ { \mathrm { t x } } + \tau _ { \mathrm { r x } } )$ when disruptions are present.

![](images/c375a9ef00dd6b1cac5737ebe84b9ebc9ebf159d55cf02f022e9670be2f432db.jpg)

(a)  
![](images/879d7fac66eb949ebce91a7851eefe33f9d884c50d5cea4d4d53437f67a98942.jpg)  
(b)  
Fig. 14. Transmit and retransmit energy versus fragment loss probability p for SCHC Compound ACK (with disruptions). (a) Data rate 5 (DR5)—LoRa modulation. (b) Data rate 7 (DR7)—LR-FHSS modulation.

Fig. 13 shows the estimated energy consumption versus the fragment loss probability p. For both the smallest-MTU data rate (DR7) and the largest-MTU data rate (DR5), the SCHC Compound ACK mechanism consistently consumes less energy than the other mechanisms across all p. This follows from fewer feedback messages and fewer retransmission windows. The highest consumption is observed with sessionend ACK; these results are consistent with RFC 9011 [2] recommendations for battery-powered devices, which favor per-window ACKs over deferring feedback to session end.

Fig. 14 details the estimated energy by phase—transmit versus retransmit—as a function of the fragment loss probability p for DR5 and DR7. For both data rates, energy spent on retransmissions increases with p because the number of retransmission windows $R _ { i } ^ { ( \cdot ) }$ grows [see (11)–(13)]. At $p = 8 . 4 \% \ ( \mathrm { D R } 5 )$ and $p = 4 3 . 2 \% \mathrm { ( D R 7 ) }$ , retransmission energy equals transmission energy—i.e., roughly 50% of the active energy is spent on retransmissions.

## D. Discussion of Results

Across all evaluations, LoRaWAN data rates with larger MTUs (e.g., DR5 and DR4) consistently yield lower transfer delays for every acknowledgment mechanism, while

DR7 exhibits the highest delay due to its small MTU and larger fragment counts. As the fragment loss probability (p) increases, delay rises in a stepped fashion because the number of retransmission windows is integer-valued and grows discretely with p [per (11)—(13)]. Among mechanisms, session-end with Compound ACK provides the lowest transfer delay and the lowest energy consumption, particularly at higher p or when MTUs are small (e.g., DR7), since it aggregates feedback into a single message and reduces retransmission cycles. These results demonstrate the importance of jointly selecting the data rate (MTU) and the acknowledgment mechanism when deploying SCHC over LoRaWAN in disrupted settings. When SCHC Compound ACK is unavailable, per-window ACK generally outperforms session-end ACK for battery-powered devices because it avoids deferring recovery of losses and limits needless listening, in line with recommendations in RFC 9011. Future work will target reducing further the retransmission time, either by decreasing repair trafic (e.g., via forward error coding) or by tuning feedback policies—especially in environments with communications prone to interruptions or delays.

## VI. CONCLUSION

LPWAN technologies have enabled IoT growth with low power and wide coverage, but limited MTU and lack of native fragmentation complicate the use of standard Internet protocols. SCHC addresses these constraints by providing header compression and fragmentation for IPv6 over LPWANs, yet its behavior under intermittent connectivity—such as direct communication with LEO satellites—remains challenging. This work modeled SCHC transfer delay and device-side energy for ACK-on-Error fragmentation under three acknowledgment mechanisms: per-window ACK, session-end ACK, and session-end with Compound ACK, and instantiated the model with DtS-IoT contact schedules from Swarm forecasts as well as LoRaWAN link characteristics using current modulations LoRa and LR-FHSS. Our results show that Compound ACK consistently achieves the lowest transfer delay and energy consumption across MTU sizes and fragment loss probabilities p, in both continuous and disrupted scenarios. The diferences between mechanisms arise primarily in the retransmission phase; hence, the largest gains come from reducing repair overhead (fewer windows, fewer feedback exchanges). Future work includes exploring coding techniques and refining feedback/timer policies that align repairs with predicted contacts, with the goal of further reducing retransmission trafic and completion time in scenarios with communications prone to interruptions or delays.

## REFERENCES

[1] A. Minaburo, L. Toutain, C. Gomez, D. Barthel, and J.-C. Zu´niga,˜ SCHC: Generic Framework for Static Context Header Compress. Fragmentation, document RFC 8724, Apr. 2020. [Online]. Available: https://www.rfc-editor.org/info/rfc8724

[2] O. Gimenez and I. Petrov, Static Context Header Compression and Fragmentation (SCHC) over LoRaWAN, document RFC 9011, Apr. 2021. [Online]. Available: https://www.rfc-editor.org/info/rfc9011

[3] J.-C. Zu´niga, C. Gomez, S. Aguilar, L. Toutain, S. Cespedes, and˜ D. S. W. L. Torre, Static Context Header Compression (SCHC) Compound Acknowledgement (ACK), document RFC 9441, Jul. 2023. [Online]. Available: https://www.rfc-editor.org/info/rfc9441

[4] J. A. Fraire, S. Cespedes, and N. Accettura, “Direct-to-satellite IoT—A´ survey of the state of the art and future research perspectives: Backhauling the IoT through LEO satellites,” in Proc. Ad-Hoc, Mobile, Wireless Netw., 18th Int. Conf. Ad-Hoc Netw. Wireless, ADHOC-NOW, 2019, pp. 241–258.

[5] E. Ramos, L. Corneo, A. Minaburo, R. Munoz-Lara, and S. Cespedes. (Jun. 2025). Static Context Header Compression and Fragmentation Over Networks Prone To Disruptions. [Online]. Available: https://datatracker.ietf.org/doc/draft-ietf-schc-over-networks-proneto-disruptions/02/

[6] R. Munoz-Lara, S. Cespedes, and M. Diaz, “SCHC over DtS-IoT: Per-´ formance of SCHC confirmation modes in satellite IoT,” in Proc. IEEE 10th World Forum Internet Things (WF-IoT), Nov. 2024, pp. 678–683.

[7] J.-C. Zu´niga et al.,˜ Static Context Header Compression (SCHC) Over Sigfox Low-Power Wide Area Network (LPWAN), document RFC 9442, Jul. 2023. [Online]. Available: https://www.rfc-editor.org/info/rfc9442

[8] E. Ramos and A. Minaburo, Static Context Header Compression Over Narrowband Internet of Things, document RFC 9391, Apr. 2023. [Online]. Available: https://www.rfc-editor.org/info/rfc9391

[9] M. Blanchet, W. Eddy, and M. Eubanks. (Jan. 2026). IP in Deep Space: Key Characteristics, Use Cases and Requirements. [Online]. Available: https://datatracker.ietf.org/doc/draft-ietf-tiptop-usecase/01/

[10] B. Moons, A. Karaagac, J. Haxhibeqiri, E. D. Poorter, and J. Hoebeke, “Using SCHC for an optimized protocol stack in multimodal LPWAN solutions,” in Proc. IEEE 5th World Forum Internet Things (WF-IoT), Apr. 2019, pp. 430–435.

[11] S. Aguilar et al., “LoRaWAN SCHC fragmentation demystified,” in Proc. Ad-Hoc, Mobile, Wireless Netw., 18th Int. Conf. Ad-Hoc Netw. Wireless, ADHOC-NOW, 2019, pp. 213–227.

[12] S. Aguilar et al., “Performance analysis and optimal tuning of IETF LPWAN SCHC ACK-on-error mode,” IEEE Sensors J., vol. 20, no. 23, pp. 14534–14547, Dec. 2020.

[13] R. Munoz, J. Saez Hidalgo, F. Canales, D. Dujovne, and S. C˜ espedes,´ “SCHC over LoRaWAN eficiency: Evaluation and experimental performance of packet fragmentation,” Sensors, vol. 22, no. 4, p. 1531, Feb. 2022.

[14] S. Aguilar et al., “Packet fragmentation over sigfox: Implementation and performance evaluation of SCHC ACK-on-error,” IEEE Internet Things J., vol. 9, no. 13, pp. 11057–11070, Jul. 2022.

[15] S. Heine, C. A. Hofmann, and A. Knopp, “End-to-end latency evaluation of LEO satellite IoT systems,” in Proc. 40th Int. Commun. Satell. Syst. Conf. (ICSSC), vol. 2023, 2024, pp. 216–221.

[16] A. Andreadis, G. Giambene, and R. Zambon, “Latency analysis for satellite IoT in remote areas,” in Proc. IEEE 21st Int. Conf. Factory Commun. Syst. (WFCS), Jun. 2025, pp. 1–8.

[17] R. Ortigueira, S. Montejo-Sanchez, S. Henn, J. A. Fraire, and´ S. Cespedes, “Satellite visibility prediction for constrained devices´ in direct-to-satellite IoT systems,” IEEE Sensors J., vol. 24, no. 16, pp. 26630–26644, Aug. 2024.

[18] Z. Zhou, N. Accettura, and P. Berthou, “A wake-up strategy enabling GNSS-free NB-IoT links to sparse LEO satellite constellations,” IEEE Internet Things J., vol. 12, no. 12, pp. 21996–22011, Jun. 2025.

[19] T. Bouguera, J.-F. Diouris, J.-J. Chaillout, R. Jaouadi, and G. Andrieux, “Energy consumption model for sensor nodes based on LoRa and LoRaWAN,” Sensors, vol. 18, no. 7, p. 2104, Jun. 2018.

[20] V. Singh, T. Chakraborty, S. Jog, O. Chabra, D. Vasisht, and R. Chandra, “Spectrumize: Spectrum-eficient satellite networks for the Internet of Things,” in Proc. 21st USENIX Symp. Networked Syst. Design Implement. (NSDI), Apr. 2024, pp. 825–840.

[21] W. Chai et al., “Satellite IoT in practice: A first measurement study on network availability, performance, and costs,” in Proc. ACM Internet Meas. Conf., Oct. 2025, pp. 891–899.

[22] A. Yegin and O. Seller. (2022). LoRaWAN Regional Parameters RP002- 1.0.4. [Online]. Available: https://resources.lora-alliance.org/technicalspecifications/rp002-1-0-4-regional-parameters

[23] (2023). Swarm-Satellite Pass Checker. [Online]. Available: https:// bumblebee.hive.swarm.space/pass-checker/

[24] (2025). RAK4631 WisBlock LoRaWAN Module—Low-Power LoRa & BLE for IoT. [Online]. Available: https://docs.rakwireless.com/productcategories/wisblock/rak4631/overview

[25] (2025). RAK4631 WisBlock LoRaWAN Module Datasheet—Specs & Features. [Online]. Available: https://docs.rakwireless.com/productcategories/wisblock/rak4631/datasheet/power-consumption

![](images/45b8e91d39ab5a9f40b63ff7b9cb5fc09e02654fbf9f9179eda0ef698f1aa9ba.jpg)

Rodrigo Munoz-Lara (Graduate Student Member, IEEE) received the B.S. degree in electronic engineering from the Universidad Federico Santa Mar´ıa (USM), Valpara´ıso, Chile, in 2005, and the master’s degree in engineering sciences, specializing in electrical engineering from the University of Chile, Santiago, Chile, in 2020, where he is currently pursuing the Ph.D. degree in electrical engineering.

He is a Lecturer at Universidad Tecnica Federico´ Santa Mar´ıa, Valpara´ıso, and Universidad Diego Portales, Santiago. His research focuses on wireless

protocols for the Internet of Things and wireless and satellite communications.

![](images/af76ad52ff4bc6630fc9936475b340fc461b073a17ff6828ead6b6ea5c0225d8.jpg)

Marcos D´ıaz (Senior Member, IEEE) received the B.S. degree in electrical engineering from the University of Chile, Santiago, Chile, in 2001, and the M.S. and Ph.D. degrees in electrical engineering from Boston University, Boston, MA, USA, in 2004 and 2009, respectively.

He is currently an Associate Professor with the Electrical Engineering Department, University of Chile. He leads the Space and Planetary Exploration Laboratory and the Multidisciplinary Laboratory at the Faculty of Physical and Mathematical Sciences,

University of Chile, where the university’s nanosatellite-based space program is being developed. His research interests include ionospheric turbulent plasma, incoherent scatter radar techniques, low-frequency radio astronomy and space instrumentation, as well as nanosatellite technologies.

![](images/261245afff9e51205ccc8c00f0bde79e35d26cf7bb794263ba2f6cca2e28541e.jpg)

Sandra Cespedes ´ (Senior Member, IEEE) received the Engineering degree in telematics and the Diploma degree in organizational IT management from Icesi University, Cali, Colombia, in 2003 and 2007, respectively, and the Ph.D. degree in electrical and computer engineering from the University of Waterloo, Waterloo, ON, Canada, in 2012.

Since 2022, she has been an Assistant Professor with the Department of Computer Science and Software Engineering, Concordia University, Montreal, QC, Canada. From 2014 to 2021, she was an Asso-

ciate Professor with the Department of Electrical Engineering, Universidad de Chile, Santiago, Chile. She currently also serves as an International Researcher with the Advanced Center of Electrical and Electronic Engineering (AC3E), Valpara´ıso, Chile. She is an active contributor to Internet standards at the IETF and the co-author of several RFCs. Her research interests include mobile networking, protocol design for constrained environments and the Internet of Things, near-Earth and deep-space IoT networks, connected vehicles, and cyber–physical systems.

Dr. Cespedes has served as an Associate Editor for leading venues, includ-´ ing IEEE INTERNET OF THINGS JOURNAL, IEEE Vehicular Technology Magazine, and IEEE Internet of Things Magazine.
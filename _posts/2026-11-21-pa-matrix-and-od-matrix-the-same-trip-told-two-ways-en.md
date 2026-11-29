---
layout: post
title: "PA matrix and OD matrix: the same trip told two ways"
lang: en
ref: matriz-pa-e-matriz-od-a-mesma-viagem-contada-de-dois-jeitos
category: "Transport Engineering"
image: /assets/images/posts/matriz-pa-e-matriz-od-a-mesma-viagem-contada-de-dois-jeitos.webp
permalink: /en/2026/11/21/pa-matrix-and-od-matrix-the-same-trip-told-two-ways.html
---

Two tables can describe exactly the same trips in a city and still differ in almost every cell. This is the case of the **Production-Attraction (PA) matrix** and the **Origin-Destination (OD) matrix**. This post explains what each one records, why the transport model uses both, and how to convert one into the other. The two numerical examples come from UK government technical guidance and from a University of California, Irvine course.

![Isometric illustration split in half: on the left, arrows connect residential neighbourhoods to employment centres; on the right, roads, buses and trains with origin and destination markers and clocks; in the centre, arrows in a cycle represent the conversion between the two matrices](/assets/images/posts/matriz-pa-e-matriz-od-a-mesma-viagem-contada-de-dois-jeitos.webp)

## Where these matrices appear

Classic transport planning uses the **four-step model**. The first step is trip generation: how many trips each zone produces and attracts. Next come trip distribution (where the trips go), mode choice (by which mode) and assignment (over which links). The [Transportation Planning Handbook](https://doi.org/10.1002/9781119174660) (p. 239) identifies this model as the most widely used approach to demand forecasting.

The city is divided into **Traffic Analysis Zones (TAZs)**, small areas that work as counting units. A trip matrix is a table in which every row and every column is a zone. Each cell holds how many trips connect that pair.

The question that separates PA from OD is simple: what does the row of the table represent? In the PA matrix, the row is the zone where the trip is **produced**. In the OD matrix, the row is the zone the vehicle or person **physically leaves**.

## PA matrix: anchored to the traveller's home

In **home-based** trips (such as home-work or home-school), production is always the residential end. The direction of travel does not matter: on the way to work and on the way back home, the production zone remains where the person lives. The **attraction** is the activity end, such as the job, the school or the shop. The distinction between the two formats is covered in Appendix D of [TAG Unit M2.2](https://assets.publishing.service.gov.uk/media/5fbfbd998fa8f559e32b4d25/tag-m2-2-base-year-matrix.pdf), technical guidance from the UK Department for Transport. The planning course material from [UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf) also covers it.

As a consequence, the PA matrix for a full day is strongly **asymmetric**. The home-to-work cell accumulates both the outbound and the return trip of that pair of zones. The opposite cell gets little or nothing. This asymmetry is useful information: it shows the imbalance between dormitory neighbourhoods and employment centres.

There is one exception. In **non-home-based** trips (such as work to restaurant or shop to bank), neither end is the home. In this case, the convention treats the origin as the production and the destination as the attraction. These trips are therefore already born in OD format ([TAG Unit M2.1](https://assets.publishing.service.gov.uk/media/69a034423e672177d0bc7710/tag-unit-m21-variable-demand-modelling.pdf)).

## OD matrix: geography, direction and time of day

The OD matrix records physical movement. The **origin** is the point where the movement starts at a given moment, and the **destination** is where it ends. For this reason the OD matrix only makes sense when tied to a period: morning peak, evening peak, inter-peak or the whole day. The [Transportation Planning Handbook](https://doi.org/10.1002/9781119174660) (p. 1068) also treats demand as estimated by time of day.

Over a full day, the OD matrix tends toward **symmetry**: whoever goes from zone i to zone j in the morning usually returns from j to i in the afternoon. The two-zone example from [TAG Unit M2.2](https://assets.publishing.service.gov.uk/media/5fbfbd998fa8f559e32b4d25/tag-m2-2-base-year-matrix.pdf), below, shows this balance. Within a peak, however, it is unbalanced and almost one-directional. The five-zone exercise from [UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf), also below, illustrates the case: in the morning peak, trips only leave the residential zones.

A graduate study from [Virginia Tech](https://vtechworks.lib.vt.edu/server/api/core/bitstreams/946a10c8-15a1-470f-8305-16b282041618/content) adds another difference. In the PA table, the sum of productions in the region equals the sum of attractions. OD matrices by period do not have this property.

## Example with two zones

The teaching example in Appendix D of [TAG Unit M2.2](https://assets.publishing.service.gov.uk/media/5fbfbd998fa8f559e32b4d25/tag-m2-2-base-year-matrix.pdf) uses a region with two zones. In Zone 1 live 10,000 people who work in Zone 2. In Zone 2 live 1,000 people who work in Zone 1. Each makes one outbound and one return trip per day, which gives 22,000 trips.

In the daily PA matrix, the Zone 1 row receives the 20,000 trips of its residents (10,000 outbound plus 10,000 return), all attracted by Zone 2. The Zone 2 row receives 2,000 trips, attracted by Zone 1.

| PA (day) | Zone 1 | Zone 2 |
|---|---|---|
| **Zone 1** | 0 | 20,000 |
| **Zone 2** | 2,000 | 0 |

In the daily OD matrix, what counts is the physical direction. From 1 to 2 go the 10,000 outbound trips of Zone 1 residents and the 1,000 return trips of Zone 2 residents: 11,000 trips. From 2 to 1 go the 1,000 outbound trips of Zone 2 residents and the 10,000 return trips of Zone 1 residents: also 11,000.

| OD (day) | Zone 1 | Zone 2 |
|---|---|---|
| **Zone 1** | 0 | 11,000 |
| **Zone 2** | 11,000 | 0 |

The total is the same in both tables (22,000 trips). The inner cells, however, tell different stories: the PA shows who lives where and works where; the OD shows how much traffic passes in each direction.

## Why the model uses both

The generation and distribution steps work in PA format. Each zone's production depends on household data (population, income), and attraction depends on land use (jobs, enrolments, commercial floor area). Keeping this link allows the model to respond to demographic and land-use changes. The UK variable demand modelling guidance recommends working in PA format, or in a tour structure (trip chains), for this reason ([TAG Unit M2.1](https://assets.publishing.service.gov.uk/media/69a034423e672177d0bc7710/tag-unit-m21-variable-demand-modelling.pdf)).

The traffic assignment step does the opposite. It loads vehicles onto the links of the road network to estimate delay and congestion. For this, it needs to know the direction and time of day of each trip. In the description by [Hoel and co-authors](https://openlibrary.org/isbn/9780495667896) (p. 637), assignment starts from origin-destination pairs and from the rate at which vehicles leave each origin over time. These data form an OD matrix. Therefore, assignment requires OD matrices by period.

The reference books on the four-step model describe the same transition. According to [McNally](https://doi.org/10.1108/9780857245670-003) (p. 15), the matrices that come out of distribution are in PA format. They are converted to OD because route choice requires that format, with an adjustment by time of day. [Ortúzar and Willumsen](https://doi.org/10.1002/9781119993308) record the same point: before assignment, the PA matrix has to become a directional OD matrix.

The Federal Highway Administration (FHWA) report on [multiresolution modeling](https://www.fhwa.dot.gov/publications/research/operations/21082/21082.pdf) records the same requirement for **dynamic traffic assignment** (DTA) and for microsimulation. Both use time-varying OD matrices. Only the abstract of this report could be consulted.

## How to convert PA to OD

The conversion is done immediately before assignment, separating outbound and return trips by time band ([TAG Unit M2.1](https://assets.publishing.service.gov.uk/media/69a034423e672177d0bc7710/tag-unit-m21-variable-demand-modelling.pdf)). The [UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf) material writes the rule as follows:

**T<sub>ij</sub><sup>OD</sup> = PAFactor × T<sub>ij</sub><sup>PA</sup> + APFactor × T<sub>ji</sub><sup>PA</sup>**

The **PAFactor** is the fraction of trips of that purpose that happen in the period in the outbound direction (from production to attraction). The **APFactor** is the fraction that happens in the return direction. The second term uses the **transposed** PA matrix (T<sub>ji</sub> in place of T<sub>ij</sub>). The reason is physical: the return trip of someone who lives in j and works in i is a movement from i to j.

These factors come from the distribution of outbound and return departure times. [Ortúzar and Willumsen](https://doi.org/10.1002/9781119993308) note that this information is best obtained from a household survey. There are also reference values. A [report on demand forecasting parameters](https://doi.org/10.17226/14665) (p. 165) has a table of distributions by time of day, trip purpose and direction.

Over a full day, with balanced outbound and return trips, each factor is one half. Applying this to the two-zone example: half of 20,000 (10,000) plus half of 2,000 (1,000) gives the 11,000 trips from 1 to 2. The calculation for the opposite direction gives the same value, which reproduces the symmetric OD matrix.

## Example with five zones and different time periods

The [UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf) exercise uses a hypothetical region of five zones. Zones 3 and 5 are residential only and produce 300 and 700 home-work trips. Zones 1, 2 and 4 are employment centres and attract 450, 250 and 300 trips. Since only two zones produce and only three attract, the PA matrix fits in a compact 2x3 table, with 1,000 daily trips.

In the exercise's morning peak, the return factor is zero. There are only trips leaving 3 and 5 for 1, 2 and 4. For this reason, the rows of the employment zones are zero in the OD matrix.

In the evening peak, the flow reverses almost entirely: departures leave from 1, 2 and 4 for 3 and 5. A small share of outbound trips remains. To accommodate these flows in both directions, the OD matrix needs the full 5x5 structure. The 2x3 PA matrix becomes a different 5x5 OD matrix for each period.

## From persons to vehicles

Distribution produces **person trips**, and road assignment works with **vehicle trips**. The next step divides each cell of the hourly OD matrix by the **average vehicle occupancy** (AVO), which varies by purpose. In the [UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf) exercise, the occupancy adopted for home-work is about 1.10 persons per vehicle. For other home-based purposes, it is about 1.40.

Commercial vehicle and freight matrices, which are already born in OD format, are added after this. The North Carolina Department of Transportation manual ([NCDOT](https://connect.ncdot.gov/resources/safety/Teppl/TEPPL%20All%20Documents%20Library/Origin-Destination%20Matrix%20Development%20Procedure.pdf)) describes this separation by vehicle class: cars, trucks and tractor-trailers. The same manual covers the conversion of daily volumes into hourly matrices. In the urban logistics literature, [Taniguchi](https://openlibrary.org/isbn/9781482208924) (p. 102) also works with freight OD matrices separated by vehicle type.

## The risk of adjusting only the OD matrix

Field traffic counts and automatic sensors measure only physical flow, that is, OD information. One adjustment technique is the NCHRP 255 iterative balancing, described by [NCDOT](https://connect.ncdot.gov/resources/safety/Teppl/TEPPL%20All%20Documents%20Library/Origin-Destination%20Matrix%20Development%20Procedure.pdf). Another is **OD matrix estimation from counts** (ODME). Both adjust the matrix to reproduce the observed volumes.

The adjustment has a cost. [TAG Unit M2.2](https://assets.publishing.service.gov.uk/media/5fbfbd998fa8f559e32b4d25/tag-m2-2-base-year-matrix.pdf) warns that calibrating the OD matrix directly to counts can undo the consistency with the behaviour that the PA matrix carried. This behaviour is the relationship between where people live and where activities are located. A matrix that matches today's counts does not guarantee a good forecast for a scenario with different land use.

## What to take from this

The PA matrix answers who produces and who attracts trips, and so it feeds generation and distribution. The OD matrix answers where and when traffic passes, and so it feeds assignment. Converting between them depends on outbound and return factors by period and on transposing the matrix. A note on the sources: the two numerical examples come from a government technical document and from course material, rather than from a peer-reviewed paper. The books cited serve as conceptual support. If you work with a demand model, it is worth checking which format each matrix is in before comparing it with counts or loading it onto the network.

## References

- Department for Transport (2020). *TAG Unit M2.1: Variable Demand Modelling*. UK Government. [Link](https://assets.publishing.service.gov.uk/media/69a034423e672177d0bc7710/tag-unit-m21-variable-demand-modelling.pdf).
- Department for Transport (2020). *TAG Unit M2.2: Base Year Demand Matrix Development*. UK Government. [Link](https://assets.publishing.service.gov.uk/media/5fbfbd998fa8f559e32b4d25/tag-m2-2-base-year-matrix.pdf).
- Federal Highway Administration (2021). *Multiresolution Modeling for Traffic Analysis: State-of-Practice and Gap Analysis Report* (FHWA-HRT-21-082). U.S. Department of Transportation. [Link](https://www.fhwa.dot.gov/publications/research/operations/21082/21082.pdf).
- Hoel, L. A., Garber, N. J., Sadek, A. W. (2011). *Transportation Infrastructure Engineering: A Multimodal Integration*. Cengage Learning. [ISBN 9780495667896](https://openlibrary.org/isbn/9780495667896).
- McNally, M. G. (2007). The Four-Step Model. In: *Handbook of Transport Modelling*. Emerald Group Publishing. [DOI](https://doi.org/10.1108/9780857245670-003).
- McNally, M. G. (2024). *CEE 123 Transport Systems 3: Planning & Forecasting, Homework #7: Trip Table Adjustments (Solutions)*. University of California, Irvine. [Link](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf).
- Meyer, M. D. (ed.) (2016). *Transportation Planning Handbook*. Wiley. [DOI](https://doi.org/10.1002/9781119174660).
- North Carolina Department of Transportation (2019). *Origin-Destination Matrix Volume Development Techniques for the North Carolina Department of Transportation*. NCDOT, Transportation Planning Branch. [Link](https://connect.ncdot.gov/resources/safety/Teppl/TEPPL%20All%20Documents%20Library/Origin-Destination%20Matrix%20Development%20Procedure.pdf).
- Ortúzar, J. de D., Willumsen, L. G. (2011). *Modelling Transport*. Wiley. [DOI](https://doi.org/10.1002/9781119993308).
- Cambridge Systematics et al. (2012). *Travel Demand Forecasting: Parameters and Techniques* (NCHRP Report 716). Transportation Research Board. [DOI](https://doi.org/10.17226/14665).
- Taniguchi, E., Thompson, R. G. (eds.) (2015). *City Logistics: Mapping the Future*. CRC Press. [ISBN 9781482208924](https://openlibrary.org/isbn/9781482208924).
- Virginia Tech (2004). *Origin-Destination Trip Table Generation and Estimation Techniques*. VTechWorks. [Link](https://vtechworks.lib.vt.edu/server/api/core/bitstreams/946a10c8-15a1-470f-8305-16b282041618/content).

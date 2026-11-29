---
layout: post
title: "Georeferencing: why does it matter?"
lang: en
ref: georreferenciamento
category: "Geoprocessing"
permalink: /en/2026/03/23/georeferencing.html
image: /assets/images/posts/georreferenciamento.webp
---

Georeferencing assigns geographic coordinates to the points that define the boundaries of a property. In practice, this technique makes it possible to determine the shape, size and location of rural and urban land with precision, providing legal certainty and a solid basis for land-use planning.

![Cadastral plan: rural parcels with boundary vertices on the left, urban grid on the right](/assets/images/posts/georreferenciamento.webp)

In rural areas, mandatory georeferencing of properties is established by Lei 10.267/2001 (Law 10.267/2001) and Decreto 4.449/2002 (Decree 4.449/2002). The measure aims to update records, prevent boundary disputes between neighbors and bring land information together in a single cadastre. In the urban context, the creation of the Cadastro Territorial Multifinalitário (multipurpose territorial cadastre, CTM) and its integration with the Sistema Nacional de Gestão de Informações Territoriais (National System for Territorial Information Management, SINTER) make it possible to organize cadastral data in a standardized, interoperable way, serving public administrations and citizens.

## What are rural and urban areas?

According to the IBGE glossary (the Brazilian Institute of Geography and Statistics), a rural area is characterized by scattered or isolated settlements and by the presence of agricultural and livestock establishments. This classification is based on census sectors identified as villages, rural nuclei, hamlets and rural areas. An urban area, in turn, is defined as a region dominated by artificial, non-agricultural surfaces, with a concentration of dwellings and urban facilities such as buildings, paving and electrical and sanitation networks. Municipal laws set the urban zones for the purposes of IPTU (the municipal property tax) and land subdivision.

For statistical purposes, whether a dwelling is in an urban or rural area follows municipal legislation. Areas of cities (municipal seats), towns (district seats) or isolated urban areas are considered urban; everything outside those perimeters is classified as rural. An IBGE study published by Nexo Jornal shows that 98.3% of Brazilian territory falls into the rural category, against only 1.3% of urban area and 0.4% of water bodies.

## Cadastro Territorial Multifinalitário (CTM) and Mapa Urbano Básico (MUB)

The CTM is an official inventory of the municipal territory. It gathers the data of each parcel, with a unique numerical identifier, and integrates that data into a geographic database. This multipurpose cadastre serves several uses, such as tax management, urban planning, land tenure regularization and environmental control.

For municipalities that do not yet have a digital cadastral base, the CONFEA booklet proposes the Mapa Urbano Básico (basic urban map, MUB), a simplified model that establishes the essential classes and metadata needed to start an urban territorial cadastre. Over time, the MUB can be enriched with new information layers and grow into a complete CTM.

## Rede de Referência Cadastral Municipal (RRCM)

The RRCM (municipal cadastral reference network) consists of points materialized on the ground, with planimetric and altimetric coordinates referenced to the Sistema Geodésico Brasileiro (Brazilian Geodetic System, SGB). This network ensures that all surveys are compatible with one another, tying projects, cadastres and works to a single origin. RRCM points are classified as support, superior and main vertices, according to the type of coordinate adjustment and their link to the SGB geodetic markers.

## Accuracy and tolerances in urban surveys

In urban areas, surveys must be anchored to at least two vertices of the RRCM or the SGB. Positional error is calculated from the variances of the geodetic coordinates, and a tolerance table sets the precision required for each vertex class. For example, high-precision vertices (class M) must show a three-dimensional error of 0.08 m or less. The tolerance for a vertex equals three times its accuracy, which allows distinct surveys with positional differences of up to 0.24 m to be validated for class M vertices. These requirements reflect the complexity of the urban environment, where buildings are denser and property values are higher.

## How does urban georeferencing work in practice?

1. **Planning**: The existence of cadastres and of the RRCM is assessed; the essential layers are defined (terrain, infrastructure, urban planning parameters, property cadastre, environment).
2. **Survey**: Once the boundary vertices are installed and measured, their coordinates are tied to the SGB through the RRCM. The survey must capture building alignments, public roads and infrastructure elements.
3. **Adjustment**: The observations are adjusted by least squares and a technical report is prepared to document the accuracy obtained.
4. **Building the cadastre**: The CTM stores data on parcels and property units, each with a Código de Identificação do Imóvel (property identification code, CIN), and is integrated with the property cadastre and the IPTU.
5. **Certification**: The parcel is validated by a responsible technician and sent to the SINTER, and approval of works and occupancy certificates depends on the cadastre being updated.

## Management and responsibilities

Maintaining the CTM is the municipality's responsibility. A qualified professional must be appointed to answer for the management, validation and certification of parcels. Subdivisions, parcel mergers and infrastructure works must be reported and updated in the territorial cadastre and in the land registry before final approval. This continuous updating ensures that the database reflects the real situation of the territory.

## Final considerations

Rural and urban georeferencing represents a fundamental advance in Brazilian land management. In the countryside, it promotes land tenure regularization and legal certainty. In cities, the creation of the CTM and its integration with the SINTER make it possible to organize cadastral information transparently and interoperably. By delimiting rural and urban areas precisely, Brazil is preparing for more efficient management of its territory, with positive effects on tax collection, infrastructure planning and environmental preservation.

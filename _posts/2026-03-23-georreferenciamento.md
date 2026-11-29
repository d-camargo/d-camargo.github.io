---
layout: post
title: "Georreferenciamento: por que ele é importante?"
lang: pt
ref: georreferenciamento
category: "Geoprocessamento"
image: /assets/images/posts/georreferenciamento.webp
---

O georreferenciamento associa coordenadas geográficas a pontos que definem os limites de uma propriedade. Na prática, essa técnica permite determinar com precisão a forma, a dimensão e a localização de terrenos rurais e urbanos, oferecendo segurança jurídica e uma base sólida para o planejamento territorial.

![Planta cadastral: parcelas rurais com vértices de divisa à esquerda, malha urbana à direita](/assets/images/posts/georreferenciamento.webp)

No meio rural, a obrigatoriedade do georreferenciamento de imóveis consta da Lei 10.267/2001 e do Decreto 4.449/2002. A medida visa atualizar registros, prevenir conflitos de vizinhança e integrar informações fundiárias em um cadastro único. No contexto urbano, a criação do Cadastro Territorial Multifinalitário (CTM) e sua integração ao Sistema Nacional de Gestão de Informações Territoriais (SINTER) permitem organizar dados cadastrais de forma padronizada e interoperável, servindo às administrações públicas e aos cidadãos.

## O que é área rural e área urbana?

Segundo o glossário do IBGE, área rural é caracterizada pela dispersão ou isolamento das ocupações e pela presença de estabelecimentos agropecuários. Essa classificação é feita a partir dos setores censitários identificados como povoados, núcleos rurais, lugarejos e áreas rurais. Já a área urbana é definida como uma região onde predominam superfícies artificiais não agropecuárias, com concentração de domicílios e equipamentos urbanos, como edificações, pavimentação e redes elétrica e sanitária. As leis municipais determinam as zonas urbanas para fins de cobrança do IPTU e parcelamento do solo.

Para fins estatísticos, a localização de um domicílio em área urbana ou rural segue a legislação municipal. Consideram-se urbanas as áreas de cidades (sedes municipais), vilas (sedes distritais) ou áreas urbanas isoladas; tudo o que está fora desses perímetros é classificado como rural. Um estudo do IBGE publicado pelo Nexo Jornal mostra que 98,3 % do território brasileiro se enquadra na categoria rural, contra apenas 1,3 % de área urbana e 0,4 % de corpos d’água.

## Cadastro Territorial Multifinalitário (CTM) e Mapa Urbano Básico (MUB)

O CTM é um inventário oficial do território municipal. Ele reúne dados de cada parcela, com uma identificação numérica única, e integra esses dados em um banco de dados geográfico. Esse cadastro multifinalitário serve a diversos fins, como gestão tributária, planejamento urbano, regularização fundiária e controle ambiental.

Para municípios que ainda não possuem uma base cadastral digital, a cartilha do CONFEA propõe o Mapa Urbano Básico (MUB), um modelo simplificado que estabelece classes e metadados essenciais para iniciar um cadastro territorial urbano. Com o tempo, o MUB pode ser enriquecido com novas camadas de informação, transformando-se em um CTM completo.

## Rede de Referência Cadastral Municipal (RRCM)

A RRCM consiste em pontos materializados no terreno, com coordenadas planialtimétricas referenciadas ao Sistema Geodésico Brasileiro (SGB). Essa rede garante que todos os levantamentos sejam compatíveis entre si, permitindo amarrar projetos, cadastros e obras a uma mesma origem. Os pontos da RRCM são classificados em vértices de apoio, superiores e principais, de acordo com o tipo de ajuste das coordenadas e seu vínculo com os marcos geodésicos do SGB.

## Acurácia e tolerâncias em levantamentos urbanos

No meio urbano, os levantamentos devem estar apoiados em pelo menos dois vértices da RRCM ou do SGB. O erro posicional é calculado a partir das variâncias das coordenadas geodésicas, e existe uma tabela de tolerâncias que determina a precisão exigida para cada classe de vértice. Por exemplo, vértices de alta precisão (classe M) devem apresentar erro tridimensional inferior ou igual a 0,08 m. A tolerância para um vértice equivale a três vezes sua acurácia, o que permite validar levantamentos distintos que apresentem diferenças posicionais de até 0,24 m para vértices classe M. Essas exigências refletem a complexidade do ambiente urbano, onde há maior densidade de construções e valores imobiliários mais altos.

## Como funciona o georreferenciamento urbano na prática?

1. **Planejamento**: Avalia-se a existência de cadastros e da RRCM; definem-se as camadas essenciais (relevo, infraestrutura, parâmetros urbanísticos, cadastro imobiliário, meio ambiente).
2. **Levantamento**: Instalados e medidos os vértices de divisa, suas coordenadas são vinculadas ao SGB via RRCM. O levantamento deve captar alinhamentos prediais, logradouros e elementos de infraestrutura.
3. **Ajustamento**: As observações são ajustadas por mínimos quadrados e é elaborado um laudo técnico comprovando a acurácia obtida.
4. **Montagem do cadastro**: O CTM armazena dados das parcelas e das unidades imobiliárias, cada uma com um Código de Identificação do Imóvel (CIN), integrando-se ao cadastro imobiliário e ao IPTU.
5. **Certificação**: A parcela é validada por um responsável técnico e enviada ao SINTER, condicionando a aprovação de obras e habite-se à atualização do cadastro.

## Gestão e responsabilidades

A manutenção do CTM é responsabilidade do município. É necessário designar um profissional habilitado que responda pela gestão, validação e certificação das parcelas. Parcelamentos, remembramentos e obras de infraestrutura devem ser reportados e atualizados no cadastro territorial e no registro de imóveis antes da aprovação definitiva. Essa atualização contínua garante que o banco de dados reflita a situação real do território.

## Considerações finais

O georreferenciamento rural e urbano representa um avanço fundamental na gestão territorial brasileira. No campo, ele promove a regularização fundiária e a segurança jurídica. Nas cidades, a criação do CTM e sua integração ao SINTER permitem organizar informações cadastrais de forma transparente e interoperável. Ao delimitar de forma precisa as áreas rurais e urbanas, o Brasil se prepara para uma gestão mais eficiente do território, com impactos positivos na arrecadação de impostos, no planejamento de infraestrutura e na preservação do meio ambiente.

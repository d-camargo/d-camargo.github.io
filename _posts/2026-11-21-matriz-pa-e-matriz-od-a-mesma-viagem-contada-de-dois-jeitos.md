---
layout: post
title: "Matriz PA e matriz OD: a mesma viagem contada de dois jeitos"
lang: pt
ref: matriz-pa-e-matriz-od-a-mesma-viagem-contada-de-dois-jeitos
category: "Engenharia de Transportes"
image: /assets/images/posts/matriz-pa-e-matriz-od-a-mesma-viagem-contada-de-dois-jeitos.webp
---

Duas tabelas podem descrever exatamente as mesmas viagens de uma cidade e, ainda assim, ter quase todas as células diferentes. É o caso da **matriz Produção-Atração (PA)** e da **matriz Origem-Destino (OD)**. Este post explica o que cada uma registra, por que o modelo de transportes usa as duas e como passar de uma para a outra. Os dois exemplos numéricos vêm de material técnico do governo britânico e de um curso da Universidade da Califórnia em Irvine.

![Ilustração isométrica dividida ao meio: à esquerda, setas ligam bairros residenciais a polos de emprego; à direita, vias, ônibus e trem com marcadores de origem e destino e relógios; no centro, setas em ciclo representam a conversão entre as duas matrizes](/assets/images/posts/matriz-pa-e-matriz-od-a-mesma-viagem-contada-de-dois-jeitos.webp)

## Onde essas matrizes aparecem

O planejamento clássico de transportes usa o **modelo de quatro etapas**. A primeira é a geração de viagens: quantas viagens cada zona produz e atrai. Depois vêm a distribuição (para onde elas vão), a divisão modal (por qual meio) e a alocação (por quais vias). O [Transportation Planning Handbook](https://doi.org/10.1002/9781119174660) (p. 239) aponta esse modelo como a abordagem mais usada na previsão de demanda.

A cidade é dividida em **Zonas de Análise de Tráfego (ZATs)**, áreas pequenas que funcionam como unidades de contagem. Uma matriz de viagens é uma tabela em que cada linha e cada coluna é uma zona. Cada célula guarda quantas viagens ligam aquele par.

A pergunta que separa PA de OD é simples: o que a linha da tabela representa? Na matriz PA, a linha é a zona onde a viagem é **produzida**. Na matriz OD, a linha é a zona de onde o veículo ou a pessoa **sai fisicamente**.

## Matriz PA: ancorada na casa de quem viaja

Nas viagens **baseadas no domicílio** (em inglês, *home-based*, como casa-trabalho ou casa-escola), a produção é sempre a ponta residencial. Não importa o sentido do deslocamento: na ida ao trabalho e na volta para casa, a zona de produção continua sendo onde a pessoa mora. A **atração** é a ponta da atividade, como o emprego, a escola ou o comércio. A distinção entre os dois formatos é tratada no Apêndice D da [TAG Unit M2.2](https://assets.publishing.service.gov.uk/media/5fbfbd998fa8f559e32b4d25/tag-m2-2-base-year-matrix.pdf), orientação técnica do Departamento de Transportes do Reino Unido. O material do curso de planejamento da [UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf) também trata dela.

Como consequência, a matriz PA de um dia inteiro é fortemente **assimétrica**. A célula residência para trabalho acumula a ida e a volta daquele par de zonas. A célula inversa fica com pouco ou nada. Essa assimetria é informação útil: ela mostra o desequilíbrio entre bairros dormitório e polos de emprego.

Há uma exceção. Nas viagens **não baseadas no domicílio** (*non-home-based*, como trabalho para restaurante ou loja para banco), nenhuma ponta é a casa. Nesse caso, a convenção trata a origem como produção e o destino como atração. Assim, essas viagens já nascem no formato OD ([TAG Unit M2.1](https://assets.publishing.service.gov.uk/media/69a034423e672177d0bc7710/tag-unit-m21-variable-demand-modelling.pdf)).

## Matriz OD: geografia, sentido e horário

A matriz OD registra o movimento físico. A **origem** é o ponto onde o deslocamento começa num momento determinado, e o **destino** é onde ele termina. Por isso a matriz OD só faz sentido associada a um período: pico da manhã, pico da tarde, entrepico ou o dia todo. O [Transportation Planning Handbook](https://doi.org/10.1002/9781119174660) (p. 1068) também trata a demanda como estimada por período do dia.

No dia completo, a matriz OD tende à **simetria**: quem vai da zona i para a zona j de manhã costuma voltar de j para i à tarde. O exemplo de duas zonas da [TAG Unit M2.2](https://assets.publishing.service.gov.uk/media/5fbfbd998fa8f559e32b4d25/tag-m2-2-base-year-matrix.pdf), mais abaixo, mostra esse equilíbrio. Dentro de um pico, porém, ela é desbalanceada e quase unidirecional. O exercício de cinco zonas da [UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf), também mais abaixo, ilustra o caso: no pico da manhã, as viagens só saem das zonas residenciais.

Um estudo de pós-graduação da [Virginia Tech](https://vtechworks.lib.vt.edu/server/api/core/bitstreams/946a10c8-15a1-470f-8305-16b282041618/content) acrescenta outra diferença. Na tabela PA, a soma das produções da região é igual à soma das atrações. As matrizes OD por período não têm essa propriedade.

## Exemplo com duas zonas

O exemplo didático do Apêndice D da [TAG Unit M2.2](https://assets.publishing.service.gov.uk/media/5fbfbd998fa8f559e32b4d25/tag-m2-2-base-year-matrix.pdf) usa uma região com duas zonas. Na Zona 1 moram 10.000 pessoas que trabalham na Zona 2. Na Zona 2 moram 1.000 pessoas que trabalham na Zona 1. Todas fazem uma ida e uma volta por dia, o que dá 22.000 viagens.

Na matriz PA diária, a linha da Zona 1 recebe as 20.000 viagens dos seus moradores (10.000 idas mais 10.000 voltas), todas atraídas pela Zona 2. A linha da Zona 2 recebe 2.000 viagens, atraídas pela Zona 1.

| PA (dia) | Zona 1 | Zona 2 |
|---|---|---|
| **Zona 1** | 0 | 20.000 |
| **Zona 2** | 2.000 | 0 |

Na matriz OD diária, o que conta é o sentido físico. De 1 para 2 seguem as 10.000 idas dos moradores da Zona 1 e as 1.000 voltas dos moradores da Zona 2: 11.000 viagens. De 2 para 1 seguem as 1.000 idas dos moradores da Zona 2 e as 10.000 voltas dos moradores da Zona 1: também 11.000.

| OD (dia) | Zona 1 | Zona 2 |
|---|---|---|
| **Zona 1** | 0 | 11.000 |
| **Zona 2** | 11.000 | 0 |

O total é o mesmo nas duas tabelas (22.000 viagens). As células internas, porém, contam histórias diferentes: a PA mostra quem mora onde e trabalha onde; a OD mostra quanto tráfego passa em cada sentido.

## Por que o modelo usa as duas

As etapas de geração e distribuição trabalham no formato PA. A produção de cada zona depende de dados do domicílio (população, renda), e a atração depende do uso do solo (empregos, matrículas, área comercial). Manter esse vínculo permite que o modelo responda a mudanças demográficas e de uso do solo. A orientação britânica de modelagem de demanda variável recomenda operar em formato PA, ou em estrutura de *tours* (cadeias de viagens), por esse motivo ([TAG Unit M2.1](https://assets.publishing.service.gov.uk/media/69a034423e672177d0bc7710/tag-unit-m21-variable-demand-modelling.pdf)).

A etapa de alocação de tráfego faz o oposto. Ela carrega veículos nos trechos da malha viária para estimar atrasos e congestionamento. Para isso, precisa saber em que sentido e em que horário cada viagem acontece. Na descrição de [Hoel e coautores](https://openlibrary.org/isbn/9780495667896) (p. 637), a alocação parte dos pares origem-destino e da taxa com que os veículos saem de cada origem ao longo do tempo. Esses dados formam uma matriz OD. Logo, a alocação exige matrizes OD por período.

Os livros de referência do modelo de quatro etapas descrevem a mesma passagem. Segundo [McNally](https://doi.org/10.1108/9780857245670-003) (p. 15), as matrizes que saem da distribuição estão no formato PA. Elas são convertidas para OD porque a escolha de rota exige esse formato, com ajuste por período do dia. [Ortúzar e Willumsen](https://doi.org/10.1002/9781119993308) registram o mesmo ponto: antes da alocação, a matriz PA precisa virar uma matriz OD direcional.

O relatório da Federal Highway Administration (FHWA) sobre [modelagem multirresolução](https://www.fhwa.dot.gov/publications/research/operations/21082/21082.pdf) registra a mesma exigência para a **alocação dinâmica de tráfego** (DTA, na sigla em inglês) e para a microssimulação. As duas usam matrizes OD variáveis no tempo. Desse relatório, só o resumo pôde ser consultado.

## Como converter PA em OD

A conversão é feita imediatamente antes da alocação, separando viagens de ida e de volta por faixa horária ([TAG Unit M2.1](https://assets.publishing.service.gov.uk/media/69a034423e672177d0bc7710/tag-unit-m21-variable-demand-modelling.pdf)). O material da [UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf) escreve a regra assim:

**T<sub>ij</sub><sup>OD</sup> = PAFactor × T<sub>ij</sub><sup>PA</sup> + APFactor × T<sub>ji</sub><sup>PA</sup>**

O **PAFactor** é a fração das viagens daquele motivo que acontece no período no sentido de ida (da produção para a atração). O **APFactor** é a fração que acontece no sentido de volta. O segundo termo usa a matriz PA **transposta** (T<sub>ji</sub> no lugar de T<sub>ij</sub>). O motivo é físico: a volta de quem mora em j e trabalha em i é um deslocamento de i para j.

Esses fatores saem da distribuição dos horários de ida e de volta. [Ortúzar e Willumsen](https://doi.org/10.1002/9781119993308) observam que essa informação é melhor obtida em pesquisa domiciliar. Há também valores de referência. Um [relatório de parâmetros de previsão de demanda](https://doi.org/10.17226/14665) (p. 165) traz uma tabela de distribuições por período do dia, por motivo de viagem e por sentido.

No dia completo, com ida e volta equilibradas, cada fator vale metade. Aplicando ao exemplo das duas zonas: metade de 20.000 (10.000) mais metade de 2.000 (1.000) dá as 11.000 viagens de 1 para 2. A conta para o sentido inverso dá o mesmo valor, o que reproduz a matriz OD simétrica.

## Exemplo com cinco zonas e horários diferentes

O exercício da [UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf) usa uma região hipotética de cinco zonas. As zonas 3 e 5 são só residenciais e produzem 300 e 700 viagens casa-trabalho. As zonas 1, 2 e 4 são polos de emprego e atraem 450, 250 e 300 viagens. Como só duas zonas produzem e só três atraem, a matriz PA cabe numa tabela compacta de 2x3, com 1.000 viagens diárias.

No pico da manhã do exercício, o fator de volta é nulo. Só há viagens saindo de 3 e 5 rumo a 1, 2 e 4. Por isso, as linhas das zonas de emprego ficam zeradas na matriz OD.

No pico da tarde, o fluxo se inverte quase todo: as saídas partem de 1, 2 e 4 rumo a 3 e 5. Resta uma parcela pequena de idas. Para acomodar esses fluxos nos dois sentidos, a matriz OD precisa da estrutura completa de 5x5. A matriz PA de 2x3 vira uma OD de 5x5 diferente para cada período.

## De pessoas para veículos

A distribuição produz **viagens-pessoa**, e a alocação viária trabalha com **viagens-veículo**. O passo seguinte divide cada célula da matriz OD horária pela **ocupação média veicular** (AVO, na sigla em inglês), que muda conforme o motivo. No exercício da [UC Irvine](https://sites.its.uci.edu/~mmcnally//cee/cee123/homework/hw7-ad-s24k.pdf), a ocupação adotada para casa-trabalho é de cerca de 1,10 pessoa por veículo. Para outros motivos baseados no domicílio, é de cerca de 1,40.

As matrizes de veículos comerciais e de carga, que já nascem no formato OD, são somadas depois disso. O manual do Departamento de Transportes da Carolina do Norte ([NCDOT](https://connect.ncdot.gov/resources/safety/Teppl/TEPPL%20All%20Documents%20Library/Origin-Destination%20Matrix%20Development%20Procedure.pdf)) descreve essa separação por classe de veículo: automóveis, caminhões e carretas. O mesmo manual trata da conversão de volumes diários em matrizes horárias. Na literatura de logística urbana, [Taniguchi](https://openlibrary.org/isbn/9781482208924) (p. 102) também trabalha com matrizes OD de carga separadas por tipo de veículo.

## O risco de ajustar só a matriz OD

Contagens de tráfego em campo e sensores automáticos medem apenas fluxo físico, ou seja, informação OD. Uma técnica de ajuste é o balanceamento iterativo NCHRP 255, descrito pelo [NCDOT](https://connect.ncdot.gov/resources/safety/Teppl/TEPPL%20All%20Documents%20Library/Origin-Destination%20Matrix%20Development%20Procedure.pdf). Outra é a **estimação de matriz OD por contagens** (ODME, na sigla em inglês). As duas ajustam a matriz para reproduzir os volumes observados.

O ajuste tem um custo. A [TAG Unit M2.2](https://assets.publishing.service.gov.uk/media/5fbfbd998fa8f559e32b4d25/tag-m2-2-base-year-matrix.pdf) alerta que calibrar a matriz OD diretamente por contagens pode desfazer a coerência com o comportamento que a matriz PA carregava. Esse comportamento é a relação entre onde as pessoas moram e onde estão as atividades. Uma matriz que bate com as contagens de hoje não garante uma boa previsão para um cenário com outro uso do solo.

## O que levar daqui

A matriz PA responde a quem produz e quem atrai viagens, e por isso alimenta a geração e a distribuição. A matriz OD responde por onde e quando o tráfego passa, e por isso alimenta a alocação. A conversão entre elas depende de fatores de ida e volta por período e da transposição da matriz. Uma observação sobre as fontes: os dois exemplos numéricos vêm de documento técnico de governo e de material de curso, não de artigo revisado por pares. Os livros citados servem de apoio conceitual. Se você trabalha com um modelo de demanda, vale conferir em que formato está cada matriz antes de comparar com contagens ou carregar na rede.

## Referências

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

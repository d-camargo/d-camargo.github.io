---
layout: post
title: "Lectura del Territorio: cómo diagnosticar la ciudad real con datos abiertos"
lang: es
ref: leitura-do-territorio-plano-diretor
category: "Planificación Urbana"
permalink: /es/2026/06/24/leitura-do-territorio-plano-diretor.html
image: /assets/images/leitura_territorio.webp
---

La Lectura del Territorio es la etapa del Plan Director (*Plano Diretor*) que cambia la ciudad idealizada en el papel por la ciudad que existe. Son nueve mapeos temáticos que se convierten en diagnóstico, y este post muestra cada uno de ellos con las bases de datos abiertos que alimentan el mapa.

![Mapeos temáticos superpuestos a la malla de un territorio municipal](/assets/images/leitura_territorio.webp)

Ya describí [las cinco etapas de elaboración del Plan Director](/es/2026/06/24/passo-a-passo-plano-diretor.html); la Lectura del Territorio es la segunda de ellas, y la que más depende del geoprocesamiento. El objetivo es **espacializar** los problemas: cruzar datos técnicos con la vivencia de la comunidad para descubrir con exactitud *dónde* ocurre cada fenómeno.

Esa lectura se apoya en dos tipos de levantamiento. Los **básicos** son esenciales para municipios de cualquier tamaño y usan datos secundarios (Censos del IBGE, MapBiomas) o registros de la propia alcaldía. Los **complementarios** no son obligatorios, pero profundizan el análisis y señalan caminos más especializados. Ambos exigen una base cartográfica preferentemente georreferenciada, organizada en los mapeos temáticos que siguen.

## 1. Mapeo regional

**Básico:** localiza el sistema vial regional, los núcleos urbanos, las cuencas hidrográficas y las Unidades de Conservación de impacto regional. **Complementario:** identifica flujos y vínculos de empleo, educación y salud entre municipios vecinos, además de infraestructuras compartidas como rellenos sanitarios y represas.

**Fuentes abiertas:** IBGE (mallas municipales y la Base Cartográfica Continua, BCIM); el estudio **REGIC** del IBGE para los flujos y vínculos entre ciudades; ANA/SNIRH para cuencas hidrográficas; el Catastro Nacional de Unidades de Conservación (MMA/ICMBio); y OpenStreetMap o el DNIT para el sistema vial.

## 2. Evolución de la ocupación en el territorio

**Básico:** mediante fotos aéreas comparativas de distintos años, mapea el avance de la mancha urbana y las nuevas ocupaciones rurales, incluidas las áreas irregulares. **Complementario:** evalúa la morfología de esa ocupación (verticalización, densidad constructiva) y el avance de la frontera agrícola.

**Fuentes abiertas:** la serie histórica de **MapBiomas** (cobertura y uso del suelo desde 1985) es el camino más directo; INPE/TerraBrasilis para deforestación e incendios; e imágenes Sentinel (Copernicus) y Landsat (USGS) para composiciones propias entre fechas.

## 3. Caracterización de la población

**Básico:** identifica la concentración poblacional y la distribuye por franjas de ingreso, género, raza/color y edad, mapeando también la presencia de personas en situación de calle. **Complementario:** investiga la percepción de las personas sobre seguridad, iluminación y acceso a servicios.

**Fuentes abiertas:** el **Censo Demográfico del IBGE**, en especial la Base de Informaciones por Sector Censal (el nivel espacial más fino disponible) y SIDRA para los agregados; el CadÚnico (MDS) ayuda a localizar población de bajos ingresos y en situación de calle.

## 4. Uso y ocupación del suelo

**Básico:** mapea densidad poblacional, lotes y terrenos vacíos (vacíos urbanos), patrón constructivo (altura de edificación) y superpone esas áreas al sistema hidrográfico y a las áreas de extracción. **Complementario:** avanza sobre quintas de recreo, tierras públicas, situación de tenencia de la tierra y perfil de las fachadas.

**Fuentes abiertas:** los sectores censales del IBGE para densidad; el catastro inmobiliario municipal (IPTU) para lotes y altura de edificación; MapBiomas para uso del suelo; ANA/SNIRH para hidrografía; y el **SIGMINE de la ANM** para concesiones y áreas de extracción minera.

## 5. Condiciones de infraestructura

**Básico:** relevamiento del alcance y la capacidad de las redes de agua, alcantarillado, recolección de residuos, alumbrado público y equipamientos (escuelas, hospitales, plazas), que revela sobre todo las *áreas no cubiertas*. **Complementario:** localiza drenaje, fallas de telecomunicaciones, puntos reiterados de descarte y áreas de inundación crónica.

**Fuentes abiertas:** el **SNIS** para agua, alcantarillado, residuos y drenaje; CNES/DATASUS para establecimientos de salud; el Censo Escolar del INEP (y QEdu) para escuelas; y los datos abiertos de la **ANATEL** para cobertura de telecomunicaciones.

## 6. Sistema ambiental y servicios ecosistémicos

**Básico:** usa el Catastro Ambiental Rural (CAR) e imágenes de satélite para localizar nacientes, bosques, Áreas de Preservación Permanente (APP) y parques. **Complementario:** mapea áreas degradadas, cartas geotécnicas y las áreas responsables de los principales servicios ecosistémicos del municipio.

**Fuentes abiertas:** el **SICAR** (base del CAR, con APP, Reserva Legal e hidrografía de los inmuebles); MapBiomas y MapBiomas Agua para cobertura y recursos hídricos; y el **Servicio Geológico de Brasil (SGB/CPRM)** para cartas geotécnicas y de susceptibilidad.

## 7. Condiciones de movilidad

**Básico:** mapea la jerarquía vial, líneas y paradas de autobús, áreas servidas y no servidas por transporte colectivo, ciclovías y rutas accesibles. **Complementario:** mapea el flujo de transporte de carga y los puntos de mayor incidencia de accidentes.

**Fuentes abiertas:** **OpenStreetMap** para vialidad, ciclovías y equipamientos; los feeds **GTFS** publicados en los portales municipales de datos abiertos para el transporte colectivo; y, para accidentes, los portales municipales o estatales o los datos abiertos de la PRF (carreteras federales) y de RENAEST/SENATRAN.

## 8. Condiciones de vivienda

**Básico:** espacializa asentamientos precarios, favelas, conventillos y loteos irregulares, cruzándolos con áreas de riesgo y déficit habitacional. **Complementario:** identifica dónde hubo producción de vivienda de bajos ingresos en la última década, la oferta de suelo barato y el patrón constructivo de esa vivienda.

**Fuentes abiertas:** los **Aglomerados Subnormales del IBGE** para favelas y asentamientos precarios; la **Fundación João Pinheiro** para el déficit habitacional municipal; y el SGB/CPRM con el CEMADEN para las áreas de riesgo geológico e hidrológico.

## 9. Emisiones y riesgos climáticos

**Complementario:** mapea las principales fuentes emisoras de gases de efecto invernadero (GEI) del municipio en los sectores de energía, uso de la tierra, agropecuaria, industria y residuos, orientando acciones de mitigación.

**Fuentes abiertas:** el **SEEG** (estimaciones de emisiones por municipio y por sector); MapBiomas para los cambios de uso de la tierra; y **AdaptaBrasil (MCTI)** para índices de riesgo y vulnerabilidad climática.

## Del mapa al Cuadro Síntesis

La consolidación de esos nueve mapeos, sumada a los debates comunitarios, produce el **Cuadro Síntesis de la Lectura del Territorio**: el diagnóstico espacial que señala objetivamente dónde están los problemas que se deben enfrentar en la etapa de propuestas. Vale un recordatorio práctico: cada base se abre con escala, recorte y fecha de referencia distintos; estandarizar el sistema de coordenadas, el año base y la unidad territorial es la mitad del trabajo antes de que cualquier mapa tenga sentido.

Si vas a armar la base cartográfica de una Lectura del Territorio y quieres intercambiar ideas sobre cómo cruzar esas fuentes en QGIS, escríbeme por correo ([eng.dcamargo@outlook.com.br](mailto:eng.dcamargo@outlook.com.br)) o por [WhatsApp](https://wa.me/553135653353).

---

### Referencia

MINISTÉRIO DO DESENVOLVIMENTO REGIONAL; MINISTÉRIO DO MEIO AMBIENTE. *Guia para Elaboração e Revisão de Planos Diretores*. [S.l.: s.n., 2022].

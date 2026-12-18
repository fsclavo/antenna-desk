# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Spanish translations for the evidence registry text.

The evidence registry stays in the domain and keeps the original bibliographic
references.  Reports request ``evidence.<template>.<field>`` from the report
labeler; a missing field falls back to the English registry text.
"""

from __future__ import annotations

EVIDENCE_SPANISH: dict[str, dict[str, str]] = {
    "wire_dipole": {
        "source": (
            "NEC-2 User's Guide, ejemplos 1 y 3; ARRL Antenna Book, 24.ª ed., cap. 2, pág. 2.12"
        ),
        "tolerance": "0,05 Ω de impedancia; 0,15 dB de ganancia",
        "limitation": (
            "Solo espacio libre y los casos de suelo publicados. La flecha "
            "opcional del hilo usa una aproximación parabólica de nueve "
            "segmentos y no forma parte de la comparación con la referencia "
            "publicada."
        ),
    },
    "folded_dipole": {
        "source": (
            "ARRL Antenna Book, 24.ª ed., cap. 2, págs. 2.12-2.13: un dipolo "
            "plegado de conductores iguales tiene la misma ganancia y cuatro "
            "veces la resistencia"
        ),
        "tolerance": "0,2 dB de ganancia; 0,5 en la relación de resistencia",
        "limitation": "No hay referencia independiente de impedancia absoluta.",
    },
    "folded_dipole_vertical": {
        "source": (
            "Derivado de la geometría publicada del dipolo plegado horizontal "
            "girándolo 90° sobre su eje largo; los conductores largos quedan "
            "horizontales, el plano del lazo se vuelve vertical y la "
            "alimentación queda en el conductor inferior. Se verifica por "
            "invariancia rotacional en espacio libre y pruebas de sensatez con "
            "suelo perfecto y finito."
        ),
        "tolerance": (
            "No hay referencia independiente de ganancia o impedancia para el plano vertical."
        ),
        "limitation": (
            "La variante de plano vertical hereda el modelo horizontal del "
            "dipolo plegado, sigue polarizada horizontalmente y no está medida "
            "por separado."
        ),
    },
    "cobweb": {
        "source": (
            "S. Hunt, G3TXQ, «Cobweb Antenna» (2012): tabla de cinco bandas de "
            "hilo por lado, centro a esquina y ROE medida a 25 ft; la comparación "
            "de patrón de 20 m del modelo EZNEC ARRL/MFJ-1836H es solo contexto"
        ),
        "tolerance": (
            "±2 % en la resonancia del centro de banda; ±2 Ω en la resistencia "
            "de ~12 Ω de 20 m antes del transformador; ROE ≤1,5 como puerta de "
            "regresión en el centro de banda ajustado"
        ),
        "limitation": (
            "El arnés de alimentación común y el transformador 4:1 ideal son "
            "aproximaciones de instalación. No están validadas las pérdidas del "
            "balún, la corriente de modo común, el factor de velocidad del "
            "aislamiento, el acoplamiento entre bandas, el ancho de banda ni la "
            "ganancia absoluta; la comparación de ganancia de 20 m no es una "
            "tolerancia del producto."
        ),
    },
    "loop": {
        "source": (
            "ARRL Antenna Book, 24.ª ed., cap. 5, pág. 5.4, para el caso "
            "cuadrado; la corrección poligonal es una regla inicial calibrada"
        ),
        "tolerance": "15 Ω solo para el preset cuadrado",
        "limitation": (
            "El delta y los polígonos de cantidad de lados arbitraria son estructurales."
        ),
    },
    "quad_loop": {
        "source": (
            "ARRL Antenna Book, 24.ª ed., cap. 5, pág. 5.4: aproximadamente 120 Ω en resonancia"
        ),
        "tolerance": "15 Ω",
        "limitation": "Solo la geometría cuadrada publicada.",
    },
    "delta_loop": {
        "source": (
            "ON4UN, Low-Band DXing, cap. 10: la circunferencia resonante del "
            "lazo delta es aproximadamente 1,05-1,06 longitudes de onda"
        ),
        "tolerance": "1% en la circunferencia resonante",
        "limitation": (
            "Solo la circunferencia; la impedancia de alimentación y la "
            "polarización dependen de la posición de alimentación y la altura."
        ),
    },
    "magnetic_loop": {
        "source": (
            "Geometría de lazo pequeño con un capacitor de sintonía serie "
            "ideal; no hay referencia numérica independiente para el diseño "
            "generado"
        ),
        "tolerance": "No aplicable (estructural)",
        "limitation": (
            "El capacitor es un elemento RLC serie ideal con ESR opcional; el "
            "lazo de acoplamiento, la tensión del capacitor y los mecanismos "
            "detallados de pérdida no están modelados. Sintonizá la "
            "capacitancia con el solver o una medición."
        ),
    },
    "vertical": {
        "source": (
            "Reglas prácticas de longitud de ARRL: 234/f para una vertical de "
            "cuarto de onda y 585/f para una vertical de 5/8 de onda"
        ),
        "tolerance": "0,5% en la longitud del radiador",
        "limitation": (
            "La ganancia y la impedancia de alimentación dependen de la "
            "cantidad de radiales, el suelo y cualquier sombrero capacitivo; "
            "esos factores no están validados independientemente."
        ),
    },
    "loaded_vertical": {
        "source": (
            "K7MEM, «Short Loaded Vertical», citando ARRL Antenna Book, 17.ª "
            "ed., págs. 16-5 a 16-11: un látigo de 102 in a 14,1 MHz necesita "
            "una bobina de carga de base de 4,511 µH"
        ),
        "tolerance": (
            "5% en la longitud del látigo de 102 in y en la inductancia de 4,511 µH de la bobina"
        ),
        "limitation": (
            "Solo el ejemplo móvil publicado de 14,1 MHz tiene referencia. La "
            "bobina es una carga serie ideal; la Q de la bobina, el suelo y la "
            "instalación móvil no están modelados. Las demás verticales "
            "cargadas siguen siendo experimentales."
        ),
    },
    "yagi": {
        "source": (
            "Preset NBS TN-688 de 5 elementos, 9,2 dBd (11,35 dBi); comparador "
            "gamma Cebik de 28 MHz (B: solo comparación de modelo publicado)"
        ),
        "tolerance": (
            "0,5 dB solo para el preset NBS; el comparador gamma B y la "
            "geometría/optimizador del producto C no tienen tolerancia numérica "
            "de exactitud ni declaración A"
        ),
        "limitation": (
            "Solo el preset NBS publicado a 50,1 MHz tiene referencia; el valor "
            "inicial del editor a 145,000 MHz está escalado desde él y es un "
            "punto de partida heurístico. Las geometrías editadas son "
            "experimentales. El elemento alimentado plegado opcional y la "
            "adaptación beta/hairpin cambian la impedancia de alimentación y no "
            "tienen referencia independiente de impedancia. Las puntas cónicas "
            "son solo geométricas; la corrección por montaje en el boom no está "
            "modelada. La adaptación gamma usa el camino experimental de onda "
            "completa solo MoMWire: el comparador Cebik de 28 MHz es B (modelo "
            "publicado, no medición), mientras que la geometría, los "
            "conectores, el capacitor serie, la segmentación, la UI y el "
            "optimizador gamma del producto son C, sin A, sin referencia gamma "
            "medida y sin declaración de exactitud. El barrido GM1 de 18 casos "
            "mostró una división persistente NEC-4/corrected-MININEC (nec2c "
            "55,56 - j4,75 Ω / 5,79 dBi / AGT 0,9336 vs MoMWire bs2 49,48 - "
            "j2,39 Ω / 6,23 dBi / AGT 1,0278); ningún caso cumplió la "
            "tolerancia gamma entre motores (5 Ω / 0,3 dB / 0,05 AGT). nec2c "
            "rechaza gamma sin respaldo; la red equivalente L/Pi/T sigue siendo "
            "el camino del producto."
        ),
    },
    "moxon": {
        "source": ("L. B. Cebik, W4RNL, «The Moxon Rectangle: A Review», tabla 1 y texto"),
        "tolerance": (
            "1,5 Ω real; 5 Ω de reactancia; 0,3 dB de ganancia; mejor que 30 dB "
            "de relación frente/espalda"
        ),
        "limitation": (
            "Con referencia solo a 14,17 MHz; las dimensiones escaladas a otra "
            "frecuencia o editadas son un punto de partida heurístico."
        ),
    },
    "ocfd": {
        "source": ("R. Sanders, VK2WB, «Analysis of the Off Centre Fed (OCF) dipole», tabla 1"),
        "tolerance": ("Rango publicado de 200-350 Ω, no una tolerancia numérica estricta"),
        "limitation": ("La fuente no especifica completamente su modelo de suelo EZNEC."),
    },
    "inverted_v": {
        "source": (
            "ARRL, «Wire Antennas for the Beginner»: la longitud total de la V "
            "invertida de 120 grados es 465,6/f MHz en pies"
        ),
        "tolerance": "1% en la longitud total para el caso de 120 grados",
        "limitation": (
            "El caso de 90 grados y la desintonía por suelo usan reglas "
            "iniciales empíricas separadas; la ganancia y la impedancia de "
            "alimentación no están validadas independientemente."
        ),
    },
    "inverted_l": {
        "source": (
            "Geometría inicial de hilo alimentado en el extremo y doblado; no "
            "hay referencia numérica independiente"
        ),
        "tolerance": "No aplicable (estructural)",
        "limitation": (
            "El largo vertical, el tramo horizontal, el suelo y la adaptación "
            "determinan el resultado; sintonizalos con el solver o una medición."
        ),
    },
    "fan_dipole": {
        "source": ("Regla inicial de media onda por banda; el acoplamiento mutuo no está modelado"),
        "tolerance": "No aplicable (estructural)",
        "limitation": (
            "Un abanico acoplado no es una combinación en paralelo de dipolos independientes."
        ),
    },
    "trap_dipole": {
        "source": (
            "RSARS, «W3DZZ Multi-band Antenna 80-40-20-15-10m»: secciones "
            "interior de 33 ft y exterior de 22 ft, trampas de 7,1 MHz, "
            "5,024 µH y 100 pF"
        ),
        "tolerance": ("1% en las secciones de 33/22 ft; 2% en la resonancia de la trampa"),
        "limitation": (
            "La línea de alimentación y el sintonizador no están modelados; la "
            "trampa es un LC paralelo ideal, y las dimensiones iniciales por "
            "defecto son un dipolo con trampas de tamaño completo para 80/20 m, "
            "no el W3DZZ."
        ),
    },
    "t2fd": {
        "source": "Regla inicial de banda ancha wide-long de Cebik",
        "tolerance": "No es una tolerancia numérica estricta",
        "limitation": "La resistencia de terminación y el transformador son ideales.",
    },
    "endfed": {
        "source": (
            "Kit ARRL de antena de media onda alimentada en el extremo: 66 ft "
            "en 40 m, 33 ft en 20 m, 16 ft en 10 m, transformador 49:1, "
            "aproximadamente 2500 Ω; PA9X: contrapeso de 0,05λ de la longitud "
            "de onda más larga"
        ),
        "tolerance": (
            "5% en la longitud del hilo de media onda; contrapeso de 0,05λ; relación 49:1"
        ),
        "limitation": (
            "El transformador 49:1 es una relación ideal; el contrapeso es un "
            "hilo recto; la altura, el suelo y el choke de modo común no están "
            "modelados."
        ),
    },
    "sloper": {
        "source": (
            "Manual del operador de la Chameleon Antenna CHA LEFS Feather: "
            "radiador EFHW de 66,5 ft, transformador 49:1, extremo lejano a "
            "unas 25 ft, transformador de alimentación a unas 3 ft; patrones "
            "sloper probados en 40/20/15/10 m"
        ),
        "tolerance": "5% en la longitud del radiador y las alturas de instalación",
        "limitation": (
            "El transformador, la línea de alimentación, el choke y el "
            "acoplamiento con el sitio no están modelados; el sloper por "
            "defecto del editor va de 10 m a 0,5 m, así que la geometría "
            "publicada es un punto de partida, no el valor por defecto."
        ),
    },
    "shortened_endfed_80_10": {
        "source": (
            "Steve Nichols G0KYA, «A shortened multi-band End-Fed Half Wave "
            "(EFHW) antenna for 80-10m»; EA7EER, «Antena End Fed para "
            "10-15-20-40 y 80 m»; G4WIF, «End Fed Half Wave Antenna» "
            "(20,35 m + 110 µH + 2,39 m, 49:1, 100 pF)"
        ),
        "tolerance": (
            "Dimensiones iniciales: tramo inferior de 20,35 m, bobina de 110 µH "
            "y tramo superior de 2,39 m; ROE publicada 1,2-3,0 en 80 m y "
            "1,0-1,2 en 40 m"
        ),
        "limitation": (
            "Solo dimensiones iniciales; la instalación publicada en L invertida "
            "se modela como un hilo recto. El transformador, el capacitor de "
            "adaptación de 100 pF, el choke de modo común, el suelo y las "
            "pérdidas de adaptación no están modelados. La comparación citada "
            "está 8-12 dB por debajo de un dipolo en 80 m. La geometría escalada "
            "o editada es experimental."
        ),
    },
    "shortened_endfed_40_10": {
        "source": (
            "radioaficion.com, diseño PA0EJH, esquema kx4o: EFHW acortada de "
            "40-20-10 m con tramo inferior de 10,01 m, bobina de 23 µH, tramo "
            "superior de 1,85 m, transformador 49:1 y capacitor de adaptación "
            "de 100 pF"
        ),
        "tolerance": (
            "Solo dimensiones iniciales; no hay tolerancia independiente publicada de R/X o patrón"
        ),
        "limitation": (
            "La unidad de adaptación, el capacitor de 100 pF, el choke, el suelo "
            "y la instalación no están modelados, y el modelo usa un hilo "
            "recto. CA4EMT documenta otra variante de 40-20-10 (34 µH, tramo "
            "superior de 1,6 m, 1:8, 150 pF); este preset sigue el esquema de "
            "23 µH/100 pF. La geometría escalada o editada es experimental."
        ),
    },
    "random_wire": {
        "source": "Geometría de hilo aleatorio con plan de bandas asistido por sintonizador",
        "tolerance": "No aplicable (estructural)",
        "limitation": "No se declara precisión.",
    },
    "g5rv": {
        "source": ("Dimensiones G5RV publicadas; modelo de línea de transmisión sin pérdidas"),
        "tolerance": "No es una tolerancia numérica estricta",
        "limitation": (
            "La pérdida de la línea no está modelada; la adaptación depende de la instalación."
        ),
    },
    "zs6bkw": {
        "source": (
            "Valores de ROE en espacio libre de Cebik/W4RNL: 1,15, 1,47 y 1,56 "
            "en 7,15/14,175/28,8 MHz; variante comercial de 27,5 m / 450 Ω"
        ),
        "tolerance": (
            "Banda de regresión de 0,3 de ROE para nec2c contra los valores "
            "publicados del modelo en 40/20/10 m; no es una tolerancia de "
            "exactitud ni de medición"
        ),
        "limitation": (
            "Modelo de línea sin pérdidas. El stub de fuente de 0,1 m es más "
            "corto que la longitud mínima de segmento recomendada por NEC, por "
            "lo que las bandas bajas informan una advertencia de segmentación; "
            "la banda de 0,3 de ROE es una puerta de regresión, no una "
            "afirmación de exactitud publicada."
        ),
    },
    "zepp": {
        "source": (
            "ARRL Antenna Book, 24.ª ed., cap. 20: un Zepp verdadero es un "
            "radiador de media onda alimentado en el extremo, adaptado por una "
            "línea de hilos abiertos de cuarto de onda; W8JI, «End-fed vertical "
            "J-pole and horizontal Zepp»: un stub de 1/4λ que alimenta un "
            "elemento de 1/2λ con un balun de corriente 1:1 en el sintonizador"
        ),
        "tolerance": (
            "5% en las longitudes iniciales de media onda y cuarto de onda; la "
            "separación y el radio de los conductores determinan la impedancia "
            "del stub"
        ),
        "limitation": (
            "Solo dimensiones iniciales. El choke de modo común 1:1, la línea "
            "de alimentación coaxil, la corriente de modo común y la instalación "
            "no están modelados; el balance del stub se degrada en armónicos "
            "pares y la adaptación requiere sintonía."
        ),
    },
    "j_pole": {
        "source": (
            "M0UKD, «Slim Jim and J Pole calculator»: un J Pole mide 0,75λ de "
            "alto, con un radiador de 0,5λ y un stub de adaptación de 0,25λ; "
            "ARRL QST, feb. 2003, dimensiones convencionales de J-pole para 2 m"
        ),
        "tolerance": (
            "1% en las secciones de media onda y cuarto de onda; 10% en la "
            "altura total respecto de la construcción ARRL para 2 m"
        ),
        "limitation": (
            "Solo dimensiones iniciales; el desplazamiento de alimentación de "
            "50 Ω, el suelo, el mástil y el acoplamiento con la línea de "
            "alimentación no están validados independientemente."
        ),
    },
    "slim_jim": {
        "source": (
            "F. Judd, G2BCX, «Slim Jim - 2 metre aerial», Practical Wireless, "
            "1978: unos 60 in en total a 145 MHz; calculadora M0UKD: radiador "
            "de 0,5λ sobre un stub de 0,25λ con una pequeña separación"
        ),
        "tolerance": (
            "1% en las secciones de media onda y cuarto de onda; 5% en la longitud total a 2 m"
        ),
        "limitation": (
            "Solo dimensiones iniciales; el punto de alimentación, la separación "
            "del pliegue y el efecto de la línea de alimentación no están "
            "validados independientemente."
        ),
    },
    "ringo": {
        "source": "Geometría inicial del radiador y anillo Ringo",
        "tolerance": "No aplicable (estructural)",
        "limitation": "No hay referencia numérica independiente.",
    },
    "flower_pot": {
        "source": (
            "VK2ZOI, «The Flower Pot Antenna»: feed físico en el fondo del choke, "
            "choke de 45 mm y cortes de coaxil de 0,457 m superior y 0,447 m "
            "inferior; relevamiento de 6 m de VK4PK con choke de 63 mm y cortes de "
            "1,273 m superior y 1,245 m inferior"
        ),
        "tolerance": (
            "Alrededor de 1% en los largos de corte y choke publicados de 2 m y "
            "6 m; el estimador de 0,44λ es una regla inicial"
        ),
        "limitation": (
            "Solo construcción física publicada. El modelo NEC aplica una escala "
            "eléctrica separada de 1,087 centrada en la fuente equivalente de la "
            "unión de brazos, no en el feed físico. Impedancia, ganancia, ancho de "
            "banda, suelo, mástil y comportamiento real del choke no están "
            "validados; el choke es ideal y no forma parte de la geometría."
        ),
    },
    "half_square": {
        "source": (
            "L. B. Cebik, W4RNL, «SCVs: A Family Album», tabla 1 (7,15 MHz): "
            "62,4 ft horizontal por 39 ft vertical, aproximadamente 4,6 dBi y "
            "65 ohm"
        ),
        "tolerance": ("5% en las dimensiones horizontal y vertical escaladas por frecuencia"),
        "limitation": (
            "Solo geometría inicial publicada de espacio libre y máxima "
            "ganancia. El patrón, la impedancia de alimentación, el suelo, la "
            "altura de los soportes, la línea de alimentación y la red de "
            "adaptación no están validados independientemente."
        ),
    },
    "bobtail_curtain": {
        "source": (
            "L. B. Cebik, W4RNL, «SCVs: A Family Album», tabla 1 (7,15 MHz): "
            "125 ft horizontal por 38 ft vertical, aproximadamente 6,3 dBi y "
            "40 ohm en la unión del hilo central con el horizontal superior"
        ),
        "tolerance": ("5% en las dimensiones horizontal y vertical escaladas por frecuencia"),
        "limitation": (
            "Solo geometría inicial publicada de espacio libre y máxima "
            "ganancia. El patrón, la impedancia de alimentación según la altura "
            "de alimentación, el suelo, la altura de los soportes y la línea de "
            "alimentación no están validados independientemente."
        ),
    },
    "biquad": {
        "source": (
            "Martybugs, «Biquad Antenna Construction» (según Trevor Marshall), "
            "2,44 GHz: dos lazos cuadrados con lados de cuarto de onda (unos "
            "31 mm), separación de reflector de 15 mm y reflector sólido "
            "cuadrado de 123 mm; 11-12 dBi medidos"
        ),
        "tolerance": "2% en el lado del lazo; 10% en la separación del reflector",
        "limitation": (
            "Solo el lado del lazo y la separación iniciales tienen referencia. "
            "El modelo usa un reflector de rectángulo de hilos y rieles "
            "compartidos, no el reflector sólido publicado, por lo que no se "
            "reproducen la ganancia, la impedancia de alimentación, el ancho de "
            "banda ni los efectos del suelo. Sintonizá o medí la antena "
            "instalada."
        ),
    },
    "double_biquad": {
        "source": (
            "Martybugs, «Double Biquad Antenna», 2,4 GHz: dos biquads lado a "
            "lado sobre un reflector sólido de 110 x 220 mm, aproximadamente "
            "13-14 dBi; la plantilla es una pila vertical de cuatro lazos con "
            "reflector de hilos"
        ),
        "tolerance": "No aplicable (discrepancia estructural)",
        "limitation": (
            "El doble biquad publicado es un par lado a lado sobre un reflector "
            "sólido, mientras que la plantilla apila cuatro lazos verticalmente "
            "alrededor de rieles compartidos con un reflector de hilos. La "
            "topología diferente cambia la distribución de corriente y la "
            "impedancia de alimentación, así que la ganancia y las dimensiones "
            "publicadas no son una referencia directa. Se mantiene experimental."
        ),
    },
    "beverage": {
        "source": (
            "W. Silver, N0AX, y F. Donovan, W3LPL, «The Beverage Antenna, 100 "
            "Years Later», QST, noviembre de 2021, págs. 55-57: longitud "
            "inicial de una longitud de onda, terminación de 500 ohm y altura "
            "típica de 6-10 ft"
        ),
        "tolerance": (
            "1% en la longitud inicial de una longitud de onda; terminación nominal de 500 ohm"
        ),
        "limitation": (
            "Solo la longitud inicial, la terminación y la regla de altura "
            "tienen referencia. La alimentación y la terminación son tramos "
            "verticales cortos a tierra, no un sistema de tierra completo. El "
            "transformador de alimentación ideal 9:1 es un supuesto práctico de "
            "adaptación, no un valor publicado. La ganancia, el patrón, la "
            "eficiencia de terminación, la conductividad del suelo y la línea de "
            "alimentación no están validadas independientemente."
        ),
    },
    "loaded_dipole": {
        "source": (
            "R. Hiller, W5RH, «Designing a Coil-Loaded (short) Dipole», BVARC, "
            "3,91 MHz: 62 ft en total, bobinas a aproximadamente 50% hacia cada "
            "lado, 38,6 uH cada una; resistencia de alimentación EZNEC de "
            "8/21/25 ohm a 25/35/50 ft"
        ),
        "tolerance": "No aplicable (modelo de suelo no especificado)",
        "limitation": (
            "El ejemplo publicado es un dipolo portátil específico de 3,91 MHz "
            "y 62 ft; su modelo de suelo EZNEC no se indica, así que la "
            "resistencia de alimentación no se pudo reproducir de forma "
            "confiable. Los valores por defecto genéricos de la plantilla usan "
            "una posición de bobina diferente. La Q de la bobina, la pérdida de "
            "núcleo, la autocapacitancia, la resistencia de contacto de los "
            "enlaces y la instalación portátil no están modelados. Se mantiene "
            "experimental."
        ),
    },
    "phased_vertical": {
        "source": (
            "Radiadores verticales separados un cuarto de onda con progresión "
            "ideal lineal de fase y amplitud; no hay referencia numérica "
            "independiente para el arreglo generado"
        ),
        "tolerance": "No aplicable (estructural)",
        "limitation": (
            "El solver de hilos incluye el acoplamiento mutuo, pero la red "
            "combinadora, la adaptación por elemento, la pérdida de la línea de "
            "alimentación, la eficiencia de la pantalla de radiales y la "
            "instalación no están modeladas. La impedancia y la ROE informadas "
            "se refieren solo a la alimentación principal. Verificá el patrón y "
            "la adaptación con el solver o una medición."
        ),
    },
    "stacked_yagi": {
        "source": (
            "Dos a cuatro Yagis idénticos en una pila vertical con fuentes "
            "ideales de amplitud y fase; no hay referencia numérica independiente "
            "ni medición publicada de apilado"
        ),
        "tolerance": "No aplicable (estructural)",
        "limitation": (
            "El solver de hilos incluye el acoplamiento mutuo, pero no se modelan "
            "el divisor de potencia, el hardware de las líneas de fase, las "
            "pérdidas del divisor, el ajuste por nivel ni el mástil compartido. "
            "La impedancia y la ROE informadas se refieren solo al nivel 1. Los "
            "niveles adicionales son fuentes de tensión ideales. No se declara "
            "ganancia de apilado; verificá separación, fase y ajuste con el "
            "solver o una medición."
        ),
    },
    "dual_polarization_yagi": {
        "source": (
            "Spike DP1 a 145 MHz en NEC2C: un Yagi NBS de cinco elementos "
            "copiado en horizontal y vertical con separación longitudinal "
            "simétrica; DP3 agrega un híbrido de cuadratura de línea ramificada "
            "ideal y dos líneas internas. No se usa una medición publicada de "
            "Yagi cruzado ni datos medidos del híbrido"
        ),
        "tolerance": "No aplicable (estructural; híbrido ideal)",
        "limitation": (
            "El Yagi base es un diseño inicial NBS escalado. La geometría "
            "cruzada, la separación por defecto de 0,025 longitudes de onda, el "
            "puerto inactivo abierto, las fuentes ideales y las métricas CP no "
            "están validadas. El híbrido de línea ramificada, la terminación "
            "aislada, las líneas de puerto, las redes de adaptación y los "
            "transformadores son ideales; el híbrido es de banda estrecha. No se "
            "modelan el boom, los soportes de elementos, la interacción con el "
            "mástil, el relé ni el comportamiento medido del híbrido. Los modos "
            "H/V siguen informando el puerto primario; el modo híbrido informa la "
            "entrada del híbrido. Las esquinas de tolerancia de ramas son una "
            "verificación acotada a la frecuencia de diseño de las cuatro ramas "
            "del híbrido; se excluyen líneas de puerto, redes de adaptación y "
            "transformadores. La ganancia CP, la relación axial y el aislamiento "
            "son descriptivos hasta que exista una medición o una referencia "
            "publicada de Yagi cruzado; no se declara exactitud de ganancia ni de "
            "polarización."
        ),
    },
    "log_periodic": {
        "source": (
            "L. B. Cebik, W4RNL, 'A 10-Meter LPDA', fase 3 (28-30 MHz, "
            "elementos de 1,0 pulg, línea de fase de 75 Ω); ARRL Antenna Book, "
            "21.ª ed., cap. 10, tabla 2 (geometría tau/sigma)"
        ),
        "tolerance": (
            "Referencia publicada de Cebik para 10 m en NEC-4: 0,05 dB de "
            "ganancia y 0,5 dB de relación delante/atrás a 29 MHz; 1 % en los "
            "largos y separaciones generados"
        ),
        "limitation": (
            "El rendimiento se compara con un modelo NEC-4 publicado, no con una "
            "medición. La referencia es un diseño de 28-30 MHz en espacio libre a "
            "29 MHz; la geometría escalada o editada es un punto de partida. El "
            "modelo es sin pérdidas, no incluye balun ni pérdida de línea, y no "
            "incluye stub trasero ni interacción con boom o mástil. El diseño de "
            "hilo ARRL de 7 MHz es una agrupación en V con elementos inclinados y "
            "no se reproduce con esta familia de elementos rectos. La "
            "comprobación de impedancia de 52 Ω es una línea base de regresión "
            "de nec2c, no una tolerancia publicada."
        ),
    },
    "quad_beam": {
        "source": (
            "Lazos cuadrados de lado cuarto de onda con reflector escalado y "
            "director opcional, separación de un quinto de onda y alimentación "
            "en el centro de un lado; no hay referencia numérica independiente "
            "para el haz generado"
        ),
        "tolerance": "No aplicable (estructural)",
        "limitation": (
            "Los lazos cuadrados son polígonos ideales de hilos delgados. Los "
            "separadores, los efectos del boom y el mástil, el recorrido de la "
            "línea de alimentación y la red de adaptación no están modelados. "
            "El lado de cuarto de onda y la separación de un quinto de onda son "
            "heurísticas iniciales; la ganancia, la relación frente/espalda y "
            "la impedancia de alimentación no están validadas independientemente."
        ),
    },
    "quagi": {
        "source": (
            "N6NB (W. Overbeck), «The VHF Quagi», QST de abril de 1977, y «The "
            "Long-Boom Quagi», QST de febrero de 1978: rangos de ganancia medida "
            "de 12-13 dBd para 8 elementos en 2 m y de 14-15 dBd para 15 "
            "elementos en 432 MHz; Cebik, W4RNL, «Quagi and Yagi on 2 Meters» "
            "(2001): geometría de 7/8 elementos derivada de WB4WEN y del ARRL "
            "Handbook con ROE/relación frente-espalda modeladas en 2 m; ARRL "
            "Antenna Book, 18.ª ed., tabla 19: geometría de 15 elementos para "
            "432 MHz"
        ),
        "tolerance": (
            "1 % en las dimensiones publicadas; ROE directa a 50 Ω ≤1,9:1 en "
            "144-148 MHz para el WB4WEN/Cebik de 2 m (la regresión acepta "
            "≤2,0:1); relación frente-espalda ≥20 dB en 144-148 MHz para 8 "
            "elementos (se acepta ≥17 dB); ganancia medida de 12-13 dBd para "
            "el N6NB de 8 elementos en 2 m (se acepta 11-14 dBd); en 70 cm la "
            "relación frente-espalda y la ROE de 15 elementos son solo líneas "
            "base del modelo"
        ),
        "limitation": (
            "Los rangos de ganancia medida corresponden solo a las geometrías "
            "N6NB de 8 elementos en 2 m y de 15 elementos en 432 MHz, no al "
            "Cebik de 8 elementos ni al Quagi de 70 cm de la tabla 19 de ARRL. "
            "El modelo usa alimentación directa de rendija en el lazo excitado "
            "cerrado; no se modelan adaptación gamma/T, balun/choke, línea de "
            "alimentación, corrección por boom metálico, separadores, "
            "aislamiento TW/THHN y su corrimiento publicado de ~1 % en el lazo, "
            "conicidad de elementos, apilamiento/desfase ni impedancia absoluta. "
            "La geometría editada o escalada en frecuencia es un punto de "
            "partida; la geometría de 432 MHz de la tabla 19 de ARRL no tiene "
            "objetivo numérico publicado de relación frente-espalda ni de ROE."
        ),
    },
    "zl_special": {
        "source": (
            "L. B. Cebik, W4RNL, «Some Notes on Two-Element Horizontal Phased "
            "Arrays» partes 3/4 (2002) y «The HB9CV Phased Array and Gain "
            "Comparisons»: geometría ZL Special de 28,5 MHz y 6,34 dBi / 30,15 dB "
            "de relación frente-espalda modelados; límites HB9CV con fuentes "
            "ideales; M. Steyer, DK7ZB, «HB9CV-Antennen für 2 m, 6 m und 10 m», "
            "Funkamateur 12/97: tablas de construcción publicadas de 2 m/6 m/10 m"
        ),
        "tolerance": (
            "±2 % en largos de elementos, separación y largo físico de la línea "
            "de fase; ZL Special de 28,5 MHz en espacio libre: ganancia 6,34 dBi "
            "±1 dB, relación frente-espalda 30,15 dB ±3 dB, impedancia de "
            "alimentación 20,76 + j5,70 Ω (R ±2 Ω, X ±3 Ω); límites HB9CV con "
            "fuentes ideales solamente; la adaptación gamma/T/capacitor no es una "
            "afirmación de exactitud del solver"
        ),
        "limitation": (
            "El ZL Special es un modelo NEC publicado y la alimentación HB9CV usa "
            "un par de fuentes ideales; las barras gamma/T, las líneas de fase "
            "cruzadas, el capacitor serie, la impedancia de entrada exacta y la "
            "adaptación a 50 Ω no están modelados. Las afirmaciones de "
            "construcción DK7ZB de 2 m/6 m/10 m no indican altura, suelo ni "
            "condiciones del solver y son solo controles de sensatez. La sección "
            "de adaptación de referencia de 0,13 λ RG-83 es una referencia de "
            "análisis, no parte del modelo del solver. No se modelan boom, "
            "soportes, balún/choke, línea de alimentación, conicidad de elementos "
            "ni mediciones absolutas."
        ),
    },
    "hb9cv": {
        "source": (
            "L. B. Cebik, W4RNL, «Some Notes on Two-Element Horizontal Phased "
            "Arrays» partes 3/4 (2002) y «The HB9CV Phased Array and Gain "
            "Comparisons»: geometría ZL Special de 28,5 MHz y 6,34 dBi / 30,15 dB "
            "de relación frente-espalda modelados; límites HB9CV con fuentes "
            "ideales; M. Steyer, DK7ZB, «HB9CV-Antennen für 2 m, 6 m und 10 m», "
            "Funkamateur 12/97: tablas de construcción publicadas de 2 m/6 m/10 m"
        ),
        "tolerance": (
            "±2 % en largos de elementos, separación y largo físico de la línea "
            "de fase; ZL Special de 28,5 MHz en espacio libre: ganancia 6,34 dBi "
            "±1 dB, relación frente-espalda 30,15 dB ±3 dB, impedancia de "
            "alimentación 20,76 + j5,70 Ω (R ±2 Ω, X ±3 Ω); límites HB9CV con "
            "fuentes ideales solamente; la adaptación gamma/T/capacitor no es una "
            "afirmación de exactitud del solver"
        ),
        "limitation": (
            "El ZL Special es un modelo NEC publicado y la alimentación HB9CV usa "
            "un par de fuentes ideales; las barras gamma/T, las líneas de fase "
            "cruzadas, el capacitor serie, la impedancia de entrada exacta y la "
            "adaptación a 50 Ω no están modelados. Las afirmaciones de "
            "construcción DK7ZB de 2 m/6 m/10 m no indican altura, suelo ni "
            "condiciones del solver y son solo controles de sensatez. La sección "
            "de adaptación de referencia de 0,13 λ RG-83 es una referencia de "
            "análisis, no parte del modelo del solver. No se modelan boom, "
            "soportes, balún/choke, línea de alimentación, conicidad de elementos "
            "ni mediciones absolutas."
        ),
    },
    "trapped_vertical": {
        "source": (
            "L. I3RKE/AC2OG, «Antenna verticale bi-banda (20/40m) trappolata», "
            "ARI Vittorio Veneto (2020): secciones de 5,1 + 2,0 m, trampa de "
            "10,3 µH / 12 pF y radiales elevados de 2 x 5,1 m + 2 x 10,4 m; "
            "I. RK3ZK, Antentop #006 (2004), Figura 5 / 4B-W3DZZ según "
            "K2GU/ARRL Handbook 1970: secciones de 5,1 + 3,2 m, trampa de "
            "5,1 µH / 25 pF, 4 contrapesos de 10,5 m a 45° y tablas R/X de MMANA"
        ),
        "tolerance": (
            "±5 % en las dimensiones publicadas de secciones/radiales y en la "
            "frecuencia resonante de la trampa; valores L/C impresos exactos en "
            "los presets; ±10 % en R/X solo con la condición documentada del "
            "solver; ±2 dB de ganancia absoluta es una banda de sensatez solo "
            "informativa (C)"
        ),
        "limitation": (
            "Las trampas LC paralelas son ideales, sin pérdidas de núcleo/dieléctrico "
            "ni Q; no se modelan redes comerciales de adaptación de base, líneas "
            "de 75 Ω, chokes, mástiles ni geometría de marca. El suelo y los "
            "radiales afectan fuertemente R/X/ROE y el patrón; la altura de base, "
            "las constantes de suelo y los radios de la fuente están incompletos. "
            "4B-W3DZZ en 15/10 m está mal adaptada y depende de ATU en la fuente; "
            "WA1LNQ y las figuras de manuales comerciales son solo contexto. No se "
            "declara exactitud de ganancia absoluta, patrón, pérdida de trampa ni "
            "clon comercial (C)."
        ),
    },
    "eggbeater": {
        "source": (
            "Manuales M2 Antenna Systems EB-432/RK70CM (Rev. 02, 2015) y "
            "EB-144/RK2M (Rev. 4, 2018): dos lazos de onda completa de Copperweld "
            "#10, corte de lazo de 29-1/8 in (70 cm), ancho total de 28 in (2 m), "
            "reflectores radiales RK-70CM de 8 x 9 in y RK-2M de 8 x 20 in a 1/8 "
            "de onda; medición independiente Antenna Test Lab Example 10 "
            "(17/07/2018), ganancia vectorial 3D en cámara anecoica del "
            "EB-432/RK70CM, 400-470 MHz en pasos de 1 MHz y 10°; L. B. Cebik, "
            "W4RNL, «Some Notes on Turnstile Antenna Properties», QEX (2002) y "
            "«The Turnstile», AntenneX (2000): modelo de dipolos cruzados de "
            "50,5 MHz, línea de fase de 70 Ω y cuarto de onda, tabla de altura de 1 λ"
        ),
        "tolerance": (
            "Tendencia medida ATL de 70 cm: ±1 dB de ganancia y ±2 dB de relación "
            "axial cenital solo con la condición documentada de lazos/reflector/"
            "alimentación ideal; ±2 % en circunferencia y diámetro del lazo "
            "publicados/derivados y ±5 % en separación/envolvente del reflector; "
            "dimensiones impresas exactas en presets y geometría exacta del modelo "
            "Cebik de 50,5 MHz; modelo Cebik ±0,5 dB de ganancia/rizado y ±5 % de "
            "resistencia de alimentación; tabla de altura Cebik ±1 dB y ±5 grados; "
            "sin afirmación de exactitud de ganancia absoluta, AR, pérdida de arnés "
            "ni enlace satelital (C)"
        ),
        "limitation": (
            "El esquema del balun/arnés de fase de M2, su balance de fase/amplitud, "
            "pérdidas, placa central y azimut de radiales no están publicados y se "
            "modelan como alimentación ideal de 90°; la lista de piezas del EB-144 "
            "omite el largo de corte de los lazos, por lo que la circunferencia de "
            "2 m se deriva del ancho de 28 in y se marca como derivada. La medición "
            "independiente ATL de 70 cm (cenital 1-2 dBi, AR 4-6 dB, pico 3-5 dBi) "
            "es menor que las anotaciones del fabricante de 5,5 dBic/5,62 dBi e "
            "incluye el arnés/reflector comercial. Las referencias turnstile son un "
            "modelo publicado (omni horizontal, sin medición independiente de AR); "
            "sus dimensiones de 2 m/70 cm son heurísticas, no una tabla de corte "
            "publicada. No se declara clon comercial, garantía de enlace satelital "
            "ni exactitud de ganancia/AR no verificada."
        ),
    },
    "discone": {
        "source": (
            "Cono de hilos radiales inclinados un cuarto de onda con disco "
            "superior de 0,7x y una pequeña separación de alimentación; no hay "
            "referencia numérica independiente para el discono generado"
        ),
        "tolerance": "No aplicable (estructural)",
        "limitation": (
            "El cono y el disco son aproximaciones de hilos radiales, no "
            "superficies sólidas. El coaxil, el mástil y la transición de "
            "alimentación no están modelados. La impedancia, el ancho de banda "
            "y el patrón de radiación no están validados independientemente; la "
            "forma es un punto de partida para la simulación."
        ),
    },
    "trap_yagi": {
        "source": (
            "Yagi de dos bandas con un par de trampas LC paralelas ideales por "
            "elemento; no hay referencia numérica independiente para el arreglo "
            "con trampas generado"
        ),
        "tolerance": "No aplicable (estructural)",
        "limitation": (
            "Las trampas son cargas LC paralelas ideales sin pérdida de núcleo "
            "ni dieléctrica. El montaje en el boom, el hardware de las trampas, "
            "la línea de alimentación y la red de adaptación no están modelados. "
            "La ganancia, la relación frente/espalda y la impedancia en "
            "cualquiera de las bandas no están validadas independientemente."
        ),
    },
    "hexbeam": {
        "source": (
            "Steve Hunt, G3TXQ, «A Broadband Hexbeam», antenneX n.º 128, "
            "diciembre de 2007: referencia de 20 m a 14,184 MHz con semilongitud "
            "del excitador de 218 in, total del reflector de 412 in, "
            "separación de puntas de 24 in y radio de giro de 130 in"
        ),
        "tolerance": (
            "1% en las semilongitudes publicadas del excitador y reflector, la "
            "separación de puntas y el radio de giro"
        ),
        "limitation": (
            "El modelo reconstruye el excitado en M y el reflector en U trasero "
            "como un camino de hilo doblado sobre el marco de seis separadores; no "
            "reproduce el marco comercial exacto, la flecha de los separadores, el "
            "arnés de alimentación, el balun ni el acoplamiento entre bandas. La "
            "ganancia, la relación frente/espalda y la impedancia no están "
            "validadas independientemente."
        ),
    },
    "doublet": {
        "source": (
            "VU3DXR, «94-Foot Multi Band Doublet Antenna»: 94 ft en total, "
            "41 ft de línea de escalera de 450 Ω, balun de corriente 1:1 y "
            "sintonizador"
        ),
        "tolerance": (
            "5% en las longitudes del radiador y la línea de alimentación; línea de 450 Ω"
        ),
        "limitation": (
            "El sintonizador y el balun no están modelados; la longitud de la "
            "línea de alimentación, su impedancia y la instalación dominan la "
            "adaptación. El valor por defecto del editor es un dipolo de media "
            "onda, así que el diseño de 94 ft es un punto de partida."
        ),
    },
    "custom": {
        "source": "Geometría de hilos definida por el usuario",
        "tolerance": "No aplicable",
        "limitation": "No se declara precisión; solo importación y diagnósticos.",
    },
    "k9ay": {
        "source": (
            "G. Breed, K9AY, «The K9AY Terminated Loop—A Compact, Directional "
            "Receiving Antenna», QST vol. 81 n.º 9, págs. 43-46 (septiembre de 1997): "
            "geometría QST 1997, transformador 9:1, terminación de 390/560/470 Ω y "
            "construcción con jabalina; RDF modelada de lazo simple K4IQJ/KA4PKB "
            "Dayton 2012; directividad EZNEC de PA3A en 160/80 m; cruce de corriente "
            "y RDF de W8JI/Lewallen"
        ),
        "tolerance": (
            "±5 % en las dimensiones publicadas del lazo; RDF modelada de lazo simple "
            "7,5 dB en 160 m y ~7,3 dB en 80 m ±1 dB cuando se iguala la condición "
            "de suelo de referencia; profundidad de nulo y F/B en el aire son solo de "
            "informe (sin objetivo exacto en dB)"
        ),
        "limitation": (
            "El K9AY es una antena receptora pequeña con tierra; la conductividad del "
            "suelo, la altura, la instalación y la resistencia de terminación afectan "
            "fuertemente el nulo. El modelo de suelo finito GN 0 del analizador "
            "(aproximación por coeficiente de reflexión) difiere de la referencia "
            "Sommerfeld EZNEC/QST para este lazo cercano al suelo, así que no se "
            "declaran la elevación ni la profundidad absolutas del nulo; la base se "
            "modela a la altura de unión de la jabalina (~1 ft) con un cable corto de "
            "tierra. No se modelan ni declaran pérdida del transformador, herraje de "
            "choke/relés, preamplificador/figura de ruido, arreglos ni ganancia absoluta."
        ),
    },
    "flag": {
        "source": (
            "E. W. Cunningham, K6SE, «Flags, Pennants, and Other Ground-Independent "
            "Low Band Receiving Antennas», QST julio de 2000, págs. 34-37, reproducido "
            "con resultados de construcción/prueba de WA1ION: Flag de 29 ft x 14 ft, "
            "transformador de alimentación 16:1, terminación de ~900 Ω; comparación de "
            "antenas receptoras de W8JI"
        ),
        "tolerance": (
            "±5 % en la geometría publicada de 29 ft x 14 ft; relación de transformador "
            "16:1 exacta; terminación preseteada de 900 Ω exacta; RDF modelada 7,39 dB "
            "±2 dB para la comparación secundaria de W8JI; las profundidades de nulo "
            "medidas son solo de informe"
        ),
        "limitation": (
            "La Flag independiente de tierra es una antena receptora de banda ancha sin "
            "ganancia absoluta publicada; el transformador 16:1 y la terminación son "
            "ideales, y no se modelan choke de modo común, línea de alimentación, "
            "soportes, pérdida del transformador, preamplificador/figura de ruido ni "
            "profundidad de nulo medida. Los nulos de campo de WA1ION dependen de "
            "geometría, altura, caja de alimentación y terminación."
        ),
    },
    "pennant": {
        "source": (
            "E. W. Cunningham, K6SE, «Flags, Pennants, and Other Ground-Independent "
            "Low Band Receiving Antennas», QST julio de 2000, págs. 34-37, reproducido "
            "con resultados de construcción/prueba de WA1ION: Pennant de lado vertical "
            "de 14 ft, lados inclinados de 29 ft 10 in, distancia al vértice de 29 ft, "
            "transformador de alimentación 16:1, terminación de ~900 Ω; comparación de "
            "antenas receptoras de W8JI"
        ),
        "tolerance": (
            "±5 % en la geometría publicada de 14 ft/29 ft 10 in/29 ft; relación de "
            "transformador 16:1 exacta; terminación preseteada de 900 Ω exacta; RDF "
            "modelada 7,39 dB ±2 dB para la comparación secundaria de W8JI; las "
            "profundidades de nulo medidas son solo de informe"
        ),
        "limitation": (
            "El Pennant independiente de tierra es una antena receptora de banda ancha "
            "sin ganancia absoluta publicada; el transformador 16:1 y la terminación "
            "son ideales, y no se modelan choke de modo común, línea de alimentación, "
            "soportes, pérdida del transformador, preamplificador/figura de ruido ni "
            "profundidad de nulo medida. Los nulos de campo de WA1ION dependen de "
            "geometría, altura, caja de alimentación y terminación."
        ),
    },
}

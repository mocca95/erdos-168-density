# Erdős 168, irracionalidad de la densidad

## Selección y enunciado, 23 de diciembre de 2026

El [tablero](https://erdosproblemaday.com/board), la [ficha 168](https://erdosproblemaday.com/problem/168), la [base de teorth](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml) y la [formalización](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/168.lean) se usan para separar las dos cuestiones. Si F(N) es el máximo tamaño de un subconjunto de los enteros de 1 a N que no contiene simultáneamente n, 2n y 3n para ningún n positivo, ¿cuál es el límite ρ de F(N)/N? ¿Es irracional?

Graham, Spencer y Witsenhausen probaron que existe. [J. Li, S. Li y X. Yang](https://arxiv.org/abs/2612.11149), el 7 de diciembre de 2026, dieron una fórmula explícita para la primera pregunta, con dos correcciones locales al mínimo por colores, y declararon abierta la segunda. Las búsquedas por el número, el decimal de ρ, los autores, irrationality, density y continued fractions no localizaron una solución a la segunda. Se descartó el 611 por la [refutación de Davis](https://itsdavis.com/solved-conjectures/results/erdos-611-clique-transversals/linear-transversals/) y se dejó el 1192 por la obstrucción de las matrices de rango uno.

## Plan

Sustituir la pendiente log₂3 por convergentes con desempate orientado. La suma de raíces cúbicas de la unidad en una franja permite anticipar dos periodos. Si se controla la distancia al valor real se podrán comparar los denominadores de tres aproximantes. Intentar eliminar las hipótesis sobre los cocientes parciales y cuantificar por separado lo que se demuestre sin ellas.

## Resultado en desarrollo

Los periodos son 3p y 3q para un convergente p/q si 3 no divide p+q, desde la columna 5 y la fila 4. La primera cota de error comparaba órdenes en un triángulo. Una inversión requiere una fracción entre el convergente y la pendiente exacta, por lo que ambos órdenes dan el mismo incremento en el rectángulo fijado por el siguiente convergente. Se gana el caso de cociente siguiente igual a seis. El periodo p solo no funciona en general.

El programa certificate.py ya ha certificado cuatro convergentes usando intervalos racionales para los logaritmos. Los tres primeros fuerzan la separación respecto a fracciones de denominador acotado. El cuarto tiene cociente siguiente 19.813. Estudiar el valor de un polinomio en el cuarto aproximante procederá en dos pasos, descartar primero una raíz racional por la separación anterior y luego acotar el error por derivación. En paralelo, usar [el teorema 2.3 de Bilu, debido a Schlickewei](https://arxiv.org/abs/0907.2098) para tratar la alternativa algebraica irracional. Queda por ver si las ventanas requeridas se repiten indefinidamente.

## Resultado y límites

La inversión de dos puntos del retículo requiere una fracción estrictamente entre p/q y la pendiente exacta porque se desempatan las igualdades en el sentido de esta. La fracción está entre los dos convergentes p/q y r/s. Su vector de enteros positivos es una combinación entera de ambos con coeficientes al menos uno. Así los incrementos coinciden en todo el rectángulo de anchura p+r y altura q+s. Esta última mejora permite bajar el umbral del cociente siguiente de seis a cinco. La prueba, incluidas las convenciones del borde, está en los lemas 3 y 4 del [manuscrito](output/pdf/paper.pdf).

Llamando B(t) a 2 elevado a 2 elevado a t, se obtiene |P(ρ)| > 1/B(79400) si P es un polinomio entero no nulo de grado a lo sumo 3302 y todos sus coeficientes tienen valor absoluto a lo sumo B(79000). Si ρ fuese racional, su denominador reducido sería mayor que B(79000). El resultado incluye el caso de polinomios reducibles. Se excluye que el cuarto aproximante sea una raíz mediante la cota de separación de la proposición 6. El cuarto aproximante se usa a través de su denominador y su error, sin construir el numerador.

El teorema 2 da un criterio suficiente para la trascendencia. Para un índice elegible se requiere que el siguiente cociente sea al menos cinco y que p+q no sea múltiplo de tres. Bastarían ternas de índices elegibles con razón de denominadores a lo sumo 2^78990 a escalas arbitrariamente grandes. La condición para los algebraicos irracionales es todavía más restrictiva. Las ventanas observadas en los cálculos no implican recurrencia. No se encontró un antecedente de estas cotas al consultar el número, el decimal, el artículo y las palabras irrationality, transcendence, continued fractions y density. La búsqueda no garantiza prioridad.

## Verificación y estrategias descartadas

- [Certificado](certificate.py). Se verificaron los índices 46296, 46304, 46309 y 46458, empezando en cero, con logaritmos acotados por series de arcotangente hiperbólica y 160000 bits de escala. En los tres primeros se comprobaron seis máximos comunes divisores. Para el denominador común residual 1415232 se usaron los 1345 puntos de peso a lo sumo 2^64 y una cota rigurosa del resto.
- [Control separado](crosscheck.py). Se evaluó la serie de −log(1−1/m) por Horner para m igual a dos y tres con escala 2^160321. Las pérdidas de redondeo en las iteraciones se amortiguan por un factor 1/m y suman menos de dos unidades, y la cola es menor que una. Se verificó el intervalo de los cocientes parciales al final y se calculó la densidad hasta 2^90 mediante longitudes de fila y sumación por partes. Las desigualdades son exactas.
- [Experimentos](experiments.py). En 8/5, 19/12 y 65/41 el desempate correcto reproduce los incrementos en los tres rectángulos. Invertirlo produce 171, 1080 y 3004 discrepancias. Con 8/5 y desempate creciente en la fila b, el salto en (5,1) es cero y en (13,1) es uno. El periodo p por sí solo no es válido en general. Para 11/7 la suma p+q es múltiplo de tres y falla incluso el periodo 3p en (6,1). Se usaron ambas orientaciones como controles del lema de las franjas, que es independiente del sentido fijo de los empates.
- Dos agentes distintos de los que desarrollaron el argumento recibieron el borrador sin un dictamen previo. Reprodujeron la aritmética y cotejaron las referencias, el rectángulo, los periodos y el argumento de subespacios. Se aclaró que solo los índices de color se reducen módulo tres. La longitud de fila ℓ₃ debe conservarse. Se detalló también la restricción sobre dígitos individuales y se precisó que los índices de la sucesión deben ser estrictamente crecientes. No se ha comprobado en Lean el nuevo argumento ni se ha recompilado la prueba externa de la fórmula de Li, Li y Yang.

## Bloqueo y siguiente paso

La estimación del error usa la masa completa de las dos colas. Si los cocientes siguientes son pequeños, el exponente p+r puede quedarse por debajo del coste 6p del denominador. La irracionalidad de log₂3 no garantiza por sí sola la aparición de las ternas. Aumentar la precisión por sí solo podría extender la exclusión finita. Queda sin resolver la irracionalidad de ρ.

Siguiente paso concreto. Estudiar por separado los cambios de orden causados por el vector (p+r,−q−s) y los causados por el siguiente vector interior. El primero intercambia puntos de colores iguales cuando 3 divide p+r+q+s. Por encima de las cuatro filas de la corrección estos intercambios dejan invariantes los incrementos si se realizan en posiciones consecutivas. Para ampliar el rectángulo hay que acotar la contribución de los intercambios en las cuatro primeras filas y de todas las demás inversiones. Los programas y las instrucciones de reproducción figuran en el [README](README.md).

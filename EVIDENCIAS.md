# Evidencias de mi práctica

## Identificación

Nombre/equipo: Laura de Cara Molina. ||  Data Spoke.
Fecha y Python usado: 2026-11-30. || Python 3.12.10.

Rama de Git: feature/wip


## Comprobaciones reales

| Escenario | Comando | Resultado obtenido | Archivo o prueba que lo demuestra |
|---|---|---|---|
| 1. Dominio e invariantes | `.\.venv\Scripts\python.exe -m pytest -v tests/test_lab.py::test_incident_rejects_negative_amount tests/test_lab.py::test_prediction_rejects_invalid_confidence_and_priority` | 2 passed | ![Validaciones de dominio](evidencias/01_dominio.png) |
| 1. Comprobación manual de importe negativo | `.\.venv\Scripts\python.exe -c "from frc_incidents.domain import Incident; Incident('FRC-1', 'Descripción suficientemente larga', -1, False)"` |frc_incidents.domain.DomainValidationError: La cantidad en € no puede ser negativa | ![Importe negativo](evidencias/01_importe_negativo.png) |
| 2. Lectura de CSV | `.\.venv\Scripts\python.exe -m pytest -v tests/test_lab.py::test_csv_repository_loads_synthetic_incidents tests/test_lab.py::test_csv_repository_rejects_invalid_urgent` | Se comprueba la lectura de incidencias que se rechazan los valores de urgencia inválidos. | ![Lectura de CSV](evidencias/02_csv.png) |
| 2. Comprobación manual del CSV | `.\.venv\Scripts\python.exe -c "from frc_incidents.repositories import IncidentCsvRepository; print(len(IncidentCsvRepository().load('data/incidents.csv')))"` | 3 incidencias cargadas correctamente. | ![Tres incidencias](evidencias/02_incidentes.png) |
| 3. Integración del clasificador Naive Bayes | `.\.venv\Scripts\python.exe -m pytest -v tests/test_lab.py::test_classifier_tokenizes_and_predicts` | Se comprueba la normalización del texto | ![Clasificador](evidencias/03_clasificador.png) |
| 4. Política de prioridad | `.\.venv\Scripts\python.exe -m pytest -v tests/test_lab.py::test_priority_policy` | 4 passed | ![Política de prioridad](evidencias/04_prioridades.png) |
| 4. Comprobación manual de prioridad | `.\.venv\Scripts\python.exe -c "from frc_incidents.domain import Incident; from frc_incidents.service import PriorityPolicy; print(PriorityPolicy().calculate(Incident('FRC-1', 'Descripción suficientemente larga', 1000, False)))"` | Resultado: MEDIUM ya que es una incidencia no urgente de 1.000 | ![Prioridad media](evidencias/04_prioridad_medium.png) |
| 5. Servicio y explicación | `.\.venv\Scripts\python.exe -m pytest -v tests/test_lab.py::test_service_returns_explained_prediction tests/test_lab.py::test_json_writer_exports_valid_json` | 2 passed. | ![Servicio y JSON](evidencias/05_servicio.png) |
| 6. Prueba de integración CLI | `.\.venv\Scripts\python.exe -m pytest -v tests/test_lab.py::test_cli_processes_all_incidents` | 1 passed | ![Prueba del CLI](evidencias/06_test_cli.png) |
| 6. Ejecución completa de la aplicación | `.\.venv\Scripts\python.exe -m frc_incidents.cli --training data/training.csv --input data/incidents.csv --output output/predictions.json` | Procesadas 3 incidencias sintéticas -> output/predictions.json. | ![Ejecución del CLI](evidencias/06_cli.png) |
| 6. Comprobación del número de predicciones | `.\.venv\Scripts\python.exe -c "import json; print(len(json.load(open('output/predictions.json', encoding='utf-8'))))"` | 3 predicciones almacenadas en el JSON. | ![Número de predicciones](evidencias/06_numero_perdicciones.png) |
| 6. Visualización del JSON | `Get-Content output\predictions.json` | Se ven las tres incidencias | ![JSON generado](evidencias/06_json.png) |
| 7. Suite completa de pruebas | `.\.venv\Scripts\python.exe -m pytest -q` | 12 passed in 0.05s | ![Suite completa](evidencias/07_todas_las_pruebas.png) |
| 8. Rechazo de identificador vacío | `.\.venv\Scripts\python.exe -c "from frc_incidents.domain import Incident; Incident('', 'Descripcion suficientemente larga', 10, False)"` | frc_incidents.domain.DomainValidationError: El ID de la incidencia no puede estar vacía | ![Identificador vacío](evidencias/08_id_vacio.png) |
| 8. Rechazo de descripción corta | `.\.venv\Scripts\python.exe -c "from frc_incidents.domain import Incident; Incident('INC-1', 'Corta', 10, False)"` |frc_incidents.domain.DomainValidationError: La descripción de la incidencia debe tener al menos 10 caracteres | ![Descripción corta](evidencias/08_descripcion_corta.png) |
| 8. Conversión de urgencia | `.\.venv\Scripts\python.exe -c "from frc_incidents.repositories import IncidentCsvRepository; datos = IncidentCsvRepository().load('data/incidents.csv'); print([(x.incident_id, x.urgent) for x in datos])"` | [('FRC-101', False), ('FRC-102', True), ('FRC-103', False)] | ![Conversión de urgencia](evidencias/08_urgent.png) |
| 9. Casos límite de prioridad | `.\.venv\Scripts\python.exe -c "from frc_incidents.domain import Incident; from frc_incidents.service import PriorityPolicy; casos = [(999.99, False), (1000, False), (9999.99, False), (10000, False), (20, True)]; print([(importe, urgente, PriorityPolicy().calculate(Incident('INC-1', 'Descripcion suficientemente larga', importe, urgente))) for importe, urgente in casos])"` |LOW, MEDIUM, MEDIUM, HIGH, HIGH. | ![Límites de prioridad](evidencias/09_limites.png) |
| 9. Dataclasses congeladas | `.\.venv\Scripts\python.exe -c "from frc_incidents.domain import Incident, Prediction; print('Incident frozen:', Incident.__dataclass_params__.frozen); print('Prediction frozen:', Prediction.__dataclass_params__.frozen)"` | Incident frozen: True y Prediction frozen: True. | ![Dataclasses congeladas](evidencias/09_dataclasses.png) |
| 9. Datos de entrenamiento | `.\.venv\Scripts\python.exe -c "from frc_incidents.repositories import TrainingCsvRepository; pares = TrainingCsvRepository().load('data/training.csv'); print('Número de pares:', len(pares)); print('Pares válidos:', all(isinstance(t, str) and bool(t.strip()) and isinstance(c, str) and bool(c.strip()) for t, c in pares))"` |Número de pares: 6 y Pares válidos: True. | ![Datos de entrenamiento](evidencias/09_entrenamiento.png) |
| 9. Orden y número de incidencias del servicio | `.\.venv\Scripts\python.exe -c "from frc_incidents.repositories import IncidentCsvRepository, TrainingCsvRepository; from frc_incidents.classifier import ProvidedNaiveBayesClassifier; from frc_incidents.service import IncidentClassificationService, PriorityPolicy; entrada = IncidentCsvRepository().load('data/incidents.csv'); modelo = ProvidedNaiveBayesClassifier().fit(TrainingCsvRepository().load('data/training.csv')); salida = IncidentClassificationService(modelo, PriorityPolicy()).classify_all(entrada); print('Entrada:', [x.incident_id for x in entrada]); print('Salida:', [x.incident_id for x in salida]); print('Mismo número y orden:', len(entrada) == len(salida) and [x.incident_id for x in entrada] == [x.incident_id for x in salida])"` |los mismos tres ID en entrada y salida y Mismo número y orden: True. | ![Orden de incidencias](evidencias/09_orden.png) |
| 9. Creación de carpeta para el JSON | `.\.venv\Scripts\python.exe -m frc_incidents.cli --output output/comprobacion/predictions.json; Test-Path output\comprobacion\predictions.json` | Se procesan tres incidencias y True confirma que se creó el JSON dentro de la subcarpeta. | ![Carpeta del JSON](evidencias/09_carpeta_json.png) |

Resultado esperado: 999.99 → LOW; 1000 → MEDIUM; 9999.99 → MEDIUM; 10000 → HIGH; 20 urgente → HIGH.

## Casos positivos y negativos

He comprobado que, cuando una incidencia tiene los datos correctos, el programa puede procesarla y asignarle una categoría y una prioridad. Por ejemplo, una transferencia urgente de 12.500 € tiene prioridad HIGH, porque es urgente y además supera los 10.000 €.

También he comprobado que el programa detecta datos incorrectos y lanza errores para evitar que se utilicen. Por ejemplo, si intento crear una incidencia con un importe de -1, aparece un error porque no se permiten importes negativos.

Lo mismo ocurre si una predicción tiene una confianza de 1.1, ya que este valor tiene que estar entre 0 y 1. También aparece un error si se introduce una prioridad como URGENT, porque las únicas prioridades permitidas son LOW, MEDIUM y HIGH.

Con estas pruebas he podido comprobar que las validaciones funcionan y que el programa no acepta datos que no cumplen las condiciones establecidas.

## Decisiones y limitaciones

He utilizado __post_init__ para comprobar que los datos de las incidencias y las predicciones sean correctos. Así evito que se creen objetos con datos que no son válidos, como importes negativos o valores de confianza que no estén entre 0 y 1.

Para calcular la prioridad he utilizado condiciones if, teniendo en cuenta el importe y si la incidencia es urgente. Si es urgente o el importe es de 10.000 € o más, la prioridad será HIGH. Si el importe está entre 1.000 € y menos de 10.000 € y no es urgente, será MEDIUM. En los demás casos será LOW.

También he mantenido separadas las reglas de prioridad del clasificador, porque cada uno tiene una función diferente. El clasificador utiliza la descripción para identificar el tipo de incidencia, mientras que la prioridad se calcula según el importe y la urgencia.

**Limitación:**

Una limitación del proyecto es que trabaja con datos sintéticos y pocos ejemplos de entrenamiento. Por eso, el clasificador puede equivocarse y sus resultados deben ser revisados por una persona antes de tomar decisiones.


## Ayuda consultada y comprensión

Para realizar esta práctica he utilizado la guía del alumno, la rúbrica y ChatGPT para que me ayude a encontrar y solucionar errores y a enfocar la lógica del pseudocódigo hecho desarrollado.

También he utilizado pytest para comprobar que lo que he programado funciona correctamente.

Al principio tuve algunos errores en las validaciones porque los mensajes de las excepciones no coincidían con lo que esperaban los tests (En las descripciones de los errores no había puesto algunas palabras que eran necesarias). Después de corregirlos, conseguí superar las 12 pruebas originales.

**¿Cómo funciona el programa?**

Primero, el programa lee las incidencias que están guardadas en un archivo CSV.

Después, convierte los datos en objetos Incident y comprueba que sean válidos.

A continuación, el clasificador Naive Bayes analiza la descripción de cada incidencia y devuelve una categoría y una confianza.

Luego, el programa calcula la prioridad teniendo en cuenta el importe y si la incidencia es urgente.

Por último, se genera un archivo JSON con el identificador de cada incidencia, la categoría, la confianza, la prioridad y una explicación del resultado.

El programa no toma decisiones bancarias automáticamente, solamente ayuda a clasificar las incidencias para que después puedan revisarse.


## Autoevaluación

Todas las imágenes se encuentran dentro de la carpeta "evidencias"


### 1. Dominio e invariantes (15 puntos)

En esta parte he trabajado en el archivo `src/frc_incidents/domain.py`, donde he completado los métodos `Incident.__post_init__` y `Prediction.__post_init__` para validar los datos.

- **Dataclasses congeladas (4 puntos):** Las clases `Incident` y `Prediction` están definidas como `dataclass(frozen=True)`, para que sus atributos no se puedan modificar después de crear los objetos. Código en `domain.py`. Evidencia por añadir: `09_dataclasses.png` .
- **Identificador y descripción (4):** He comprobado que el programa rechaza un identificador vacío y una descripción de menos de 10 caracteres. Evidencias: `08_id_vacio.png` y `08_descripcion_corta.png`.
- **Importes negativos (4):** He comprobado que, si se introduce un importe negativo, se lanza un error `DomainValidationError`. Evidencia: `01_importe_negativo.png`.
- **Confianza y prioridad (3):** He comprobado que se rechazan valores de confianza fuera de 0 y 1 y prioridades diferentes de `LOW`, `MEDIUM` y `HIGH`. Evidencia: `01_dominio.png`.

### 2. Lectura de CSV (15 puntos)

En esta parte he trabajado en `src/frc_incidents/repositories.py`, completando el método `IncidentCsvRepository.load` para leer las incidencias del CSV y convertirlas en objetos `Incident`.

- **Lectura de incidencias (5):** He comprobado que se cargan correctamente las tres incidencias del archivo `data/incidents.csv`. Evidencias: `02_csv.png` y `02_incidentes.png`.
- **Conversión de urgencia (5):** He comprobado que los valores de urgencia se convierten correctamente en `True` y `False` y que se rechazan los valores incorrectos. Evidencias: `02_csv.png` y `08_urgent.png`.
- **Datos de entrenamiento (5 puntos):** El método `TrainingCsvRepository.load`, que ya estaba implementado en `repositories.py`, permite leer los textos y sus categorías para entrenar el clasificador. Evidencia por añadir: `09_entrenamiento.png` .

### 3. Integración del clasificador (10 puntos)

En esta parte he utilizado el clasificador Naive Bayes que ya estaba implementado en `src/frc_incidents/classifier.py`, por lo que no he tenido que modificar su algoritmo.

- **Uso de `fit()` y `predict()` (5):** He comprobado el funcionamiento del clasificador mediante pytest. El método `fit()` se utiliza para entrenarlo y `predict()` para clasificar una descripción. La integración se encuentra en `cli.py` y `service.py`. Evidencia: `03_clasificador.png`.
- **Categoría y confianza (5):** He comprobado que el clasificador devuelve una categoría no vacía y un valor de confianza válido entre 0 y 1. Evidencia: `03_clasificador.png`.

### 4. Política de prioridad (15 puntos)

En esta parte he trabajado en `src/frc_incidents/service.py`, completando el método `PriorityPolicy.calculate` para asignar la prioridad según el importe y la urgencia.

- **Prioridad HIGH (5):** He comprobado que una incidencia urgente o con un importe de 10.000 € o más tiene prioridad `HIGH`. Evidencia: `04_prioridades.png`.
- **Prioridades MEDIUM y LOW (5):** He comprobado las prioridades según los importes. Por ejemplo, una incidencia no urgente de 1.000 € tiene prioridad `MEDIUM`. Evidencias: `04_prioridades.png` y `04_prioridad_medium.png`.
- **Valores límite (5 puntos):** Comprobar los importes 999,99 €, 1.000 €, 9.999,99 € y 10.000 €, además de una incidencia urgente con importe bajo. Evidencia por añadir: `09_limites.png` .

### 5. Servicio y explicación (15 puntos)

En esta parte he trabajado en `src/frc_incidents/service.py`, completando el método `IncidentClassificationService.classify` para unir la categoría, la confianza y la prioridad en una predicción.

- **Uso de dependencias (5):** He utilizado el clasificador y la política de prioridad desde el servicio, sin tener que repetir su lógica. Evidencia: `service.py` y `05_servicio.png`.
- **Identificador, orden y número de incidencias (5 puntos):** El servicio debe mantener los identificadores, el orden y el número de incidencias procesadas. He comprobado que se generan tres predicciones. Falta confirmar que se mantienen los mismos ID y el orden. Evidencia por añadir: `09_orden.png` .
- **Explicación de la predicción (5):** He comprobado que las predicciones incluyen una explicación junto con su categoría, confianza y prioridad. Evidencias: `05_servicio.png` y `06_json.png`.

### 6. Exportación y CLI (10 puntos)

En esta parte he utilizado `src/frc_incidents/cli.py`, que ya estaba implementado, para ejecutar la aplicación completa y generar el archivo JSON.

- **Ejecución del CLI (5):** He ejecutado el programa y se han procesado correctamente tres incidencias sintéticas. Evidencia: `06_cli.png`.
- **Generación del JSON (5):** He comprobado que se genera `output/predictions.json` con las tres incidencias, sus categorías, confianzas, prioridades y explicaciones. Evidencias: `05_servicio.png` y `06_json.png`. Falta comprobar la creación de una subcarpeta nueva; evidencia por añadir: `09_carpeta_json.png`.

### 7. Pruebas y casos negativos (10 puntos)

En esta parte he utilizado las pruebas que se encuentran en `tests/test_lab.py` para comprobar que las funcionalidades del programa funcionan correctamente.

- **Pruebas originales (5):** He ejecutado la suite completa con pytest y he conseguido superar las 12 pruebas, obteniendo `12 passed in 0.05s`. Evidencia: `07_todas_las_pruebas.png`.
- **Casos negativos y límites (5 puntos):** He comprobado que se rechazan importes negativos, identificadores vacíos, descripciones cortas y valores de urgencia incorrectos. Evidencias: `01_importe_negativo.png`, `08_id_vacio.png`, `08_descripcion_corta.png` y `02_csv.png`. Evidencia por añadir: `09_limites.png`.

### 8. Comprensión y entrega (10 puntos)

En esta última parte he explicado el funcionamiento del programa, las decisiones que he tomado y la ayuda que he utilizado durante la práctica.

- **Comprensión del proyecto (4):** He explicado la diferencia entre categoría y prioridad y cómo se validan los datos mediante `__post_init__`. Esto aparece en los apartados de decisiones y comprensión.
- **Comandos y ayuda consultada (3):** He incluido los comandos ejecutados, los resultados y las capturas de las pruebas. También he indicado que he utilizado la guía del alumno, la rúbrica y ChatGPT para resolver dudas.
- **Datos sintéticos y limitaciones (3):** He explicado que el programa utiliza datos sintéticos, que el clasificador puede equivocarse y que los resultados necesitan una revisión humana antes de tomar decisiones.

### Resultado de mi autoevaluación

He conseguido superar las 12 pruebas originales y ejecutar correctamente el programa, generando el JSON con las tres incidencias.

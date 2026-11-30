"""Adaptadores que traducen CSV sintéticos a objetos Python.

El repositorio se ocupa del formato del archivo, no de decidir categoría o
prioridad. Esta separación permite sustituir un CSV por una base de datos sin
reescribir las reglas del dominio.
"""

import csv
from pathlib import Path

from .domain import Incident, DomainValidationError


"""
## Lectura CSV · 15 puntos
Evidencia: repositories.py, dataset y resultados.
- **5 puntos:** Carga tres Incident tipados desde incidents.csv.
- **5 puntos:** Valida urgent y convierte false a False sin bool(cadena).
- **5 puntos:** Carga pares de entrenamiento y conserva las validaciones de dominio.
"""


def _as_bool(value: str) -> bool:
    """Convierte el texto del CSV a booleano o falla de forma explícita."""
    normalized = value.strip().lower()
    # No usamos ``bool(value)``: en Python, ``bool("false")`` también es True
    # porque cualquier cadena no vacía se considera verdadera.
    if normalized not in {"true", "false"}:
        raise ValueError("urgent debe ser true o false")
    return normalized == "true"


class IncidentCsvRepository:
    """Lee las incidencias de entrada y deja su validación al dominio."""

    def load(self, path: str | Path) -> list[Incident]:
        """Devuelve una lista de ``Incident`` a partir de un CSV UTF-8."""
        incidents = []

        with Path(path).open(encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                incident = Incident(incident_id=row["incident_id"], description=row["description"], amount_eur=float(row["amount_eur"]), urgent=_as_bool(row["urgent"]))

                incidents.append(incident)

        return incidents
        


class TrainingCsvRepository:
    """Lee pares ``(texto, categoría)`` para entrenar el clasificador dado."""

    def load(self, path: str | Path) -> list[tuple[str, str]]:
        """Conserva el contrato sencillo que espera ``classifier.fit``."""
        with Path(path).open(encoding="utf-8", newline="") as handle:
            return [(row["text"], row["category"]) for row in csv.DictReader(handle)]

"""Entidades de dominio e invariantes del Lab 1.

Una entidad de dominio representa información relevante para el negocio. Las
validaciones viven aquí para que se apliquen igual desde el CSV, el CLI o un
test. En un sistema bancario real, esta capa evita que un dato imposible avance
hasta una clasificación o un informe operativo.
"""

from dataclasses import dataclass
from math import isfinite

"""## Dominio e invariantes · 15 puntos
Evidencia: domain.py y pruebas negativas.
- **4 puntos:** Incident y Prediction son dataclasses congeladas.
- **4 puntos:** Rechaza ID vacío y descripción menor de diez caracteres.
- **4 puntos:** Rechaza importe negativo.
- **3 puntos:** Rechaza confianza fuera de [0,1] y prioridad desconocida."""


class DomainValidationError(ValueError):
    """Indica que un dato de dominio no cumple las reglas mínimas."""


@dataclass(frozen=True)
class Incident:
    """Incidencia FRC validada que puede entrar en el clasificador.

    ``frozen=True`` impide cambiar sus campos después de crearla. Así, la misma
    incidencia no puede tener un importe al clasificar y otro al priorizar.
    """

    incident_id: str
    description: str
    amount_eur: float
    urgent: bool

    def __post_init__(self) -> None:
        """Comprueba las reglas que siempre deben cumplir las incidencias."""

        if (not isinstance(self.incident_id, str) or not self.incident_id.strip()): 
            raise DomainValidationError("El ID de la incidencia no puede estar vacía")

        if (not isinstance(self.description, str) or len(self.description.strip()) < 10):
            raise DomainValidationError("La descripción de la incidencia debe tener al menos 10 caracteres")
        
        if self.amount_eur < 0:
            raise DomainValidationError("La cantidad en € no puede ser negativa")

        if not isinstance(self.urgent, bool):
            raise DomainValidationError("La urgencia debe ser un valor booleano")


@dataclass(frozen=True)
class Prediction:
    """Salida explicada que se entrega para revisión humana."""

    incident_id: str
    category: str
    confidence: float
    priority: str
    explanation: str

    def __post_init__(self) -> None:
        """Evita probabilidades y prioridades fuera del contrato."""

        if (not isinstance(self.incident_id, str)or not self.incident_id.strip()):
            raise DomainValidationError("El ID de la incidencia no puede estar vacía")

        if (not isinstance(self.category, str) or not self.category.strip()):
            raise DomainValidationError("la categoría no puede estar vacía")
        
        if self.confidence < 0 or self.confidence > 1: 
            raise DomainValidationError("confidence debe estar entre 0 y 1")

        if (not isinstance(self.priority, str) or self.priority not in {"LOW", "MEDIUM", "HIGH"}):
            raise DomainValidationError("priority debe ser LOW, MEDIUM o HIGH")

        if (not isinstance(self.explanation, str) or not self.explanation.strip()):
            raise DomainValidationError("La explicación no puede estar vacía")
        

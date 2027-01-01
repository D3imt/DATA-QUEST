"""Interprétation normalisée des 8 types d'unités et 5 types d'activités."""

from typing import Any
from .exceptions import UnsupportedContentTypeError
from .models import NormalizedActivity, NormalizedUnit

SUPPORTED_UNIT_TYPES = {
    "text", "definition", "property", "formula", "proof", "example", "code", "visualization"
}
SUPPORTED_ACTIVITY_TYPES = {
    "simulation", "quiz", "exercise", "case_study", "mission"
}


class ContentInterpreter:
    """Transforme les entités JSON brutes en modèles normalisés indépendants de l'UI."""

    def interpret_unit(self, raw_unit: dict[str, Any]) -> NormalizedUnit:
        u_type = raw_unit.get("type")
        if u_type not in SUPPORTED_UNIT_TYPES:
            raise UnsupportedContentTypeError(
                f"Type d'unité non pris en charge : '{u_type}' (ID: {raw_unit.get('id')})"
            )
        return NormalizedUnit(
            id=raw_unit["id"],
            type=u_type,
            title_fr=raw_unit["title_fr"],
            title_en=raw_unit.get("title_en"),
            objectives=raw_unit["objectives"],
            sources=raw_unit["sources"],
            content=raw_unit["payload"],
        )

    def interpret_activity(self, raw_activity: dict[str, Any]) -> NormalizedActivity:
        a_type = raw_activity.get("type")
        if a_type not in SUPPORTED_ACTIVITY_TYPES:
            raise UnsupportedContentTypeError(
                f"Type d'activité non pris en charge : '{a_type}' (ID: {raw_activity.get('id')})"
            )
        return NormalizedActivity(
            id=raw_activity["id"],
            type=a_type,
            title_fr=raw_activity["title_fr"],
            difficulty=raw_activity["difficulty"],
            objectives=raw_activity["objectives"],
            sources=raw_activity["sources"],
            activity_data=raw_activity["payload"],
        )

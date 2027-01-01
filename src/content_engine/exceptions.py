"""Exceptions explicites du moteur de contenu pédagogique DATA QUEST."""


class ContentEngineError(Exception):
    """Classe de base pour toutes les erreurs du moteur de contenu."""


class ContentLoadError(ContentEngineError):
    """Erreur lors de la lecture ou du parsing d'un fichier JSON."""


class ContentValidationError(ContentEngineError):
    """Erreur de validation des schémas ou de cohérence inter-fichiers."""


class EntityNotFoundError(ContentEngineError):
    """Identifiant d'entité introuvable dans le registre."""


class UnresolvedReferenceError(ContentEngineError):
    """Référence vers une entité absente ou incohérente."""


class UnsupportedContentTypeError(ContentEngineError):
    """Type d'unité ou d'activité non pris en charge par l'interpréteur."""

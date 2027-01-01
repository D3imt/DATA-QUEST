"""Endpoints REST pour les unités pédagogiques."""

from dataclasses import asdict
from fastapi import APIRouter, Depends
from content_engine import ContentEngine
from ..dependencies import get_content_engine
from ..schemas import ErrorResponse, SourceResponse, UnitResponse

router = APIRouter(prefix="/units", tags=["Units"])


@router.get(
    "/{unit_id}",
    response_model=UnitResponse,
    responses={404: {"model": ErrorResponse}},
    summary="Récupérer une unité pédagogique par ID",
)
def get_unit(unit_id: str, engine: ContentEngine = Depends(get_content_engine)):
    return asdict(engine.get_unit(unit_id))


@router.get(
    "/{unit_id}/prerequisites",
    responses={404: {"model": ErrorResponse}},
    summary="Récupérer les prérequis d'une unité",
)
def get_unit_prerequisites(unit_id: str, engine: ContentEngine = Depends(get_content_engine)):
    return engine.get_unit_prerequisites(unit_id)


@router.get(
    "/{unit_id}/sources",
    response_model=list[SourceResponse],
    responses={404: {"model": ErrorResponse}},
    summary="Récupérer les sources documentaires d'une unité",
)
def get_unit_sources(unit_id: str, engine: ContentEngine = Depends(get_content_engine)):
    return engine.get_unit_sources(unit_id)

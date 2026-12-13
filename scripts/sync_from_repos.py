#!/usr/bin/env python3
"""
Motor de migración, estandarización y sincronización relacional de documentación PAGPA
desde:
  - school-management-system (Web, Backend, BD, Contratos, SDDs)
  - ../app - PAGPA (App Móvil Android Offline-First)
hacia:
  - pagpa-docs-repo/ (https://github.com/Eduardo-Sebastian-Paipay-Vega/proy-Pagpa----DOCS.git)
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import unicodedata
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from urllib.parse import quote, unquote

WEB_GITHUB_BASE = "https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system"
MOBILE_GITHUB_BASE = "https://github.com/Eduardo-Sebastian-Paipay-Vega/APP---school-management-system---pagpa"
DOCS_GITHUB_BASE = "https://github.com/Eduardo-Sebastian-Paipay-Vega/proy-Pagpa----DOCS"

SCRIPT_PATH = Path(__file__).resolve()
if SCRIPT_PATH.parent.name == "scripts" and (SCRIPT_PATH.parent.parent / "AGENTS.md").exists():
    WEB_ROOT = SCRIPT_PATH.parent.parent
    DOCS_ROOT = WEB_ROOT / "pagpa-docs-repo"
else:
    DOCS_ROOT = SCRIPT_PATH.parent.parent
    WEB_ROOT = DOCS_ROOT.parent

MOBILE_ROOT = WEB_ROOT.parent / "app - PAGPA"

SQUAD_FOLDER_MAP = {
    "Squad 1 - Core y Seguridad": "squad-1-core-y-seguridad",
    "Squad 2 - Matricula y Asistencia": "squad-2-matricula-y-asistencia",
    "Squad 3 - Calificaciones y Modo Excel": "squad-3-calificaciones-y-modo-excel",
    "Squad 4 - Analitica y Dashboards": "squad-4-analitica-y-dashboards",
    "Squad 5 - Secretaria y Portal Web": "squad-5-secretaria-y-portal-web",
}

DOMAIN_TITLES: Dict[str, Tuple[str, str]] = {
    "00-gobernanza-y-alcance": (
        "00 — Gobernanza, Alcance y Reglas Maestras",
        "Visión general del sistema, directivas para agentes y squads, límites de alcance (Scope Freeze), planes maestros, secuencia obligatoria de lectura y reglas de ingeniería.",
    ),
    "01-fase1-antecedentes-y-c4": (
        "01 — Fase 1: Antecedentes, Stakeholders y C4 Preliminar",
        "Línea base de Fase 1: metadatos institucionales, stakeholders, delimitaciones, limitaciones, requerimientos preliminares y diagramas C4 iniciales (Niveles 1–3).",
    ),
    "02-ingenieria-requisitos": (
        "02 — Ingeniería de Requisitos (89 RF, 20 RNF, 89 CU)",
        "Especificación formal IEEE 830 / ISO 29148 de los 89 Requisitos Funcionales, 20 Requisitos No Funcionales, SRS técnico, 89 Casos de Uso por Squad y matriz RF → Arquitectura.",
    ),
    "03-arquitectura-y-diseno": (
        "03 — Arquitectura, ADRs y Diseño de Software (SDD)",
        "Stack tecnológico, Arquitectura C4, ADRs (001–005), SDDs IEEE 1016 por Squad, arquitectura aplicada al código (00–06), actas de transición F0/F1A y matriz RBAC.",
    ),
    "04-base-de-datos": (
        "04 — Base de Datos, Modelo Canónico y Migraciones",
        "Modelo de datos canónico, guía operativa de migraciones PostgreSQL 16 + RLS, diccionario de BD, esquema JSON, historial de cambios y conversión a Cloudflare D1.",
    ),
    "05-contratos-e-integracion-movil": (
        "05 — Contratos OpenAPI e Integración Web ↔ Móvil",
        "Fuente única de verdad Web-a-Móvil, auditoría offline-first, especificación OpenAPI 3.1 completa (`redocly.yaml`, `openapi.yaml`, `paths/`, `components/`) y documentación del cliente Android.",
    ),
    "06-cloud-despliegue-y-operaciones": (
        "06 — Cloud, Despliegue, SaaS y Optimización",
        "Evaluación e implementación en Cloudflare (Workers, D1, R2, KV, DO, Queues), guías de despliegue, DNS/CDN, runbooks, plan SaaS multi-tenant, optimización F5 y SEO.",
    ),
    "07-ui-ux-y-portal": (
        "07 — UI/UX, Tokens de Diseño y Portal Web",
        "Guía y directivas frontend Next.js/React, tokens de diseño, matriz de visiones por ruta, planeación de pantallas y sidebar, y auditoría visual/fotográfica del portal.",
    ),
    "08-ejecucion-sprints-y-auditorias": (
        "08 — Ejecución de Sprints, Salud y Auditorías",
        "Actas, planes y evidencias de los Sprints 01–08 del Core, reportes de salud del proyecto, auditorías técnicas y documentación de evaluación de 16 criterios.",
    ),
    "09-control-versiones-sdd": (
        "09 — Control Interno de Versiones y Cambios (SDD_VERSIONES)",
        "Registro acumulativo y trazable de cambios (`SDD-YYYY-NNN`), CHANGELOG, VERSIONES, MAPA_MODULOS, TRAZABILIDAD, plantillas y expedientes por módulo.",
    ),
    "10-activos-multimedia-y-evidencias": (
        "10 — Activos Multimedia y Evidencias Visuales",
        "Capturas de referencia/auditoría visual (`screenshots/`) y catálogo audiovisual institucional (`Archivos_PAGPA/`).",
    ),
}


def slugify_segment(name: str) -> str:
    """Convierte un nombre de archivo o carpeta a kebab-case ASCII limpio."""
    p = Path(name)
    stem = p.stem if p.suffix else name
    suffix = p.suffix.lower() if p.suffix else ""
    normalized = unicodedata.normalize("NFKD", stem).encode("ascii", "ignore").decode("ascii")
    normalized = re.sub(r"[_\s]+", "-", normalized)
    normalized = re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", normalized)
    normalized = re.sub(r"[^a-zA-Z0-9-]+", "-", normalized).strip("-").lower()
    normalized = re.sub(r"-{2,}", "-", normalized)
    return f"{normalized}{suffix}"


def map_squad_rel(rel_parts: Tuple[str, ...], normalize_file: bool = True) -> Path:
    mapped: List[str] = []
    for i, part in enumerate(rel_parts):
        is_last = i == len(rel_parts) - 1
        if part in SQUAD_FOLDER_MAP:
            mapped.append(SQUAD_FOLDER_MAP[part])
        elif not is_last or normalize_file:
            mapped.append(slugify_segment(part))
        else:
            mapped.append(part)
    return Path(*mapped)


def build_file_maps() -> Tuple[
    Dict[Path, Path],
    Dict[Path, Path],
    Dict[Path, Path],
    Dict[Path, Path],
]:
    """
    Retorna:
      - web_file_map: Path(web_abs) -> Path(dest_rel)
      - mobile_file_map: Path(mobile_abs) -> Path(dest_rel)
      - web_dir_map: Path(web_abs) -> Path(dest_rel_dir_or_readme)
      - mobile_dir_map: Path(mobile_abs) -> Path(dest_rel_dir_or_readme)
    """
    web_file_map: Dict[Path, Path] = {}
    mobile_file_map: Dict[Path, Path] = {}
    web_dir_map: Dict[Path, Path] = {}
    mobile_dir_map: Dict[Path, Path] = {}

    def add_web(src_rel: str, dst_rel: str) -> None:
        src = (WEB_ROOT / src_rel).resolve()
        if not src.exists():
            raise FileNotFoundError(f"Archivo fuente faltante en web: {src}")
        web_file_map[src] = Path(dst_rel)

    def add_mobile(src_rel: str, dst_rel: str) -> None:
        src = (MOBILE_ROOT / src_rel).resolve()
        if not src.exists():
            raise FileNotFoundError(f"Archivo fuente faltante en mobile: {src}")
        mobile_file_map[src] = Path(dst_rel)

    # 00 - Gobernanza y alcance
    add_web("README.md", "00-gobernanza-y-alcance/vision-general-sistema.md")
    add_web("AGENTS.md", "00-gobernanza-y-alcance/directivas-agentes-y-squads.md")
    if (WEB_ROOT / "PROJECT_PLAYBOOK.md").exists():
        add_web("PROJECT_PLAYBOOK.md", "00-gobernanza-y-alcance/project-playbook.md")
    if (WEB_ROOT / "toolkit.config.json").exists():
        add_web("toolkit.config.json", "00-gobernanza-y-alcance/toolkit.config.json")
    add_web("PLAN.md", "00-gobernanza-y-alcance/plan-maestro-core.md")
    add_web("D - Base 1 - 01092026/plan_trabajo.md", "00-gobernanza-y-alcance/plan-trabajo-general.md")
    add_web("D - Base 1 - 01092026/Fase 2/limites_y_alcance_proyecto.md", "00-gobernanza-y-alcance/limites-y-alcance-proyecto.md")
    add_web(".agents/rules/orden_lectura_obligatorio.md", "00-gobernanza-y-alcance/orden-lectura-obligatorio.md")
    add_web(".agents/skills/guia-lectura-proyecto/SKILL.md", "00-gobernanza-y-alcance/guia-navegacion-proyecto.md")
    add_web("docs/REPOSITORIO_CENTRAL_DOCS.md", "00-gobernanza-y-alcance/repositorio-central-docs.md")
    add_web(".agents/rules/sdd_rules.md", "00-gobernanza-y-alcance/reglas-ingenieria/sdd-rules.md")
    add_web(".agents/rules/regla_despeje_cabecera.md", "00-gobernanza-y-alcance/reglas-ingenieria/regla-despeje-cabecera.md")
    add_web(".agents/rules/regla_diseno_shadcn_ui.md", "00-gobernanza-y-alcance/reglas-ingenieria/regla-diseno-shadcn-ui.md")
    add_web(".agents/skills/sdd-authoring/resources/plantilla_sdd.md", "00-gobernanza-y-alcance/reglas-ingenieria/plantilla-sdd-ieee1016.md")

    # 01 - Fase 1
    fase1_root = WEB_ROOT / "D - Base 1 - 01092026/Fase 1"
    for f in sorted(fase1_root.rglob("*")):
        if not f.is_file():
            continue
        rel = f.relative_to(fase1_root)
        if rel.as_posix() == "deliminatacions.md":
            dst = Path("01-fase1-antecedentes-y-c4/delimitaciones.md")
        elif rel.parts[0] == "Requerimientos":
            dst = Path("01-fase1-antecedentes-y-c4/requerimientos-preliminares") / map_squad_rel(rel.parts[1:])
        elif rel.parts[0] == "C4":
            dst = Path("01-fase1-antecedentes-y-c4/modelo-c4-preliminar") / map_squad_rel(rel.parts[1:])
        else:
            dst = Path("01-fase1-antecedentes-y-c4") / map_squad_rel(rel.parts)
        web_file_map[f.resolve()] = dst

    # 02 - Ingeniería de Requisitos (Fase 2)
    add_web("D - Base 1 - 01092026/Fase 2/README.md", "02-ingenieria-requisitos/indice-fase-2.md")
    for sub_src, sub_dst in [
        ("D - Base 1 - 01092026/Fase 2/Requisitos Funcionales", "02-ingenieria-requisitos/requisitos-funcionales"),
        ("D - Base 1 - 01092026/Fase 2/Requisitos No Funcionales", "02-ingenieria-requisitos/requisitos-no-funcionales"),
        ("D - Base 1 - 01092026/Fase 2/Casos de uso", "02-ingenieria-requisitos/casos-de-uso"),
        ("docs/requirements", "02-ingenieria-requisitos/trazabilidad"),
    ]:
        base = WEB_ROOT / sub_src
        for f in sorted(base.rglob("*")):
            if f.is_file():
                rel = f.relative_to(base)
                web_file_map[f.resolve()] = Path(sub_dst) / map_squad_rel(rel.parts)

    # 03 - Arquitectura y Diseño
    add_web("D - Base 1 - 01092026/Fase 2/stack_tecnologico_proyecto.md", "03-arquitectura-y-diseno/stack-tecnologico-proyecto.md")
    arq_base = WEB_ROOT / "D - Base 1 - 01092026/Fase 2/Arquitectura"
    for f in sorted(arq_base.rglob("*")):
        if not f.is_file():
            continue
        rel = f.relative_to(arq_base)
        rel_str = rel.as_posix()
        if rel_str == "README.md":
            dst = Path("03-arquitectura-y-diseno/indice-arquitectura-sdd.md")
        elif rel_str == "modelo_datos_canonico.md":
            dst = Path("04-base-de-datos/modelo-datos-canonico.md")
        elif rel.parts[0] == "ADR":
            dst = Path("03-arquitectura-y-diseno/adr") / map_squad_rel(rel.parts[1:])
        elif rel.parts[0].startswith("Squad "):
            dst = Path("03-arquitectura-y-diseno/sdd-squads") / map_squad_rel(rel.parts)
        else:
            dst = Path("03-arquitectura-y-diseno") / map_squad_rel(rel.parts)
        web_file_map[f.resolve()] = dst

    for f in sorted((WEB_ROOT / "docs/architecture").rglob("*")):
        if f.is_file():
            rel = f.relative_to(WEB_ROOT / "docs/architecture")
            web_file_map[f.resolve()] = Path("03-arquitectura-y-diseno/arquitectura-aplicada") / map_squad_rel(rel.parts)
    if (WEB_ROOT / "docs/arquitectura").exists():
        for f in sorted((WEB_ROOT / "docs/arquitectura").rglob("*")):
            if f.is_file():
                rel = f.relative_to(WEB_ROOT / "docs/arquitectura")
                web_file_map[f.resolve()] = Path("03-arquitectura-y-diseno/arquitectura-aplicada") / map_squad_rel(rel.parts)
    if (WEB_ROOT / "docs/backend").exists():
        for f in sorted((WEB_ROOT / "docs/backend").rglob("*")):
            if f.is_file():
                rel = f.relative_to(WEB_ROOT / "docs/backend")
                web_file_map[f.resolve()] = Path("03-arquitectura-y-diseno/backend-arquitectura") / map_squad_rel(rel.parts)
    if (WEB_ROOT / "docs/engineering").exists():
        for f in sorted((WEB_ROOT / "docs/engineering").rglob("*")):
            if f.is_file():
                rel = f.relative_to(WEB_ROOT / "docs/engineering")
                web_file_map[f.resolve()] = Path("03-arquitectura-y-diseno/engineering-playbook") / map_squad_rel(rel.parts)

    for f in sorted((WEB_ROOT / "docs").glob("F0_*.md")):
        web_file_map[f.resolve()] = Path("03-arquitectura-y-diseno/transicion-f0-f1") / slugify_segment(f.name)
    for f in sorted((WEB_ROOT / "docs").glob("F1A_*.md")):
        web_file_map[f.resolve()] = Path("03-arquitectura-y-diseno/transicion-f0-f1") / slugify_segment(f.name)
    for f in sorted((WEB_ROOT / "docs/seguridad").rglob("*")):
        if f.is_file():
            rel = f.relative_to(WEB_ROOT / "docs/seguridad")
            web_file_map[f.resolve()] = Path("03-arquitectura-y-diseno/seguridad-rbac") / map_squad_rel(rel.parts)

    # 04 - Base de Datos
    add_web("database/README.md", "04-base-de-datos/guia-operativa-migraciones.md")
    add_web("database/d1/REPORTE_CONVERSION.md", "04-base-de-datos/reporte-conversion-cloudflare-d1.md")
    for f in sorted((WEB_ROOT / "docs/bd").rglob("*")):
        if f.is_file():
            rel = f.relative_to(WEB_ROOT / "docs/bd")
            web_file_map[f.resolve()] = Path("04-base-de-datos") / map_squad_rel(rel.parts)

    # 05 - Contratos e Integración Móvil
    add_web("CONTRATO_WEB_A_MOVIL.md", "05-contratos-e-integracion-movil/contrato-web-a-movil.md")
    add_web("AUDITORIA_ARQUITECTURA_WEB_MOBILE_OFFLINE.md", "05-contratos-e-integracion-movil/auditoria-arquitectura-web-mobile-offline.md")
    add_web("packages/contracts/redocly.yaml", "05-contratos-e-integracion-movil/openapi/redocly.yaml")
    for f in sorted((WEB_ROOT / "packages/contracts/openapi").rglob("*")):
        if f.is_file():
            rel = f.relative_to(WEB_ROOT / "packages/contracts/openapi")
            web_file_map[f.resolve()] = Path("05-contratos-e-integracion-movil/openapi") / rel

    if MOBILE_ROOT.exists():
        add_mobile("README.md", "05-contratos-e-integracion-movil/app-movil/README.md")
        add_mobile("PLAN_IMPLEMENTACION_MOVIL.md", "05-contratos-e-integracion-movil/app-movil/plan-implementacion-movil.md")
        for f in sorted((MOBILE_ROOT / "docs").glob("*.md")):
            mobile_file_map[f.resolve()] = Path("05-contratos-e-integracion-movil/app-movil") / slugify_segment(f.name)

    # 06 - Cloud, Despliegue y Operaciones
    for src_sub, dst_sub in [
        ("docs/cloudflare", "06-cloud-despliegue-y-operaciones/cloudflare"),
        ("docs/deployment", "06-cloud-despliegue-y-operaciones/despliegue"),
        ("docs/saas", "06-cloud-despliegue-y-operaciones/saas-multi-tenant"),
        ("docs/optimizacion", "06-cloud-despliegue-y-operaciones/optimizacion-y-seo"),
        ("docs/seo", "06-cloud-despliegue-y-operaciones/optimizacion-y-seo"),
        ("docs/infraestructura", "06-cloud-despliegue-y-operaciones/infraestructura-as-is-to-be"),
    ]:
        base = WEB_ROOT / src_sub
        if base.exists():
            for f in sorted(base.rglob("*")):
                if f.is_file():
                    rel = f.relative_to(base)
                    web_file_map[f.resolve()] = Path(dst_sub) / map_squad_rel(rel.parts)
    add_web("tests/seo/README.md", "06-cloud-despliegue-y-operaciones/optimizacion-y-seo/pruebas-seo.md")

    # 07 - UI/UX y Portal
    add_web("frontend/README.md", "07-ui-ux-y-portal/guia-frontend.md")
    add_web("frontend/GEMINI.md", "07-ui-ux-y-portal/directivas-ui-frontend.md")
    if (WEB_ROOT / "docs/diseno").exists():
        for f in sorted((WEB_ROOT / "docs/diseno").rglob("*")):
            if f.is_file():
                rel = f.relative_to(WEB_ROOT / "docs/diseno")
                web_file_map[f.resolve()] = Path("07-ui-ux-y-portal/diseno-y-tokens") / map_squad_rel(rel.parts)
    if (WEB_ROOT / "docs/frontend").exists():
        for f in sorted((WEB_ROOT / "docs/frontend").rglob("*")):
            if f.is_file():
                rel = f.relative_to(WEB_ROOT / "docs/frontend")
                web_file_map[f.resolve()] = Path("07-ui-ux-y-portal/especificacion-pantallas-sdd") / map_squad_rel(rel.parts)
    add_web("docs/design-tokens.json", "07-ui-ux-y-portal/design-tokens.json")
    add_web("docs/MATRIZ_VISIONES_POR_RUTA.md", "07-ui-ux-y-portal/matriz-visiones-por-ruta.md")
    for f in sorted((WEB_ROOT / "docs/planeación").rglob("*")):
        if f.is_file():
            rel = f.relative_to(WEB_ROOT / "docs/planeación")
            web_file_map[f.resolve()] = Path("07-ui-ux-y-portal/planeacion-pantallas-y-sidebar") / map_squad_rel(rel.parts)
    for name in ["assets-manifest.md", "reference-audit.md", "visual-comparison.md", "Photos.md"]:
        add_web(f"docs/{name}", f"07-ui-ux-y-portal/auditoria-visual-landing/{slugify_segment(name)}")

    # 08 - Ejecución, Sprints y Auditorías
    for src_sub, dst_sub in [
        ("docs/core", "08-ejecucion-sprints-y-auditorias/sprints-core"),
        ("docs/project-health", "08-ejecucion-sprints-y-auditorias/salud-proyecto"),
        ("docs/qa", "08-ejecucion-sprints-y-auditorias/estrategia-qa"),
    ]:
        base = WEB_ROOT / src_sub
        if base.exists():
            for f in sorted(base.rglob("*")):
                if f.is_file():
                    rel = f.relative_to(base)
                    web_file_map[f.resolve()] = Path(dst_sub) / map_squad_rel(rel.parts)
    for f in sorted((WEB_ROOT / "docs").glob("AUDITORIA_*.md")):
        web_file_map[f.resolve()] = Path("08-ejecucion-sprints-y-auditorias/auditorias-tecnicas") / slugify_segment(f.name)
    add_web("tests/auditoria/README.md", "08-ejecucion-sprints-y-auditorias/auditorias-tecnicas/pruebas-auditoria.md")
    for name in ["PLAN_TRABAJO_16_CRITERIOS.md", "INFORME_FINAL_16_CRITERIOS.md", "GUION_PRESENTACION_16_CRITERIOS.md"]:
        add_web(f"docs/{name}", f"08-ejecucion-sprints-y-auditorias/evaluacion-16-criterios/{slugify_segment(name)}")

    # 09 - SDD_VERSIONES (mantiene nombres canónicos de expedientes SDD-YYYY-NNN y carpetas de módulos)
    sdd_root = WEB_ROOT / "SDD_VERSIONES"
    for f in sorted(sdd_root.rglob("*")):
        if f.is_file():
            rel = f.relative_to(sdd_root)
            web_file_map[f.resolve()] = Path("09-control-versiones-sdd") / rel

    # 10 - Activos multimedia y evidencias (conserva nombres exactos para no alterar referencias técnicas)
    for src_sub, dst_sub in [
        ("docs/screenshots", "10-activos-multimedia-y-evidencias/screenshots"),
        ("docs/Archivos_PAGPA", "10-activos-multimedia-y-evidencias/Archivos_PAGPA"),
    ]:
        base = WEB_ROOT / src_sub
        for f in sorted(base.rglob("*")):
            if f.is_file():
                rel = f.relative_to(base)
                web_file_map[f.resolve()] = Path(dst_sub) / rel

    # Mapeo de directorios frecuentes para enlaces que apuntan a carpetas
    dir_entries = [
        ("D - Base 1 - 01092026", "00-gobernanza-y-alcance/plan-trabajo-general.md"),
        ("D - Base 1 - 01092026/Fase 1", "01-fase1-antecedentes-y-c4/README.md"),
        ("D - Base 1 - 01092026/Fase 2", "02-ingenieria-requisitos/indice-fase-2.md"),
        ("D - Base 1 - 01092026/Fase 2/Arquitectura", "03-arquitectura-y-diseno/indice-arquitectura-sdd.md"),
        ("D - Base 1 - 01092026/Fase 2/Arquitectura/ADR", "03-arquitectura-y-diseno/adr/README.md"),
        ("D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad", "03-arquitectura-y-diseno/sdd-squads/squad-1-core-y-seguridad/sdd-squad-1.md"),
        ("D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia", "03-arquitectura-y-diseno/sdd-squads/squad-2-matricula-y-asistencia/README.md"),
        ("D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel", "03-arquitectura-y-diseno/sdd-squads/squad-3-calificaciones-y-modo-excel/sdd-squad-3.md"),
        ("D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 4 - Analitica y Dashboards", "03-arquitectura-y-diseno/sdd-squads/squad-4-analitica-y-dashboards/README.md"),
        ("D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web", "03-arquitectura-y-diseno/sdd-squads/squad-5-secretaria-y-portal-web/README.md"),
        ("D - Base 1 - 01092026/Fase 2/Casos de uso", "02-ingenieria-requisitos/casos-de-uso/README.md"),
        ("D - Base 1 - 01092026/Fase 2/Requisitos Funcionales", "02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md"),
        ("D - Base 1 - 01092026/Fase 2/Requisitos No Funcionales", "02-ingenieria-requisitos/requisitos-no-funcionales/requisitos-no-funcionales.md"),
        ("docs", "README.md"),
        ("docs/architecture", "03-arquitectura-y-diseno/arquitectura-aplicada/00-auditoria-inicial.md"),
        ("docs/core", "08-ejecucion-sprints-y-auditorias/sprints-core/operacion-core.md"),
        ("docs/project-health", "08-ejecucion-sprints-y-auditorias/salud-proyecto/avance-2026-11-16.md"),
        ("docs/requirements", "02-ingenieria-requisitos/trazabilidad/matriz-rf-arquitectura.md"),
        ("docs/Archivos_PAGPA", "10-activos-multimedia-y-evidencias/Archivos_PAGPA"),
        ("docs/screenshots", "10-activos-multimedia-y-evidencias/screenshots"),
        ("packages/contracts/openapi", "05-contratos-e-integracion-movil/openapi/openapi.yaml"),
        ("SDD_VERSIONES", "09-control-versiones-sdd/README.md"),
        ("SDD_VERSIONES/MODULOS", "09-control-versiones-sdd/MAPA_MODULOS.md"),
        ("SDD_VERSIONES/PLANTILLAS", "09-control-versiones-sdd/PLANTILLAS"),
        ("SDD_VERSIONES/RELEASES", "09-control-versiones-sdd/RELEASES/README.md"),
    ]
    for src_d, dst_d in dir_entries:
        p = (WEB_ROOT / src_d).resolve()
        if p.exists():
            web_dir_map[p] = Path(dst_d)

    # Subdirectorios de SDD_VERSIONES/MODULOS/*
    for d in (WEB_ROOT / "SDD_VERSIONES/MODULOS").rglob("*"):
        if d.is_dir():
            rel = d.relative_to(WEB_ROOT / "SDD_VERSIONES")
            readme = d / "README.md"
            if readme.exists():
                web_dir_map[d.resolve()] = Path("09-control-versiones-sdd") / rel / "README.md"
            else:
                web_dir_map[d.resolve()] = Path("09-control-versiones-sdd") / rel

    return web_file_map, mobile_file_map, web_dir_map, mobile_dir_map


def verify_completeness(web_file_map: Dict[Path, Path]) -> None:
    """Garantiza que ningún archivo documental en carpetas clave quede sin migrar."""
    required_roots = [
        "D - Base 1 - 01092026",
        "docs",
        "SDD_VERSIONES",
        "packages/contracts/openapi",
    ]
    missing: List[str] = []
    for root_rel in required_roots:
        for f in (WEB_ROOT / root_rel).rglob("*"):
            if f.is_file():
                rf = f.resolve()
                if rf not in web_file_map:
                    missing.append(f.relative_to(WEB_ROOT).as_posix())
    if missing:
        raise RuntimeError(
            f"Se detectaron {len(missing)} archivos sin mapear:\n  - " + "\n  - ".join(missing[:30])
        )


def encode_rel_url(rel_path: str) -> str:
    """Codifica espacios y caracteres especiales en rutas relativas para Markdown."""
    parts = rel_path.split("/")
    encoded = [quote(part, safe="-._~") if part not in (".", "..") else part for part in parts]
    return "/".join(encoded)


def resolve_local_uri(raw_path: str) -> Optional[Path]:
    """Convierte URIs file:///c:/... o file:///d:/zapata 2026 - II/school-management-system/... a Path local."""
    decoded = unquote(raw_path)
    low = decoded.lower()
    prefixes = [
        "file:///c:/2026 - 2/zapatex/school-management-system/",
        "file:///d:/zapata 2026 - ii/school-management-system/",
    ]
    for pref in prefixes:
        if low.startswith(pref):
            tail = decoded[len(pref):].lstrip("/")
            return (WEB_ROOT / tail).resolve()
    return None


def rewrite_markdown_links(
    content: str,
    src_file: Path,
    src_repo_root: Path,
    dst_file_rel: Path,
    web_file_map: Dict[Path, Path],
    mobile_file_map: Dict[Path, Path],
    web_dir_map: Dict[Path, Path],
    mobile_dir_map: Dict[Path, Path],
) -> str:
    """Reescribe enlaces Markdown fuera de bloques de código cercados."""
    link_pattern = re.compile(
        r'(!?\[[^\]]*\])\(((?:[^()\s]+|\([^()\s]*\))+(?:\s+(?:[^()"\s]+|\([^()\s]*\))+)?)(?:\s+"([^"]*)")?\)'
    )

    def replace_link(match: re.Match[str]) -> str:
        prefix = match.group(1)
        raw_target = match.group(2).strip()
        title_part = f' "{match.group(3)}"' if match.group(3) else ""

        # Ignorar enlaces externos, mailto, tel, data, o anclas internas del mismo archivo
        if (
            raw_target.startswith(("http://", "https://", "mailto:", "tel:", "data:", "#"))
            or "{{" in raw_target
        ):
            return match.group(0)

        # Separar fragmento (#...)
        if "#" in raw_target:
            target_no_frag, frag = raw_target.split("#", 1)
            frag_str = f"#{frag}"
        else:
            target_no_frag = raw_target
            frag_str = ""

        target_no_frag_clean = unquote(target_no_frag)
        resolved: Optional[Path] = None
        target_repo: str = "web" if src_repo_root == WEB_ROOT else "mobile"

        if target_no_frag.lower().startswith("file:///"):
            resolved = resolve_local_uri(target_no_frag)
            target_repo = "web"
        else:
            candidate = (src_file.parent / target_no_frag_clean).resolve()
            resolved = candidate
            if not resolved.exists():
                # Intentar relativo a la raíz del repo origen
                alt = (src_repo_root / target_no_frag_clean.lstrip("/")).resolve()
                if alt.exists():
                    resolved = alt

        if resolved is None:
            return match.group(0)

        # 1. ¿Está mapeado en el nuevo repo de documentación?
        all_files = {**web_file_map, **mobile_file_map}
        all_dirs = {**web_dir_map, **mobile_dir_map}

        if resolved in all_files:
            target_dst_rel = all_files[resolved]
            rel_out = os.path.relpath(target_dst_rel.as_posix(), dst_file_rel.parent.as_posix()).replace("\\", "/")
            return f"{prefix}({encode_rel_url(rel_out)}{frag_str}{title_part})"

        if resolved in all_dirs:
            target_dst_rel = all_dirs[resolved]
            rel_out = os.path.relpath(target_dst_rel.as_posix(), dst_file_rel.parent.as_posix()).replace("\\", "/")
            return f"{prefix}({encode_rel_url(rel_out)}{frag_str}{title_part})"

        # 2. ¿Es un archivo o directorio de código fuente en school-management-system?
        try:
            rel_web = resolved.relative_to(WEB_ROOT)
            code_roots = ("frontend", "backend", "database", "tests", "packages", ".github", ".agents", "docker-compose.yml", "vercel.json")
            if resolved.exists() or rel_web.parts[0] in code_roots:
                kind = "tree" if resolved.is_dir() else "blob"
                url = f"{WEB_GITHUB_BASE}/{kind}/dev/{quote(rel_web.as_posix(), safe='/')}"
                return f"{prefix}({url}{frag_str}{title_part})"
        except ValueError:
            pass

        # 3. ¿Es un archivo o directorio de código fuente en app - PAGPA?
        if MOBILE_ROOT.exists():
            try:
                rel_mob = resolved.relative_to(MOBILE_ROOT)
                if resolved.exists():
                    kind = "tree" if resolved.is_dir() else "blob"
                    url = f"{MOBILE_GITHUB_BASE}/{kind}/main/{quote(rel_mob.as_posix(), safe='/')}"
                    return f"{prefix}({url}{frag_str}{title_part})"
            except ValueError:
                pass

        # 4. Casos históricos conocidos en textos antiguos (ej. lib/core/theme/) o video en Drive
        if "lib/core/theme" in raw_target:
            target_dst_rel = Path("07-ui-ux-y-portal/tokens-diseno.md")
            rel_out = os.path.relpath(target_dst_rel.as_posix(), dst_file_rel.parent.as_posix()).replace("\\", "/")
            return f"{prefix}({encode_rel_url(rel_out)}{title_part})"

        if "Horizontal_Actividades_Recreativas.mp4" in raw_target:
            return f"{prefix}(https://drive.google.com/drive/folders/1yq-V7GN4UyBjWTvHMaD1SQ60EgI_7aZa?usp=sharing{title_part})"

        # Si era un file:/// que ya no existe en disco, apuntar al repo web para evitar enlaces file:/// rotos
        if raw_target.lower().startswith("file:///"):
            tail = unquote(target_no_frag).split("school-management-system/")[-1].lstrip("/")
            return f"{prefix}({WEB_GITHUB_BASE}/blob/dev/{quote(tail, safe='/')}{frag_str}{title_part})"

        return match.group(0)

    # Procesar línea por línea respetando bloques de código cercados (``` o ~~~)
    lines = content.splitlines(keepends=True)
    out_lines: List[str] = []
    in_fence = False
    fence_char = ""
    for line in lines:
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            marker = stripped[:3]
            if not in_fence:
                in_fence = True
                fence_char = marker
            elif marker == fence_char:
                in_fence = False
                fence_char = ""
            out_lines.append(line)
            continue
        if in_fence:
            out_lines.append(line)
        else:
            out_lines.append(link_pattern.sub(replace_link, line))

    return "".join(out_lines)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def generate_domain_indexes(migrated_files: List[Path]) -> None:
    """Genera README.md navegable para cada dominio que no traiga uno propio."""
    by_domain: Dict[str, List[Path]] = {d: [] for d in DOMAIN_TITLES}
    for rel in migrated_files:
        top = rel.parts[0]
        if top in by_domain:
            by_domain[top].append(rel)

    for domain, (title, desc) in DOMAIN_TITLES.items():
        readme_path = DOCS_ROOT / domain / "README.md"
        # En 09-control-versiones-sdd ya existe README.md canónico; añadimos enlace de retorno si falta
        if readme_path.exists():
            txt = readme_path.read_text(encoding="utf-8")
            back_banner = "[← Volver al Portal Maestro](../README.md)"
            if back_banner not in txt:
                readme_path.write_text(f"> {back_banner}\n\n{txt}", encoding="utf-8")
            continue

        items = sorted(by_domain[domain])
        lines = [
            f"> [← Volver al Portal Maestro](../README.md)",
            "",
            f"# {title}",
            "",
            desc,
            "",
            "---",
            "",
            "## Contenido del Dominio",
            "",
        ]
        if domain == "10-activos-multimedia-y-evidencias":
            lines.extend([
                f"- Total de activos multimedia y capturas migradas: **{len(items)} archivos**.",
                "- Catálogo descriptivo y fichas de uso: [`07-ui-ux-y-portal/auditoria-visual-landing/photos.md`](../07-ui-ux-y-portal/auditoria-visual-landing/photos.md)",
                "- Manifiesto de reemplazos visuales: [`07-ui-ux-y-portal/auditoria-visual-landing/assets-manifest.md`](../07-ui-ux-y-portal/auditoria-visual-landing/assets-manifest.md)",
                "",
                "### Carpetas principales",
                "- `Archivos_PAGPA/` — Fotografías panorámicas y videos institucionales del plantel.",
                "- `screenshots/` — Capturas de referencia y validación visual en múltiples resoluciones.",
                "",
            ])
        else:
            lines.append("| Documento / Archivo | Ruta estandarizada |")
            lines.append("|---|---|")
            for rel in items:
                sub = rel.relative_to(domain).as_posix()
                lines.append(f"| `{rel.name}` | [`{sub}`]({encode_rel_url(sub)}) |")
            lines.append("")

        readme_path.parent.mkdir(parents=True, exist_ok=True)
        readme_path.write_text("\n".join(lines), encoding="utf-8")


def generate_root_portal(manifest_entries: List[dict]) -> None:
    """Genera README.md (Portal Maestro) y MAPA_TRAZABILIDAD_REPOSITORIOS.md en pagpa-docs-repo."""
    domain_counts: Dict[str, int] = {}
    for entry in manifest_entries:
        dom = entry["dest"].split("/")[0]
        domain_counts[dom] = domain_counts.get(dom, 0) + 1

    portal = f"""<div align="center">

# Repositorio Maestro de Documentación — Sistema PAGPA (UNSCH)

### Planteles de Aplicación "Guamán Poma de Ayala" · Servicio Social Universitario IS-480 (2026-II)
**Fuente Única de Documentación Estandarizada y Relacionada del Ecosistema**

[![Web & API](https://img.shields.io/badge/Repo_Web_&_API-school--management--system-1B4332?style=for-the-badge&logo=github)]({WEB_GITHUB_BASE})
[![App Móvil](https://img.shields.io/badge/Repo_App_Móvil-APP--PAGPA-1D4ED8?style=for-the-badge&logo=android)]({MOBILE_GITHUB_BASE})
[![Docs](https://img.shields.io/badge/Docs_Estandarizados-11_Dominios-0F172A?style=for-the-badge&logo=readthedocs)]({DOCS_GITHUB_BASE})

</div>

---

## 1. Ecosistema Oficial de Repositorios Relacionados

| Repositorio | Responsabilidad | Rama principal | Enlace |
|---|---|---|---|
| **`proy-Pagpa----DOCS`** *(este repositorio)* | Documentación total estandarizada: Fases 1–3, 89 RF, 20 RNF, 89 CU, ADRs, SDDs, OpenAPI, Sprints, `SDD_VERSIONES` y evidencias | `main` / `dev` | [`proy-Pagpa----DOCS`]({DOCS_GITHUB_BASE}) |
| **`school-management-system`** | Código fuente Web (Next.js 15 / React 19), Backend (Express / Cloudflare Workers), BD (PostgreSQL 16 / D1) y contratos | `dev` / `main` | [`school-management-system`]({WEB_GITHUB_BASE}) |
| **`APP---school-management-system---pagpa`** | Aplicación móvil Android (Kotlin / Jetpack Compose) offline-first para portería, asistencia y sincronización | `main` | [`APP---school-management-system---pagpa`]({MOBILE_GITHUB_BASE}) |

> [!IMPORTANT]
> Todos los enlaces internos entre documentos usan rutas relativas verificadas dentro de este repositorio, y todas las referencias hacia archivos de código fuente enlazan directamente al archivo correspondiente en GitHub.

---

## 2. Secuencia Obligatoria de Lectura (5 Fases)

1. **Fase 0 — Reglas y Fronteras (5 min):**
   - [`directivas-agentes-y-squads.md`](00-gobernanza-y-alcance/directivas-agentes-y-squads.md)
   - [`orden-lectura-obligatorio.md`](00-gobernanza-y-alcance/orden-lectura-obligatorio.md)
   - [`limites-y-alcance-proyecto.md`](00-gobernanza-y-alcance/limites-y-alcance-proyecto.md) *(Scope Freeze y Out-of-Scope)*
2. **Fase 1 — Negocio y Requerimientos (15 min):**
   - [`indice-fase-2.md`](02-ingenieria-requisitos/indice-fase-2.md)
   - [`requisitos-funcionales.md`](02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) *(89 RF oficiales)*
   - [`casos-de-uso/README.md`](02-ingenieria-requisitos/casos-de-uso/README.md) *(89 Casos de Uso)*
   - [`requisitos-no-funcionales.md`](02-ingenieria-requisitos/requisitos-no-funcionales/requisitos-no-funcionales.md) *(20 RNF ISO/IEC 25010)*
3. **Fase 2 — Arquitectura y Contratos (15 min):**
   - [`stack-tecnologico-proyecto.md`](03-arquitectura-y-diseno/stack-tecnologico-proyecto.md)
   - [`arquitectura-sistema.md`](03-arquitectura-y-diseno/arquitectura-sistema.md)
   - [`requisitos-funcionales-tecnicos.md`](02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales-tecnicos.md)
   - [`00-auditoria-inicial.md`](03-arquitectura-y-diseno/arquitectura-aplicada/00-auditoria-inicial.md) y [`matriz-rf-arquitectura.md`](02-ingenieria-requisitos/trazabilidad/matriz-rf-arquitectura.md)
4. **Fase 3 — Diseño de Detalle SDD (20 min):**
   - [`sdd-rules.md`](00-gobernanza-y-alcance/reglas-ingenieria/sdd-rules.md) y [`plantilla-sdd-ieee1016.md`](00-gobernanza-y-alcance/reglas-ingenieria/plantilla-sdd-ieee1016.md)
   - [`indice-arquitectura-sdd.md`](03-arquitectura-y-diseno/indice-arquitectura-sdd.md)
5. **Fase 4 — Trazabilidad de Cambios y Código:**
   - [`09-control-versiones-sdd/README.md`](09-control-versiones-sdd/README.md) · [`MAPA_MODULOS.md`](09-control-versiones-sdd/MAPA_MODULOS.md) · [`TRAZABILIDAD.md`](09-control-versiones-sdd/TRAZABILIDAD.md)

---

## 3. Directorio Estandarizado por Dominios

| Dominio | Carpeta | Archivos | Índice |
|---|---|---:|---|
"""
    for dom, (title, _) in DOMAIN_TITLES.items():
        cnt = domain_counts.get(dom, 0)
        portal += f"| {title} | `{dom}/` | {cnt} | [`README.md`]({dom}/README.md) |\n"

    portal += f"""
---

## 4. Acceso Rápido por Squad y Cliente Móvil

| Squad / Plataforma | Requisitos | Casos de Uso | Diseño SDD | Control de Cambios |
|---|---|---|---|---|
| **Squad 1 — Core y Seguridad** | [`squad-1`](02-ingenieria-requisitos/requisitos-funcionales/squad-1-core-y-seguridad/README.md) | [`CU Squad 1`](02-ingenieria-requisitos/casos-de-uso/squad-1-core-y-seguridad/README.md) | [`sdd-squad-1.md`](03-arquitectura-y-diseno/sdd-squads/squad-1-core-y-seguridad/sdd-squad-1.md) | [`squad_1_core`](09-control-versiones-sdd/MODULOS/squad_1_core/README.md) |
| **Squad 2 — Matrícula y Asistencia** | [`squad-2`](02-ingenieria-requisitos/requisitos-funcionales/squad-2-matricula-y-asistencia/README.md) | [`CU Squad 2`](02-ingenieria-requisitos/casos-de-uso/squad-2-matricula-y-asistencia/README.md) | [`Squad 2`](03-arquitectura-y-diseno/sdd-squads/squad-2-matricula-y-asistencia/README.md) | [`squad_2_asistencia`](09-control-versiones-sdd/MODULOS/squad_2_asistencia/README.md) |
| **Squad 3 — Calificaciones y Modo Excel** | [`squad-3`](02-ingenieria-requisitos/requisitos-funcionales/squad-3-calificaciones-y-modo-excel/README.md) | [`CU Squad 3`](02-ingenieria-requisitos/casos-de-uso/squad-3-calificaciones-y-modo-excel/README.md) | [`sdd-squad-3.md`](03-arquitectura-y-diseno/sdd-squads/squad-3-calificaciones-y-modo-excel/sdd-squad-3.md) | [`squad_3_calificaciones`](09-control-versiones-sdd/MODULOS/squad_3_calificaciones/README.md) |
| **Squad 4 — Analítica y Dashboards** | [`squad-4`](02-ingenieria-requisitos/requisitos-funcionales/squad-4-analitica-y-dashboards/README.md) | [`CU Squad 4`](02-ingenieria-requisitos/casos-de-uso/squad-4-analitica-y-dashboards/README.md) | [`Squad 4`](03-arquitectura-y-diseno/sdd-squads/squad-4-analitica-y-dashboards/README.md) | [`squad_4_analitica`](09-control-versiones-sdd/MODULOS/squad_4_analitica/README.md) |
| **Squad 5 — Secretaría y Portal Web** | [`squad-5`](02-ingenieria-requisitos/requisitos-funcionales/squad-5-secretaria-y-portal-web/README.md) | [`CU Squad 5`](02-ingenieria-requisitos/casos-de-uso/squad-5-secretaria-y-portal-web/README.md) | [`Squad 5`](03-arquitectura-y-diseno/sdd-squads/squad-5-secretaria-y-portal-web/README.md) | [`squad_5_secretaria`](09-control-versiones-sdd/MODULOS/squad_5_secretaria/README.md) |
| **App Móvil (Android Kotlin)** | [`contrato-web-a-movil.md`](05-contratos-e-integracion-movil/contrato-web-a-movil.md) | [`auditoria-offline.md`](05-contratos-e-integracion-movil/auditoria-arquitectura-web-mobile-offline.md) | [`app-movil/README.md`](05-contratos-e-integracion-movil/app-movil/README.md) | [`plan-implementacion-movil.md`](05-contratos-e-integracion-movil/app-movil/plan-implementacion-movil.md) |

---

## 5. Sincronización y Validación Automática

- Mapa detallado de relación entre repositorios: [`MAPA_TRAZABILIDAD_REPOSITORIOS.md`](MAPA_TRAZABILIDAD_REPOSITORIOS.md)
- Manifiesto completo de archivos migrados: [`docs-manifest.json`](docs-manifest.json)
- Validar integridad de enlaces y ausencia de secretos:

```bash
python3 scripts/validate_links.py
```
"""
    (DOCS_ROOT / "README.md").write_text(portal, encoding="utf-8")

    traz = f"""# Mapa de Trazabilidad entre Repositorios (PAGPA)

Este documento relaciona cada dominio estandarizado de **`proy-Pagpa----DOCS`** con su origen exacto en **`school-management-system`** y **`APP---school-management-system---pagpa`**.

| Dominio en `proy-Pagpa----DOCS` | Origen en `school-management-system` / `app - PAGPA` | Total archivos |
|---|---|---:|
| `00-gobernanza-y-alcance/` | `README.md`, `AGENTS.md`, `PLAN.md`, `D - Base 1 - 01092026/plan_trabajo.md`, `limites_y_alcance_proyecto.md`, `.agents/rules/*`, plantilla SDD, `docs/REPOSITORIO_CENTRAL_DOCS.md` | {domain_counts.get("00-gobernanza-y-alcance", 0)} |
| `01-fase1-antecedentes-y-c4/` | `D - Base 1 - 01092026/Fase 1/**` | {domain_counts.get("01-fase1-antecedentes-y-c4", 0)} |
| `02-ingenieria-requisitos/` | `D - Base 1 - 01092026/Fase 2/{{README.md, Requisitos Funcionales/, Requisitos No Funcionales/, Casos de uso/}}`, `docs/requirements/**` | {domain_counts.get("02-ingenieria-requisitos", 0)} |
| `03-arquitectura-y-diseno/` | `D - Base 1 - 01092026/Fase 2/{{stack_tecnologico_proyecto.md, Arquitectura/}}`, `docs/architecture/**`, `docs/arquitectura/`, `docs/F0_*`, `docs/F1A_*`, `docs/seguridad/**` | {domain_counts.get("03-arquitectura-y-diseno", 0)} |
| `04-base-de-datos/` | `modelo_datos_canonico.md`, `database/README.md`, `docs/bd/**`, `database/d1/REPORTE_CONVERSION.md` | {domain_counts.get("04-base-de-datos", 0)} |
| `05-contratos-e-integracion-movil/` | `CONTRATO_WEB_A_MOVIL.md`, `AUDITORIA_ARQUITECTURA_WEB_MOBILE_OFFLINE.md`, `packages/contracts/openapi/**`, `../app - PAGPA/{{README.md, PLAN_IMPLEMENTACION_MOVIL.md, docs/}}` | {domain_counts.get("05-contratos-e-integracion-movil", 0)} |
| `06-cloud-despliegue-y-operaciones/` | `docs/cloudflare/**`, `docs/deployment/**`, `docs/saas/**`, `docs/optimizacion/**`, `docs/seo/**`, `tests/seo/README.md` | {domain_counts.get("06-cloud-despliegue-y-operaciones", 0)} |
| `07-ui-ux-y-portal/` | `frontend/{{README.md, GEMINI.md}}`, `docs/diseno/`, `docs/design-tokens.json`, `docs/MATRIZ_VISIONES_POR_RUTA.md`, `docs/planeación/**`, auditoría visual | {domain_counts.get("07-ui-ux-y-portal", 0)} |
| `08-ejecucion-sprints-y-auditorias/` | `docs/core/**`, `docs/project-health/**`, `docs/AUDITORIA_*.md`, `tests/auditoria/README.md`, informes 16 criterios | {domain_counts.get("08-ejecucion-sprints-y-auditorias", 0)} |
| `09-control-versiones-sdd/` | `SDD_VERSIONES/**` | {domain_counts.get("09-control-versiones-sdd", 0)} |
| `10-activos-multimedia-y-evidencias/` | `docs/screenshots/**`, `docs/Archivos_PAGPA/**` | {domain_counts.get("10-activos-multimedia-y-evidencias", 0)} |

**Total de archivos migrados:** {len(manifest_entries)}
"""
    (DOCS_ROOT / "MAPA_TRAZABILIDAD_REPOSITORIOS.md").write_text(traz, encoding="utf-8")


def run_autopilot_docs() -> None:
    """Regenera la capa de documentación viva mediante Developer Autopilot sin alterar código fuente."""
    commands = [
        ["autopilot", "rutas", "extraer", "--merge"],
        ["autopilot", "rutas", "generar"],
        ["autopilot", "bd", "generar"],
        ["autopilot", "tokens", "extraer"],
        ["autopilot", "tokens", "generar"],
        ["autopilot", "busqueda", "generar"],
        ["autopilot", "pantallas", "sincronizar"],
        ["autopilot", "pantallas", "generar"],
        ["autopilot", "backend", "iniciar"],
        ["autopilot", "seguridad", "iniciar"],
        ["autopilot", "qa", "iniciar"],
        ["autopilot", "infra", "iniciar"],
        ["autopilot", "playbook", "iniciar"],
    ]
    use_shell = os.name == "nt"
    for cmd in commands:
        print(f"▶ Ejecutando: {' '.join(cmd)}")
        res = subprocess.run(cmd, cwd=WEB_ROOT, shell=use_shell)
        if res.returncode != 0:
            print(f"⚠️  Aviso: {' '.join(cmd)} terminó con código {res.returncode}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Sincroniza y estandariza la documentación PAGPA hacia pagpa-docs-repo.")
    parser.add_argument("--autopilot", action="store_true", help="Ejecuta los generadores documentales de Developer Autopilot antes de sincronizar.")
    args = parser.parse_args()

    if args.autopilot:
        run_autopilot_docs()

    web_file_map, mobile_file_map, web_dir_map, mobile_dir_map = build_file_maps()
    verify_completeness(web_file_map)

    DOCS_ROOT.mkdir(parents=True, exist_ok=True)
    # Limpiar carpetas de dominio previas para sincronización idempotente
    for dom in DOMAIN_TITLES:
        target_dom = DOCS_ROOT / dom
        if target_dom.exists():
            shutil.rmtree(target_dom)

    manifest_entries: List[dict] = []
    migrated_rels: List[Path] = []

    def copy_set(file_map: Dict[Path, Path], repo_root: Path, repo_name: str) -> None:
        for src, dst_rel in sorted(file_map.items(), key=lambda kv: kv[1].as_posix()):
            dst = DOCS_ROOT / dst_rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            if src.suffix.lower() == ".md":
                raw = src.read_text(encoding="utf-8", errors="replace")
                rewritten = rewrite_markdown_links(
                    raw, src, repo_root, dst_rel,
                    web_file_map, mobile_file_map, web_dir_map, mobile_dir_map,
                )
                dst.write_text(rewritten, encoding="utf-8")
            else:
                shutil.copy2(src, dst)
            migrated_rels.append(dst_rel)
            manifest_entries.append({
                "source_repo": repo_name,
                "source": src.relative_to(repo_root).as_posix(),
                "dest": dst_rel.as_posix(),
                "size_bytes": dst.stat().st_size,
                "sha256": sha256_file(dst),
            })

    copy_set(web_file_map, WEB_ROOT, "school-management-system")
    copy_set(mobile_file_map, MOBILE_ROOT, "APP---school-management-system---pagpa")

    # Copiar LICENSE si existe
    if (WEB_ROOT / "LICENSE").exists():
        shutil.copy2(WEB_ROOT / "LICENSE", DOCS_ROOT / "LICENSE")

    generate_domain_indexes(migrated_rels)
    generate_root_portal(manifest_entries)

    manifest = {
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "target_repository": DOCS_GITHUB_BASE,
        "total_files": len(manifest_entries),
        "files": manifest_entries,
    }
    (DOCS_ROOT / "docs-manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"Sincronización completada: {len(manifest_entries)} archivos migrados en {DOCS_ROOT}")


if __name__ == "__main__":
    main()

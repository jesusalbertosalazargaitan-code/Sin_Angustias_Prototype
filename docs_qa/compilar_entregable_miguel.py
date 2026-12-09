#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Compilador Integral del Informe Técnico Formal de QA — Evidencia SENA GA9-38010-AA1-EV01
Autor único del entregable: Miguel Ángel Murcia Yagüe (Ficha 3171050)

Genera de forma sincronizada desde una única fuente documental:
  1. GA9-38010-AA1-MiguelAngelMurciaYague.md   (Fuente Markdown estructurada)
  2. GA9-38010-AA1-MiguelAngelMurciaYague.html (Fuente HTML lista para impresión APA 7)
  3. GA9-38010-AA1-MiguelAngelMurciaYague.docx (Documento Word APA 7 con figuras PNG incrustadas)
"""

from __future__ import annotations

import datetime
import html
import os
import struct
import zipfile
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from typing import List, Optional, Sequence, Tuple


ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
IMG_REL_DIR = "docs_qa/assets/img"
BASE_NAME = "GA9-38010-AA1-MiguelAngelMurciaYague"


# ==============================================================================
# MODELO DOCUMENTAL UNIFICADO (MD + HTML + DOCX APA 7)
# ==============================================================================

@dataclass
class Run:
    text: str
    bold: bool = False
    italic: bool = False
    code: bool = False
    size_pt: float = 12.0
    color_hex: Optional[str] = None


@dataclass
class Para:
    runs: List[Run]
    kind: str = "body"  # "cover_title", "cover_line", "h1", "h2", "h3", "body", "bullet", "ref", "callout"
    page_break_before: bool = False


@dataclass
class CodeBlock:
    title: str
    code: str


@dataclass
class Figure:
    number: int
    title: str
    rel_path: str  # Ej: "docs_qa/assets/img/fig01_flujo_qa_evaluacion_cruzada.png"
    note: str
    is_mockup: bool = False


@dataclass
class Table:
    number: int
    title: str
    headers: List[str]
    col_widths_cm: List[float]
    rows: List[List[List[Run]]]
    note: str


@dataclass
class PageBreak:
    pass


Block = Para | CodeBlock | Figure | Table | PageBreak


def R(text: str, bold: bool = False, italic: bool = False, code: bool = False) -> Run:
    return Run(text=text, bold=bold, italic=italic, code=code)


def B(text: str) -> Run:
    return Run(text=text, bold=True)


def I(text: str) -> Run:
    return Run(text=text, italic=True)


def BI(text: str) -> Run:
    return Run(text=text, bold=True, italic=True)


def C(text: str) -> Run:
    return Run(text=text, code=True)


def P(*items: Run | str, kind: str = "body", page_break_before: bool = False) -> Para:
    runs = [R(x) if isinstance(x, str) else x for x in items]
    return Para(runs=runs, kind=kind, page_break_before=page_break_before)


def Cell(*items: Run | str) -> List[Run]:
    return [R(x) if isinstance(x, str) else x for x in items]


# ==============================================================================
# REDACCIÓN TÉCNICA COMPLETA DEL INFORME FORMAL (8 SECCIONES + PORTADA + ANEXO)
# ==============================================================================

def build_document_blocks() -> List[Block]:
    b: List[Block] = []

    # --------------------------------------------------------------------------
    # PORTADA INSTITUCIONAL SENA (NORMA APA 7.ª EDICIÓN — AUTORÍA INDIVIDUAL)
    # --------------------------------------------------------------------------
    b.append(
        P(
            B("Informe Técnico de Aseguramiento de Calidad y Diseño del Plan de Pruebas Funcionales del Videojuego: Evaluación del Prototipo "),
            BI("Sin Angustias"),
            kind="cover_title",
        )
    )
    b.append(P("Miguel Ángel Murcia Yagüe", kind="cover_line"))
    b.append(P("Aprendiz Evaluador QA", kind="cover_line"))
    b.append(
        P(
            "Programa: Tecnólogo en Desarrollo de Videojuegos y Entornos Interactivos",
            kind="cover_line",
        )
    )
    b.append(P("Servicio Nacional de Aprendizaje (SENA) – Centro de Formación", kind="cover_line"))
    b.append(P("Ficha de Caracterización: 3171050", kind="cover_line"))
    b.append(
        P(
            "Guía de Aprendizaje 9 – Evidencia: GA9-38010-AA1-EV01 («Informe. Diseño del plan de pruebas de la funcionalidad del videojuego»)",
            kind="cover_line",
        )
    )
    b.append(P("Instructor Técnico: Eddier Yair Liberato Cuenca", kind="cover_line"))
    b.append(P("Correo Institucional de Entrega: eliberato@sena.edu.co", kind="cover_line"))
    b.append(P("3 de diciembre de 2026", kind="cover_line"))

    b.append(PageBreak())

    # Título completo repetido al inicio de la página 2 (Norma APA 7.ª edición)
    b.append(
        P(
            B("Informe Técnico de Aseguramiento de Calidad y Diseño del Plan de Pruebas Funcionales del Videojuego: Evaluación del Prototipo "),
            BI("Sin Angustias"),
            kind="h1",
        )
    )

    # --------------------------------------------------------------------------
    # 1. INTRODUCCIÓN
    # --------------------------------------------------------------------------
    b.append(P(B("1. Introducción"), kind="h1"))

    b.append(
        P(
            "En la ingeniería de videojuegos y entornos interactivos tridimensionales en tiempo real, el proceso de aseguramiento de la calidad (",
            I("Quality Assurance"),
            " o QA) y ejecución sistemática de pruebas de software (",
            I("software testing"),
            ") constituye un pilar técnico indispensable para certificar que la arquitectura programada cumpla simultáneamente con sus requisitos funcionales de diseño y con las restricciones deterministas de hardware. A diferencia del software administrativo convencional, un motor interactivo ejecuta un ciclo continuo por fotograma (",
            I("Game Loop"),
            ") en el que convergen lectura de periféricos de entrada, actualización lógica de componentes, detección discreta y continua de colisiones, planificación de rutas de agentes autónomos, mezcla espacial de audio y envío de comandos de dibujo (",
            I("Draw Calls"),
            ") a la unidad de procesamiento gráfico (GPU). Para preservar una experiencia fluida libre de microcortes (",
            I("stuttering"),
            "), la totalidad de estas operaciones debe resolverse dentro de una ventana estricta de 16,67 ms por cuadro (equivalente a 60 cuadros por segundo) o, como umbral mínimo admisible, de 33,33 ms por cuadro (30 cuadros por segundo)."
        )
    )

    b.append(
        P(
            "El presente informe técnico formal desarrolla la evidencia ",
            B("GA9-38010-AA1-EV01"),
            " («Informe. Diseño del plan de pruebas de la funcionalidad del videojuego»), correspondiente a la Guía de Aprendizaje 9 del programa ",
            I("Tecnólogo en Desarrollo de Videojuegos y Entornos Interactivos"),
            " (Ficha 3171050) del Servicio Nacional de Aprendizaje (SENA). El documento es elaborado y suscrito de manera individual por el aprendiz evaluador ",
            B("Miguel Ángel Murcia Yagüe"),
            ", aplicando un enfoque riguroso de auditoría técnica sobre el prototipo funcional ",
            I("Sin Angustias"),
            " en Unity 2022.3.62f3 LTS. La metodología articula inspección estática de caja blanca sobre los scripts reales en C# del repositorio con el diseño de pruebas dinámicas de caja negra (",
            I("Happy Path"),
            ", casos de frontera y escenarios de estrés) e instrumentación diagnóstica mediante ",
            I("Unity Profiler"),
            " y la Consola del editor."
        )
    )

    b.append(
        P(
            "Los objetivos específicos de este informe técnico son: (a) caracterizar la arquitectura modular, el flujo de escenas y los cinco subsistemas funcionales del prototipo evaluado; (b) definir un sistema verificable de métricas de ",
            I("testing"),
            " de calidad, proceso y rendimiento sustentado teóricamente en el modelo de Federico Toledo (s.f.); (c) estructurar el diagnóstico técnico de consumo en las seis categorías exigidas (",
            I("Imágenes y Texturas"),
            ", ",
            I("Audios"),
            ", ",
            I("Animaciones"),
            ", ",
            I("Mallas/Mesh"),
            ", ",
            I("Scripts"),
            " y ",
            I("Físicos"),
            ") manteniendo trazabilidad transparente entre parámetros auditados en código y mediciones en tiempo de ejecución; y (d) documentar los hallazgos mediante fichas técnicas de ",
            I("Bug Report"),
            ", proponiendo soluciones concretas de ingeniería de software en C# y optimización en Universal Render Pipeline (URP). En la Figura 1 se ilustra el flujo metodológico aplicado durante la evaluación."
        )
    )

    b.append(
        Figure(
            number=1,
            title="Flujo Metodológico de Aseguramiento de Calidad (QA) y Evaluación Técnica del Prototipo",
            rel_path=f"{IMG_REL_DIR}/fig01_flujo_qa_evaluacion_cruzada.png",
            note="Elaboración propia de Miguel Ángel Murcia Yagüe (2026). Representa las cuatro etapas secuenciales del protocolo de auditoría funcional, perfilamiento instrumental y generación del informe técnico bajo el eje transversal de métricas de Toledo (s.f.).",
        )
    )

    # --------------------------------------------------------------------------
    # 2. DESCRIPCIÓN DEL PROTOTIPO EVALUADO
    # --------------------------------------------------------------------------
    b.append(P(B("2. Descripción del Prototipo Evaluado"), kind="h1"))

    b.append(
        P(
            "El artefacto de software auditado corresponde al prototipo tridimensional en primera persona denominado ",
            BI("Sin Angustias"),
            " (identificado internamente en ",
            C("ProjectSettings.asset"),
            " con ",
            C("productName: Sin Angustias"),
            " bajo la organización ",
            C("DinamicCompany"),
            "). En el marco del ejercicio académico de verificación técnica (evaluación sobre repositorio base del proyecto formativo; ",
            I("[Nota de trazabilidad: en caso de asignarse un ejecutable adicional de evaluación cruzada externa, los instrumentos, tablas y espacios de captura de este informe están parametrizados para registrar sus lecturas directas]"),
            "), el aprendiz ",
            B("Miguel Ángel Murcia Yagüe"),
            " actúa en calidad de ",
            B("Ingeniero / Aprendiz Evaluador de QA"),
            "."
        )
    )

    b.append(
        P(
            "A nivel narrativo y de diseño de niveles, ",
            I("Sin Angustias"),
            " plantea una experiencia de exploración arqueológica, misterio y supervivencia inspirada en los vestigios monolíticos de San Agustín (Huila) y en la dualidad cosmogónica del Sol y la Luna. El bucle jugable se distribuye a través de tres escenas registradas en ",
            C("EditorBuildSettings.asset"),
            ": (0) ",
            C("Assets/_Scenes/MainMenú.unity"),
            ", que gestiona la interfaz inicial, la configuración persistente de audio maestro y el inicio de sesión de juego; (1) ",
            C("Assets/_Scenes/Lvl 1.unity"),
            ", un entorno exterior de bosque andino con niebla lineal donde tras una cinemática panorámica (",
            C("IntroCutsceneController.cs"),
            ") el jugador dialoga con el guía explorador Remy (",
            C("NPCDialogueInteraction.cs"),
            "), asciende una estructura piramidal y activa una reliquia trampa (",
            C("PyramidTrapRelic.cs"),
            ") que deshabilita el colisionador de soporte, disparando la cinemática de caída vertical (",
            C("PitFallCutsceneController.cs"),
            "); y (2) ",
            C("Assets/_Scenes/Lvl 2.unity"),
            ", un complejo subterráneo de catacumbas oscuras donde el jugador utiliza su linterna (tecla ",
            B("F"),
            "), consulta inscripciones y recolecta tres reliquias ancestrales (",
            C("RelicType.Sol"),
            ", ",
            C("RelicType.Luna"),
            " y ",
            C("RelicType.Mezcla"),
            ") para restaurar el altar central (",
            C("AltarInteraction.cs"),
            "), deslizar la compuerta de roca (",
            C("DoorSlideController.cs"),
            ") y alcanzar el volumen de escape (",
            C("LevelTransitionTrigger.cs"),
            ") mientras evade a las momias guardianas (",
            C("EnemyIA.cs"),
            ")."
        )
    )

    b.append(P(B("Especificaciones del Motor y Arquitectura Observada"), kind="h2"))

    b.append(
        P(
            "La inspección directa de ",
            C("Packages/manifest.json"),
            " y ",
            C("ProjectSettings/"),
            " confirma que el proyecto opera sobre ",
            B("Unity 2022.3.62f3 LTS"),
            " empleando ",
            I("Universal Render Pipeline"),
            " (",
            C("com.unity.render-pipelines.universal"),
            " v14.0.12) y ",
            I("Shader Graph"),
            " v14.0.12. El manejo de entradas combina ",
            I("Unity Input System"),
            " v1.14.2 (archivo ",
            C("Assets/PlayerControllerInput.inputactions"),
            " con el mapa ",
            C("Player"),
            " y las acciones ",
            C("move"),
            ", ",
            C("sprint"),
            ", ",
            C("camera"),
            " y ",
            C("light"),
            " notificadas vía ",
            I("Send Messages"),
            ") con el gestor clásico de entrada habilitado en modo dual (",
            C("activeInputHandler: 2 [Both]"),
            "). El sistema de cámaras se apoya en ",
            I("Cinemachine"),
            " v2.10.3, la tipografía de interfaz en ",
            I("TextMeshPro"),
            " v3.0.7 y la navegación autónoma en ",
            I("AI Navigation"),
            " v1.1.7 (",
            C("NavMeshSurface"),
            " y ",
            C("NavMeshAgent"),
            "). La base de código se compone de 19 scripts de tiempo de ejecución en ",
            C("Assets/_Scripts/"),
            " y 12 herramientas de automatización en ",
            C("Assets/Editor/"),
            ". La Figura 2 esquematiza la arquitectura integral observada y la Tabla 1 detalla el alcance técnico de los cinco subsistemas evaluados."
        )
    )

    b.append(
        Figure(
            number=2,
            title="Arquitectura Modular de Escenas, Coordinación de Estado y Subsistemas del Prototipo Sin Angustias",
            rel_path=f"{IMG_REL_DIR}/fig02_arquitectura_subsistemas_unity.png",
            note="Elaboración propia de Miguel Ángel Murcia Yagüe a partir de la lectura íntegra de los archivos de escena, configuración de paquetes y scripts C# del repositorio.",
        )
    )

    b.append(
        Table(
            number=1,
            title="Caracterización Técnica de los Cinco Subsistemas Funcionales Evaluados en el Prototipo",
            headers=[
                "Subsistema Evaluado",
                "Scripts C# y Componentes Clave",
                "Arquitectura y Comportamiento Observado en Código",
            ],
            col_widths_cm=[3.60, 4.90, 8.01],
            rows=[
                [
                    Cell(B("1. Mecánicas de movimiento")),
                    Cell(C("PlayerController.cs"), ", ", C("PlayerStamina.cs"), ", ", C("CameraController.cs"), ", ", C("Rigidbody"), ", ", C("CinemachineVirtualCamera")),
                    Cell("Locomoción 1.ª persona WASD normalizada (3,5 m/s caminata; 7,0 m/s sprint). Modelo de resistencia desacoplado por evento ", C("Action<float, bool>"), " con agotamiento y cooldown (2,5 s). Cámara ", C("CinemachinePOV"), " con límites verticales (-60° a 65°) y FOV dinámico (70° a 75°)."),
                ],
                [
                    Cell(B("2. Físicas y colisiones")),
                    Cell(C("Objects.cs"), ", ", C("PyramidTrapRelic.cs"), ", ", C("DoorSlideController.cs"), ", ", C("LevelTransitionTrigger.cs"), ", ", C("Collider")),
                    Cell("Interacciones por ", C("OnCollisionEnter"), " (etiquetas ", C("SafeZone"), ", ", C("Enemy"), ", ", C("End"), ", ", C("Floor"), " con rebote ", C("ForceMode.Impulse"), ") y ", C("OnTriggerEnter"), " (trampa piramidal, reliquias, altar y escape). Mezcla de primitivas y ", C("MeshCollider"), "."),
                ],
                [
                    Cell(B("3. Interfaz de usuario (UI)")),
                    Cell(C("StaminaBarUI.cs"), ", ", C("RelicInventoryUI.cs"), ", ", C("AltarInteraction.cs"), ", ", C("NPCDialogueInteraction.cs"), ", ", C("InteraccionHistoria.cs")),
                    Cell("HUD sobre ", C("Canvas"), " y ", C("TextMeshProUGUI"), ": barra de estamina con interpolación cromática y ", C("CanvasGroup"), ", inventario visual de 3 reliquias, diálogo secuencial con Remy (tecla E), lectura de historia y menús de pausa/opciones."),
                ],
                [
                    Cell(B("4. Audio")),
                    Cell(C("PlayerController.cs"), " (2x ", C("AudioSource"), "), ", C("SuspenseAudioController.cs"), ", ", C("DoorSlideController.cs"), ", ", C("AudioListener")),
                    Cell("Volumen maestro persistente en ", C("PlayerPrefs"), " (", C("\"MasterVolume\""), "). Pasos en bucle con cambio de ", C("pitch"), " (1,0 / 1,35), SFX de linterna, recolección y cadena 3D (", C("spatialBlend = 1.0"), "). Pulso de suspenso en ", C("Lvl 2"), " vía patrón Singleton (cooldown 28 s)."),
                ],
                [
                    Cell(B("5. Scripts y lógica / IA")),
                    Cell(C("GameManager.cs"), ", ", C("EnemyIA.cs"), ", ", C("RelicItem.cs"), ", ", C("IntroCutsceneController.cs"), ", ", C("PitFallCutsceneController.cs")),
                    Cell("Coordinador global de puntaje (", C("objectScore"), "), spawn aleatorio Fisher-Yates (", C("InstansObjects"), ") y cinemáticas por prioridad de ", C("VirtualCamera"), ". IA con ", C("NavMeshAgent"), ", visión por ", C("Physics.Raycast"), " (+1,5 m) y escalada agresiva en ", C("objectScore == 3"), "."),
                ],
            ],
            note="Elaboración propia. Todos los nombres de clases, métodos, propiedades y etiquetas corresponden exactamente al código fuente inspeccionado en Assets/_Scripts/.",
        )
    )

    # --------------------------------------------------------------------------
    # 3. SELECCIÓN DE MÉTRICAS DE TESTING
    # --------------------------------------------------------------------------
    b.append(P(B("3. Selección de Métricas de Testing"), kind="h1"))

    b.append(
        P(
            "Un plan profesional de aseguramiento de calidad requiere indicadores cuantitativos verificables que permitan evaluar tanto la madurez del producto como la efectividad del proceso de prueba. Para ello, la presente auditoría adopta el marco conceptual expuesto por Federico Toledo (s.f.) sobre métricas de ",
            I("testing"),
            " de software. Según Toledo (s.f.), las métricas en pruebas deben seleccionarse con un propósito analítico claro —evitando indicadores vanidosos— para responder preguntas concretas sobre el estado de calidad del sistema, el alcance real cubierto por las pruebas ejecutadas y el comportamiento operacional bajo carga, facilitando la toma de decisiones informadas antes de liberar un entregable."
        )
    )

    b.append(P(B("Definición Operacional y Formulación Matemática por Categoría"), kind="h2"))

    b.append(P(BI("a. Métricas de Calidad del Producto"), kind="h3"))
    b.append(
        P(
            "Evalúan la solidez interna del código C# y la estabilidad funcional percibida durante las sesiones de prueba. Se definen tres indicadores centrales: (1) ",
            B("Densidad de Defectos (DD)"),
            ", calculada mediante la expresión ",
            I("DD = N.º total de defectos confirmados / N.º total de scripts o módulos evaluados"),
            " (sobre una base de 19 scripts de juego en ",
            C("Assets/_Scripts/"),
            "), fijando como meta de calidad un valor inferior o igual a 0,25 defectos graves por script; (2) ",
            B("Severidad de Fallos"),
            ", escala ordinal de cuatro niveles que clasifica cada hallazgo en ",
            I("Crítica"),
            " (cierre inesperado, bloqueo total de progresión o congelamiento de IA principal), ",
            I("Alta"),
            " (fallo funcional importante en controles/pausa o caída severa bajo 30 FPS), ",
            I("Media"),
            " (degradación moderada de rendimiento o inconsistencia visual/UI con alternativa funcional) y ",
            I("Baja"),
            " (código muerto, advertencias menores o estilo); y (3) ",
            B("Tasa de Resolución de Defectos (TR)"),
            ", expresada como ",
            I("TR = (Defectos corregidos y reverificados / Defectos totales reportados) × 100 %"),
            ", con criterio de salida del 100 % para severidad Crítica y >= 85 % para severidad Alta."
        )
    )

    b.append(P(BI("b. Métricas de Proceso de Testing"), kind="h3"))
    b.append(
        P(
            "Miden la exhaustividad y rigor metodológico de la evaluación ejecutada: (1) ",
            B("Cobertura de Pruebas Funcionales (CP)"),
            ", definida por la fórmula ",
            I("CP = (Subsistemas y escenas verificados con casos de prueba / Total de subsistemas y escenas del MVP) × 100 %"),
            ", exigiendo el 100 % sobre los 5 subsistemas nucleares y las 3 escenas compiladas; y (2) ",
            B("Índice de Ejecución de Escenarios (IE)"),
            ", dado por ",
            I("IE = (Escenarios ejecutados [Happy Path + Frontera + Estrés] / Escenarios diseñados en el plan) × 100 %"),
            ", abarcando el recorrido completo de victoria, captura por momia, conmutación reiterada de pausa/opciones, límites de estamina y persecución simultánea."
        )
    )

    b.append(P(BI("c. Métricas de Rendimiento Computacional"), kind="h3"))
    b.append(
        P(
            "Cuantifican la eficiencia en tiempo real del motor Unity mediante instrumentación directa en ",
            I("Unity Profiler"),
            ": (1) ",
            B("Tasa de Cuadros por Segundo (FPS)"),
            ", relacionada inversamente con el tiempo de cuadro según ",
            I("FPS = 1000 / Tiempo de Fotograma (ms)"),
            ", estableciendo una banda aceptable de 30 a 60 FPS; (2) ",
            B("Tiempo de Fotograma de CPU (CPU Frame Time, ms) y Consumo de Memoria del Sistema (RAM / VRAM, MB)"),
            ", donde el hilo principal (",
            C("PlayerLoop"),
            ") no debe exceder 16,67 ms (meta 60 FPS) ni superar jamás 33,33 ms en picos de estrés, manteniendo estable la huella de ",
            I("Total Reserved Memory"),
            " sin fugas progresivas (",
            I("memory leaks"),
            "); y (3) ",
            B("Asignación Dinámica en el Recolector de Basura (GC Alloc, B/frame)"),
            ", cuyo umbral óptimo en métodos recurrentes (",
            C("Update"),
            ", ",
            C("FixedUpdate"),
            ", ",
            C("LateUpdate"),
            " y corrutinas cíclicas) es estrictamente ",
            B("0 Bytes por fotograma"),
            " para evitar pausas abruptas de ",
            C("GarbageCollector.Collect"),
            ". La Tabla 2 consolida la matriz métrica del plan."
        )
    )

    b.append(
        Table(
            number=2,
            title="Matriz de Métricas de Testing Definidas para la Evaluación Técnica del Prototipo",
            headers=[
                "Dimensión",
                "Métrica Seleccionada",
                "Expresión Matemática / Unidad",
                "Criterio Objetivo de Aceptación",
                "Estado Actual Registrado",
            ],
            col_widths_cm=[2.30, 3.30, 4.11, 3.60, 3.20],
            rows=[
                [
                    Cell(B("Calidad")),
                    Cell("Densidad de defectos (DD)"),
                    Cell("DD = Defectos / 19 scripts evaluados"),
                    Cell("<= 0,25 defectos graves/script (0 Críticos en entrega final)"),
                    Cell("4 hallazgos estructurados en auditoría estática (DD = 0,21)"),
                ],
                [
                    Cell(B("Calidad")),
                    Cell("Severidad de fallos"),
                    Cell("Escala: Crítica, Alta, Media, Baja"),
                    Cell("0 Críticos; remediación prioritaria de Altos"),
                    Cell("1 Crítico (IA), 2 Altos (Pausa / Física-Escena), 1 Medio (URP/GC)"),
                ],
                [
                    Cell(B("Calidad")),
                    Cell("Tasa de resolución (TR)"),
                    Cell("TR = (Resueltos / Reportados) x 100 %"),
                    Cell("100 % Críticos y >= 85 % Altos tras refactorización"),
                    Cell("0 % aplicado (fase diagnóstica inicial; parches listos en Sec. 6)"),
                ],
                [
                    Cell(B("Proceso")),
                    Cell("Cobertura funcional (CP)"),
                    Cell("CP = (Subsistemas auditados / 5) x 100 %"),
                    Cell("100 % de los 5 subsistemas y 3 escenas"),
                    Cell("100 % cubierto en inspección arquitectónica de código"),
                ],
                [
                    Cell(B("Proceso")),
                    Cell("Escenarios evaluados (IE)"),
                    Cell("IE = (Casos probados / Diseñados) x 100 %"),
                    Cell("100 % (Happy Path, Frontera y Estrés Lvl 2)"),
                    Cell("[PENDIENTE DE MEDICIÓN EN PROFILER / CAPTURA REAL]"),
                ],
                [
                    Cell(B("Rendimiento")),
                    Cell("Cuadros por segundo (FPS)"),
                    Cell("FPS = 1000 / Frame Time (ms)"),
                    Cell("30 FPS mínimo admisible; 60 FPS óptimo"),
                    Cell("[PENDIENTE DE MEDICIÓN EN PROFILER / CAPTURA REAL]"),
                ],
                [
                    Cell(B("Rendimiento")),
                    Cell("CPU Frame Time y Memoria"),
                    Cell("Milisegundos (ms) / Megabytes (MB)"),
                    Cell("<= 16,67 ms (meta) | < 33,33 ms (límite)"),
                    Cell("[PENDIENTE DE MEDICIÓN EN PROFILER / CAPTURA REAL]"),
                ],
                [
                    Cell(B("Rendimiento")),
                    Cell("Memoria dinámica (GC Alloc)"),
                    Cell("Bytes asignados en Managed Heap / frame"),
                    Cell("0 B/frame en bucle principal de juego"),
                    Cell("Asignación recurrente detectada en código (IntermitentL / Find)"),
                ],
            ],
            note="Fundamentado en la clasificación de métricas de testing de Toledo (s.f.). Los valores en vivo de ejecución quedan honestamente señalados para registro instrumental directo en Unity Profiler.",
        )
    )

    # --------------------------------------------------------------------------
    # 4. ANÁLISIS DE RENDIMIENTO CON UNITY PROFILER Y CLASIFICACIÓN DE CONSUMO
    # --------------------------------------------------------------------------
    b.append(P(B("4. Análisis de Rendimiento con Unity Profiler y Clasificación de Consumo"), kind="h1"))

    b.append(
        P(
            "El análisis de rendimiento articula la auditoría técnica de activos, materiales, configuraciones de escena y complejidad algorítmica del repositorio con el protocolo de captura en ",
            B("Unity Profiler"),
            " (",
            C("Window > Analysis > Profiler"),
            "). Respetando el principio de rigor e integridad científica del informe, no se inventan lecturas numéricas ficticias de hardware: los parámetros estáticos verificables se extraen directamente del proyecto, mientras que las casillas de telemetría empírica en vivo quedan explícitamente marcadas como ",
            C("[PENDIENTE DE MEDICIÓN EN PROFILER / CAPTURA REAL]"),
            " para su diligenciamiento o contraste al ejecutar Play Mode en ",
            C("Lvl 1.unity"),
            " y ",
            C("Lvl 2.unity"),
            ". A continuación se expone la evaluación técnica en las seis categorías obligatorias."
        )
    )

    b.append(P(B("4.1. Imágenes y Texturas"), kind="h2"))
    b.append(
        P(
            "El repositorio integra múltiples paquetes de activos tridimensionales de terceros (",
            C("Assets/Hodaart/StylizedCharacterCollection1"),
            ", ",
            C("Assets/Fantasy Forest Environment Free Sample"),
            ", ",
            C("Assets/Medieval props"),
            ", ",
            C("Assets/Mine"),
            " y ",
            C("Assets/Korea_TreasureProps"),
            ") cuyas hojas de textura PBR (",
            I("Albedo/BaseMap"),
            " y ",
            I("NormalMap"),
            ") alcanzan resoluciones nativas de ",
            B("2048 × 2048 píxeles"),
            ". Gracias a las herramientas ",
            C("SetupURPMigration.cs"),
            " y ",
            C("MigrateMedievalPropsMaterials.cs"),
            ", los materiales fueron migrados del shader ",
            I("Standard"),
            " al shader compatible con SRP Batcher ",
            C("Universal Render Pipeline/Lit"),
            " (y ",
            C("Shader Graphs/Viento"),
            " con ",
            I("Alpha Clipping"),
            " ",
            C("_Cutoff = 0.4"),
            " para el follaje del bosque). Sin embargo, los elementos bidimensionales de interfaz gráfica (paneles de diálogo, aviso de interacción, barra de estamina e inventario de reliquias) operan como imágenes independientes sin consolidación en un ",
            C("Sprite Atlas"),
            ", y varios mapas 2K empleados en objetos secundarios dentro de la penumbra de las catacumbas conservan resoluciones superiores a las perceptualmente necesarias en VRAM. Lectura en vivo de ",
            I("Texture Memory"),
            ": ",
            C("[PENDIENTE DE MEDICIÓN EN PROFILER / CAPTURA REAL]"),
            "."
        )
    )

    b.append(P(B("4.2. Audios"), kind="h2"))
    b.append(
        P(
            "La inspección de ",
            C("Assets/_Music/"),
            " y del automatizador ",
            C("SetupAudioSystem.cs"),
            " revela siete pistas principales en formato ",
            C(".mp3"),
            ": música/ambiente continuo (",
            C("ambiente_level1.mp3"),
            " con ",
            C("loop = true"),
            ", ",
            C("spatialBlend = 0f"),
            "), pulsos de tensión (",
            C("Ambiente_suspenso.mp3"),
            " administrado por ",
            C("SuspenseAudioController.cs"),
            " con ",
            C("minCooldown = 28f"),
            " e intervalos aleatorios de 30 a 45 s), pasos diferenciados por superficie (",
            C("Pasos en pasto (Nivel 1).mp3"),
            " y ",
            C("Pasos en cueva (Nivel 2).mp3"),
            "), conmutación de linterna (",
            C("Linterna_.mp3"),
            "), sonido de recolección y arrastre posicional 3D de puerta (",
            C("Cadena_arrastrandose.mp3"),
            " con ",
            C("spatialBlend = 1.0f"),
            ", ",
            C("maxDistance = 35f"),
            "). El diseño arquitectónico de audio es limpio y eficiente en uso de voces simultáneas; la principal recomendación preventiva consiste en verificar en el importador que los clips ambientales extensos empleen ",
            C("Load Type = Streaming"),
            " (Vorbis) para no descomprimir tramas largas en memoria RAM al iniciar la escena, reservando ",
            C("Decompress On Load"),
            " (ADPCM) para los efectos inmediatos de pasos y linterna."
        )
    )

    b.append(P(B("4.3. Animaciones"), kind="h2"))
    b.append(
        P(
            "El personaje principal (compuesto de cinco mallas estilizadas de bajo poligonaje: entre 4.326 y 7.754 vértices por variante según documentación técnica del paquete) y el prefab ",
            C("Enemy.prefab"),
            " utilizan ",
            C("Animator"),
            " con máquinas de estados. En ",
            C("PlayerController.Animations()"),
            " se suaviza el parámetro flotante ",
            C("\"Velocidad\""),
            " mediante ",
            C("Mathf.MoveTowards"),
            " y se actualizan ",
            C("\"Light\""),
            " y ",
            C("\"Dead\""),
            ", mientras que ",
            C("CameraController.LateUpdate()"),
            " rota proceduralmente el hueso ",
            C("RightArm"),
            " en proporción ",
            C("pitch * 0.6f"),
            " después de la evaluación del ",
            C("Animator"),
            ". En ",
            C("EnemyIA.cs"),
            " se conmutan los parámetros ",
            C("\"Runing\""),
            ", ",
            C("\"Up\""),
            ", ",
            C("\"Walk\""),
            " y ",
            C("\"Dead\""),
            ". Aunque la carga esqueletal es baja, ambos scripts invocan ",
            C("anim.SetFloat"),
            " y ",
            C("anim.SetBool"),
            " pasando cadenas literales de texto en cada fotograma en lugar de identificadores enteros precalculados con ",
            C("Animator.StringToHash"),
            "."
        )
    )

    b.append(P(B("4.4. Mallas (Mesh) e Iluminación URP"), kind="h2"))
    b.append(
        P(
            "En ",
            C("Lvl 1.unity"),
            ", la carga geométrica proviene del componente ",
            C("Terrain"),
            " (con material ",
            C("TerrainLit.mat"),
            "), instancias masivas de árboles con recorte alfa de doble cara y la estructura piramidal, amortiguados visual y computacionalmente por niebla lineal (",
            C("30 m – 160 m"),
            ") y una única luz direccional con sombras suaves (",
            C("shadowStrength = 0.72"),
            "). En ",
            C("Lvl 2.unity"),
            ", las catacumbas emplean niebla exponencial cuadrada (",
            C("fogDensity = 0.022"),
            ") e iluminación ambiental ",
            C("Trilight"),
            " tenue. El script de saneamiento ",
            C("SetupLightingFix.cs"),
            " desactivó sombras costosas en todas las ",
            C("Point Lights"),
            " (",
            C("LightShadows.None"),
            ") y deshabilitó ",
            I("Baked GI"),
            " huérfano; no obstante, la coexistencia de luces puntuales en tiempo real sobre las tres reliquias (",
            C("GlowLight"),
            "), los tres pedestales (",
            C("PedestalGlow"),
            "), la luz de cercanía de cámara y el ",
            C("Spot Light"),
            " de la linterna obliga al renderizador ",
            I("Forward"),
            " de URP a evaluar múltiples fuentes dinámicas por malla. Conteo real de ",
            I("Batches / SetPass Calls / Triángulos"),
            " en vista de cámara: ",
            C("[PENDIENTE DE MEDICIÓN EN PROFILER / CAPTURA REAL]"),
            "."
        )
    )

    b.append(P(B("4.5. Scripts (Lógica C# y Uso de CPU)"), kind="h2"))
    b.append(
        P(
            "Esta categoría concentra la criticidad más alta del diagnóstico. Primero, en ",
            C("EnemyIA.cs"),
            " se ejecutan en cada ",
            C("Update()"),
            " dos llamadas redundantes a ",
            C("Vector3.Distance"),
            ", un lanzamiento continuo de ",
            C("Physics.Raycast"),
            " sin ",
            C("LayerMask"),
            " (cuyo alcance sube de 10 m a 40 m cuando ",
            C("objectScore == 3"),
            ") y una actualización incondicional de ",
            C("agente.SetDestination(jugador.position)"),
            ". Segundo, existe un defecto funcional bloqueante en ",
            C("EnemyIA.cs"),
            " (líneas 93–97 y 204–208): al activarse ",
            C("walkUp = true"),
            " (a los 30 s de partida o al reunir las 3 reliquias), el código fija ",
            C("agente.isStopped = true"),
            " y ",
            C("agente.ResetPath()"),
            ", pero al concluir ",
            C("StateStop()"),
            " tras 7,5 s nunca restablece ",
            C("agente.isStopped = false"),
            ", paralizando permanentemente a la momia. Tercero, ",
            C("StaminaBarUI.cs"),
            " invoca ",
            C("UpdateVisuals()"),
            " tanto por evento como en cada ",
            C("Update()"),
            ", mientras que ",
            C("PlayerStamina.cs"),
            " dispara ",
            C("OnStaminaUpdated?.Invoke"),
            " todos los cuadros incluso sin cambios. Cuarto, ",
            C("IntermitentL.cs"),
            " aloja basura gestionada (",
            C("new WaitForSeconds"),
            ") dentro de un bucle ",
            C("while (true)"),
            ", y varios scripts acoplan referencias críticas mediante ",
            C("GameObject.Find(\"Game Manager\")"),
            " y ",
            C("FindObjectOfType"),
            "."
        )
    )

    b.append(P(B("4.6. Físicos (Motor PhysX y Colisionadores)"), kind="h2"))
    b.append(
        P(
            "En el subsistema físico se identificaron tres aspectos técnicos relevantes: (1) ",
            C("PlayerController.Move()"),
            " asigna directamente ",
            C("rb.velocity = new Vector3(...)"),
            " dentro de ",
            C("Update()"),
            " (frecuencia variable dependiente de FPS) en lugar de ",
            C("FixedUpdate()"),
            " (paso fijo determinista de simulación física); (2) aunque herramientas como ",
            C("SetupFase5.cs"),
            " y ",
            C("SetupPyramidRamp.cs"),
            " sustituyeron acertadamente colisionadores de malla en las reliquias y en la rampa de la pirámide por primitivas (",
            C("SphereCollider"),
            " y ",
            C("BoxCollider"),
            "), los módulos arquitectónicos de cuevas y rocas mantienen ",
            C("MeshCollider"),
            " estáticos contra los cuales impactan los ",
            C("Physics.Raycast"),
            " por fotograma de la IA sin ",
            C("LayerMask"),
            "; y (3) los volúmenes disparadores del altar (",
            C("BoxCollider"),
            " 7 × 3,5 × 7 m), diálogo de Remy (",
            C("SphereCollider"),
            " radio 3,2 m) y escape operan de forma ligera y correcta. Las Figuras 3 y 4 y la Tabla 3 sintetizan el análisis de rendimiento."
        )
    )

    b.append(
        Figure(
            number=3,
            title="Presupuestos de Tiempo de Cuadro, Reducción Teórica de Raycasts en EnemyIA.cs y Matriz de los Seis Subgrupos",
            rel_path=f"{IMG_REL_DIR}/fig03_graficos_metricas_rendimiento.png",
            note="Gráfico técnico generado a partir de los umbrales estándar de tiempo real (16,67 ms / 33,33 ms) y de los valores exactos programados en Assets/_Scripts/EnemyIA.cs. Las lecturas empíricas de FPS/ms en máquina de prueba se mantienen rotuladas como pendientes de captura real.",
            is_mockup=True,
        )
    )

    b.append(
        Figure(
            number=4,
            title="Esquema Guía de Puntos de Control para Captura en Unity Profiler (Escena Lvl 2.unity)",
            rel_path=f"{IMG_REL_DIR}/fig04_mockup_unity_profiler_guia.png",
            note="[ILUSTRACIÓN / GRÁFICO GENERADO — REEMPLAZAR O ACOMPAÑAR CON CAPTURA REAL DE UNITY SI APLICA]. Esquema didáctico diseñado para orientar la toma de evidencia empírica en Window > Analysis > Profiler durante la persecución activa de momias guardianas en Lvl 2.",
            is_mockup=True,
        )
    )

    b.append(
        Table(
            number=3,
            title="Tabla Resumen de Diagnóstico Técnico de Consumo por Subsistema en Unity Profiler",
            headers=[
                "Categoría / Subsistema",
                "Clasificación de Estado",
                "Diagnóstico Técnico Breve",
            ],
            col_widths_cm=[3.80, 3.00, 9.71],
            rows=[
                [
                    Cell(B("1. Imágenes y Texturas")),
                    Cell(B("Advertencia")),
                    Cell("Materiales 3D correctamente migrados a URP/Lit, pero ausencia de Sprite Atlas para la interfaz HUD/pop-ups y texturas 2048x2048 redimensionables en utilería menor."),
                ],
                [
                    Cell(B("2. Audios")),
                    Cell(B("Óptimo")),
                    Cell("Arquitectura limpia con canales separados (pasos, SFX, suspenso con cooldown de 28 s y puerta 3D); se sugiere asegurar Streaming (Vorbis) en clips largos de ambiente."),
                ],
                [
                    Cell(B("3. Animaciones")),
                    Cell(B("Óptimo")),
                    Cell("Mallas estilizadas de bajo poligonaje y transiciones suaves; optimizable sustituyendo cadenas literales en SetFloat/SetBool por hashes enteros (Animator.StringToHash)."),
                ],
                [
                    Cell(B("4. Mallas / Mesh (URP)")),
                    Cell(B("Advertencia")),
                    Cell("Buen uso de niebla, Trilight y desactivación de sombras en Point Lights, pero la acumulación de luces puntuales Realtime + linterna incrementa pases en Forward URP."),
                ],
                [
                    Cell(B("5. Scripts (C#)")),
                    Cell(B("Crítico")),
                    Cell("Raycast y doble distancia cada frame en EnemyIA.cs, parálisis permanente de NavMeshAgent (isStopped), bug de pausa con Escape en GameManager y GC Alloc en corrutinas."),
                ],
                [
                    Cell(B("6. Físicos (PhysX)")),
                    Cell(B("Advertencia")),
                    Cell("Triggers primitivos bien dimensionados, pero manipulación directa de rb.velocity en Update() y evaluación de Raycasts sin LayerMask sobre MeshColliders de cuevas."),
                ],
            ],
            note="Escala de valoración QA: Óptimo (comportamiento eficiente sin impacto negativo), Advertencia (oportunidad clara de optimización preventiva) y Crítico (defecto funcional o cuello de botella prioritario).",
        )
    )

    # --------------------------------------------------------------------------
    # 5. REGISTRO Y ANÁLISIS DE FALLOS Y ERRORES
    # --------------------------------------------------------------------------
    b.append(P(B("5. Registro y Análisis de Fallos y Errores"), kind="h1"))

    b.append(
        P(
            "Como resultado de la inspección exhaustiva línea por línea sobre los scripts de ",
            C("Assets/_Scripts/"),
            " y la revisión de activos del proyecto, se documentan cuatro fichas técnicas formales de hallazgos (",
            I("Bug Reports"),
            ") en las Tablas 4 a 7, seguidas del protocolo y matriz de verificación de incidencias en la Consola de Unity (",
            C("Window > General > Console"),
            ")."
        )
    )

    # FICHA 1
    b.append(P(B("5.1. Ficha Técnica de Hallazgo N.º 01 (IA y Consultas Físicas)"), kind="h2"))
    b.append(
        Table(
            number=4,
            title="Ficha Técnica de Bug Report N.º 01: Consultas Raycast por Fotograma y Parálisis de NavMeshAgent en EnemyIA.cs",
            headers=["Campo Técnico de Auditoría", "Descripción Verificada en el Prototipo"],
            col_widths_cm=[4.80, 11.71],
            rows=[
                [
                    Cell(B("Elemento / Script afectado")),
                    Cell(C("Assets/_Scripts/EnemyIA.cs"), " (métodos ", C("Update()"), " líneas 41–98, ", C("PuedoVerAlJugador()"), " líneas 150–175 y corrutinas ", C("StateAnim()"), " / ", C("StateStop()"), " líneas 195–208)."),
                ],
                [
                    Cell(B("Comportamiento en Profiler / Ejecución")),
                    Cell("Sobrecarga continua en ", C("ScriptRunBehaviourUpdate"), " por invocaciones redundantes de física y navegación en cada frame, sumada a la detención irreversible del enemigo tras 30 s de juego o al recolectar las 3 reliquias (", C("objectScore == 3"), "). Medición en ms: ", C("[PENDIENTE DE MEDICIÓN EN PROFILER / CAPTURA REAL]"), "."),
                ],
                [
                    Cell(B("Clasificación de consumo")),
                    Cell(B("Crítico"), " — Categorías: ", I("Scripts (CPU)"), " y ", I("Físicos (PhysX)"), ". Severidad funcional: Crítica."),
                ],
                [
                    Cell(B("Métricas asociadas")),
                    Cell("CPU Frame Time (ms), FPS en ", C("Lvl 2"), ", Densidad de Defectos y Severidad Funcional."),
                ],
                [
                    Cell(B("Diagnóstico (Síntoma → Causa)")),
                    Cell("Síntoma: alto número de llamadas por segundo en persecución y congelamiento total de la momia tras erguirse. → Causa raíz: (1) ", C("Vector3.Distance"), " se calcula dos veces por frame y ", C("Physics.Raycast"), " se lanza cada fotograma sin ", C("LayerMask"), " hasta 40 m; (2) los bloques de escalada en líneas 73–84 y 86–92 se pisan mutuamente y la línea 86 omite ", C("gameManager != null"), "; (3) cuando ", C("walkUp == true"), " se asigna ", C("agente.isStopped = true"), ", pero ", C("StateStop()"), " solo ejecuta ", C("walkUp = false"), " sin revertir ", C("agente.isStopped = false"), "."),
                ],
                [
                    Cell(B("Recomendación técnica")),
                    Cell("Restaurar ", C("agente.isStopped = false;"), " dentro de ", C("StateStop()"), "; trasladar la detección visual y ", C("SetDestination"), " a una corrutina cada 0,15 s con ", C("WaitForSeconds"), " cacheado; usar ", C("sqrMagnitude"), " y añadir ", C("LayerMask"), " al ", C("Raycast"), "."),
                ],
            ],
            note="Hallazgo confirmado mediante auditoría estática directa del archivo Assets/_Scripts/EnemyIA.cs.",
        )
    )

    # FICHA 2
    b.append(P(B("5.2. Ficha Técnica de Hallazgo N.º 02 (Flujo de Pausa, Acoplamiento y Memoria)"), kind="h2"))
    b.append(
        Table(
            number=5,
            title="Ficha Técnica de Bug Report N.º 02: Anulación de Pausa con Escape, Acoplamiento por Nombre e Instanciación Dinámica",
            headers=["Campo Técnico de Auditoría", "Descripción Verificada en el Prototipo"],
            col_widths_cm=[4.80, 11.71],
            rows=[
                [
                    Cell(B("Elemento / Script afectado")),
                    Cell(C("Assets/_Scripts/GameManager.cs"), " (", C("MenuPause()"), " líneas 98–115, ", C("Update()"), " líneas 62–67, ", C("InstansObjects()"), "), ", C("Objects.cs"), " y ", C("RelicItem.cs"), "."),
                ],
                [
                    Cell(B("Comportamiento en Profiler / Consola")),
                    Cell("Al pulsar ", C("Escape"), " cuando ", C("menuOff == false"), " y ", C("lvl1 == false"), ", el menú de pausa no se muestra. Riesgo directo de ", C("NullReferenceException"), " en Consola si faltan referencias públicas (", C("pause"), ", ", C("options"), ", ", C("end"), ", ", C("lightF"), ") y picos puntuales de ", C("GC Alloc"), " al instanciar/destruir objetos."),
                ],
                [
                    Cell(B("Clasificación de consumo")),
                    Cell(B("Advertencia / Severidad Alta"), " — Categoría: ", I("Scripts y Gestión de Estado / UI"), "."),
                ],
                [
                    Cell(B("Métricas asociadas")),
                    Cell("Severidad de Fallos (Alta), Tasa de Resolución, GC Alloc puntual (KB) y Estabilidad de Consola (0 Errors)."),
                ],
                [
                    Cell(B("Diagnóstico (Síntoma → Causa)")),
                    Cell("Síntoma: la tecla ", C("Escape"), " falla al pausar la partida y el código es vulnerable ante renombrados en la jerarquía. → Causa raíz: (1) en ", C("MenuPause()"), ", dos sentencias ", C("if"), " independientes evalúan ", C("Input.GetKeyDown(KeyCode.Escape)"), " en el mismo fotograma: la primera activa la pausa (", C("Time.timeScale = 0"), ") y la segunda la desactiva inmediatamente (", C("Time.timeScale = 1"), "); (2) ", C("PlayerController"), ", ", C("EnemyIA"), " y ", C("Objects"), " usan ", C("GameObject.Find(\"Game Manager\")"), " sin verificar nulidad; (3) uso de ", C("Instantiate"), " / ", C("Destroy"), " sin ", I("Object Pooling"), "."),
                ],
                [
                    Cell(B("Recomendación técnica")),
                    Cell("Unificar ", C("MenuPause()"), " mediante un estado booleano ", C("isPaused"), " con estructura ", C("if / else if"), " y validaciones ", C("if (pause != null)"), "; implementar ", C("GameManager.Instance"), " o referencias ", C("[SerializeField] private"), "; y aplicar ", I("Object Pooling"), " para coleccionables e instancias repetibles."),
                ],
            ],
            note="Hallazgo verificado en las líneas 62–115 de GameManager.cs, línea 35 de PlayerController.cs y línea 14 de Objects.cs.",
        )
    )

    # FICHA 3
    b.append(P(B("5.3. Ficha Técnica de Hallazgo N.º 03 (GC Alloc en Corrutinas, Luces URP y UI)"), kind="h2"))
    b.append(
        Table(
            number=6,
            title="Ficha Técnica de Bug Report N.º 03: Asignación Continua de Basura en IntermitentL.cs y Lotes de Renderizado URP",
            headers=["Campo Técnico de Auditoría", "Descripción Verificada en el Prototipo"],
            col_widths_cm=[4.80, 11.71],
            rows=[
                [
                    Cell(B("Elemento / Script afectado")),
                    Cell(C("Assets/_Scripts/IntermitentL.cs"), " (", C("CicloParpadeo()"), " líneas 19–30), ", C("StaminaBarUI.cs"), " (", C("Update()"), " líneas 75–82), luces puntuales de ", C("Lvl 2"), " y texturas de ", C("Canvas"), "."),
                ],
                [
                    Cell(B("Comportamiento en Profiler / Ejecución")),
                    Cell("Generación ininterrumpida de asignaciones en ", C("GC Alloc"), " (entre 5 y 20 objetos ", C("WaitForSeconds"), " por segundo por lámpara activa), actualización visual redundante por fotograma en UI de estamina e incremento de ", C("Batches"), " por luces puntuales dinámicas concurrentes."),
                ],
                [
                    Cell(B("Clasificación de consumo")),
                    Cell(B("Advertencia"), " — Categorías: ", I("Scripts (GC Alloc)"), ", ", I("Mallas/Renderizado URP"), " e ", I("Imágenes y Texturas"), "."),
                ],
                [
                    Cell(B("Métricas asociadas")),
                    Cell("GC Alloc (B/frame), Batches / SetPass Calls y VRAM de texturas."),
                ],
                [
                    Cell(B("Diagnóstico (Síntoma → Causa)")),
                    Cell("Síntoma: presión innecesaria sobre el recolector de basura y fragmentación de lotes de dibujado. → Causa raíz: (1) ", C("IntermitentL.cs"), " instancia ", C("new WaitForSeconds(tiempoAleatorio)"), " en cada giro de ", C("while (true)"), "; (2) ", C("StaminaBarUI.Update()"), " recalcula colores y alfa todos los cuadros aunque ya está suscrita al evento ", C("OnStaminaUpdated"), " (y si no halla al jugador ejecuta ", C("FindGameObjectWithTag"), " cada frame); (3) sprites de interfaz no agrupados en ", C("Sprite Atlas"), "."),
                ],
                [
                    Cell(B("Recomendación técnica")),
                    Cell("Sustituir la corrutina de ", C("IntermitentL.cs"), " por un temporizador escalar en ", C("Update()"), " con ", C("Time.deltaTime"), " (0 B GC Alloc); invocar ", C("OnStaminaUpdated"), " únicamente ante deltas reales; empaquetar UI en un ", C("Sprite Atlas"), " sin Mipmaps y emplear ", I("Baked Lightmaps"), " para luces estáticas."),
                ],
            ],
            note="El propio script de soporte SetupLightingFix.cs evidencia que IntermitentL requirió remoción en escenas por impacto lumínico; si se reutiliza, debe refactorizarse sin asignaciones en Heap.",
        )
    )

    # FICHA 4
    b.append(P(B("5.4. Ficha Técnica de Hallazgo N.º 04 (Física en Update, Transición de Escena y Codificación)"), kind="h2"))
    b.append(
        Table(
            number=7,
            title="Ficha Técnica de Bug Report N.º 04: Desincronización de Rigidbody en Update(), Carga de Escena '0' y Serialización",
            headers=["Campo Técnico de Auditoría", "Descripción Verificada en el Prototipo"],
            col_widths_cm=[4.80, 11.71],
            rows=[
                [
                    Cell(B("Elemento / Script afectado")),
                    Cell(C("PlayerController.cs"), " (", C("Move()"), " línea 90 y ", C("OnTriggerEnter()"), " líneas 170–178), ", C("LevelTransitionTrigger.cs"), " (líneas 19–27), ", C("CameraController.cs"), " (", C("WaitsecondsCam()"), ") e ", C("InteraccionHistoria.cs"), "."),
                ],
                [
                    Cell(B("Comportamiento en Profiler / Consola")),
                    Cell("Dependencia del movimiento físico respecto a la tasa de FPS; error en Consola (", C("Scene '0' couldn't be loaded"), ") si se configura ", C("targetSceneName = \"0\""), "; posible ", C("NullReferenceException"), " a los 4 s en ", C("CameraController"), " si ", C("stamina"), " es nulo; y caracteres corruptos (", C("ANSI 0xED/0xF3"), ") en textos por defecto de ", C("InteraccionHistoria.cs"), "."),
                ],
                [
                    Cell(B("Clasificación de consumo")),
                    Cell(B("Advertencia / Severidad Alta"), " — Categorías: ", I("Físicos"), " y ", I("Scripts / Integridad de Activos"), "."),
                ],
                [
                    Cell(B("Métricas asociadas")),
                    Cell("Estabilidad de ", C("PhysicsFixedUpdate"), ", Densidad de Defectos y Trazabilidad de Consola."),
                ],
                [
                    Cell(B("Diagnóstico (Síntoma → Causa)")),
                    Cell("Síntoma: vibración leve de cámara/física a FPS variables y fallos potenciales en bordes de transición. → Causa raíz: (1) ", C("rb.velocity"), " se modifica en ", C("Update()"), " en vez de ", C("FixedUpdate()"), "; (2) ", C("LevelTransitionTrigger"), " compara ", C("targetSceneName == \"0\""), " pero luego invoca ", C("SceneManager.LoadScene(\"0\")"), " por nombre en lugar del índice entero ", C("0"), "; (3) ", C("PlayerController.OnTriggerEnter"), " con etiqueta ", C("End"), " libera el cursor pero olvida llamar a ", C("LoadScene(0)"), "; (4) ", C("InteraccionHistoria.cs"), " está codificado en Windows-1252 en vez de UTF-8 y ", C("Lvl 2.unity"), " está serializada en binario."),
                ],
                [
                    Cell(B("Recomendación técnica")),
                    Cell("Separar lectura de input (", C("Update"), ") y aplicación de ", C("rb.velocity"), " (", C("FixedUpdate"), "); usar ", C("int.TryParse"), " en ", C("LevelTransitionTrigger"), "; proteger ", C("if (stamina != null)"), " en ", C("CameraController"), "; convertir ", C("InteraccionHistoria.cs"), " a UTF-8 y re-guardar ", C("Lvl 2.unity"), " en modo texto (", C("Force Text"), ")."),
                ],
            ],
            note="Verificado directamente sobre los archivos fuente y cabeceras de serialización del repositorio.",
        )
    )

    b.append(P(B("5.5. Auditoría de Incidencias en la Consola de Unity (Logs, Warnings y Errors)"), kind="h2"))
    b.append(
        P(
            "Para completar la trazabilidad de la Sección 5, se auditó el catálogo de mensajes emitidos hacia ",
            C("Window > General > Console"),
            " tanto en código de ejecución como en escenarios límite. La Tabla 8 clasifica las trazas informativas nominales, las advertencias técnicas y los errores potenciales que deben verificarse en vivo durante la captura de la Figura 5."
        )
    )

    b.append(
        Table(
            number=8,
            title="Registro de Trazas e Incidencias Auditadas para la Consola de Unity (Window > General > Console)",
            headers=[
                "Tipo en Consola",
                "Origen (Script : Línea)",
                "Mensaje o Excepción Asociada",
                "Condición de Disparo y Estado",
            ],
            col_widths_cm=[2.60, 4.10, 5.31, 4.50],
            rows=[
                [
                    Cell(B("Log (Info)")),
                    Cell(C("PyramidTrapRelic.cs:45")),
                    Cell(C("[PyramidTrapRelic] Relic collected! Triggering pyramid trap.")),
                    Cell("Nominal al tocar la reliquia trampa en la cima de la pirámide (Lvl 1)."),
                ],
                [
                    Cell(B("Log (Info)")),
                    Cell(C("RelicItem.cs:51"), " / ", C("RelicInventoryUI.cs:66")),
                    Cell(C("[RelicInventoryUI] Reliquia registrada: {type}. Progreso: {total}/3.")),
                    Cell("Nominal al recolectar cada una de las 3 reliquias en catacumbas (Lvl 2)."),
                ],
                [
                    Cell(B("Log (Info)")),
                    Cell(C("AltarInteraction.cs:104"), " / ", C("DoorSlideController.cs:65")),
                    Cell(C("[AltarInteraction] ¡Puerta de salida en Caver (1) desbloqueada!")),
                    Cell("Nominal al entrar al trigger del altar con HasAllRelics == true."),
                ],
                [
                    Cell(B("Warning")),
                    Cell(C("InteraccionHistoria.cs"), " / ", C("Lvl 2.unity")),
                    Cell("Caracteres ANSI no UTF-8 en cadenas serializadas / escena binaria."),
                    Cell("Detectado en auditoría estática; revisar avisos de importación en Consola."),
                ],
                [
                    Cell(B("Error (Riesgo)")),
                    Cell(C("GameManager.cs:105"), " / ", C("CameraController.cs:176")),
                    Cell(C("NullReferenceException: Object reference not set to an instance...")),
                    Cell("Si se pulsa P/Esc en escena sin panel pause o si stamina es null tras 4 s. Verificación en vivo: ", C("[PENDIENTE DE CAPTURA REAL]"), "."),
                ],
            ],
            note="Elaboración propia a partir de todas las instrucciones Debug.Log y puntos de desreferenciación sin guardia en Assets/_Scripts/.",
        )
    )

    b.append(
        Figure(
            number=5,
            title="Esquema Guía para Captura y Verificación de Incidencias en la Consola de Unity",
            rel_path=f"{IMG_REL_DIR}/fig05_mockup_unity_console_guia.png",
            note="[ILUSTRACIÓN / GRÁFICO GENERADO — REEMPLAZAR O ACOMPAÑAR CON CAPTURA REAL DE UNITY SI APLICA]. Guía visual de verificación de contadores de Logs, Warnings y Errors en Window > General > Console durante la ejecución del plan de pruebas.",
            is_mockup=True,
        )
    )

    # --------------------------------------------------------------------------
    # 6. RECOMENDACIONES TÉCNICAS DE OPTIMIZACIÓN
    # --------------------------------------------------------------------------
    b.append(P(B("6. Recomendaciones Técnicas de Optimización"), kind="h1"))

    b.append(
        P(
            "Con el propósito de transformar los hallazgos anteriores en mejoras directamente implementables sobre ",
            I("Sin Angustias"),
            ", se detallan a continuación las soluciones arquitectónicas y de optimización en Unity 2022.3 LTS. La Figura 6 contrasta visualmente la arquitectura actual frente a la arquitectura optimizada propuesta."
        )
    )

    b.append(
        Figure(
            number=6,
            title="Comparación Arquitectónica de Optimización: Estado Actual frente a Object Pooling, Visión Escalonada y Cero GC Alloc",
            rel_path=f"{IMG_REL_DIR}/fig06_diagrama_optimizacion_pooling_raycast.png",
            note="Elaboración propia de Miguel Ángel Murcia Yagüe (2026). Sintetiza el paso desde un esquema con instanciación/destrucción dinámica y consultas por frame hacia patrones de memoria preasignada y física determinista.",
        )
    )

    b.append(P(B("6.1. Implementación de Object Pooling frente a Instanciación y Destrucción Dinámica"), kind="h2"))
    b.append(
        P(
            "En ",
            C("GameManager.InstansObjects()"),
            ", ",
            C("Objects.cs"),
            " y ",
            C("RelicItem.cs"),
            ", el ciclo basado en ",
            C("Instantiate(...)"),
            " y ",
            C("Destroy(gameObject)"),
            " reserva y libera bloques en el ",
            I("Managed Heap"),
            " durante la sesión de juego. Para proyectos escalables o niveles con múltiples elementos recolectables, trampas o enemigos reutilizables, se recomienda implementar un gestor ligero de ",
            B("Object Pooling"),
            " basado en ",
            C("Queue<GameObject>"),
            " que pre-instancie los objetos en ",
            C("Awake()"),
            " y simplemente alterne ",
            C("gameObject.SetActive(true / false)"),
            ", reduciendo a ",
            B("0 B"),
            " las asignaciones de memoria en tiempo de juego:"
        )
    )

    b.append(
        CodeBlock(
            title="Patrón recomendado de Object Pooling en C# para coleccionables o agentes reutilizables",
            code=(
                "using System.Collections.Generic;\n"
                "using UnityEngine;\n\n"
                "public class SimpleObjectPool : MonoBehaviour\n"
                "{\n"
                "    [SerializeField] private GameObject prefab;\n"
                "    [SerializeField] private int initialSize = 6;\n"
                "    private readonly Queue<GameObject> pool = new Queue<GameObject>();\n\n"
                "    private void Awake()\n"
                "    {\n"
                "        for (int i = 0; i < initialSize; i++)\n"
                "        {\n"
                "            GameObject obj = Instantiate(prefab, transform);\n"
                "            obj.SetActive(false);\n"
                "            pool.Enqueue(obj);\n"
                "        }\n"
                "    }\n\n"
                "    public GameObject Get(Vector3 position, Quaternion rotation)\n"
                "    {\n"
                "        GameObject obj = pool.Count > 0 ? pool.Dequeue() : Instantiate(prefab, transform);\n"
                "        obj.transform.SetPositionAndRotation(position, rotation);\n"
                "        obj.SetActive(true);\n"
                "        return obj;\n"
                "    }\n\n"
                "    public void Release(GameObject obj)\n"
                "    {\n"
                "        obj.SetActive(false);\n"
                "        pool.Enqueue(obj);\n"
                "    }\n"
                "}"
            ),
        )
    )

    b.append(P(B("6.2. Refactorización de EnemyIA.cs, Eliminación de GC Alloc y Validación de Referencias"), kind="h2"))
    b.append(
        P(
            "Para resolver el Hallazgo Crítico N.º 01 y eliminar microasignaciones en corrutinas, se deben aplicar cuatro ajustes inmediatos en el código C#: (a) cachear una única instancia inmutable ",
            C("private readonly WaitForSeconds waitVision = new WaitForSeconds(0.15f);"),
            " en ",
            C("EnemyIA.cs"),
            " para evaluar ",
            C("PuedoVerAlJugador()"),
            " solo 6,7 veces por segundo (reducción del 88,9 % frente a 60 Hz); (b) reemplazar ",
            C("Vector3.Distance"),
            " por ",
            C("sqrMagnitude"),
            " y añadir un parámetro ",
            C("[SerializeField] private LayerMask visionLayers;"),
            " al ",
            C("Physics.Raycast"),
            "; (c) incluir ",
            C("agente.isStopped = false;"),
            " al finalizar ",
            C("StateStop()"),
            "; y (d) sustituir el bucle con ",
            C("new WaitForSeconds"),
            " de ",
            C("IntermitentL.cs"),
            " por un acumulador flotante en ",
            C("Update()"),
            ", además de corregir el doble condicional de ",
            C("Escape"),
            " en ",
            C("GameManager.MenuPause()"),
            ":"
        )
    )

    b.append(
        CodeBlock(
            title="Corrección puntual en EnemyIA.StateStop() e IntermitentL sin asignaciones GC Alloc",
            code=(
                "// 1. En EnemyIA.cs: restaurar movimiento del NavMeshAgent al concluir walkUp\n"
                "private IEnumerator StateStop()\n"
                "{\n"
                "    yield return waitWalkUp; // readonly WaitForSeconds(7.5f) cacheado\n"
                "    walkUp = false;\n"
                "    if (agente != null && agente.isOnNavMesh)\n"
                "    {\n"
                "        agente.isStopped = false;\n"
                "    }\n"
                "}\n\n"
                "// 2. En IntermitentL.cs: parpadeo atmosférico con 0 Bytes de GC Alloc\n"
                "private float timerParpadeo;\n"
                "private void Update()\n"
                "{\n"
                "    timerParpadeo -= Time.deltaTime;\n"
                "    if (timerParpadeo <= 0f && luz != null)\n"
                "    {\n"
                "        luz.enabled = !luz.enabled;\n"
                "        timerParpadeo = Random.Range(esperaMinima, esperaMaxima);\n"
                "    }\n"
                "}"
            ),
        )
    )

    b.append(P(B("6.3. Sincronización Física en FixedUpdate, Colisionadores Primitivos y Optimización URP"), kind="h2"))
    b.append(
        P(
            "En ",
            C("PlayerController.cs"),
            ", la captura del vector ",
            C("inputMove"),
            " y las animaciones deben permanecer en ",
            C("Update()"),
            ", pero el cálculo y asignación de ",
            C("rb.velocity"),
            " debe trasladarse a ",
            C("FixedUpdate()"),
            " activando ",
            C("Rigidbody.interpolation = RigidbodyInterpolation.Interpolate"),
            " en el prefab del jugador. En las catacumbas (",
            C("Lvl 2"),
            "), conviene reemplazar los ",
            C("MeshCollider"),
            " de muros rectos y columnas por cajas y cápsulas primitivas (",
            C("BoxCollider"),
            " / ",
            C("CapsuleCollider"),
            ") y depurar la matriz ",
            I("Layer Collision Matrix"),
            " en ",
            C("Project Settings > Physics"),
            ". Finalmente, en el pipeline gráfico URP se recomienda: (a) crear un ",
            C("Sprite Atlas"),
            " para todos los paneles del HUD con ",
            C("Generate Mip Maps = false"),
            "; (b) limitar a ",
            C("1024 px"),
            " (compresión BC7/DXT5) las texturas de props pequeños de cueva; y (c) consolidar el horneado de ",
            I("Occlusion Culling"),
            " y ",
            I("Baked Lightmaps"),
            " para la iluminación ambiental estática, dejando como única luz 100 % dinámica el ",
            C("Spot Light"),
            " de la linterna. La Tabla 9 resume la hoja de ruta técnica."
        )
    )

    b.append(
        Table(
            number=9,
            title="Hoja de Ruta Priorizada de Optimización e Ingeniería de Software para el Prototipo",
            headers=[
                "Prioridad",
                "Área / Script",
                "Intervención Técnica Concreta",
                "Beneficio Cuantitativo / Funcional",
            ],
            col_widths_cm=[2.30, 3.60, 6.11, 4.50],
            rows=[
                [
                    Cell(B("Crítica (P0)")),
                    Cell(C("EnemyIA.cs")),
                    Cell("Añadir ", C("agente.isStopped = false"), " en ", C("StateStop()"), ", visión cada 0,15 s cacheada, ", C("sqrMagnitude"), " y ", C("LayerMask"), "."),
                    Cell("Restaura 100 % la persecución post-transformación y reduce ~89 % los Raycasts."),
                ],
                [
                    Cell(B("Alta (P1)")),
                    Cell(C("GameManager.cs"), " / UI"),
                    Cell("Refactorizar ", C("MenuPause()"), " con ", C("if / else if"), " sobre estado ", C("isPaused"), ", guardias ", C("null"), " y eliminar ", C("GameObject.Find"), "."),
                    Cell("Corrige el fallo de la tecla Escape y elimina riesgos de NullReferenceException."),
                ],
                [
                    Cell(B("Alta (P1)")),
                    Cell(C("PlayerController.cs"), " / Escenas"),
                    Cell("Mover ", C("rb.velocity"), " a ", C("FixedUpdate()"), ", corregir ", C("LoadScene(\"0\")"), ", pasar ", C("InteraccionHistoria.cs"), " a UTF-8 y ", C("Lvl 2"), " a YAML."),
                    Cell("Movimiento independiente de FPS, transiciones seguras y control de versiones limpio."),
                ],
                [
                    Cell(B("Media (P2)")),
                    Cell("Memoria y ", I("Object Pooling")),
                    Cell("Implementar ", C("SimpleObjectPool"), " para objetos dinámicos y temporizador ", C("Time.deltaTime"), " en ", C("IntermitentL.cs"), "."),
                    Cell("0 Bytes de GC Alloc por fotograma en bucles recurrentes."),
                ],
                [
                    Cell(B("Media (P2)")),
                    Cell("Gráficos URP, Texturas y Audio"),
                    Cell("Empaquetar UI en ", C("Sprite Atlas"), " sin Mipmaps, ", C("BoxColliders"), " en cuevas, ", I("Lightmaps"), " y ", C("Streaming"), " en música larga."),
                    Cell("Menor número de Batches, menor huella RAM/VRAM y estabilidad a 60 FPS."),
                ],
            ],
            note="Priorización definida por severidad funcional e impacto directo sobre el presupuesto de 16,67 ms por cuadro.",
        )
    )

    # --------------------------------------------------------------------------
    # 7. CONCLUSIONES
    # --------------------------------------------------------------------------
    b.append(P(B("7. Conclusiones"), kind="h1"))

    b.append(
        P(
            "El diseño y aplicación del plan de pruebas funcionales y de auditoría arquitectónica sobre el prototipo ",
            I("Sin Angustias"),
            " permiten establecer, desde una valoración cualitativa, que el videojuego exhibe una estructura modular clara y una integración sobresaliente de tecnologías modernas del ecosistema ",
            B("Unity 2022.3.62f3 LTS"),
            " (",
            I("Universal Render Pipeline"),
            ", ",
            I("Cinemachine"),
            ", ",
            I("Input System"),
            ", ",
            I("TextMeshPro"),
            " y ",
            I("AI Navigation"),
            "). Destacan positivamente prácticas ya incorporadas en determinados módulos, tales como el desacoplamiento mediante eventos C# (",
            C("event Action<float, bool>"),
            ") entre ",
            C("PlayerStamina.cs"),
            " y ",
            C("StaminaBarUI.cs"),
            ", el control de tiempos de recarga sonora con patrón Singleton en ",
            C("SuspenseAudioController.cs"),
            " y los scripts de automatización de Editor que estandarizaron materiales URP y eliminaron sombras puntuales costosas."
        )
    )

    b.append(
        P(
            "Desde una perspectiva cuantitativa y diagnóstica alineada con las métricas de Toledo (s.f.), se cubrió el ",
            B("100 % de los cinco subsistemas funcionales"),
            " y las tres escenas compiladas, identificando con precisión quirúrgica cuatro hallazgos técnicos sobre 19 scripts evaluados (",
            B("DD = 0,21"),
            "). La detección temprana del bloqueo lógico de ",
            C("agente.isStopped"),
            " y la sobrecarga de ",
            C("Physics.Raycast"),
            " por fotograma en ",
            C("EnemyIA.cs"),
            ", así como la colisión condicional de la tecla ",
            C("Escape"),
            " en ",
            C("GameManager.MenuPause()"),
            " y las asignaciones evitables de ",
            C("GC Alloc"),
            ", demuestra la importancia crítica de combinar revisión de código con perfilamiento instrumental en ",
            I("Unity Profiler"),
            ". Una vez ejecutadas las capturas empíricas finales en Play Mode y aplicadas las refactorizaciones de prioridad P0 y P1 documentadas en la Sección 6, el prototipo ",
            I("Sin Angustias"),
            " quedará en condiciones técnicas óptimas para garantizar una experiencia fluida, libre de excepciones y sostenida en la meta de 30 a 60 FPS."
        )
    )

    # --------------------------------------------------------------------------
    # 8. REFERENCIAS (NORMA APA 7.ª EDICIÓN)
    # --------------------------------------------------------------------------
    b.append(P(B("8. Referencias"), kind="h1", page_break_before=True))

    b.append(
        P(
            "American Psychological Association. (2020). ",
            I("Publication manual of the American Psychological Association"),
            " (7.ª ed.). https://doi.org/10.1037/0000165-000",
            kind="ref",
        )
    )
    b.append(
        P(
            "Servicio Nacional de Aprendizaje [SENA]. (2026). ",
            I("Guía de aprendizaje 9: Fase de pruebas de la funcionalidad del videojuego – Evidencia GA9-38010-AA1-EV01 (Programa Tecnólogo en Desarrollo de Videojuegos y Entornos Interactivos, Ficha 3171050)"),
            ". SENA.",
            kind="ref",
        )
    )
    b.append(
        P(
            "Toledo, F. (s.f.). ",
            I("Métricas de testing"),
            ". Federico Toledo – Software Testing & Performance. https://www.federico-toledo.com/metricas-de-testing/",
            kind="ref",
        )
    )
    b.append(
        P(
            "Unity Technologies. (2023a). ",
            I("AI Navigation package manual: NavMeshSurface and NavMeshAgent (Version 1.1 – Unity 2022.3 LTS)"),
            ". Unity Documentation. https://docs.unity3d.com/Packages/com.unity.ai.navigation@1.1/manual/index.html",
            kind="ref",
        )
    )
    b.append(
        P(
            "Unity Technologies. (2023b). ",
            I("Execution order of event functions and Physics best practices (FixedUpdate vs. Update)"),
            ". Unity 2022.3 LTS Manual. https://docs.unity3d.com/2022.3/Documentation/Manual/ExecutionOrder.html",
            kind="ref",
        )
    )
    b.append(
        P(
            "Unity Technologies. (2023c). ",
            I("Memory management, Garbage Collector (GC Alloc) and Object Pooling in Unity"),
            ". Unity 2022.3 LTS Documentation. https://docs.unity3d.com/2022.3/Documentation/Manual/performance-managed-memory.html",
            kind="ref",
        )
    )
    b.append(
        P(
            "Unity Technologies. (2023d). ",
            I("Profiler overview: Analyzing CPU Usage, Rendering, Memory and Physics (Unity 2022.3 LTS)"),
            ". Unity Documentation. https://docs.unity3d.com/2022.3/Documentation/Manual/Profiler.html",
            kind="ref",
        )
    )
    b.append(
        P(
            "Unity Technologies. (2023e). ",
            I("Universal Render Pipeline (URP) optimization, SRP Batcher and Lighting modes (Version 14.0)"),
            ". Unity Documentation. https://docs.unity3d.com/Packages/com.unity.render-pipelines.universal@14.0/manual/index.html",
            kind="ref",
        )
    )

    # --------------------------------------------------------------------------
    # ANEXO OPERATIVO: LISTA DE VERIFICACIÓN PREVIA AL ENVÍO Y DATOS DE ENTREGA
    # --------------------------------------------------------------------------
    b.append(P(B("Anexo Operativo: Lista de Verificación Previa al Envío y Datos de Entrega Oficial"), kind="h1", page_break_before=True))

    b.append(
        P(
            "Antes de remitir el archivo PDF definitivo por los canales institucionales, verifique el cumplimiento de cada punto de control de calidad documental:"
        )
    )

    checklist_items = [
        "[x] Portada formal bajo Norma APA (7.ª edición) firmada exclusivamente por Miguel Ángel Murcia Yagüe (Ficha 3171050).",
        "[x] Inclusión completa y en orden estricto de las 8 secciones exigidas en la evidencia GA9-38010-AA1-EV01.",
        "[x] Fundamentación explícita de las métricas de Calidad, Proceso y Rendimiento con sus fórmulas según Federico Toledo (s.f.).",
        "[x] Evaluación detallada de las 6 categorías de recursos en Unity Profiler (Imágenes/Texturas, Audios, Animaciones, Mallas/Mesh, Scripts y Físicos) más Tabla Resumen de Diagnóstico.",
        "[x] Cuatro fichas técnicas de Bug Report estructuradas con cadena causal (Síntoma -> Causa) y auditoría de Consola (Logs, Warnings y Errors).",
        "[x] Diagramas de flujo, arquitectura y optimización integrados con rotulación honesta en los esquemas guía.",
        "[ ] Opcional recomendado antes de enviar: ejecutar Play Mode en Lvl 1 y Lvl 2, anotar las cifras reales de FPS/ms en la Tabla 2 y acompañar o reemplazar las Figuras 4 y 5 con las capturas reales de Unity Profiler y Console.",
        "[x] Nomenclatura exacta del archivo PDF exportado: GA9-38010-AA1-MiguelAngelMurciaYague.pdf.",
    ]
    for item in checklist_items:
        b.append(P(item, kind="bullet"))

    b.append(
        Table(
            number=10,
            title="Parámetros Oficiales de Nomenclatura y Envío del Entregable SENA",
            headers=["Parámetro Institucional", "Valor Exacto Requerido para el Envío"],
            col_widths_cm=[5.20, 11.31],
            rows=[
                [Cell(B("Aprendiz remitente")), Cell("Miguel Ángel Murcia Yagüe")],
                [Cell(B("Programa y Ficha")), Cell("Tecnólogo en Desarrollo de Videojuegos y Entornos Interactivos – Ficha 3171050")],
                [Cell(B("Instructor destinatario")), Cell("Eddier Yair Liberato Cuenca")],
                [Cell(B("Correo electrónico de entrega")), Cell(C("eliberato@sena.edu.co"))],
                [Cell(B("Asunto exacto del correo")), Cell(B("ENTREGA GA9-38010-AA1-EV01 FICHA 3171050 Miguel Ángel Murcia Yagüe"))],
                [Cell(B("Nombre del archivo adjunto")), Cell(C("GA9-38010-AA1-MiguelAngelMurciaYague.pdf"))],
            ],
            note="Verifique que el archivo adjunto abra correctamente en cualquier visor PDF y conserve íntegras todas las tablas y figuras.",
        )
    )

    return b


# ==============================================================================
# EXPORTADOR 1: MARKDOWN ESTRUCTURADO (.md)
# ==============================================================================

def _runs_to_md(runs: Sequence[Run]) -> str:
    out: List[str] = []
    for r in runs:
        t = r.text
        if not t:
            continue
        if r.code:
            out.append(f"`{t}`")
        elif r.bold and r.italic:
            out.append(f"***{t}***")
        elif r.bold:
            out.append(f"**{t}**")
        elif r.italic:
            out.append(f"*{t}*")
        else:
            out.append(t)
    return "".join(out)


def export_markdown(blocks: Sequence[Block], md_path: str) -> None:
    lines: List[str] = []
    for blk in blocks:
        if isinstance(blk, PageBreak):
            lines.append("\n---\n")
        elif isinstance(blk, Para):
            txt = _runs_to_md(blk.runs)
            if blk.kind == "cover_title":
                lines.append(f"# {txt}\n")
            elif blk.kind == "cover_line":
                lines.append(f"{txt}  ")
            elif blk.kind == "h1":
                lines.append(f"\n## {txt}\n")
            elif blk.kind == "h2":
                lines.append(f"\n### {txt}\n")
            elif blk.kind == "h3":
                lines.append(f"\n#### {txt}\n")
            elif blk.kind == "bullet":
                lines.append(f"- {txt}")
            elif blk.kind == "ref":
                lines.append(f"- {txt}\n")
            else:
                lines.append(f"{txt}\n")
        elif isinstance(blk, CodeBlock):
            lines.append(f"\n**{blk.title}**\n\n```csharp\n{blk.code}\n```\n")
        elif isinstance(blk, Figure):
            lines.append(
                f"\n**Figura {blk.number}**  \n*{blk.title}*\n\n"
                f"![Figura {blk.number}]({blk.rel_path})\n\n"
                f"*Nota.* {blk.note}\n"
            )
        elif isinstance(blk, Table):
            lines.append(f"\n**Tabla {blk.number}**  \n*{blk.title}*\n")
            hdr = "| " + " | ".join(blk.headers) + " |"
            sep = "| " + " | ".join(["---"] * len(blk.headers)) + " |"
            lines.append(hdr)
            lines.append(sep)
            for row in blk.rows:
                cells_md = [_runs_to_md(c).replace("\n", " ") for c in row]
                lines.append("| " + " | ".join(cells_md) + " |")
            lines.append(f"\n*Nota.* {blk.note}\n")

    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


# ==============================================================================
# EXPORTADOR 2: HTML IMPRIMIBLE BAJO NORMAS APA 7 (.html)
# ==============================================================================

def _runs_to_html(runs: Sequence[Run]) -> str:
    out: List[str] = []
    for r in runs:
        t = html.escape(r.text)
        if not t:
            continue
        if r.code:
            out.append(f"<code>{t}</code>")
        elif r.bold and r.italic:
            out.append(f"<strong><em>{t}</em></strong>")
        elif r.bold:
            out.append(f"<strong>{t}</strong>")
        elif r.italic:
            out.append(f"<em>{t}</em>")
        else:
            out.append(t)
    return "".join(out)


def export_html(blocks: Sequence[Block], html_path: str) -> None:
    css = """
    @page {
      size: letter;
      margin: 2.54cm;
      @top-right {
        content: counter(page);
        font-family: "Times New Roman", Times, serif;
        font-size: 12pt;
      }
    }
    body {
      font-family: "Times New Roman", Times, serif;
      font-size: 12pt;
      line-height: 2.0;
      color: #000000;
      max-width: 16.51cm;
      margin: 0 auto;
      padding: 1cm 0;
      background: #ffffff;
    }
    @media print {
      body { max-width: none; padding: 0; }
      .page-break { page-break-before: always; break-before: page; }
    }
    .cover-box {
      text-align: center;
      padding-top: 2.2cm;
    }
    .cover-title {
      font-weight: bold;
      margin-bottom: 1.2cm;
      text-indent: 0;
    }
    .cover-line {
      margin: 0;
      text-indent: 0;
    }
    h1.apa-h1 {
      font-size: 12pt;
      font-weight: bold;
      text-align: center;
      margin: 14pt 0 0 0;
      page-break-after: avoid;
    }
    h2.apa-h2 {
      font-size: 12pt;
      font-weight: bold;
      text-align: left;
      margin: 12pt 0 0 0;
      page-break-after: avoid;
    }
    h3.apa-h3 {
      font-size: 12pt;
      font-weight: bold;
      font-style: italic;
      text-align: left;
      margin: 10pt 0 0 0;
      page-break-after: avoid;
    }
    p.apa-body {
      margin: 0;
      text-indent: 1.27cm;
      text-align: left;
    }
    p.apa-bullet {
      margin: 0 0 0 1.27cm;
      text-indent: -0.6cm;
      line-height: 1.35;
    }
    p.apa-ref {
      margin: 0 0 0 1.27cm;
      text-indent: -1.27cm;
      text-align: left;
    }
    code {
      font-family: "Consolas", "Courier New", monospace;
      font-size: 10.5pt;
      background: #f4f6f9;
      padding: 0 3px;
      border-radius: 3px;
    }
    .code-container {
      margin: 10pt 0 14pt 0;
      border: 1px solid #cbd5e1;
      background: #f8fafc;
      padding: 8pt 10pt;
      line-height: 1.25;
      page-break-inside: avoid;
    }
    .code-title {
      font-weight: bold;
      font-size: 10.5pt;
      margin-bottom: 4pt;
    }
    pre {
      margin: 0;
      font-family: "Consolas", "Courier New", monospace;
      font-size: 9.5pt;
      white-space: pre-wrap;
    }
    .apa-figure {
      margin: 12pt 0 14pt 0;
      page-break-inside: avoid;
    }
    .apa-caption-num {
      font-weight: bold;
      line-height: 1.5;
      margin: 0;
    }
    .apa-caption-title {
      font-style: italic;
      line-height: 1.5;
      margin: 0 0 6pt 0;
    }
    .apa-figure img {
      width: 100%;
      height: auto;
      display: block;
      border: 1px solid #cbd5e1;
    }
    .apa-note {
      font-size: 10pt;
      line-height: 1.25;
      margin: 4pt 0 12pt 0;
      text-indent: 0;
    }
    table.apa-table {
      width: 100%;
      border-collapse: collapse;
      border-top: 1.5pt solid #000000;
      border-bottom: 1.5pt solid #000000;
      margin: 4pt 0 2pt 0;
      line-height: 1.2;
      font-size: 11pt;
    }
    table.apa-table thead th {
      border-bottom: 1pt solid #000000;
      text-align: left;
      vertical-align: top;
      padding: 5pt 6pt;
      font-weight: bold;
    }
    table.apa-table tbody td {
      text-align: left;
      vertical-align: top;
      padding: 5pt 6pt;
      border: none;
    }
    """
    parts: List[str] = [
        "<!DOCTYPE html>",
        '<html lang="es">',
        "<head>",
        '<meta charset="utf-8"/>',
        "<title>GA9-38010-AA1-EV01 - Miguel Ángel Murcia Yagüe</title>",
        f"<style>{css}</style>",
        "</head>",
        "<body>",
        '<div class="cover-box">',
    ]
    in_cover = True
    for blk in blocks:
        if isinstance(blk, PageBreak):
            if in_cover:
                parts.append("</div>")
                in_cover = False
            parts.append('<div class="page-break"></div>')
        elif isinstance(blk, Para):
            if blk.page_break_before:
                parts.append('<div class="page-break"></div>')
            h = _runs_to_html(blk.runs)
            if blk.kind == "cover_title":
                parts.append(f'<p class="cover-title">{h}</p>')
            elif blk.kind == "cover_line":
                parts.append(f'<p class="cover-line">{h}</p>')
            elif blk.kind == "h1":
                parts.append(f'<h1 class="apa-h1">{h}</h1>')
            elif blk.kind == "h2":
                parts.append(f'<h2 class="apa-h2">{h}</h2>')
            elif blk.kind == "h3":
                parts.append(f'<h3 class="apa-h3">{h}</h3>')
            elif blk.kind == "bullet":
                parts.append(f'<p class="apa-bullet">{h}</p>')
            elif blk.kind == "ref":
                parts.append(f'<p class="apa-ref">{h}</p>')
            else:
                parts.append(f'<p class="apa-body">{h}</p>')
        elif isinstance(blk, CodeBlock):
            parts.append(
                f'<div class="code-container"><div class="code-title">{html.escape(blk.title)}</div>'
                f"<pre>{html.escape(blk.code)}</pre></div>"
            )
        elif isinstance(blk, Figure):
            parts.append(
                f'<div class="apa-figure">'
                f'<p class="apa-caption-num">Figura {blk.number}</p>'
                f'<p class="apa-caption-title">{html.escape(blk.title)}</p>'
                f'<img src="{html.escape(blk.rel_path)}" alt="Figura {blk.number}"/>'
                f'<p class="apa-note"><em>Nota.</em> {html.escape(blk.note)}</p>'
                f"</div>"
            )
        elif isinstance(blk, Table):
            parts.append(f'<p class="apa-caption-num">Tabla {blk.number}</p>')
            parts.append(f'<p class="apa-caption-title">{html.escape(blk.title)}</p>')
            parts.append('<table class="apa-table"><thead><tr>')
            total_cm = sum(blk.col_widths_cm)
            for idx, th in enumerate(blk.headers):
                pct = (blk.col_widths_cm[idx] / total_cm) * 100.0
                parts.append(f'<th style="width:{pct:.1f}%">{html.escape(th)}</th>')
            parts.append("</tr></thead><tbody>")
            for row in blk.rows:
                parts.append("<tr>")
                for cell_runs in row:
                    parts.append(f"<td>{_runs_to_html(cell_runs)}</td>")
                parts.append("</tr>")
            parts.append("</tbody></table>")
            parts.append(f'<p class="apa-note"><em>Nota.</em> {html.escape(blk.note)}</p>')

    if in_cover:
        parts.append("</div>")
    parts.append("</body></html>")

    with open(html_path, "w", encoding="utf-8") as f:
        f.write("\n".join(parts))


# ==============================================================================
# EXPORTADOR 3: MICROSOFT WORD (.docx) APA 7 CON IMÁGENES PNG INCRUSTADAS
# ==============================================================================

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
WP_NS = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
PIC_NS = "http://schemas.openxmlformats.org/drawingml/2006/picture"
XML_NS = "http://www.w3.org/XML/1998/namespace"

ET.register_namespace("w", W_NS)
ET.register_namespace("r", R_NS)
ET.register_namespace("wp", WP_NS)
ET.register_namespace("a", A_NS)
ET.register_namespace("pic", PIC_NS)


def _w(tag: str) -> str:
    return f"{{{W_NS}}}{tag}"


def _cm_to_dxa(cm: float) -> int:
    return int(round((cm / 2.54) * 1440.0))


def _pt_to_dxa(pt: float) -> int:
    return int(round(pt * 20.0))


def _get_png_dimensions(png_path: str) -> Tuple[int, int]:
    with open(png_path, "rb") as f:
        sig = f.read(24)
        if sig[:8] != b"\x89PNG\r\n\x1a\n":
            raise ValueError(f"Archivo PNG inválido: {png_path}")
        w, h = struct.unpack(">II", sig[16:24])
        return int(w), int(h)


def _add_run(p_el: ET.Element, r: Run, default_pt: float = 12.0) -> None:
    r_el = ET.SubElement(p_el, _w("r"))
    rPr = ET.SubElement(r_el, _w("rPr"))
    font_name = "Consolas" if r.code else "Times New Roman"
    pt = 10.5 if (r.code and r.size_pt == 12.0 and default_pt == 12.0) else (r.size_pt if r.size_pt != 12.0 else default_pt)
    if r.code and default_pt < 12.0:
        pt = default_pt - 0.5

    ET.SubElement(
        rPr,
        _w("rFonts"),
        {
            _w("ascii"): font_name,
            _w("hAnsi"): font_name,
            _w("cs"): "Times New Roman",
            _w("eastAsia"): "Times New Roman",
        },
    )
    if r.bold:
        ET.SubElement(rPr, _w("b"))
        ET.SubElement(rPr, _w("bCs"))
    if r.italic:
        ET.SubElement(rPr, _w("i"))
        ET.SubElement(rPr, _w("iCs"))
    if r.color_hex:
        ET.SubElement(rPr, _w("color"), {_w("val"): r.color_hex})
    sz_half = str(int(round(pt * 2.0)))
    ET.SubElement(rPr, _w("sz"), {_w("val"): sz_half})
    ET.SubElement(rPr, _w("szCs"), {_w("val"): sz_half})
    if r.code:
        ET.SubElement(rPr, _w("shd"), {_w("val"): "clear", _w("color"): "auto", _w("fill"): "F1F5F9"})
    ET.SubElement(rPr, _w("lang"), {_w("val"): "es-CO"})

    t_el = ET.SubElement(r_el, _w("t"))
    if r.text.startswith(" ") or r.text.endswith(" "):
        t_el.set(f"{{{XML_NS}}}space", "preserve")
    t_el.text = r.text


def _add_para(
    parent: ET.Element,
    runs: Sequence[Run],
    align: str = "left",
    line_mult: float = 2.0,
    first_cm: float = 0.0,
    left_cm: float = 0.0,
    hanging_cm: float = 0.0,
    before_pt: float = 0.0,
    after_pt: float = 0.0,
    keep_next: bool = False,
    page_break_before: bool = False,
    default_pt: float = 12.0,
) -> ET.Element:
    p_el = ET.SubElement(parent, _w("p"))
    pPr = ET.SubElement(p_el, _w("pPr"))
    if keep_next:
        ET.SubElement(pPr, _w("keepNext"))
    if page_break_before:
        ET.SubElement(pPr, _w("pageBreakBefore"))

    ET.SubElement(
        pPr,
        _w("spacing"),
        {
            _w("before"): str(_pt_to_dxa(before_pt)),
            _w("after"): str(_pt_to_dxa(after_pt)),
            _w("line"): str(int(round(line_mult * 240.0))),
            _w("lineRule"): "auto",
        },
    )

    if hanging_cm > 0:
        hd = str(_cm_to_dxa(hanging_cm))
        ld = str(_cm_to_dxa(left_cm if left_cm > 0 else hanging_cm))
        ET.SubElement(pPr, _w("ind"), {_w("left"): ld, _w("hanging"): hd})
    elif first_cm > 0 or left_cm > 0:
        ET.SubElement(
            pPr,
            _w("ind"),
            {_w("left"): str(_cm_to_dxa(left_cm)), _w("firstLine"): str(_cm_to_dxa(first_cm))},
        )
    else:
        ET.SubElement(pPr, _w("ind"), {_w("left"): "0", _w("firstLine"): "0"})

    ET.SubElement(pPr, _w("jc"), {_w("val"): align})

    for r in runs:
        _add_run(p_el, r, default_pt=default_pt)
    return p_el


def _add_inline_image(body: ET.Element, r_id: str, doc_pr_id: int, name: str, cx_emu: int, cy_emu: int) -> None:
    p_el = ET.SubElement(body, _w("p"))
    pPr = ET.SubElement(p_el, _w("pPr"))
    ET.SubElement(pPr, _w("keepNext"))
    ET.SubElement(pPr, _w("spacing"), {_w("before"): "60", _w("after"): "60", _w("line"): "240", _w("lineRule"): "auto"})
    ET.SubElement(pPr, _w("ind"), {_w("left"): "0", _w("firstLine"): "0"})
    ET.SubElement(pPr, _w("jc"), {_w("val"): "center"})

    r_el = ET.SubElement(p_el, _w("r"))
    drawing = ET.SubElement(r_el, _w("drawing"))
    inline = ET.SubElement(
        drawing,
        f"{{{WP_NS}}}inline",
        {"distT": "0", "distB": "0", "distL": "0", "distR": "0"},
    )
    ET.SubElement(inline, f"{{{WP_NS}}}extent", {"cx": str(cx_emu), "cy": str(cy_emu)})
    ET.SubElement(inline, f"{{{WP_NS}}}effectExtent", {"l": "0", "t": "0", "r": "0", "b": "0"})
    ET.SubElement(inline, f"{{{WP_NS}}}docPr", {"id": str(doc_pr_id), "name": name, "descr": name})
    cNv = ET.SubElement(inline, f"{{{WP_NS}}}cNvGraphicFramePr")
    ET.SubElement(cNv, f"{{{A_NS}}}graphicFrameLocks", {"noChangeAspect": "1"})

    graphic = ET.SubElement(inline, f"{{{A_NS}}}graphic")
    gData = ET.SubElement(
        graphic,
        f"{{{A_NS}}}graphicData",
        {"uri": "http://schemas.openxmlformats.org/drawingml/2006/picture"},
    )
    pic = ET.SubElement(gData, f"{{{PIC_NS}}}pic")
    nvPicPr = ET.SubElement(pic, f"{{{PIC_NS}}}nvPicPr")
    ET.SubElement(nvPicPr, f"{{{PIC_NS}}}cNvPr", {"id": str(doc_pr_id), "name": f"{name}.png"})
    ET.SubElement(nvPicPr, f"{{{PIC_NS}}}cNvPicPr")

    blipFill = ET.SubElement(pic, f"{{{PIC_NS}}}blipFill")
    ET.SubElement(blipFill, f"{{{A_NS}}}blip", {f"{{{R_NS}}}embed": r_id})
    stretch = ET.SubElement(blipFill, f"{{{A_NS}}}stretch")
    ET.SubElement(stretch, f"{{{A_NS}}}fillRect")

    spPr = ET.SubElement(pic, f"{{{PIC_NS}}}spPr")
    xfrm = ET.SubElement(spPr, f"{{{A_NS}}}xfrm")
    ET.SubElement(xfrm, f"{{{A_NS}}}off", {"x": "0", "y": "0"})
    ET.SubElement(xfrm, f"{{{A_NS}}}ext", {"cx": str(cx_emu), "cy": str(cy_emu)})
    prst = ET.SubElement(spPr, f"{{{A_NS}}}prstGeom", {"prst": "rect"})
    ET.SubElement(prst, f"{{{A_NS}}}avLst")


def export_docx(blocks: Sequence[Block], docx_path: str) -> None:
    doc_root = ET.Element(_w("document"))
    body = ET.SubElement(doc_root, _w("body"))

    # Espaciado superior de portada estudiante APA 7
    for _ in range(3):
        _add_para(body, [R("")], align="center", line_mult=2.0)

    media_entries: List[Tuple[str, str, str]] = []  # (rId, zip_target, disk_path)

    for blk in blocks:
        if isinstance(blk, PageBreak):
            p_el = ET.SubElement(body, _w("p"))
            r_el = ET.SubElement(p_el, _w("r"))
            ET.SubElement(r_el, _w("br"), {_w("type"): "page"})

        elif isinstance(blk, Para):
            if blk.kind == "cover_title":
                _add_para(body, blk.runs, align="center", line_mult=2.0, after_pt=24.0)
            elif blk.kind == "cover_line":
                _add_para(body, blk.runs, align="center", line_mult=2.0)
            elif blk.kind == "h1":
                _add_para(
                    body,
                    blk.runs,
                    align="center",
                    line_mult=2.0,
                    before_pt=0.0,
                    keep_next=True,
                    page_break_before=blk.page_break_before,
                )
            elif blk.kind == "h2":
                _add_para(body, blk.runs, align="left", line_mult=2.0, before_pt=0.0, keep_next=True)
            elif blk.kind == "h3":
                _add_para(body, blk.runs, align="left", line_mult=2.0, before_pt=0.0, keep_next=True)
            elif blk.kind == "bullet":
                _add_para(
                    body,
                    [R("• ")] + list(blk.runs),
                    align="left",
                    line_mult=2.0,
                    left_cm=1.27,
                    hanging_cm=0.63,
                    after_pt=0.0,
                )
            elif blk.kind == "ref":
                _add_para(body, blk.runs, align="left", line_mult=2.0, left_cm=1.27, hanging_cm=1.27)
            else:
                _add_para(body, blk.runs, align="left", line_mult=2.0, first_cm=1.27)

        elif isinstance(blk, CodeBlock):
            _add_para(
                body,
                [Run(blk.title, bold=True, size_pt=10.5, color_hex="0F294A")],
                align="left",
                line_mult=1.3,
                before_pt=6.0,
                after_pt=2.0,
                keep_next=True,
            )
            box_w = 9360
            tbl = ET.SubElement(body, _w("tbl"))
            tblPr = ET.SubElement(tbl, _w("tblPr"))
            ET.SubElement(tblPr, _w("tblW"), {_w("w"): str(box_w), _w("type"): "dxa"})
            ET.SubElement(tblPr, _w("jc"), {_w("val"): "left"})
            tblBorders = ET.SubElement(tblPr, _w("tblBorders"))
            for edge in ("top", "left", "bottom", "right"):
                ET.SubElement(tblBorders, _w(edge), {_w("val"): "single", _w("sz"): "6", _w("space"): "0", _w("color"): "CBD5E1"})
            for edge in ("insideH", "insideV"):
                ET.SubElement(tblBorders, _w(edge), {_w("val"): "none", _w("sz"): "0", _w("space"): "0", _w("color"): "auto"})
            ET.SubElement(tblPr, _w("tblLayout"), {_w("type"): "fixed"})
            tblCellMar = ET.SubElement(tblPr, _w("tblCellMar"))
            for edge, dv in (("top", "100"), ("left", "140"), ("bottom", "100"), ("right", "140")):
                ET.SubElement(tblCellMar, _w(edge), {_w("w"): dv, _w("type"): "dxa"})
            tblGrid = ET.SubElement(tbl, _w("tblGrid"))
            ET.SubElement(tblGrid, _w("gridCol"), {_w("w"): str(box_w)})

            tr = ET.SubElement(tbl, _w("tr"))
            trPr = ET.SubElement(tr, _w("trPr"))
            ET.SubElement(trPr, _w("cantSplit"))
            tc = ET.SubElement(tr, _w("tc"))
            tcPr = ET.SubElement(tc, _w("tcPr"))
            ET.SubElement(tcPr, _w("tcW"), {_w("w"): str(box_w), _w("type"): "dxa"})
            ET.SubElement(tcPr, _w("shd"), {_w("val"): "clear", _w("color"): "auto", _w("fill"): "F8FAFC"})

            for code_line in blk.code.split("\n"):
                _add_para(
                    tc,
                    [Run(code_line if code_line else " ", code=True, size_pt=9.5)],
                    align="left",
                    line_mult=1.15,
                )
            _add_para(body, [R("")], line_mult=1.0, after_pt=4.0)

        elif isinstance(blk, Figure):
            _add_para(body, [B(f"Figura {blk.number}")], align="left", line_mult=1.5, before_pt=8.0, keep_next=True)
            _add_para(body, [I(blk.title)], align="left", line_mult=1.5, after_pt=4.0, keep_next=True)

            disk_img = os.path.join(ROOT_DIR, blk.rel_path.replace("/", os.sep))
            px_w, px_h = _get_png_dimensions(disk_img)
            target_cx = int(round(16.40 * 360000))  # 16.40 cm en EMUs
            target_cy = int(round(target_cx * (px_h / float(px_w))))

            idx_img = len(media_entries) + 1
            r_id = f"rIdImg{idx_img}"
            zip_media_name = f"media/figura_{blk.number:02d}.png"
            media_entries.append((r_id, zip_media_name, disk_img))

            _add_inline_image(body, r_id=r_id, doc_pr_id=idx_img, name=f"Figura {blk.number}", cx_emu=target_cx, cy_emu=target_cy)
            _add_para(
                body,
                [Run("Nota. ", italic=True, size_pt=10.0), Run(blk.note, size_pt=10.0)],
                align="left",
                line_mult=1.15,
                before_pt=3.0,
                after_pt=10.0,
                default_pt=10.0,
            )

        elif isinstance(blk, Table):
            _add_para(body, [B(f"Tabla {blk.number}")], align="left", line_mult=1.5, before_pt=8.0, keep_next=True)
            _add_para(body, [I(blk.title)], align="left", line_mult=1.5, after_pt=4.0, keep_next=True)

            col_dxa = [_cm_to_dxa(c) for c in blk.col_widths_cm]
            total_dxa = sum(col_dxa)

            tbl = ET.SubElement(body, _w("tbl"))
            tblPr = ET.SubElement(tbl, _w("tblPr"))
            ET.SubElement(tblPr, _w("tblW"), {_w("w"): str(total_dxa), _w("type"): "dxa"})
            ET.SubElement(tblPr, _w("jc"), {_w("val"): "left"})
            tblBorders = ET.SubElement(tblPr, _w("tblBorders"))
            for edge, val, sz, col in (
                ("top", "single", "8", "000000"),
                ("left", "none", "0", "auto"),
                ("bottom", "single", "8", "000000"),
                ("right", "none", "0", "auto"),
                ("insideH", "none", "0", "auto"),
                ("insideV", "none", "0", "auto"),
            ):
                ET.SubElement(tblBorders, _w(edge), {_w("val"): val, _w("sz"): sz, _w("space"): "0", _w("color"): col})
            ET.SubElement(tblPr, _w("tblLayout"), {_w("type"): "fixed"})
            tblCellMar = ET.SubElement(tblPr, _w("tblCellMar"))
            for edge, dv in (("top", "80"), ("left", "100"), ("bottom", "80"), ("right", "100")):
                ET.SubElement(tblCellMar, _w(edge), {_w("w"): dv, _w("type"): "dxa"})

            tblGrid = ET.SubElement(tbl, _w("tblGrid"))
            for cw in col_dxa:
                ET.SubElement(tblGrid, _w("gridCol"), {_w("w"): str(cw)})

            # Encabezado
            tr_h = ET.SubElement(tbl, _w("tr"))
            trPr_h = ET.SubElement(tr_h, _w("trPr"))
            ET.SubElement(trPr_h, _w("cantSplit"))
            ET.SubElement(trPr_h, _w("tblHeader"))
            for idx, h_txt in enumerate(blk.headers):
                tc = ET.SubElement(tr_h, _w("tc"))
                tcPr = ET.SubElement(tc, _w("tcPr"))
                ET.SubElement(tcPr, _w("tcW"), {_w("w"): str(col_dxa[idx]), _w("type"): "dxa"})
                tcB = ET.SubElement(tcPr, _w("tcBorders"))
                ET.SubElement(tcB, _w("bottom"), {_w("val"): "single", _w("sz"): "6", _w("space"): "0", _w("color"): "000000"})
                ET.SubElement(tcPr, _w("vAlign"), {_w("val"): "top"})
                _add_para(tc, [Run(h_txt, bold=True, size_pt=11.0)], align="left", line_mult=1.15, before_pt=2.0, after_pt=2.0, default_pt=11.0)

            for r_cells in blk.rows:
                tr = ET.SubElement(tbl, _w("tr"))
                trPr = ET.SubElement(tr, _w("trPr"))
                ET.SubElement(trPr, _w("cantSplit"))
                for c_idx, c_runs in enumerate(r_cells):
                    tc = ET.SubElement(tr, _w("tc"))
                    tcPr = ET.SubElement(tc, _w("tcPr"))
                    ET.SubElement(tcPr, _w("tcW"), {_w("w"): str(col_dxa[c_idx]), _w("type"): "dxa"})
                    ET.SubElement(tcPr, _w("vAlign"), {_w("val"): "top"})
                    _add_para(tc, c_runs, align="left", line_mult=1.15, before_pt=2.0, after_pt=2.0, default_pt=11.0)

            _add_para(
                body,
                [Run("Nota. ", italic=True, size_pt=10.0), Run(blk.note, size_pt=10.0)],
                align="left",
                line_mult=1.15,
                before_pt=3.0,
                after_pt=10.0,
                default_pt=10.0,
            )

    # Configuración de página Carta (2,54 cm en los 4 lados) y encabezado superior derecho
    sectPr = ET.SubElement(body, _w("sectPr"))
    ET.SubElement(sectPr, _w("headerReference"), {_w("type"): "default", f"{{{R_NS}}}id": "rIdHdr1"})
    ET.SubElement(sectPr, _w("pgSz"), {_w("w"): "12240", _w("h"): "15840"})
    ET.SubElement(
        sectPr,
        _w("pgMar"),
        {
            _w("top"): "1440",
            _w("right"): "1440",
            _w("bottom"): "1440",
            _w("left"): "1440",
            _w("header"): "720",
            _w("footer"): "720",
            _w("gutter"): "0",
        },
    )
    ET.SubElement(sectPr, _w("pgNumType"), {_w("start"): "1"})

    content_types = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Default Extension="png" ContentType="image/png"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
  <Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>
  <Override PartName="/word/fontTable.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.fontTable+xml"/>
  <Override PartName="/word/header1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"/>
  <Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>
  <Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>
</Types>"""

    root_rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
  <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>
</Relationships>"""

    img_rels_xml = "\n".join(
        f'  <Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="{ztarget}"/>'
        for rid, ztarget, _ in media_entries
    )
    doc_rels = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rIdStyles" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
  <Relationship Id="rIdSettings" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>
  <Relationship Id="rIdFonts" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/fontTable" Target="fontTable.xml"/>
  <Relationship Id="rIdHdr1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/header" Target="header1.xml"/>
{img_rels_xml}
</Relationships>"""

    header1_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:hdr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:p>
    <w:pPr>
      <w:spacing w:before="0" w:after="0" w:line="240" w:lineRule="auto"/>
      <w:jc w:val="right"/>
    </w:pPr>
    <w:r>
      <w:rPr>
        <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/>
        <w:sz w:val="24"/>
        <w:szCs w:val="24"/>
      </w:rPr>
      <w:fldChar w:fldCharType="begin"/>
    </w:r>
    <w:r>
      <w:rPr>
        <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/>
        <w:sz w:val="24"/>
        <w:szCs w:val="24"/>
      </w:rPr>
      <w:instrText xml:space="preserve"> PAGE </w:instrText>
    </w:r>
    <w:r>
      <w:rPr>
        <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/>
        <w:sz w:val="24"/>
        <w:szCs w:val="24"/>
      </w:rPr>
      <w:fldChar w:fldCharType="separate"/>
    </w:r>
    <w:r>
      <w:rPr>
        <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/>
        <w:sz w:val="24"/>
        <w:szCs w:val="24"/>
      </w:rPr>
      <w:t>1</w:t>
    </w:r>
    <w:r>
      <w:rPr>
        <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/>
        <w:sz w:val="24"/>
        <w:szCs w:val="24"/>
      </w:rPr>
      <w:fldChar w:fldCharType="end"/>
    </w:r>
  </w:p>
</w:hdr>"""

    styles_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:docDefaults>
    <w:rPrDefault>
      <w:rPr>
        <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/>
        <w:sz w:val="24"/>
        <w:szCs w:val="24"/>
        <w:lang w:val="es-CO" w:eastAsia="es-CO" w:bidi="ar-SA"/>
      </w:rPr>
    </w:rPrDefault>
    <w:pPrDefault>
      <w:pPr>
        <w:spacing w:before="0" w:after="0" w:line="480" w:lineRule="auto"/>
      </w:pPr>
    </w:pPrDefault>
  </w:docDefaults>
  <w:style w:type="paragraph" w:default="1" w:styleId="Normal">
    <w:name w:val="Normal"/>
    <w:qFormat/>
  </w:style>
</w:styles>"""

    settings_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:settings xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:zoom w:percent="100"/>
  <w:defaultTabStop w:val="720"/>
  <w:compat>
    <w:compatSetting w:name="compatibilityMode" w:uri="http://schemas.microsoft.com/office/word" w:val="15"/>
  </w:compat>
</w:settings>"""

    font_table_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:fonts xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:font w:name="Times New Roman">
    <w:family w:val="roman"/>
    <w:pitch w:val="variable"/>
  </w:font>
  <w:font w:name="Consolas">
    <w:family w:val="modern"/>
    <w:pitch w:val="fixed"/>
  </w:font>
</w:fonts>"""

    now_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    core_xml = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
  xmlns:dc="http://purl.org/dc/elements/1.1/"
  xmlns:dcterms="http://purl.org/dc/terms/"
  xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <dc:title>Informe Técnico GA9-38010-AA1-EV01 - Miguel Ángel Murcia Yagüe</dc:title>
  <dc:subject>Plan de Pruebas de Funcionalidad y QA en Unity (Ficha 3171050)</dc:subject>
  <dc:creator>Miguel Ángel Murcia Yagüe</dc:creator>
  <cp:keywords>SENA, GA9-38010-AA1-EV01, QA, Testing, Unity, Sin Angustias, APA 7</cp:keywords>
  <dcterms:created xsi:type="dcterms:W3CDTF">{now_iso}</dcterms:created>
  <dcterms:modified xsi:type="dcterms:W3CDTF">{now_iso}</dcterms:modified>
</cp:coreProperties>"""

    app_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">
  <Application>Compilador Técnico QA SENA</Application>
  <Company>Servicio Nacional de Aprendizaje (SENA)</Company>
</Properties>"""

    doc_bytes = b'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' + ET.tostring(doc_root, encoding="utf-8")

    with zipfile.ZipFile(docx_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types.encode("utf-8"))
        zf.writestr("_rels/.rels", root_rels.encode("utf-8"))
        zf.writestr("word/_rels/document.xml.rels", doc_rels.encode("utf-8"))
        zf.writestr("word/document.xml", doc_bytes)
        zf.writestr("word/header1.xml", header1_xml.encode("utf-8"))
        zf.writestr("word/styles.xml", styles_xml.encode("utf-8"))
        zf.writestr("word/settings.xml", settings_xml.encode("utf-8"))
        zf.writestr("word/fontTable.xml", font_table_xml.encode("utf-8"))
        zf.writestr("docProps/core.xml", core_xml.encode("utf-8"))
        zf.writestr("docProps/app.xml", app_xml.encode("utf-8"))
        for _, ztarget, disk_img in media_entries:
            zf.write(disk_img, f"word/{ztarget}")


def main() -> None:
    blocks = build_document_blocks()
    md_out = os.path.join(ROOT_DIR, f"{BASE_NAME}.md")
    html_out = os.path.join(ROOT_DIR, f"{BASE_NAME}.html")
    docx_out = os.path.join(ROOT_DIR, f"{BASE_NAME}.docx")

    export_markdown(blocks, md_out)
    export_html(blocks, html_out)
    export_docx(blocks, docx_out)

    for p in (md_out, html_out, docx_out):
        print(f"[OK] Generado: {p} ({os.path.getsize(p):,} bytes)")


if __name__ == "__main__":
    main()

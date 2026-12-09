# **Informe Técnico de Aseguramiento de Calidad y Diseño del Plan de Pruebas Funcionales del Videojuego: Evaluación del Prototipo *****Sin Angustias***

**Miguel Ángel Murcia Yagüe**  
Aprendiz Evaluador QA  
Programa: Tecnólogo en Desarrollo de Videojuegos y Entornos Interactivos  
Servicio Nacional de Aprendizaje (SENA) – Centro de Formación  
Ficha de Caracterización: 3171050  
Guía de Aprendizaje 9 – Evidencia: GA9-38010-AA1-EV01 («Informe. Diseño del plan de pruebas de la funcionalidad del videojuego»)  
Instructor Técnico: Eddier Yair Liberato Cuenca  
Correo Institucional de Entrega: eliberato@sena.edu.co  
3 de diciembre de 2026  

---


## **1. Introducción**

En la ingeniería de videojuegos y entornos interactivos tridimensionales en tiempo real, el proceso de aseguramiento de la calidad (*Quality Assurance* o QA) y ejecución sistemática de pruebas de software (*software testing*) constituye un pilar técnico indispensable para certificar que la arquitectura programada cumpla simultáneamente con sus requisitos funcionales de diseño y con las restricciones deterministas de hardware. A diferencia del software administrativo convencional, un motor interactivo ejecuta un ciclo continuo por fotograma (*Game Loop*) en el que convergen lectura de periféricos de entrada, actualización lógica de componentes, detección discreta y continua de colisiones, planificación de rutas de agentes autónomos, mezcla espacial de audio y envío de comandos de dibujo (*Draw Calls*) a la unidad de procesamiento gráfico (GPU). Para preservar una experiencia fluida libre de microcortes (*stuttering*), la totalidad de estas operaciones debe resolverse dentro de una ventana estricta de 16,67 ms por cuadro (equivalente a 60 cuadros por segundo) o, como umbral mínimo admisible, de 33,33 ms por cuadro (30 cuadros por segundo).

El presente informe técnico formal desarrolla la evidencia **GA9-38010-AA1-EV01** («Informe. Diseño del plan de pruebas de la funcionalidad del videojuego»), correspondiente a la Guía de Aprendizaje 9 del programa *Tecnólogo en Desarrollo de Videojuegos y Entornos Interactivos* (Ficha 3171050) del Servicio Nacional de Aprendizaje (SENA). El documento es elaborado y suscrito de manera individual por el aprendiz evaluador **Miguel Ángel Murcia Yagüe**, aplicando un enfoque riguroso de auditoría técnica sobre el prototipo funcional *Sin Angustias* en Unity 2022.3.62f3 LTS. La metodología articula inspección estática de caja blanca sobre los scripts reales en C# del repositorio con el diseño de pruebas dinámicas de caja negra (*Happy Path*, casos de frontera y escenarios de estrés) e instrumentación diagnóstica mediante *Unity Profiler* y la Consola del editor.

Los objetivos específicos de este informe técnico son: (a) caracterizar la arquitectura modular, el flujo de escenas y los cinco subsistemas funcionales del prototipo evaluado; (b) definir un sistema verificable de métricas de *testing* de calidad, proceso y rendimiento sustentado teóricamente en el modelo de Federico Toledo (s.f.); (c) estructurar el diagnóstico técnico de consumo en las seis categorías exigidas (*Imágenes y Texturas*, *Audios*, *Animaciones*, *Mallas/Mesh*, *Scripts* y *Físicos*) manteniendo trazabilidad transparente entre parámetros auditados en código y mediciones en tiempo de ejecución; y (d) documentar los hallazgos mediante fichas técnicas de *Bug Report*, proponiendo soluciones concretas de ingeniería de software en C# y optimización en Universal Render Pipeline (URP). En la Figura 1 se ilustra el flujo metodológico aplicado durante la evaluación.


**Figura 1**  
*Flujo Metodológico de Aseguramiento de Calidad (QA) y Evaluación Técnica del Prototipo*

![Figura 1](docs_qa/assets/img/fig01_flujo_qa_evaluacion_cruzada.png)

*Nota.* Elaboración propia de Miguel Ángel Murcia Yagüe (2026). Representa las cuatro etapas secuenciales del protocolo de auditoría funcional, perfilamiento instrumental y generación del informe técnico bajo el eje transversal de métricas de Toledo (s.f.).


## **2. Descripción del Prototipo Evaluado**

El artefacto de software auditado corresponde al prototipo tridimensional en primera persona denominado ***Sin Angustias*** (identificado internamente en `ProjectSettings.asset` con `productName: Sin Angustias` bajo la organización `DinamicCompany`). En el marco del ejercicio académico de verificación técnica (evaluación sobre repositorio base del proyecto formativo; *[Nota de trazabilidad: en caso de asignarse un ejecutable adicional de evaluación cruzada externa, los instrumentos, tablas y espacios de captura de este informe están parametrizados para registrar sus lecturas directas]*), el aprendiz **Miguel Ángel Murcia Yagüe** actúa en calidad de **Ingeniero / Aprendiz Evaluador de QA**.

A nivel narrativo y de diseño de niveles, *Sin Angustias* plantea una experiencia de exploración arqueológica, misterio y supervivencia inspirada en los vestigios monolíticos de San Agustín (Huila) y en la dualidad cosmogónica del Sol y la Luna. El bucle jugable se distribuye a través de tres escenas registradas en `EditorBuildSettings.asset`: (0) `Assets/_Scenes/MainMenú.unity`, que gestiona la interfaz inicial, la configuración persistente de audio maestro y el inicio de sesión de juego; (1) `Assets/_Scenes/Lvl 1.unity`, un entorno exterior de bosque andino con niebla lineal donde tras una cinemática panorámica (`IntroCutsceneController.cs`) el jugador dialoga con el guía explorador Remy (`NPCDialogueInteraction.cs`), asciende una estructura piramidal y activa una reliquia trampa (`PyramidTrapRelic.cs`) que deshabilita el colisionador de soporte, disparando la cinemática de caída vertical (`PitFallCutsceneController.cs`); y (2) `Assets/_Scenes/Lvl 2.unity`, un complejo subterráneo de catacumbas oscuras donde el jugador utiliza su linterna (tecla **F**), consulta inscripciones y recolecta tres reliquias ancestrales (`RelicType.Sol`, `RelicType.Luna` y `RelicType.Mezcla`) para restaurar el altar central (`AltarInteraction.cs`), deslizar la compuerta de roca (`DoorSlideController.cs`) y alcanzar el volumen de escape (`LevelTransitionTrigger.cs`) mientras evade a las momias guardianas (`EnemyIA.cs`).


### **Especificaciones del Motor y Arquitectura Observada**

La inspección directa de `Packages/manifest.json` y `ProjectSettings/` confirma que el proyecto opera sobre **Unity 2022.3.62f3 LTS** empleando *Universal Render Pipeline* (`com.unity.render-pipelines.universal` v14.0.12) y *Shader Graph* v14.0.12. El manejo de entradas combina *Unity Input System* v1.14.2 (archivo `Assets/PlayerControllerInput.inputactions` con el mapa `Player` y las acciones `move`, `sprint`, `camera` y `light` notificadas vía *Send Messages*) con el gestor clásico de entrada habilitado en modo dual (`activeInputHandler: 2 [Both]`). El sistema de cámaras se apoya en *Cinemachine* v2.10.3, la tipografía de interfaz en *TextMeshPro* v3.0.7 y la navegación autónoma en *AI Navigation* v1.1.7 (`NavMeshSurface` y `NavMeshAgent`). La base de código se compone de 19 scripts de tiempo de ejecución en `Assets/_Scripts/` y 12 herramientas de automatización en `Assets/Editor/`. La Figura 2 esquematiza la arquitectura integral observada y la Tabla 1 detalla el alcance técnico de los cinco subsistemas evaluados.


**Figura 2**  
*Arquitectura Modular de Escenas, Coordinación de Estado y Subsistemas del Prototipo Sin Angustias*

![Figura 2](docs_qa/assets/img/fig02_arquitectura_subsistemas_unity.png)

*Nota.* Elaboración propia de Miguel Ángel Murcia Yagüe a partir de la lectura íntegra de los archivos de escena, configuración de paquetes y scripts C# del repositorio.


**Tabla 1**  
*Caracterización Técnica de los Cinco Subsistemas Funcionales Evaluados en el Prototipo*

| Subsistema Evaluado | Scripts C# y Componentes Clave | Arquitectura y Comportamiento Observado en Código |
| --- | --- | --- |
| **1. Mecánicas de movimiento** | `PlayerController.cs`, `PlayerStamina.cs`, `CameraController.cs`, `Rigidbody`, `CinemachineVirtualCamera` | Locomoción 1.ª persona WASD normalizada (3,5 m/s caminata; 7,0 m/s sprint). Modelo de resistencia desacoplado por evento `Action<float, bool>` con agotamiento y cooldown (2,5 s). Cámara `CinemachinePOV` con límites verticales (-60° a 65°) y FOV dinámico (70° a 75°). |
| **2. Físicas y colisiones** | `Objects.cs`, `PyramidTrapRelic.cs`, `DoorSlideController.cs`, `LevelTransitionTrigger.cs`, `Collider` | Interacciones por `OnCollisionEnter` (etiquetas `SafeZone`, `Enemy`, `End`, `Floor` con rebote `ForceMode.Impulse`) y `OnTriggerEnter` (trampa piramidal, reliquias, altar y escape). Mezcla de primitivas y `MeshCollider`. |
| **3. Interfaz de usuario (UI)** | `StaminaBarUI.cs`, `RelicInventoryUI.cs`, `AltarInteraction.cs`, `NPCDialogueInteraction.cs`, `InteraccionHistoria.cs` | HUD sobre `Canvas` y `TextMeshProUGUI`: barra de estamina con interpolación cromática y `CanvasGroup`, inventario visual de 3 reliquias, diálogo secuencial con Remy (tecla E), lectura de historia y menús de pausa/opciones. |
| **4. Audio** | `PlayerController.cs` (2x `AudioSource`), `SuspenseAudioController.cs`, `DoorSlideController.cs`, `AudioListener` | Volumen maestro persistente en `PlayerPrefs` (`"MasterVolume"`). Pasos en bucle con cambio de `pitch` (1,0 / 1,35), SFX de linterna, recolección y cadena 3D (`spatialBlend = 1.0`). Pulso de suspenso en `Lvl 2` vía patrón Singleton (cooldown 28 s). |
| **5. Scripts y lógica / IA** | `GameManager.cs`, `EnemyIA.cs`, `RelicItem.cs`, `IntroCutsceneController.cs`, `PitFallCutsceneController.cs` | Coordinador global de puntaje (`objectScore`), spawn aleatorio Fisher-Yates (`InstansObjects`) y cinemáticas por prioridad de `VirtualCamera`. IA con `NavMeshAgent`, visión por `Physics.Raycast` (+1,5 m) y escalada agresiva en `objectScore == 3`. |

*Nota.* Elaboración propia. Todos los nombres de clases, métodos, propiedades y etiquetas corresponden exactamente al código fuente inspeccionado en Assets/_Scripts/.


## **3. Selección de Métricas de Testing**

Un plan profesional de aseguramiento de calidad requiere indicadores cuantitativos verificables que permitan evaluar tanto la madurez del producto como la efectividad del proceso de prueba. Para ello, la presente auditoría adopta el marco conceptual expuesto por Federico Toledo (s.f.) sobre métricas de *testing* de software. Según Toledo (s.f.), las métricas en pruebas deben seleccionarse con un propósito analítico claro —evitando indicadores vanidosos— para responder preguntas concretas sobre el estado de calidad del sistema, el alcance real cubierto por las pruebas ejecutadas y el comportamiento operacional bajo carga, facilitando la toma de decisiones informadas antes de liberar un entregable.


### **Definición Operacional y Formulación Matemática por Categoría**


#### ***a. Métricas de Calidad del Producto***

Evalúan la solidez interna del código C# y la estabilidad funcional percibida durante las sesiones de prueba. Se definen tres indicadores centrales: (1) **Densidad de Defectos (DD)**, calculada mediante la expresión *DD = N.º total de defectos confirmados / N.º total de scripts o módulos evaluados* (sobre una base de 19 scripts de juego en `Assets/_Scripts/`), fijando como meta de calidad un valor inferior o igual a 0,25 defectos graves por script; (2) **Severidad de Fallos**, escala ordinal de cuatro niveles que clasifica cada hallazgo en *Crítica* (cierre inesperado, bloqueo total de progresión o congelamiento de IA principal), *Alta* (fallo funcional importante en controles/pausa o caída severa bajo 30 FPS), *Media* (degradación moderada de rendimiento o inconsistencia visual/UI con alternativa funcional) y *Baja* (código muerto, advertencias menores o estilo); y (3) **Tasa de Resolución de Defectos (TR)**, expresada como *TR = (Defectos corregidos y reverificados / Defectos totales reportados) × 100 %*, con criterio de salida del 100 % para severidad Crítica y >= 85 % para severidad Alta.


#### ***b. Métricas de Proceso de Testing***

Miden la exhaustividad y rigor metodológico de la evaluación ejecutada: (1) **Cobertura de Pruebas Funcionales (CP)**, definida por la fórmula *CP = (Subsistemas y escenas verificados con casos de prueba / Total de subsistemas y escenas del MVP) × 100 %*, exigiendo el 100 % sobre los 5 subsistemas nucleares y las 3 escenas compiladas; y (2) **Índice de Ejecución de Escenarios (IE)**, dado por *IE = (Escenarios ejecutados [Happy Path + Frontera + Estrés] / Escenarios diseñados en el plan) × 100 %*, abarcando el recorrido completo de victoria, captura por momia, conmutación reiterada de pausa/opciones, límites de estamina y persecución simultánea.


#### ***c. Métricas de Rendimiento Computacional***

Cuantifican la eficiencia en tiempo real del motor Unity mediante instrumentación directa en *Unity Profiler*: (1) **Tasa de Cuadros por Segundo (FPS)**, relacionada inversamente con el tiempo de cuadro según *FPS = 1000 / Tiempo de Fotograma (ms)*, estableciendo una banda aceptable de 30 a 60 FPS; (2) **Tiempo de Fotograma de CPU (CPU Frame Time, ms) y Consumo de Memoria del Sistema (RAM / VRAM, MB)**, donde el hilo principal (`PlayerLoop`) no debe exceder 16,67 ms (meta 60 FPS) ni superar jamás 33,33 ms en picos de estrés, manteniendo estable la huella de *Total Reserved Memory* sin fugas progresivas (*memory leaks*); y (3) **Asignación Dinámica en el Recolector de Basura (GC Alloc, B/frame)**, cuyo umbral óptimo en métodos recurrentes (`Update`, `FixedUpdate`, `LateUpdate` y corrutinas cíclicas) es estrictamente **0 Bytes por fotograma** para evitar pausas abruptas de `GarbageCollector.Collect`. La Tabla 2 consolida la matriz métrica del plan.


**Tabla 2**  
*Matriz de Métricas de Testing Definidas para la Evaluación Técnica del Prototipo*

| Dimensión | Métrica Seleccionada | Expresión Matemática / Unidad | Criterio Objetivo de Aceptación | Estado Actual Registrado |
| --- | --- | --- | --- | --- |
| **Calidad** | Densidad de defectos (DD) | DD = Defectos / 19 scripts evaluados | <= 0,25 defectos graves/script (0 Críticos en entrega final) | 4 hallazgos estructurados en auditoría estática (DD = 0,21) |
| **Calidad** | Severidad de fallos | Escala: Crítica, Alta, Media, Baja | 0 Críticos; remediación prioritaria de Altos | 1 Crítico (IA), 2 Altos (Pausa / Física-Escena), 1 Medio (URP/GC) |
| **Calidad** | Tasa de resolución (TR) | TR = (Resueltos / Reportados) x 100 % | 100 % Críticos y >= 85 % Altos tras refactorización | 0 % aplicado (fase diagnóstica inicial; parches listos en Sec. 6) |
| **Proceso** | Cobertura funcional (CP) | CP = (Subsistemas auditados / 5) x 100 % | 100 % de los 5 subsistemas y 3 escenas | 100 % cubierto en inspección arquitectónica de código |
| **Proceso** | Escenarios evaluados (IE) | IE = (Casos probados / Diseñados) x 100 % | 100 % (Happy Path, Frontera y Estrés Lvl 2) | [PENDIENTE DE MEDICIÓN EN PROFILER / CAPTURA REAL] |
| **Rendimiento** | Cuadros por segundo (FPS) | FPS = 1000 / Frame Time (ms) | 30 FPS mínimo admisible; 60 FPS óptimo | [PENDIENTE DE MEDICIÓN EN PROFILER / CAPTURA REAL] |
| **Rendimiento** | CPU Frame Time y Memoria | Milisegundos (ms) / Megabytes (MB) | <= 16,67 ms (meta) | < 33,33 ms (límite) | [PENDIENTE DE MEDICIÓN EN PROFILER / CAPTURA REAL] |
| **Rendimiento** | Memoria dinámica (GC Alloc) | Bytes asignados en Managed Heap / frame | 0 B/frame en bucle principal de juego | Asignación recurrente detectada en código (IntermitentL / Find) |

*Nota.* Fundamentado en la clasificación de métricas de testing de Toledo (s.f.). Los valores en vivo de ejecución quedan honestamente señalados para registro instrumental directo en Unity Profiler.


## **4. Análisis de Rendimiento con Unity Profiler y Clasificación de Consumo**

El análisis de rendimiento articula la auditoría técnica de activos, materiales, configuraciones de escena y complejidad algorítmica del repositorio con el protocolo de captura en **Unity Profiler** (`Window > Analysis > Profiler`). Respetando el principio de rigor e integridad científica del informe, no se inventan lecturas numéricas ficticias de hardware: los parámetros estáticos verificables se extraen directamente del proyecto, mientras que las casillas de telemetría empírica en vivo quedan explícitamente marcadas como `[PENDIENTE DE MEDICIÓN EN PROFILER / CAPTURA REAL]` para su diligenciamiento o contraste al ejecutar Play Mode en `Lvl 1.unity` y `Lvl 2.unity`. A continuación se expone la evaluación técnica en las seis categorías obligatorias.


#### ***4.1. Imágenes y Texturas***

El repositorio integra múltiples paquetes de activos tridimensionales de terceros (`Assets/Hodaart/StylizedCharacterCollection1`, `Assets/Fantasy Forest Environment Free Sample`, `Assets/Medieval props`, `Assets/Mine` y `Assets/Korea_TreasureProps`) cuyas hojas de textura PBR (*Albedo/BaseMap* y *NormalMap*) alcanzan resoluciones nativas de **2048 × 2048 píxeles**. Gracias a las herramientas `SetupURPMigration.cs` y `MigrateMedievalPropsMaterials.cs`, los materiales fueron migrados del shader *Standard* al shader compatible con SRP Batcher `Universal Render Pipeline/Lit` (y `Shader Graphs/Viento` con *Alpha Clipping* `_Cutoff = 0.4` para el follaje del bosque). Sin embargo, los elementos bidimensionales de interfaz gráfica (paneles de diálogo, aviso de interacción, barra de estamina e inventario de reliquias) operan como imágenes independientes sin consolidación en un `Sprite Atlas`, y varios mapas 2K empleados en objetos secundarios dentro de la penumbra de las catacumbas conservan resoluciones superiores a las perceptualmente necesarias en VRAM. Lectura en vivo de *Texture Memory*: `[PENDIENTE DE MEDICIÓN EN PROFILER / CAPTURA REAL]`.


#### ***4.2. Audios***

La inspección de `Assets/_Music/` y del automatizador `SetupAudioSystem.cs` revela siete pistas principales en formato `.mp3`: música/ambiente continuo (`ambiente_level1.mp3` con `loop = true`, `spatialBlend = 0f`), pulsos de tensión (`Ambiente_suspenso.mp3` administrado por `SuspenseAudioController.cs` con `minCooldown = 28f` e intervalos aleatorios de 30 a 45 s), pasos diferenciados por superficie (`Pasos en pasto (Nivel 1).mp3` y `Pasos en cueva (Nivel 2).mp3`), conmutación de linterna (`Linterna_.mp3`), sonido de recolección y arrastre posicional 3D de puerta (`Cadena_arrastrandose.mp3` con `spatialBlend = 1.0f`, `maxDistance = 35f`). El diseño arquitectónico de audio es limpio y eficiente en uso de voces simultáneas; la principal recomendación preventiva consiste en verificar en el importador que los clips ambientales extensos empleen `Load Type = Streaming` (Vorbis) para no descomprimir tramas largas en memoria RAM al iniciar la escena, reservando `Decompress On Load` (ADPCM) para los efectos inmediatos de pasos y linterna.


#### ***4.3. Animaciones***

El personaje principal (compuesto de cinco mallas estilizadas de bajo poligonaje: entre 4.326 y 7.754 vértices por variante según documentación técnica del paquete) y el prefab `Enemy.prefab` utilizan `Animator` con máquinas de estados. En `PlayerController.Animations()` se suaviza el parámetro flotante `"Velocidad"` mediante `Mathf.MoveTowards` y se actualizan `"Light"` y `"Dead"`, mientras que `CameraController.LateUpdate()` rota proceduralmente el hueso `RightArm` en proporción `pitch * 0.6f` después de la evaluación del `Animator`. En `EnemyIA.cs` se conmutan los parámetros `"Runing"`, `"Up"`, `"Walk"` y `"Dead"`. Aunque la carga esqueletal es baja, ambos scripts invocan `anim.SetFloat` y `anim.SetBool` pasando cadenas literales de texto en cada fotograma en lugar de identificadores enteros precalculados con `Animator.StringToHash`.


#### ***4.4. Mallas (Mesh) e Iluminación URP***

En `Lvl 1.unity`, la carga geométrica proviene del componente `Terrain` (con material `TerrainLit.mat`), instancias masivas de árboles con recorte alfa de doble cara y la estructura piramidal, amortiguados visual y computacionalmente por niebla lineal (`30 m – 160 m`) y una única luz direccional con sombras suaves (`shadowStrength = 0.72`). En `Lvl 2.unity`, las catacumbas emplean niebla exponencial cuadrada (`fogDensity = 0.022`) e iluminación ambiental `Trilight` tenue. El script de saneamiento `SetupLightingFix.cs` desactivó sombras costosas en todas las `Point Lights` (`LightShadows.None`) y deshabilitó *Baked GI* huérfano; no obstante, la coexistencia de luces puntuales en tiempo real sobre las tres reliquias (`GlowLight`), los tres pedestales (`PedestalGlow`), la luz de cercanía de cámara y el `Spot Light` de la linterna obliga al renderizador *Forward* de URP a evaluar múltiples fuentes dinámicas por malla. Conteo real de *Batches / SetPass Calls / Triángulos* en vista de cámara: `[PENDIENTE DE MEDICIÓN EN PROFILER / CAPTURA REAL]`.


#### ***4.5. Scripts (Lógica C# y Uso de CPU)***

Esta categoría concentra la criticidad más alta del diagnóstico. Primero, en `EnemyIA.cs` se ejecutan en cada `Update()` dos llamadas redundantes a `Vector3.Distance`, un lanzamiento continuo de `Physics.Raycast` sin `LayerMask` (cuyo alcance sube de 10 m a 40 m cuando `objectScore == 3`) y una actualización incondicional de `agente.SetDestination(jugador.position)`. Segundo, existe un defecto funcional bloqueante en `EnemyIA.cs` (líneas 93–97 y 204–208): al activarse `walkUp = true` (a los 30 s de partida o al reunir las 3 reliquias), el código fija `agente.isStopped = true` y `agente.ResetPath()`, pero al concluir `StateStop()` tras 7,5 s nunca restablece `agente.isStopped = false`, paralizando permanentemente a la momia. Tercero, `StaminaBarUI.cs` invoca `UpdateVisuals()` tanto por evento como en cada `Update()`, mientras que `PlayerStamina.cs` dispara `OnStaminaUpdated?.Invoke` todos los cuadros incluso sin cambios. Cuarto, `IntermitentL.cs` aloja basura gestionada (`new WaitForSeconds`) dentro de un bucle `while (true)`, y varios scripts acoplan referencias críticas mediante `GameObject.Find("Game Manager")` y `FindObjectOfType`.


#### ***4.6. Físicos (Motor PhysX y Colisionadores)***

En el subsistema físico se identificaron tres aspectos técnicos relevantes: (1) `PlayerController.Move()` asigna directamente `rb.velocity = new Vector3(...)` dentro de `Update()` (frecuencia variable dependiente de FPS) en lugar de `FixedUpdate()` (paso fijo determinista de simulación física); (2) aunque herramientas como `SetupFase5.cs` y `SetupPyramidRamp.cs` sustituyeron acertadamente colisionadores de malla en las reliquias y en la rampa de la pirámide por primitivas (`SphereCollider` y `BoxCollider`), los módulos arquitectónicos de cuevas y rocas mantienen `MeshCollider` estáticos contra los cuales impactan los `Physics.Raycast` por fotograma de la IA sin `LayerMask`; y (3) los volúmenes disparadores del altar (`BoxCollider` 7 × 3,5 × 7 m), diálogo de Remy (`SphereCollider` radio 3,2 m) y escape operan de forma ligera y correcta. Las Figuras 3 y 4 y la Tabla 3 sintetizan el análisis de rendimiento.


**Figura 3**  
*Presupuestos de Tiempo de Cuadro, Reducción Teórica de Raycasts en EnemyIA.cs y Matriz de los Seis Subgrupos*

![Figura 3](docs_qa/assets/img/fig03_graficos_metricas_rendimiento.png)

*Nota.* Gráfico técnico generado a partir de los umbrales estándar de tiempo real (16,67 ms / 33,33 ms) y de los valores exactos programados en Assets/_Scripts/EnemyIA.cs. Las lecturas empíricas de FPS/ms en máquina de prueba se mantienen rotuladas como pendientes de captura real.


**Figura 4**  
*Esquema Guía de Puntos de Control para Captura en Unity Profiler (Escena Lvl 2.unity)*

![Figura 4](docs_qa/assets/img/fig04_mockup_unity_profiler_guia.png)

*Nota.* [ILUSTRACIÓN / GRÁFICO GENERADO — REEMPLAZAR O ACOMPAÑAR CON CAPTURA REAL DE UNITY SI APLICA]. Esquema didáctico diseñado para orientar la toma de evidencia empírica en Window > Analysis > Profiler durante la persecución activa de momias guardianas en Lvl 2.


**Tabla 3**  
*Tabla Resumen de Diagnóstico Técnico de Consumo por Subsistema en Unity Profiler*

| Categoría / Subsistema | Clasificación de Estado | Diagnóstico Técnico Breve |
| --- | --- | --- |
| **1. Imágenes y Texturas** | **Advertencia** | Materiales 3D correctamente migrados a URP/Lit, pero ausencia de Sprite Atlas para la interfaz HUD/pop-ups y texturas 2048x2048 redimensionables en utilería menor. |
| **2. Audios** | **Óptimo** | Arquitectura limpia con canales separados (pasos, SFX, suspenso con cooldown de 28 s y puerta 3D); se sugiere asegurar Streaming (Vorbis) en clips largos de ambiente. |
| **3. Animaciones** | **Óptimo** | Mallas estilizadas de bajo poligonaje y transiciones suaves; optimizable sustituyendo cadenas literales en SetFloat/SetBool por hashes enteros (Animator.StringToHash). |
| **4. Mallas / Mesh (URP)** | **Advertencia** | Buen uso de niebla, Trilight y desactivación de sombras en Point Lights, pero la acumulación de luces puntuales Realtime + linterna incrementa pases en Forward URP. |
| **5. Scripts (C#)** | **Crítico** | Raycast y doble distancia cada frame en EnemyIA.cs, parálisis permanente de NavMeshAgent (isStopped), bug de pausa con Escape en GameManager y GC Alloc en corrutinas. |
| **6. Físicos (PhysX)** | **Advertencia** | Triggers primitivos bien dimensionados, pero manipulación directa de rb.velocity en Update() y evaluación de Raycasts sin LayerMask sobre MeshColliders de cuevas. |

*Nota.* Escala de valoración QA: Óptimo (comportamiento eficiente sin impacto negativo), Advertencia (oportunidad clara de optimización preventiva) y Crítico (defecto funcional o cuello de botella prioritario).


## **5. Registro y Análisis de Fallos y Errores**

Como resultado de la inspección exhaustiva línea por línea sobre los scripts de `Assets/_Scripts/` y la revisión de activos del proyecto, se documentan cuatro fichas técnicas formales de hallazgos (*Bug Reports*) en las Tablas 4 a 7, seguidas del protocolo y matriz de verificación de incidencias en la Consola de Unity (`Window > General > Console`).


### **5.1. Ficha Técnica de Hallazgo N.º 01 (IA y Consultas Físicas)**


**Tabla 4**  
*Ficha Técnica de Bug Report N.º 01: Consultas Raycast por Fotograma y Parálisis de NavMeshAgent en EnemyIA.cs*

| Campo Técnico de Auditoría | Descripción Verificada en el Prototipo |
| --- | --- |
| **Elemento / Script afectado** | `Assets/_Scripts/EnemyIA.cs` (métodos `Update()` líneas 41–98, `PuedoVerAlJugador()` líneas 150–175 y corrutinas `StateAnim()` / `StateStop()` líneas 195–208). |
| **Comportamiento en Profiler / Ejecución** | Sobrecarga continua en `ScriptRunBehaviourUpdate` por invocaciones redundantes de física y navegación en cada frame, sumada a la detención irreversible del enemigo tras 30 s de juego o al recolectar las 3 reliquias (`objectScore == 3`). Medición en ms: `[PENDIENTE DE MEDICIÓN EN PROFILER / CAPTURA REAL]`. |
| **Clasificación de consumo** | **Crítico** — Categorías: *Scripts (CPU)* y *Físicos (PhysX)*. Severidad funcional: Crítica. |
| **Métricas asociadas** | CPU Frame Time (ms), FPS en `Lvl 2`, Densidad de Defectos y Severidad Funcional. |
| **Diagnóstico (Síntoma → Causa)** | Síntoma: alto número de llamadas por segundo en persecución y congelamiento total de la momia tras erguirse. → Causa raíz: (1) `Vector3.Distance` se calcula dos veces por frame y `Physics.Raycast` se lanza cada fotograma sin `LayerMask` hasta 40 m; (2) los bloques de escalada en líneas 73–84 y 86–92 se pisan mutuamente y la línea 86 omite `gameManager != null`; (3) cuando `walkUp == true` se asigna `agente.isStopped = true`, pero `StateStop()` solo ejecuta `walkUp = false` sin revertir `agente.isStopped = false`. |
| **Recomendación técnica** | Restaurar `agente.isStopped = false;` dentro de `StateStop()`; trasladar la detección visual y `SetDestination` a una corrutina cada 0,15 s con `WaitForSeconds` cacheado; usar `sqrMagnitude` y añadir `LayerMask` al `Raycast`. |

*Nota.* Hallazgo confirmado mediante auditoría estática directa del archivo Assets/_Scripts/EnemyIA.cs.


### **5.2. Ficha Técnica de Hallazgo N.º 02 (Flujo de Pausa, Acoplamiento y Memoria)**


**Tabla 5**  
*Ficha Técnica de Bug Report N.º 02: Anulación de Pausa con Escape, Acoplamiento por Nombre e Instanciación Dinámica*

| Campo Técnico de Auditoría | Descripción Verificada en el Prototipo |
| --- | --- |
| **Elemento / Script afectado** | `Assets/_Scripts/GameManager.cs` (`MenuPause()` líneas 98–115, `Update()` líneas 62–67, `InstansObjects()`), `Objects.cs` y `RelicItem.cs`. |
| **Comportamiento en Profiler / Consola** | Al pulsar `Escape` cuando `menuOff == false` y `lvl1 == false`, el menú de pausa no se muestra. Riesgo directo de `NullReferenceException` en Consola si faltan referencias públicas (`pause`, `options`, `end`, `lightF`) y picos puntuales de `GC Alloc` al instanciar/destruir objetos. |
| **Clasificación de consumo** | **Advertencia / Severidad Alta** — Categoría: *Scripts y Gestión de Estado / UI*. |
| **Métricas asociadas** | Severidad de Fallos (Alta), Tasa de Resolución, GC Alloc puntual (KB) y Estabilidad de Consola (0 Errors). |
| **Diagnóstico (Síntoma → Causa)** | Síntoma: la tecla `Escape` falla al pausar la partida y el código es vulnerable ante renombrados en la jerarquía. → Causa raíz: (1) en `MenuPause()`, dos sentencias `if` independientes evalúan `Input.GetKeyDown(KeyCode.Escape)` en el mismo fotograma: la primera activa la pausa (`Time.timeScale = 0`) y la segunda la desactiva inmediatamente (`Time.timeScale = 1`); (2) `PlayerController`, `EnemyIA` y `Objects` usan `GameObject.Find("Game Manager")` sin verificar nulidad; (3) uso de `Instantiate` / `Destroy` sin *Object Pooling*. |
| **Recomendación técnica** | Unificar `MenuPause()` mediante un estado booleano `isPaused` con estructura `if / else if` y validaciones `if (pause != null)`; implementar `GameManager.Instance` o referencias `[SerializeField] private`; y aplicar *Object Pooling* para coleccionables e instancias repetibles. |

*Nota.* Hallazgo verificado en las líneas 62–115 de GameManager.cs, línea 35 de PlayerController.cs y línea 14 de Objects.cs.


### **5.3. Ficha Técnica de Hallazgo N.º 03 (GC Alloc en Corrutinas, Luces URP y UI)**


**Tabla 6**  
*Ficha Técnica de Bug Report N.º 03: Asignación Continua de Basura en IntermitentL.cs y Lotes de Renderizado URP*

| Campo Técnico de Auditoría | Descripción Verificada en el Prototipo |
| --- | --- |
| **Elemento / Script afectado** | `Assets/_Scripts/IntermitentL.cs` (`CicloParpadeo()` líneas 19–30), `StaminaBarUI.cs` (`Update()` líneas 75–82), luces puntuales de `Lvl 2` y texturas de `Canvas`. |
| **Comportamiento en Profiler / Ejecución** | Generación ininterrumpida de asignaciones en `GC Alloc` (entre 5 y 20 objetos `WaitForSeconds` por segundo por lámpara activa), actualización visual redundante por fotograma en UI de estamina e incremento de `Batches` por luces puntuales dinámicas concurrentes. |
| **Clasificación de consumo** | **Advertencia** — Categorías: *Scripts (GC Alloc)*, *Mallas/Renderizado URP* e *Imágenes y Texturas*. |
| **Métricas asociadas** | GC Alloc (B/frame), Batches / SetPass Calls y VRAM de texturas. |
| **Diagnóstico (Síntoma → Causa)** | Síntoma: presión innecesaria sobre el recolector de basura y fragmentación de lotes de dibujado. → Causa raíz: (1) `IntermitentL.cs` instancia `new WaitForSeconds(tiempoAleatorio)` en cada giro de `while (true)`; (2) `StaminaBarUI.Update()` recalcula colores y alfa todos los cuadros aunque ya está suscrita al evento `OnStaminaUpdated` (y si no halla al jugador ejecuta `FindGameObjectWithTag` cada frame); (3) sprites de interfaz no agrupados en `Sprite Atlas`. |
| **Recomendación técnica** | Sustituir la corrutina de `IntermitentL.cs` por un temporizador escalar en `Update()` con `Time.deltaTime` (0 B GC Alloc); invocar `OnStaminaUpdated` únicamente ante deltas reales; empaquetar UI en un `Sprite Atlas` sin Mipmaps y emplear *Baked Lightmaps* para luces estáticas. |

*Nota.* El propio script de soporte SetupLightingFix.cs evidencia que IntermitentL requirió remoción en escenas por impacto lumínico; si se reutiliza, debe refactorizarse sin asignaciones en Heap.


### **5.4. Ficha Técnica de Hallazgo N.º 04 (Física en Update, Transición de Escena y Codificación)**


**Tabla 7**  
*Ficha Técnica de Bug Report N.º 04: Desincronización de Rigidbody en Update(), Carga de Escena '0' y Serialización*

| Campo Técnico de Auditoría | Descripción Verificada en el Prototipo |
| --- | --- |
| **Elemento / Script afectado** | `PlayerController.cs` (`Move()` línea 90 y `OnTriggerEnter()` líneas 170–178), `LevelTransitionTrigger.cs` (líneas 19–27), `CameraController.cs` (`WaitsecondsCam()`) e `InteraccionHistoria.cs`. |
| **Comportamiento en Profiler / Consola** | Dependencia del movimiento físico respecto a la tasa de FPS; error en Consola (`Scene '0' couldn't be loaded`) si se configura `targetSceneName = "0"`; posible `NullReferenceException` a los 4 s en `CameraController` si `stamina` es nulo; y caracteres corruptos (`ANSI 0xED/0xF3`) en textos por defecto de `InteraccionHistoria.cs`. |
| **Clasificación de consumo** | **Advertencia / Severidad Alta** — Categorías: *Físicos* y *Scripts / Integridad de Activos*. |
| **Métricas asociadas** | Estabilidad de `PhysicsFixedUpdate`, Densidad de Defectos y Trazabilidad de Consola. |
| **Diagnóstico (Síntoma → Causa)** | Síntoma: vibración leve de cámara/física a FPS variables y fallos potenciales en bordes de transición. → Causa raíz: (1) `rb.velocity` se modifica en `Update()` en vez de `FixedUpdate()`; (2) `LevelTransitionTrigger` compara `targetSceneName == "0"` pero luego invoca `SceneManager.LoadScene("0")` por nombre en lugar del índice entero `0`; (3) `PlayerController.OnTriggerEnter` con etiqueta `End` libera el cursor pero olvida llamar a `LoadScene(0)`; (4) `InteraccionHistoria.cs` está codificado en Windows-1252 en vez de UTF-8 y `Lvl 2.unity` está serializada en binario. |
| **Recomendación técnica** | Separar lectura de input (`Update`) y aplicación de `rb.velocity` (`FixedUpdate`); usar `int.TryParse` en `LevelTransitionTrigger`; proteger `if (stamina != null)` en `CameraController`; convertir `InteraccionHistoria.cs` a UTF-8 y re-guardar `Lvl 2.unity` en modo texto (`Force Text`). |

*Nota.* Verificado directamente sobre los archivos fuente y cabeceras de serialización del repositorio.


### **5.5. Auditoría de Incidencias en la Consola de Unity (Logs, Warnings y Errors)**

Para completar la trazabilidad de la Sección 5, se auditó el catálogo de mensajes emitidos hacia `Window > General > Console` tanto en código de ejecución como en escenarios límite. La Tabla 8 clasifica las trazas informativas nominales, las advertencias técnicas y los errores potenciales que deben verificarse en vivo durante la captura de la Figura 5.


**Tabla 8**  
*Registro de Trazas e Incidencias Auditadas para la Consola de Unity (Window > General > Console)*

| Tipo en Consola | Origen (Script : Línea) | Mensaje o Excepción Asociada | Condición de Disparo y Estado |
| --- | --- | --- | --- |
| **Log (Info)** | `PyramidTrapRelic.cs:45` | `[PyramidTrapRelic] Relic collected! Triggering pyramid trap.` | Nominal al tocar la reliquia trampa en la cima de la pirámide (Lvl 1). |
| **Log (Info)** | `RelicItem.cs:51` / `RelicInventoryUI.cs:66` | `[RelicInventoryUI] Reliquia registrada: {type}. Progreso: {total}/3.` | Nominal al recolectar cada una de las 3 reliquias en catacumbas (Lvl 2). |
| **Log (Info)** | `AltarInteraction.cs:104` / `DoorSlideController.cs:65` | `[AltarInteraction] ¡Puerta de salida en Caver (1) desbloqueada!` | Nominal al entrar al trigger del altar con HasAllRelics == true. |
| **Warning** | `InteraccionHistoria.cs` / `Lvl 2.unity` | Caracteres ANSI no UTF-8 en cadenas serializadas / escena binaria. | Detectado en auditoría estática; revisar avisos de importación en Consola. |
| **Error (Riesgo)** | `GameManager.cs:105` / `CameraController.cs:176` | `NullReferenceException: Object reference not set to an instance...` | Si se pulsa P/Esc en escena sin panel pause o si stamina es null tras 4 s. Verificación en vivo: `[PENDIENTE DE CAPTURA REAL]`. |

*Nota.* Elaboración propia a partir de todas las instrucciones Debug.Log y puntos de desreferenciación sin guardia en Assets/_Scripts/.


**Figura 5**  
*Esquema Guía para Captura y Verificación de Incidencias en la Consola de Unity*

![Figura 5](docs_qa/assets/img/fig05_mockup_unity_console_guia.png)

*Nota.* [ILUSTRACIÓN / GRÁFICO GENERADO — REEMPLAZAR O ACOMPAÑAR CON CAPTURA REAL DE UNITY SI APLICA]. Guía visual de verificación de contadores de Logs, Warnings y Errors en Window > General > Console durante la ejecución del plan de pruebas.


## **6. Recomendaciones Técnicas de Optimización**

Con el propósito de transformar los hallazgos anteriores en mejoras directamente implementables sobre *Sin Angustias*, se detallan a continuación las soluciones arquitectónicas y de optimización en Unity 2022.3 LTS. La Figura 6 contrasta visualmente la arquitectura actual frente a la arquitectura optimizada propuesta.


**Figura 6**  
*Comparación Arquitectónica de Optimización: Estado Actual frente a Object Pooling, Visión Escalonada y Cero GC Alloc*

![Figura 6](docs_qa/assets/img/fig06_diagrama_optimizacion_pooling_raycast.png)

*Nota.* Elaboración propia de Miguel Ángel Murcia Yagüe (2026). Sintetiza el paso desde un esquema con instanciación/destrucción dinámica y consultas por frame hacia patrones de memoria preasignada y física determinista.


### **6.1. Implementación de Object Pooling frente a Instanciación y Destrucción Dinámica**

En `GameManager.InstansObjects()`, `Objects.cs` y `RelicItem.cs`, el ciclo basado en `Instantiate(...)` y `Destroy(gameObject)` reserva y libera bloques en el *Managed Heap* durante la sesión de juego. Para proyectos escalables o niveles con múltiples elementos recolectables, trampas o enemigos reutilizables, se recomienda implementar un gestor ligero de **Object Pooling** basado en `Queue<GameObject>` que pre-instancie los objetos en `Awake()` y simplemente alterne `gameObject.SetActive(true / false)`, reduciendo a **0 B** las asignaciones de memoria en tiempo de juego:


**Patrón recomendado de Object Pooling en C# para coleccionables o agentes reutilizables**

```csharp
using System.Collections.Generic;
using UnityEngine;

public class SimpleObjectPool : MonoBehaviour
{
    [SerializeField] private GameObject prefab;
    [SerializeField] private int initialSize = 6;
    private readonly Queue<GameObject> pool = new Queue<GameObject>();

    private void Awake()
    {
        for (int i = 0; i < initialSize; i++)
        {
            GameObject obj = Instantiate(prefab, transform);
            obj.SetActive(false);
            pool.Enqueue(obj);
        }
    }

    public GameObject Get(Vector3 position, Quaternion rotation)
    {
        GameObject obj = pool.Count > 0 ? pool.Dequeue() : Instantiate(prefab, transform);
        obj.transform.SetPositionAndRotation(position, rotation);
        obj.SetActive(true);
        return obj;
    }

    public void Release(GameObject obj)
    {
        obj.SetActive(false);
        pool.Enqueue(obj);
    }
}
```


### **6.2. Refactorización de EnemyIA.cs, Eliminación de GC Alloc y Validación de Referencias**

Para resolver el Hallazgo Crítico N.º 01 y eliminar microasignaciones en corrutinas, se deben aplicar cuatro ajustes inmediatos en el código C#: (a) cachear una única instancia inmutable `private readonly WaitForSeconds waitVision = new WaitForSeconds(0.15f);` en `EnemyIA.cs` para evaluar `PuedoVerAlJugador()` solo 6,7 veces por segundo (reducción del 88,9 % frente a 60 Hz); (b) reemplazar `Vector3.Distance` por `sqrMagnitude` y añadir un parámetro `[SerializeField] private LayerMask visionLayers;` al `Physics.Raycast`; (c) incluir `agente.isStopped = false;` al finalizar `StateStop()`; y (d) sustituir el bucle con `new WaitForSeconds` de `IntermitentL.cs` por un acumulador flotante en `Update()`, además de corregir el doble condicional de `Escape` en `GameManager.MenuPause()`:


**Corrección puntual en EnemyIA.StateStop() e IntermitentL sin asignaciones GC Alloc**

```csharp
// 1. En EnemyIA.cs: restaurar movimiento del NavMeshAgent al concluir walkUp
private IEnumerator StateStop()
{
    yield return waitWalkUp; // readonly WaitForSeconds(7.5f) cacheado
    walkUp = false;
    if (agente != null && agente.isOnNavMesh)
    {
        agente.isStopped = false;
    }
}

// 2. En IntermitentL.cs: parpadeo atmosférico con 0 Bytes de GC Alloc
private float timerParpadeo;
private void Update()
{
    timerParpadeo -= Time.deltaTime;
    if (timerParpadeo <= 0f && luz != null)
    {
        luz.enabled = !luz.enabled;
        timerParpadeo = Random.Range(esperaMinima, esperaMaxima);
    }
}
```


### **6.3. Sincronización Física en FixedUpdate, Colisionadores Primitivos y Optimización URP**

En `PlayerController.cs`, la captura del vector `inputMove` y las animaciones deben permanecer en `Update()`, pero el cálculo y asignación de `rb.velocity` debe trasladarse a `FixedUpdate()` activando `Rigidbody.interpolation = RigidbodyInterpolation.Interpolate` en el prefab del jugador. En las catacumbas (`Lvl 2`), conviene reemplazar los `MeshCollider` de muros rectos y columnas por cajas y cápsulas primitivas (`BoxCollider` / `CapsuleCollider`) y depurar la matriz *Layer Collision Matrix* en `Project Settings > Physics`. Finalmente, en el pipeline gráfico URP se recomienda: (a) crear un `Sprite Atlas` para todos los paneles del HUD con `Generate Mip Maps = false`; (b) limitar a `1024 px` (compresión BC7/DXT5) las texturas de props pequeños de cueva; y (c) consolidar el horneado de *Occlusion Culling* y *Baked Lightmaps* para la iluminación ambiental estática, dejando como única luz 100 % dinámica el `Spot Light` de la linterna. La Tabla 9 resume la hoja de ruta técnica.


**Tabla 9**  
*Hoja de Ruta Priorizada de Optimización e Ingeniería de Software para el Prototipo*

| Prioridad | Área / Script | Intervención Técnica Concreta | Beneficio Cuantitativo / Funcional |
| --- | --- | --- | --- |
| **Crítica (P0)** | `EnemyIA.cs` | Añadir `agente.isStopped = false` en `StateStop()`, visión cada 0,15 s cacheada, `sqrMagnitude` y `LayerMask`. | Restaura 100 % la persecución post-transformación y reduce ~89 % los Raycasts. |
| **Alta (P1)** | `GameManager.cs` / UI | Refactorizar `MenuPause()` con `if / else if` sobre estado `isPaused`, guardias `null` y eliminar `GameObject.Find`. | Corrige el fallo de la tecla Escape y elimina riesgos de NullReferenceException. |
| **Alta (P1)** | `PlayerController.cs` / Escenas | Mover `rb.velocity` a `FixedUpdate()`, corregir `LoadScene("0")`, pasar `InteraccionHistoria.cs` a UTF-8 y `Lvl 2` a YAML. | Movimiento independiente de FPS, transiciones seguras y control de versiones limpio. |
| **Media (P2)** | Memoria y *Object Pooling* | Implementar `SimpleObjectPool` para objetos dinámicos y temporizador `Time.deltaTime` en `IntermitentL.cs`. | 0 Bytes de GC Alloc por fotograma en bucles recurrentes. |
| **Media (P2)** | Gráficos URP, Texturas y Audio | Empaquetar UI en `Sprite Atlas` sin Mipmaps, `BoxColliders` en cuevas, *Lightmaps* y `Streaming` en música larga. | Menor número de Batches, menor huella RAM/VRAM y estabilidad a 60 FPS. |

*Nota.* Priorización definida por severidad funcional e impacto directo sobre el presupuesto de 16,67 ms por cuadro.


## **7. Conclusiones**

El diseño y aplicación del plan de pruebas funcionales y de auditoría arquitectónica sobre el prototipo *Sin Angustias* permiten establecer, desde una valoración cualitativa, que el videojuego exhibe una estructura modular clara y una integración sobresaliente de tecnologías modernas del ecosistema **Unity 2022.3.62f3 LTS** (*Universal Render Pipeline*, *Cinemachine*, *Input System*, *TextMeshPro* y *AI Navigation*). Destacan positivamente prácticas ya incorporadas en determinados módulos, tales como el desacoplamiento mediante eventos C# (`event Action<float, bool>`) entre `PlayerStamina.cs` y `StaminaBarUI.cs`, el control de tiempos de recarga sonora con patrón Singleton en `SuspenseAudioController.cs` y los scripts de automatización de Editor que estandarizaron materiales URP y eliminaron sombras puntuales costosas.

Desde una perspectiva cuantitativa y diagnóstica alineada con las métricas de Toledo (s.f.), se cubrió el **100 % de los cinco subsistemas funcionales** y las tres escenas compiladas, identificando con precisión quirúrgica cuatro hallazgos técnicos sobre 19 scripts evaluados (**DD = 0,21**). La detección temprana del bloqueo lógico de `agente.isStopped` y la sobrecarga de `Physics.Raycast` por fotograma en `EnemyIA.cs`, así como la colisión condicional de la tecla `Escape` en `GameManager.MenuPause()` y las asignaciones evitables de `GC Alloc`, demuestra la importancia crítica de combinar revisión de código con perfilamiento instrumental en *Unity Profiler*. Una vez ejecutadas las capturas empíricas finales en Play Mode y aplicadas las refactorizaciones de prioridad P0 y P1 documentadas en la Sección 6, el prototipo *Sin Angustias* quedará en condiciones técnicas óptimas para garantizar una experiencia fluida, libre de excepciones y sostenida en la meta de 30 a 60 FPS.


## **8. Referencias**

- American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7.ª ed.). https://doi.org/10.1037/0000165-000

- Servicio Nacional de Aprendizaje [SENA]. (2026). *Guía de aprendizaje 9: Fase de pruebas de la funcionalidad del videojuego – Evidencia GA9-38010-AA1-EV01 (Programa Tecnólogo en Desarrollo de Videojuegos y Entornos Interactivos, Ficha 3171050)*. SENA.

- Toledo, F. (s.f.). *Métricas de testing*. Federico Toledo – Software Testing & Performance. https://www.federico-toledo.com/metricas-de-testing/

- Unity Technologies. (2023a). *AI Navigation package manual: NavMeshSurface and NavMeshAgent (Version 1.1 – Unity 2022.3 LTS)*. Unity Documentation. https://docs.unity3d.com/Packages/com.unity.ai.navigation@1.1/manual/index.html

- Unity Technologies. (2023b). *Execution order of event functions and Physics best practices (FixedUpdate vs. Update)*. Unity 2022.3 LTS Manual. https://docs.unity3d.com/2022.3/Documentation/Manual/ExecutionOrder.html

- Unity Technologies. (2023c). *Memory management, Garbage Collector (GC Alloc) and Object Pooling in Unity*. Unity 2022.3 LTS Documentation. https://docs.unity3d.com/2022.3/Documentation/Manual/performance-managed-memory.html

- Unity Technologies. (2023d). *Profiler overview: Analyzing CPU Usage, Rendering, Memory and Physics (Unity 2022.3 LTS)*. Unity Documentation. https://docs.unity3d.com/2022.3/Documentation/Manual/Profiler.html

- Unity Technologies. (2023e). *Universal Render Pipeline (URP) optimization, SRP Batcher and Lighting modes (Version 14.0)*. Unity Documentation. https://docs.unity3d.com/Packages/com.unity.render-pipelines.universal@14.0/manual/index.html


### **Anexo Operativo: Lista de Verificación Previa al Envío y Datos de Entrega Oficial**

Antes de remitir el archivo PDF definitivo por los canales institucionales, verifique el cumplimiento de cada punto de control de calidad documental:

- [x] Portada formal bajo Norma APA (7.ª edición) firmada exclusivamente por Miguel Ángel Murcia Yagüe (Ficha 3171050).
- [x] Inclusión completa y en orden estricto de las 8 secciones exigidas en la evidencia GA9-38010-AA1-EV01.
- [x] Fundamentación explícita de las métricas de Calidad, Proceso y Rendimiento con sus fórmulas según Federico Toledo (s.f.).
- [x] Evaluación detallada de las 6 categorías de recursos en Unity Profiler (Imágenes/Texturas, Audios, Animaciones, Mallas/Mesh, Scripts y Físicos) más Tabla Resumen de Diagnóstico.
- [x] Cuatro fichas técnicas de Bug Report estructuradas con cadena causal (Síntoma -> Causa) y auditoría de Consola (Logs, Warnings y Errors).
- [x] Diagramas de flujo, arquitectura y optimización integrados con rotulación honesta en los esquemas guía.
- [ ] Opcional recomendado antes de enviar: ejecutar Play Mode en Lvl 1 y Lvl 2, anotar las cifras reales de FPS/ms en la Tabla 2 y acompañar o reemplazar las Figuras 4 y 5 con las capturas reales de Unity Profiler y Console.
- [x] Nomenclatura exacta del archivo PDF exportado: GA9-38010-AA1-MiguelAngelMurciaYague.pdf.

**Tabla 10**  
*Parámetros Oficiales de Nomenclatura y Envío del Entregable SENA*

| Parámetro Institucional | Valor Exacto Requerido para el Envío |
| --- | --- |
| **Aprendiz remitente** | Miguel Ángel Murcia Yagüe |
| **Programa y Ficha** | Tecnólogo en Desarrollo de Videojuegos y Entornos Interactivos – Ficha 3171050 |
| **Instructor destinatario** | Eddier Yair Liberato Cuenca |
| **Correo electrónico de entrega** | `eliberato@sena.edu.co` |
| **Asunto exacto del correo** | **ENTREGA GA9-38010-AA1-EV01 FICHA 3171050 Miguel Ángel Murcia Yagüe** |
| **Nombre del archivo adjunto** | `GA9-38010-AA1-MiguelAngelMurciaYague.pdf` |

*Nota.* Verifique que el archivo adjunto abra correctamente en cualquier visor PDF y conserve íntegras todas las tablas y figuras.

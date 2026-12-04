# Herramientas de Funplay Unity MCP

Catálogo completo de las **185 herramientas** disponibles en el servidor MCP `funplay-sin-angustias-pro` para este proyecto.

- **Paquete:** `com.gamebooom.unity.mcp` (`v0.7.10`)
- **Configuración (`UserSettings/FunplayMcpSettings.json`):** `enabled: true`, puerto `8765`, `toolExportProfile: "full"` (**185 herramientas** habilitadas, idénticas en `coreTools` y `fullTools`).
- **Nota:** Todas las herramientas están declaradas bajo demanda (*lazy-loaded*) en `funplay-sin-angustias-pro`. Las descripciones de este documento provienen directamente de las definiciones oficiales del paquete instalado y su configuración local (sin ejecutar llamadas en vivo contra Unity para generar este listado).

## Resumen por categoría

| Categoría | Cantidad | Enfoque principal |
|---|---:|---|
| `Animation` | 6 | Controladores, clips, estados y parámetros de `Animator` |
| `Asset` | 6 | Búsqueda, copia, renombrado, borrado y materiales |
| `AssetImport` | 2 | Lectura y modificación de `AssetImporter` (texturas, audio, modelos) |
| `Camera` | 4 | Proyección, planos de recorte, color de fondo y *culling mask* |
| `Code` | 3 | Creación, edición completa y parches de scripts C# |
| `Compilation` | 4 | Recompilación, espera, errores de compilación y recuperación de recarga |
| `ComponentBatch` | 3 | Añadir, copiar y pegar componentes en lote |
| `ComponentProperty` | 6 | Lectura y edición de propiedades en escena y prefabs |
| `EditorOperations` | 4 | Preparación duradera de Edit/Play Mode y control de operaciones |
| `EditorState` | 13 | Estado del editor, selección, ventanas, herramientas, tags y layers |
| `File` | 5 | Lectura, escritura, listado y búsqueda de archivos del proyecto |
| `GameObject` | 12 | Creación, borrado, duplicación, jerarquía, transforms y componentes |
| `Hierarchy` | 1 | Exploración en árbol de la jerarquía de escena |
| `InputSimulation` | 5 | Simulación de teclado, clics, arrastres y scroll en Play Mode |
| `Inspection` | 4 | Capacidades MCP, tipos del proyecto, render bindings y sprites UI |
| `Lighting` | 3 | Iluminación ambiental y horneado de lightmaps |
| `Material` | 2 | Lectura y edición de propiedades de shaders en materiales |
| `MemorySnapshot` | 5 | Capturas `.snap` completas y análisis con Memory Profiler |
| `MenuItem` | 2 | Validación y ejecución de menús del Editor de Unity |
| `Mesh` | 1 | Inspección de vértices, triángulos, UVs y submeshes de mallas |
| `Package` | 3 | Listado, instalación y desinstalación de paquetes UPM |
| `Particle` | 1 | Simulación y control de reproducción de `ParticleSystem` |
| `Performance` | 2 | Complejidad de escena y instantánea rápida de rendimiento |
| `Physics` | 3 | Consultas de raycast y solapamiento 3D/2D (incluso en Edit Mode) |
| `Prefab` | 6 | Creación, instanciación, desempaquetado y Prefab Mode (Stage) |
| `Profiler` | 13 | Profiler, contadores, tiempos de frame, Frame Debugger y snapshots ligeros |
| `ProjectSettings` | 1 | Lectura de QualitySettings, PlayerSettings y build target activo |
| `References` | 3 | Referencias rotas, dependencias directas/inversas y parches de `ObjectReference` |
| `Scene` | 13 | Apertura, guardado, carga aditiva, Play Mode y `timeScale` |
| `Screenshot` | 5 | Capturas de Game View, Scene View, ventanas, Device Simulator y multivista |
| `Script` | 4 | Ejecución dinámica de C# (`execute_code`) e historial de ejecuciones |
| `ScriptableObject` | 3 | Creación, lectura y edición de assets `ScriptableObject` |
| `Tasks` | 1 | Consulta y espera paginada de tareas asíncronas (`get_task`) |
| `Testing` | 3 | Ejecución, seguimiento y cancelación de Unity Test Runner |
| `Timeline` | 1 | Evaluación de `PlayableDirector` en un tiempo dado |
| `UI` | 8 | Defaults de UI, creación de Canvas/Button/Text/Image y raycast uGUI |
| `UIAudit` | 3 | Auditoría automatizada de UI (sprites, raycasts, texto y layout) |
| `UIPreview` | 3 | Sesiones temporales de previsualización de UI con restauración |
| `Undo` | 3 | Estado de pila Undo y acciones globales de Undo/Redo |
| `Verification` | 3 | Evidencia estática con hashes y alcances de verificación en Play Mode |
| `Video` | 4 | Grabación MP4 de Game View, marcadores y extracción de fotogramas |
| `Visual` | 6 | Logs de consola, selección/foco en escena, ping y diálogos |
| `VisualInspection` | 2 | Límites en pantalla y contrato de coordenadas visuales |
| **Total** | **185** | |

---

## Cuadro completo de herramientas (185)

| # | Categoría | Herramienta | Tipo | Descripción breve |
|---:|---|---|---|---|
| 1 | `Animation` | `assign_animator` | Edición | Asigna un Animator Controller a un GameObject. |
| 2 | `Animation` | `create_animation_clip` | Edición | Crea un nuevo asset de Animation Clip. |
| 3 | `Animation` | `create_animator_controller` | Edición | Crea un nuevo asset de Animator Controller. |
| 4 | `Animation` | `get_animator_state` | Solo lectura | Obtiene el estado actual de un Animator en ejecución: estado activo, tiempo normalizado, transiciones y valores de parámetros. |
| 5 | `Animation` | `play_animator_state` | General | Reproduce un estado específico del Animator por nombre (en Edit Mode fuerza una evaluación de la pose; estado solo de runtime, sin Undo). |
| 6 | `Animation` | `set_animator_parameter` | General | Cambia el valor de un parámetro del Animator por nombre detectando su tipo (Float, Int, Bool o Trigger); estado de runtime sin Undo. |
| 7 | `Asset` | `assign_material` | Edición | Asigna un material al Renderer de un GameObject. |
| 8 | `Asset` | `copy_asset` | Edición | Copia un asset a una nueva ubicación del proyecto. |
| 9 | `Asset` | `create_material` | Edición | Crea un nuevo material con el color especificado. |
| 10 | `Asset` | `delete_asset` | Edición | Elimina un asset del proyecto. |
| 11 | `Asset` | `find_assets` | Solo lectura | Busca assets en el proyecto filtrando por tipo y nombre. |
| 12 | `Asset` | `rename_asset` | Edición | Renombra un asset existente. |
| 13 | `AssetImport` | `get_asset_import_settings` | Solo lectura | Lee la configuración de importación vía `AssetImporter` (`TextureImporter`, `AudioImporter` o `ModelImporter`; otros tipos informan su nombre). |
| 14 | `AssetImport` | `set_asset_import_settings` | Edición | Aplica ajustes de importación validados sobre texturas, audio o modelos y devuelve los valores leídos tras la reimportación. |
| 15 | `Camera` | `get_camera_properties` | Solo lectura | Obtiene las propiedades de una cámara: proyección, FOV, planos de recorte, fondo y *culling mask*. |
| 16 | `Camera` | `set_camera_culling_mask` | Edición | Configura la *culling mask* de una cámara para mostrar u ocultar capas específicas. |
| 17 | `Camera` | `set_camera_projection` | Edición | Configura la proyección de la cámara en ortográfica o perspectiva con su tamaño o FOV. |
| 18 | `Camera` | `set_camera_settings` | Edición | Modifica planos de recorte, color de fondo y *clear flags* de una cámara. |
| 19 | `Code` | `create_script` | Edición | Crea un nuevo archivo de script C# con el contenido indicado. |
| 20 | `Code` | `edit_script` | Edición | Reemplaza o edita el contenido completo de un script existente. |
| 21 | `Code` | `patch_script` | Edición | Aplica un reemplazo exacto de texto dentro de un script existente sin reenviar todo el archivo. |
| 22 | `Compilation` | `get_compilation_errors` | Solo lectura | Obtiene los errores de compilación del ciclo de compilación más reciente en Unity. |
| 23 | `Compilation` | `get_reload_recovery_status` | Solo lectura | Consulta el último evento histórico de recuperación tras recarga de dominio (no indica disponibilidad actual). |
| 24 | `Compilation` | `request_recompile` | Solo lectura | Fuerza a Unity a importar cambios externos de archivos y gestionar la compilación o recuperación de recarga de dominio. |
| 25 | `Compilation` | `wait_for_compilation` | Solo lectura | Refresca el editor y espera de forma no bloqueante hasta que termine la compilación de scripts, devolviendo errores si los hay. |
| 26 | `ComponentBatch` | `add_component_to_many` | Edición | Añade un componente de un tipo dado a múltiples GameObjects (hasta 100) en una sola operación con Undo. |
| 27 | `ComponentBatch` | `copy_component` | General | Copia un componente de un GameObject al portapapeles compartido del editor de Unity para pegarlo luego con `paste_component_values`. |
| 28 | `ComponentBatch` | `paste_component_values` | Edición | Pega los valores del portapapeles compartido del editor sobre múltiples GameObjects (como componente nuevo o sobre uno existente). |
| 29 | `ComponentProperty` | `get_component_properties` | Solo lectura | Lee todas las propiedades serializadas de un componente (incluidos campos `[SerializeField] private`), por tipo o `instanceId`. |
| 30 | `ComponentProperty` | `list_components` | Solo lectura | Lista los componentes de un GameObject junto con el `instanceId` de cada uno. |
| 31 | `ComponentProperty` | `set_component_properties` | Edición | Establece múltiples propiedades serializadas de un componente en una llamada (o en lote sobre varios objetos) con lectura posterior. |
| 32 | `ComponentProperty` | `set_component_property` | Edición | Establece una propiedad o campo serializado en un componente (o varios objetos) aceptando valores JSON y referencias por `fileID` o `assetPath`. |
| 33 | `ComponentProperty` | `set_prefab_properties` | Edición | Modifica múltiples campos serializados en un componente dentro de un asset `.prefab` sin abrir Prefab Mode, guardando y reimportando. |
| 34 | `ComponentProperty` | `set_prefab_property` | Edición | Modifica un campo serializado en un componente de un asset `.prefab` (`Assets/**/*.prefab`) sin abrir Prefab Mode, con guardado y lectura verificada. |
| 35 | `EditorOperations` | `cancel_editor_operation` | General | Cancela pasos futuros de una operación de preparación del editor (no revierte compilaciones o transiciones nativas ya iniciadas). |
| 36 | `EditorOperations` | `get_editor_operation` | Solo lectura | Consulta una operación de preparación del editor por `operation_id` o `request_key`, conservando el ID tras recargas de dominio. |
| 37 | `EditorOperations` | `list_editor_operations` | Solo lectura | Lista los últimos 32 recibos duraderos de preparación del editor y su estado actual de disponibilidad. |
| 38 | `EditorOperations` | `prepare_editor` | General | Prepara Edit Mode o Play Mode como tarea duradera: sale de Play si hace falta, importa/compila y verifica disponibilidad. |
| 39 | `EditorState` | `add_layer` | Edición | Añade una nueva capa (*layer*) en el primer espacio libre de usuario (8–31). |
| 40 | `EditorState` | `add_tag` | Edición | Añade una nueva etiqueta (*tag*) a `TagManager` (no hace nada si ya existe). |
| 41 | `EditorState` | `get_active_tool` | Solo lectura | Obtiene la herramienta activa de manipulación en el editor (Move, Rotate, Scale, Rect, Transform, View, None o Custom). |
| 42 | `EditorState` | `get_build_settings` | Solo lectura | Consulta la configuración de compilación: escenas habilitadas en Build Settings, plataforma activa y scripting backend. |
| 43 | `EditorState` | `get_editor_state` | Solo lectura | Obtiene el estado de alto nivel del editor: Play Mode, pausa, compilación, actualización y tiempo desde el inicio. |
| 44 | `EditorState` | `get_layers` | Solo lectura | Lista los 32 espacios de capas (*layers*) del proyecto con sus nombres. |
| 45 | `EditorState` | `get_prefab_stage` | Solo lectura | Devuelve información del Prefab Stage abierto actualmente (ruta del prefab, `instanceId` raíz y estado *dirty*). |
| 46 | `EditorState` | `get_selection` | Solo lectura | Obtiene la selección actual en la jerarquía (`instanceId`, nombres y rutas). |
| 47 | `EditorState` | `get_tags` | Solo lectura | Lista todas las etiquetas (*tags*) definidas en `TagManager`. |
| 48 | `EditorState` | `get_windows` | Solo lectura | Lista todas las ventanas `EditorWindow` abiertas actualmente, con su título, tipo y foco. |
| 49 | `EditorState` | `remove_tag` | Edición | Elimina una etiqueta de `TagManager`; falla si sigue en uso. |
| 50 | `EditorState` | `set_active_tool` | Edición | Cambia la herramienta activa de manipulación en el editor (View, Move, Rotate, Scale, Rect, Transform o None). |
| 51 | `EditorState` | `set_selection` | Edición | Reemplaza la selección actual en el editor usando una lista de IDs, nombres o rutas. |
| 52 | `File` | `exists` | Solo lectura | Comprueba si un archivo o directorio existe en el proyecto. |
| 53 | `File` | `list_directory` | Solo lectura | Lista archivos y subdirectorios dentro de una carpeta. |
| 54 | `File` | `read_file` | Solo lectura | Lee el contenido de un archivo del proyecto. |
| 55 | `File` | `search_files` | Solo lectura | Busca archivos por patrón de nombre dentro del proyecto. |
| 56 | `File` | `write_file` | Edición | Escribe contenido en un archivo (lo crea o lo sobrescribe). |
| 57 | `GameObject` | `add_component` | Edición | Añade un componente a un GameObject y devuelve el `instanceId` del nuevo componente. |
| 58 | `GameObject` | `create_game_object` | Edición | Crea un GameObject vacío en la escena y devuelve su `instanceId`. |
| 59 | `GameObject` | `create_primitive` | Edición | Crea una primitiva 3D (Cube, Sphere, Capsule, Cylinder, Plane o Quad) con posición y escala opcionales. |
| 60 | `GameObject` | `delete_game_object` | Edición | Elimina un GameObject resuelto por ID, nombre, ruta, tag, capa o componente. |
| 61 | `GameObject` | `duplicate_game_object` | Edición | Duplica un GameObject existente y permite renombrar la copia. |
| 62 | `GameObject` | `find_game_objects` | Solo lectura | Busca GameObjects por ID, nombre, ruta, tag, capa o componente, devolviendo resultados estructurados para encadenar con `by_id`. |
| 63 | `GameObject` | `get_game_object_info` | Solo lectura | Obtiene información completa de un GameObject: Transform, componentes (con `instanceId`), estado activo, tag y capa. |
| 64 | `GameObject` | `rename_game_object` | Edición | Renombra un GameObject. |
| 65 | `GameObject` | `set_active` | Edición | Activa o desactiva uno o varios GameObjects (hasta 100 en lote) devolviendo resultados por objetivo. |
| 66 | `GameObject` | `set_parent` | Edición | Cambia el padre de un GameObject (o lo desvincula si el padre se pasa vacío). |
| 67 | `GameObject` | `set_tag_and_layer` | Edición | Asigna el tag y/o la capa (*layer*) de un GameObject. |
| 68 | `GameObject` | `set_transform` | Edición | Establece posición, rotación y/o escala en uno o varios GameObjects (hasta 100 en lote). |
| 69 | `Hierarchy` | `get_hierarchy` | Solo lectura | Recorre el árbol de jerarquía de la escena actual (o desde un objeto raíz) mostrando componentes, estado activo y tags. |
| 70 | `InputSimulation` | `simulate_key_combo` | General | Simula múltiples teclas mantenidas simultáneamente en Play Mode (por ejemplo `W` + `LeftShift`). |
| 71 | `InputSimulation` | `simulate_key_press` | General | Simula pulsaciones de teclado en Play Mode encolando eventos para el Unity Input System. |
| 72 | `InputSimulation` | `simulate_mouse_click` | General | Simula un clic de ratón en Play Mode despachando eventos de UI y físicas e informando exactamente qué objeto recibió el impacto. |
| 73 | `InputSimulation` | `simulate_mouse_drag` | General | Ejecuta un arrastre interpolado en frames reales de Play Mode usando New Input System (ratón o toque único). |
| 74 | `InputSimulation` | `simulate_ui_scroll` | General | Despacha un evento de desplazamiento UI (`IScrollHandler`) sobre un punto validado en Play Mode y registra marcador si hay grabación activa. |
| 75 | `Inspection` | `find_project_types` | Solo lectura | Busca nombres completos y ensamblados de tipos del proyecto y de Unity (incluidos tipos no-Component) informando ambigüedades. |
| 76 | `Inspection` | `get_tool_capabilities` | Solo lectura | Consulta qué herramientas están implementadas, habilitadas o expuestas según el perfil activo Core/Full y las listas personalizadas. |
| 77 | `Inspection` | `inspect_render_bindings` | Solo lectura | Inspecciona enlaces reales de renderizado en objetos o prefabs (materiales, shaders, texturas, cámaras, capas, sorting, canvas y máscaras) sin efectos secundarios. |
| 78 | `Inspection` | `inspect_ui_sprites` | Solo lectura | Inspecciona en lote la cadena `Image` → `Sprite` efectivo → `TextureImporter`, mostrando bordes, modo Single/Multiple, atlas y IDs locales. |
| 79 | `Lighting` | `bake_lightmaps` | Edición | Inicia un horneado asíncrono de lightmaps para la escena actual. |
| 80 | `Lighting` | `get_lighting_settings` | Solo lectura | Lee la iluminación ambiental de la escena activa (luz ambiental, skybox, niebla, asset de iluminación y estado del horneado). |
| 81 | `Lighting` | `set_lighting_settings` | Edición | Actualiza ajustes de iluminación ambiental de la escena activa, la marca como modificada y devuelve la lectura resultante. |
| 82 | `Material` | `get_material_properties` | Solo lectura | Inspecciona un Material (por ruta de asset o GameObject): shader, keywords activas, *render queue* y todas sus propiedades con valor actual. |
| 83 | `Material` | `set_material_property` | Edición | Modifica una propiedad de shader en un Material (float, color, vector, textura o int), guarda el asset y devuelve el valor leído. |
| 84 | `MemorySnapshot` | `memory_list_full_snapshots` | Solo lectura | Lista las capturas completas reales `.snap` almacenadas en la carpeta del paquete Memory Profiler. |
| 85 | `MemorySnapshot` | `memory_open_snapshot_in_profiler` | Solo lectura | Abre una captura `.snap` en la ventana del paquete Memory Profiler para análisis visual de cadenas de referencias. |
| 86 | `MemorySnapshot` | `memory_query_references` | Solo lectura | Consulta en una captura `.snap` qué referencia a un objeto nativo (o qué referencia él) en JSON estructurado sin abrir ventanas. |
| 87 | `MemorySnapshot` | `memory_query_top_objects` | Solo lectura | Consulta en una captura `.snap` los objetos nativos que más memoria consumen (`Texture2D`, `Mesh`, `RenderTexture`, `AudioClip`, etc.). |
| 88 | `MemorySnapshot` | `memory_take_full_snapshot` | Solo lectura | Captura un archivo `.snap` completo del paquete Memory Profiler para análisis detallado de objetos y referencias en memoria. |
| 89 | `MenuItem` | `execute_menu_item` | Edición | Ejecuta una opción del menú del editor de Unity por su ruta completa (ej. `Edit/Undo`). |
| 90 | `MenuItem` | `validate_menu_item` | Solo lectura | Comprueba si una ruta de menú del editor existe antes de ejecutarla. |
| 91 | `Mesh` | `get_mesh_info` | Solo lectura | Inspecciona mallas desde un asset (`.fbx`/`.mesh`/`.asset`) o GameObject: vértices, triángulos, submeshes, bounds, UVs, normales y blendshapes. |
| 92 | `Package` | `install_package` | Edición | Instala un paquete de Unity (UPM) por nombre o identificador. |
| 93 | `Package` | `list_packages` | Solo lectura | Lista todos los paquetes instalados en el proyecto. |
| 94 | `Package` | `remove_package` | Edición | Desinstala un paquete de Unity del proyecto. |
| 95 | `Particle` | `particle_control` | Edición | Controla la reproducción de un `ParticleSystem` (`simulate`, `play`, `pause`, `stop`, `restart`) para inspección determinista de VFX. |
| 96 | `Performance` | `analyze_scene_complexity` | Solo lectura | Analiza la escena actual para detectar cuellos de botella y lista los objetos más pesados por triángulos, materiales y componentes. |
| 97 | `Performance` | `get_performance_snapshot` | Solo lectura | Obtiene una instantánea ligera de rendimiento: tiempos de frame, uso de memoria, escala de escena y conteos clave de renderizado. |
| 98 | `Physics` | `physics_overlap` | Solo lectura | Consulta de solapamiento 3D (`OverlapSphere` u `OverlapBox`) contra colliders de la escena; funciona también en Edit Mode. |
| 99 | `Physics` | `physics_raycast` | Solo lectura | Lanza un rayo 3D (`RaycastAll`) contra colliders de la escena y devuelve los impactos ordenados del más cercano al más lejano. |
| 100 | `Physics` | `physics2d_overlap_point` | Solo lectura | Consulta de solapamiento 2D en un punto (`Physics2D.OverlapPointAll`), útil también en Edit Mode. |
| 101 | `Prefab` | `close_prefab_stage` | General | Cierra el Prefab Stage abierto guardando los cambios por defecto o descartándolos si `save=false` sin mostrar diálogos bloqueantes. |
| 102 | `Prefab` | `create_prefab` | Edición | Crea un asset `.prefab` a partir de un GameObject en la escena. |
| 103 | `Prefab` | `instantiate_prefab` | Edición | Instancia un asset prefab dentro de la escena actual. |
| 104 | `Prefab` | `open_prefab_stage` | General | Abre un asset `.prefab` en Prefab Mode (escenario aislado) para editar su estructura directamente. |
| 105 | `Prefab` | `save_prefab_stage` | General | Guarda los cambios del Prefab Stage abierto actualmente en su archivo `.prefab` sin cerrarlo. |
| 106 | `Prefab` | `unpack_prefab` | Edición | Desempaqueta una instancia de prefab en la escena. |
| 107 | `Profiler` | `frame_debugger_disable` | General | Desactiva el Frame Debugger y cierra todas las ventanas del Frame Debugger abiertas. |
| 108 | `Profiler` | `frame_debugger_enable` | General | Abre una ventana del Frame Debugger y activa su bucle de captura para poder inspeccionar eventos de dibujo. |
| 109 | `Profiler` | `frame_debugger_get_events` | Solo lectura | Lista los eventos del Frame Debugger capturados en el frame actual (nombre del evento y objeto asociado). |
| 110 | `Profiler` | `get_counters` | Solo lectura | Lee contadores de renderizado y memoria (Draw Calls, Batches, Triangles, SetPass Calls, memoria GC/Gfx). |
| 111 | `Profiler` | `get_frame_timing` | Solo lectura | Obtiene los tiempos de CPU y GPU de los frames completados más recientes mediante `FrameTimingManager`. |
| 112 | `Profiler` | `get_object_memory` | Solo lectura | Consulta el consumo de memoria en runtime de un asset específico o un GameObject de escena. |
| 113 | `Profiler` | `get_top_memory_objects` | Solo lectura | Lista los N objetos cargados de un tipo dado que más memoria ocupan en runtime, o un resumen total por tipo (`All`). |
| 114 | `Profiler` | `memory_compare_snapshots` | Solo lectura | Compara dos snapshots ligeros de memoria (`.json`) e informa el delta por categoría agregada. |
| 115 | `Profiler` | `memory_list_snapshots` | Solo lectura | Lista los snapshots ligeros de memoria guardados previamente bajo `MemoryCaptures/mcp-snapshots/`. |
| 116 | `Profiler` | `memory_take_snapshot` | General | Toma un snapshot ligero de contadores agregados de memoria en JSON (complementario a `.snap`). |
| 117 | `Profiler` | `profiler_start` | General | Inicia una sesión de Profiler y habilita contadores `ProfilerRecorder` persistentes. |
| 118 | `Profiler` | `profiler_status` | Solo lectura | Informa si hay una sesión del Profiler activa y cuántos contadores están registrando datos. |
| 119 | `Profiler` | `profiler_stop` | General | Detiene la sesión activa del Profiler y libera los contadores `ProfilerRecorder`. |
| 120 | `ProjectSettings` | `get_project_settings` | Solo lectura | Devuelve una lectura plana de `QualitySettings`, `PlayerSettings` (identificador, producto, compañía, scripting backend, SDK Android) y el build target activo. |
| 121 | `References` | `find_broken_references` | Solo lectura | Escanea escenas cargadas o assets en busca de scripts `MonoBehaviour` faltantes y referencias de objeto rotas o colgantes. |
| 122 | `References` | `find_references` | Solo lectura | Busca dependencias directas de un asset (`depends_on`) y qué assets dentro de `Assets/` lo referencian (`referenced_by`). |
| 123 | `References` | `patch_serialized_reference` | General | Parchea de forma segura y verificada por SHA256 una `ObjectReference` persistente en `.asset` o `.prefab`, con copia de respaldo ante fallos. |
| 124 | `Scene` | `create_new_scene` | Edición | Crea una nueva escena vacía. |
| 125 | `Scene` | `enter_play_mode` | Edición | Entra en Play Mode en el editor de Unity. |
| 126 | `Scene` | `exit_play_mode` | Edición | Sale de Play Mode y regresa a Edit Mode. |
| 127 | `Scene` | `get_scene_info` | Solo lectura | Obtiene información de todas las escenas cargadas (ruta, estado *dirty* y jerarquía superficial de objetos raíz). |
| 128 | `Scene` | `get_time_scale` | Solo lectura | Consulta el `Time.timeScale` actual e información de tiempo de Unity. |
| 129 | `Scene` | `list_dirty_scenes` | Solo lectura | Lista todas las escenas abiertas que tienen cambios sin guardar (`isDirty`). |
| 130 | `Scene` | `list_scenes` | Solo lectura | Lista todas las escenas disponibles en el proyecto. |
| 131 | `Scene` | `load_scene_additive` | Edición | Carga una escena de forma aditiva junto a las escenas abiertas actualmente. |
| 132 | `Scene` | `open_scene` | Edición | Abre una escena existente por su ruta. |
| 133 | `Scene` | `save_all_scenes` | Edición | Guarda todas las escenas cargadas con cambios pendientes (requiere `confirm_all=true` si hay más de una escena modificada). |
| 134 | `Scene` | `save_scene` | Edición | Guarda la escena actual. |
| 135 | `Scene` | `set_time_scale` | Edición | Cambia el `Time.timeScale` del juego (0 para pausar, 1 normal, etc.). |
| 136 | `Scene` | `unload_scene` | Edición | Descarga y cierra una escena cargada aditivamente por nombre o ruta (protege la última escena abierta y cambios no guardados). |
| 137 | `Screenshot` | `capture_editor_window` | Solo lectura | Captura una imagen PNG (base64 o archivo) de cualquier `EditorWindow` abierta por título o tipo. |
| 138 | `Screenshot` | `capture_game_view` | Solo lectura | Captura una imagen PNG fresca de la vista Game View tras repintado. |
| 139 | `Screenshot` | `capture_multiview` | Solo lectura | Captura múltiples ángulos sintetizados alrededor de la escena o un objetivo en modo `surround` (6 vistas) u `orbit`. |
| 140 | `Screenshot` | `capture_scene_view` | Solo lectura | Captura una imagen PNG de la Scene View (con opción de incluir canvas Screen Space Overlay). |
| 141 | `Screenshot` | `capture_simulator_view` | Solo lectura | Captura la pantalla del Device Simulator de Unity con selección opcional de dispositivo y contorno de Safe Area. |
| 142 | `Script` | `clear_execute_code_history` | Edición | Borra todo el historial de ejecuciones de `execute_code` en la sesión actual del editor. |
| 143 | `Script` | `execute_code` | Edición | Respaldo para tareas específicas del proyecto: compila un fragmento C# con Roslyn (`IFunplayCommand` o `Run()`) y lo ejecuta en el editor, con Undo, chequeos de seguridad, recuperación por `request_key` y salida paginada. |
| 144 | `Script` | `get_execute_code_history` | Solo lectura | Devuelve las últimas ejecuciones de `execute_code` (hasta 50 entradas en la sesión actual) con su índice para reejecución. |
| 145 | `Script` | `replay_execute_code` | Edición | Recompila y reejecuta una entrada previa del historial de `execute_code` según su índice. |
| 146 | `ScriptableObject` | `create_scriptable_object` | General | Crea un nuevo asset `ScriptableObject` no abstracto en la ruta indicada. |
| 147 | `ScriptableObject` | `get_scriptable_object` | Solo lectura | Lee todas las propiedades serializadas de un archivo `.asset` que derive de `ScriptableObject`. |
| 148 | `ScriptableObject` | `set_scriptable_object_properties` | General | Modifica una o más propiedades serializadas en un `ScriptableObject` con Undo y guardado en disco. |
| 149 | `Tasks` | `get_task` | Solo lectura | Consulta y espera de forma acotada el estado o páginas de resultado de una tarea asíncrona (`task_id` o `kind` + `request_key`). |
| 150 | `Testing` | `cancel_test_run` | General | Cancela una ejecución activa de Unity Test Runner. |
| 151 | `Testing` | `get_test_job` | Solo lectura | Consulta el progreso, conteos de éxito/fallo/omisión y diagnóstico de bloqueo de una ejecución iniciada con `run_tests`. |
| 152 | `Testing` | `run_tests` | General | Ejecuta pruebas de EditMode o PlayMode de Unity Test Runner de forma asíncrona con filtros opcionales y persistencia entre recargas. |
| 153 | `Timeline` | `director_evaluate` | Edición | Establece el tiempo de reproducción de un `PlayableDirector` y llama a `Evaluate()` para muestrear el Timeline en el editor. |
| 154 | `UI` | `configure_ui_defaults` | General | Actualiza los valores predeterminados de UI del proyecto (`schema_version=1`: TMP/legacy, fuentes, módulo de entrada y prefabs plantilla). |
| 155 | `UI` | `create_button` | Edición | Crea un botón UI en Edit Mode respetando los prefabs y la tipografía predeterminada del proyecto. |
| 156 | `UI` | `create_canvas` | Edición | Crea un Canvas en Edit Mode usando la plantilla/defaults del proyecto y preservando `EventSystem` existentes. |
| 157 | `UI` | `create_image` | Edición | Crea un elemento UI `Image` en la escena. |
| 158 | `UI` | `create_project_ui` | Edición | Crea Canvas, Button o Text en Edit Mode usando plantillas configuradas o primitivas acordes al proyecto (sin degradar TMP en silencio). |
| 159 | `UI` | `create_text` | Edición | Crea un texto UI en Edit Mode usando las preferencias del proyecto (prioriza `TextMeshProUGUI` en proyectos vacíos). |
| 160 | `UI` | `get_ui_defaults` | Solo lectura | Lee las plantillas/defaults de UI del proyecto y conteos acotados de fuentes Text/TMP y módulos de entrada existentes. |
| 161 | `UI` | `raycast_at_point` | Solo lectura | Diagnostica qué elementos UI o de físicas impacta un toque/clic en Play Mode usando `EventSystem.RaycastAll`, detectando bloqueadores invisibles. |
| 162 | `UIAudit` | `audit_ui` | Solo lectura | Ejecuta una auditoría de solo lectura sobre selección, raíces vivas, prefabs o escenas (bordes de Sprite, referencias, raycasts, texto, recorte y layout). |
| 163 | `UIAudit` | `cancel_ui_audit` | General | Cancela una auditoría de UI en curso y cierra únicamente su escena de previsualización temporal. |
| 164 | `UIAudit` | `get_ui_audit` | Solo lectura | Consulta el estado y las páginas de hallazgos de una auditoría de UI (sobrevive recargas de dominio). |
| 165 | `UIPreview` | `end_ui_preview_session` | General | Finaliza una sesión de previsualización de UI, sale de Play Mode y restaura escenas originales, selección y configuración de Game View. |
| 166 | `UIPreview` | `get_ui_preview_session` | Solo lectura | Consulta el estado y las banderas de restauración de la sesión de previsualización de UI actual o más reciente. |
| 167 | `UIPreview` | `start_ui_preview_session` | General | Inicia una sesión temporal de previsualización de prefabs o plantillas de escena en Play/Edit Mode, guardando instantánea para restauración. |
| 168 | `Undo` | `get_undo_state` | Solo lectura | Lee el estado actual de la pila global de Undo del editor (nombre e índice del grupo superior). |
| 169 | `Undo` | `redo` | Edición | Ejecuta un paso de Redo sobre la pila global de Undo del editor. |
| 170 | `Undo` | `undo` | Edición | Ejecuta un paso de Undo sobre la pila global de Undo del editor. |
| 171 | `Verification` | `read_verification_evidence` | Solo lectura | Lee un punto de control estático guardado y revalida sus hashes de archivos, `.meta`, dependencias de importación y configuración. |
| 172 | `Verification` | `save_verification_evidence` | General | Persiste bajo `Library` un inventario estático con hashes de archivos/dependencias, versión de Unity y notas de continuación. |
| 173 | `Verification` | `verification_scope` | General | Inicia o finaliza un alcance de verificación en la escena Play real asociando tareas de entrada, grabación y extracción de frames. |
| 174 | `Video` | `extract_recording_frames` | General | Extrae entre 1 y 16 fotogramas PNG de una grabación finalizada en marcas de tiempo concretas usando el decodificador de Unity. |
| 175 | `Video` | `get_recording_frame` | Solo lectura | Devuelve un fotograma extraído como imagen MCP nativa junto con metadatos de tiempo y geometría (o solo ruta). |
| 176 | `Video` | `mark_recording` | General | Añade un marcador con nombre a la línea de tiempo real de la grabación activa. |
| 177 | `Video` | `record_game_view` | General | Graba un MP4 sin audio de la vista Game View renderizada en Play Mode (con inicio, parada y estado asíncrono vía `get_task`). |
| 178 | `Visual` | `focus_on_object` | Solo lectura | Enfoca la cámara de la Scene View sobre un GameObject específico. |
| 179 | `Visual` | `get_console_logs` | Solo lectura | Obtiene mensajes recientes de la consola de Unity (`Log`, `LogWarning`, `LogError`) con filtros por tiempo/texto, colapso y stack traces. |
| 180 | `Visual` | `log_message` | Solo lectura | Escribe un mensaje en la consola de Unity. |
| 181 | `Visual` | `ping_asset` | Solo lectura | Resalta (*ping*) un asset en la ventana Project del editor. |
| 182 | `Visual` | `select_object` | Solo lectura | Selecciona un GameObject en la jerarquía y en el Inspector. |
| 183 | `Visual` | `show_dialog` | Solo lectura | Muestra un cuadro de diálogo modal en el editor de Unity. |
| 184 | `VisualInspection` | `get_object_screen_bounds` | Solo lectura | Calcula los límites en pantalla de un `RectTransform` o `Renderer` en píxeles de render y de imagen, alineados con capturas y clics. |
| 185 | `VisualInspection` | `get_visual_coordinates` | Solo lectura | Lee el contrato actual de coordenadas de Game View o el recibo de una captura retenida por `capture_id` (sin tomar nueva captura). |

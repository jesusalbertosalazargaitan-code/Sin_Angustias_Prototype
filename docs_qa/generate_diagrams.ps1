$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing

$outDir = Join-Path $PSScriptRoot "assets\img"
New-Item -ItemType Directory -Force -Path $outDir | Out-Null

function New-Canvas([int]$w, [int]$h, [string]$bgHex = "#FFFFFF") {
    $bmp = New-Object System.Drawing.Bitmap($w, $h)
    $bmp.SetResolution(150, 150)
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    $g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
    $g.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::ClearTypeGridFit
    $g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
    $g.Clear([System.Drawing.ColorTranslator]::FromHtml($bgHex))
    return @{ Bmp = $bmp; G = $g }
}

function Get-RoundedRect([float]$x, [float]$y, [float]$w, [float]$h, [float]$r) {
    $path = New-Object System.Drawing.Drawing2D.GraphicsPath
    $d = $r * 2
    if ($d -le 0) {
        $path.AddRectangle((New-Object System.Drawing.RectangleF($x, $y, $w, $h)))
        return $path
    }
    $path.AddArc($x, $y, $d, $d, 180, 90)
    $path.AddArc($x + $w - $d, $y, $d, $d, 270, 90)
    $path.AddArc($x + $w - $d, $y + $h - $d, $d, $d, 0, 90)
    $path.AddArc($x, $y + $h - $d, $d, $d, 90, 90)
    $path.CloseFigure()
    return $path
}

function Draw-Card($g, [float]$x, [float]$y, [float]$w, [float]$h, [string]$fillHex, [string]$borderHex, [float]$borderW = 2, [float]$r = 14, [bool]$dashed = $false) {
    $path = Get-RoundedRect $x $y $w $h $r
    $brush = New-Object System.Drawing.SolidBrush([System.Drawing.ColorTranslator]::FromHtml($fillHex))
    $g.FillPath($brush, $path)
    $brush.Dispose()
    if ($borderW -gt 0) {
        $pen = New-Object System.Drawing.Pen([System.Drawing.ColorTranslator]::FromHtml($borderHex), $borderW)
        if ($dashed) {
            $pen.DashStyle = [System.Drawing.Drawing2D.DashStyle]::Dash
        }
        $g.DrawPath($pen, $path)
        $pen.Dispose()
    }
    $path.Dispose()
}

function Draw-Text($g, [string]$text, [float]$x, [float]$y, [float]$w, [float]$h, [string]$fontName = "Segoe UI", [float]$size = 13, [bool]$bold = $false, [bool]$italic = $false, [string]$colorHex = "#1E293B", [string]$align = "Near", [string]$valign = "Near") {
    $style = [System.Drawing.FontStyle]::Regular
    if ($bold) { $style = $style -bor [System.Drawing.FontStyle]::Bold }
    if ($italic) { $style = $style -bor [System.Drawing.FontStyle]::Italic }
    $font = New-Object System.Drawing.Font($fontName, $size, $style, [System.Drawing.GraphicsUnit]::Pixel)
    $brush = New-Object System.Drawing.SolidBrush([System.Drawing.ColorTranslator]::FromHtml($colorHex))
    $sf = New-Object System.Drawing.StringFormat
    $sf.Alignment = [System.Drawing.StringAlignment]::$align
    $sf.LineAlignment = [System.Drawing.StringAlignment]::$valign
    $rect = New-Object System.Drawing.RectangleF($x, $y, $w, $h)
    $g.DrawString($text, $font, $brush, $rect, $sf)
    $sf.Dispose()
    $brush.Dispose()
    $font.Dispose()
}

function Draw-Arrow($g, [float]$x1, [float]$y1, [float]$x2, [float]$y2, [string]$colorHex = "#1B365D", [float]$width = 3.5) {
    $pen = New-Object System.Drawing.Pen([System.Drawing.ColorTranslator]::FromHtml($colorHex), $width)
    $cap = New-Object System.Drawing.Drawing2D.AdjustableArrowCap(5.5, 6.5, $true)
    $pen.CustomEndCap = $cap
    $g.DrawLine($pen, $x1, $y1, $x2, $y2)
    $cap.Dispose()
    $pen.Dispose()
}

# ==============================================================================
# FIGURA 1: FLUJO METODOLÓGICO DE QA Y EVALUACIÓN CRUZADA
# ==============================================================================
$c1 = New-Canvas 1800 880 "#F8FAFC"
$g = $c1.G
Draw-Card $g 24 24 1752 832 "#FFFFFF" "#CBD5E1" 2 18
Draw-Card $g 24 24 1752 92 "#0F294A" "#0F294A" 0 18
Draw-Text $g "PROTOCOLO METODOLÓGICO DE ASEGURAMIENTO DE CALIDAD (QA) Y EVALUACIÓN TÉCNICA" 50 38 1700 36 "Segoe UI" 25 $true $false "#FFFFFF" "Center" "Center"
Draw-Text $g "Evidencia SENA GA9-38010-AA1-EV01  |  Aprendiz Evaluador: Miguel Ángel Murcia Yagüe (Ficha 3171050)" 50 76 1700 28 "Segoe UI" 17 $false $false "#BFD7F5" "Center" "Center"

$stages = @(
    @{ Num="FASE 01"; Title="Recepción e Inspección"; Color="#1D4ED8"; Bg="#EFF6FF"; X=65;
       Items="• Recepción del prototipo Unity`n  (Sin Angustias - 2022.3.62f3 LTS)`n• Verificación de Build Settings:`n  0: MainMenú | 1: Lvl 1 | 2: Lvl 2`n• Auditoría estática de paquetes:`n  URP 14, Input System, NavMesh`n• Revisión de arquitectura C#`n  (19 scripts de juego)" },
    @{ Num="FASE 02"; Title="Pruebas Funcionales"; Color="#0F766E"; Bg="#F0FDFA"; X=485;
       Items="• Ejecución de Happy Path:`n  Menú -> Bosque -> Pozo -> Escape`n• Pruebas de frontera e inputs:`n  WASD, Shift, Linterna (F), Pausa`n• Verificación de colisiones/triggers:`n  SafeZone, Altar, 3 Reliquias`n• Validación de diálogos (tecla E)`n  y estados de IA (EnemyIA.cs)" },
    @{ Num="FASE 03"; Title="Perfilamiento y Consola"; Color="#B45309"; Bg="#FFFBEB"; X=905;
       Items="• Instrumentación Unity Profiler:`n  CPU Usage, Rendering, Memory`n• Clasificación en 6 categorías:`n  Texturas, Audio, Animación,`n  Mallas, Scripts y Físicos`n• Auditoría Window > Console:`n  Logs, Warnings y Exceptions`n• Medición bajo estrés en Lvl 2" },
    @{ Num="FASE 04"; Title="Bug Report e Informe"; Color="#7C2D12"; Bg="#FEF2F2"; X=1325;
       Items="• Aplicación de métricas de`n  Federico Toledo (Calidad,`n  Proceso y Rendimiento)`n• Fichas técnicas Síntoma -> Causa`n• Plan de optimización C#/URP:`n  Object Pooling, Raycast, Atlas`n• Compilación de entregable PDF`n  bajo Normas APA (7.ª ed.)" }
)

foreach ($s in $stages) {
    $x = $s.X
    Draw-Card $g $x 155 385 455 $s.Bg $s.Color 2.5 16
    Draw-Card $g $x 155 385 78 $s.Color $s.Color 0 16
    Draw-Text $g $s.Num ($x+15) 163 355 26 "Segoe UI" 16 $true $false "#DBEAFE" "Center" "Center"
    Draw-Text $g $s.Title ($x+15) 192 355 32 "Segoe UI" 21 $true $false "#FFFFFF" "Center" "Center"
    Draw-Text $g $s.Items ($x+24) 252 340 340 "Segoe UI" 18 $false $false "#1E293B" "Near" "Near"
}

Draw-Arrow $g 452 380 482 380 "#1E3A8A" 4.5
Draw-Arrow $g 872 380 902 380 "#0F766E" 4.5
Draw-Arrow $g 1292 380 1322 380 "#B45309" 4.5

# Barra transversal inferior de retroalimentación y métricas
Draw-Card $g 65 650 1645 165 "#F1F5F9" "#64748B" 2 14 $true
Draw-Text $g "EJE TRANSVERSAL DE MÉTRICAS DE TESTING (MARCO METODOLÓGICO DE FEDERICO TOLEDO)" 85 662 1605 30 "Segoe UI" 19 $true $false "#0F294A" "Center" "Center"

Draw-Card $g 95 702 510 92 "#FFFFFF" "#1D4ED8" 2 10
Draw-Text $g "1. Métricas de Calidad`nDensidad de defectos, severidad (Crítica/Alta/Media/Baja) y tasa de resolución." 110 710 480 76 "Segoe UI" 16 $false $false "#1E293B" "Center" "Center"

Draw-Card $g 632 702 510 92 "#FFFFFF" "#0F766E" 2 10
Draw-Text $g "2. Métricas de Proceso`nCobertura funcional de subsistemas (5/5 = 100 %) y casos ejecutados." 647 710 480 76 "Segoe UI" 16 $false $false "#1E293B" "Center" "Center"

Draw-Card $g 1170 702 510 92 "#FFFFFF" "#B45309" 2 10
Draw-Text $g "3. Métricas de Rendimiento`nFPS (meta 30–60 FPS), CPU Frame Time (<= 16,67 ms) y GC Alloc (0 B/frame)." 1185 710 480 76 "Segoe UI" 16 $false $false "#1E293B" "Center" "Center"

$c1.Bmp.Save((Join-Path $outDir "fig01_flujo_qa_evaluacion_cruzada.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$c1.G.Dispose(); $c1.Bmp.Dispose()

# ==============================================================================
# FIGURA 2: ARQUITECTURA DE ESCENAS Y SUBSISTEMAS DEL PROTOTIPO "SIN ANGUSTIAS"
# ==============================================================================
$c2 = New-Canvas 1800 980 "#F8FAFC"
$g = $c2.G
Draw-Card $g 24 24 1752 932 "#FFFFFF" "#CBD5E1" 2 18
Draw-Card $g 24 24 1752 88 "#0F294A" "#0F294A" 0 18
Draw-Text $g "ARQUITECTURA MODULAR DE ESCENAS Y SUBSISTEMAS EVALUADOS — PROTOTIPO 'SIN ANGUSTIAS'" 50 36 1700 34 "Segoe UI" 23 $true $false "#FFFFFF" "Center" "Center"
Draw-Text $g "Motor: Unity 2022.3.62f3 LTS  |  Renderizado: Universal Render Pipeline (URP 14.0.12)  |  Plataforma: Windows 64-bit" 50 72 1700 28 "Segoe UI" 16 $false $false "#BFD7F5" "Center" "Center"

# Fila superior: Flujo de escenas Build Settings
Draw-Card $g 65 138 1670 190 "#EFF6FF" "#93C5FD" 2 14
Draw-Text $g "FLUJO SECUENCIAL DE ESCENAS EN BUILD SETTINGS (SceneManager)" 85 148 1630 28 "Segoe UI" 18 $true $false "#1E3A8A" "Center" "Center"

Draw-Card $g 95 188 450 118 "#FFFFFF" "#1D4ED8" 2.5 12
Draw-Text $g "Índice 0: MainMenú.unity`n• GameManager.cs (PlayGame / Options)`n• Control MasterVolume (PlayerPrefs)`n• Música ambiental de menú" 112 196 420 104 "Segoe UI" 16 $false $false "#1E293B" "Near" "Center"

Draw-Card $g 675 188 470 118 "#FFFFFF" "#1D4ED8" 2.5 12
Draw-Text $g "Índice 1: Lvl 1.unity (Bosque y Pirámide)`n• IntroCutsceneController -> Exploración`n• NPCDialogueInteraction (Remy, tecla E)`n• PyramidTrapRelic + PitFallCutscene" 692 196 440 104 "Segoe UI" 16 $false $false "#1E293B" "Near" "Center"

Draw-Card $g 1275 188 430 118 "#FFFFFF" "#1D4ED8" 2.5 12
Draw-Text $g "Índice 2: Lvl 2.unity (Catacumbas)`n• 3 Reliquias (Sol, Luna, Mezcla)`n• Persecución EnemyIA (NavMesh)`n• AltarInteraction -> DoorSlide -> Escape" 1292 196 400 104 "Segoe UI" 16 $false $false "#1E293B" "Near" "Center"

Draw-Arrow $g 548 247 672 247 "#1D4ED8" 4
Draw-Text $g "LoadScene(1)" 555 218 110 24 "Consolas" 14 $true $false "#1E40AF" "Center" "Center"
Draw-Arrow $g 1148 247 1272 247 "#1D4ED8" 4
Draw-Text $g "Trampa / Pozo" 1152 218 118 24 "Consolas" 14 $true $false "#1E40AF" "Center" "Center"

# Conector central coordinador
Draw-Card $g 540 358 720 82 "#1E293B" "#0F172A" 2 14
Draw-Text $g "NÚCLEO DE COORDINACIÓN DE ESTADO: GameManager.cs`nobjectScore (0..3)  |  MenuPause (P / Esc)  |  OnLight (lightF)  |  InstansObjects (Fisher-Yates)" 555 366 690 66 "Segoe UI" 16 $true $false "#F8FAFC" "Center" "Center"

Draw-Arrow $g 900 328 900 355 "#334155" 3.5

# 5 Subsistemas evaluados en la parte inferior
$subs = @(
    @{ T="1. Movimiento y Cámara"; C="#0284C7"; B="#F0F9FF"; X=65;
       D="• PlayerController.cs`n  (WASD, Shift, rb.velocity)`n• PlayerStamina.cs`n  (evento Action<float,bool>)`n• CameraController.cs`n  (CinemachinePOV, FOV,`n  orientación de linterna)" },
    @{ T="2. Físicas y Colisiones"; C="#0D9488"; B="#F0FDFA"; X=405;
       D="• Rigidbody + Capsule`n• MeshCollider (cuevas)`n  vs. Box/SphereCollider`n• PyramidTrapRelic.cs`n• SafeZone / Trigger End`n• DoorSlideController.cs`n  (apertura vertical 4,2 m)" },
    @{ T="3. Interfaz UI / TMP"; C="#7C3AED"; B="#F5F3FF"; X=745;
       D="• Canvas HUD + Menús`n• StaminaBarUI.cs (pulso)`n• RelicInventoryUI.cs`n  (slots Sol/Luna/Mezcla)`n• AltarInteraction.cs`n• InteraccionHistoria.cs`n  (pop-ups narrativos)" },
    @{ T="4. Audio y Atmósfera"; C="#D97706"; B="#FFFBEB"; X=1085;
       D="• Pasos con pitch 1.0/1.35`n• SFX Linterna (PlayOneShot)`n• SuspenseAudioController`n  (Singleton + cooldown 28s)`n• IntermitentL.cs`n  (parpadeo luz aleatoria)`n• Niebla URP + Trilight" },
    @{ T="5. Scripts e IA (NavMesh)"; C="#DC2626"; B="#FEF2F2"; X=1425;
       D="• EnemyIA.cs (Momias)`n  Deambular / Perseguir`n• PuedoVerAlJugador()`n  (Physics.Raycast +1,5m)`n• Escalada objectScore==3:`n  visionRate 10->40m,`n  run 3->6 m/s, walkUp" }
)

foreach ($sb in $subs) {
    $sx = $sb.X
    Draw-Arrow $g ($sx + 155) 440 ($sx + 155) 485 $sb.C 3
    Draw-Card $g $sx 488 310 425 $sb.B $sb.C 2.5 14
    Draw-Card $g $sx 488 310 62 $sb.C $sb.C 0 14
    Draw-Text $g $sb.T ($sx+10) 496 290 46 "Segoe UI" 18 $true $false "#FFFFFF" "Center" "Center"
    Draw-Text $g $sb.D ($sx+18) 568 276 330 "Segoe UI" 16 $false $false "#1E293B" "Near" "Near"
}

$c2.Bmp.Save((Join-Path $outDir "fig02_arquitectura_subsistemas_unity.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$c2.G.Dispose(); $c2.Bmp.Dispose()

# ==============================================================================
# FIGURA 3: GRÁFICO COMPARATIVO DE UMBRALES DE RENDIMIENTO Y MATRIZ DE SUBGRUPOS
# ==============================================================================
$c3 = New-Canvas 1800 960 "#F8FAFC"
$g = $c3.G
Draw-Card $g 24 24 1752 912 "#FFFFFF" "#CBD5E1" 2 18

# Banner obligatorio de honestidad visual
Draw-Card $g 45 40 1710 54 "#FEF3C7" "#D97706" 2 10
Draw-Text $g "[ILUSTRACIÓN / GRÁFICO GENERADO — UMBRALES DE REFERENCIA Y PARÁMETROS REALES DE CÓDIGO; MEDICIÓN EN VIVO PENDIENTE DE CAPTURA REAL EN UNITY PROFILER]" 60 45 1680 44 "Segoe UI" 15 $true $false "#92400E" "Center" "Center"

Draw-Text $g "PRESUPUESTOS DE RENDIMIENTO (FPS / MS), ESCALADA DE IA Y CLASIFICACIÓN DE LOS 6 SUBGRUPOS" 50 106 1700 34 "Segoe UI" 22 $true $false "#0F294A" "Center" "Center"

# Panel Izquierdo: Presupuesto de Tiempo de Fotograma (Frame Time Budget en ms)
Draw-Card $g 55 155 820 365 "#F8FAFC" "#94A3B8" 2 14
Draw-Text $g "A. Presupuesto de Tiempo de Cuadro (CPU/GPU Frame Time)" 75 168 780 30 "Segoe UI" 18 $true $false "#0F294A" "Near" "Center"
Draw-Text $g "Referencia técnica para sostener fluidez en StandaloneWindows64:" 75 198 780 24 "Segoe UI" 15 $false $true "#475569" "Near" "Center"

# Barras horizontales de presupuesto ms
Draw-Text $g "Meta Óptima (60 FPS)" 80 245 230 32 "Segoe UI" 16 $true $false "#15803D" "Near" "Center"
Draw-Card $g 320 243 240 36 "#DCFCE7" "#16A34A" 2 6
Draw-Text $g "16,67 ms / frame" 330 245 220 32 "Consolas" 16 $true $false "#14532D" "Center" "Center"

Draw-Text $g "Mínimo Admisible (30 FPS)" 80 305 230 32 "Segoe UI" 16 $true $false "#B45309" "Near" "Center"
Draw-Card $g 320 303 420 36 "#FEF3C7" "#D97706" 2 6
Draw-Text $g "33,33 ms / frame" 330 305 400 32 "Consolas" 16 $true $false "#78350F" "Center" "Center"

Draw-Text $g "Zona Crítica (< 25 FPS)" 80 365 230 32 "Segoe UI" 16 $true $false "#B91C1C" "Near" "Center"
Draw-Card $g 320 363 520 36 "#FEE2E2" "#DC2626" 2 6
Draw-Text $g "> 40,00 ms / frame (Stuttering)" 330 365 500 32 "Consolas" 16 $true $false "#7F1D1D" "Center" "Center"

Draw-Card $g 80 422 765 78 "#EFF6FF" "#3B82F6" 1.5 8 $true
Draw-Text $g "Valor empírico medido en equipo de prueba (Lvl 1 y Lvl 2):`n[PENDIENTE DE MEDICIÓN EN PROFILER / CAPTURA REAL — Registrar FPS medios y pico ms]" 95 430 735 62 "Segoe UI" 15 $true $false "#1E3A8A" "Center" "Center"

# Panel Derecho: Reducción teórica de consultas Physics.Raycast (60 Hz) y Escalada EnemyIA
Draw-Card $g 905 155 840 365 "#F8FAFC" "#94A3B8" 2 14
Draw-Text $g "B. Frecuencia de Physics.Raycast por Agente (a 60 FPS) y Escalada IA" 925 168 800 30 "Segoe UI" 18 $true $false "#0F294A" "Near" "Center"
Draw-Text $g "Cálculo derivado directamente del código real de Assets/_Scripts/EnemyIA.cs:" 925 198 800 24 "Segoe UI" 15 $false $true "#475569" "Near" "Center"

Draw-Text $g "Actual (en Update cada frame)" 925 245 270 32 "Segoe UI" 15 $true $false "#B91C1C" "Near" "Center"
Draw-Card $g 1205 243 505 36 "#FEE2E2" "#DC2626" 2 6
Draw-Text $g "60 Raycasts/s por momia (sin LayerMask)" 1215 245 485 32 "Consolas" 15 $true $false "#7F1D1D" "Center" "Center"

Draw-Text $g "Optimizado (Corrutina 0,15 s)" 925 305 270 32 "Segoe UI" 15 $true $false "#15803D" "Near" "Center"
Draw-Card $g 1205 303 95 36 "#DCFCE7" "#16A34A" 2 6
Draw-Text $g "6,7 /s (-88,9 % llamadas PhysX)" 1312 305 390 32 "Consolas" 15 $true $false "#15803D" "Near" "Center"

Draw-Card $g 925 362 795 138 "#FFFFFF" "#CBD5E1" 1.5 10
Draw-Text $g "Parámetros reales de escalada en EnemyIA.cs al recolectar 3 reliquias (objectScore == 3):`n• Radio de visión (visionRate):  10,0 m (inicial)  ->  20,0 m (transición)  ->  40,0 m (máximo)`n• Velocidad persecución (run):   3,0 m/s (inicial) ->  5,0 m/s (transición)  ->  6,0 m/s (máximo)`n• Meta GC Alloc en Update():    0 Bytes/frame (eliminar new WaitForSeconds en IntermitentL.cs)" 942 372 765 120 "Segoe UI" 15 $false $false "#1E293B" "Near" "Center"

# Panel Inferior: Matriz Visual de Clasificación de Consumo (6 Categorías Obligatorias)
Draw-Card $g 55 545 1690 365 "#FFFFFF" "#64748B" 2 14
Draw-Text $g "C. Matriz Visual de Clasificación de Consumo por las 6 Categorías del Lineamiento SENA" 75 558 1650 32 "Segoe UI" 19 $true $false "#0F294A" "Center" "Center"

$cats = @(
    @{ Name="1. Imágenes y Texturas"; State="ADVERTENCIA"; Sc="#D97706"; Sb="#FEF3C7"; X=80;  Y=605; Desc="Mapas 3D PBR 2048px migrados a URP/Lit, pero UI carece de Sprite Atlas unificado." },
    @{ Name="2. Audios";              State="ÓPTIMO";      Sc="#16A34A"; Sb="#DCFCE7"; X=635; Y=605; Desc="Mezcla estable y PlayerPrefs funcional; migrar pistas largas de ambiente a Streaming." },
    @{ Name="3. Animaciones";         State="ÓPTIMO";      Sc="#16A34A"; Sb="#DCFCE7"; X=1190;Y=605; Desc="Máquinas Animator fluidas; optimizar usando Animator.StringToHash y Culling." },
    @{ Name="4. Mallas (Mesh)";       State="ADVERTENCIA"; Sc="#D97706"; Sb="#FEF3C7"; X=80;  Y=755; Desc="SRP Batcher activo en URP, pero múltiples Point Lights + Spot Light elevan Batches." },
    @{ Name="5. Scripts (C#)";        State="CRÍTICO";     Sc="#DC2626"; Sb="#FEE2E2"; X=635; Y=755; Desc="Raycast/frame y bug isStopped en EnemyIA, conflicto Escape en GameManager y GC Alloc." },
    @{ Name="6. Físicos (PhysX)";     State="ADVERTENCIA"; Sc="#D97706"; Sb="#FEF3C7"; X=1190;Y=755; Desc="rb.velocity escrito en Update() y presencia de MeshCollider en geometría cavernosa." }
)

foreach ($ct in $cats) {
    Draw-Card $g $ct.X $ct.Y 525 130 "#F8FAFC" $ct.Sc 2.2 12
    Draw-Text $g $ct.Name ($ct.X+16) ($ct.Y+12) 320 30 "Segoe UI" 17 $true $false "#0F172A" "Near" "Center"
    Draw-Card $g ($ct.X+345) ($ct.Y+10) 164 32 $ct.Sb $ct.Sc 1.5 8
    Draw-Text $g $ct.State ($ct.X+345) ($ct.Y+10) 164 32 "Segoe UI" 14 $true $false $ct.Sc "Center" "Center"
    Draw-Text $g $ct.Desc ($ct.X+16) ($ct.Y+50) 493 70 "Segoe UI" 15 $false $false "#334155" "Near" "Near"
}

$c3.Bmp.Save((Join-Path $outDir "fig03_graficos_metricas_rendimiento.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$c3.G.Dispose(); $c3.Bmp.Dispose()

# ==============================================================================
# FIGURA 4: MOCKUP TÉCNICO GUIADO DE UNITY PROFILER (CON RÓTULO DE HONESTIDAD)
# ==============================================================================
$c4 = New-Canvas 1800 920 "#F8FAFC"
$g = $c4.G
Draw-Card $g 24 24 1752 872 "#FFFFFF" "#1B365D" 2.5 16 $true

Draw-Card $g 45 42 1710 58 "#FEE2E2" "#DC2626" 2 10
Draw-Text $g "[ILUSTRACIÓN / GRÁFICO GENERADO — REEMPLAZAR O ACOMPAÑAR CON CAPTURA REAL DE UNITY SI APLICA]" 60 47 1680 48 "Segoe UI" 18 $true $false "#991B1B" "Center" "Center"

Draw-Text $g "ESQUEMA GUÍA DE INSPECCIÓN EN UNITY PROFILER (Window > Analysis > Profiler — Escena Lvl 2.unity)" 50 112 1700 32 "Segoe UI" 20 $true $false "#0F294A" "Center" "Center"

# Ventana simulada esquemática de guía (claramente rotulada como esquema didáctico)
Draw-Card $g 65 158 1670 620 "#1E1E1E" "#475569" 2 10
Draw-Card $g 65 158 1670 42 "#2D2D30" "#475569" 0 10
Draw-Text $g "Unity Profiler [ESQUEMA DE PUNTOS DE CONTROL QA]  |  Play Mode  |  Record: ON  |  Profile: Playmode  |  Clear on Play" 85 165 1600 28 "Consolas" 15 $true $false "#E2E8F0" "Near" "Center"

# Módulos laterales
Draw-Card $g 82 215 330 250 "#252526" "#3F3F46" 1.5 8
Draw-Text $g "MÓDULOS A HABILITAR:`n`n[x] CPU Usage ( Scripts / Physics )`n[x] Rendering ( Batches / SetPass )`n[x] Memory    ( Managed / VRAM )`n[x] Physics   ( Colliders / Raycast )`n[x] Audio     ( Voices / DSP % )" 98 228 300 225 "Consolas" 15 $false $false "#A7F3D0" "Near" "Near"

# Zona gráfica esquemática de umbrales
Draw-Card $g 428 215 1288 250 "#18181B" "#3F3F46" 1.5 8
Draw-Text $g "LÍNEA DE REFERENCIA 60 FPS (16,67 ms) -------------------------------------------------------------------------" 448 255 1250 24 "Consolas" 14 $true $false "#4ADE80" "Near" "Center"
Draw-Text $g "LÍNEA DE REFERENCIA 30 FPS (33,33 ms) -------------------------------------------------------------------------" 448 315 1250 24 "Consolas" 14 $true $false "#FACC15" "Near" "Center"
Draw-Card $g 520 355 1100 88 "#27272A" "#F59E0B" 2 8 $true
Draw-Text $g "[PENDIENTE DE MEDICIÓN EN PROFILER / CAPTURA REAL]`nEjecutar persecución en Lvl 2 con objectScore == 3 + linterna activa (F) y capturar aquí el pico real de ms." 540 365 1060 68 "Segoe UI" 16 $true $false "#FDE68A" "Center" "Center"

# Tabla Hierarchy de referencia abajo
Draw-Card $g 82 482 1634 275 "#252526" "#3F3F46" 1.5 8
Draw-Card $g 82 482 1634 38 "#334155" "#334155" 0 8
Draw-Text $g "Hierarchy (Ordenar por Time ms / GC Alloc)                         Total %     Self ms     Calls      GC Alloc" 100 488 1600 26 "Consolas" 15 $true $false "#F8FAFC" "Near" "Center"

$rowsProf = @(
    "▼ PlayerLoop",
    "  ▼ Update.ScriptRunBehaviourUpdate                              [MEDIR %]   [MEDIR ms]  [MEDIR]    [MEDIR B]",
    "    ► EnemyIA.Update() -> PuedoVerAlJugador() [Physics.Raycast]  <-- Punto crítico N.º 1 (verificar llamadas/frame)",
    "    ► EnemyIA.PerseguirJugador() [NavMeshAgent.SetDestination]   <-- Punto crítico N.º 2 (recálculo de ruta)",
    "    ► IntermitentL.CicloParpadeo() [new WaitForSeconds]          <-- Punto crítico N.º 3 (vigilar columna GC Alloc)",
    "  ▼ FixedUpdate.PhysicsFixedUpdate                               [MEDIR %]   [MEDIR ms]  [MEDIR]    0 B"
)
$py = 530
foreach ($rp in $rowsProf) {
    Draw-Text $g $rp 102 $py 1590 28 "Consolas" 15 $false $false "#E2E8F0" "Near" "Center"
    $py += 36
}

Draw-Card $g 65 792 1670 85 "#EFF6FF" "#1D4ED8" 1.5 10
Draw-Text $g "INSTRUCCIÓN PARA EL ENTREGABLE FINAL: Abra Unity 2022.3.62f3 LTS -> 'Window > Analysis > Profiler', active Play Mode en 'Lvl 2.unity', pause en plena persecución de las momias guardianas y reemplace o acompañe este esquema guía con la captura real obtenida." 85 802 1630 65 "Segoe UI" 16 $false $false "#1E3A8A" "Center" "Center"

$c4.Bmp.Save((Join-Path $outDir "fig04_mockup_unity_profiler_guia.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$c4.G.Dispose(); $c4.Bmp.Dispose()

# ==============================================================================
# FIGURA 5: MOCKUP TÉCNICO GUIADO DE UNITY CONSOLE (CON RÓTULO DE HONESTIDAD)
# ==============================================================================
$c5 = New-Canvas 1800 840 "#F8FAFC"
$g = $c5.G
Draw-Card $g 24 24 1752 792 "#FFFFFF" "#1B365D" 2.5 16 $true

Draw-Card $g 45 42 1710 58 "#FEE2E2" "#DC2626" 2 10
Draw-Text $g "[ILUSTRACIÓN / GRÁFICO GENERADO — REEMPLAZAR O ACOMPAÑAR CON CAPTURA REAL DE UNITY SI APLICA]" 60 47 1680 48 "Segoe UI" 18 $true $false "#991B1B" "Center" "Center"

Draw-Text $g "ESQUEMA GUÍA DE AUDITORÍA DE INCIDENCIAS EN CONSOLA DE UNITY (Window > General > Console)" 50 112 1700 32 "Segoe UI" 20 $true $false "#0F294A" "Center" "Center"

Draw-Card $g 65 158 1670 535 "#1E1E1E" "#475569" 2 10
Draw-Card $g 65 158 1670 42 "#2D2D30" "#475569" 0 10
Draw-Text $g "Console [ESQUEMA DE TRAZABILIDAD DE LOGS, WARNINGS Y EXCEPCIONES]   |   Clear   Collapse   Error Pause   | [Info] [Warn] [Error]" 85 165 1630 28 "Consolas" 14 $true $false "#E2E8F0" "Near" "Center"

$logs = @(
    @{ Badge="LOG";   Col="#38BDF8"; Bg="#0C4A6E"; Msg="[RelicItem] ¡Reliquia recolectada: Sol! -> [RelicInventoryUI] Reliquia registrada: Sol. Progreso: 1/3.`n(Traza nominal esperada en Assets/_Scripts/RelicItem.cs:51 y RelicInventoryUI.cs:66)" },
    @{ Badge="LOG";   Col="#38BDF8"; Bg="#0C4A6E"; Msg="[AltarInteraction] ¡Puerta de salida en Caver (1) desbloqueada! -> [DoorSlideController] Puerta abierta.`n(Traza nominal esperada al reunir las 3 reliquias en Assets/_Scripts/AltarInteraction.cs:104)" },
    @{ Badge="WARN";  Col="#FACC15"; Bg="#713F12"; Msg="[Riesgo Detectado en Auditoría Estática] Codificación no UTF-8 en InteraccionHistoria.cs y nombres acoplados.`nVerificar advertencias de serialización, shaders URP o referencias faltantes al cargar MainMenú, Lvl 1 y Lvl 2." },
    @{ Badge="ERROR"; Col="#F87171"; Bg="#7F1D1D"; Msg="[Caso de Prueba de Frontera] Posible NullReferenceException en GameManager.MenuPause() / OnLight() o GameObject.Find.`nProbar teclas 'P', 'Escape' y 'L' en las 3 escenas y capturar aquí el resultado real ([PENDIENTE DE CAPTURA REAL])." }
)

$ly = 218
foreach ($lg in $logs) {
    Draw-Card $g 88 $ly 1624 102 "#27272A" $lg.Col 1.8 8
    Draw-Card $g 104 ($ly+26) 96 48 $lg.Bg $lg.Col 1.5 6
    Draw-Text $g $lg.Badge 104 ($ly+26) 96 48 "Consolas" 16 $true $false $lg.Col "Center" "Center"
    Draw-Text $g $lg.Msg 220 ($ly+14) 1475 76 "Consolas" 15 $false $false "#F1F5F9" "Near" "Center"
    $ly += 116
}

Draw-Card $g 65 710 1670 82 "#EFF6FF" "#1D4ED8" 1.5 10
Draw-Text $g "INSTRUCCIÓN PARA EL ENTREGABLE FINAL: Ejecute el recorrido completo en Play Mode con 'Window > General > Console' visible (activando contadores de Info, Warnings y Errors) e inserte la captura real para documentar la ausencia o presencia de excepciones." 85 720 1630 62 "Segoe UI" 16 $false $false "#1E3A8A" "Center" "Center"

$c5.Bmp.Save((Join-Path $outDir "fig05_mockup_unity_console_guia.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$c5.G.Dispose(); $c5.Bmp.Dispose()

# ==============================================================================
# FIGURA 6: DIAGRAMA COMPARATIVO DE OPTIMIZACIÓN (INSTANCIACIÓN VS OBJECT POOLING + IA)
# ==============================================================================
$c6 = New-Canvas 1800 900 "#F8FAFC"
$g = $c6.G
Draw-Card $g 24 24 1752 852 "#FFFFFF" "#CBD5E1" 2 18
Draw-Card $g 24 24 1752 86 "#0F294A" "#0F294A" 0 18
Draw-Text $g "ARQUITECTURA DE OPTIMIZACIÓN TÉCNICA PROPUESTA (ANTES VS. DESPUÉS)" 50 36 1700 34 "Segoe UI" 23 $true $false "#FFFFFF" "Center" "Center"
Draw-Text $g "Mitigación de GC Alloc, Object Pooling, Corrutinas Cacheadas de Visión y Sincronización Física en Unity" 50 70 1700 28 "Segoe UI" 16 $false $false "#BFD7F5" "Center" "Center"

# Columna Izquierda: ANTES (Estado Actual Observado)
Draw-Card $g 55 135 815 710 "#FEF2F2" "#DC2626" 2.5 16
Draw-Card $g 55 135 815 62 "#DC2626" "#DC2626" 0 16
Draw-Text $g "ARQUITECTURA ACTUAL (CUELLOS DE BOTELLA DETECTADOS)" 70 145 785 42 "Segoe UI" 19 $true $false "#FFFFFF" "Center" "Center"

$beforeBoxes = @(
    @{ Y=220; T="1. Ciclo Instantiate() / Destroy() Dinámico"; D="GameManager.InstansObjects() instancia prefabs y Objects.cs / RelicItem.cs ejecutan Destroy(gameObject) en juego activo -> fragmentación del Managed Heap y picos de Garbage Collector." },
    @{ Y=390; T="2. Physics.Raycast y SetDestination por Frame"; D="EnemyIA.Update() calcula Vector3.Distance dos veces, lanza Raycast sin LayerMask contra MeshCollider cada frame y olvida restaurar agente.isStopped = false tras walkUp." },
    @{ Y=560; T="3. Microasignaciones y Física Desincronizada"; D="IntermitentL.cs ejecuta 'new WaitForSeconds()' en while(true) (GC Alloc continuo) y PlayerController.Move() modifica rb.velocity dentro de Update() en vez de FixedUpdate()." }
)
foreach ($b in $beforeBoxes) {
    Draw-Card $g 85 $b.Y 755 145 "#FFFFFF" "#F87171" 2 12
    Draw-Text $g $b.T 105 ($b.Y+12) 715 30 "Segoe UI" 18 $true $false "#991B1B" "Near" "Center"
    Draw-Text $g $b.D 105 ($b.Y+48) 715 86 "Segoe UI" 16 $false $false "#1E293B" "Near" "Near"
}
Draw-Card $g 85 730 755 90 "#FEE2E2" "#B91C1C" 1.5 10
Draw-Text $g "RESULTADO: Picos de CPU en Lvl 2, asignaciones recurrentes de GC Alloc y parálisis del NavMeshAgent tras 30 s o al alcanzar objectScore == 3." 105 740 715 70 "Segoe UI" 16 $true $false "#7F1D1D" "Center" "Center"

# Flecha central de transformación
Draw-Arrow $g 875 490 925 490 "#0F294A" 5

# Columna Derecha: DESPUÉS (Arquitectura Optimizada)
Draw-Card $g 930 135 815 710 "#F0FDF4" "#16A34A" 2.5 16
Draw-Card $g 930 135 815 62 "#16A34A" "#16A34A" 0 16
Draw-Text $g "ARQUITECTURA OPTIMIZADA PROPUESTA (INGENIERÍA QA)" 945 145 785 42 "Segoe UI" 19 $true $false "#FFFFFF" "Center" "Center"

$afterBoxes = @(
    @{ Y=220; T="1. Object Pooling + Caché de Referencias"; D="Pre-instanciar objetos reutilizables en Awake() usando Queue<GameObject> y alternar SetActive(true/false). Sustituir GameObject.Find por [SerializeField] private + validaciones null." },
    @{ Y=390; T="2. Visión escalonada (0,15 s) + LayerMask + Fix IA"; D="Cachear un único 'readonly WaitForSeconds(0.15f)', usar sqrMagnitude, filtrar capas con LayerMask sobre BoxColliders y añadir 'agente.isStopped = false;' en StateStop()." },
    @{ Y=560; T="3. Cero GC Alloc + FixedUpdate + Sprite Atlas"; D="Temporizador flotante (Time.deltaTime) en luces intermitentes (0 B GC Alloc), trasladar rb.velocity a FixedUpdate() con interpolación y agrupar UI en un Sprite Atlas URP." }
)
foreach ($a in $afterBoxes) {
    Draw-Card $g 960 $a.Y 755 145 "#FFFFFF" "#4ADE80" 2 12
    Draw-Text $g $a.T 980 ($a.Y+12) 715 30 "Segoe UI" 18 $true $false "#166534" "Near" "Center"
    Draw-Text $g $a.D 980 ($a.Y+48) 715 86 "Segoe UI" 16 $false $false "#1E293B" "Near" "Near"
}
Draw-Card $g 960 730 755 90 "#DCFCE7" "#15803D" 1.5 10
Draw-Text $g "IMPACTO ESPERADO: 0 B de GC Alloc por fotograma, ~89 % menos consultas Raycast en CPU, IA 100 % funcional y estabilidad sostenida de 30–60 FPS." 980 740 715 70 "Segoe UI" 16 $true $false "#14532D" "Center" "Center"

$c6.Bmp.Save((Join-Path $outDir "fig06_diagrama_optimizacion_pooling_raycast.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$c6.G.Dispose(); $c6.Bmp.Dispose()

Write-Host "Successfully generated 6 QA PNG diagrams in $outDir"
Get-ChildItem $outDir | Select-Object Name, Length

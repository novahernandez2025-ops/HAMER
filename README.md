# HAMER — 3D Game Asset Optimizer

HAMER es un espacio de trabajo para inspeccionar recursos 3D destinados a videojuegos, con Unity como destino prioritario y compatibilidad prevista para flujos de Blender.

## Estado actual: prototipo 0.1.0

- Importación de modelos GLB 2.0.
- Visor 3D interactivo en el navegador: órbita, zoom y paneo.
- Diagnóstico de vértices, triángulos, mallas, primitivas, materiales, nodos, esqueletos, animaciones e imágenes.
- Análisis local en navegador cuando no se configura `VITE_API_URL`.
- API FastAPI inicial para inspección GLB.
- El archivo original se conserva sin modificaciones.

## Iniciar la aplicación

Requisitos: Node.js 20 o superior.

```bash
cd frontend
npm install
npm run dev
```

Abre la dirección local que indique Vite (normalmente http://localhost:5173).

## Prueba funcional manual

1. Abre HAMER en el navegador.
2. Pulsa **Importar modelo** o arrastra un archivo `.glb` al visor.
3. Comprueba que aparece el modelo 3D y que puedes girarlo, acercarlo y alejarlo.
4. Revisa el panel **Propiedades** y el **Diagnóstico del modelo**.
5. Comprueba los valores de vértices, triángulos, mallas, materiales, animaciones, esqueletos, texturas y tamaño.
6. Pulsa la X del visor para retirar el modelo; el panel debe volver al estado vacío.
7. Intenta cargar un archivo que no sea GLB: debe aparecer un mensaje indicando que el formato no está admitido.
8. Prueba un GLB dañado: debe mostrarse un error de lectura y la aplicación debe seguir respondiendo.

## Pruebas automatizadas

Desde la raíz del repositorio:

```bash
python -m pip install -r backend/requirements.txt
python -m pytest -q
```

Las pruebas verifican el conteo de geometría en un GLB mínimo, el rechazo de cabeceras y chunks inválidos, la respuesta del endpoint de análisis y el rechazo de extensiones no compatibles. GitHub Actions ejecuta estas pruebas en cada push y pull request.

El workflow de publicación también compila el frontend con TypeScript y Vite antes de desplegarlo en GitHub Pages.

## Arquitectura

- `frontend/`: React, TypeScript, Vite y Three.js.
- `backend/`: API FastAPI para validación y análisis.
- `processing/`: futura optimización de geometría, texturas y adaptadores Blender.
- `ai/`: futura integración con APIs externas y modelos locales.
- `workers/`: futura ejecución de tareas pesadas en segundo plano.

## Hoja de ruta

1. Optimización de geometría, limpieza de mallas y LOD.
2. Optimización de texturas PBR y compresión KTX2.
3. Conversión de formatos FBX/OBJ y exportación.
4. Gestión de esqueletos y animaciones.
5. Generación asistida por IA y procesamiento cloud.

## Vista web

https://novahernandez2025-ops.github.io/HAMER/

## Limitaciones conocidas

La versión 0.1.0 no realiza todavía reducción de polígonos, compresión de texturas, conversión FBX/OBJ, procesamiento cloud ni generación IA. Esas funciones están contempladas en la hoja de ruta. La interfaz muestra esas secciones como próximas funciones; no deben interpretarse como herramientas activas.

El visor y el análisis local requieren un navegador moderno con WebGL habilitado. El endpoint de backend no está conectado por defecto al sitio estático de GitHub Pages.

No almacenes claves API en el frontend ni subas secretos al repositorio.

## Licencia

Pendiente de elección. No se ha seleccionado una licencia para redistribución.

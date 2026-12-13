# HAMER — 3D Game Asset Optimizer

HAMER es un optimizador modular de recursos 3D para videojuegos. El destino prioritario es Unity, con compatibilidad prevista para flujos de trabajo de Blender.

## Estado actual: prototipo 0.1.0

- Importación de modelos GLB 2.0.
- Visor 3D interactivo en el navegador.
- Diagnóstico de vértices, triángulos, mallas, primitivas, materiales, nodos, esqueletos, animaciones e imágenes.
- Análisis local en navegador cuando no se configura una API.
- API FastAPI inicial para inspección GLB.
- El archivo original se conserva sin modificaciones.

## Probar la aplicación

Requiere Node.js 20 o superior.

```bash
cd frontend
npm install
npm run dev
```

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

URL prevista de GitHub Pages: https://novahernandez2025-ops.github.io/HAMER/

La publicación depende de que el workflow de GitHub Actions termine correctamente y de que GitHub Pages esté habilitado con **GitHub Actions** como fuente.

## Limitaciones

La versión 0.1.0 no realiza todavía reducción de polígonos, compresión de texturas, conversión FBX/OBJ, procesamiento cloud ni generación IA. Esas funciones están contempladas en la hoja de ruta.

No almacenes claves API en el frontend ni subas secretos al repositorio.

## Licencia

Pendiente de elección. No se ha seleccionado una licencia para redistribución.

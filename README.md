# HAMER — 3D Game Asset Optimizer

Prototipo web para inspeccionar modelos GLB y preparar recursos 3D para videojuegos, con Unity como destino prioritario.

## Estado 0.1.0

- Importación de archivos GLB 2.0.
- Visualización 3D interactiva en navegador.
- Análisis local de vértices, triángulos, mallas, materiales, imágenes, nodos, esqueletos y animaciones.
- El archivo original no se modifica.

## Vista web

La aplicación se publica mediante GitHub Pages en: https://novahernandez2025-ops.github.io/HAMER/

## Ejecutar localmente

Requisitos: Node.js 20+.

```bash
cd frontend
npm install
npm run dev
```

## Arquitectura prevista

- `frontend/`: React, TypeScript, Vite y Three.js.
- `backend/`: API FastAPI para procesamiento cloud futuro.
- `processing/`: adaptadores de geometría, texturas y Blender.
- `ai/`: proveedores de generación de recursos mediante IA.
- `workers/`: tareas de procesamiento en segundo plano.

## Limitaciones actuales

Esta versión analiza GLB en el navegador. Todavía no implementa reducción de polígonos, compresión de texturas, procesamiento cloud ni generación IA. Esas funciones se desarrollarán por etapas.

## Publicación

El workflow de GitHub Actions compila `frontend/` y despliega `frontend/dist` en GitHub Pages. En Settings → Pages, selecciona GitHub Actions como fuente de despliegue.

## Licencia

Pendiente de elección. No se ha concedido todavía una licencia de redistribución.

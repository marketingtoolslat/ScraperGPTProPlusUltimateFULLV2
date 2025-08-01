# 🚀 ScraperGPT Pro++ FULLSTACK

ScraperGPT Pro++ es una solución integral para extraer, analizar y visualizar información desde la Facebook Ads Library.

---

## ✅ ¿Qué incluye?

- 🔎 Scraping dinámico con `Playwright` y `BeautifulSoup`
- 🧠 Backend con Flask (`/scrape`) para procesar URLs de anuncios
- 🎛 Frontend con Gradio para ingresar múltiples URLs y ver resultados
- 📤 Exportación automática (listo para conectar con Google Sheets)
- 🛠 Deploy 100% automatizado en [Render.com](https://render.com)

---

## 📂 Estructura del proyecto

| Archivo              | Descripción |
|----------------------|-------------|
| `dashboard_full.py`  | UI en Gradio que consume el backend |
| `backend_scraper.py` | API Flask que hace scraping de páginas |
| `start.sh`           | Ejecuta backend + frontend |
| `requirements.txt`   | Dependencias del proyecto |
| `render.yaml`        | Configuración lista para deploy |
| `README.md`          | Este documento |

---

## 🚀 ¿Cómo desplegar?

1. Subí este proyecto a un repositorio en GitHub
2. Entrá a [https://render.com](https://render.com)
3. Clic en **"New Web Service"**
4. Seleccioná tu repo y asegurate de:
   - ✅ **Build Command**: `pip install -r requirements.txt`
   - ✅ **Start Command**: `bash start.sh`

---

## 💡 Notas útiles

- El frontend corre en el puerto `7860`
- El backend Flask responde en `localhost:81/scrape`
- Puedes ajustar el scraping para extraer más campos
- Preparado para integración con GPTs como Modelator 3060L KN

---

## 📄 Licencia

MIT — libre para usar, mejorar y lanzar tu propia versión.

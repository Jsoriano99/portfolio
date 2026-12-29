"""Genera el CV en ES y EN con el formato de la plantilla del mentor. Uso: python build.py [carpeta_salida]"""
import subprocess, sys
from pathlib import Path

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
GH = 'https://github.com/Jsoriano99/'
A = lambda repo, text: f'<a href="{GH}{repo}">{text}</a>'

CV = {
 'ES': dict(
  file='CV_Jorge_Soriano_ES', exp='EXPERIENCIA PROFESIONAL', edu='FORMACIÓN', extra='INFORMACIÓN ADICIONAL',
  company='FREELANCE Y NEGOCIO PROPIO, Córdoba, España', role='Analista de Datos', date='2025 - Actualidad',
  bullets=[
   '<b>Slocal, captación de clientes con SEO local (negocio propio):</b> creo y mantengo 4 webs de alquiler de furgonetas, cuyas impresiones en Google crecieron un 91 % entre dos periodos de 28 días (de 1.955 a 3.732). Cada semana analizo en Google Search Console los clics, las impresiones y la posición media por página y consulta, y priorizo los cambios de cada ciudad.',
   '<b>Panel de leads con SQL (Slocal):</b> diseñé la base de datos SQL (Cloudflare D1) que guarda cada solicitud del formulario con su página, vehículo, fecha y campaña, y un panel de control que muestra con consultas SQL los leads por web, vehículo y estado, y su tasa de conversión a cliente.',
   f'<b>Scoring y segmentación de leads ({A("gmb-lead-finder", "GMB Lead Finder")}):</b> construí un pipeline de Extracción, Transformación y Carga (ETL) en Python y pandas que valida fichas de Google My Business, descarta las que no cumplen los requisitos y puntúa el resto de 0 a 100 con 7 criterios. Incluye un dashboard en Streamlit, exportación a CSV y Excel, y 69 tests automatizados con pytest que aseguran que cada puntuación se puede revisar.',
  ],
  proj='PROYECTOS',
  pbul=[
   f'<b>{A("issbc-diagnostico-conocimiento", "Diagnóstico de averías con un LLM local")} (trabajo de asignatura):</b> desarrollé en Python una aplicación de escritorio que envía los síntomas de un PC a un modelo de lenguaje (LLM) ejecutado en local con Ollama y muestra su diagnóstico junto al de un motor de reglas, para compararlos. Los datos no salen del equipo.',
   f'<b>Extracción de precios de Amazon ({A("amazon-web-scraper", "Amazon Web Scraper")}):</b> desarrollé en Python y Playwright una herramienta que recorre una lista de productos con un navegador automatizado, recoge el título y el precio de cada uno y los guarda en un CSV listo para analizar.',
  ],
  school='UNIVERSIDAD DE CÓRDOBA, España - Ingeniería Informática', sdate='',
  ebul=[
   f'<b>{A("runner-performance-dashboard", "Panel de rendimiento para corredores")} (en curso):</b> analicé en Python y pandas una exportación de Apple Health de unos 940 MB, leída por partes para no cargarla entera en memoria. De 133 carreras identifiqué 69 válidas y 18 comparables entre sí, y documenté cada decisión de limpieza y calidad de datos. Siguiente fase: dashboard y modelo predictivo.',
  ],
  course='ANALYTICS &amp; AUTOMATION ACADEMY - Formación en análisis de datos', cdate='En curso',
  cbul=[f'<b>{A("sql-data-analytics-project", "Proyecto de análisis con SQL")} (en curso):</b> uní y revisé en MySQL 3 ficheros mensuales con 99.099 sesiones de Google Merchandise Store y medí la conversión y los ingresos por canal. Referral convierte un 6,58 %, frente al 3,05 % de media, y aporta el 44 % de los ingresos. Siguiente fase: recomendaciones.'],
  lines=[('Competencias técnicas', 'SQL (MySQL, PostgreSQL, SQLite, Oracle PL/SQL), Python (pandas, Playwright, Pydantic, pytest), Streamlit, Jupyter, Google Search Console, Git, GitHub. Análisis de datos, limpieza de datos, calidad de datos, ETL, visualización de datos, dashboards, KPI, informes, web scraping.'),
         ('Idiomas', 'Español (nativo), inglés (intermedio).')],
  ih='Intereses', ints=['Corredor: desde 2023 registro mis entrenamientos, y esos datos son la base de mi panel para corredores.', 'Servidor propio en casa, que administro desde la terminal para aprender redes y seguridad.']),
 'EN': dict(
  file='CV_Jorge_Soriano_EN', exp='PROFESSIONAL EXPERIENCE', edu='EDUCATION', extra='ADDITIONAL INFORMATION',
  company='FREELANCE AND OWN BUSINESS, Córdoba, Spain', role='Data Analyst', date='2025 - Present',
  bullets=[
   '<b>Slocal, lead generation with local SEO (own business):</b> I build and maintain 4 van rental websites, whose Google impressions grew by 91% between two 28-day periods (from 1,955 to 3,732). Every week I analyse clicks, impressions and average position by page and query in Google Search Console, and prioritise the changes for each city.',
   '<b>Lead dashboard with SQL (Slocal):</b> designed the SQL database (Cloudflare D1) that stores each form request with its page, vehicle, date and campaign, and a dashboard that uses SQL queries to show leads by website, vehicle and status, and their conversion rate to customer.',
   f'<b>Lead scoring and segmentation ({A("gmb-lead-finder", "GMB Lead Finder")}):</b> built an Extract, Transform, Load (ETL) pipeline in Python and pandas that validates Google My Business listings, discards those that do not meet the requirements and scores the rest from 0 to 100 using 7 criteria. It includes a Streamlit dashboard, CSV and Excel export, and 69 automated pytest tests that keep every score auditable.',
  ],
  proj='PROJECTS',
  pbul=[
   f'<b>{A("issbc-diagnostico-conocimiento", "Fault diagnosis with a local LLM")} (university coursework):</b> developed a desktop application in Python that sends PC symptoms to a large language model (LLM) running locally on Ollama and shows its diagnosis next to that of a rule engine, so they can be compared. The data never leaves the computer.',
   f'<b>Amazon price extraction ({A("amazon-web-scraper", "Amazon Web Scraper")}):</b> built a tool in Python and Playwright that goes through a list of products with an automated browser, collects the title and price of each one and saves them to a CSV ready to analyse.',
  ],
  school='UNIVERSITY OF CÓRDOBA, Spain - Computer Engineering', sdate='',
  ebul=[
   f'<b>{A("runner-performance-dashboard", "Performance dashboard for runners")} (in progress):</b> analysed an Apple Health export of about 940 MB in Python and pandas, reading it in parts to avoid loading it all into memory. Out of 133 runs, identified 69 valid and 18 comparable ones, and documented every data cleaning and data quality decision. Next phase: dashboard and predictive model.',
  ],
  course='ANALYTICS &amp; AUTOMATION ACADEMY - Data analytics training', cdate='In progress',
  cbul=[f'<b>{A("sql-data-analytics-project", "SQL analytics project")} (in progress):</b> combined and checked 3 monthly files with 99,099 Google Merchandise Store sessions in MySQL, and measured conversion and revenue by channel. Referral converts at 6.58%, against a 3.05% average, and brings 44% of revenue. Next phase: recommendations.'],
  lines=[('Technical Skills', 'SQL (MySQL, PostgreSQL, SQLite, Oracle PL/SQL), Python (pandas, Playwright, Pydantic, pytest), Streamlit, Jupyter, Google Search Console, Git, GitHub. Data analysis, data cleaning, data quality, ETL, data visualisation, dashboards, KPIs, reporting, web scraping.'),
         ('Languages', 'Spanish (native), English (intermediate).')],
  ih='Interests', ints=['Runner: I have recorded my training since 2023, and that data is the basis of my running dashboard.', 'Home server, which I manage from the terminal to learn about networks and security.']),
}

CSS = '''@page{size:A4;margin:11mm 13mm}*{box-sizing:border-box}
body{font:9.7pt/1.33 Arial,"Liberation Sans",sans-serif;color:#000;margin:0}a{color:#000;text-decoration:underline}
h1{font-size:15pt;text-align:center;margin:0 0 4px}.c{text-align:center;white-space:nowrap;font-size:9.4pt;margin:0 0 9px}
h2{font-size:10pt;margin:11px 0 5px;padding-top:9px;border-top:.8px solid #555}
.r{display:flex;justify-content:space-between;font-weight:700;gap:12px;margin-top:5px}
ul{margin:3px 0 0;padding-left:20px}li{margin-bottom:4px}p{margin:0 0 4px}'''

def ul(items): return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
def row(a, b): return f'<div class="r"><span>{a}</span><span>{b}</span></div>'

for lang, d in CV.items():
    body = (f'<h1>JORGE SORIANO PIJUÁN</h1><p class="c"><a href="mailto:jsorianopijuan99@gmail.com">jsorianopijuan99@gmail.com</a> '
            f'&nbsp;<b>LinkedIn:</b> <a href="https://www.linkedin.com/in/jorge-soriano-piju%C3%A1n/">jorge-soriano-pijuán</a> '
            f'&nbsp;<b>GitHub:</b> <a href="https://github.com/Jsoriano99">Jsoriano99</a> '
            f'&nbsp;<b>Web:</b> <a href="https://jsoriano99.github.io/portfolio/">jsoriano99.github.io/portfolio</a></p>'
            f'<h2>{d["exp"]}</h2><b>{d["company"]}</b>{row(d["role"], d["date"])}{ul(d["bullets"])}'
            f'<h2>{d["proj"]}</h2>{ul(d["pbul"])}'
            f'<h2>{d["edu"]}</h2>{row(d["school"], d["sdate"])}{ul(d["ebul"])}{row(d["course"], d["cdate"])}{ul(d["cbul"])}'
            f'<h2>{d["extra"]}</h2>' + ''.join(f'<p><b>{k}:</b> {v}</p>' for k, v in d['lines']) + f'<b>{d["ih"]}:</b>{ul(d["ints"])}')
    src = OUT / f'{d["file"]}.html'
    src.write_text(f'<!DOCTYPE html><html lang="{lang.lower()}"><meta charset="utf-8"><title>{d["file"]}</title><style>{CSS}</style>{body}</html>', encoding='utf-8')
    subprocess.run(['google-chrome', '--headless', '--no-sandbox', '--no-pdf-header-footer', f'--print-to-pdf={OUT / (d["file"] + ".pdf")}', src.as_uri()], check=True, capture_output=True)
    src.unlink()

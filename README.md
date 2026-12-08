# Simulacion numerica de Navier-Stokes - Grupo 7

**Juan camilo gonzalez bernal**

**Juan camilo lopez quintana**

**Valentina montezuma gonzalez**

**Angie melissa ocoro hurtado**

Proyecto final de la asignatura **Simulacion y Computacion Numerica** de la
Universidad del Valle. El programa calcula un campo de velocidades para un
flujo bidimensional y estudia la solucion mediante metodos numericos e
interpolacion.

## Contenido

El programa ejecuta, en orden, las siguientes etapas:

1. Discretiza las ecuaciones de velocidad en una malla de `50 x 5` nodos
   (250 incognitas por cada componente, `Vx` y `Vy`).
2. Construye los residuos y los Jacobianos, y compara el Jacobiano analitico
   con una aproximacion por diferencias finitas.
3. Analiza la estructura de los Jacobianos y compara cinco metodos para
   resolver sistemas lineales: Richardson, Jacobi, Gauss-Seidel, gradiente
   descendiente y gradiente conjugado.
4. Resuelve el sistema no lineal con Newton-Raphson usando la inversa y
   Gauss-Seidel, y compara las soluciones.
5. Interpola perfiles y campos de velocidad con diferencias divididas de
   Newton, forma de Lagrange y splines lineales, cuadraticos y cubicos
   naturales.
6. Compara los interpolantes con nodos de prueba que no se usaron para
   construirlos y genera el campo de velocidad interpolado.

Las condiciones de frontera y parametros numericos se encuentran al inicio
de `src/avanceiv_grupo7.py`. Entre los valores actuales estan la velocidad de
entrada `Vx = 0.1`, `Vy = 0.001`, la tolerancia de Newton `1e-15` y la malla de
`50 x 5`.

## Estructura del proyecto

```text
.
├── main.py                         # Punto de entrada: ejecuta todo el flujo
├── requirements.txt                # Dependencias de Python
├── src/
│   └── avanceiv_grupo7.py          # Metodos numericos, simulacion y graficas
├── Notebook/
│   ├── notebookSimulacion.ipynb    # Desarrollo interactivo en Jupyter
│   └── *.png                       # Graficas de apoyo del notebook
└── resultados/                     # Se crea al ejecutar; contiene las graficas
```

`main.py` conserva el codigo de calculo en un unico script, configura una
ejecucion no interactiva y guarda los resultados en `resultados/`, sin depender
de la carpeta desde la que se lance el comando. Las graficas se guardan como
archivos PNG; no se abren ventanas durante la ejecucion.

## Requisitos

- Python 3.10 o posterior.
- NumPy.
- Matplotlib.

## Instalacion y ejecucion

Clona el repositorio y entra a su carpeta:

```bash
git clone https://github.com/trijuank/Proyecto-Simulacion-Grupo-7-2026-2.git
cd Proyecto-Simulacion-Grupo-7-2026-2
```

Crea y activa un entorno virtual. En Windows con PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instala las dependencias y ejecuta el proyecto:

```bash
python -m pip install -r requirements.txt
python main.py
```

La ejecucion realiza todas las etapas del proyecto y escribe las graficas en
`resultados/`. El programa imprime en la terminal las iteraciones, residuos,
comparaciones y resultados numericos. Por el calculo iterativo de los sistemas,
la ejecucion completa puede tardar varios minutos dependiendo del equipo.

## Archivos generados

Al finalizar correctamente se generan en `resultados/`:

- `patron_Jxx.png`: patron disperso del Jacobiano.
- `newton_residuo.png`: convergencia de Newton-Raphson.
- `campos_velocidad.png`: componentes de velocidad calculadas.
- `a4_perfil_newton_lagrange.png`: perfil transversal e interpolacion.
- `a4_comparacion_splines.png`: comparacion de los interpolantes.
- `a4_campo_interpolado.png`: campo de velocidad interpolado.

La carpeta `resultados/` esta excluida de Git para no subir archivos
reproducibles por accidente. Si se desea versionar alguna figura, se puede
copiar manualmente a una carpeta de documentacion, por ejemplo `Notebook/`.

## Subir cambios a GitHub

Antes de crear un commit, revisa que archivos se van a incluir:

```bash
git status
```

Luego agrega los archivos del proyecto, crea el commit y subelo a la rama
correspondiente:

```bash
git add README.md .gitignore requirements.txt main.py src/ Notebook/
git commit -m "Organiza ejecucion del proyecto de simulacion"
git branch --show-current
git push -u origin <nombre-de-la-rama>
```

Reemplaza `<nombre-de-la-rama>` por el nombre que muestre `git branch
--show-current` (por ejemplo, `main`).

# Regla Maestra de Diseño de Intranet: Shadcn UI + Paleta Institucional

### Sistema de Gestión Escolar — Planteles de Aplicación "Guamán Poma de Ayala" (UNSCH)
**Ámbito de Aplicación:** Frontend Interno, Dashboards, Intranet y Módulos de Squads 1 al 5 (`frontend/app/(intranet)/` y `frontend/modules/squads/`).

---

## 1. Declaración de Principios y Estándar Oficial

Toda nueva pantalla, componente o refactorización del sistema interno/intranet debe construirse **exclusivamente bajo la arquitectura y componentes de [shadcn/ui](https://ui.shadcn.com/)** combinados con la **paleta de color institucional oficial**.

1. **Código en el Proyecto (No librerías cerradas):** Los componentes residen como código fuente TypeScript en `frontend/components/ui/` (copiables y auditables), construidos con primitivas de Radix UI (`@radix-ui/react-*`), Tailwind CSS y la función utilitaria `cn` (`frontend/lib/utils.ts`).
2. **Cero Estilos Ad-hoc o Inline:** Queda prohibido escribir CSS suelto, estilos inline arbitrarios o divs genéricos cuando exista un componente canónico de shadcn/ui (`Button`, `Dialog`, `DropdownMenu`, `Card`, `Table`, `Badge`, `Tabs`, `Input`, `Select`, `Tooltip`, etc.).
3. **Coexistencia con PrimeReact Guardian:** En módulos con tablas complejas ya existentes (Modo Excel del Squad 3), PrimeReact se mantiene alineado visualmente a través del tema `unsch-lara.css`, mientras que toda la carcasa, formularios, modales, barras y vistas ejecutivas migran y se homogenizan con **shadcn/ui**.

---

## 2. Paleta Oficial Institucional y Mapeo de Tokens shadcn/ui

Toda variable semántica de shadcn/ui (`globals.css`) debe consumir estrictamente los tokens del colegio y la UNSCH:

| Token Semántico shadcn | Variable CSS Institucional | Color Hex Real | Uso en la Intranet |
|---|---|:---:|---|
| `--primary` | `--primary-colors-primary-brand` | `#4F000B` | **Borgoña Institucional:** Botones primarios, encabezados activos, branding principal. |
| `--primary-foreground` | `--primary-colors-secondary-brand` | `#FFFFFF` | Texto en botones y superficies primarias. |
| `--secondary` | `--accent-colors-ivory` | `#FAF7F3` | Fondo de tarjetas secundarias, badges suaves. |
| `--secondary-foreground` | `--secondary-colors-primary-brand-dark` | `#3A0008` | Texto sobre superficies secundarias. |
| `--accent` | `--accent-colors-gold` | `#AF8846` | **Dorado Académico:** Estados de mérito, calificaciones destacadas, acentos interactivos. |
| `--accent-foreground` | `--secondary-colors-gray-900` | `#202020` | Texto sobre superficies doradas. |
| `--muted` | `--secondary-colors-gray-100` | `#F6F6F6` | Fondos de inputs deshabilitados, áreas inactivas. |
| `--muted-foreground` | `--secondary-colors-gray-600` | `#626262` | Textos secundarios, timestamps, descripciones. |
| `--destructive` | `--utilities-error` | `#D04343` | Bajas lógicas, alertas críticas de deserción, advertencias. |
| `--destructive-foreground` | `--primary-colors-secondary-brand` | `#FFFFFF` | Texto sobre botones destructivos. |
| `--border` / `--input` | `--secondary-colors-gray-200` | `#EAEAEA` | Bordes limpios de 1px en tarjetas y campos de texto. |
| `--ring` | `--primary-colors-primary-brand-light` | `#8F1025` | Anillo de foco accesible para accesibilidad (WCAG 2.1 AA). |

---

## 3. Catálogo Obligatorio de Componentes shadcn/ui

Al construir pantallas de la intranet, utilizar los equivalentes oficiales de `ui.shadcn.com`:

* **Estructura y Contenedores:** `Card`, `CardHeader`, `CardTitle`, `CardDescription`, `CardContent`, `CardFooter`.
* **Navegación y Vistas:** `Tabs`, `TabsList`, `TabsTrigger`, `TabsContent` (para submódulos internos).
* **Entrada de Datos:** `Input`, `Textarea`, `Select`, `Checkbox`, `RadioGroup`, `Switch`, `Label`.
* **Interacción y Modales:** `Dialog`, `AlertDialog` (confirmaciones críticas), `Sheet` (paneles laterales tipo drawer), `DropdownMenu`.
* **Feedback y Telemetría:** `Badge` (estados de matrícula, CNEB AD/A/B/C), `Skeleton` (estados de carga), `Progress`, `Tooltip`.
* **Tablas de Datos:** `Table`, `TableHeader`, `TableRow`, `TableHead`, `TableCell`, `TableBody`.

---

## 4. Reglas de Composición e Implementación de Código

1. **Uso de la función utilitaria `cn()`:**
   Siempre combinar clases condicionales con `cn()` (`clsx` + `tailwind-merge`) desde `@/lib/utils`.
   ```tsx
   import { cn } from "@/lib/utils";
   // Correcto:
   <div className={cn("rounded-2xl border border-gray-200 bg-white p-6 shadow-sm", isActive && "border-brand ring-1 ring-brand")}>
   ```

2. **Tipografía y Escala:**
   * Títulos de página: `font-heading font-black text-2xl tracking-tight text-gray-900`.
   * Subtítulos / Módulos: `font-mono text-xs uppercase tracking-wider text-gray-500`.
   * Cuerpo de texto: `font-sans text-sm text-gray-700`.

3. **Bordes y Sombras Estandarizadas:**
   * Radios: `rounded-2xl` para tarjetas y modales; `rounded-xl` para botones e inputs.
   * Sombras: `shadow-sm` para reposo; `hover:shadow-md` para elementos clicables interactivos.

4. **Microinteracciones y Rendimiento:**
   * Transiciones suaves: `transition-colors duration-150 ease-out`.
   * Prohibido animaciones pesadas que bloqueen los 60 FPS requeridos en planillas de notas.

---

## 5. Separación Estricta: Landing Pública vs. Intranet shadcn/ui

* **Público (`app/(landing)/`):** Protegido por la suite **Landing Design Guardian** (`/landing-aplicar`). Prohibido alterar su identidad de marketing o su markup de landing existente.
* **Privado (`app/(intranet)/`):** Rige la presente regla de **shadcn/ui**. Toda interacción interna es limpia, sobria, técnica y orientada a la productividad académica.

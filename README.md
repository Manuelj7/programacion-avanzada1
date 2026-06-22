# 🚀 Sistema de Gestión de Ventas y Pedidos con Django

> Proyecto académico desarrollado con **Django**, enfocado en la administración de clientes, productos, pedidos y reportes de ventas mediante una arquitectura web moderna basada en el patrón **MVT (Model - View - Template)**.

---

## 📋 Descripción General

Este sistema permite gestionar de manera eficiente la información relacionada con clientes, productos y pedidos, incorporando herramientas de búsqueda, edición, filtrado y generación de reportes estadísticos para facilitar la toma de decisiones.

El proyecto fue desarrollado utilizando **Python**, **Django**, **SQLite**, **HTML**, **Bootstrap** y el ORM de Django para la gestión de la base de datos.

---

# 🏗 Arquitectura de Django: ¿Qué función cumple cada componente?

Para comprender mejor cómo interactúan los elementos del sistema, imaginemos que toda la aplicación funciona como un restaurante.

---

## 🗄 Models (La Base de Datos / El Almacén)

Los modelos representan la estructura de los datos dentro de la aplicación.

Cada modelo define una entidad del sistema, por ejemplo:

* Cliente
* Producto
* Pedido
* DetallePedido

### Función principal

Los modelos permiten que Django gestione automáticamente la base de datos mediante su ORM (Object Relational Mapping), evitando la necesidad de escribir consultas SQL manualmente.

Gracias a esto podemos trabajar directamente con objetos Python:

```python
cliente = Cliente.objects.get(id=8)
```

Django traduce automáticamente esta instrucción en una consulta SQL válida.

---

## 🌐 URLs (El Recepcionista)

Las URLs son las rutas que permiten acceder a las diferentes funcionalidades del sistema.

Ejemplos:

```text
/clientes/
/clientes/editar/8/
/pedidos/
/productos/
```

### Función principal

Cuando un usuario solicita una página, Django revisa las URLs configuradas y determina qué vista debe ejecutarse.

En otras palabras:

> Las URLs reciben la solicitud y la envían al lugar correcto.

---

## ⚙️ Views (La Lógica del Negocio)

Las vistas contienen toda la inteligencia de la aplicación.

Son funciones o clases encargadas de:

* Procesar solicitudes.
* Consultar la base de datos.
* Validar información.
* Calcular resultados.
* Preparar datos para mostrarlos al usuario.

Ejemplo:

```python
def editar_cliente(request, id):
    cliente = Cliente.objects.get(id=id)
    return render(request, 'registrar_cliente.html', {
        'cliente': cliente,
        'es_edicion': True
    })
```

### Función principal

Actúan como intermediarias entre los modelos y la interfaz visual.

---

## 🎨 Templates (La Interfaz)

Los templates son los archivos HTML que visualiza el usuario.

Utilizan el motor de plantillas de Django para generar contenido dinámico:

```html
<input value="{{ cliente.nombre }}">
```

```html
{% for pedido in pedidos %}
```

```html
{% if mensaje %}
```

### Función principal

Transformar los datos enviados por las vistas en una interfaz amigable para el usuario.

---

# 🔄 Flujo Completo de Funcionamiento

Cada vez que un usuario interactúa con el sistema ocurre el siguiente proceso:

```text
Usuario presiona "Editar Cliente"
          │
          ▼
URL detecta la ruta:
/clientes/editar/8/
          │
          ▼
La View recibe el ID 8
          │
          ▼
Consulta al Modelo Cliente
          │
          ▼
El Modelo obtiene los datos desde la Base de Datos
          │
          ▼
La View prepara la información
          │
          ▼
Renderiza registrar_cliente.html
          │
          ▼
El Template rellena automáticamente los campos
          │
          ▼
El usuario visualiza el formulario listo para editar
```

---

# 🛠 Funcionalidades Implementadas

Durante el desarrollo del proyecto se construyeron y optimizaron diversos módulos fundamentales.

---

## 👥 Gestión de Clientes

### Características

* Registro de clientes.
* Edición de clientes existentes.
* Reutilización inteligente del formulario.
* Precarga automática de datos al editar.

### Beneficios

* Menor duplicación de código.
* Mejor experiencia de usuario.
* Mantenimiento más sencillo.

---

## 📦 Gestión de Productos

### Mejoras realizadas

* Corrección de errores de enrutamiento.
* Solución de conflictos `NoReverseMatch`.
* Integración adecuada entre listas y formularios.

### Resultado

Navegación estable entre los módulos de productos.

---

## 📋 Gestión de Pedidos

### Funcionalidades

* Registro de pedidos.
* Administración de estados.
* Asociación con clientes.
* Gestión de detalles de pedido.

---

## 🔍 Búsqueda y Filtrado Avanzado

Se implementó un sistema de búsqueda en tiempo real que permite filtrar pedidos mediante:

### Filtros disponibles

* Estado del pedido.
* Fecha específica.
* Combinación de múltiples criterios.

### Ventajas

* Mayor rapidez en consultas.
* Conservación automática de filtros después de recargar la página.
* Mejor experiencia de navegación.

---

## 🎨 Interfaz y Experiencia de Usuario

Se realizaron mejoras visuales utilizando Bootstrap.

### Cambios implementados

* Corrección de botones de navegación.
* Optimización de encabezados.
* Uso de:

```html
d-flex
gap-2
```

para mantener una distribución ordenada y profesional.

### Resultado

Una interfaz más limpia, intuitiva y consistente.

---

## 📊 Reportes e Inteligencia de Negocio

Se desarrolló un módulo estadístico capaz de generar información relevante para la toma de decisiones.

### Indicadores generados

* Ventas semanales.
* Ventas mensuales.
* Volumen de pedidos.
* Totales automáticos.

### Mejora importante

Los valores monetarios son calculados automáticamente a partir de los detalles del pedido, evitando errores producidos por ingreso manual.

---

# 🧰 Tecnologías Utilizadas

| Tecnología  | Uso                    |
| ----------- | ---------------------- |
| Python      | Lógica del sistema     |
| Django      | Framework Backend      |
| SQLite      | Base de datos          |
| HTML5       | Estructura de páginas  |
| Bootstrap 5 | Diseño visual          |
| CSS3        | Estilos personalizados |
| Git         | Control de versiones   |
| GitHub      | Repositorio remoto     |

---

# ⚙️ Instalación del Proyecto

## Clonar repositorio

```bash
git clone https://github.com/Manuelj7/programacion-avanzada1.git
```

## Entrar al proyecto

```bash
cd programacion-avanzada1
```

## Activar entorno virtual

PowerShell:

```powershell
.\env\Scripts\Activate.ps1
```

CMD:

```cmd
env\Scripts\activate.bat
```

## Ejecutar servidor

```bash
python manage.py runserver
```

Abrir en:

```text
http://127.0.0.1:8000/
```

---

# 👨‍💻 Equipo de Desarrollo

Integrantes del proyecto:

* Jesus Manuel Torres Jimenez
* Sainner Xavit Solano Sarmiento
* Juan Pablo Arenas Lopez


---

# 🎯 Objetivo Académico

Este proyecto fue desarrollado con el propósito de aplicar los principios fundamentales del desarrollo web con Django, comprendiendo la arquitectura MVT, el manejo de bases de datos mediante ORM, la construcción de interfaces dinámicas y la implementación de procesos reales de gestión empresarial.

---

## ⭐ Conclusión

Este sistema demuestra cómo Django permite construir aplicaciones robustas, escalables y organizadas mediante la separación clara entre datos, lógica y presentación, facilitando el mantenimiento del código y el crecimiento futuro del proyecto.

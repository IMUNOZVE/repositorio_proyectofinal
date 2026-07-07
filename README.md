# Proyecto Final - EDA y Dashboard de campañas bancarias

## Descripción del proyecto

Este proyecto analiza campañas de marketing directo de una entidad bancaria. El objetivo es estudiar qué perfiles de cliente presentan mayor probabilidad de contratar un depósito a plazo y transformar el análisis en un dashboard operativo útil para seguimiento comercial.

El trabajo se centra en un EDA completo: limpieza profunda, unión de fuentes, transformación de variables, análisis descriptivo y estadístico, visualizaciones, dashboard e informe ejecutivo.

## Fuentes de datos utilizadas

Se han utilizado dos conjuntos de datos en bruto:

1. `bank-additional.csv`: información de campañas bancarias, perfil del cliente, variables económicas, duración de contacto y resultado comercial.
2. `customer-details.xlsx`: información complementaria del cliente, ingresos, composición del hogar, antigüedad y visitas web.

Ambos datasets se integran mediante el identificador del cliente y dan lugar a dos salidas analíticas:

- `base_analitica_contactos.csv`: base depurada a nivel contacto-cliente.
- `panel_mensual_campana.csv`: dataset final operativo en formato panel mensual, con 258,000 filas y 32 columnas.

La creación del panel mensual está documentada porque permite analizar la campaña de forma temporal y, además, cumple el requisito de trabajar con un conjunto final superior a 50.000 filas y 20 columnas.

## Estructura del proyecto

```text
Proyecto_Final_EDA_Banca/
├── data/
│   ├── raw/                # Datos originales
│   └── processed/          # Datos limpios y transformados
├── notebooks/              # Notebook principal del EDA
├── src/                    # Funciones reutilizables
├── images/                 # Visualizaciones generadas
├── dashboard/              # Dashboard operativo en Excel
├── docs/                   # Informe y documentación
├── tests/                  # Pruebas básicas del código
├── README.md
└── requirements.txt
```

## Instalación y requisitos

Proyecto desarrollado con Python 3. Requiere las siguientes librerías:

```bash
pip install -r requirements.txt
```

Librerías principales:

- pandas
- numpy
- matplotlib
- xlsxwriter
- python-docx
- reportlab
- pytest

## Metodología

1. Carga de datos originales.
2. Limpieza de columnas técnicas e inconsistencias.
3. Conversión de fechas en castellano a formato fecha.
4. Tratamiento de valores nulos con imputaciones conservadoras.
5. Unión de fuentes mediante el identificador del cliente.
6. Creación de variables derivadas: tramos de edad, cuartiles de ingresos, duración en minutos, intensidad de campaña, score comercial y segmentos.
7. Construcción de un panel mensual operativo para análisis temporal.
8. Análisis descriptivo y estadístico.
9. Visualización de resultados.
10. Construcción del dashboard e informe final.

## Resultados principales

- Clientes analizados: 43,000
- Conversiones: 4,844
- Tasa global de conversión: 11.27%
- Dataset final operativo: 258,000 filas y 32 columnas
- Dashboard operativo incluido en `dashboard/dashboard_banca_campanas.xlsx`

## Conclusiones

El análisis muestra que la conversión comercial está asociada a una combinación de factores: calidad de la interacción, historial de contacto previo, perfil económico y comportamiento digital. El score comercial creado no pretende ser un modelo predictivo opaco, sino una herramienta transparente de priorización para lectura de negocio.

El dashboard permite responder rápidamente a preguntas como:

- ¿Qué segmentos concentran más clientes?
- ¿Qué perfiles presentan mayor tasa de conversión?
- ¿Cómo evoluciona la conversión por mes?
- ¿Dónde hay oportunidades comerciales pendientes?

## Próximos pasos

- Validar el score comercial con datos fuera de muestra.
- Añadir costes de campaña para medir rentabilidad.
- Incorporar modelos predictivos supervisados en una fase posterior.
- Automatizar la actualización del dashboard.

## Autora

Proyecto realizado por Irene Muñoz.

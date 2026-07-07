"""
Funciones auxiliares para el Proyecto Final EDA - Campañas bancarias.
El objetivo es mantener el notebook claro y separar la limpieza repetible.
"""
from __future__ import annotations
import pandas as pd
import numpy as np

MESES_ES = {
    'enero': 1, 'febrero': 2, 'marzo': 3, 'abril': 4, 'mayo': 5, 'junio': 6,
    'julio': 7, 'agosto': 8, 'septiembre': 9, 'setiembre': 9, 'octubre': 10,
    'noviembre': 11, 'diciembre': 12
}

def parse_spanish_date(value):
    """Convierte fechas del tipo '2-agosto-2019' a Timestamp."""
    if pd.isna(value):
        return pd.NaT
    try:
        day, month_name, year = str(value).lower().strip().split('-')
        return pd.Timestamp(year=int(year), month=MESES_ES[month_name], day=int(day))
    except Exception:
        return pd.NaT

def conversion_rate(series):
    """Calcula una tasa evitando errores con series vacías."""
    if len(series) == 0:
        return np.nan
    return float(np.mean(series))

def build_age_group(age_series):
    """Agrupa la edad en tramos interpretables para negocio."""
    return pd.cut(age_series, bins=[0, 30, 40, 50, 60, 120],
                  labels=['<30', '30-39', '40-49', '50-59', '60+'], include_lowest=True)

def add_lead_score(df):
    """Crea un score comercial simple, explicable y no opaco."""
    score = pd.Series(0, index=df.index)
    score += np.where(df['previous_contact_flag'].eq(1), 15, 0)
    score += np.where(df['poutcome'].eq('success'), 25, 0)
    score += np.where(df['income_group'].astype(str).eq('Q4 ingresos'), 10, 0)
    score += np.where(df['web_engagement_group'].astype(str).isin(['alto','muy alto']), 10, 0)
    score += np.where(df['age_group'].astype(str).isin(['30-39','40-49','50-59']), 5, 0)
    score += np.where(df['loan'].eq('no'), 5, 0)
    score += np.where(df['housing'].eq('no'), 3, 0)
    return score.clip(0, 100)

import pandas as pd
from src.funciones_limpieza_eda import parse_spanish_date, conversion_rate, build_age_group

def test_parse_spanish_date():
    assert parse_spanish_date('2-agosto-2019').year == 2019
    assert parse_spanish_date('2-agosto-2019').month == 8

def test_conversion_rate():
    assert conversion_rate(pd.Series([1, 0, 1, 1])) == 0.75

def test_build_age_group():
    result = build_age_group(pd.Series([25, 35, 45, 55, 70])).astype(str).tolist()
    assert result == ['<30', '30-39', '40-49', '50-59', '60+']

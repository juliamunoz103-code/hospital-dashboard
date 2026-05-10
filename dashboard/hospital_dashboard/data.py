import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generar_datos():
    np.random.seed(42)

    # Última semana: lunes a domingo
    hoy = datetime.today()
    lunes = hoy - timedelta(days=hoy.weekday())
    dias = [lunes + timedelta(days=i) for i in range(7)]
    nombres_dias = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]

    diagnosticos = [
        "Hipertensión", "Diabetes", "Fractura", "Infección respiratoria",
        "Apendicitis", "Infarto", "COVID-19", "Gastroenteritis"
    ]
    areas = ["Urgencias", "Cirugía", "Medicina Interna", "Pediatría", "UCI"]
    sexos = ["Masculino", "Femenino"]

    n = 320
    pacientes = pd.DataFrame({
        "id": range(1, n + 1),
        "fecha_ingreso": np.random.choice(dias, n),
        "diagnostico": np.random.choice(diagnosticos, n, p=[0.18, 0.15, 0.12, 0.15, 0.08, 0.10, 0.12, 0.10]),
        "area": np.random.choice(areas, n, p=[0.35, 0.20, 0.25, 0.12, 0.08]),
        "sexo": np.random.choice(sexos, n),
        "edad": np.random.randint(5, 90, n),
        "dias_estancia": np.random.choice([1, 2, 3, 4, 5, 6, 7], n, p=[0.30, 0.25, 0.20, 0.12, 0.07, 0.04, 0.02]),
        "fue_dado_de_alta": np.random.choice([True, False], n, p=[0.82, 0.18]),
    })

    pacientes["dia_semana"] = pacientes["fecha_ingreso"].apply(
        lambda d: nombres_dias[d.weekday()]
    )
    pacientes["dia_orden"] = pacientes["fecha_ingreso"].apply(lambda d: d.weekday())

    return pacientes, dias, nombres_dias, diagnosticos, areas

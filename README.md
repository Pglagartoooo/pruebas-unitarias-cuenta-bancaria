# Sistema de Gestión de Cuenta Bancaria — Pruebas Unitarias

Proyecto académico desarrollado para la asignatura **Calidad del Software** (CUN), correspondiente a la actividad de selección de software y diseño de pruebas unitarias.

**Autor:** Daniel Eduardo Orjuela Barrantes

## 📋 Descripción

Este repositorio contiene un pequeño sistema de información que simula la gestión de una cuenta bancaria (depósitos, retiros y consulta de saldo), junto con un conjunto de **pruebas unitarias** diseñadas para validar su correcto funcionamiento.

El objetivo del proyecto es aplicar los conceptos de pruebas de software vistos en clase: diseño de casos de prueba, ejecución, documentación de resultados y análisis crítico de la calidad del sistema.

## 📁 Estructura del repositorio

```
├── sistema_bancario.py         # Lógica de negocio del sistema (software evaluado)
├── test_sistema_bancario.py    # Pruebas unitarias del sistema
└── README.md                   # Este archivo
```

## ⚙️ Funcionalidades del sistema

La clase `CuentaBancaria` permite:

- **Depositar** dinero, validando que el monto sea mayor a cero.
- **Retirar** dinero, validando que el monto sea mayor a cero y que no supere el saldo disponible.
- **Consultar el saldo** actual de la cuenta.

Incluye dos excepciones personalizadas para el control de errores:

- `MontoInvalidoError`: se lanza cuando se intenta depositar o retirar un monto ≤ 0.
- `SaldoInsuficienteError`: se lanza cuando se intenta retirar más dinero del disponible.

## 🧪 Pruebas unitarias

Se implementaron **3 pruebas unitarias** con el módulo estándar `unittest` de Python (compatible con `pytest`):

| Caso | Nombre | Qué valida |
|------|--------|------------|
| CP-01 | `test_deposito_exitoso` | Un depósito válido incrementa correctamente el saldo. |
| CP-02 | `test_retiro_con_fondos_insuficientes` | No se puede retirar más dinero del disponible (lanza `SaldoInsuficienteError`). |
| CP-03 | `test_deposito_monto_invalido` | No se permiten montos negativos o iguales a cero (lanza `MontoInvalidoError`). |

### Resultado de la ejecución

```
test_deposito_exitoso ... ok
test_deposito_monto_invalido ... ok
test_retiro_con_fondos_insuficientes ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.000s

OK
```

## ▶️ Cómo ejecutar el proyecto

### Requisitos
- Python 3.8 o superior

### Clonar el repositorio

```bash
git clone https://github.com/TU-USUARIO/NOMBRE-DEL-REPOSITORIO.git
cd NOMBRE-DEL-REPOSITORIO
```

### Ejecutar las pruebas

Con `unittest` (no requiere instalar nada adicional):

```bash
python -m unittest test_sistema_bancario.py -v
```

O, si tienes `pytest` instalado:

```bash
pip install pytest
pytest test_sistema_bancario.py -v
```

> 💡 En Windows, si el comando `python` no funciona por el alias de la Microsoft Store, usa `py` en su lugar: `py -m unittest test_sistema_bancario.py -v`.

## 📄 Documentación adicional

El informe técnico completo (documento de pruebas, casos de prueba documentados, análisis crítico y evidencias) se encuentra en el documento entregado junto con esta actividad.

## 🎥 Video pitch

[Enlace al video en YouTube](PEGAR_AQUI_EL_ENLACE)

## 📚 Referencias

- Pressman, R. S., & Maxim, B. R. (2020). *Ingeniería del software: Un enfoque práctico* (8.a ed.). McGraw-Hill.
- Sommerville, I. (2019). *Ingeniería de software* (10.a ed.). Pearson.
- Python Software Foundation. (2024). *unittest — Unit testing framework*. https://docs.python.org/3/library/unittest.html

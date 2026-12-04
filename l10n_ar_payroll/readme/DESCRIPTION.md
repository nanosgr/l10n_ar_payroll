Localización argentina de sueldos sobre OCA `payroll` y `payroll_ng_formula`:

- Convenios colectivos, categorías y escalas salariales con vigencia.
- Obras sociales, sindicatos y tablas de códigos AFIP (situación de revista, condición,
  actividad, modalidad, siniestrado, zona).
- CUIL, legajo y familiares del empleado; datos AFIP y de convenio en el contrato
  (en 19.0, la versión del empleado).
- Tipo de liquidación (mensual, quincenas, aguinaldo, vacaciones, otros) en lotes y
  recibos.
- Asignación de conceptos general, por estructura o por empleado, con vigencia, tipo de
  liquidación y valores manuales por defecto.
- Catálogo de variables para las fórmulas NG (ANTIGUEDAD, SUELDO_CATEGORIA,
  TIENE_SINDICATO, SITUACION_REVISTA_1, CUIL_NUMERICO, ...) y la función
  `FAMILIARES(parentesco, op, expresión)`.
- Congelamiento de los datos del empleado y del contrato al confirmar el recibo.

Notas de la versión 19.0:

- En Odoo 19 el contrato es una versión del empleado (`hr.version`). Los datos de
  convenio, remuneración, antigüedad y AFIP se cargan en la ficha del empleado, en la
  pestaña _Liquidación (AR)_, y se copian a cada versión nueva. También se pueden
  definir en las plantillas de contrato y se copian al cargar la plantilla.
- Los conceptos individuales pasan del contrato al empleado (ámbito _Empleado_), para
  que no se pierdan cuando se crea una versión nueva. Cada uno mantiene su vigencia.
- Si no se carga una fecha de antigüedad, el ingreso es el inicio de contrato más
  antiguo entre las versiones del empleado.
- Domicilio, estado civil, sexo y nacionalidad se leen de la versión vigente en el
  período del recibo.

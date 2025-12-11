class empleado:
    def calcular_salario(self):
        raise NotImplementedError("este metodo debe ser sobrescrito por las subclases")

class empleado_por_hora(empleado):
    def __init__(self, horas, tarifa):
        self.horas = horas
        self.tarifa = tarifa
    
    def calcular_salario(self):
        return self.horas * self.tarifa

class empleado_fijo(empleado):
    def __init__(self, salario_mensual):
        self.salario_mensual = salario_mensual
    
    def calcular_salario(self):
        return self.salario_mensual

def main_empleado():
    empleados = [empleado_por_hora(40, 500), empleado_fijo(50000), empleado_por_hora(30, 600)]
    total = 0
    for e in empleados:
        salario = e.calcular_salario()
        print(f"{e.__class__.__name__}: salario = {salario}")
        total += salario
    print(f"salario total de todos los empleados: {total}")

if __name__ == "__main__":
    main_empleado()

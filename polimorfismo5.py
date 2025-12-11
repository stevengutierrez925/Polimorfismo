class pago:
    def procesar_pago(self):
        raise NotImplementedError("este metodo debe ser sobrescrito por las subclases")

class tarjeta_credito(pago):
    def procesar_pago(self):
        return "pago con tarjeta de credito procesado"

class paypal(pago):
    def procesar_pago(self):
        return "pago con paypal procesado"

def main_pago():
    pagos = [tarjeta_credito(), paypal(), tarjeta_credito()]
    for p in pagos:
        print(f"{p.__class__.__name__}: {p.procesar_pago()}")

if __name__ == "__main__":
    main_pago()

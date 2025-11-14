import threading
import time
import random

class BancoSinLock:
    def __init__(self, saldo_inicial):
        self.saldo = saldo_inicial  # NO hay lock

    def retirar(self, cantidad, cliente_id):
        print(f"[SIN LOCK] Cliente {cliente_id} intenta retirar ${cantidad}")

        if self.saldo >= cantidad:
            time.sleep(0.1)  # Simula procesamiento lento
            self.saldo -= cantidad
            print(f"[SIN LOCK] Cliente {cliente_id} retiró ${cantidad}. Saldo restante: ${self.saldo}")
        else:
            print(f"[SIN LOCK] Cliente {cliente_id} - Fondos insuficientes")

class Banco:
    def __init__(self, saldo_inicial):
        self.saldo = saldo_inicial
        self.lock = threading.Lock()

    def retirar(self, cantidad, cliente_id):
        print(f"Cliente {cliente_id} intenta retirar ${cantidad}")

        # BLOQUE CRÍTICO
        with self.lock:
            print(f">>> Cliente {cliente_id} obtuvo el lock")
            
            if self.saldo >= cantidad:
                time.sleep(0.1)
                self.saldo -= cantidad
                print(f"Cliente {cliente_id} retiró ${cantidad}. Saldo restante: ${self.saldo}")
                return True
            else:
                print(f"Cliente {cliente_id} - Fondos insuficientes")
                return False

def cliente(banco, cliente_id, retiros):
    for _ in range(retiros):
        cantidad = random.randint(50, 200)
        banco.retirar(cantidad, cliente_id)
        time.sleep(random.uniform(0.1, 0.3))

if __name__ == "__main__":

    modo = input("\nElige modo:\n1. Sin lock\n2. Con lock\n\nOpción: ")

    saldo_inicial = 1000
    num_clientes = 5
    retiros_por_cliente = 4
    hilos = []

    if modo == "1":
        print("\n=== MODO SIN LOCK ===")
        banco = BancoSinLock(saldo_inicial)

    else:
        print("\n=== MODO CON LOCK ===")
        banco = Banco(saldo_inicial)

    print(f"\nSaldo inicial: ${saldo_inicial}\n")

    for i in range(num_clientes):
        hilo = threading.Thread(target=cliente, args=(banco, i, retiros_por_cliente))
        hilos.append(hilo)
        hilo.start()

    for h in hilos:
        h.join()

    print(f"\nSaldo final: ${banco.saldo}")
    saldo_teorico = saldo_inicial - (num_clientes * retiros_por_cliente * 125)
    print(f"Saldo teórico (promedio): ${saldo_teorico}")

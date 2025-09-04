import threading  # Módulo para criação e controle de threads
import time       # Utilizado para simular tempo de processamento


# Função executada pela Thread-1
def imprimir_1_a_10():
    # Imprime números de 1 a 10, com intervalo de 0.5s
    for numero in range(1, 11):
        print(f"[Thread-1] Número: {numero}")
        time.sleep(0.5)


# Função executada pela Thread-2
def imprimir_50_a_60():
    # Imprime números de 50 a 60, com intervalo de 0.5s
    for numero in range(50, 61):
        print(f"[Thread-2] Número: {numero}")
        time.sleep(0.5)


if __name__ == "__main__":
    # Criação das threads, vinculando cada função ao seu respectivo processo
    thread1 = threading.Thread(target=imprimir_1_a_10)
    thread2 = threading.Thread(target=imprimir_50_a_60)


    # Inicialização das threads
    thread1.start()
    thread2.start()


    # Espera a finalização de ambas as threads antes de continuar
    thread1.join()
    thread2.join()


    # Confirma que ambas as threads finalizaram
    print("Programa finalizado. Ambas as threads completaram suas execuções.")

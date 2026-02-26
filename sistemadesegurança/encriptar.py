from cryptography.fernet import Fernet
import cv2

def registrar_rosto():
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    if not cap.isOpened():
        print("Câmera não abriu.")
        return False

    print("Pressione ESPAÇO para capturar o rosto.")

    while True:
        ret, frame = cap.read()
        if not ret:
            continue

        cv2.imshow("Registrar Rosto", frame)
        tecla = cv2.waitKey(1) & 0xFF

        if tecla == 32:  # espaço
            cv2.imwrite("rosto_registrado.jpg", frame)
            break

        if tecla == 27:  # ESC
            cap.release()
            cv2.destroyAllWindows()
            return False

    cap.release()
    cv2.destroyAllWindows()
    return True


def encriptar_arquivo(nome_arquivo):

    if not registrar_rosto():
        return

    # gera chave aleatória
    chave = Fernet.generate_key()

    # salva chave
    with open("chave.key", "wb") as f:
        f.write(chave)

    fernet = Fernet(chave)

    with open(nome_arquivo, "rb") as f:
        dados = f.read()

    dados_encriptados = fernet.encrypt(dados)

    with open(nome_arquivo, "wb") as f:
        f.write(dados_encriptados)

    print("Arquivo encriptado com sucesso!")


encriptar_arquivo("Dados.txt")
from cryptography.fernet import Fernet
import cv2
import face_recognition

def descriptografar_arquivo(nome_arquivo):
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    imagem_registrada = face_recognition.load_image_file("rosto_registrado.jpg")
    encodings = face_recognition.face_encodings(imagem_registrada)

    for _ in range(20):
        ret, frame = cap.read()
        if not ret:
            cap.release()
            cv2.destroyAllWindows()
            return False

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cv2.imshow("Reconhecimento", frame)
        tecla = cv2.waitKey(1) & 0xFF

        if tecla == 32:
            cv2.imwrite("captura.jpg", frame)
            break

        if tecla == 27:
            cap.release()
            cv2.destroyAllWindows()
            return False

    cap.release()
    cv2.destroyAllWindows()
    return True


def decriptar_arquivo(nome_arquivo):
    with open("chave.key", "rb") as f:
        chave = f.read()

    fernet = Fernet(chave)

    with open(nome_arquivo, "rb") as f:
        dados = f.read()

    dados_decriptados = fernet.decrypt(dados)

    with open(nome_arquivo, "wb") as f:
        f.write(dados_decriptados)

    print("Arquivo Decriptado com sucesso!")


if descriptografar_arquivo("Dados.txt"):
    decriptar_arquivo("Dados.txt")
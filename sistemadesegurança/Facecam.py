import cv2

def capturar_webcam():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Erro ao abrir a câmera.")
        return

    print("Pressione ESPAÇO para capturar | ESC para sair")

    while True:
        ret, frame = cap.read()
        if not ret:
            continue

        cv2.imshow("Webcam", frame)

        tecla = cv2.waitKey(1) & 0xFF

        if tecla == 32:  # espaço
            cv2.imwrite("teste.jpg", frame)
            print("Imagem capturada como teste.jpg")

        if tecla == 27:  # ESC
            break

    cap.release()
    cv2.destroyAllWindows()


capturar_webcam()
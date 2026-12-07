
import socket
import logging
import signal
import os

HOST = os.getenv("HOST", "192.168.56.10")
PORT = int(os.getenv("PORT", "5000"))

ejecutando = True

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def detener_servicio(signum, frame):
    global ejecutando
    ejecutando = False

    logging.info(
        "Señal recibida: %s",
        signal.Signals(signum).name
    )


signal.signal(signal.SIGTERM, detener_servicio)
signal.signal(signal.SIGINT, detener_servicio)


def iniciar_servidor():

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:

            servidor.setsockopt(
                socket.SOL_SOCKET,
                socket.SO_REUSEADDR,
                1
            )

            servidor.bind((HOST, PORT))
            servidor.listen(5)
            servidor.settimeout(1)

            logging.info("Servidor iniciado en %s:%s", HOST, PORT)

            while ejecutando:

                try:
                    conexion, direccion = servidor.accept()

                except socket.timeout:
                    continue

                with conexion:

                    logging.info("Conexión desde %s", direccion)
                    conexion.settimeout(5)

                    try:
                        datos = conexion.recv(1024)

                        if datos:
                            mensaje = datos.decode("utf-8").strip()

                            logging.info("Mensaje recibido: %r", mensaje)

                            conexion.sendall(
                                "Mensaje recibido correctamente\n".encode("utf-8")
                            )

                    except (OSError, UnicodeError) as error:
                        logging.error("Error de conexión: %s", error)

                    finally:
                        logging.info("Conexión finalizada: %s", direccion)

    except OSError as error:
        logging.error("Error del servidor: %s", error)
        return 1

    finally:
        logging.info("Servidor detenido")

    return 0


if __name__ == "__main__":
    raise SystemExit(iniciar_servidor())

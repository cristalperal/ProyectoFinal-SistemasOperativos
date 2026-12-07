**Proyecto Integrador Final – Sistemas Operativos**



**Diseño, Aseguramiento y Observabilidad de un Servicio Linux en Producción**





**Integrantes:**

Cristal Peralta – 10160802

Laiyine Suriel – 10160112



**Descripción del proyecto**



Este proyecto consiste en el diseño, implementación, aseguramiento y monitoreo de un servicio TCP en Ubuntu Server 26.04 LTS, utilizando dos máquinas virtuales para simular un entorno de producción.



**Funcionalidades implementadas**



* Servicio TCP en Python con puerto configurable, registro de conexiones y errores, y manejo de señales SIGTERM y SIGINT.
* Administración mediante Systemd, con arranque automático y recuperación ante fallos.
* Defensa en profundidad mediante usuarios dedicados, permisos mínimos, firewall UFW y autenticación SSH por llaves.
* Verificación de puertos y accesos autorizados y no autorizados.
* Limitación de recursos mediante Cgroups, estableciendo un máximo de 64 MiB de memoria y una cuota de CPU del 25 %.
* Monitoreo de logs, memoria, CPU y operaciones de entrada y salida del disco mediante Tmux.
* Creación, empaquetado e instalación de una aplicación de identificación en otro servidor.



**Contenido del repositorio**



servidor-tcp/: código fuente y configuración del servicio Systemd.



identificacion/: código fuente y estructura del paquete Debian.



identificacion\_1.0\_all.deb: paquete instalable de la aplicación de identificación.



**Herramientas utilizadas**



Ubuntu Server, Python, Systemd, UFW, SSH, Cgroups, Tmux, Netplan, VirtualBox y Dpkg.




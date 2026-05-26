# Usa una imagen oficial de Python como base
FROM python:3.10-slim

# Establece el directorio de trabajo dentro del contenedor
WORKDIR /app

# Copia los archivos locales al contenedor
COPY main.py .
COPY items.db .

# Si usas librerías externas (fastapi, flask, uvicorn, etc.), instálalas aquí.
# Por ejemplo: RUN pip install fastapi uvicorn
# O si tienes un requirements.txt, descomenta las siguientes dos líneas:
# COPY requirements.txt .
# RUN pip install --no-cache-dir -r requirements.txt

# Expón el puerto en el que corre tu API (ejemplo: 8000)
EXPOSE 8000

# Comando para ejecutar la aplicación al iniciar el contenedor
CMD ["python", "main.py"]


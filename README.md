# FinalSOPunto2
#usamos los siguientes comandos 

#instalar dependencias
sudo apt update
sudo apt install python3-pip python3-venv git awscli -y

#Crear proyecto
mkdir fastapi-s3-app
cd fastapi-s3-app

#Entorno virtual
python3 -m venv venv
source venv/bin/activate

#Instalar librerías
pip install fastapi uvicorn boto3 python-multipart

#configurar aws
aws configure

#Crear archivo service
sudo nano /etc/systemd/system/fastapi.service

#Activar servicio
sudo systemctl daemon-reload
sudo systemctl enable fastapi
sudo systemctl start fastapi


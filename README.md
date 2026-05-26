# Punto 2 - FastAPI con S3 en EC2

### Tomas Garces Mejia

---

Aplicación FastAPI desplegada en una instancia EC2 que permite subir y consultar imágenes almacenadas en un bucket S3.

## Archivos principales

### app.py
API con dos endpoints: uno POST para subir imágenes a S3 organizadas por usuario, y uno GET para obtener una URL de la imagen junto con su fecha de almacenamiento.

### requirements.txt
Dependencias necesarias: fastapi, uvicorn, boto3 y python-multipart.

### fastapi-final-so.service
Archivo de servicio systemd para ejecutar la app como servicio en la instancia EC2.

## Infraestructura

- **EC2:** Ubuntu 24.04, t3.micro, región us-east-2
- **S3:** Bucket `imagenes-final-so`, región us-east-2
- **IAM Role:** `ec2-s3-final-so` con permisos `AmazonS3FullAccess`

## Pasos realizados

### 1. Crear bucket S3
![S3 bucket creado](img/s3-bucket-creado.png)

### 2. Crear IAM Role
![IAM Role creado](img/iam-role-creado.png)

### 3. Crear instancia EC2
![Instancia EC2 creada](img/ec2-instancia-creada.png)

### 4. Conectarse por SSH
![Conexión SSH](img/ec2-conexion-ssh.png)

### 5. Instalar dependencias
![Instalación dependencias](img/ec2-instalacion-dependencias.png)

### 6. Crear entorno virtual e instalar librerías
![Entorno virtual](img/ec2-venv-instalacion.png)

### 7. Crear archivos de la app
![Archivos creados](img/ec2-archivos-creados.png)

### 8. Probar endpoint POST en Swagger
![Swagger](img/swagger-local.png)

![POST request](img/swagger-post-request.png)

![POST response](img/swagger-post-response.png)

### 9. Probar endpoint GET en Swagger
![GET request](img/swagger-get-request.png)

![GET response](img/swagger-get-response.png)

### 10. Configurar servicio systemd
![Archivo service](img/systemd-service-archivo.png)

![Servicio activo](img/systemd-service-activo.png)

## Endpoints

- `POST /upload/{username}` — sube una imagen PNG o JPG al bucket S3 bajo la carpeta del usuario
- `GET /image/{username}/{filename}` — retorna URL prefirmada y fecha de almacenamiento de la imagen

## URL pública
`http://13.59.15.213:8000/docs`


## Chat de evidencia
[Ver conversación con IA](https://claude.ai/share/eced1d43-e32c-4223-a3f1-9f5f17f19c1f)
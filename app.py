import boto3
from botocore.exceptions import ClientError
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse

app = FastAPI(title="API Imágenes S3 - Final SO")

BUCKET_NAME = "imagenes-final-so"
REGION = "us-east-2"
s3 = boto3.client("s3", region_name=REGION)

ALLOWED_TYPES = {"image/png", "image/jpeg", "image/jpg"}
ALLOWED_EXTENSIONS = {".png", ".jpg", ".jpeg"}


@app.post("/upload/{username}")
async def upload_image(username: str, file: UploadFile = File(...)):
    # Validar formato
    ext = "." + file.filename.split(".")[-1].lower()
    if file.content_type not in ALLOWED_TYPES or ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=415,
            detail=f"Formato no permitido. Solo se aceptan PNG y JPG/JPEG."
        )

    key = f"{username}/{file.filename}"

    try:
        content = await file.read()
        s3.put_object(
            Bucket=BUCKET_NAME,
            Key=key,
            Body=content,
            ContentType=file.content_type
        )
        return JSONResponse(
            status_code=200,
            content={"message": f"Imagen '{file.filename}' subida correctamente para el usuario '{username}'."}
        )
    except ClientError as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/image/{username}/{filename}")
def get_image(username: str, filename: str):
    key = f"{username}/{filename}"

    # Verificar existencia
    try:
        response = s3.head_object(Bucket=BUCKET_NAME, Key=key)
    except ClientError as e:
        if e.response["Error"]["Code"] == "404":
            raise HTTPException(
                status_code=404,
                detail=f"No se encontró la imagen '{filename}' para el usuario '{username}'."
            )
        raise HTTPException(status_code=500, detail=str(e))

    # Fecha de almacenamiento
    upload_date = response["LastModified"].strftime("%Y-%m-%d %H:%M:%S UTC")

    # URL prefirmada válida por 1 hora
    url = s3.generate_presigned_url(
        "get_object",
        Params={"Bucket": BUCKET_NAME, "Key": key},
        ExpiresIn=3600
    )

    return {
        "username": username,
        "filename": filename,
        "upload_date": upload_date,
        "url": url
    }
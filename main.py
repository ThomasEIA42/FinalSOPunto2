from fastapi import FastAPI, UploadFile, File, Form, HTTPException
import boto3
from botocore.exceptions import ClientError

app = FastAPI()

BUCKET_NAME = "thomas-final-so"

s3 = boto3.client("s3")

ALLOWED_TYPES = ["image/png", "image/jpeg"]


@app.post("/upload")
async def upload_image(
    username: str = Form(...),
    image: UploadFile = File(...)
):

    if image.content_type not in ALLOWED_TYPES:
        raise HTTPException(
            status_code=415,
            detail="Formato inválido"
        )

    file_key = f"{username}/{image.filename}"

    try:
        s3.upload_fileobj(
            image.file,
            BUCKET_NAME,
            file_key,
            ExtraArgs={"ContentType": image.content_type}
        )

        return {
            "message": "Imagen subida correctamente",
            "path": file_key
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/image")
def get_image(username: str, filename: str):

    file_key = f"{username}/{filename}"

    try:
        response = s3.head_object(
            Bucket=BUCKET_NAME,
            Key=file_key
        )

        upload_date = response["LastModified"]

        url = s3.generate_presigned_url(
            "get_object",
            Params={
                "Bucket": BUCKET_NAME,
                "Key": file_key
            },
            ExpiresIn=3600
        )

        return {
            "message": "Imagen encontrada",
            "url": url,
            "upload_date": upload_date
        }

    except ClientError:
        raise HTTPException(
            status_code=404,
            detail="Usuario o imagen no existen"
        )
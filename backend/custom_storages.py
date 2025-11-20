# backend/custom_storages.py

from storages.backends.s3boto3 import S3StaticStorage
from django.conf import settings

class StaticRootS3Storage(S3StaticStorage):
    """
    Clase de almacenamiento personalizada para archivos estáticos en AWS S3.
    Garantiza el uso de la carpeta y ACL definidos en settings.py.
    """
    # Establece la subcarpeta dentro del bucket (por defecto 'static')
    location = settings.AWS_LOCATION 
    
    # Asegura que los archivos tengan permisos de lectura pública (necesario para CSS/JS)
    default_acl = settings.AWS_DEFAULT_ACL 

    # Opcional, si quieres servir los archivos comprimidos
    # gzip = True
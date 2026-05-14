import os
import uuid
from django.conf import settings
from django.core.files.storage import default_storage
from django.core.files.uploadedfile import UploadedFile

def save_poster(image_file: UploadedFile|None) -> str:
    if not image_file:
        return "https://placehold.co/600x400?text=No+Poster"

    # Извлечение расширения и генерация уникального имени
    ext = os.path.splitext(image_file.name)[1]
    filename = f"{uuid.uuid4()}{ext}"
    
    # Определение путей хранения
    relative_path = os.path.join('posters', filename)
    absolute_path = os.path.join(settings.MEDIA_ROOT, relative_path)

    # Гарантированное создание директории
    os.makedirs(os.path.dirname(absolute_path), exist_ok=True)

    # Операция записи потока (Stream Write)
    with open(absolute_path, 'wb+') as destination:
        for chunk in image_file.chunks():
            destination.write(chunk)

    # Возврат URL-пути для сохранения в Domain Model
    return os.path.join(settings.MEDIA_URL, relative_path)
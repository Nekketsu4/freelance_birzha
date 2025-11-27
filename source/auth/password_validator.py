import re

from fastapi import HTTPException, status


def strong_password(password: str):
    """
    регулярка на пароль от 6 до 50 символов, содержащий как минимум одну прописную, строчную букву,
    и цифру, а символы <>пробел:;()'/\" не допустимы
    """

    password_pattern = r"^[a-zA-Z0-9!@#$%^&*\-_=+\[\]\{\}\|,\.\?~]{,}$"

    if not re.match(password_pattern, password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Пароль должен содержать латиницу, длиной от 6 до 50 символов"
            " а также допустимы следующие символы !@#$%^&*-_+=[]{}|,.?`~",
        )

    if len(password) <= 6 or len(password) >= 50:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Пароль должен быть длинее 6 и короче 50 символов"
        )

    if not re.search(r"[A-Z]", password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="В пароле должна быть хотя бы одна прописная буква"
        )

    if not re.search(r"[a-z]", password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="В пароле должна быть хотя бы одна строчная буква"
        )

    if not re.search(r"[0-9]", password):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="В пароле должна быть хотя бы одна цифра")

    return password


def match_password(password, password_confirm):
    if password != password_confirm:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Пароли не совпадают")
    return True

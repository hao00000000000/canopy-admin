import bcrypt


def hash_password(password: str) -> str:
    """
    Хэширует пароль с использованием bcrypt.

    Args:
        password: Пароль в открытом виде

    Returns:
        Хэшированный пароль в виде строки
    """
    # Генерируем salt и хэшируем пароль
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hashed.decode("utf-8")


def verify_password(password: str, password_hash: str) -> bool:
    """
    Проверяет, соответствует ли пароль хэшу.

    Args:
        password: Пароль в открытом виде
        password_hash: Хэшированный пароль из базы данных

    Returns:
        True если пароль верный, False иначе
    """
    return bcrypt.checkpw(
        password.encode("utf-8"),
        password_hash.encode("utf-8"),
    )


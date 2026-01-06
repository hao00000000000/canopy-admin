#!/usr/bin/env bash

# Получаем последний номер миграции из файлов, начинающихся с 4 цифр
LAST=$(ls alembic/versions/*.py 2>/dev/null | xargs -n1 basename | grep -E '^[0-9]{4}__' | sed -E 's/^([0-9]{4})__.*/\1/' | sort -n | tail -n 1)

# Если миграций нет или LAST пустой, начинаем с 0000, иначе инкрементируем
if [ -z "$LAST" ]; then
    NEXT="0000"
else
    NEXT=$(printf "%04d" $((10#$LAST + 1)))
fi

HASH=$(python - <<EOF
import uuid
print(uuid.uuid4().hex[:8])
EOF
)

alembic revision --autogenerate -m "$1" --rev-id "${NEXT}__${HASH}"

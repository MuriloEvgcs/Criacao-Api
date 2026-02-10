from typing import List

from app.database import get_connections

from app.schemas import UserCreate,UserResponse

def create_user(user : UserCreate) -> UserResponse:
    connection = get_connections()
    cursor = connection.cursor()

    cursor.execute("""INSERT INTO users(name,email)
                   VALUES (?,?)""",
                   (user.name,user.email))

    connection.commit()
    user_id = cursor.lastrowid
    connection.close()

    return UserResponse(
        id=user_id,
        name=user.name,
        email=user.email,
    )


def get_users() -> List[UserResponse]:
    connection = get_connections()
    cursor = connection.cursor()

    cursor.execute("""SELECT id, name, email
                   FROM users""")
    
    rows = cursor.fetchall()
    connection.close()

    return [
        UserResponse(
            id=row["id"],
            name=row["name"],
            email=row["email"]
        )

        for row in rows
    ]
# authentication unilitiesy
from passlib.context import CryptContext

pwd_context=CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

def hash_password(password:str):
    return pwd_context.hash(password)

def verify_password(plain_password:str,hashed_password:str):
    return pwd_context.verify(plain_password,hashed_password)


def createtoken():
    pass

def verifytoken():
    pass

# if __name__ == "__main__":

#     password = "hello123"

#     hashed = hash_password(password)

#     print("Original Password :", password)
#     print("Hashed Password   :", hashed)

#     print("Correct Password :", verify_password("hello11", hashed))

#     print("Wrong Password   :", verify_password("wrong331", hashed))

    
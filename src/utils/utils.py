import json
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
# above imports - copy form fastapi mail website - https://sabuhish.github.io/fastapi-mail/example/
from fastapi import BackgroundTasks # as we want to run task in background


file_path = "src/data/products.json"

def get_all_products():
    with open(file_path, 'r') as p:
        return json.load(p)

def create_product(products):
    with open(file_path, 'w') as p:
        return json.dump(products, p)






# Below Config copy form fastapi mail website - https://sabuhish.github.io/fastapi-mail/example/
# Please enter your own password

email_config = ConnectionConfig(
    MAIL_USERNAME = "ankurmishra955@gmail.com",
    MAIL_PASSWORD = "ENTER YOUR OWN GMAIL APP PASSWORD",
    MAIL_FROM = "ankurmishra955@gmail.com",
    MAIL_PORT = 587,
    MAIL_SERVER = "smtp.gmail.com",
    MAIL_FROM_NAME="Order Email for FastAPI Email",
    MAIL_STARTTLS = True,
    MAIL_SSL_TLS = False,
    USE_CREDENTIALS = True,
    VALIDATE_CERTS = True
)

# Below function - copy form fastapi mail website - https://sabuhish.github.io/fastapi-mail/example/

async def simple_send(email:str ):
    main_message = """<p>Hi, Your order has placed successfully. </p> """

    message = MessageSchema(
        subject="Order Confirmation",
        recipients=[email],
        body=main_message,
        subtype=MessageType.html)

    fm = FastMail(email_config)
    await fm.send_message(message)
    print("Email Sent Successfully.")



# IMP: we are using simple_send function, in ProductRoute
# which is {async} function in Utils file so, Router Function should
# be {async} hence earlier ->def placeOrder(orderDetails:OrderSchema)
# Now -> async def placeOrder(orderDetails:OrderSchema)











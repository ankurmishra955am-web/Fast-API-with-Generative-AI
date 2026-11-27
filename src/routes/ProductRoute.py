from fastapi import APIRouter, HTTPException, BackgroundTasks
from src.utils.utils import get_all_products, create_product, simple_send
from src.dtos.ProductSchema import CreateProduct, UpdateProduct, OrderSchema

productRoutes = APIRouter()

"""  Get Methods """

##### Query Params #####
@productRoutes.get("/")
def getAllProducts(product_id:int = None):
    allProducts = get_all_products()

    if not product_id:
        return allProducts
    
    for product in allProducts:
        if product["id"] == product_id:
            return product
    return HTTPException(status_code=400,
                             detail={"error":"Product not found for this ID"})

###### Path Params #####
@productRoutes.get("/{id}")
def getOneProducts(id:int):
    allProducts = get_all_products()
    for product in allProducts:
        if product["id"] == id:
            return product
    return HTTPException(status_code=400,
                         detail={"error":"Product not found for this ID"})


"""  Post Methods """

@productRoutes.post("/create")
def cerateNewProduct(product:CreateProduct):
    products = get_all_products()

    product = product.model_dump()# converting product's object into dictionary to ammend CreateProduct
    
    next_id = max(p["id"] for p in products) + 1 # Product id should be the next 
    product["id"] = next_id

    products.append(product)

    create_product(products)

    return {"message":"New Product Created Successfully"}

"""  Put Methods """

@productRoutes.put("/update/{id}")
def updateProduct(product:UpdateProduct, id:int = None):
    if not id:
        return HTTPException(status_code=400, detail={"error":"Product ID Required"})
    
    allProducts = get_all_products()
    for index, p in enumerate (allProducts):
        if p["id"] == id:
            
            changes = {}
            for key,value, in product.model_dump().items():
                if value is not None:
                    changes[key] = value

            allProducts[index] = {"id":id, **p, **changes}
            create_product(allProducts)
            return {"message":"Product Updated Successfully"}

    return HTTPException(status_code=400,
                        detail={"error":"Product ID Not Found"})

"""  Delete Methods """

@productRoutes.delete("/delete/{id}")
def deleteProduct(id:int = None):
    if not id:
        return HTTPException(status_code=400, detail={"error":"Product ID Required"})
        
    allProducts = get_all_products()
    for index, p in enumerate (allProducts):
        if p["id"] == id:
            allProducts.pop(index)

            create_product(allProducts)
            return {"message":"Product Deleted Successfully"}

    return HTTPException(status_code=400,
                        detail={"error":"Product ID Not Found"})

"""  Let's Place Order """

# While placing the order we need data - product_id, count, email_address

# Validation - 1. product_id is correct
#              2. Count <= product stock
#              3. send mail to this email address
#               install fast api email- pip install fastapi-mail


@productRoutes.post("/order")# add bgtask:BackgroundTasks as we want fast response and run this code in background
async def placeOrder(orderDetails:OrderSchema,bgtask:BackgroundTasks):

    count = orderDetails.count
    product_id = orderDetails.product_id
    email = orderDetails.email

    oneProduct = None
    allProducts = get_all_products()
    for index, p in enumerate (allProducts):
        if p["id"]== product_id:
            oneProduct = p
            break
    if not oneProduct:
        return HTTPException(status_code=400,
                            detail={"error":"Product ID Not Found"})

    if oneProduct["stock"] < count:
        return HTTPException(status_code=400,
                                detail={"error":"Product ID Not Found"})
        
    #await simple_send(email)# write await beacuse this function is async, await is also mentioned in utits file
    bgtask.add_task(simple_send, email)# Now task will run in background to avoid API TimeOut Error
    return {"message":"Order Placed Successfully"}

# IMP: we are using simple_send function,
# which is {async} function in Utils file so, Router Function should
# be {async} hence earlier ->def placeOrder(orderDetails:OrderSchema)
# Now -> async def placeOrder(orderDetails:OrderSchema)





    


















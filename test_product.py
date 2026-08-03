from app.services.product_classifier_service import predict_product

result = predict_product("test.jpg")

print(result)
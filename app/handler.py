def add(a, b):
    return a + b

def handler(event, context):
    return {"statusCode": 200, "body": add(event.get("a",0), event.get("b",0))}
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.hashers import make_password, check_password
from .models import UserModel, TodoList
import json
from django.conf import settings
import jwt
import datetime

def jwt_required(view_func):
    def wrapper(request, *args, **kwargs):
        auth_header = request.headers.get("Authorization")

        if not auth_header:
            return JsonResponse({"error": "Authorization header missing"}, status=401)

        try:
            token = auth_header.split(" ")[1]
            payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])

            user = UserModel.objects.get(id=payload["id"])

            request.user = user      
            request.user_id = user.id
            request.user_email = user.email

        except UserModel.DoesNotExist:
            return JsonResponse({"error": "User not found"}, status=404)
        except Exception as e:
            return JsonResponse({"error": "Invalid or expired token"}, status=401)

        return view_func(request, *args, **kwargs)

    return wrapper


def home_view(request):
    return JsonResponse({"message":"hello world"})

@csrf_exempt
def user_api(request):

    if request.method == "POST":
        try:
            data = json.loads(request.body.decode("utf-8"))

            name = data.get("name")
            email = data.get("email")
            password = make_password(data.get("password")) 

            user = UserModel.objects.create(
                name=name,
                email=email,
                password=password
            )

            return JsonResponse({
                "status": "success",
                "message": "User created successfully",
                "user": {
                    "id": user.id,
                    "name": user.name,
                    "email": user.email
                }
            })

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)

    if request.method == "GET":

        user_id = request.GET.get("id")

        if user_id:
            try:
                user = UserModel.objects.get(id=user_id)
                return JsonResponse({
                    "status": "success",
                    "user": {
                        "id": user.id,
                        "name": user.name,
                        "email": user.email
                    }
                })
            except UserModel.DoesNotExist:
                return JsonResponse({"error": "User not found"}, status=404)

        users = list(UserModel.objects.values("id", "name", "email"))
        return JsonResponse({
            "status": "success",
            "count": len(users),
            "users": users
        })

    if request.method == "PUT":
        try:
            data = json.loads(request.body.decode("utf-8"))
            user_id = data.get("id")

            user = UserModel.objects.get(id=user_id)

            if data.get("name"):
                user.name = data["name"]

            if data.get("email"):
                user.email = data["email"]

            if data.get("password"):
                user.password = make_password(data["password"])

            user.save()

            return JsonResponse({
                "status": "success",
                "message": "User updated",
            })

        except UserModel.DoesNotExist:
            return JsonResponse({"error": "User not found"}, status=404)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)

    if request.method == "DELETE":
        try:
            data = json.loads(request.body.decode("utf-8"))
            user_id = data.get("id")

            user = UserModel.objects.get(id=user_id)
            user.delete()

            return JsonResponse({
                "status": "success",
                "message": "User deleted"
            })

        except UserModel.DoesNotExist:
            return JsonResponse({"error": "User not found"}, status=404)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)

    return JsonResponse({"error": "Invalid request method"}, status=400)

@csrf_exempt
def jwt_login(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST only"}, status=400)

    try:
        data = json.loads(request.body.decode("utf-8"))
        email = data.get("email")
        password = data.get("password")

        try:
            user = UserModel.objects.get(email=email)
        except UserModel.DoesNotExist:
            return JsonResponse({"error": "User not found"}, status=404)

        if not check_password(password, user.password):
            return JsonResponse({"error": "Invalid password"}, status=401)

        payload = {
            "id": user.id,
            "email": user.email,
            "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=24),
            "iat": datetime.datetime.utcnow()
        }

        token = jwt.encode(payload, settings.SECRET_KEY, algorithm="HS256")

        return JsonResponse({
            "status": "success",
            "token": token,
            "user": {
                "id": user.id,
                "name": user.name,
                "email": user.email,
            }
        })

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)
    
    
@csrf_exempt
@jwt_required
def todo_api(request):

    if request.method == "POST":
        data = json.loads(request.body.decode("utf-8"))
        title = data.get("title")
        task = data.get("task")

        todo = TodoList.objects.create(
            title=title,
            task=task,
            user=request.user  
        )

        return JsonResponse({"status": "created", "todo_id": todo.id})

    if request.method == "GET":
        todos = list(TodoList.objects.filter(user=request.user).values())
        return JsonResponse({"todos": todos})

    return JsonResponse({"error": "Invalid method"}, status=405)


@csrf_exempt
@jwt_required
def todo_detail_api(request, todo_id):

    try:
        todo = TodoList.objects.get(id=todo_id, user=request.user)
    except TodoList.DoesNotExist:
        return JsonResponse({"error": "Todo not found"}, status=404)

    if request.method == "GET":
        return JsonResponse({"todo": {
            "id": todo.id,
            "title": todo.title,
            "task": todo.task,
            "is_completed": todo.is_completed
        }})

    if request.method == "PUT":
        data = json.loads(request.body.decode("utf-8"))
        todo.title = data.get("title", todo.title)
        todo.task = data.get("task", todo.task)
        todo.is_completed = data.get("is_completed", todo.is_completed)
        todo.save()

        return JsonResponse({"status": "updated"})

    if request.method == "DELETE":
        todo.delete()
        return JsonResponse({"status": "deleted"})

    return JsonResponse({"error": "Invalid method"}, status=405)



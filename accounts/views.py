import markdown
from django.shortcuts import render, redirect
from .models import Employee
from rag.main_rag import answer_leave_question


def login_view(request):
    error = None

    if request.method == "POST":
        employee_id = request.POST.get("employee_id")

        try:
            employee = Employee.objects.get(
                employee_id=employee_id
            )

            request.session["employee_id"] = employee.employee_id
            return redirect("chat")

        except Employee.DoesNotExist:
            error = "Invalid Employee ID"

    return render(
        request,
        "login.html",
        {"error": error}
    )

def chat_view(request):
    employee_id = request.session.get("employee_id")

    if not employee_id:
        return redirect("login")

    employee = Employee.objects.get(employee_id=employee_id)

    if "chat_history" not in request.session:
        request.session["chat_history"] = []

    if request.method == "POST":
        question = request.POST.get("question")

        answer_text = answer_leave_question(employee, question)

        answer_html = markdown.markdown(
            answer_text,
            extensions=["extra"]
        )

        chat_item = {
            "question": question,
            "answer": answer_html
        }

        chat_history = request.session["chat_history"]
        chat_history.append(chat_item)

        request.session["chat_history"] = chat_history
        request.session.modified = True

        return redirect("chat")

    return render(request, "chat.html", {
        "employee": employee,
        "chat_history": request.session.get("chat_history", [])
    })


def dashboard_view(request):
    employee_id = request.session.get("employee_id")

    if not employee_id:
        return redirect("login")

    employee = Employee.objects.get(employee_id=employee_id)

    return render(request, "dashboard.html", {
        "employee": employee
    })

def logout_view(request):
    request.session.flush()
    return redirect("login")
from flask import Blueprint, render_template, request, redirect, url_for

from app.models.resource import Resource
from app.models.enums import ResourceType
from app.repositories.resource_repo import ResourceRepository

resources_bp = Blueprint("resources", __name__)

@resources_bp.route("/")
def list_resources():
    resources = ResourceRepository.list_all()
    return render_template("resources/list.html", resources=resources)

@resources_bp.route("/create", methods=["GET", "POST"])
def create_resource():
    if request.method == "POST":
        resource = Resource(
            name=request.form["name"],
            type=ResourceType(request.form["type"]),
            capacity=int(request.form.get("capacity", 1))
        )
        ResourceRepository.create(resource)
        return redirect(url_for("resources.list_resources"))

    return render_template("resources/create.html")

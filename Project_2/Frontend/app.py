from flask import Flask, render_template, request, redirect, url_for, flash
import requests

app = Flask(__name__)
app.secret_key = "big_monster_mash"

API_BASE = "http://127.0.0.1:8000"


@app.route("/")
def index():
    try:
        r = requests.get(f"{API_BASE}/creatures/")
        r.raise_for_status()
        creatures = r.json()
    except requests.RequestException as e:
        flash(f"Could not load creatures: {e}", "error")
        creatures = []
    return render_template("index.html", creatures=creatures)


@app.route("/creatures/<int:creature_id>")
def detail(creature_id):
    try:
        r = requests.get(f"{API_BASE}/creatures/{creature_id}")
        if r.status_code == 404:
            flash("Creature not found.", "error")
            return redirect(url_for("index"))
        r.raise_for_status()
        creature = r.json()
    except requests.RequestException as e:
        flash(f"Error loading creature: {e}", "error")
        return redirect(url_for("index"))
    return render_template("detail.html", creature=creature)


@app.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        data = {
            "photo": request.form.get("photo") or None,
            "name": request.form["name"],
            "size": request.form["size"],
            "creature_type": request.form["creature_type"],
            "armor_class": int(request.form["armor_class"]),
            "hit_points": int(request.form["hit_points"]),
            "speed": request.form["speed"],
            "ability_scores": {
                "str": int(request.form["str"]),
                "dex": int(request.form["dex"]),
                "con": int(request.form["con"]),
                "int": int(request.form["int"]),
                "wis": int(request.form["wis"]),
                "cha": int(request.form["cha"]),
            },
            "resistances": request.form.get("resistances") or None,
            "vulnerabilities": request.form.get("vulnerabilities") or None,
            "immunities": request.form.get("immunities") or None,
            "actions": request.form["actions"],
        }
        try:
            r = requests.post(f"{API_BASE}/creatures/", json=data)
            r.raise_for_status()
            flash("Creature created successfully!", "success")
            return redirect(url_for("index"))
        except requests.RequestException as e:
            flash(f"Error creating creature: {e}", "error")
    return render_template("create.html")


@app.route("/creatures/<int:creature_id>/edit", methods=["GET", "POST"])
def edit(creature_id):
    if request.method == "GET":
        try:
            r = requests.get(f"{API_BASE}/creatures/{creature_id}")
            if r.status_code == 404:
                flash("Creature not found.", "error")
                return redirect(url_for("index"))
            r.raise_for_status()
            creature = r.json()
        except requests.RequestException as e:
            flash(f"Error loading creature: {e}", "error")
            return redirect(url_for("index"))
        return render_template("edit.html", creature=creature)

    # POST = update
    data = {
        "photo": request.form.get("photo") or None,
        "name": request.form["name"],
        "size": request.form["size"],
        "creature_type": request.form["creature_type"],
        "armor_class": int(request.form["armor_class"]),
        "hit_points": int(request.form["hit_points"]),
        "speed": request.form["speed"],
        "ability_scores": {
            "str": int(request.form["str"]),
            "dex": int(request.form["dex"]),
            "con": int(request.form["con"]),
            "int": int(request.form["int"]),
            "wis": int(request.form["wis"]),
            "cha": int(request.form["cha"]),
        },
        "resistances": request.form.get("resistances") or None,
        "vulnerabilities": request.form.get("vulnerabilities") or None,
        "immunities": request.form.get("immunities") or None,
        "actions": request.form["actions"],
    }
    try:
        r = requests.put(f"{API_BASE}/creatures/{creature_id}", json=data)
        r.raise_for_status()
        flash("Creature updated successfully!", "success")
        return redirect(url_for("detail", creature_id=creature_id))
    except requests.RequestException as e:
        flash(f"Error updating creature: {e}", "error")
        return redirect(url_for("edit", creature_id=creature_id))


@app.route("/creatures/<int:creature_id>/delete", methods=["POST"])
def delete(creature_id):
    try:
        r = requests.delete(f"{API_BASE}/creatures/{creature_id}")
        if r.status_code == 404:
            flash("Creature not found.", "error")
        else:
            r.raise_for_status()
            flash("Creature deleted.", "success")
    except requests.RequestException as e:
        flash(f"Error deleting creature: {e}", "error")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True, port=5000)

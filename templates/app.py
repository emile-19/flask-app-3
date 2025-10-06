from flask import Flask, render_template, request, redirect, url_for, session
from pathlib import Path

app = Flask(__name__)
app.secret_key = "change_me"  # Nécessaire pour la session

RESPONSE_FILE = Path("runner.txt")

# Mot de passe pour les rôles
PASSWORDS = {
    "admin": "4100517",
    "runner": "2733"
}

LIEUX = [
    "Bar simply",
    "Bar TDD",
    "Loges",
    "Nord",
    "Poutinerie",
    "Principale",
    "Sud",
    "Zone TDD"
]

# --- Page de connexion ---
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        mdp = request.form["password"]
        if mdp == PASSWORDS["admin"]:
            session["role"] = "admin"
            return redirect(url_for("choix"))
        elif mdp == PASSWORDS["runner"]:
            return redirect(url_for("runner"))
        else:
            return render_template("login.html", erreur="Mot de passe incorrect.")
    return render_template("login.html")


# --- Page pour voir le runner.txt (accès runner) ---
@app.route("/runner")
def runner():
    if not RESPONSE_FILE.exists():
        return "<h3>Fichier vide.</h3>"
    contenu = RESPONSE_FILE.read_text(encoding="utf-8")
    return f"<h2>Contenu du fichier runner.txt :</h2><pre>{contenu}</pre>"


# --- Page de sélection du lieu (après mot de passe admin) ---
@app.route("/choix", methods=["GET", "POST"])
def choix():
    if session.get("role") != "admin":
        return redirect(url_for("login"))
    if request.method == "POST":
        lieu = request.form["lieu"]
        return redirect(url_for("lieu", nom=lieu.replace(" ", "_")))
    return render_template("choix.html", lieux=LIEUX)


# --- Page pour chaque lieu où on saisit une commande ---
@app.route("/lieu/<nom>", methods=["GET", "POST"])
def lieu(nom):
    lieu_affiche = nom.replace("_", " ")
    if request.method == "POST":
        reponse = request.form.get("reponse", "").strip()
        if reponse:
            with open(RESPONSE_FILE, "a", encoding="utf-8") as f:
                f.write(f"- [ ] {lieu_affiche} : {reponse}\n")
        return redirect(url_for("choix"))
    return render_template("lieu.html", lieu=lieu_affiche)

# --- Lancer l'application ---
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
